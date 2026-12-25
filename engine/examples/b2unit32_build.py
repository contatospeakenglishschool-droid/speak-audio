# Speak! Independence B2 - Unit 32 "Health and lifestyle" (all English) - lean format, B2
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
setup(band="B2 · UNIT 32", audio_json="audio_b2-unit-32.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-32"]
S281 = [x.split(": ", 1) for x in _r["32.1 Too much, too soon"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["32.2 Repeat: conditionals"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 32", "Health and lifestyle", "Habits, injuries and good advice · <b>if it weren't for, but for</b>",
                       [("YOU CAN", "talk about your habits and say what would be different but for one thing"),
                        ("LANGUAGE", "check-up · injury · sedentary · if it weren't for · but for"),
                        ("PRONUNCIATION", "contractions in conditionals: I'd have")])
    df = {"a balanced diet": "food of different kinds in the right amounts", "a check-up": "a routine visit to a doctor",
          "an injury": "damage to a part of your body", "dehydrated": "without enough water in your body",
          "overdo it": "do something too much", "sedentary": "spending most of the day sitting down",
          "stamina": "the energy to keep doing something for a long time", "warm up": "do gentle exercise before harder exercise"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:24mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: how healthy are you?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How much do you move on a normal day?", "Which healthy habit is the hardest to keep?", "Have you ever started something too fast?"], "START TALKING")}</div></div>
{sub("A", "Health words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["When did you last have a check-up?", "Is your job sedentary?", "What makes you overdo it?"], "USE THE WORDS")}""",
    30, """<ol><li>Ask only about habits the student is happy to share; health can be personal.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Too much, too soon: true or false · who says it? · infer",
                      "if it weren't for, but for, conditionals review", "Choose · rewrite · Use it (oral)",
                      "contractions (32.2) · compare two pictures · role-play: health coach · discussion", "health idioms · word building · writing: a report", listen_label="Listening"),
        """JANUARY. BRUNO has run too far, too fast and hurt his knee. DONA IRENE, a retired nurse from the English club, gives him advice; DANNY comments from the side. EfL Upper 16 is the source topic; the dialogue is original.""",
        """<i>If it wouldn't be for</i>; <i>if I would have known</i>; <i>make exercise</i> (do); <i>do a diet</i> (go on a diet); <i>I'm with pain</i> (I'm in pain).""",
        "Track 32.1 Too much, too soon (Dona Irene, Bruno and Danny; natural and slow) · Track 32.2 Repeat: conditionals"))

    # Page 2 - Listening
    tf = [("Bruno ran twelve kilometers yesterday.", "T"), ("He slept well before the run.", "F: about five hours"), ("He had a big breakfast.", "F: only coffee"),
          ("Dona Irene says he must see a doctor today.", "F: if it still hurts next week"), ("The marathon is in October.", "T"), ("Danny sleeps eight hours a night.", "F: because of his podcast")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("Rest for a few days.", "Dona Irene"), ("I'd have done fifteen.", "Bruno"), ("You wouldn't be limping now.", "Danny"), ("I'd be rich.", "Dona Irene"), ("I'd stop worrying about Chicago.", "Bruno")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:36mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: too much, too soon", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">A Monday morning. Bruno is on the hostel steps with one shoe off.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["32.1 · NATURAL", "32.1 · SLOW"])}
{sub("B", "Listen again. Who says it? Dona Irene, Bruno or Danny?", "4 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Dona Irene mention Bruno's pride? {A("she thinks he wants to do too much to look strong", "min-width:60mm")}</p>
{talk(["Do you take advice about your health easily?", "What would you have told Bruno?"])}""",
    30, """<ol><li>Play once without stopping: ask only what the problem is.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.but_for_conditionals)

    # Page 4 - Practice
    ex = [(["weren't", "wouldn't be"], "weren't", "If it", "for my dog, I'd never walk."), (["had", "would have"], "had", "If I", "known, I'd have rested."),
          (["But for", "Unless"], "But for", "", "your help, I'd have quit."), (["be", "have been"], "be", "If I'd slept, I wouldn't", "tired now."),
          (["hadn't been", "wasn't"], "hadn't been", "If it", "for the coach, she'd have overdone it."), (["would", "will"], "would", "If he were careful, he", "have warmed up yesterday.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    rw = [("I have a sedentary job, so I'm not fit. (If it weren't for…)", "If it weren't for my sedentary job, I'd be fit."),
          ("My friend pushed me, so I finished. (If it hadn't been for…)", "If it hadn't been for my friend, I wouldn't have finished."),
          ("The rain stopped us from running. (But for…)", "But for the rain, we would have run."),
          ("I didn't warm up, so my leg hurts. (If I…)", "If I had warmed up, my leg wouldn't hurt."),
          ("Coffee is the only reason I'm awake. (If it weren't for…)", "If it weren't for coffee, I wouldn't be awake.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: but for that…", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite. Start with the words in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["Finish: If it weren't for my phone, …", "Finish: But for my family, …", "Finish: If I had started earlier, …"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: check the time of each sentence before the student writes.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are the client. You work twelve hours a day, sleep five, skip lunch and want to run ten kilometers next month. You reject the first piece of advice (no time, too expensive, too boring) and accept a realistic plan.")
    b.page(f"""{sec(5, "Speaking: the health coach", "18 min")}
{audiocard(["32.2"])}
{sub("A", "Listen and repeat. Keep the contractions short: I'd, I'd have, wouldn't.", "2 min", "32.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two lifestyles. What might these people's days be like? What would have to change?", "5 min")}
<div class="box sand"><h4>GIVING ADVICE GENTLY</h4><p style="margin:0;font-size:8.3pt"><i>Have you thought about…? · If I were you, I'd… · It might be worth…-ing · How would you feel about…? · Let's start small.</i></p></div>
{sub("C", "You are a health coach and your teacher is your client. Ask about habits, then agree on a plan. Change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Whose job is our health: ours, our employer's or the government's?", "3 min")}""",
    32, """<ol><li>C: listen for at least two conditionals.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("under the weather", "feeling a little ill"), ("fit as a fiddle", "very healthy"), ("on the mend", "getting better after an illness"),
           ("run down", "tired and weak from too much work"), ("in good shape", "in good physical condition"), ("take it easy", "relax and not work too hard")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    nn = [("healthy (noun)", "health"), ("strong (noun)", "strength"), ("weigh (noun)", "weight"), ("breathe (noun)", "breath"), ("injure (noun)", "injury"), ("tired (noun)", "tiredness")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Health idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I need to make more exercise.", "I need to do more exercise.", "<i>do</i> exercise."), ("I'm doing a diet.", "I'm on a diet.", "<i>go / be on</i> a diet."), ("I'm with a pain in my knee.", "My knee hurts.", "natural English.")])}
{lean.writing_task(sub, "Your company or building wants people to live more healthily. Write a report: the current habits, the main problems and your recommendations.", "The aim of this report is to look at…", ["a title and headings", "facts from your own experience", "two recommendations", "one sentence with but for or if it weren't for", "150–200 words"], "I can talk about health habits and say what would be different but for one thing.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the report, check the headings and the conditionals. Next class: Unit 33.</p>""")

    b.extra("Audio script", f"""
{sub("32.1", "Too much, too soon (natural and slow; Dona Irene, Bruno and Danny)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("32.2", "Repeat: conditionals")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 32 - Health and lifestyle")
