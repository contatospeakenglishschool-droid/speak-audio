# Speak! Independence B2 - Unit 03 "A changing world" (all English) - lean format, B2
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"),
           os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
import grammar_ref
_se.SERIES = "Independence"
import lean
from lean import talk
setup(band="B2 · UNIT 03", audio_json="audio_b2-unit-03.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-03"]
S032 = [x.split(": ", 1)[1] for x in _r["03.2 Repeat: weak have and had"].split("\n")]
_t = json.load(open("text.json"))
TITLE, INTRO, PARAS, COMMENTS = _t["TITLE"], _t["INTRO"], _t["PARAS"], _t["COMMENTS"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def lines(n):
        return '<div class="wline"></div>' * n
    def gap(w, mm=24):
        return R(w) if T else f'<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:{mm}mm">&nbsp;</span>'

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B2 · UNIT 03", "A changing world", "Change over time · <b>the perfect aspect: present, past and future perfect</b>",
                       [("YOU CAN", "talk about how places, technology and people have changed, and look back from different points in time"),
                        ("LANGUAGE", "adapt · beyond recognition · breakthrough · die out · drastic · keep up with · obsolete · a thing of the past · take precautions · remain in good health · come round"),
                        ("PRONUNCIATION", "weak forms of have and had (he'd already had · he'll have spent)")])
    df = {"adapt": "change to suit a new situation", "beyond recognition": "so changed that you can't recognize it", "breakthrough": "an important new discovery",
          "die out": "disappear completely", "drastic": "extreme and sudden", "keep up with": "stay at the same level as something that is changing",
          "obsolete": "no longer used because something newer exists", "a thing of the past": "something that doesn't exist anymore"}
    words = sorted(df, key=lambda w: w[2:] if w.startswith("a ") else w)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:26mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: then and now", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What has changed most in your city in the last twenty years?", "What did people use every day when you were a child that nobody uses now?", "Do you find it easy to keep up with new technology?"], "START TALKING")}</div></div>
{sub("A", "Words for change. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Name something that has become obsolete in your home.", "Which part of your city has changed beyond recognition?", "What was the biggest breakthrough of your lifetime?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: the Linguahouse warm-up asked about changes in one region of the world; we made it personal (the student's city and life).</li>
<li>A: <i>beyond recognition</i> and <i>a thing of the past</i> come from the Linguahouse vocabulary; the other words are extra B2 words for change. They return in the reading.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: why is it mentioned? · true, false or not given · find the words",
                      "the perfect aspect across tenses (present, past and future perfect; simple and continuous)", "Tomás's life story · Nadia's book · Use it (oral)",
                      "weak have / had (03.2) · then and now · role-play: Nadia interviews Tomás · long turn: the biggest change", "health collocations · word building · writing: my town, then and now", "Reading"),
        """The Linguahouse lesson is built on a real news story (a man who woke up after many years in a coma and found his country changed) and on short biographies of real inventors. We don't use real people or unverified facts, so we wrote an original reading instead. TOMÁS, the hermit Danny stayed with in Patagonia (B1 Unit 29: 25 years alone by a lake, no TV, no smartphone), comes to São Paulo for a medical check-up after slipping on the ice. Danny's blog tells how he finds the world changed: screens on the plane, too many products in the supermarket, paying without cash. Some things haven't changed (people still moan about traffic and prices). Mrs. Lima cooks fish and turns off the TV; Bruno teaches him to make a video call; the doctor says he is in excellent health; he takes a selfie with Pipoca. Comments: Nadia (wants to interview him for her book), Bruno, Mrs. Lima. The real biographies became a fictional life story of Tomás and a paragraph about Nadia (page 4).""",
        """Present simple for duration up to now (<i>He lives here for 25 years</i>); past simple where the past perfect shows an earlier action (<i>When the plane landed, he already had his first shock</i>); future simple with <i>by</i> (<i>By Friday I will finish</i>).""",
        "Track 03.1 A hermit in the big city (Danny reads his blog; comments by Nadia, Bruno and Mrs. Lima; natural and slow) · Track 03.2 Repeat: weak have and had"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    why = [("the people on the plane (P2)", "they were all looking at screens; nobody was talking"), ("the young man at the counter (P3)", "he was surprised when Tomás tried to pay with cash"),
           ("moaning (P4)", "it's an example of something that hasn't changed"), ("the TV in the kitchen (P5)", "Mrs. Lima turned it off to make Tomás feel at home")]
    whyl = "".join(f"<li>{x} {A(y, 'min-width:30mm')}</li>" for x, y in why)
    tf = [("Tomás came to São Paulo for a medical reason.", "T"), ("Mrs. Lima cooked meat for him every night.", "F: fish"),
          ("Tomás stopped in Buenos Aires on his way to São Paulo.", "NG"), ("After Bruno's lesson, Tomás wanted to buy a phone.", "F: he didn't want one"),
          ("Nadia would like to write about Tomás.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    fw = [("be careful to avoid a problem (P1)", "take precautions"), ("it confuses me completely (P3)", "it makes my head spin"),
          ("complaining (P4)", "moaning"), ("made a very big effort (P5)", "went to great lengths")]
    fwl = "".join(f"<li>{d} {A(w, 'min-width:24mm')}</li>" for d, w in fw)
    b.page(f"""{sec(2, "Reading: a hermit in the big city", "12 min")}
<div class="box" style="margin:0 0 .5mm;font-size:7.8pt;line-height:1.3"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
<div class="box sand" style="margin:0 0 .5mm;font-size:7.7pt;line-height:1.28"><h4 style="margin-bottom:.5mm">COMMENTS</h4>{com}</div>
{audiocard(["03.1 · NATURAL", "03.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("A", "Why does Danny mention…?", "3 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0">{whyl}</ol></div><div style="flex:1.15">
{sub("B", "True, false or not given?", "3 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0">{tfl}</ol></div></div>
{sub("C", "Find the words.", "2 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0;columns:2;column-gap:5mm">{fwl}</ol>""",
    26, """<ol><li>Before reading, remind the student who Tomás is (B1 Unit 29) and ask: <i>What would surprise you most after 25 years away from cities?</i> Let the student read silently first; the audio is optional support. B: NG = not given.</li>
<li>Then ask the student to underline every perfect form (present, past and future). There are at least eight; they come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.perfect_aspect)

    # Page 4 - Practice
    bio = [("work", "had been working", "in an office in Buenos Aires for almost twenty years when he decided to leave."),
           ("save", "had saved", "enough money to buy a small cabin by the time he left."),
           ("live", "has lived / has been living", "by a lake in Patagonia since then."),
           ("never / own", "has never owned", "a smartphone."),
           ("spend", "will have spent", "ten days in São Paulo by the time he flies home."),
           ("live", "will have been living", "by the lake for twenty-six years next year.")]
    biol = "".join(f"<li>He {gap(a, 30)} ({v}) {z}</li>" for v, a, z in bio)
    nd = [(["has been traveling", "had been traveling"], "had been traveling", "Before she came to Brazil, Nadia {} alone for three months."),
          (["has been working", "will have been working"], "has been working", "She {} on her book since last year."),
          (["will finish", "will have finished"], "will have finished", "By the end of the year, she {} the first draft."),
          (["has already read", "had already read"], "has already read", "Her editor {} two chapters, and she loves them."),
          (["has just come", "had just come"], "had just come", "When Nadia arrived at the hostel, Danny {} back from a tour.")]
    ndl = "".join(f"<li>{s.format(ch(o, a))}</li>" for o, a, s in nd)
    b.page(f"""{sec(4, "Practice: looking back from now, then and later", "10 min")}
{sub("A", "Tomás's life story. Complete with the correct perfect form of the verbs.", "4 min")}
<ol style="line-height:1.75;font-size:8.5pt;margin:0">{biol}</ol>
{sub("B", "Nadia's book. Choose the correct form.", "3 min")}
<ol style="line-height:1.65;font-size:8.5pt;margin:0">{ndl}</ol>
{talk(["How long have you been studying English?", "What had you already done by the time you were eighteen?", "What has become a thing of the past in your life?", "What will you have done by the end of this year?", "By this time next year, how long will you have been living in your home?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A replaces the Linguahouse biographies of real inventors. Item 3: both forms are correct (<i>live</i> is a state-like verb with duration). Ask the student to mark each point in time on a timeline.</li>
<li>B: item 1 looks back from a past moment (her arrival), so the past perfect continuous.</li>
<li>Use it: push for full answers with the perfect form in the question.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are Nadia, a travel writer. Interview Tomás for your book. Ask: How long had you been working in Buenos Aires when you left? Why did you leave? What have you been doing by the lake all these years? "
            "What had you imagined São Paulo would be like? What has surprised you most this week? What will you have learned by the time you go home? Would you ever live in a city again? Follow up on every answer.")
    topics = ["phones and communication", "shopping and money", "work and studying", "travel and transportation", "your neighborhood"]
    topl = "".join(f"<tr><td>{p}</td><td></td><td></td></tr>" for p in topics)
    b.page(f"""{sec(5, "Speaking: then and now", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: TALKING ABOUT CHANGE</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>describing change</th><th>comparing then and now</th><th>reacting</th></tr>
<tr><td><i>It's changed beyond recognition. · Things have gotten much better / worse. · … has become a thing of the past.</i></td><td><i>When I was younger, … whereas these days … · It used to be …, but now … · I remember when …</i></td><td><i>Personally, I miss … · I can't imagine going back to … · It's progress, I guess.</i></td></tr></table></div>
{audiocard(["03.2"])}
{sub("A", "Listen and repeat. Notice the weak forms of have and had.", "2 min", "03.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S032))}</p>
{sub("B", "Then and now. Take notes, then compare with your teacher. What has changed most? Is it better or worse?", "6 min")}
<table style="font-size:8.2pt;margin:.5mm 0"><tr><th style="width:42mm">topic</th><th>twenty years ago</th><th>now</th></tr>{topl}</table>
{sub("C", "Role-play. You are Tomás. Your teacher is Nadia and interviews you for her book.", "5 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Long turn (1 minute to plan, 2 minutes to talk): What has been the biggest change in your life so far, and how will it have changed you ten years from now?", "3 min")}""",
    34, """<ol><li>B comes from the Linguahouse talking point about major changes. Tell your own version too, so it becomes a real conversation.</li>
<li>C: the student uses the reading and their imagination. Notice the perfect forms in the questions and expect them in the answers.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    gv = [("After the accident, he fell into a", "coma", "for two weeks."), ("When she", "came round", "after the operation, she asked for coffee."),
          ("My great-grandmother", "remained", "in good health until she was ninety-five."), ("The doctors", "gave", "him three years to live, but he lived for twenty more."),
          ("A man in my building suffered a", "heart attack", "while running, but he's fine now."), ("If you go hiking alone, take", "precautions", ": tell someone where you're going.")]
    gvl = "".join(f"<li>{a} {gap(w, 24)}{'' if z.startswith(':') else ' '}{z}</li>" for a, w, z in gv)
    gbank = sorted(w for _, w, _ in gv)
    wb = [("recognize", "recognition", "The city center has changed beyond ___."), ("develop", "development", "There's a lot of new ___ near the river."),
          ("improve", "improvement", "The new subway line is a big ___."), ("technology", "technological", "We live in a time of fast ___ change."),
          ("predict", "unpredictable", "The future is completely ___."), ("modern", "modernize", "The old station needs to ___ its trains.")]
    wbl = "".join(f"<li>({v}) {p.replace('___', gap(n, 22))}</li>" for v, n, p in wb)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Health collocations. Complete the sentences: " + " · ".join(gbank) + ".", "")}
<ol style="line-height:1.55;font-size:8.5pt;margin:0">{gvl}</ol></div>{img('C', 30, 22)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: WORDS FOR CHANGE</h4>
<ol style="line-height:1.6;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{wbl}</ol></div>
{lean.watch_out([("I live here since 2020.", "I've lived here since 2020.", "duration up to now = present perfect."), ("It has changed beyond recognize.", "It has changed beyond recognition.", "a noun after <i>beyond</i>."), ("By next year, I will finish my course.", "By next year, I will have finished my course.", "<i>by</i> + a future point = future perfect.")])}
{lean.writing_task(sub, "Write a blog post: “My town, then and now.” Describe how a place you know has changed in the last ten or twenty years, what has improved, what you miss, and what you think it will have become ten years from now.", "When I was a child, my street…", ["a title and an engaging first sentence", "at least one present, one past and one future perfect", "what is better and what you miss", "two words from this unit", "150–200 words"], "I can talk about how places, technology and people have changed, and look back from different points in time.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. A comes from the Linguahouse health collocations, in new original sentences. Read the blog post at home and choose two mistakes to discuss in class. Next class: Unit 04, Wildlife.</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Danny:</b> {TITLE}. {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("03.1", "A hermit in the big city (natural and slow; Danny, Nadia, Bruno and Mrs. Lima)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("03.2", "Repeat: weak have and had")}
<p>{" · ".join(S032)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 03 - A changing world")
