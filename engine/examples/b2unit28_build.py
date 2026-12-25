# Speak! Independence B2 - Unit 28 "English Mania" (all English) - lean format, B2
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
setup(band="B2 · UNIT 28", audio_json="audio_b2-unit-28.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-28"]
S281 = [x.split(": ", 1) for x in _r["28.1 English on our street"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["28.2 Repeat: formal linkers"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 28", "English Mania", "Why people learn languages · <b>formal linkers</b>",
                       [("YOU CAN", "discuss why and how people learn English and link ideas in formal writing"),
                        ("LANGUAGE", "fluent · accent · furthermore · nevertheless · consequently · despite"),
                        ("PRONUNCIATION", "pausing after a linker")])
    df = {"accent": "the way of pronouncing that shows where you are from", "bilingual": "able to speak two languages very well",
          "confidence": "the feeling that you can do something", "fluent": "able to speak easily and smoothly",
          "lingua franca": "a language used between people with different first languages", "memorize": "learn something so you remember it exactly",
          "mother tongue": "the first language you learn", "translate": "change words from one language into another"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:24mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: why English?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Why did you start learning English?", "Where do you meet English in a normal day?", "What is the hardest part for you?"], "START TALKING")}</div></div>
{sub("A", "Language words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Is it important to lose your accent?", "Will translating apps end language classes?", "Which language would you learn next?"], "USE THE WORDS")}""",
    30, """<ol><li>A good moment to review the student's goals: write down their answer to the first question.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("English on our street: headings · true, false or not given",
                      "formal linkers: addition, contrast, result", "Choose and join · rewrite · Use it (oral)",
                      "pausing (28.2) · compare two pictures · propose a course · debate", "language idioms · word building · writing: an essay", listen_label="Reading"),
        """DECEMBER. MRS. LIMA, as president, proposed a free Saturday English club in the hostel's back room. DANNY teaches it; fourteen neighbors have joined, among them the baker, DONA IRENE and MR. NOGUEIRA. EfL Upper 5 is the source topic; the article is original and the numbers belong to the story.""",
        """<i>despite of</i>; <i>although… but</i>; <i>in other hand</i>; <i>pretend to learn</i> (intend); linkers used with only a comma between two sentences.""",
        "Track 28.1 English on our street (reporter; comments by Dona Irene, Mr. Nogueira and Danny; natural and slow) · Track 28.2 Repeat: formal linkers"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("Saturday surprise", 1), ("Different motives", 2), ("A practical method", 3), ("Doubts", 4), ("A side effect", 5), ("Looking ahead", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("The club was Danny's idea.", "F: the president proposed it"), ("Dona Irene joined to get a job.", "F: to understand songs"),
          ("The teacher is not formally qualified.", "T"), ("The classes are held twice a week.", "NG"), ("Members have become more confident.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: English on our street", "12 min")}
{audiocard(["28.1 · NATURAL", "28.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.65">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.32">{tfl}</ol>""",
    28, """<ol><li>Extra: <i>Circle the linkers and say if they add, contrast or show a result.</i></li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.formal_markers)

    # Page 4 - Practice
    ex = [(["Furthermore", "Nevertheless"], "Nevertheless", "The course is short.", ", it is very useful."), (["Consequently", "However"], "Consequently", "He practiced daily.", ", he improved fast."),
          (["Despite", "Although"], "Despite", "", "the noise, we finished the lesson."), (["Despite", "Although"], "Although", "", "she was nervous, she spoke."),
          (["whereas", "therefore"], "whereas", "I like reading,", "my brother prefers films."), (["Moreover", "Instead"], "Moreover", "The class is free.", ", it is close to home.")]
    exl = "".join(f"<li>{a} {ch(o, r_)}{'' if e.startswith(',') else ' '}{e}</li>" for o, r_, a, e in ex)
    rw = [("English is difficult, but I enjoy it. (Although)", "Although English is difficult, I enjoy it."),
          ("It was raining, but they came. (Despite)", "Despite the rain, they came."),
          ("The app is free. It is also easy. (In addition to)", "In addition to being free, the app is easy."),
          ("I missed classes, so I forgot a lot. (Consequently)", "I missed classes. Consequently, I forgot a lot."),
          ("I study a lot. I still make mistakes. (Nevertheless)", "I study a lot. Nevertheless, I still make mistakes.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: link it up", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite with the linker in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["Finish: Although English is everywhere, …", "Finish: I don't study every day. Nevertheless, …", "Finish: More people travel. Consequently, …"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: accept other correct versions; check the punctuation orally.</li></ol>""")

    # Page 5 - Speaking
    card = ("You manage the budget. You like the idea but doubt it: Who will teach? What will it cost? Why not use an app? Ask for one advantage, one risk and how to measure success. Then accept or refuse, with reasons.")
    b.page(f"""{sec(5, "Speaking: pitch a language club", "18 min")}
{audiocard(["28.2"])}
{sub("A", "Listen and repeat. Pause after the linker.", "2 min", "28.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which is the better way to learn a language?", "5 min")}
<div class="box sand"><h4>MAKING A CASE</h4><p style="margin:0;font-size:8.3pt"><i>First of all,… · Furthermore,… · Admittedly,… Nevertheless,… · As a result,… · Overall, I believe…</i></p></div>
{sub("C", "Propose a language club for your workplace or building. Your teacher controls the budget.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Does everyone need English?", "3 min")}""",
    32, """<ol><li>C: listen for at least three different linkers.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("pick up a language", "learn it naturally, without classes"), ("brush up on", "improve something you have partly forgotten"), ("on the tip of my tongue", "almost remembered, but not quite"),
           ("get the hang of", "learn how to do something"), ("lost in translation", "with the meaning changed or gone"), ("break the ice", "start a conversation between strangers")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    nn = [("pronounce (noun)", "pronunciation"), ("fluent (noun)", "fluency"), ("confident (noun)", "confidence"), ("translate (person)", "translator"), ("improve (noun)", "improvement"), ("know (noun)", "knowledge")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Language idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("despite of the price", "despite the price", "no <i>of</i>."), ("Although…, but…", "Although…, …", "one linker is enough."), ("In other hand", "On the other hand", "fixed phrase.")])}
{lean.writing_task(sub, "Should English be compulsory for adults who work with the public? Write an essay: introduction, arguments on both sides and your conclusion.", "English has become the language of travel and business. Consequently, …", ["clear paragraphs", "four different formal linkers", "both sides of the question", "a conclusion with your opinion", "150–200 words"], "I can discuss why people learn English and link ideas formally.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the essay, check linkers and punctuation. Next class: Unit 29.</p>""")

    b.extra("Audio script", f"""
{sub("28.1", "English on our street (natural and slow; reporter; comments by Dona Irene, Mr. Nogueira and Danny)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("28.2", "Repeat: formal linkers")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 28 - English Mania")
