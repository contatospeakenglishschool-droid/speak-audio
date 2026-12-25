# Speak! Independence B2 - Review 3 (Units 21-29), all English - review format (8 pages)
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"), os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
_se.SERIES = "Independence"
setup(band="B2 · REVIEW 3", audio_json="audio_b2-review-3.json", img_dir="img")

PHOTOS = [("A", "newspapers", "Unit 23"), ("B", "a bike", "Unit 25"), ("C", "a ballot box", "Unit 22"), ("D", "a dictionary", "Unit 28"),
          ("E", "a secret", "Unit 24"), ("F", "a discussion", "Unit 21"), ("G", "a cinema", "Unit 27"), ("H", "a television", "Unit 26")]
_r = json.load(open("roteiro.json"))["units"]["b2-review-3"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["R3.1 The last episode of the year"].split("\n")]
S12 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["R3.2 Dictation: linking and weak forms"].split("\n")]
S13 = [tuple(x.split(": ", 1)) for x in _r["R3.3 Dialogues"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def lines(n):
        return '<div class="wline"></div>' * n
    def cho(items):
        return "".join(f"<li>{a + ' ' if a else ''}{ch(o, r_)}{e}</li>" for o, r_, a, e in items)
    def rw(items, mm=60):
        return "".join(f'<li><i>{d}</i> {A(i, f"min-width:{mm}mm")}</li>' for d, i in items)

    cover = cover_html(T, "LEVEL B2 · REVIEW 3", "Review 3", "Units 21–29 · <b>opinions · elections · the media · truth · crime · television · films · English</b>",
                       [("YOU CAN", "check what you learned in Units 21–29 and see how far you have come"),
                        ("LANGUAGE", "Frankly · the decision to · is to vote · as if · some of whom · worried about · Furthermore · Been waiting?"),
                        ("PRONUNCIATION", "linking, weak forms and stress")])
    b.page(f"""{sec(1, "Warm-up: photo memory", "6 min")}
{sub("A", "One photo for each of Units 21–28. Write the word. Then say one sentence about it with the language of that unit.", "6 min")}
<div class="bank">a ballot box · a bike · a cinema · a dictionary · a discussion · newspapers · a secret · a television</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Example:</b> a discussion → <i>Personally, I enjoy a good discussion.</i></p>""",
        25, """<p>Push each unit's language: <i>Frankly, Apparently</i> (21); <i>the arrival of, a decision to</i> (22); headlines and <i>be to</i> (23); <i>as if, suppose, it's time</i> (24); <i>some of whom</i> (25); <i>a fan of, worried about</i> (26); present tenses for plots (27); <i>Furthermore, Despite</i> (28). Unit 29 is in the listening.</p>""", cover=cover)

    b.extra("Review overview · 60 min", """
<table><tr><th>Stage</th><th>Time</th><th>Units</th><th>SB page</th></tr>
<tr><td>1 Warm-up: photo memory</td><td>6 min</td><td>21–28</td><td>1</td></tr>
<tr><td>2 Listening: the last episode of the year</td><td>10 min</td><td>21–29</td><td>2</td></tr>
<tr><td>3 Grammar 1: comment adverbs, nominalization, headlines, unreal past</td><td>8 min</td><td>21–24</td><td>3</td></tr>
<tr><td>4 Grammar 2: correct Danny's email</td><td>8 min</td><td>25–29</td><td>4</td></tr>
<tr><td>5 Vocabulary and word choice</td><td>7 min</td><td>21–29</td><td>5</td></tr>
<tr><td>6 Pronunciation and social English</td><td>8 min</td><td>21–29</td><td>6</td></tr>
<tr><td>7 Speaking: long turn and role-play</td><td>9 min</td><td>21–29</td><td>7</td></tr>
<tr><td>8 Reflect and homework</td><td>4 min</td><td>21–29</td><td>8</td></tr></table>
<div class="box"><h4>HOW THIS GUIDE WORKS</h4>Every page looks like the Student Book page with the same number. Your notes are in the <b>yellow box</b>; <span class="red">answers in red</span> are not in the Student Book. This is a review: don't teach everything again. Let the student work, then focus on the mistakes that come back. The Grammar reference pages of Units 21–29 are useful here.</div>
<div class="box sand"><h4>THE STORY SO FAR</h4>It is the last Saturday of December. DANNY records the final episode of the year of his podcast, The Second Year, on the hostel roof with MRS. LIMA, president of the neighborhood association, FERNANDA and BRUNO. The street lights work, car-free Sunday goes to a vote in February, Bruno is training for the Chicago marathon next October, and Fernanda asks Danny the question he is not ready for: will he stay in Chicago?</div>
<div class="box"><h4>THE TOP 5 MISTAKES TO WATCH</h4>1. <i>It depends of</i> → <b>depends on</b>; <i>an increase of the fee</i> → <b>in the fee</b>. 2. <i>The news are</i> → <b>the news is</b>; <i>The police is</i> → <b>the police are</b>. 3. <i>as like if</i> → <b>as if</b>; <i>It's time we go</i> → <b>we went</b>. 4. <i>worth to watch</i> → <b>worth watching</b>; <i>The film passes in Rio</i> → <b>is set in</b>. 5. <i>despite of</i> → <b>despite</b>; <i>a stuff</i> → <b>some stuff</b>.</div>
<div class="box"><h4>AUDIO</h4>Track R3.1 The last episode of the year (natural and slow) · Track R3.2 Dictation: linking and weak forms (6-second pauses) · Track R3.3 Two dialogues (correct versions)</div>""")

    topics = [("the street lights", True), ("car-free Sunday", True), ("cameras", True), ("a bike", True), ("the English club", True),
              ("the rent", False), ("a TV soap", True), ("a marathon", True), ("staying in Chicago", True)]
    tl = " &nbsp; ".join(f"☐ {t}{(' ' + R('✓')) if ok else ''}" for t, ok in topics)
    tf = [("Danny expected a lot of people to be listening.", "F: he didn't expect anybody."), ("The street lights have been repaired.", "T"),
          ("Car-free Sunday has already been approved.", "F: the vote is in February."), ("A stranger stole Bruno's bike.", "F: the baker took it inside."),
          ("Dona Irene does her homework.", "T"), ("Bruno has been running almost every day.", "T")]
    tfl = [f'<li value="{i+1}">{s} <b>T / F</b> {R(a)}</li>' for i, (s, a) in enumerate(tf)]
    find = [("a comment adverb (21)", "Frankly · Apparently"), ("nominalization (22)", "The repair of the street lights"), ("be to (23)", "The association is to vote on it."),
            ("an unreal past (24)", "as if we lived · It's time you stopped"), ("a quantifier + whom (25)", "some of whom never miss a class"),
            ("an adjective + preposition (26)", "a question I'm not ready for"), ("a plot in the present (27)", "So this woman comes back…"),
            ("a formal linker (28)", "Furthermore"), ("a missing subject (29)", "Been running nearly every day.")]
    fl = "".join(f"<li>{x} {R(y)}</li>" for x, y in find)
    b.page(f"""{sec(2, "Listening: the last episode of the year", "10 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0">The end of December. Danny records the last episode of the year of his podcast, The Second Year.</p>
{audiocard(["R3.1 · NATURAL", "R3.1 · SLOW"])}</div><div style="width:40mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo('I')}" style="width:40mm;height:24mm;object-fit:cover;display:block"></div></div>
{sub("A", "Listen at natural speed. Which topics do they talk about? Check eight. One topic is extra.", "2 min", "R3.1")}
<p style="font-weight:600;font-size:8.8pt;line-height:1.6">{tl}</p>
{sub("B", "Listen again. True (T) or false (F)? Correct the false sentences.", "4 min")}
<div style="font-size:8.6pt">{twocol(tfl, 3)}</div>
{sub("C", "Find one example in the dialogue of each form.", "4 min")}
<ol style="font-size:8.4pt;line-height:1.5;margin:0">{fl}</ol>""",
        20, """<p>A: the extra topic is the rent. C: let the student read the script (last page of this guide) or play the slow version and pause. Ask: <i>What was the biggest change on your street this year?</i></p>""")

    q = [(["Luckily", "Lucky"], "Luckily", "", ", nobody was hurt."), (["Personally", "In person"], "Personally", "", ", I'd vote no."),
         (["arrival", "arrive"], "arrival", "The", " of the ballot box caused excitement."), (["in", "of"], "in", "There's been a sharp increase", " the fee.")]
    pf = [(["to ban", "banning to"], "to ban", "Headline: Hostel Owner", " Cars"), (["is to", "is for"], "is to", "The mayor", " visit the street in May."),
          (["owned", "owns"], "owned", "He acts as if he", " the whole street."), (["left", "will leave"], "left", "It's time we", ".")]
    pas = [("Somebody decided to close the street. It was popular. (The decision…)", "The decision to close the street was popular."),
           ("Headline: Pharmacist Loses Vote by Three (Write a full sentence.)", "The pharmacist has lost the vote by three."),
           ("Imagine I had a car. What would I do with it? (Suppose…)", "Suppose I had a car. What would I do with it?")]
    b.page(f"""{sec(3, "Grammar 1: Units 21–24", "8 min")}
{sub("A", "Units 21 and 22. Choose.", "2 min")}
<ol style="line-height:1.75;font-size:8.8pt;margin:0">{cho(q)}</ol>
{sub("B", "Units 23 and 24. Choose.", "2 min")}
<ol style="line-height:1.75;font-size:8.8pt;margin:0">{cho(pf)}</ol>
{sub("C", "Units 22–24. Rewrite.", "4 min")}
<ol style="line-height:1.9;font-size:8.8pt;margin:0">{rw(pas, 70)}</ol>
<div class="box sand"><h4>REMEMBER</h4><b>the arrival / increase of or in</b> + noun · headlines drop articles; <b>to</b> + verb = future · <b>be to</b> = official plan · <b>as if, it's time, suppose</b> + past form for unreal or present ideas.</div>""",
        28, """<ol><li>Ask the student to explain each choice and to say one personal example after each section: <i>It's time I…</i></li></ol>""")

    errs = [("some of them", "some of whom"), ("proud of", "proud of"), ("demand of", "demand for"), ("lost", "loses"),
            ("Furthermore", "Furthermore"), ("Despite of", "Despite"), ("worth to repeat", "worth repeating"), ("a stuff", "some stuff")]
    def e(i):
        w, c = errs[i]
        return f"<u>{w}</u>" + (f" {R('→ ' + c)}" if T and w != c else (f" {R('✓')}" if T else ""))
    b.page(f"""{sec(4, "Grammar 2: Units 25–29", "8 min")}
{sub("A", "Danny writes to Rita. Eight words or phrases are underlined. Six are wrong. Correct them.", "6 min")}
<div class="box" style="line-height:1.95;font-size:9pt">Hi Mom! Our club has fourteen students, {e(0)} never miss a class. I'm really {e(1)} them. There's even a {e(2)} a second group. Last week we saw a film in which a man goes home and {e(3)} his memory. The tickets were cheap. {e(4)}, the cinema was empty. {e(5)} the rain, Bruno runs every day. Chicago is a trip {e(6)}. Got to go, I have {e(7)} to do. Love, Danny</div>
{sub("B", "Units 24–28. Complete the sentences so they are true for you. Then tell your teacher.", "2 min")}
<ol style="line-height:1.35;font-size:8.9pt;margin:0"><li>It's time I…<div class="wline"></div></li><li>I have friends, some of whom…<div class="wline"></div></li><li>I'm not very keen on… because…<div class="wline"></div></li><li>Despite…, I…<div class="wline"></div></li></ol>
<div class="box sand"><h4>REMEMBER</h4><b>some / none / most of whom / which</b> · adjective or noun + its own preposition · plots in the <b>present</b> · <b>despite</b> + noun or -ing · in formal writing, don't drop words.</div>""",
        22, """<ol><li>A: phrases 2 (<i>proud of</i>) and 5 (<i>Furthermore</i>) are correct. <i>Got to go</i> is fine in a message to family (Unit 29).</li>
<li>B: correct with the student, then ask follow-up questions in the same structures.</li></ol>""")

    vw = [("the paper you vote with", "a ballot"), ("the title of a news story", "a headline"), ("a story that may not be true", "a rumor"),
          ("take something that isn't yours", "steal"), ("the last part of a series", "a finale"), ("tell the ending too soon", "spoil"),
          ("where and when a story happens", "the setting"), ("a word that connects ideas", "a linker"), ("the person who looks after the money", "a treasurer")]
    order = [4, 7, 0, 6, 1, 8, 3, 5, 2]
    vcl = [f'<li value="{k+1}">{vw[i][0]} → {A(vw[i][1], "min-width:24mm")}</li>' for k, i in enumerate(order)]
    ff = [(["on", "of"], "on", "It depends", " the weather."), (["made", "did"], "made", "We", " a decision."),
          (["is", "are"], "is", "The news", " bad."), (["as if", "like if"], "as if", "He talks", " he knew."),
          (["are", "is"], "are", "The police", " here."), (["watching", "to watch"], "watching", "It's worth", "."),
          (["is set", "passes"], "is set", "The film", " in Rio."), (["Despite", "Despite of"], "Despite", "", " the price, we went.")]
    b.page(f"""{sec(5, "Vocabulary and word choice", "7 min")}
{sub("A", "Units 21–29. Write the word or phrase.", "3 min")}
<div class="bank">a ballot · a finale · a headline · a linker · a rumor · the setting · spoil · steal · a treasurer</div>
<div style="font-size:8.7pt">{twocol(vcl, 5)}</div>
{sub("B", "Watch out! Choose the correct words.", "4 min")}
<ol style="line-height:1.75;font-size:8.9pt;margin:0;columns:2;column-gap:5mm">{cho(ff)}</ol>
<div class="box sand"><h4>YOUR WORD BANK</h4>Choose five words from Units 21–29 that you want to use more. Write a personal sentence with each one in your notebook.</div>""",
        22, """<ol><li>A: after each word, ask a personal question: <i>Who did you last vote for in a small election? What rumor have you heard?</i></li>
<li>B: these come from the WATCH OUT boxes of the units.</li></ol>""")

    d1 = [("Rita", "So who <u>won</u> the election?"), ("Danny", "Mrs. Lima. She <u>made</u> a great campaign."),
          ("Rita", "And <u>is</u> the police still looking for Bruno's bike?"), ("Danny", "No, the baker had it. It depends <u>of</u> who you ask."),
          ("Rita", "It's time you <u>come</u> home.")]
    d2 = [("Fernanda", "Is the film worth <u>to see</u>?"), ("Bruno", "Yes. It <u>passes</u> in Salvador."),
          ("Fernanda", "Don't tell me the <u>end</u>!"), ("Bruno", "<u>Despite of</u> the bad acting, I loved it."),
          ("Fernanda", "You talk as if you <u>were</u> a critic.")]
    def dlg(ls):
        return "<br>".join(f"<b>{n}:</b> {t}" for n, t in ls)
    b.page(f"""{sec(6, "Pronunciation and social English", "8 min")}
{audiocard(["R3.2", "R3.3"])}
{sub("A", "Dictation. Listen and write the six sentences. Notice the linking and weak forms: as_if, some_of, kind_of, at_least.", "4 min", "R3.2")}
<ol style="font-size:8.8pt;margin:0;line-height:1.3">{"".join(f"<li>{R(s) if T else '<div class=wline></div>'}</li>" for s in S12)}</ol>
{sub("B", "Each dialogue has mistakes (underlined; some underlined parts are correct). Correct them. Then listen and check.", "4 min", "R3.3")}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 1</b><br>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 2</b><br>{dlg(d2)}</div></div>
<p class="small">{R("1: won ✓ · ran · are · on · came — 2: seeing · is set · end ✓ · Despite · were ✓")}</p>""",
        28, """<ol><li>A: the track has a 6-second pause after each sentence; pause more if needed.</li>
<li>B: then act out the dialogues; change roles and details.</li></ol>""")

    b.page(f"""{sec(7, "Speaking: long turn and role-play", "9 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE FROM UNITS 21–29</h4>
<table style="margin:0;font-size:8.4pt"><tr><th>giving opinions</th><th>reacting to news</th><th>reviewing</th><th>chatting</th></tr>
<tr><td><i>Personally… · As I see it…</i></td><td><i>Apparently… · I doubt it. · Are you sure?</i></td><td><i>It's set in… · It's worth watching.</i></td><td><i>Kind of. · Sounds good. · Great, isn't it, this?</i></td></tr></table></div>
{sub("A", "Long turn. Choose one card. Prepare for one minute, then talk for two minutes.", "5 min")}
<div style="display:flex;gap:2mm;font-size:8.5pt;margin:.5mm 0">
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 1: My street</b><br>what has changed · a problem · a rule you would change · what you would do as president</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 2: In the news</b><br>a story you followed · the headline · what people said · what may not be true</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 3: On screen</b><br>a film or series · the setting and plot · your opinion · no spoilers!</div></div>
{sub("B", "Role-play. Your teacher has a podcast and interviews you about your year: news, a change where you live, something you watched and your plans. Then change roles.", "4 min")}
<p style="margin:.3mm 0;font-size:8.6pt">{R("Teacher's questions: What was your biggest change this year? Seen anything good lately? What if you could change one thing on your street?") if T else ""}</p>""",
        28, """<ol><li>A: let the student choose; note mistakes for the reflection on page 8. Fluency option (3-2-1): the same talk in 2 minutes, then in 1 minute.</li>
<li>B: combines Units 21, 24, 26, 27 and 29.</li></ol>""")

    ck = [("21", "I can give and defend an opinion."), ("22", "I can talk about elections in a more formal way."),
          ("23", "I can understand headlines."), ("24", "I can talk about rumors and unreal situations."),
          ("25", "I can report a crime and talk about groups of people."), ("26", "I can recommend or criticize a TV show."),
          ("27", "I can tell the plot of a film."), ("28", "I can make a case in formal English."), ("29", "I can follow and use relaxed spoken English.")]
    ckr = "".join(f"<tr><td><b>Unit {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in ck)
    b.page(f"""{sec(8, "Reflect and homework", "4 min")}
{sub("A", "How are you doing? Check one box for each line.", "1 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:15mm"></th><th>In English…</th><th style="width:15mm">Easy!</th><th style="width:15mm">Sometimes</th><th style="width:15mm">Not yet</th></tr>{ckr}</table>
{sub("B", "What can you do now that you couldn't do in Review 2? Which mistake do you still make? What are your two goals for the next block?", "2 min")}
{lines(3)}
{sub("C", "Homework: writing (150–200 words)", "1 min")}
<p style="margin:.3mm 0"><b>A post for the street newsletter.</b> "The year on my street": say what changed, give your opinion and what should happen next year. Use at least five of these: <i>Frankly · the decision to · is to · It's time · some of which · Furthermore · Despite…</i></p>
{lines(6)}""",
        22, """<p>Check organization (title, one paragraph per idea, a clear ending) and a semi-formal register. Use the "Not yet" lines and the student's two goals to plan the next block. Next class: Unit 31, Body language.</p>""")

    def scr(lst):
        return "<br>".join(f"<b>{n}:</b> {t}" if n != "Narrator" else f"<i>{t}</i>" for n, t in lst)
    b.extra("Audio scripts", f"""
{sub("R3.1", "The last episode of the year (natural and slow)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(SCRIPT)}</p>
{sub("R3.2", "Dictation: linking and weak forms (6-second pauses)")}
<p style="font-size:8.6pt">{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S12))}</p>
{sub("R3.3", "Two dialogues (correct versions)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 30 - Review 3")
