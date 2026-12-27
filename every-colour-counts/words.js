/* The piece's words, in the site's two languages. A figure in braces is worked out by the page from the rule itself (main.js, FIG) and is
   never typed here; tools/test-colours.js holds the two lists to the same names. The Arabic was drafted for the owner to refine. */
const WORDS = {
  en: {
    one: "This is one colour.", skip: "Skip to the flowers", eight: "These are eight. You can’t tell them apart.", nor: "Nor these.",
    every: "Every colour that six characters can name, from #000000 to #FFFFFF.", each: "One grain for each of them. Now give them all one rule.", showRule: "Show me the rule",
    digits: "Any colour can be written as eight digits, 0 to 7.", count: "The rule is to count them. How many 0s? How many 1s?", answer: "The answer is eight digits too, so it is another colour.", askAll: "Ask all {total}", of: "{i}s",
    gather: "Colours with the same answer go and stand together.", flower: "These all have the same answer. Together they make a flower.", seeAll: "See them all",
    garden: "One flower for every answer. Each stem leads to the answer itself.", makeCount: "Make them all count", look: "Look around first",
    counts: ["First count. Every flower falls into its answer.", "Second count.", "Third count.", "Fourth count.", "Fifth count.", "Sixth count.", "Seventh count.", "Eighth count. Three are left."], toEnd: "Skip to the end",
    swap: "These change places for ever, between two colours.", stopped: "These have stopped, all on one colour.", itself: "Count it, and it answers with itself.", only: "Of all {total}, only this one does.",
    ring: "The same eight digits, drawn as a ring. It is the grain you started with.", yours: "Find your own colour", back: "Every colour back to its flower.",
    hintWide: "Drag to turn, scroll or pinch to go in, and press any grain to meet its colour.", hint: "Press any grain to meet its colour. Drag to turn.", again: "Count again",
    alone: "No other colour is made of these eight digits. ", kin: "It is one of {kin} colours made of the same eight digits. ",
    rests: "In {n} it comes to rest on the one colour that describes itself.", isMark: "It is the one colour that describes itself, and it never moves.",
    joins: "In {n} it reaches the two that change places for ever.", isPair: "It is one of the two that change places for ever.", empty: " The empty square is an answer with an 8 in it, which is no colour.",
    n1: "1 count", n2: "2 counts", n: "{n} counts",
    going: "Each count takes it to its own answer.", others: "And now all the others.", hereRests: "Here it rests. {restOthers} other colours end here too.", hereSwaps: "Here it changes places for ever. {pairOthers} other colours end here too.",
    bad: "Write a colour as six digits or letters A to F, such as #0A84FF", all: "All {total} grains drawn", some: "{n} of {total} grains drawn",
    away: "The browser has put the picture away. It should be back in a moment.", soundOn: "Turn sound on", soundOff: "Turn sound off"
  },
  ar: {
    one: "هذا لون واحد.", skip: "انتقل إلى الأزهار", eight: "هذه ثمانية ألوان. لا تستطيع أن تميّز بينها.", nor: "ولا بين هذه.",
    every: "كلّ لون تسمّيه ستّ خانات، من \u200e#000000 إلى \u200e#FFFFFF.", each: "لكلّ لون منها حبّة. والآن أعطِها كلّها قاعدة واحدة.", showRule: "أرِني القاعدة",
    digits: "يمكن كتابة أيّ لون بثمانية أرقام، من 0 إلى 7.", count: "القاعدة أن تعدّها. كم صفرًا؟ كم واحدًا؟", answer: "والجواب ثمانية أرقام أيضًا، فهو لون آخر.", askAll: "اسأل الألوان كلّها", of: "{i}",
    gather: "الألوان التي لها الجواب نفسه تجتمع معًا.", flower: "لهذه كلّها الجواب نفسه. ومعًا تصنع زهرة.", seeAll: "شاهدها كلّها",
    garden: "لكلّ جواب زهرة. وكلّ ساق تنتهي عند الجواب نفسه.", makeCount: "دعها كلّها تعدّ", look: "تجوّل أولًا",
    counts: ["العدّة الأولى. كلّ زهرة تسقط في جوابها.", "العدّة الثانية.", "العدّة الثالثة.", "العدّة الرابعة.", "العدّة الخامسة.", "العدّة السادسة.", "العدّة السابعة.", "العدّة الثامنة. بقيت ثلاثة ألوان."], toEnd: "انتقل إلى النهاية",
    swap: "هذه تتناوب إلى ما لا نهاية بين لونين.", stopped: "وهذه استقرّت كلّها على لون واحد.", itself: "عُدّ أرقامه، فيكون الجواب هو نفسه.", only: "من بين {total} لونًا، هو الوحيد الذي يفعل ذلك.",
    ring: "الأرقام الثمانية نفسها، مرسومةً حلقة. إنّها الحبّة التي بدأتَ بها.", yours: "ابحث عن لونك", back: "يعود كلّ لون إلى زهرته.",
    hintWide: "اسحب لتدير المشهد، ومرّر أو قرّب بإصبعين لتدخل، واضغط أيّ حبّة لتتعرّف إلى لونها.", hint: "اضغط أيّ حبّة لتتعرّف إلى لونها. اسحب لتدير المشهد.", again: "عُدّ من جديد",
    alone: "لا لون آخر يتكوّن من هذه الأرقام الثمانية. ", kin: "عدد الألوان التي تتكوّن من هذه الأرقام الثمانية نفسها: {kin}. ",
    rests: "بعد {n} يستقرّ على اللون الوحيد الذي يصف نفسه.", isMark: "هو اللون الوحيد الذي يصف نفسه، ولا يتحرّك أبدًا.",
    joins: "بعد {n} يصل إلى اللونين اللذين يتناوبان إلى ما لا نهاية.", isPair: "هو أحد اللونين اللذين يتناوبان إلى ما لا نهاية.", empty: " المربّع الفارغ جواب فيه الرقم 8، وليس لونًا.",
    n1: "عدّة واحدة", n2: "عدّتين", n: "{n} عدّات",
    going: "كلّ عدّة تنقله إلى جوابه.", others: "والآن البقيّة كلّها.", hereRests: "هنا يستقرّ. وتنتهي هنا أيضًا {restOthers} لونًا آخر.", hereSwaps: "هنا يتناوب إلى ما لا نهاية. وتنتهي هنا أيضًا {pairOthers} لونًا آخر.",
    bad: "اكتب اللون بستّ خانات من الأرقام أو الحروف A إلى F، مثل \u200e#0A84FF", all: "رُسمت الحبّات كلّها: {total}", some: "رُسم {n} من {total} حبّة",
    away: "أخفى المتصفّح الصورة مؤقّتًا. ستعود بعد لحظة.", soundOn: "شغّل الصوت", soundOff: "أوقف الصوت"
  }
};
