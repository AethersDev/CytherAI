#!/usr/bin/env python3
"""test-release.py — the two commands a release trusts, deploy.sh and publish.sh, against what goes wrong round them (the audit of
2026-11-24: a failed build erased the last artifact, an inherited DIST named what was erased, a publish went ahead on expired browser
observations, and two publishers could replace each other unseen).

Each test runs the scripts as they stand in this tree, copied into a three-file site of its own under a temporary directory.
deploy.sh reads the allowlist beside itself, so there it builds that site. publish.sh pushes to that site's own bare remote, with
./verify.sh and the validator as stubs: what publish.sh does with their answers is tested here, what they answer is
tools/test-vaic.py's. Nothing here touches this repository, its dist/ or its origin.

Run: python3 tools/test-release.py   ·   one: python3 tools/test-release.py PublishTests.test_<name>
"""
import json, os, shutil, subprocess, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD, NEW, OTHER = "00000000000000A1", "00000000000000B2", "00000000000000C3"
SERVED = ("index.html", "js/film.js", "sw.js")
# no hook, signing key or template of the machine's enters a fixture
ENV = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


def page(build: str) -> str:
    return f'<!doctype html><meta name="build-hash" content="{build}">\n'


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, env=ENV, capture_output=True, text=True, check=True).stdout.strip()


def site(root: Path) -> Path:
    (root / "js").mkdir(parents=True)
    (root / "index.html").write_text(page(NEW), encoding="utf-8")
    (root / "js/film.js").write_text("// the film\n", encoding="utf-8")
    (root / "sw.js").write_text("var ASSETS = [\n  'index.html',\n  'js/film.js?v=0123456789ab'\n];\n", encoding="utf-8")
    (root / "deploy.paths").write_text("".join(path + "\n" for path in SERVED), encoding="utf-8")
    for script in ("deploy.sh", "publish.sh"):
        shutil.copy2(ROOT / script, root / script)
    return root


def files(directory: Path) -> dict[str, bytes]:
    return {path.relative_to(directory).as_posix(): path.read_bytes() for path in sorted(directory.rglob("*")) if path.is_file()}


class Fixture(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        self.root = site(self.tmp / "site")


class DeployTests(Fixture):
    def deploy(self, *args: str, **env: str) -> subprocess.CompletedProcess:
        return subprocess.run(["./deploy.sh", *args], cwd=self.root, env={**ENV, **env}, capture_output=True, text=True)

    def built(self) -> dict[str, bytes]:
        run = self.deploy()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(sorted(files(self.root / "dist")), sorted(SERVED))
        return files(self.root / "dist")

    def leftovers(self) -> list[str]:
        return sorted(path.name for path in self.root.iterdir() if path.name.startswith("dist.") and path.name != "dist.sha256")

    def test_a_missing_source_keeps_the_last_artifact(self) -> None:
        good = self.built()
        (self.root / "js/film.js").unlink()
        run = self.deploy()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("allowlisted js/film.js not found", run.stderr)
        self.assertEqual(files(self.root / "dist"), good, "the last good artifact stands")
        self.assertEqual(self.leftovers(), [])

    def test_a_build_that_fails_its_own_check_keeps_the_last_artifact(self) -> None:
        """A failure after the copying has begun: the worker precaches a file the allowlist does not ship."""
        good = self.built()
        (self.root / "sw.js").write_text("var ASSETS = [\n  'index.html',\n  'js/gone.js'\n];\n", encoding="utf-8")
        run = self.deploy()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("sw.js precaches js/gone.js", run.stderr)
        self.assertEqual(files(self.root / "dist"), good)
        self.assertEqual(self.leftovers(), [], "the half-built artifact is cleared away")

    def test_an_artifact_is_replaced_whole(self) -> None:
        self.built()
        (self.root / "dist/js/.DS_Store").write_bytes(b"the Finder was here")   # opening the artifact in the Finder does not make it another's
        (self.root / "index.html").write_text(page(OTHER), encoding="utf-8")
        self.assertEqual(self.built()["index.html"].decode(), page(OTHER))
        self.assertEqual(self.leftovers(), [])

    def test_only_what_this_script_built_is_replaced(self) -> None:
        """Until the review of 2026-11-24 an artifact was known by its files' names: a directory holding only an index.html passed."""
        def directory(name: str, **held: str) -> Path:
            (self.tmp / name).mkdir()
            for path, text in held.items():
                (self.tmp / name / path).write_text(text, encoding="utf-8")
            return self.tmp / name
        def artifact(name: str) -> Path:
            self.assertEqual(self.deploy(str(self.tmp / name)).returncode, 0)
            return self.tmp / name
        lone = directory("lone", **{"index.html": "another site's"})
        notes = directory("notes", **{"index.html": "nor this", "thesis.txt": "not the site's"})
        edited = artifact("edited")
        (edited / "index.html").write_text("changed by hand since", encoding="utf-8")
        added = artifact("added")
        (added / "my notes.txt").write_text("put here since", encoding="utf-8")
        unrecorded = artifact("unrecorded")
        (self.tmp / "unrecorded.sha256").unlink()
        link = self.tmp / "link"
        link.symlink_to(artifact("linked"), target_is_directory=True)
        a_file = self.tmp / "a-file"
        a_file.write_text("a file", encoding="utf-8")
        kept = (lone, notes, edited, added, unrecorded, self.tmp / "linked", self.root)
        before = {target: files(target) for target in kept}
        for target in (lone, notes, edited, added, unrecorded, link, self.root, a_file):
            for named in (str(target), str(target) + "/"):
                with self.subTest(named):
                    run = self.deploy(named)
                    self.assertNotEqual(run.returncode, 0)
                    self.assertIn("is left as it is", run.stderr)
        self.assertEqual({target: files(target) for target in kept}, before)
        self.assertEqual(a_file.read_text(encoding="utf-8"), "a file")
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir() if ".new." in path.name or ".old." in path.name), [])

    def test_a_failure_at_the_last_step_keeps_the_last_artifact(self) -> None:
        """Until the review of 2026-11-24 the old artifact was removed and then the new one moved in: stopped between the two, neither stood."""
        good = self.built()
        (self.root / "index.html").write_text(page(OTHER), encoding="utf-8")
        shim = self.tmp / "bin"
        shim.mkdir()
        (shim / "mv").write_text('#!/bin/sh\ncase "$1" in *.new.*) exit 1;; esac\nexec /bin/mv "$@"\n', encoding="utf-8")   # the new artifact cannot be moved in
        (shim / "mv").chmod(0o755)
        run = self.deploy(PATH=f"{shim}{os.pathsep}{os.environ['PATH']}")
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(files(self.root / "dist"), good, "the last good artifact stands, in its place")
        self.assertEqual(self.leftovers(), [])
        self.assertEqual(self.built()["index.html"].decode(), page(OTHER), "and the next build replaces it")

    def test_the_environment_names_no_destination(self) -> None:
        """Until 2026-11-24 the destination was $DIST, removed before anything was checked."""
        elsewhere = self.tmp / "elsewhere"
        elsewhere.mkdir()
        (elsewhere / "keep.txt").write_text("kept", encoding="utf-8")
        run = self.deploy(DIST=str(elsewhere))
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(files(elsewhere), {"keep.txt": b"kept"})
        self.assertEqual(sorted(files(self.root / "dist")), sorted(SERVED))


class PublishTests(Fixture):
    def setUp(self) -> None:
        super().setUp()
        (self.root / "CNAME").write_text("example.invalid\n", encoding="utf-8")
        (self.root / "verify.sh").write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        (self.root / "verify.sh").chmod(0o755)
        (self.root / "tools").mkdir()
        self.verdict("VALID")
        self.origin = self.tmp / "origin.git"
        git(self.tmp, "init", "-q", "--bare", str(self.origin))
        self.old = self.artifact("old", OLD)                    # what is live before the test
        git(self.tmp / "old", "push", "-q", str(self.origin), "gh-pages:gh-pages")
        git(self.root, "init", "-q")
        git(self.root, "symbolic-ref", "HEAD", "refs/heads/master")
        git(self.root, "config", "user.name", "a publisher")
        git(self.root, "config", "user.email", "publisher@example.invalid")
        git(self.root, "remote", "add", "origin", str(self.origin))
        self.commit("the release")
        self.scratch = self.tmp / "scratch"                     # the run's TMPDIR: its output directory must be gone afterwards
        self.scratch.mkdir()

    def verdict(self, projection: str, *open_ids: str) -> None:
        """The validator's answer, as publish.sh asks for it (--json)."""
        (self.root / "tools/vaic_validate.py").write_text(
            f"import json\nprint(json.dumps({{'projection': {projection!r}, 'projection_open': {list(open_ids)!r}}}))\n", encoding="utf-8")

    def commit(self, message: str) -> None:
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", message)

    def artifact(self, name: str, build: str) -> str:
        """Another publisher's artifact: a single commit on gh-pages naming its build."""
        repo = self.tmp / name
        repo.mkdir()
        (repo / "index.html").write_text(page(build), encoding="utf-8")
        git(repo, "init", "-q")
        git(repo, "symbolic-ref", "HEAD", "refs/heads/gh-pages")
        git(repo, "add", "-A")
        git(repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "-m", f"publish {build}")
        return git(repo, "rev-parse", "HEAD")

    def publish(self, *args: str, cwd: Path | None = None, **env: str) -> subprocess.CompletedProcess:
        return subprocess.run(["./publish.sh", *args], cwd=cwd or self.root, env={**ENV, "TMPDIR": str(self.scratch), **env},
                              capture_output=True, text=True)

    def remote(self, ref: str) -> str | None:
        found = subprocess.run(["git", "rev-parse", "--verify", "--quiet", ref], cwd=self.origin, env=ENV, capture_output=True, text=True)
        return found.stdout.strip() or None

    def live(self) -> str:
        return git(self.origin, "show", "gh-pages:index.html")

    def test_expired_browser_observations_stop_the_publish_before_any_push(self) -> None:
        self.verdict("INVALID", "CY-SEM-003", "CY-TEMP-001")
        self.commit("a build nobody has observed in a browser")
        run = self.publish()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("no current PASS for: CY-SEM-003 CY-TEMP-001", run.stdout)
        self.assertEqual(self.remote("gh-pages"), self.old, "nothing was pushed")
        self.assertIsNone(self.remote(f"rollback/{OLD}"))

    def test_a_complete_projection_publishes_with_the_origin_still_to_observe(self) -> None:
        run = self.publish()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        listing = git(self.origin, "ls-tree", "-r", "--name-only", "gh-pages").split("\n")
        self.assertEqual(sorted(listing), sorted(SERVED))
        self.assertEqual(self.live(), page(NEW).strip())
        self.assertEqual(git(self.origin, "log", "-1", "--format=%s", "gh-pages"),
                         f"publish {NEW} ({git(self.root, 'rev-parse', '--short', 'HEAD')}), replacing {OLD}")
        self.assertEqual(self.remote(f"rollback/{OLD}"), self.old, "origin keeps the artifact it replaced")
        self.assertEqual(git(self.root, "rev-parse", f"rollback/{OLD}"), self.old)
        self.assertFalse((self.root / "dist").exists(), "a publish builds in a directory of its own")
        self.assertEqual(list(self.scratch.iterdir()), [], "and clears it away")

    def test_a_publishers_ignore_rules_take_no_file_out_of_the_artifact(self) -> None:
        """The artifact is committed in a repository of its own, where the publisher's own ignore rules applied: a served file
        one of them matched was left out of gh-pages and the publish reported success (the audit of 2026-10-29)."""
        config, ignore = self.tmp / "gitconfig", self.tmp / "ignore"
        ignore.write_text("*.js\n", encoding="utf-8")
        config.write_text(f"[core]\n\texcludesFile = {ignore}\n", encoding="utf-8")
        run = self.publish(GIT_CONFIG_GLOBAL=str(config))
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertEqual(sorted(git(self.origin, "ls-tree", "-r", "--name-only", "gh-pages").split("\n")), sorted(SERVED))

    def test_the_second_of_two_publishers_stops(self) -> None:
        """Both fetched the same live artifact. The other one pushes after this run has fetched and before it pushes
        (here: as this run commits its artifact). This run must stop, and the other's artifact stay live."""
        other = self.artifact("other", OTHER)
        hooks = self.tmp / "template/hooks"
        hooks.mkdir(parents=True)
        (hooks / "post-commit").write_text(
            f'#!/bin/sh\nenv -i PATH="$PATH" GIT_CONFIG_GLOBAL={os.devnull} git -C "{self.tmp / "other"}" push -q --force "{self.origin}" gh-pages:gh-pages\n',
            encoding="utf-8")
        (hooks / "post-commit").chmod(0o755)
        run = self.publish(GIT_TEMPLATE_DIR=str(hooks.parent))
        self.assertNotEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertIn("someone published since", run.stdout)
        self.assertEqual(self.remote("gh-pages"), other, "the newer artifact was not replaced")
        self.assertEqual(self.live(), page(OTHER).strip())

    def test_a_push_that_fails_says_what_origin_holds(self) -> None:
        """GitHub answered a push with Internal Server Error on 2026-11-25, and publish.sh said someone else had published. The refusal
        is the origin's here, as it was; an error after a push that landed, and an origin no one can read, are a git ahead on PATH."""
        hook = self.origin / "hooks/update"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text('#!/bin/sh\n[ "$1" != refs/heads/gh-pages ] || { echo "Internal Server Error" >&2; exit 1; }\n', encoding="utf-8")
        hook.chmod(0o755)
        run = self.publish()
        self.assertNotEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertIn(f"gh-pages at origin is still {self.old}", run.stdout)
        self.assertNotIn("someone published", run.stdout)
        self.assertEqual(self.remote("gh-pages"), self.old)
        hook.unlink()
        shim = self.tmp / "bin"
        shim.mkdir()
        def ahead(then: str) -> dict[str, str]:
            (shim / "git").write_text(f'#!/bin/sh\ncase "$*" in\n{then}\nesac\nexec "{shutil.which("git")}" "$@"\n', encoding="utf-8")
            (shim / "git").chmod(0o755)
            return {"PATH": f"{shim}{os.pathsep}{os.environ['PATH']}"}
        run = self.publish(**ahead("push*with-lease*|ls-remote*) exit 1;;"))
        self.assertNotEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertIn("could not be read", run.stdout)
        self.assertNotIn("someone published", run.stdout)
        self.assertEqual(self.remote("gh-pages"), self.old)
        run = self.publish(**ahead(f'push*with-lease*) "{shutil.which("git")}" "$@"; exit 1;;'))
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)   # the same run again, and the artifact is live
        self.assertIn("landed all the same", run.stdout)
        self.assertEqual(self.live(), page(NEW).strip())

    def test_another_checkout_restores_the_artifact_that_was_replaced(self) -> None:
        self.assertEqual(self.publish().returncode, 0)
        second = self.tmp / "second"                            # a second machine: a clone that never saw the first publish
        git(self.tmp, "clone", "-q", "--no-checkout", str(self.origin), str(second))
        shutil.copy2(ROOT / "publish.sh", second / "publish.sh")
        self.assertIsNone(subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"refs/heads/rollback/{OLD}"],
                                         cwd=second, env=ENV, capture_output=True, text=True).stdout.strip() or None)
        published = self.remote("gh-pages")
        run = self.publish("--restore", OLD, cwd=second)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertEqual(self.remote("gh-pages"), self.old, "the very commit that was served")
        self.assertEqual(self.live(), page(OLD).strip())
        self.assertEqual(self.remote(f"rollback/{NEW}"), published, "and the artifact it replaced is kept in its turn")
        missing = self.publish("--restore", OTHER, cwd=second)
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn(f"no rollback/{OTHER}", missing.stdout)
        self.assertEqual(self.remote("gh-pages"), self.old)


if __name__ == "__main__":
    unittest.main(verbosity=2)
