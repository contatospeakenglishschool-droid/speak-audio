import json
E='../speak-audio/engine/'
PARAS=[
"Last Sunday our neighborhood voted on closing the street to cars one day a week. We lost, twenty-four votes to twenty-one. I had spent weeks helping with the campaign. I had recorded two episodes about it and I was looking forward to celebrating. Instead, I spent the evening folding chairs.",
"At first I blamed Mr. Nogueira for frightening people with stories about crime on empty streets. That was not entirely fair. He had objected to closing the street from the beginning, but he had never hidden it. He went from door to door, listening to people. We concentrated on making posters.",
"Some neighbors were worried about not being able to get their parents to the doctor. Others, like the baker, depend on receiving flour early in the morning. We had answers to all of this, but we never succeeded in explaining them. We were too busy being enthusiastic.",
"Mrs. Lima did not seem upset. She has been accused of being stubborn, and she takes it as a compliment. On Monday she apologized to the members for not preparing them better, and then she insisted on trying again in a smaller way: one Sunday a month, for three months, with a path for emergencies. Mr. Nogueira said he was not interested in arguing about a trial. The members approved it.",
"So did we fail or succeed? I honestly don't know. We did not get what we asked for. However, thirty neighbors who had never spoken to each other are now capable of disagreeing politely in the same room, and most of them are planning on coming back.",
"Bruno says that runners think about this differently. A bad race is not the end of anything. It is information about what to do next. I am not convinced that losing is good for you. I am starting to believe in not wasting it."]
COM=[["Mrs. Lima","You forgot to mention that you are very good at folding chairs."],
["Bruno","Today I finally succeeded in running fifteen kilometers. It only took four attempts."],
["Fernanda","Thank you for admitting you were wrong about Mr. Nogueira. He's quite proud of being mentioned."]]
T={"TITLE":"The vote we lost","INTRO":"Danny's blog, March","PARAS":PARAS,"COMMENTS":COM}
json.dump(T,open('text.json','w'),indent=1)
rep_=["She succeeded in passing the test.","He insisted on paying for lunch.","They objected to closing the street.","I'm looking forward to seeing you.","He apologized for not calling.","We had no chance of winning."]
talk="\n".join(["Danny: The vote we lost."]+["Danny: "+p for p in PARAS]+[f"{a}: {b}" for a,b in COM])
r={"material":"speak-progress","characters":{"Danny":"en-US-Chirp3-HD-Puck","Fernanda":"en-US-Chirp3-HD-Laomedeia","Mrs. Lima":"en-US-Chirp3-HD-Vindemiatrix","Bruno":"en-US-Chirp3-HD-Fenrir","Narrator":"en-US-Neural2-J"},
"units":{"b2-unit-37":{"37.1 The vote we lost":talk,"37.2 Repeat: prepositions":"\n".join("Narrator: "+x for x in rep_)}},
"images":{"b2-unit-37":{"A":"winner podium celebration","B":"ballot box voting","C":"trophy close up","D":"disappointed football team","E":"graduation students celebrating"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)

G='''

def dependent_prep_ing(b):
    """B2 Unit 37: verbs, adjectives and nouns with a dependent preposition + -ing."""
    b.page(f"""{b.sec("+", "Grammar reference: succeed in, insist on, object to", "")}
<div class="box" style="margin-top:0"><h4>THE RULE</h4>Many verbs, adjectives and nouns always take the same preposition. After a preposition, the verb ends in <b>-ing</b>.<br>
<span class="small"><i>She succeeded <b>in passing</b>. (not: in pass / to pass)</i></span></div>
{_h("1. VERB + PREPOSITION + -ING")}
{_tbl(["preposition", "verbs", "example"], [
    ["<b>in</b>", "succeed, believe", "<i>We never <b>succeeded in explaining</b>.</i>"],
    ["<b>on</b>", "insist, depend, concentrate, plan", "<i>She <b>insisted on trying</b> again.</i>"],
    ["<b>to</b>", "object, look forward, be used", "<i>I was <b>looking forward to celebrating</b>.</i>"]], "7.8pt")}
{_h("2. VERB + PERSON + PREPOSITION + -ING")}
{_tbl(["verb", "pattern", "example"], [
    ["<b>blame / thank / apologize to</b>", "someone <b>for</b> -ing", "<i>I <b>blamed</b> him <b>for frightening</b> people.</i>"],
    ["<b>accuse</b>", "someone <b>of</b> -ing", "<i>They <b>accused</b> her <b>of being</b> stubborn.</i>"],
    ["<b>prevent / stop</b>", "someone <b>from</b> -ing", "<i>Rain <b>prevented</b> us <b>from playing</b>.</i>"],
    ["<b>congratulate</b>", "someone <b>on</b> -ing", "<i>I <b>congratulated</b> him <b>on winning</b>.</i>"]], "7.8pt")}
{_h("3. ADJECTIVES AND NOUNS")}
{_tbl(["type", "examples", "example"], [
    ["adjective", "good at · capable of · interested in · proud of · worried about", "<i>He's <b>proud of being</b> mentioned.</i>"],
    ["noun", "chance of · difficulty in · reason for · hope of", "<i>We had no <b>chance of winning</b>.</i>"],
    ["negative", "preposition + <b>not</b> + -ing", "<i>She apologized <b>for not preparing</b> them.</i>"]], "7.8pt")}
{_dont([("I look forward to hear from you.", "I look forward to <b>hearing</b> from you."), ("He insisted to pay.", "He insisted <b>on paying</b>."), ("She succeeded to pass.", "She succeeded <b>in passing</b>.")])}""",
    28, """<p>Say a verb; the student gives the preposition and a sentence about their life. Then drill with track 37.2.</p>""")
'''
g=E+'grammar_ref.py'
if 'def dependent_prep_ing' not in open(g).read(): open(g,'a').write(G)

s=open(E+'examples/b2unit35_build.py').read()
for a,b in [('Unit 35 "Talking about sport"','Unit 37 "Success and failure"'),('B2 · UNIT 35','B2 · UNIT 37'),('b2-unit-35','b2-unit-37'),('"35.1 How to talk about sport"','"37.1 The vote we lost"'),('"35.2 Repeat: compound noun phrases"','"37.2 Repeat: prepositions"')]:
    assert a in s,a; s=s.replace(a,b)
s=s[:s.index('    # Page 1 - Warm-up')]+open('body.py').read()
open('build.py','w').write(s)
