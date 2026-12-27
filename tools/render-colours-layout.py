"""Work out where Every colour counts' 6,435 flowers stand, and write every-colour-counts/layout.js.

Run: uv run --no-project --with numpy tools/render-colours-layout.py [out-file]   (about a minute)
It needs numpy, which nothing else in the repository's tooling does, so ./verify.sh does not run it; on 2026-12-26 it wrote
the served file again byte for byte. Until that day it was make/layout.py of the study (~/Desktop/cyther-studies/every-colour-counts).

Each flower is an answer to the count; its parent is the answer's own answer. Flowers that need the same number of
counts stand on one shell round their plant's heart, and push each other apart until they fit. The random seed is
fixed, so the same file comes out every time.
"""
import base64
import sys
from pathlib import Path

import numpy as np
from math import factorial as f
from collections import defaultdict
def comps(n,k):
    if k==1: yield (n,);return
    for a in range(n+1):
        for r in comps(n-a,k-1): yield (a,)+r
N=[c for c in comps(8,8)]; idx={c:i for i,c in enumerate(N)}
def step(d):
    r=[0]*8
    for x in d:
        if x<8:r[x]+=1
    return tuple(r)
def mult(c):
    m=f(8)
    for x in c:m//=f(x)
    return m
print(len(N),sum(map(mult,N)))
A=(4,3,0,0,0,1,0,0);B=(5,1,0,1,1,0,0,0);R=(4,2,1,0,1,0,0,0)
def depth(c):
    k=0
    while c not in(A,B,R): c=step(c);k+=1
    return k,('R' if c==R else c==A and 'A' or 'B')
n=len(N); par=np.zeros(n,int); over=[]
for i,c in enumerate(N):
    s=step(c)
    if s in idx: par[i]=idx[s]
    else:      # an answer of 8: the state after it is (7,0,..): its answer's flower holds it
        par[i]=idx[step(s)] ; over.append(i)
ia,ib,ir=idx[A],idx[B],idx[R]
info=[depth(c) for c in N]; dep=np.array([d for d,_ in info]); red=np.array([r=='R' for _,r in info])
M=np.array([mult(c) for c in N],float); a=.56*np.sqrt(M)
rng=np.random.default_rng(8)
kids=defaultdict(list)
for i in range(n):
    if i not in(ia,ib,ir): kids[par[i]].append(i)
import sys; sys.setrecursionlimit(9999)
sub=M.copy()
for i in np.argsort(-dep):
    if i not in(ia,ib,ir): sub[par[i]]+=sub[i]
u=np.zeros((n,3))
def basis(v):
    h=np.array([0,1,0.]) if abs(v[1])<.9 else np.array([1.,0,0]); x=np.cross(h,v);x/=np.linalg.norm(x);return x,np.cross(v,x)
# chain of the crown
crown=idx[(1,)*8]; chain=[];i=crown
while i not in(ia,ib): chain.append(i);i=par[i]
def spread(p,v,frac):
    ks=sorted(kids[p],key=lambda k:-sub[k]); 
    if not ks:return
    if p in chain: ks.sort(key=lambda k:k not in chain)
    tot=sum(sub[k] for k in ks); x,y=basis(v); acc=0
    ph=rng.random()*6.28
    for j,k in enumerate(ks):
        f=(acc+sub[k]/2)/tot; acc+=sub[k]
        if p in chain and j==0:f=0
        z=1-2*frac*f; t=ph+j*2.399963; q=np.sqrt(max(0,1-z*z)); d=v*z+(x*np.cos(t)+y*np.sin(t))*q
        if k in chain: d=np.array([0.05,1,0.08]);d/=np.linalg.norm(d)
        u[k]=d; 
    for k in ks: spread(k,u[k],max(frac*sub[k]/tot,1e-5))
u[ia]=np.array([-1.,.25,0])/np.linalg.norm([-1.,.25,0]);u[ib]=np.array([1.,.25,0])/np.linalg.norm([1,.25,0]);u[ir]=[0,1,0]
spread(ia,u[ia],.5);spread(ib,u[ib],.5);spread(ir,u[ir],1.)
rad=np.zeros(n);C=np.zeros((n,3))
def relax(sel,Rk,its,pull=.02):
    v=u[sel].copy();t=v.copy();r=a[sel]*1.02; fixed=np.isin(sel,chain)
    for it in range(its):
        P=v*Rk[:,None]; D2=P[:,None]-P[None]; d=np.sqrt((D2**2).sum(-1))+1e-9; m=r[:,None]+r[None]
        w=np.clip(m-d,0,None)/d; np.fill_diagonal(w,0)
        # the lighter moves more
        share=(M[sel][None]/(M[sel][None]+M[sel][:,None]))
        F=(D2*(w*share)[...,None]).sum(1)
        P=P+.7*F+(t*Rk[:,None]-P)*pull
        nv=P/np.linalg.norm(P,axis=1,keepdims=True); nv[fixed]=v[fixed]; v=nv
    P=v*Rk[:,None];d=np.sqrt(((P[:,None]-P[None])**2).sum(-1));np.fill_diagonal(d,1e9)
    print(len(sel),'R',Rk.mean().round(),'worst overlap',((r[:,None]+r[None]-d)/(np.minimum.outer(r,r))).max().round(2)); u[sel]=v
for tree,fills in ((False,{1:.5,2:.5,3:.55,4:.5,5:.17,6:.08,7:.05}),(True,{1:.55,2:.55})):
    prev=0
    for k in sorted(fills):
        sel=np.where((red==tree)&(dep==k))[0]
        # carry the parents' settled directions to the children
        if k>1:
            for i in sel:
                p=par[i]
                old=u0[p]; d=u[i]-old+u[p]
                if i not in chain:u[i]=d/np.linalg.norm(d)
        u0=u.copy()
        Rk=max(prev*1.12+30,np.sqrt(M[sel].sum()/(4*np.pi*fills[k])))
        jit=1+.05*(rng.random(len(sel))-.5)*2*(k<7)
        R_=Rk*jit+np.clip(60-a[sel],0,60)*1.2; relax(sel,R_,220 if len(sel)>1 else 1); rad[sel]=R_; prev=Rk
C=u*rad[:,None]
C[ia]=[-210,0,0];C[ib]=[210,0,0]
big=np.abs(C[~red]).max(0);sm=np.abs(C[red]).max(0);print('extents',big,sm)
q=np.concatenate([C,u*8000],1).round().astype('<i2')
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'every-colour-counts'/'layout.js'
out.write_text('''/* Where the 6,435 flowers stand: for each, centre x y z and direction x y z (times 8000), 16-bit integers, base64.
   Computed once by relaxing the flowers against each other on shells, one shell for each count still to go. */
const LAYOUT = "'''+base64.b64encode(q.tobytes()).decode()+'''";
''')
