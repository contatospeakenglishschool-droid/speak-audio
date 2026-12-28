import json
E='../speak-audio/engine/'
talk="""Narrator: April. The first car-free Sunday of the trial is next weekend. Mrs. Lima, Fernanda and Bruno are painting signs in the hostel kitchen.
Mrs. Lima: It's going to be a wonderful day. There's every chance the whole street will come out.
Fernanda: Sorry, but I doubt it. The forecast says rain. Chances are we'll be standing there alone.
Bruno: It's April. It may well stay dry. And if it rains, it rains.
Fernanda: You're only optimistic because you're bound to be running somewhere else.
Bruno: I'll be there. I'm running in the morning, so I'm highly unlikely to miss lunch.
Mrs. Lima: And the children? There's bound to be a soccer game.
Fernanda: There's bound to be a broken window, you mean.
Mrs. Lima: The baker's on our side now. He's likely to bring bread.
Fernanda: And Mr. Nogueira? Odds are he'll count the people and write a report.
Mrs. Lima: Let him count. He might even enjoy it.
Fernanda: There's no way Mr. Nogueira will enjoy it.
Bruno: Where's Danny? He was supposed to bring the paint.
Mrs. Lima: He's recording. He thinks he may get a hundred listeners this month.
Fernanda: A hundred? The chances of that are slim.
Bruno: See, this is why nobody lets you write the invitations.
Fernanda: Somebody has to be realistic. If I expect rain and it's sunny, I get a nice surprise.
Mrs. Lima: And if I expect sun and it rains, I still had a good week. I'd rather have the good week.
Fernanda: All right. I'll bring the umbrellas. Just in case."""
rep_=["There's every chance it'll be fine.","Chances are we'll be alone.","It may well stay dry.","He's highly unlikely to miss lunch.","There's bound to be a problem.","The chances of that are slim."]
r={"material":"speak-progress","characters":{"Fernanda":"en-US-Chirp3-HD-Laomedeia","Mrs. Lima":"en-US-Chirp3-HD-Vindemiatrix","Bruno":"en-US-Chirp3-HD-Fenrir","Narrator":"en-US-Neural2-J"},
"units":{"b2-unit-38":{"38.1 Just in case":talk,"38.2 Repeat: probability":"\n".join("Narrator: "+x for x in rep_)}},
"images":{"b2-unit-38":{"A":"glass of water half full","B":"painting protest sign with brush","C":"umbrellas rain street","D":"street closed to cars people walking bicycles","E":"empty street rainy day"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)

G='''

def probability_expressions(b):
    """B2 Unit 38: probability expressions (chances are, there's bound to be, may well)."""
    b.page(f"""{b.sec("+", "Grammar reference: how likely is it?", "")}
<div class="box" style="margin-top:0"><h4>FROM SURE TO IMPOSSIBLE</h4>English often shows <b>how sure</b> we are instead of just saying <i>will</i> or <i>maybe</i>.<br>
<span class="small"><i>It will rain. → It's <b>bound to</b> rain. · It <b>may well</b> rain. · It's <b>unlikely to</b> rain.</i></span></div>
{_h("1. ALMOST CERTAIN")}
{_tbl(["form", "pattern", "example"], [
    ["<b>be bound to</b>", "+ verb", "<i>You're <b>bound to</b> be running.</i>"],
    ["<b>there's bound to be</b>", "+ noun", "<i><b>There's bound to be</b> a soccer game.</i>"]], "7.8pt")}
{_h("2. PROBABLE OR POSSIBLE")}
{_tbl(["form", "pattern", "example"], [
    ["<b>chances are / odds are</b>", "+ (that) clause", "<i><b>Chances are</b> we'll be alone.</i>"],
    ["<b>there's every chance</b>", "+ (that) clause", "<i><b>There's every chance</b> people will come.</i>"],
    ["<b>be likely to</b>", "+ verb", "<i>He's <b>likely to</b> bring bread.</i>"],
    ["<b>may well / might well</b>", "+ verb (quite probable)", "<i>It <b>may well</b> stay dry.</i>"],
    ["<b>may / might even</b>", "+ verb (surprising but possible)", "<i>He <b>might even</b> enjoy it.</i>"]], "7.8pt")}
{_h("3. IMPROBABLE OR IMPOSSIBLE")}
{_tbl(["form", "pattern", "example"], [
    ["<b>be (highly) unlikely to</b>", "+ verb", "<i>I'm <b>highly unlikely to</b> miss lunch.</i>"],
    ["<b>the chances of ... are slim</b>", "noun / -ing", "<i><b>The chances of</b> that <b>are slim</b>.</i>"],
    ["<b>I doubt (if / whether / it)</b>", "+ clause", "<i><b>I doubt</b> he'll come.</i>"],
    ["<b>there's no way</b>", "+ clause (informal)", "<i><b>There's no way</b> he'll enjoy it.</i>"]], "7.8pt")}
{_dont([("It's probable that he comes.", "He's <b>likely to</b> come."), ("It may well to rain.", "It <b>may well rain</b>."), ("I doubt that he won't come.", "I <b>doubt he'll</b> come.")])}""",
    28, """<p>Ask about tomorrow, next month and ten years from now. The student answers with a different expression each time. Then drill with track 38.2.</p>""")
'''
g=E+'grammar_ref.py'
if 'def probability_expressions' not in open(g).read(): open(g,'a').write(G)

s=open(E+'examples/b2unit36_build.py').read()
for a,b in [('Unit 36 "Challenges"','Unit 38 "Optimism and pessimism"'),('B2 · UNIT 36','B2 · UNIT 38'),('b2-unit-36','b2-unit-38'),('"36.1 Never say never"','"38.1 Just in case"'),('"36.2 Repeat: concession"','"38.2 Repeat: probability"')]:
    assert a in s,a; s=s.replace(a,b)
s=s[:s.index('    # Page 1 - Warm-up')]+open('body.py').read()
open('build.py','w').write(s)
