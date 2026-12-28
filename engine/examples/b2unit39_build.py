# Speak! Independence B2 - Unit 39 "Phrasal verbs with get" (all English) - lean format, B2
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
setup(band="B2 · UNIT 39", audio_json="audio_b2-unit-39.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-39"]
S281 = [x.split(": ", 1) for x in _r["39.1 Sixty-two and counting"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["39.2 Repeat: get"].split("\n")]
_t = json.load(open("text.json"))
TITLE, INTRO, PARAS, COMMENTS = _t["TITLE"], _t["INTRO"], _t["PARAS"], _t["COMMENTS"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def gap(w, mm=24):
        return R(w) if T else f'<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:{mm}mm">&nbsp;</span>'

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B2 · UNIT 39", "Phrasal verbs with get", "A wet Sunday on our street · <b>up, out, over, through, on, away, across</b>",
                       [("YOU CAN", "tell the story of a day using phrasal verbs with get"),
                        ("LANGUAGE", "get up · get over · get through · get on with · get across · get away with"),
                        ("PRONUNCIATION", "stress on the particle")])
    df = {"get along": "have a friendly relationship", "get around to": "finally find time to do something",
          "get away": "go on vacation or escape", "get back": "return",
          "get by": "manage with what you have", "get off": "leave a bus, train or plane",
          "get rid of": "throw away or give away", "get together": "meet socially"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:28mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: how do you get going?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What time do you get up? Is it easy?", "What do you do on a rainy Sunday?", "Which verbs with get do you already know?"], "START TALKING")}</div></div>
{sub("A", "Get. Read the definitions and write the phrasal verbs.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Who do you get along with best?", "What is something you never get around to?", "How often do you get together with old friends?"], "USE THE WORDS")}""",
    30, """<ol><li>Accept any correct verb with get in the first questions.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Sixty-two and counting: headings · true, false or not given",
                      "particle meanings and word order", "Choose · rewrite · Use it (oral)",
                      "particle stress (39.2) · compare two pictures · tell a bad morning · discuss", "get idioms · particles · writing: an informal email", listen_label="Reading"),
        """APRIL. The first car-free Sunday of the trial takes place. It rains early, then clears; about sixty neighbors come. A van and one family have problems. MR. NOGUEIRA criticizes but says he will bring chairs next month. Two more Sundays to go. Vocabulary to Go 33 is the source topic; the text is original.""",
        """<i>get over of</i>; <i>get out it</i> (get it out); <i>get on well someone</i>; <i>wake up</i> and <i>get up</i> confused; <i>get down the bus</i> (get off).""",
        "Track 39.1 Sixty-two and counting (read by Danny; comments by Fernanda, Bruno and Mrs. Lima; natural and slow) · Track 39.2 Repeat: get"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .6mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .3mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("A very bad start", 1), ("A table in the road", 2), ("The street fills up", 3), ("Not quite perfect", 4), ("The man with the notebook", 5), ("Hard to explain", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("Danny went back to bed.", "F: he nearly did"), ("Mrs. Lima was worried about the rain.", "F: she was not bothered"),
          ("It stopped raining during the morning.", "T"), ("The van driver was angry.", "NG"),
          ("Mr. Nogueira plans to come next month.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: sixty-two and counting", "12 min")}
{audiocard(["39.1 · NATURAL", "39.1 · SLOW"])}
<h4 style="margin:.5mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:7.8pt;line-height:1.26">{text}</div>
<div class="box" style="margin:.5mm 0;font-size:7.6pt;line-height:1.2">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8pt;line-height:1.55">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8pt;line-height:1.28">{tfl}</ol>""",
    28, """<ol><li>Extra: <i>Underline every phrasal verb with get. Which ones can you guess from the particle?</i></li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.get_particles)

    # Page 4 - Practice
    ex = [(["up", "over"], "over", "It took me a week to get", "the flu."), (["through", "across"], "through", "I can't get", "all this work today."),
          (["on", "off"], "off", "Get", "the bus at the next stop."), (["away with", "over with"], "away with", "He copied the answers and got", "it."),
          (["out of", "off of"], "out of", "She always gets", "washing the dishes."), (["across", "along"], "across", "I couldn't get my point", ".")]
    exl = "".join(f"<li>{a} {ch(o, r_)}{'' if e == '.' else ' '}{e}</li>" for o, r_, a, e in ex)
    rw = [("I have never recovered from the surprise. (got over)", "I have never got over the surprise."),
          ("Please continue with your work. (get on)", "Please get on with your work."),
          ("I don't earn much, but I manage. (get by)", "I don't earn much, but I get by."),
          ("I want to throw away this old sofa. (get rid)", "I want to get rid of this old sofa."),
          ("I couldn't remove the key from the lock. (get it)", "I couldn't get it out of the lock.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: get what?", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite using the words in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["It takes me a long time to get over…", "I'd love to get rid of…", "I never get around to…"], "USE IT: FINISH THE SENTENCES ALOUD")}""",
    30, """<ol><li>B: check the word order with pronouns.</li></ol>""")

    # Page 5 - Speaking
    card = ("Tell your student about a terrible morning: you got up late, you couldn't get the car out, you got on the wrong bus, you got off in the rain, and you still got to work in time for a meeting that was canceled.")
    b.page(f"""{sec(5, "Speaking: what a morning!", "18 min")}
{audiocard(["39.2"])}
{sub("A", "Listen and repeat. Stress the particle: get OVER, got THROUGH.", "2 min", "39.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two streets. How do people get along there? Which would you like to live in?", "5 min")}
<div class="box sand"><h4>REACTING TO A STORY</h4><p style="margin:0;font-size:8.3pt"><i>You're kidding! · How did you get through it? · Did you get there in the end? · I'd never get over it. · At least you got home.</i></p></div>
{sub("C", "Tell your teacher about a day when everything went wrong. Use five verbs with get. Then listen and react to their story.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Should more streets be closed to cars?", "3 min")}""",
    32, """<ol><li>C: note the verbs with get the student uses correctly and praise them.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("get cold feet", "become too nervous to do something"), ("get the hang of", "learn how to do something"), ("get on someone's nerves", "annoy someone"),
           ("get a move on", "hurry up"), ("get your act together", "start behaving in an organized way"), ("get the wrong end of the stick", "misunderstand something")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:56mm')}</li>" for k in order2)
    st = [("I couldn't get", "through", "to him on the phone."), ("How are you getting", "on", "with the new job?"), ("They got", "back", "from the beach late."),
          ("She got", "up", "early to study."), ("We get", "together", "every Friday."), ("Get", "out", "of the car, please.")]
    stl = "".join(f"<li>{a} {A(p, 'min-width:14mm')} {e}</li>" for a, p, e in st)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Get idioms. Match: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
{sub("B", "Write the particle: back · on · out · through · together · up.", "")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{stl}</ol>
{lean.watch_out([("I got down the bus.", "I got off the bus.", "buses and trains."), ("I wake up and stay in bed.", "I wake up, then I get up.", "two actions."), ("I get on well him.", "I get on well with him.", "<i>with</i>.")])}
{lean.writing_task(sub, "Write an email to a friend abroad about an event in your street or town that had problems but went well.", "You'll never guess what we got up to last weekend…", ["a greeting and an ending", "what went wrong", "how you got through it", "five verbs with get", "150–200 words"], "I can tell the story of a day using phrasal verbs with get.", words="150–200")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. In the email, check informal style and word order. Next class: Review 4 (Units 31–39).</p>""")

    b.extra("Audio script", f"""
{sub("39.1", "Sixty-two and counting (natural and slow; Danny; comments by Fernanda, Bruno and Mrs. Lima)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("39.2", "Repeat: get")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 39 - Phrasal verbs with get")
