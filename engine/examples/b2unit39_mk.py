import json
E='../speak-audio/engine/'
PARAS=[
"I got up at six on Sunday, looked out of the window and nearly got back into bed. It was pouring. Fernanda sent me a picture of an umbrella, with no message. She didn't need one. We had put up the signs, we had told everyone, and now it looked as if we would get through the whole morning without seeing a single neighbor.",
"Mrs. Lima was not bothered. She has been through floods, broken boilers and three mayors, and she does not give in to weather. “Get your boots on,” she said, and carried a table out into the middle of the road.",
"By nine the rain had eased off. By ten it was over. The baker came out with bread, the children got on with a game of soccer, and people who only ever nod to each other stopped to chat. I counted sixty-two, then gave up counting.",
"Not everything worked out. A delivery van could not get through at the north end, and it took us twenty minutes to clear a path. One family had not got the message and could not get their car out. I apologized and they got over it, more or less, after some cake.",
"Mr. Nogueira walked up and down with his notebook all day. I expected the worst. At five he came over and said that the path for emergencies was too narrow, that the signs were hard to read and that he would be bringing his own chairs next month. Then he went off without waiting for an answer.",
"I have been trying to get across what the day felt like, and I am not sure I can. It was only a wet street with no cars on it. But for a few hours, nobody was in a hurry to get away."]
COM=[["Fernanda","I'd like to point out that it did rain. I'm still getting over how pleased I was to be wrong."],
["Bruno","I got out of bed for this and got through twelve kilometers on the way there."],
["Mrs. Lima","Two more Sundays to go. Get some rest."]]
json.dump({"TITLE":"Sixty-two and counting","INTRO":"Danny's blog, April","PARAS":PARAS,"COMMENTS":COM},open('text.json','w'),indent=1)
rep_=["I can't get over how many people came.","We got through the morning somehow.","She got on with the job.","He's trying to get his idea across.","They couldn't get the car out.","Did you get away with it?"]
talk="\n".join(["Danny: Sixty-two and counting."]+["Danny: "+p for p in PARAS]+[f"{a}: {b}" for a,b in COM])
r={"material":"speak-progress","characters":{"Danny":"en-US-Chirp3-HD-Puck","Fernanda":"en-US-Chirp3-HD-Laomedeia","Mrs. Lima":"en-US-Chirp3-HD-Vindemiatrix","Bruno":"en-US-Chirp3-HD-Fenrir","Narrator":"en-US-Neural2-J"},
"units":{"b2-unit-39":{"39.1 Sixty-two and counting":talk,"39.2 Repeat: get":"\n".join("Narrator: "+x for x in rep_)}},
"images":{"b2-unit-39":{"A":"alarm clock bedroom morning","B":"rainy street","C":"fresh bread basket","D":"neighbors street party","E":"traffic jam delivery van narrow street"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)

G='''

def get_particles(b):
    """B2 Unit 39: phrasal verbs with get and what the particles mean."""
    b.page(f"""{b.sec("+", "Grammar reference: what do the particles mean?", "")}
<div class="box" style="margin-top:0"><h4>A CLUE, NOT A RULE</h4><b>Get</b> often means <i>move</i> or <i>become</i>. The <b>particle</b> gives the direction.<br>
<span class="small"><i>get <b>out</b> (leave) · get <b>over</b> (go past a problem) · get <b>through</b> (reach the other side)</i></span></div>
{_h("1. PARTICLES AND THEIR IDEAS")}
{_tbl(["particle", "idea", "with get and other verbs"], [
    ["<b>up</b>", "rise · completion", "<i>get up · use up · finish up</i>"],
    ["<b>out</b>", "leave · remove", "<i>get out · get out of (avoid)</i>"],
    ["<b>over</b>", "cross · recover · explain", "<i>get over a cold · get an idea over</i>"],
    ["<b>through</b>", "from start to end · survive", "<i>get through the morning</i>"],
    ["<b>on</b>", "continue · progress", "<i>get on with a job · get on with someone</i>"],
    ["<b>away / off</b>", "leave · escape", "<i>get away · get away with · get off</i>"],
    ["<b>across</b>", "from one side to another", "<i>get a message across</i>"]], "7.8pt")}
{_h("2. WORD ORDER")}
{_tbl(["type", "rule", "example"], [
    ["no object", "stays together", "<i>I <b>got up</b> at six.</i>"],
    ["separable", "a pronoun goes in the middle", "<i>They couldn't <b>get it out</b>.</i>"],
    ["inseparable", "object after the particle", "<i>He <b>got over it</b>.</i>"],
    ["three parts", "object at the end", "<i>She <b>got away with it</b>.</i>"]], "7.8pt")}
{_dont([("I couldn't get over of it.", "I couldn't <b>get over</b> it."), ("They couldn't get out it.", "They couldn't <b>get it out</b>."), ("I get on well my boss.", "I <b>get on well with</b> my boss.")])}""",
    28, """<p>Give a particle; the student gives a phrasal verb and a true sentence. Then drill with track 39.2.</p>""")
'''
g=E+'grammar_ref.py'
if 'def get_particles' not in open(g).read(): open(g,'a').write(G)

s=open(E+'examples/b2unit37_build.py').read()
for a,b in [('Unit 37 "Success and failure"','Unit 39 "Phrasal verbs with get"'),('B2 · UNIT 37','B2 · UNIT 39'),('b2-unit-37','b2-unit-39'),('"37.1 The vote we lost"','"39.1 Sixty-two and counting"'),('"37.2 Repeat: prepositions"','"39.2 Repeat: get"')]:
    assert a in s,a; s=s.replace(a,b)
s=s[:s.index('    # Page 1 - Warm-up')]+open('body.py').read()
open('build.py','w').write(s)
