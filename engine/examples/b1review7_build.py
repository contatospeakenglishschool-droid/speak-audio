# Speak! Progress B1 - Review 7 (Units 61-69), all English - B1 review format (8 pages)
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"), os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
_se.SERIES = "Progress"
setup(band="B1 · REVIEW 7", audio_json="audio_b1-review-7.json", img_dir="img")

PHOTOS = [("A", "a crossword", "Unit 61"), ("B", "a hot air balloon", "Unit 62"), ("C", "a microwave", "Unit 63"), ("D", "a washing machine", "Unit 64"),
          ("E", "a landline", "Unit 65"), ("F", "a charger", "Unit 66"), ("G", "a tunnel", "Unit 67"), ("H", "a router", "Unit 68")]
_r = json.load(open("roteiro.json"))["units"]["b1-review-7"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["R7.1 Saturday dinner at the hostel"].split("\n")]
S72 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["R7.2 Dictation: weak forms"].split("\n")]
S73 = [tuple(x.split(": ", 1)) for x in _r["R7.3 Dialogues"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def lines(n):
        return '<div class="wline"></div>' * n

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B1 · REVIEW 7", "Review 7", "Units 61–69 · <b>habits · dreams · make or do · phone problems · on, at, over · it's hard to</b>",
                       [("YOU CAN", "check what you learned in Units 61–69 and plan what to practice next"),
                        ("LANGUAGE", "keep + -ing · dream of -ing · generic the · make / do · spend time -ing · I think so · hardly · on / at / over · it's nice of you to"),
                        ("PRONUNCIATION", "weak forms: of, to, at; linking; intonation of short answers")])
    b.page(f"""{sec(1, "Warm-up: photo memory", "6 min")}
{sub("A", "One photo from each unit. Write the word. Then say one sentence about it with the language of that unit.", "6 min")}
<div class="bank">a charger · a crossword · a hot air balloon · a landline · a microwave · a router · a tunnel · a washing machine</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Example:</b> a crossword → <i>Grandma Lourdes will sit at the kitchen table and do a crossword every morning.</i></p>""",
    25, """<p>Photos A–H come from Units 61–68 (Unit 69 is in the listening). Push each unit's language: habits with <i>will / would / keep</i> (61); dreams with <i>dream of, can't wait to</i> (62); <i>the</i> for a type (<i>the microwave</i>) (63); <i>make or do</i> (64); <i>spend time -ing, it takes</i> (65); <i>I think so / I hope not</i> (66); <i>almost / hardly</i> (67); <i>on / at / over</i> (68).</p>""", cover=cover)

    b.extra("Review overview · 60 min", """
<table><tr><th>Stage</th><th>Time</th><th>Units</th><th>SB page</th></tr>
<tr><td>1 Warm-up: photo memory</td><td>6 min</td><td>61–68</td><td>1</td></tr>
<tr><td>2 Listening: Saturday dinner at the hostel</td><td>10 min</td><td>61–69</td><td>2</td></tr>
<tr><td>3 Grammar 1: habits, dreams, articles, make / do, time patterns</td><td>8 min</td><td>61–65</td><td>3</td></tr>
<tr><td>4 Grammar 2: correct Bruno's message</td><td>8 min</td><td>66–69</td><td>4</td></tr>
<tr><td>5 Vocabulary and word choice</td><td>7 min</td><td>61–69</td><td>5</td></tr>
<tr><td>6 Pronunciation and social English</td><td>8 min</td><td>65–69</td><td>6</td></tr>
<tr><td>7 Speaking: long turn and role-play</td><td>9 min</td><td>61–69</td><td>7</td></tr>
<tr><td>8 Reflect and homework</td><td>4 min</td><td>61–69</td><td>8</td></tr></table>
<div class="box"><h4>HOW THIS GUIDE WORKS</h4>Every page looks like the Student Book page with the same number. Your notes are in the <b>yellow box</b>; <span class="red">answers in red</span> are not in the Student Book. This is a review: don't teach everything again. Let the student work, then focus on the mistakes that come back. The Grammar reference pages of Units 61–69 are useful here.</div>
<div class="box sand"><h4>THE STORY SO FAR</h4>Saturday dinner in the hostel kitchen with Mrs. Lima (Vindemiatrix), Danny (Puck), Bruno (Fenrir) and Ana (Neural2-F). Bruno keeps leaving his plates in the sink (61). Mrs. Lima's new washing machine and robot vacuum (64). Grandma Lourdes says the microwave was the robot of her generation (63); Leo spent twenty minutes teaching her video calls, and now she calls Ana every evening (65). The internet company never called back, but Bruno's list on the fridge saved them; Pipoca has hardly touched a cable (68). Bruno finally tells Uncle Beto's news (the calls kept getting cut off in 67): Beto is coming to São Paulo next month and wants to take them to dinner; Bruno can't wait (62). Carol is coming for Christmas, but she speaks so fast that Ana can hardly follow her (67). Danny still dreams of sleeping in a hammock in the rainforest (62). Mrs. Lima takes a selfie: again only her forehead (69). Dialogues: Paula calls Danny (66, 67); Mrs. Lima on the phone with an agent (Charon) (68). There are no real-world facts in this review.</div>
<div class="box"><h4>THE TOP 5 MISTAKES TO WATCH</h4>1. <i>I use to wake up at six</i> → <b>I usually wake up</b>; <i>I dream to travel</i> → <b>dream of traveling</b>. 2. <i>The life is short</i> → <b>Life</b>; <i>make my homework</i> → <b>do</b>. 3. <i>I spend two hours to study</i> → <b>studying</b>; <i>I think yes</i> → <b>I think so</b>. 4. <i>I can't hardly hear</i> → <b>I can hardly hear</b>; <i>in the website</i> → <b>on</b>. 5. <i>Is difficult to…</i> → <b>It's difficult to…</b>; <i>nice for you</i> → <b>nice of you</b>.</div>
<div class="box"><h4>AUDIO</h4>Track R7.1 Saturday dinner at the hostel (natural and slow) · Track R7.2 Dictation: weak forms (6-second pauses) · Track R7.3 Two dialogues (correct versions)</div>""")

    # Page 2 - Listening
    topics = [("the dishes", True), ("a cooking robot", True), ("video calls", True), ("the Wi-Fi", True), ("Uncle Beto", True),
              ("Rafa's band", False), ("Carol's Christmas", True), ("the Amazon", True), ("a selfie", True)]
    tl = " &nbsp; ".join(f"☐ {t}{(' ' + R('✓')) if ok else ''}" for t, ok in topics)
    tf = [("Bruno keeps leaving his plates in the sink.", "T"), ("Lourdes says the microwave was the robot of her generation.", "T"),
          ("Leo spent two hours teaching Lourdes video calls.", "F: twenty minutes."), ("The internet company called Mrs. Lima back.", "F: it never called back."),
          ("Uncle Beto is coming to São Paulo next month.", "T"), ("Mrs. Lima thinks the selfie is perfect.", "F: \"It isn't.\"")]
    tfl = [f'<li value="{i+1}">{s} <b>T / F</b> {R(a)}</li>' for i, (s, a) in enumerate(tf)]
    find = [("keep / always + -ing (61)", "You're always saying that, and you keep leaving your plates…"), ("dream of / can't wait to (62)", "I've always dreamed of sleeping… / I can't wait to see him."),
            ("the + a type (63)", "the microwave was the robot of her generation"), ("make or do (64)", "Who's going to do the dishes? / I'll make the coffee."),
            ("spend time / have trouble + -ing (65)", "Leo spent twenty minutes teaching her… / she has trouble stopping"), ("so / not (66)", "I hope so! / I think so."),
            ("hardly (67)", "Pipoca has hardly touched a cable / I can hardly follow her"), ("on / over (68)", "the list on the fridge / over the last week"),
            ("it's + adjective + to / of (69)", "It's hard to take a good selfie… / It's kind of you to say that.")]
    fl = "".join(f"<li>{x} {R(y)}</li>" for x, y in find)
    b.page(f"""{sec(2, "Listening: Saturday dinner at the hostel", "10 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0">It's Saturday evening. Mrs. Lima, Danny, Bruno and Ana are having dinner in the hostel kitchen. Pipoca is waiting for food, of course.</p>
{audiocard(["R7.1 · NATURAL", "R7.1 · SLOW"])}</div><div style="width:40mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo('I')}" style="width:40mm;height:24mm;object-fit:cover;display:block"></div></div>
{sub("A", "Listen at natural speed. Which topics do they talk about? Check eight. One topic is extra.", "2 min", "R7.1")}
<p style="font-weight:600;font-size:8.8pt;line-height:1.6">{tl}</p>
{sub("B", "Listen again. True (T) or false (F)? Correct the false sentences.", "4 min")}
<div style="font-size:8.6pt">{twocol(tfl, 3)}</div>
{sub("C", "Find one example in the dialogue of each form. Use the audio script or listen again.", "4 min")}
<ol style="font-size:8.4pt;line-height:1.35;margin:0">{fl}</ol>""",
    20, """<p>A: the extra topic is <i>Rafa's band</i>. Bruno finally tells Uncle Beto's news here (the calls in Unit 67 kept getting cut off). C: let the student read the script (last page of this guide) or play the slow version and pause. Ask: <i>Who usually does the dishes in your home?</i></p>""")

    # Page 3 - Grammar 1
    def cho(items):
        return "".join(f"<li>{a} {ch(o, r_)}{e}</li>" for o, r_, a, e in items)
    hb = [(["keeps", "used to"], "keeps", "Bruno", " leaving his plates in the sink."), (["would", "was"], "would", "When Lourdes was young, she", " write letters every week.")]
    dr = [(["of", "to"], "of", "I've always dreamed", " sleeping in a hammock."), (["to", "for"], "to", "I can't wait", " see Uncle Beto.")]
    ar = [(["The microwave", "A microwave"], "The microwave", "", " changed the way people cook."), (["Life", "The life"], "Life", "", " is too short for bad coffee.")]
    md = [("Who's going to", "do", "the dishes tonight?"), ("I'll", "make", "the coffee."), ("Did you", "make", "a decision?"), ("I need to", "do", "the laundry.")]
    mdl = "".join(f'<li>{a} {A(v, "min-width:14mm")} {z}</li>' for a, v, z in md)
    tp = [("Leo needed twenty minutes to teach her. (It took)", "It took Leo twenty minutes to teach her."), ("Understanding fast speakers is difficult for Ana. (have trouble)", "Ana has trouble understanding fast speakers.")]
    tpl = "".join(f'<li><i>{d}</i> {A(i, "min-width:50mm")}</li>' for d, i in tp)
    b.page(f"""{sec(3, "Grammar 1: Units 61–65", "8 min")}
{sub("A", "Unit 61. Choose.", "1 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{cho(hb)}</ol>
{sub("B", "Unit 62. Choose.", "1 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{cho(dr)}</ol>
{sub("C", "Unit 63. Choose.", "1 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{cho(ar)}</ol>
{sub("D", "Unit 64. Complete with make or do.", "2 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0;columns:2;column-gap:5mm">{mdl}</ol>
{sub("E", "Unit 65. Rewrite with the words in brackets.", "2 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{tpl}</ol>
<div class="box sand"><h4>REMEMBER</h4><b>keep + -ing / be always + -ing</b> = annoying habits; <b>would</b> = past habits (actions only) · <b>dream of + -ing</b>; <b>can't wait to</b> + verb · no article for things in general (<i>Life, Technology</i>); <b>the</b> + singular noun for a type (<i>the microwave</i>) · <b>do</b> = work, jobs, housework; <b>make</b> = create or produce · <b>spend / waste time + -ing</b>; <b>have trouble + -ing</b>; <b>it takes</b> + person + time + <b>to</b>.</div>""",
    28, """<ol><li>A–E: ask the student to explain each choice. In C, <i>A microwave</i> is grammatically possible, but here we mean the invention in general.</li>
<li>After each section, ask one personal question with the same form: <i>What do you keep forgetting? What have you always dreamed of doing?</i></li></ol>""")

    # Page 4 - Grammar 2
    errs = [("can't hardly", "can hardly"), ("over the phone", "over the phone"), ("I hope yes", "I hope so"), ("in the internet", "on the internet"),
            ("in the end", "at the end"), ("Is easy", "It's easy"), ("for him", "of him"), ("Almost people", "Almost everyone")]
    def e(i):
        w, c = errs[i]
        return f"<u>{w}</u>" + (f" {R('→ ' + c)}" if T and w != c else (f" {R('✓')}" if T else ""))
    b.page(f"""{sec(4, "Grammar 2: Units 66–69", "8 min")}
{sub("A", "Bruno writes to Danny after the call. Eight words or phrases are underlined. Seven are wrong. Correct them.", "6 min")}
<div class="box" style="line-height:1.95;font-size:9pt">Hi Danny! Sorry about the call. I {e(0)} hear anything on the train. Uncle Beto told me everything {e(1)}: he's coming next month! Is your Saturday free? {e(2)}! He found a steakhouse {e(3)}, and it's {e(4)} of our street. {e(5)} to get there on foot. It was really nice {e(6)} to invite us. {e(7)} in my family love that place. See you later! Bruno</div>
{sub("B", "Units 66–69. Complete the sentences so they are true for you. Then tell your teacher.", "2 min")}
<ol style="line-height:1.35;font-size:8.9pt;margin:0"><li>"Will you travel this year?" "I…<div class="wline"></div></li><li>I hardly ever…<div class="wline"></div></li><li>Over the last year, I've…<div class="wline"></div></li><li>I find it hard to…<div class="wline"></div></li></ol>
<div class="box sand"><h4>REMEMBER</h4><b>I think so / I hope so / I'm afraid not</b> (never <i>yes / no</i>) · <b>hardly</b> is already negative: no <i>not</i> · <b>on</b> the phone / the internet / a website; <b>at</b> the end / the bottom / an address; <b>over</b> a period or by phone · English always needs a subject: <b>It's</b> easy to…; behavior adjectives + <b>of</b> + person.</div>""",
    22, """<ol><li>A: phrase 2 (<i>over the phone</i> = by phone) is correct. Phrase 8: <i>Most people</i> is also correct.</li>
<li>B: correct with the student, then ask follow-up questions in the same structures.</li></ol>""")

    # Page 5 - Vocabulary
    vw = [("a list of things you want to do before you die", "a bucket list"), ("manage to speak to someone on the phone", "get through"),
          ("not aware of recent changes or ideas", "out of touch"), ("old-fashioned and no longer useful", "outdated"),
          ("connect a machine to the electricity", "plug in"), ("delay doing something you should do", "put off"),
          ("talk louder", "speak up"), ("too proud of how you look", "vain"), ("messages that people leave when you don't answer", "voicemail")]
    order = [4, 7, 0, 6, 1, 8, 3, 5, 2]
    vcl = [f'<li value="{k+1}">{vw[i][0]} → {A(vw[i][1], "min-width:24mm")}</li>' for k, i in enumerate(order)]
    ff = [(["use to", "usually"], "usually", "I", " wake up at six."), (["of", "to"], "of", "I dream", " traveling around the world."),
          (["Life", "The life"], "Life", "", " is short."), (["make", "do"], "do", "I need to", " my homework."),
          (["studying", "to study"], "studying", "I spend two hours", " every day."), (["yes", "so"], "so", "\"Are you free?\" \"I think", ".\""),
          (["in", "on"], "on", "I saw it", " the website."), (["make", "take"], "take", "Can you", " a photo of us?")]
    ffl = "".join(f"<li>{a + ' ' if a else ''}{ch(o, r_)}{e2}</li>" for o, r_, a, e2 in ff)
    b.page(f"""{sec(5, "Vocabulary and word choice", "7 min")}
{sub("A", "Units 61–69. Write the word or phrase.", "3 min")}
<div class="bank">a bucket list · get through · out of touch · outdated · plug in · put off · speak up · vain · voicemail</div>
<div style="font-size:8.7pt">{twocol(vcl, 5)}</div>
{sub("B", "Watch out! Units 61–69. Choose the correct words.", "4 min")}
<ol style="line-height:1.75;font-size:8.9pt;margin:0;columns:2;column-gap:5mm">{ffl}</ol>
<div class="box sand"><h4>YOUR WORD BANK</h4>Choose five words from Units 61–69 that you want to use more. Write a personal sentence with each one in your notebook.</div>""",
    22, """<ol><li>A: after each word, ask a personal question: <i>What's on your bucket list? What do you always put off? Who in your family is a bit out of touch?</i></li>
<li>B: these come from the WATCH OUT boxes of Units 61–69.</li></ol>""")

    # Page 6 - Pronunciation and social English
    d1 = [("Danny", "Hello? <u>Who is speaking</u>?"), ("Paula", "Hi Danny. <u>I'm Paula</u>, from your Thursday group. Is this a good time?"),
          ("Danny", "<u>I think yes</u>. Sorry, <u>I didn't catch that</u>. Can you <u>speak more high</u>?"), ("Paula", "Sorry! I'm on the bus. I'll <u>return you</u> later.")]
    d2 = [("Agent", "Good morning. How can I help?"), ("Mrs. Lima", "I've been <u>in hold</u> for twenty minutes! My Wi-Fi stopped working <u>in Monday</u>."),
          ("Agent", "I'm sorry about that. Let me <u>transfer you</u> to technical support."), ("Mrs. Lima", "Thank you. But the chat <u>in your website</u> says you can help me right away.")]
    def dlg(ls):
        return "<br>".join(f"<b>{n}:</b> {t}" for n, t in ls)
    b.page(f"""{sec(6, "Pronunciation and social English", "8 min")}
{audiocard(["R7.2", "R7.3"])}
{sub("A", "Dictation. Listen and write the six sentences. Notice the weak forms and linking: keeps_leaving, dreamed of /əv/, took me_an_hour, nice of you to /əv jə tə/.", "4 min", "R7.2")}
<ol style="font-size:8.8pt;margin:0;line-height:1.3">{"".join(f"<li>{R(s) if T else '<div class=wline></div>'}</li>" for s in S72)}</ol>
{sub("B", "Each dialogue has mistakes (underlined; one in each dialogue is correct). Correct them. Then listen and check.", "4 min", "R7.3")}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 1</b><br>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 2</b><br>{dlg(d2)}</div></div>
<p class="small">{R("1: Who's this? · It's Paula · I think so · I didn't catch that ✓ · speak up · call you back — 2: on hold · on Monday · transfer you ✓ · on your website")}</p>""",
    28, """<ol><li>A: the track has a 6-second pause after each sentence; pause more if needed.</li>
<li>B: then role-play the dialogues with the student, with the cameras off; change roles and change the details (a different company, a different problem).</li></ol>""")

    # Page 7 - Speaking
    b.page(f"""{sec(7, "Speaking: long turn and role-play", "9 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE FROM UNITS 61–69</h4>
<table style="margin:0;font-size:8.4pt"><tr><th>habits and dreams</th><th>opinions</th><th>phone problems</th><th>customer service</th></tr>
<tr><td><i>I tend to… · I keep -ing · I've always dreamed of… · I can't wait to…</i></td><td><i>I find it a bit strange to… · It's (not) OK to… · Not everyone, of course. · It depends on…</i></td><td><i>I didn't catch that. · Can you speak up? · We keep getting cut off. · I'll call you back.</i></td><td><i>I've been on hold for… · Could you transfer me to…? · Can I have a reference number?</i></td></tr></table></div>
{sub("A", "Long turn. Choose one card. Prepare for one minute, then talk for two minutes.", "5 min")}
<div style="display:flex;gap:2mm;font-size:8.5pt;margin:.5mm 0">
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 1: A habit</b><br>a good or bad habit you have · how long you've had it · what you keep doing · a habit someone in your family would have</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 2: Your bucket list</b><br>two dreams · why · what you've done so far · what you can't wait to do · something that's not your thing</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 3: Technology in your family</b><br>a gadget you can't live without · who is out of touch · how much time you spend on your phone · selfies: OK or vain?</div></div>
{sub("B", "Role-play. Call a company: your teacher is the recorded voice, then the agent. Your problem: a new appliance doesn't work. But the call keeps breaking up! Change roles.", "4 min")}
<p style="margin:.3mm 0;font-size:8.6pt">{R("Teacher's card: read a short menu (For orders, press 1; for technical problems, press 2…). As the agent, ask what the appliance is used for and when it stopped working; pretend the call breaks up once, so the student uses phone-problem phrases. The student must leave with a solution and a reference number. Next round, the student is the agent. Cameras off.") if T else ""}</p>""",
    28, """<ol><li>A: let the student choose; note mistakes for the reflection on page 8. Fluency option (3-2-1): the same talk in 2 minutes, then in 1 minute.</li>
<li>B: combines Units 64, 66, 67 and 68. Keep it realistic, with the student's real appliances.</li></ol>""")

    # Page 8 - Reflect
    ck = [("61", "I can talk about good and bad habits, now and in the past, and plan to change one."), ("62", "I can talk about my dreams and plans, and react to other people's dreams."),
          ("63", "I can talk about predictions and inventions, and use articles for things in general."), ("64", "I can describe gadgets and appliances, say what they're for and talk about housework."),
          ("65", "I can compare generations and talk about how I spend my time."), ("66", "I can make and answer informal phone calls and write short text messages."),
          ("67", "I can deal with phone problems: a bad signal, a dead battery, a call that keeps getting cut off."), ("68", "I can talk about automated phone menus and get help from customer service."),
          ("69", "I can give my opinion about selfies, photos and modern trends.")]
    ckr = "".join(f"<tr><td><b>Unit {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in ck)
    b.page(f"""{sec(8, "Reflect and homework", "4 min")}
{sub("A", "How are you doing? Check one box for each line.", "1 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:15mm"></th><th>In English…</th><th style="width:15mm">Easy!</th><th style="width:15mm">Sometimes</th><th style="width:15mm">Not yet</th></tr>{ckr}</table>
{sub("B", "My language notes. Look at your notes from Units 61–69. Which mistake do you still make? What are your two goals for Units 71–79?", "2 min")}
{lines(3)}
{sub("C", "Homework: writing (100–150 words)", "1 min")}
<p style="margin:.3mm 0"><b>Technology and me.</b> Write about your phone, your gadgets and your habits: what you use every day, what annoys you and what you dream of changing. Use at least five of these: <i>keep + -ing · dream of · the + a type · make / do · spend time -ing · I think so / I hope not · hardly · on / at / over · it's + adjective + to</i>.</p>
{lines(6)}""",
    22, """<p>Compare this writing with the one from Review 6: is it longer, more accurate, more varied? Use the "Not yet" lines to plan extra practice before Unit 71.</p>""")

    def scr(lst):
        return "<br>".join(f"<b>{n}:</b> {t}" if n != "Narrator" else f"<i>{t}</i>" for n, t in lst)
    b.extra("Audio scripts", f"""
{sub("R7.1", "Saturday dinner at the hostel (natural and slow)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(SCRIPT)}</p>
{sub("R7.2", "Dictation: weak forms (6-second pauses)")}
<p style="font-size:8.6pt">{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S72))}</p>
{sub("R7.3", "Two dialogues (correct versions)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(S73)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 70 - Review 7")
