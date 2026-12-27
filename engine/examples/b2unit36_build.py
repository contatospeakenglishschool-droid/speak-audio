# Speak! Independence B2 - Unit 36 "Challenges" (all English) - lean format, B2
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
setup(band="B2 · UNIT 36", audio_json="audio_b2-unit-36.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-36"]
S281 = [x.split(": ", 1) for x in _r["36.1 Never say never"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["36.2 Repeat: concession"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 36", "Challenges", "Hard things worth doing · <b>however hard, whatever, much as, even so</b>",
                       [("YOU CAN", "talk about challenges and say what will not stop you"),
                        ("LANGUAGE", "achieve · give up · overcome · whatever · however + adjective · much as · even so"),
                        ("PRONUNCIATION", "stress on how and -ever in concession")])
    df = {"achieve": "succeed in doing something after an effort", "deadline": "the last day to finish something",
          "give up": "stop trying", "goal": "something you want to do or get", "overcome": "beat a problem or a fear",
          "setback": "a problem that stops your progress for a while", "struggle": "try very hard to do something difficult",
          "willpower": "the strength to control what you do"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:28mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what was hard for you?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What is the hardest thing you have ever done?", "Do you enjoy a challenge or avoid it?", "What would you like to achieve this year?"], "START TALKING")}</div></div>
{sub("A", "Challenges. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["When did you last want to give up?", "Do deadlines help you or stress you?", "Is willpower something we can train?"], "USE THE WORDS")}""",
    30, """<ol><li>Let the student choose how personal to be.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Never say never: who says it · complete the ideas",
                      "-ever words, however + adjective, much as, even so", "Choose · rewrite · Finish it (oral)",
                      "stress (36.2) · compare two pictures · role-play: talk me out of giving up · discussion", "challenge idioms · word building · writing: an opinion essay", listen_label="Listening"),
        """LATE FEBRUARY. DANNY records a podcast episode about challenges. BRUNO talks about the Chicago marathon (October) and his knee; MRS. LIMA, president of the neighborhood association, talks about pleasing people, the car-free Sunday vote next week (result not known yet) and how the hostel started. Source topic: English for Life Upper-intermediate 14; the dialogue is original.""",
        """<i>however I am tired</i>; <i>no matter it is</i>; <i>whatever will happen</i>; <i>give up of</i>; <i>superate</i> (say overcome).""",
        "Track 36.1 Never say never (Danny, Bruno and Mrs. Lima; natural and slow) · Track 36.2 Repeat: concession"))

    # Page 2 - Listening
    who = [("finds the start very hard but carries on.", "B"), ("has made a promise about an injury.", "B"), ("finds that people can't all attend.", "L"),
           ("thinks disagreement can be useful.", "L"), ("began a business with very little.", "L"), ("wants a bigger audience.", "D")]
    wl = "".join(f"<li>…{s} <b>B / L / D</b> {R(a)}</li>" for s, a in who)
    cp = [("Whatever Bruno does, …", "the first two kilometers are horrible"), ("No matter how close the race is, …", "he won't run on an injury"),
          ("However much Mrs. Lima explains, …", "Mr. Nogueira asks about the cameras"), ("Small as the first hostel was, …", "it paid for the second bed")]
    cpl = "".join(f'<li>{s} {A(n, "min-width:70mm")}</li>' for s, n in cp)
    b.page(f"""{sec(2, "Listening: never say never", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Danny's podcast: two guests and one difficult subject.</p>
{sub("A", "Listen. Who is it? Bruno (B), Mrs. Lima (L) or Danny (D).", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{wl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["36.1 · NATURAL", "36.1 · SLOW"])}
{sub("B", "Listen again and complete the ideas.", "4 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.65">{cpl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> What is Mrs. Lima's real opinion of Mr. Nogueira? {A("he is difficult, but careful and useful to her", "min-width:60mm")}</p>
{talk(["Whose challenge is the hardest? Why?", "Who has helped you by disagreeing with you?"])}""",
    30, """<ol><li>Play once without stopping: ask only what each person's challenge is.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.concession_ever)

    # Page 4 - Practice
    ex = [(["Whatever", "However"], "Whatever", "", "she says, I'm going."), (["However", "Whatever"], "However", "", "cold it is, he swims."),
          (["Whoever", "Whichever"], "Whichever", "", "of the two routes you take, it's steep."), (["Much as", "Even so"], "Much as", "", "I like him, I can't agree."),
          (["Even so", "Much as"], "Even so", "It rained all day.", ", we had fun."), (["though", "even"], "though", "Tired", "she was, she finished.")]
    exl = "".join(f"<li>{a} {ch(o, r_)}{'' if e.startswith(',') else ' '}{e}</li>" for o, r_, a, e in ex)
    rw = [("It doesn't matter where you go, you'll find problems. (Wherever…)", "Wherever you go, you'll find problems."),
          ("The exam is very difficult, but I'll take it. (However…)", "However difficult the exam is, I'll take it."),
          ("I practice a lot, but I still make mistakes. (However much…)", "However much I practice, I still make mistakes."),
          ("Although I admire her, I think she's wrong. (Much as…)", "Much as I admire her, I think she's wrong."),
          ("The flat is small, but we love it. (Small as…)", "Small as the flat is, we love it.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: it doesn't matter", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite using the words in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["However busy I am, I always…", "Much as I like my job, …", "Whatever happens this year, …"], "USE IT: FINISH THE SENTENCES ALOUD")}""",
    30, """<ol><li>B: check the word order after however (adjective before the subject).</li></ol>""")

    # Page 5 - Speaking
    card = ("You want to give up studying English. You have no time, you keep forgetting words, you feel shy when you speak and a test went badly. Find a problem with every piece of advice, but let your teacher convince you in the end.")
    b.page(f"""{sec(5, "Speaking: don't give up", "18 min")}
{audiocard(["36.2"])}
{sub("A", "Listen and repeat. Stress how and -ever: howEVer TIRED I am.", "2 min", "36.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two challenges. What makes people carry on? Which is harder for you?", "5 min")}
<div class="box sand"><h4>KEEP GOING</h4><p style="margin:0;font-size:8.3pt"><i>Whatever you do, don't… · However hard it feels, … · I see what you mean. Even so, … · No matter how slowly you go, … · Why not start with…?</i></p></div>
{sub("C", "Talk your teacher out of giving something up. Then change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Is it ever right to give up?", "3 min")}""",
    32, """<ol><li>C: listen for However + adjective and Even so.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("an uphill battle", "something very difficult to win"), ("bite off more than you can chew", "try to do too much"), ("go the extra mile", "do more than is expected"),
           ("hang in there", "don't give up"), ("in at the deep end", "starting something hard without preparation"), ("back to square one", "back at the beginning")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:58mm')}</li>" for k in order2)
    nn = [("achieve (noun)", "achievement"), ("determined (noun)", "determination"), ("succeed (adjective)", "successful"), ("persist (noun)", "persistence"), ("challenge (adjective)", "challenging"), ("fail (noun)", "failure")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Challenge idioms. Match: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("However I try, I can't.", "However much I try, I can't.", "needs <i>much</i>."), ("I gave up of running.", "I gave up running.", "no <i>of</i>."), ("I superated my fear.", "I overcame my fear.", "no such word.")])}
{lean.writing_task(sub, "Opinion essay: “Failing teaches us more than succeeding.” Do you agree?", "Many people are afraid of failure. However, …", ["an introduction and a conclusion", "two reasons with examples", "one opposite view", "two concession forms", "150–200 words"], "I can talk about challenges and use concession to defend my view.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the essay, check the concession forms and paragraphing. Next class: Unit 37, Success and failure.</p>""")

    b.extra("Audio script", f"""
{sub("36.1", "Never say never (natural and slow; Danny, Bruno and Mrs. Lima)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("36.2", "Repeat: concession")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 36 - Challenges")
