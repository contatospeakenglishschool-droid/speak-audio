# Speak! Independence B2 - Unit 38 "Optimism and pessimism" (all English) - lean format, B2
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
setup(band="B2 · UNIT 38", audio_json="audio_b2-unit-38.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-38"]
S281 = [x.split(": ", 1) for x in _r["38.1 Just in case"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["38.2 Repeat: probability"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 38", "Optimism and pessimism", "Half full or half empty? · <b>chances are, bound to, may well, unlikely to</b>",
                       [("YOU CAN", "make predictions and say how sure you are"),
                        ("LANGUAGE", "hopeful · cautious · chances are · bound to · may well · highly unlikely"),
                        ("PRONUNCIATION", "stress on the words that show how sure you are")])
    df = {"cautious": "careful to avoid risks", "cheerful": "happy and positive in the way you behave",
          "doubtful": "not sure that something is true or will happen", "gloomy": "expecting bad things; without hope",
          "hopeful": "believing that something good will happen", "optimist": "a person who expects the best",
          "pessimist": "a person who expects the worst", "realistic": "seeing things as they really are"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:28mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: half full or half empty?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Is this glass half full or half empty?", "Are you an optimist or a pessimist?", "Who is the most positive person you know?"], "START TALKING")}</div></div>
{sub("A", "Attitudes. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["When is it useful to be cautious?", "What makes you feel gloomy, and what makes you cheerful?", "Are you hopeful about next year? Why?"], "USE THE WORDS")}""",
    30, """<ol><li>Accept short opinions and ask for one example.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Just in case: who thinks what · complete the predictions",
                      "chances are, bound to, may well, unlikely to, there's no way", "Choose · rewrite · Predict (oral)",
                      "stress (38.2) · compare two pictures · role-play: optimist and pessimist · discussion", "optimism idioms · word building · writing: a report", listen_label="Listening"),
        """APRIL. The first car-free Sunday of the three-month trial is next weekend (not held yet). MRS. LIMA, FERNANDA and BRUNO paint signs and disagree about how it will go. DANNY is recording and hopes for a hundred listeners. Vocabulary to Go 38 is the source topic; the dialogue is original.""",
        """<i>It's probable that he comes</i>; <i>may well to</i>; <i>I doubt that not</i>; <i>chance to</i> for probability (the chance <i>of</i> + -ing); <i>pessimist</i> used as an adjective (say pessimistic).""",
        "Track 38.1 Just in case (Mrs. Lima, Fernanda and Bruno; natural and slow) · Track 38.2 Repeat: probability"))

    # Page 2 - Listening
    who = [("expects a great turnout.", "L"), ("is worried about the weather.", "F"), ("plans to exercise before joining in.", "B"),
           ("thinks a neighbor could be pleasantly surprised.", "L"), ("prefers to expect the worst.", "F"), ("didn't bring what he promised.", "D")]
    wl = "".join(f"<li>…{s} <b>L / F / B / D</b> {R(a)}</li>" for s, a in who)
    cp = [("Chances are, according to Fernanda, …", "they will be standing there alone"), ("There's bound to be …", "a soccer game (or a broken window)"),
          ("The baker is likely to …", "bring bread"), ("The chances of a hundred listeners …", "are slim")]
    cpl = "".join(f'<li>{s} {A(n, "min-width:70mm")}</li>' for s, n in cp)
    b.page(f"""{sec(2, "Listening: just in case", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Three people, one street party and two ways of seeing it.</p>
{sub("A", "Listen. Who? Mrs. Lima (L), Fernanda (F), Bruno (B) or Danny (D).", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{wl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["38.1 · NATURAL", "38.1 · SLOW"])}
{sub("B", "Listen again and complete the predictions.", "4 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.65">{cpl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Fernanda like being a pessimist? {A("if she is wrong, she gets a nice surprise", "min-width:60mm")}</p>
{talk(["Whose attitude is closer to yours?", "Who would you ask to write the invitations? Why?"])}""",
    30, """<ol><li>Play once without stopping: ask only who is positive and who is not.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.probability_expressions)

    # Page 4 - Practice
    ex = [(["bound", "likely"], "bound", "With those clouds, it's", "to rain. I'm certain."), (["Chances are", "Chances of"], "Chances are", "", "she'll be late."),
          (["may well", "may well to"], "may well", "He", "win."), (["unlikely", "improbable"], "unlikely", "They're highly", "to agree."),
          (["no way", "no chance to"], "no way", "There's", "I'm getting up at five."), (["to be", "being"], "to be", "There's bound", "a queue.")]
    exl = "".join(f"<li>{a}{' ' if a else ''}{ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    rw = [("I'm sure he'll forget. (bound)", "He's bound to forget."),
          ("She probably won't come. (unlikely)", "She's unlikely to come."),
          ("It's quite possible that prices will go up. (may well)", "Prices may well go up."),
          ("We will probably win. (chances)", "Chances are we'll win."),
          ("I don't think it will work. (doubt)", "I doubt it will work.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: how sure are you?", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite using the word in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["This time next year, chances are I…", "In twenty years, there's bound to be…", "There's no way I'll ever…"], "USE IT: MAKE YOUR PREDICTIONS ALOUD")}""",
    30, """<ol><li>A and B: check the verb form after each expression.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are a cheerful optimist. You want to open a café with your teacher next month. You have very little money and no experience, but you are sure it will be a success. Answer every doubt with a positive prediction.")
    b.page(f"""{sec(5, "Speaking: the optimist and the pessimist", "18 min")}
{audiocard(["38.2"])}
{sub("A", "Listen and repeat. Stress how sure you are: there's EVERy CHANCE.", "2 min", "38.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two streets. Which Sunday is more likely in April? What is bound to happen in each?", "5 min")}
<div class="box sand"><h4>AGREEING AND DOUBTING</h4><p style="margin:0;font-size:8.3pt"><i>You may well be right. · I doubt it. · I wouldn't count on it. · Look on the bright side. · Chances are it'll be fine. · Let's be realistic.</i></p></div>
{sub("C", "Role-play: a new business. Your teacher is the pessimist. Then change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Do optimists live better lives?", "3 min")}""",
    32, """<ol><li>C: listen for a variety of probability expressions, not only maybe.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("look on the bright side", "see the good part of a bad situation"), ("every cloud has a silver lining", "something good can come from something bad"), ("don't get your hopes up", "don't expect too much"),
           ("touch wood (knock on wood)", "said to keep your good luck"), ("the glass is half empty", "a negative way of seeing things"), ("a long shot", "something with little chance of success")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:58mm')}</li>" for k in order2)
    nn = [("optimist (adjective)", "optimistic"), ("pessimist (noun for the attitude)", "pessimism"), ("hope (opposite adjective)", "hopeless"), ("likely (noun)", "likelihood"), ("predict (noun)", "prediction"), ("certain (opposite)", "uncertain")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:22mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Hope and doubt. Match: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("It's probable that she comes.", "She's likely to come.", "more natural."), ("He is a pessimist person.", "He is a pessimistic person.", "adjective."), ("There's a chance to rain.", "There's a chance of rain.", "<i>of</i>.")])}
{lean.writing_task(sub, "Write a short report: how will your neighborhood or city change in the next ten years?", "The aim of this report is to predict how … is likely to change.", ["a title and headings", "one positive prediction", "one negative prediction", "four probability expressions", "150–200 words"], "I can make predictions and say how likely things are.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the report, check formal style (avoid <i>there's no way</i>). Next class: Unit 39, Phrasal verbs with get.</p>""")

    b.extra("Audio script", f"""
{sub("38.1", "Just in case (natural and slow; Mrs. Lima, Fernanda and Bruno)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("38.2", "Repeat: probability")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 38 - Optimism and pessimism")
