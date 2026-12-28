import json
E='../speak-audio/engine/'
talk="""Narrator: The end of April. It is Sunday evening, and Danny's mother is calling from Chicago.
Rita: Hi, honey. You look as if you haven't slept for a week.
Danny: I seem to have lost a whole month. Never have I been so busy.
Rita: And Bruno? Is that knee still bothering him?
Danny: It's fine. If it weren't for Dona Irene, he'd be in bed. She made him rest so that it could heal.
Rita: Good for her. What about you? Are you exercising at all?
Danny: I joined a gym, so as not to lose an argument.
Rita: And the famous car-free Sunday? Did they vote for it?
Danny: No. We lost. But Mrs. Lima insisted on trying a three-month trial, and we had the first one two weeks ago.
Rita: How did it go?
Danny: It poured. However hard it rained, she refused to go inside. Then it cleared, and sixty-two people came.
Rita: Sixty-two! There's bound to be a second one.
Danny: Next month. Chances are Mr. Nogueira will bring his own chair.
Rita: And Bruno's marathon?
Danny: He ran fifteen kilometers. It took him four attempts. He can't get over how good it felt.
Rita: And you? Not only do you sound tired, you sound happy.
Danny: Much as I hate to admit it, I am.
Rita: So, about next January. You haven't forgotten my sofa, have you?
Danny: No, Mom. I haven't forgotten."""
dic=["He seems to have lost his keys.","But for your help, I'd have given up.","Never have I seen it so busy.","However hard it is, keep going.","She's bound to be there.","I couldn't get over it."]
dlg="""Narrator: Dialogue one.
Danny: You look as if you've had a long day.
Bruno: I have. Never have I run so far.
Danny: If it weren't for your knee, would you run again tomorrow?
Bruno: I'm looking forward to resting.
Danny: You're likely to change your mind.
Narrator: Dialogue two.
Fernanda: Did you succeed in getting the permit?
Mrs. Lima: Yes. It was a two-hour meeting.
Fernanda: Whatever he says, don't give in.
Mrs. Lima: I went early so that I could speak first.
Fernanda: Chances are you'll get your way."""
nums=["one","two","three","four","five","six"]
r={"material":"speak-progress","characters":{"Danny":"en-US-Chirp3-HD-Puck","Rita":"en-US-Chirp3-HD-Aoede","Bruno":"en-US-Chirp3-HD-Fenrir","Fernanda":"en-US-Chirp3-HD-Laomedeia","Mrs. Lima":"en-US-Chirp3-HD-Vindemiatrix","Narrator":"en-US-Neural2-J"},
"pauses":{"R4.2":6000},
"units":{"b2-review-4":{"R4.1 A call from home":talk,"R4.2 Dictation: linking and weak forms":"\n".join(f"Narrator: Number {n}. {x}" for n,x in zip(nums,dic)),"R4.3 Dialogues":dlg}},
"images":{"b2-review-4":{"A":"two people talking hand gestures","B":"knee pain runner","C":"worried woman thinking","D":"gym weights training","E":"referee whistle soccer","F":"marathon runners","G":"ballot box voting","H":"woman with umbrella rain","I":"mother video call laptop"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)
s=open(E+'examples/b2review3_build.py').read()
for a,b in [('Review 3 (Units 21-29)','Review 4 (Units 31-39)'),('B2 · REVIEW 3','B2 · REVIEW 4'),('b2-review-3','b2-review-4'),('"R3.1 The last episode of the year"','"R4.1 A call from home"'),('"R3.2 Dictation: linking and weak forms"','"R4.2 Dictation: linking and weak forms"'),('"R3.3 Dialogues"','"R4.3 Dialogues"')]:
    assert a in s,a; s=s.replace(a,b)
i=s.index('PHOTOS = ['); j=s.index('_r = json.load')
s=s[:i]+'''PHOTOS = [("A", "an umbrella", "Unit 38"), ("B", "a gym", "Unit 34"), ("C", "thumbs up", "Unit 31"), ("D", "a marathon", "Unit 36"),
          ("E", "a ballot box", "Unit 37"), ("F", "a knee", "Unit 32"), ("G", "a referee", "Unit 35"), ("H", "a worried face", "Unit 33")]
'''+s[j:]
s=s[:s.index('    cover = cover_html')]+open('body.py').read()
# photo letters follow the positions above
open('build.py','w').write(s)
m={"A":"H","B":"D","C":"A","D":"F","E":"G","F":"B","G":"E","H":"C","I":"I"}  # position -> candidate query letter
json.dump(m,open('pos.json','w'))
