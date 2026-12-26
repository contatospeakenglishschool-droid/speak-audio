# Speak! Independence B2 - Unit 33 "Worry more, live longer" (all English) - lean format, B2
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
setup(band="B2 · UNIT 33", audio_json="audio_b2-unit-33.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-33"]
S281 = [x.split(": ", 1) for x in _r["33.1 In praise of a little worry"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["33.2 Repeat: negative adverbials"].split("\n")]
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

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("In praise of a little worry: headings · true, false or not given",
                      "inversion after negative adverbials", "Choose · rewrite · Use it (oral)",
                      "stress on the negative word (33.2) · compare two pictures · worrier and relaxed friend · discuss", "worry idioms · word building · writing: an essay", listen_label="Reading"),
        """JANUARY. DONA IRENE, a retired nurse from the English club, writes in the club newsletter in defense of worrying, after Bruno's knee injury. Comments come from BRUNO, FERNANDA and DANNY. EfL Upper 15 is the source topic; the text is original and gives a personal opinion, not research.""",
        """<i>Never I have</i>; inversion after <i>Not until</i> in the wrong clause; <i>No sooner… when</i> (use <i>than</i>); <i>preoccupied</i> used for <i>worried</i>.""",
        "Track 33.1 In praise of a little worry (read by Dona Irene; comments by Bruno, Fernanda and Danny; natural and slow) · Track 33.2 Repeat: negative adverbials"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("Leave me to worry", 1), ("Who came early", 2), ("Worry that protects", 3), ("Sleepless and useless", 4), ("A simple rule", 5), ("Final advice", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("Dona Irene worked as a nurse for more than thirty years.", "T"), ("Her relaxed patients usually arrived early.", "F: they often came months later"),
          ("She has scientific proof that worriers live longer.", "F: she says she cannot prove it"), ("Her husband recovered completely.", "NG"),
          ("When she can do nothing about a problem, she tells a friend.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: in praise of a little worry", "12 min")}
{audiocard(["33.1 · NATURAL", "33.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.65">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.32">{tfl}</ol>""",
    28, """<ol><li>Extra: <i>Underline the sentences that begin with a negative or Only. What happens to the word order?</i></li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.negative_inversion)

    # Page 4 - Practice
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
    card = ("You are very relaxed. You are leaving for a month abroad tomorrow: no travel insurance, passport not checked, no copy of your documents, and the dentist appointment you put off again. Defend yourself (\"It will be fine!\") but accept good advice.")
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

    # Homework
    idi = [("lose sleep over something", "worry so much that you sleep badly"), ("better safe than sorry", "it is wiser to be careful"), ("a weight off your mind", "a great relief"),
           ("cross that bridge when you come to it", "deal with a problem only if it happens"), ("make a mountain out of a molehill", "treat a small problem as a huge one"), ("keep an eye on something", "watch it carefully")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    nn = [("anxious (noun)", "anxiety"), ("safe (noun)", "safety"), ("prevent (noun)", "prevention"), ("aware (noun)", "awareness"), ("relieved (noun)", "relief"), ("careful (opposite adjective)", "careless")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Worry idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("Never I have seen it.", "Never have I seen it.", "invert."), ("I'm preoccupied about you.", "I'm worried about you.", "<i>preoccupied</i> = lost in thought."), ("I lost the sleep.", "I lost sleep.", "no <i>the</i>.")])}
{lean.writing_task(sub, "Write an essay: We worry too much nowadays. Do you agree? Give both sides and your opinion.", "Rarely does a day pass without something new to worry about. …", ["an introduction", "one paragraph for each side", "your opinion", "at least two inversions", "150–200 words"], "I can discuss worries and use inversion to add emphasis.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the essay, check the word order after each negative opening. Next class: Unit 34, At the gym.</p>""")

    b.extra("Audio script", f"""
{sub("33.1", "In praise of a little worry (natural and slow; Dona Irene; comments by Bruno, Fernanda and Danny)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("33.2", "Repeat: negative adverbials")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 33 - Worry more, live longer")
