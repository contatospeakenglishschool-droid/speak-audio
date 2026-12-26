import json
TITLE="How to talk about sport when you know nothing"
INTRO="Danny's blog, February"
PARAS=[
"In Chicago, I could get through a winter on three sentences about basketball. Here they are useless. In this neighborhood, the conversation is about soccer, it starts on Monday morning and it does not seem to have an end. After a year of nodding politely, I have developed a survival guide.",
"First, learn the timetable. A ninety-minute match is not a ninety-minute event. There is a two-hour build-up on television, a fifteen-minute break in which everyone becomes a coach, and a three-day discussion afterwards. If someone invites you for a quick game, cancel your evening.",
"Second, ask questions instead of giving opinions. “What did you make of the referee?” is perfect. The question works after a win, a loss or a draw, and it buys you at least ten minutes of silence on your side. My neighbor's answer once lasted the whole of a bus ride.",
"Third, borrow other people's phrases, but carefully. I heard someone say that the team needed a week's rest and a new striker, and I repeated it at the bakery. Unfortunately, it was the wrong team. The bakery owner's face is something I will not forget.",
"Fourth, be honest sooner or later. When I finally admitted that I did not know the offside rule, nobody laughed. Mrs. Lima took a salt cellar, two coffee cups and a sugar packet, and gave me a twenty-minute lesson at the kitchen table. I understood it for almost a whole day.",
"What I have learned is that the talk is not really about sport. It is a way of being together. You do not need to know who scored. You need to care that your friend cares. That, and a good pair of walking shoes for when the other side wins."]
COMMENTS=[["Bruno","A day's work at the hostel is easier than a five-minute talk with you about tactics."],
["Mrs. Lima","The sugar packet was the defender. You ate the defender."],
["Fernanda","My five-year-old cousin explains offside better than you do."]]
r={"material":"speak-progress","characters":{"Danny":"en-US-Chirp3-HD-Puck","Fernanda":"en-US-Chirp3-HD-Laomedeia","Mrs. Lima":"en-US-Chirp3-HD-Vindemiatrix","Bruno":"en-US-Chirp3-HD-Fenrir","Narrator":"en-US-Neural2-J"},
"units":{"b2-unit-35":{
"35.1 How to talk about sport":"\n".join([f"Danny: {TITLE}."]+[f"Danny: {p.replace('“','').replace('”','')}" for p in PARAS]+[f"{s}: {t}" for s,t in COMMENTS]),
"35.2 Repeat: compound noun phrases":"\n".join("Narrator: "+x for x in ["It was a two-hour match.","She took a day's rest.","We had a ten-minute break.","He's on a three-week training program.","I need new running shoes.","They won a five-set final."])}},
"images":{"b2-unit-35":{"A":"friends watching football on tv cheering","B":"referee showing yellow card","C":"soccer ball on grass close up","D":"amateur football match adults park","E":"women volleyball game"}}}
json.dump(r,open('roteiro.json','w'),ensure_ascii=False,indent=1)
json.dump({"TITLE":TITLE,"INTRO":INTRO,"PARAS":PARAS,"COMMENTS":COMMENTS},open('text.json','w'),ensure_ascii=False,indent=1)

G='''

def compound_noun_phrases(b):
    """B2 Unit 35: compound noun phrases (a two-hour match, a day's rest)."""
    b.page(f"""{b.sec("+", "Grammar reference: compound noun phrases", "")}
<div class="box" style="margin-top:0"><h4>SAYING MORE WITH FEWER WORDS</h4>English often puts the description <b>before</b> the noun.<br>
<span class="small"><i>a match that lasts two hours → <b>a two-hour match</b></i></span></div>
{_h("1. NUMBER + NOUN AS AN ADJECTIVE")}
{_tbl(["rule", "example"], [
    ["hyphen between number and noun", "<i>a <b>ten-minute</b> break</i>"],
    ["the noun stays <b>singular</b>", "<i>a <b>five-set</b> final</i>"],
    ["age and size work the same way", "<i>a <b>five-year-old</b> boy</i>"],
    ["after <b>be</b>, use the plural, no hyphen", "<i>The break is <b>ten minutes</b>.</i>"]], "7.8pt")}
{_h("2. TIME WITH AN APOSTROPHE")}
{_tbl(["how much", "form", "example"], [
    ["one", "<b>noun's</b>", "<i>a <b>day's</b> rest</i>"],
    ["more than one", "<b>nouns'</b>", "<i>two <b>weeks'</b> training</i>"],
    ["same idea, other form", "number-noun, no apostrophe", "<i>a <b>two-week</b> vacation</i>"]], "7.8pt")}
{_h("3. NOUN + NOUN")}
{_tbl(["meaning", "example"], [
    ["what it is for", "<i><b>running shoes</b>, a <b>tennis court</b></i>"],
    ["what it is about or where", "<i>a <b>sports page</b>, the <b>kitchen table</b></i>"],
    ["parts of things and people's things: <b>of</b> or <b>'s</b>", "<i>the end <b>of</b> the game, the coach<b>'s</b> plan</i>"]], "7.8pt")}
{_dont([("a two-hours match", "a <b>two-hour</b> match"), ("two weeks vacation", "two <b>weeks'</b> vacation"), ("shoes of running", "<b>running shoes</b>")])}""",
    28, """<p>Say a long description (a class that lasts one hour); the student shortens it. Then drill with track 35.2.</p>""")
'''
g='../speak-audio/engine/grammar_ref.py'
if 'def compound_noun_phrases' not in open(g).read(): open(g,'a').write(G)

s=open('../u33/build.py').read()
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep('Unit 33 "Worry more, live longer"','Unit 35 "Talking about sport"'); rep('B2 · UNIT 33','B2 · UNIT 35'); rep('b2-unit-33','b2-unit-35')
rep('"33.1 In praise of a little worry"','"35.1 How to talk about sport"'); rep('"33.2 Repeat: negative adverbials"','"35.2 Repeat: compound noun phrases"')

cut('    # Page 1 - Warm-up','    b.extra("Lesson overview','''    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B2 · UNIT 35", "Talking about sport", "Matches, opinions and small talk · <b>a two-hour match, a day's rest</b>",
                       [("YOU CAN", "keep a conversation about sport going, even if you are not a fan"),
                        ("LANGUAGE", "referee · draw · supporter · a ninety-minute match · a week's rest"),
                        ("PRONUNCIATION", "stress in compound noun phrases")])
    df = {"draw": "a game in which both sides finish with the same score", "kickoff": "the moment a soccer match starts",
          "opponent": "the person or team you play against", "penalty": "a free shot given after a serious foul",
          "referee": "the person who makes sure the rules are followed", "score": "the number of points or goals",
          "substitute": "a player who comes on to replace another", "supporter": "a person who follows and encourages a team"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:24mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: are you a fan?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What are these people feeling? Why?", "Which sports do people talk about where you live?", "Do you join in, or do you keep quiet?"], "START TALKING")}</div></div>
{sub("A", "Sport words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Was the last match you watched a draw?", "Should a referee be allowed to use video?", "Which team are you a supporter of?"], "USE THE WORDS")}""",
    30, """<ol><li>If the student dislikes sport, ask about the people around them who follow it.</li></ol>""", cover=cover)

''')
cut('    b.extra("Lesson overview','    # Page 2 - Reading','''    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("How to talk about sport when you know nothing: headings · true, false or not given",
                      "compound noun phrases", "Choose · shorten · Use it (oral)",
                      "compound stress (35.2) · compare two pictures · small talk after a match · discuss", "sport idioms · word building · writing: a review", listen_label="Reading"),
        """FEBRUARY. DANNY writes on his blog about surviving soccer talk in the neighborhood. Comments come from BRUNO, MRS. LIMA and FERNANDA. Speaking and Conversation 9 is the source topic; the text is original.""",
        """<i>a two-hours match</i>; <i>two weeks vacation</i>; <i>game tied zero to zero</i> (nil-nil or zero-zero); <i>torcida</i> calqued as <i>torcide</i> (fans, supporters); <i>assist a game</i> (watch).""",
        "Track 35.1 How to talk about sport (read by Danny; comments by Bruno, Mrs. Lima and Fernanda; natural and slow) · Track 35.2 Repeat: compound noun phrases"))

''')
cut('    heads = [','    hl = ','''    heads = [("A new conversation", 1), ("It takes longer than you think", 2), ("Let them talk", 3), ("A borrowed opinion", 4), ("The kitchen lesson", 5), ("What it is really about", 6)]
''')
cut('    tf = [(','    tfl = ','''    tf = [("In Chicago, Danny used to talk about basketball.", "T"), ("Soccer talk ends on Monday.", "F: it starts on Monday"),
          ("Danny's neighbor is a referee.", "NG"), ("Danny repeated an opinion about the wrong team.", "T"),
          ("People laughed when Danny admitted he didn't know the offside rule.", "F: nobody laughed")]
''')
rep('"Reading: in praise of a little worry"','"Reading: how to talk about sport"')
rep('["33.1 · NATURAL", "33.1 · SLOW"]','["35.1 · NATURAL", "35.1 · SLOW"]')
rep('<i>Underline the sentences that begin with a negative or Only. What happens to the word order?</i>','<i>Find the phrases with numbers or an apostrophe before a noun. Which words are plural?</i>')
rep('grammar_ref.negative_inversion','grammar_ref.compound_noun_phrases')

cut('    # Page 4 - Practice','    # Homework','''    # Page 4 - Practice
    ex = [(["two-hour", "two-hours"], "two-hour", "It was a", "match."), (["day's", "days"], "day's", "You need a", "rest."),
          (["weeks'", "week's"], "weeks'", "She had three", "training."), (["ten minutes", "ten-minute"], "ten minutes", "The break lasts", "."),
          (["tennis court", "court of tennis"], "tennis court", "Is there a", "near here?"), (["year-old", "years-old"], "year-old", "My six-", "niece loves judo.")]
    exl = "".join(f"<li>{a}{'' if a.endswith('-') else ' '}{ch(o, r_)}{'' if e == '.' else ' '}{e}</li>" for o, r_, a, e in ex)
    rw = [("a walk that lasts thirty minutes", "a thirty-minute walk"),
          ("a ban that lasts two games", "a two-game ban"),
          ("the work of one week", "a week's work"),
          ("a vacation of two weeks (use an apostrophe)", "two weeks' vacation"),
          ("a bag for carrying your things to the gym", "a gym bag")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: make it shorter", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Say it in fewer words. Put the description before the noun.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["Describe your perfect weekend using two number phrases.", "What would you do with a month's vacation?", "What is a good length for a class, a match and a break?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: check hyphen, singular noun and apostrophe.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are a passionate fan on Monday morning. Your team drew 2–2 after a late penalty. You blame the referee, you think the players need a week's rest, and you want to know what your colleague thought. You love explaining the rules.")
    b.page(f"""{sec(5, "Speaking: Monday morning", "18 min")}
{audiocard(["35.2"])}
{sub("A", "Listen and repeat. Stress both parts: a TWO-HOUR MATCH, a DAY'S REST.", "2 min", "35.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Why do these people play? Which game would you join?", "5 min")}
<div class="box sand"><h4>KEEPING SPORT TALK GOING</h4><p style="margin:0;font-size:8.3pt"><i>Did you catch the game? · What did you make of…? · That must have hurt! · I'm not really a fan, but… · How does that rule work?</i></p></div>
{sub("C", "You don't follow sport. Your teacher is a passionate fan. Keep the conversation going for three minutes with questions. Then change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Does sport bring people together or divide them?", "3 min")}""",
    32, """<ol><li>C: count the follow-up questions; praise reactions as much as opinions.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

''')
cut('    idi = [(','    order2 = ','''    idi = [("the ball is in your court", "it is your turn to decide or act"), ("move the goalposts", "change the rules unfairly"), ("a level playing field", "a fair situation for everyone"),
           ("on the ball", "quick to understand and react"), ("a long shot", "something unlikely to succeed"), ("jump the gun", "do something too soon")]
''')
cut('    nn = [(','    nnl = ','''    nn = [("compete (noun)", "competition"), ("compete (person)", "competitor"), ("athlete (adjective)", "athletic"), ("win (person)", "winner"), ("perform (noun)", "performance"), ("strategy (adjective)", "strategic")]
''')
rep('"Worry idioms. Match','"Sport idioms. Match')
cut('{lean.watch_out([','{lean.writing_task','''{lean.watch_out([("I assisted the game.", "I watched the game.", "<i>assist</i> = help."), ("a two-hours match", "a two-hour match", "singular."), ("I'm a supporter for them.", "I support them.", "natural English.")])}
''')
cut('{lean.writing_task','    25, """<p>Check A','''{lean.writing_task(sub, "Write a review of a sporting event or a sports film for a website: say what happened, what was good or bad and if you recommend it.", "If you only watch one match this year, …", ["a title", "a short summary", "your opinion with reasons", "two compound noun phrases", "150–200 words"], "I can talk about sport and describe things with compound noun phrases.", words="150–200")}""",
''')
rep('In the essay, check the word order after each negative opening. Next class: Unit 34, At the gym.','In the review, check hyphens and apostrophes. Next class: Unit 36, Challenges.')
cut('    b.extra("Audio script"','    return b.html()','''    b.extra("Audio script", f"""
{sub("35.1", "How to talk about sport (natural and slow; Danny; comments by Bruno, Mrs. Lima and Fernanda)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("35.2", "Repeat: compound noun phrases")}
<p>{" · ".join(S282)}</p>""")
''')
rep('"B2 Independence 33 - Worry more, live longer"','"B2 Independence 35 - Talking about sport"')
open('build.py','w').write(s)
