import json
TITLE="In praise of a little worry"
INTRO="Dona Irene, English club newsletter"
PARAS=[
"“Don’t worry so much!” Never have I heard those words more often than since I retired. My children say it. My neighbors say it. Even Bruno says it, usually while he is doing something that worries me. So I would like to defend myself.",
"I was a nurse for thirty-one years. Not only did I see what illness can do, but I also noticed who arrived early. The worriers came in with a small pain and a list of questions. The relaxed ones often came in months later, saying that it had seemed like nothing.",
"Let me be careful here. I cannot prove that worriers live longer, and I am not a researcher. Only when I compare my own patients do I feel sure of one thing: a worry that makes you act can protect you. It gets you to the dentist. It makes you lock the door.",
"The other kind protects nobody. Rarely does lying awake at three in the morning solve anything. When my husband was ill, I spent whole nights imagining things that never happened. No sooner had I solved one problem in my head than I invented another. I was exhausted, and he needed me rested.",
"In the end I made a rule. If there is something I can do, I do it the next morning. If there is nothing I can do, I tell one friend and then I go and water my plants. Not until I followed this rule did I start sleeping well again.",
"So worry, but not too much, and give your worry a job. Under no circumstances should you keep it in bed with you. And if your knee still hurts next week, Bruno, please see a doctor."]
COMMENTS=[["Bruno","Not only did I see the doctor, but I also did what the doctor told me. Never have I been so obedient."],
["Fernanda","Hardly had I read this when I checked that the stove was off."],
["Danny","Only now do I understand why my mother calls every Sunday."]]
r={"material":"speak-progress","characters":{"Dona Irene":"en-US-Chirp3-HD-Gacrux","Bruno":"en-US-Chirp3-HD-Fenrir","Fernanda":"en-US-Chirp3-HD-Laomedeia","Danny":"en-US-Chirp3-HD-Puck","Narrator":"en-US-Neural2-J"},
"units":{"b2-unit-33":{
"33.1 In praise of a little worry":"\n".join([f"Dona Irene: {TITLE}."]+[f"Dona Irene: {p.replace('“','').replace('”','')}" for p in PARAS]+[f"{s}: {t}" for s,t in COMMENTS]),
"33.2 Repeat: negative adverbials":"\n".join("Narrator: "+x for x in ["Never have I seen anything like it.","Rarely do we stop to think.","Not only is it cheap, but it's also safe.","No sooner had I sat down than the phone rang.","Only then did I understand.","Under no circumstances should you open it."])}},
"images":{"b2-unit-33":{"A":"worried senior woman portrait","B":"sleepless woman in bed at night","C":"watering plants at home woman","D":"person checking blood pressure at home","E":"man relaxing in hammock"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)
json.dump({"TITLE":TITLE,"INTRO":INTRO,"PARAS":PARAS,"COMMENTS":COMMENTS},open('text.json','w'),ensure_ascii=False,indent=1)

G='''

def negative_inversion(b):
    """B2 Unit 33: inversion after negative and limiting adverbials."""
    b.page(f"""{b.sec("+", "Grammar reference: inversion for emphasis", "")}
<div class="box" style="margin-top:0"><h4>WHAT CHANGES</h4>When a negative or limiting expression <b>starts</b> the sentence, the word order after it is like a <b>question</b>. It sounds emphatic and fairly formal.<br>
<span class="small"><i>I have never been so tired. → <b>Never have I been</b> so tired.</i></span></div>
{_h("1. NEVER, RARELY, SELDOM, UNDER NO CIRCUMSTANCES")}
{_tbl(["normal order", "with inversion"], [
    ["I <b>have never</b> seen it.", "<i><b>Never have I</b> seen it.</i>"],
    ["We <b>rarely think</b> about it.", "<i><b>Rarely do we</b> think about it.</i>"],
    ["He <b>seldom complained</b>.", "<i><b>Seldom did he</b> complain.</i>"],
    ["You <b>should not</b> open it.", "<i><b>Under no circumstances should you</b> open it.</i>"]], "7.8pt")}
{_h("2. TWO-PART AND DELAYED PATTERNS")}
{_tbl(["pattern", "example"], [
    ["<b>Not only</b> + inversion, <b>but</b> … <b>also</b>", "<i>Not only is it cheap, but it is also safe.</i>"],
    ["<b>No sooner</b> had … <b>than</b>", "<i>No sooner had I sat down than the phone rang.</i>"],
    ["<b>Hardly</b> had … <b>when</b>", "<i>Hardly had we left when it rained.</i>"],
    ["<b>Only then / Only now</b> + inversion", "<i>Only then did I understand.</i>"],
    ["<b>Only when / Not until</b> + clause, inversion in the <b>second</b> part", "<i>Not until I retired <b>did I sleep</b> well.</i>"]], "7.8pt")}
<div class="box sand"><h4>WHEN TO USE IT</h4>In speeches, articles and stories. In everyday conversation, normal order is more natural: <i>I've never seen anything like it.</i></div>
{_dont([("Never I have seen it.", "Never <b>have I</b> seen it."), ("No sooner I arrived than he left.", "No sooner <b>had I arrived</b> than he left."), ("Not until did I retire I slept well.", "Not until I retired <b>did I sleep</b> well.")])}""",
    28, """<p>Say a normal sentence; the student restarts it with Never, Rarely or Not only. Then drill with track 33.2.</p>""")
'''
open('../speak-audio/engine/grammar_ref.py','a').write(G)

s=open('../u31/build.py').read()
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep('Unit 31 "Body language"','Unit 33 "Worry more, live longer"'); rep('B2 · UNIT 31','B2 · UNIT 33'); rep('b2-unit-31','b2-unit-33')
rep('"31.1 What I thought they were saying"','"33.1 In praise of a little worry"'); rep('"31.2 Repeat: seem, appear and look"','"33.2 Repeat: negative adverbials"')

cut('    # Page 1 - Warm-up','    b.extra("Lesson overview','''    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B2 · UNIT 33", "Worry more, live longer", "Useful worry and useless worry · <b>Never have I…</b>",
                       [("YOU CAN", "talk about worries and precautions and add emphasis"),
                        ("LANGUAGE", "take precautions · reassure · dwell on · Never have I · Not only · No sooner"),
                        ("PRONUNCIATION", "stress on the negative word")])
    df = {"careless": "not paying enough attention to what you do", "check-up": "a general medical examination",
          "dwell on": "keep thinking or talking about something bad", "prevent": "stop something from happening",
          "put off": "leave something until later", "reassure": "make someone feel less worried",
          "symptom": "a sign that you may be ill", "take precautions": "do things in advance to avoid problems"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:26mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: are you a worrier?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What might this woman be worried about?", "Are you a worrier? Who worries most in your family?", "Can worrying ever be good for you?"], "START TALKING")}</div></div>
{sub("A", "Worry and health. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["When did you last have a check-up?", "What do you often put off?", "Who reassures you when you are anxious?"], "USE THE WORDS")}""",
    30, """<ol><li>Let the student give one example sentence for each word they miss.</li></ol>""", cover=cover)

''')
cut('    b.extra("Lesson overview','    # Page 2 - Reading','''    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("In praise of a little worry: headings · true, false or not given",
                      "inversion after negative adverbials", "Choose · rewrite · Use it (oral)",
                      "stress on the negative word (33.2) · compare two pictures · worrier and relaxed friend · discuss", "worry idioms · word building · writing: an essay", listen_label="Reading"),
        """JANUARY. DONA IRENE, a retired nurse from the English club, writes in the club newsletter in defense of worrying, after Bruno's knee injury. Comments come from BRUNO, FERNANDA and DANNY. EfL Upper 15 is the source topic; the text is original and gives a personal opinion, not research.""",
        """<i>Never I have</i>; inversion after <i>Not until</i> in the wrong clause; <i>No sooner… when</i> (use <i>than</i>); <i>preoccupied</i> used for <i>worried</i>.""",
        "Track 33.1 In praise of a little worry (read by Dona Irene; comments by Bruno, Fernanda and Danny; natural and slow) · Track 33.2 Repeat: negative adverbials"))

''')
cut('    heads = [','    hl = ','''    heads = [("Leave me to worry", 1), ("Who came early", 2), ("Worry that protects", 3), ("Sleepless and useless", 4), ("A simple rule", 5), ("Final advice", 6)]
''')
cut('    tf = [(','    tfl = ','''    tf = [("Dona Irene worked as a nurse for more than thirty years.", "T"), ("Her relaxed patients usually arrived early.", "F: they often came months later"),
          ("She has scientific proof that worriers live longer.", "F: she says she cannot prove it"), ("Her husband recovered completely.", "NG"),
          ("When she can do nothing about a problem, she tells a friend.", "T")]
''')
rep('"Reading: what I thought they were saying"','"Reading: in praise of a little worry"')
rep('["31.1 · NATURAL", "31.1 · SLOW"]','["33.1 · NATURAL", "33.1 · SLOW"]')
rep('<i>Underline every seem, appear and look. What comes after each one?</i>','<i>Underline the sentences that begin with a negative or Only. What happens to the word order?</i>')
rep('grammar_ref.seem_appear_look','grammar_ref.negative_inversion')

cut('    # Page 4 - Practice','    # Homework','''    # Page 4 - Practice
    ex = [(["I have", "have I"], "have I", "Never", "slept so badly."), (["do we", "we do"], "do we", "Rarely", "talk about money."),
          (["when", "than"], "than", "No sooner had she left", "it started to rain."), (["did I realize", "I realized"], "did I realize", "Only later", "my mistake."),
          (["should you", "you should"], "should you", "Under no circumstances", "share your password."), (["is he", "he is"], "is he", "Not only", "careful, but he is also calm.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    rw = [("I have never felt so relieved. (Never…)", "Never have I felt so relieved."),
          ("He not only forgot his keys but also lost his phone. (Not only…)", "Not only did he forget his keys, but he also lost his phone."),
          ("As soon as we sat down, the alarm rang. (No sooner…)", "No sooner had we sat down than the alarm rang."),
          ("I didn't relax until I saw the results. (Not until…)", "Not until I saw the results did I relax."),
          ("You rarely see such a calm doctor. (Rarely…)", "Rarely do you see such a calm doctor.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: add some drama", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite. Start with the words in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["Never have I…", "Not only is my city…, but it is also…", "Under no circumstances would I…"], "USE IT: FINISH THE SENTENCES ALOUD")}""",
    30, """<ol><li>B: check the auxiliary and the tense in each answer.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are very relaxed. You are leaving for a month abroad tomorrow: no travel insurance, passport not checked, no copy of your documents, and the dentist appointment you put off again. Defend yourself (\\"It will be fine!\\") but accept good advice.")
    b.page(f"""{sec(5, "Speaking: worry or relax?", "18 min")}
{audiocard(["33.2"])}
{sub("A", "Listen and repeat. Stress the negative word: NEVer, RARELy, NOT ONly.", "2 min", "33.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Who do you think worries more? Which person are you more like?", "5 min")}
<div class="box sand"><h4>ADVISING AND REASSURING</h4><p style="margin:0;font-size:8.3pt"><i>Better safe than sorry. · Have you thought about…? · There's no need to panic. · Under no circumstances should you… · Not only is it risky, but…</i></p></div>
{sub("C", "You are a worrier. Your teacher is a very relaxed friend who is leaving on a trip. Give advice, with at least two inversions. Then change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Is a little worry really useful?", "3 min")}""",
    32, """<ol><li>C: praise any correct inversion, even if the advice sounds dramatic.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

''')
cut('    idi = [(','    order2 = ','''    idi = [("lose sleep over something", "worry so much that you sleep badly"), ("better safe than sorry", "it is wiser to be careful"), ("a weight off your mind", "a great relief"),
           ("cross that bridge when you come to it", "deal with a problem only if it happens"), ("make a mountain out of a molehill", "treat a small problem as a huge one"), ("keep an eye on something", "watch it carefully")]
''')
cut('    nn = [(','    nnl = ','''    nn = [("anxious (noun)", "anxiety"), ("safe (noun)", "safety"), ("prevent (noun)", "prevention"), ("aware (noun)", "awareness"), ("relieved (noun)", "relief"), ("careful (opposite adjective)", "careless")]
''')
rep('"Body idioms. Match','"Worry idioms. Match')
cut('{lean.watch_out([','{lean.writing_task','''{lean.watch_out([("Never I have seen it.", "Never have I seen it.", "invert."), ("I'm preoccupied about you.", "I'm worried about you.", "<i>preoccupied</i> = lost in thought."), ("I lost the sleep.", "I lost sleep.", "no <i>the</i>.")])}
''')
cut('{lean.writing_task','    25, """<p>Check A','''{lean.writing_task(sub, "Write an essay: We worry too much nowadays. Do you agree? Give both sides and your opinion.", "Rarely does a day pass without something new to worry about. …", ["an introduction", "one paragraph for each side", "your opinion", "at least two inversions", "150–200 words"], "I can discuss worries and use inversion to add emphasis.", words="150–200")}""",
''')
rep('In the article, check the infinitive after seem and appear. Next class: Unit 32, Health and lifestyle.','In the essay, check the word order after each negative opening. Next class: Unit 34, At the gym.')
cut('    b.extra("Audio script"','    return b.html()','''    b.extra("Audio script", f"""
{sub("33.1", "In praise of a little worry (natural and slow; Dona Irene; comments by Bruno, Fernanda and Danny)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("33.2", "Repeat: negative adverbials")}
<p>{" · ".join(S282)}</p>""")
''')
rep('"B2 Independence 31 - Body language"','"B2 Independence 33 - Worry more, live longer"')
open('build.py','w').write(s)
