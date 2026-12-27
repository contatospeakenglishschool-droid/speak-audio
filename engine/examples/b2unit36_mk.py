import json
E='../speak-audio/engine/'
talk="""Narrator: Late February. Danny is recording a new episode of his podcast on the roof. Today's subject is challenges.
Danny: My first guest is training for the Chicago marathon in October. Bruno, how's the knee?
Bruno: Much better. But whatever I do, the first two kilometers are horrible.
Danny: So why carry on?
Bruno: Because after that I feel I can go anywhere. However tired I am, I never regret a run.
Danny: Never? What about last Tuesday?
Bruno: All right. Much as I love running, I didn't love running in that heat. Even so, I finished.
Danny: And if the knee complains again?
Bruno: Then I stop. Dona Irene made me promise. No matter how close the race is, I'm not running on an injury.
Danny: My second guest is the president of our neighborhood association. Mrs. Lima, what's your biggest challenge?
Mrs. Lima: Pleasing people. Whichever date I choose for a meeting, somebody can't come.
Danny: And the car-free Sunday? The vote is next week.
Mrs. Lima: However much I explain it, Mr. Nogueira asks about the cameras.
Danny: Is that a problem?
Mrs. Lima: Not really. Difficult though he is, he reads every document. Whoever disagrees with me helps me prepare.
Danny: Any advice for people who want to give up?
Mrs. Lima: Wherever you are, start with the smallest job. When I opened the hostel, I had one bed and no money. Small as it was, it paid for the second bed.
Bruno: And what about you, Danny? What's your challenge?
Danny: Getting more than thirty-two listeners.
Bruno: Whatever you say, I'm not running and listening to myself."""
rep_=["Whatever I do, the first part is hard.","However tired I am, I never regret it.","Much as I love it, I sometimes want to stop.","It was very hot. Even so, he finished.","No matter how close it is, I won't risk it.","Difficult though it is, I'll keep trying."]
r={"material":"speak-progress","characters":{"Danny":"en-US-Chirp3-HD-Puck","Bruno":"en-US-Chirp3-HD-Fenrir","Mrs. Lima":"en-US-Chirp3-HD-Vindemiatrix","Narrator":"en-US-Neural2-J"},
"units":{"b2-unit-36":{"36.1 Never say never":talk,"36.2 Repeat: concession":"\n".join("Narrator: "+x for x in rep_)}},
"images":{"b2-unit-36":{"A":"mountain climber reaching summit","B":"microphone rooftop podcast","C":"running shoes on road","D":"marathon runners city","E":"woman studying late at night desk"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)

G='''

def concession_ever(b):
    """B2 Unit 36: advanced concession and -ever words."""
    b.page(f"""{b.sec("+", "Grammar reference: even so, however hard", "")}
<div class="box" style="margin-top:0"><h4>CONCESSION</h4>We admit that something is true, but it <b>does not change</b> the result.<br>
<span class="small"><i>It's very hard. I'll do it. → <b>However hard it is</b>, I'll do it.</i></span></div>
{_h("1. -EVER WORDS: IT DOESN'T MATTER WHAT / WHO / WHICH / WHERE")}
{_tbl(["form", "meaning", "example"], [
    ["<b>whatever</b>", "no matter what", "<i><b>Whatever</b> I do, the start is horrible.</i>"],
    ["<b>whoever</b>", "no matter who / the person who", "<i><b>Whoever</b> disagrees helps me prepare.</i>"],
    ["<b>whichever</b>", "no matter which (limited choice)", "<i><b>Whichever</b> date I choose, someone can't come.</i>"],
    ["<b>wherever</b>", "no matter where", "<i><b>Wherever</b> you are, start small.</i>"]], "7.8pt")}
{_h("2. HOW MUCH? HOW HARD?")}
{_tbl(["form", "word order", "example"], [
    ["<b>however</b> + adjective / adverb", "+ subject + verb", "<i><b>However tired I am</b>, I go.</i>"],
    ["<b>however much / many</b>", "+ (noun) + subject + verb", "<i><b>However much I explain</b>, he asks.</i>"],
    ["<b>no matter how / what</b>", "+ subject + verb", "<i><b>No matter how close</b> it is, I'll stop.</i>"]], "7.8pt")}
{_h("3. MORE FORMAL OR EMPHATIC")}
{_tbl(["form", "note", "example"], [
    ["<b>much as</b> + clause", "= although I very much…", "<i><b>Much as I love</b> it, it hurts.</i>"],
    ["adjective + <b>though / as</b> + subject + be", "adjective comes first", "<i><b>Small as it was</b>, it helped.</i>"],
    ["<b>even so</b>", "new sentence: despite that", "<i>It was hot. <b>Even so</b>, he finished.</i>"]], "7.8pt")}
{_dont([("However I am tired, I go.", "<b>However tired</b> I am, I go."), ("No matter it is difficult.", "No matter <b>how difficult</b> it is."), ("Whatever will happen, I'll go.", "Whatever <b>happens</b>, I'll go.")])}""",
    28, """<p>Say a challenge; the student answers with However…, Whatever… or Much as…. Then drill with track 36.2.</p>""")
'''
g=E+'grammar_ref.py'
if 'def concession_ever' not in open(g).read(): open(g,'a').write(G)

s=open(E+'examples/b2unit34_build.py').read()
for a,b in [('Unit 34 "At the gym"','Unit 36 "Challenges"'),('B2 · UNIT 34','B2 · UNIT 36'),('b2-unit-34','b2-unit-36'),('"34.1 A week for free"','"36.1 Never say never"'),('"34.2 Repeat: purpose"','"36.2 Repeat: concession"')]:
    assert a in s,a; s=s.replace(a,b)
s=s[:s.index('    # Page 1 - Warm-up')]+open('body.py').read()
open('build.py','w').write(s)
