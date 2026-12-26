import json
talk="""Narrator: The end of January. Bruno's knee is better, and he has taken Danny to a gym.
Instructor: Welcome! So, what brings you here?
Bruno: I hurt my knee. I need to get stronger so that it doesn't happen again.
Instructor: Good reason. And you?
Danny: I'm only here so as not to lose an argument.
Bruno: He's here so that he can sleep better. He just doesn't know it yet.
Instructor: All right. We always warm up first in order to avoid injuries. Five minutes on the bike.
Danny: And those big machines? What are they for?
Instructor: That one is for strengthening your legs. Start light, so as not to strain your back.
Bruno: Can I add more weight?
Instructor: Not today. Do three sets of twelve, and rest for a minute in between so that your muscles can recover.
Danny: Is there a locker? I want to put my phone away in case it falls.
Instructor: In the changing room. Bring your own lock, so that nobody borrows your shoes.
Danny: How much is the membership?
Instructor: Ninety reais a month. You can try a week for free so that you can decide.
Bruno: He'll take it.
Danny: I'll take the free week. In order not to hurt your feelings.
Instructor: Come on Mondays and Wednesdays. It's quieter then, so I can watch your knee.
Bruno: See? We have a plan."""
rep_=["I stretch so that I don't get hurt.","He left early so as not to be late.","She trains in order to feel stronger.","It's a machine for strengthening your back.","Take some water in case you get thirsty.","I wrote it down so that I wouldn't forget."]
r={"material":"speak-progress","characters":{"Danny":"en-US-Chirp3-HD-Puck","Bruno":"en-US-Chirp3-HD-Fenrir","Instructor":"en-US-Studio-O","Narrator":"en-US-Neural2-J"},
"units":{"b2-unit-34":{"34.1 A week for free":talk,"34.2 Repeat: purpose":"\n".join("Narrator: "+x for x in rep_)}},
"images":{"b2-unit-34":{"A":"adults exercising in gym","B":"treadmills in gym","C":"dumbbells rack close up","D":"woman stretching in gym","E":"man lifting barbell gym"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)

G='''

def purpose_clauses(b):
    """B2 Unit 34: purpose clauses (so that, so as to, in order not to)."""
    b.page(f"""{b.sec("+", "Grammar reference: saying why", "")}
<div class="box" style="margin-top:0"><h4>PURPOSE</h4>These forms answer the question <b>What for?</b><br>
<span class="small"><i>Why do you stretch? → <b>So that</b> I don't get hurt.</i></span></div>
{_h("1. SAME SUBJECT: INFINITIVE")}
{_tbl(["form", "note", "example"], [
    ["<b>to</b> + verb", "the most common", "<i>I joined <b>to get</b> fit.</i>"],
    ["<b>in order to / so as to</b> + verb", "more formal", "<i>We warm up <b>in order to</b> avoid injuries.</i>"],
    ["<b>in order not to / so as not to</b>", "negative (not just <i>not to</i>)", "<i>Start light <b>so as not to</b> strain your back.</i>"]], "7.8pt")}
{_h("2. SO THAT + SUBJECT + VERB")}
{_tbl(["time", "form", "example"], [
    ["present / future", "<b>so that</b> + can / will / present", "<i>Rest <b>so that</b> your muscles <b>can</b> recover.</i>"],
    ["past", "<b>so that</b> + could / would", "<i>I wrote it down <b>so that</b> I <b>wouldn't</b> forget.</i>"],
    ["new subject", "use <b>so that</b>", "<i>Speak up <b>so that</b> everyone can hear.</i>"]], "7.8pt")}
{_h("3. ALSO USEFUL")}
{_tbl(["form", "use", "example"], [
    ["<b>for</b> + -ing", "what a thing is used for", "<i>a machine <b>for rowing</b></i>"],
    ["<b>for</b> + noun", "what you want", "<i>I went <b>for</b> a swim.</i>"],
    ["<b>in case</b> + present", "be ready for something possible", "<i>Take water <b>in case</b> you get thirsty.</i>"]], "7.8pt")}
{_dont([("I came for to train.", "I came <b>to train</b>."), ("I joined for losing weight.", "I joined <b>to lose</b> weight."), ("I left early for not be late.", "I left early <b>so as not to</b> be late.")])}""",
    28, """<p>Ask What for? about three objects near the student. Then drill with track 34.2.</p>""")
'''
g='../speak-audio/engine/grammar_ref.py'
if 'def purpose_clauses' not in open(g).read(): open(g,'a').write(G)

s=open('../u32/build.py').read()
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep('Unit 32 "Health and lifestyle"','Unit 34 "At the gym"'); rep('B2 · UNIT 32','B2 · UNIT 34'); rep('b2-unit-32','b2-unit-34')
rep('"32.1 Too much, too soon"','"34.1 A week for free"'); rep('"32.2 Repeat: conditionals"','"34.2 Repeat: purpose"')

cut('    cover = cover_html','    b.extra("Lesson overview','''    cover = cover_html(T, "LEVEL B2 · UNIT 34", "At the gym", "Machines, plans and reasons · <b>so that, so as to, in order not to</b>",
                       [("YOU CAN", "talk about exercise and explain why you do things"),
                        ("LANGUAGE", "warm up · treadmill · membership · so that · so as not to · for + -ing"),
                        ("PRONUNCIATION", "weak to and that in purpose clauses")])
    df = {"changing room": "the place where you put on your sports clothes", "locker": "a small cupboard with a lock for your things",
          "membership": "the payment that lets you use a club", "personal trainer": "a professional who plans your exercise",
          "rowing machine": "you pull on it as if you were in a boat", "stretch": "make your muscles longer before or after exercise",
          "treadmill": "a machine you walk or run on", "weights": "heavy objects you lift to get stronger"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:28mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: do you like gyms?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Have you ever joined a gym? What happened?", "Why do people exercise?", "Would you rather train indoors or outdoors?"], "START TALKING")}</div></div>
{sub("A", "At the gym. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which of these would you never use?", "What is a fair price for a membership?", "Would a personal trainer help you?"], "USE THE WORDS")}""",
    30, """<ol><li>Exercise can be personal: keep the questions light.</li></ol>""", cover=cover)

''')
cut('    b.extra("Lesson overview','    # Page 2 - Listening','''    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("A week for free: true or false · why do they do it?",
                      "so that, so as to, in order not to, for + -ing", "Choose · rewrite · Use it (oral)",
                      "weak forms (34.2) · compare two pictures · role-play: first day at the gym · discussion", "exercise idioms · word building · writing: an email", listen_label="Listening"),
        """THE END OF JANUARY. BRUNO's knee is better and he takes DANNY to a gym to get stronger. An INSTRUCTOR shows them around and offers a free week. Vocabulary to Go 39 is the source topic; the dialogue is original.""",
        """<i>for to train</i>; <i>for lose weight</i>; <i>for not be late</i>; <i>academy</i> for <i>gym</i>; <i>make a series</i> (do a set).""",
        "Track 34.1 A week for free (Instructor, Bruno and Danny; natural and slow) · Track 34.2 Repeat: purpose"))

''')
cut('    # Page 2 - Listening','    # Page 3','''    # Page 2 - Listening
    tf = [("Bruno's knee is still very bad.", "F: it is better"), ("They warm up for five minutes on the bike.", "T"), ("The instructor lets Bruno add more weight.", "F: not today"),
          ("The lockers are in the changing room.", "T"), ("The membership is ninety reais a week.", "F: a month"), ("The gym is quieter on Mondays and Wednesdays.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    why = [("Why does Bruno need to get stronger?", "so that it doesn't happen again"), ("Why do they warm up?", "to avoid injuries"), ("Why should you start light?", "so as not to strain your back"),
           ("Why do they rest between sets?", "so that the muscles can recover"), ("Why is there a free week?", "so that you can decide")]
    whyl = "".join(f'<li>{s} {A(n, "min-width:64mm")}</li>' for s, n in why)
    b.page(f"""{sec(2, "Listening: a week for free", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Bruno has taken Danny to a gym. An instructor shows them around.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["34.1 · NATURAL", "34.1 · SLOW"])}
{sub("B", "Listen again and answer. Say why.", "4 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whyl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Does Danny really want to join? How do you know? {A("not much: he only takes the free week, and jokes about it", "min-width:60mm")}</p>
{talk(["Has a friend ever taken you somewhere for your own good?", "Would you take the free week?"])}""",
    30, """<ol><li>Play once without stopping: ask only why each man is there.</li></ol>""")

''')
rep('grammar_ref.but_for_conditionals','grammar_ref.purpose_clauses')
cut('    # Page 4 - Practice','    # Homework','''    # Page 4 - Practice
    ex = [(["to", "for"], "to", "I go to the gym", "relax."), (["so that", "so as to"], "so that", "Turn the music down", "I can hear you."),
          (["for", "to"], "for", "This machine is", "strengthening your legs."), (["not to", "so as not to"], "so as not to", "He trains early", "meet the crowds."),
          (["would", "will"], "would", "She set an alarm so that she", "not miss the class."), (["in case", "so that"], "in case", "Bring a towel", "there aren't any.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    rw = [("I stretch because I don't want to get hurt. (…so as not to…)", "I stretch so as not to get hurt."),
          ("She joined a class. She wanted to meet people. (…in order to…)", "She joined a class in order to meet people."),
          ("He wrote the plan down. He didn't want to forget it. (…so that…)", "He wrote the plan down so that he wouldn't forget it."),
          ("Speak slowly. I want to understand you. (…so that…)", "Speak slowly so that I can understand you."),
          ("People use this room when they change clothes. (…for…)", "This room is for changing clothes.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: what for?", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite using the words in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["I'm learning English so that…", "I go to bed early so as not to…", "I always carry… in case…"], "USE IT: FINISH THE SENTENCES ALOUD")}""",
    30, """<ol><li>B: check the subject before the student chooses so that or an infinitive.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are new at the gym. You want to feel less tired, you have only two evenings a week, you hate running and you have a bad back. Ask what each machine is for and why you should do each exercise.")
    b.page(f"""{sec(5, "Speaking: first day at the gym", "18 min")}
{audiocard(["34.2"])}
{sub("A", "Listen and repeat. Keep to and that short: so_that_I, in_order_to.", "2 min", "34.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Why might these people be training? Which would you choose?", "5 min")}
<div class="box sand"><h4>AT THE GYM</h4><p style="margin:0;font-size:8.3pt"><i>What's this machine for? · How many sets should I do? · Start light so as not to… · Keep your back straight so that… · Can I have a go?</i></p></div>
{sub("C", "You are the instructor and your teacher is a new member. Make a plan and give a reason for every step. Then change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Are gyms worth the money?", "3 min")}""",
    32, """<ol><li>C: listen for so that, so as not to and for + -ing.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

''')
cut('    idi = [(','    order2 = ','''    idi = [("work up a sweat", "exercise until you are hot and wet"), ("get into shape", "become fit"), ("give it a go", "try something"),
           ("throw in the towel", "stop trying"), ("no pain, no gain", "you must make an effort to improve"), ("hit the gym", "go and exercise")]
''')
cut('    nn = [(','    nnl = ','''    nn = [("strong (verb)", "strengthen"), ("flexible (noun)", "flexibility"), ("fit (noun)", "fitness"), ("train (person)", "trainer"), ("member (noun for the payment)", "membership"), ("move (noun)", "movement")]
''')
rep('"Health idioms. Match','"Exercise idioms. Match')
cut('{lean.watch_out([','{lean.writing_task','''{lean.watch_out([("I go to the academy.", "I go to the gym.", "false friend."), ("I came for to train.", "I came to train.", "no <i>for</i>."), ("I made three series.", "I did three sets.", "<i>do</i> a set.")])}
''')
cut('{lean.writing_task','    25, """<p>Check A','''{lean.writing_task(sub, "You did a free week at a gym. Write an email to the manager: say what you liked, what you would change and why.", "Dear Manager, I am writing to tell you about my free week…", ["a greeting and an ending", "one good point and one problem", "so that and so as not to", "one suggestion", "150–200 words"], "I can talk about exercise and explain the purpose of what I do.", words="150–200")}""",
''')
rep('In the report, check the headings and the conditionals. Next class: Unit 33.','In the email, check the purpose clauses and the formal tone. Next class: Unit 35, Talking about sport.')
cut('    b.extra("Audio script"','    return b.html()','''    b.extra("Audio script", f"""
{sub("34.1", "A week for free (natural and slow; Instructor, Bruno and Danny)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("34.2", "Repeat: purpose")}
<p>{" · ".join(S282)}</p>""")
''')
rep('"B2 Independence 32 - Health and lifestyle"','"B2 Independence 34 - At the gym"')
open('build.py','w').write(s)
