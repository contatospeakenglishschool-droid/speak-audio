import json
E='../speak-audio/engine/'
talk="""Narrator: May. The second car-free Sunday is in two days. Mrs. Lima is teaching Danny to make a Spanish omelet, and Bruno is watching.
Mrs. Lima: Right. Spanish omelet. Four potatoes, one onion, six eggs, olive oil and salt. That's all.
Danny: That's all? I can do this. Can I record it for the podcast?
Mrs. Lima: Record whatever you like, but wash those potatoes first. Once washed, they need peeling.
Danny: Peeling. Okay. Do I cut them into big pieces?
Mrs. Lima: Thin slices. After slicing them, dry them with a cloth. If they're wet, the oil jumps.
Bruno: Listen carefully. Last time he made pasta without water.
Danny: There was water. There just wasn't enough.
Mrs. Lima: Heat the oil in a deep pan. Before adding the potatoes, test it with one slice. If you see small bubbles, it's ready.
Danny: I see big bubbles. Very big.
Mrs. Lima: Turn it down! Potatoes like to cook slowly. After ten minutes, add the chopped onion.
Danny: How do I know when they're done?
Mrs. Lima: When cooked, they break easily with a fork. Then drain them. Keep the oil. You can use it again.
Danny: And the eggs?
Mrs. Lima: Beat them in a large bowl with some salt. Having drained the potatoes, put them in the bowl and let them rest for five minutes.
Bruno: Why wait?
Mrs. Lima: Because they soak up the egg. That's the secret.
Danny: Now the pan again. And then I flip it?
Mrs. Lima: While cooking the first side, shake the pan gently. When the edges are firm, put a plate on top and turn it over. Fast.
Danny: Fast. Okay. One, two, three!
Bruno: It's on the floor.
Danny: Half of it is on the floor. Only half!
Mrs. Lima: Nobody gets it right the first time. Go and buy six more eggs."""
rep_=["Once washed, they need peeling.","After slicing them, dry them.","Before adding them, test the oil.","When cooked, they break easily.","Having drained them, add the egg.","While cooking, shake the pan."]
r={"material":"speak-progress","characters":{"Danny":"en-US-Chirp3-HD-Puck","Mrs. Lima":"en-US-Chirp3-HD-Vindemiatrix","Bruno":"en-US-Chirp3-HD-Fenrir","Narrator":"en-US-Neural2-J"},
"units":{"b2-unit-41":{"41.1 Spanish omelet night":talk,"41.2 Repeat: time clauses":"\n".join("Narrator: "+x for x in rep_)}},
"images":{"b2-unit-41":{"A":"eggs potatoes onion on kitchen table","B":"peeling potatoes hands knife","C":"spanish omelette tortilla","D":"friends cooking together kitchen","E":"food delivery boxes on table"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)

G='''

def reduced_time_clauses(b):
    """B2 Unit 41: reduced time clauses (once boiled, after mixing, having drained)."""
    b.page(f"""{b.sec("+", "Grammar reference: shorter time clauses", "")}
<div class="box" style="margin-top:0"><h4>SAY IT WITH FEWER WORDS</h4>After words like <i>once, when, after, before, while</i>, we can leave out the subject and the verb <i>be</i> or change the verb.<br>
<span class="small"><i>Once the potatoes are peeled, slice them. → <b>Once peeled</b>, slice the potatoes.</i></span></div>
{_h("1. PAST PARTICIPLE: SOMETHING IS DONE TO IT")}
{_tbl(["form", "meaning", "example"], [
    ["<b>once</b> + past participle", "as soon as it is ...", "<i><b>Once boiled</b>, the eggs can be peeled.</i>"],
    ["<b>when</b> + past participle / adjective", "when it is ...", "<i><b>When cooked</b>, they break easily.</i>"],
    ["<b>until</b> + past participle / adjective", "up to that point", "<i>Fry <b>until golden</b>.</i>"]], "7.8pt")}
{_h("2. -ING: SOMEBODY DOES IT")}
{_tbl(["form", "meaning", "example"], [
    ["<b>before</b> + -ing", "first this, then that", "<i><b>Before adding</b> them, test the oil.</i>"],
    ["<b>after</b> + -ing", "when you have finished", "<i><b>After slicing</b> them, dry them.</i>"],
    ["<b>while</b> + -ing", "at the same time", "<i><b>While cooking</b>, shake the pan.</i>"],
    ["<b>having</b> + past participle", "after finishing (more formal)", "<i><b>Having drained</b> them, add the egg.</i>"]], "7.8pt")}
{_h("3. THE SAME SUBJECT")}
<p style="margin:.5mm 0;font-size:8.2pt">The hidden subject must be the subject of the main clause. In instructions it is usually <i>you</i> or the food you are talking about.</p>
{_dont([("Once peel, slice them.", "Once <b>peeled</b>, slice them."), ("After to mix, add salt.", "<b>After mixing</b>, add salt."), ("While frying, the phone rang.", "<b>While I was frying</b>, the phone rang.")])}""",
    28, """<p>Say a full sentence (<i>After you wash them, cut them</i>); the student shortens it. Then drill with track 41.2.</p>""")
'''
g=E+'grammar_ref.py'
if 'def reduced_time_clauses' not in open(g).read(): open(g,'a').write(G)

s=open('../u38/build.py').read()
for a,b in [('Unit 38 "Optimism and pessimism"','Unit 41 "Describing a recipe"'),('B2 · UNIT 38','B2 · UNIT 41'),('b2-unit-38','b2-unit-41'),('"38.1 Just in case"','"41.1 Spanish omelet night"'),('"38.2 Repeat: probability"','"41.2 Repeat: time clauses"'),('S281','S411'),('S282','S412')]:
    assert a in s,a; s=s.replace(a,b)
s=s[:s.index('    # Page 1 - Warm-up')]+open('body.py').read()
open('build.py','w').write(s)
