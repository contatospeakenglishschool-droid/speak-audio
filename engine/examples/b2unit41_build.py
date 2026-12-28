# Speak! Independence B2 - Unit 41 "Describing a recipe" (all English) - lean format, B2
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
setup(band="B2 · UNIT 41", audio_json="audio_b2-unit-41.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-41"]
S411 = [x.split(": ", 1) for x in _r["41.1 Spanish omelet night"].split("\n")]
S412 = [x.split(": ", 1)[1] for x in _r["41.2 Repeat: time clauses"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 41", "Describing a recipe", "Spanish omelet night · <b>once washed, after slicing, when cooked</b>",
                       [("YOU CAN", "explain a recipe clearly, step by step"),
                        ("LANGUAGE", "peel · chop · beat · drain · once washed · after slicing · when cooked"),
                        ("PRONUNCIATION", "a short pause after the time clause")])
    df = {"beat": "mix eggs quickly with a fork", "chop": "cut food into small pieces",
          "drain": "take the liquid away from food", "fry": "cook in hot oil",
          "peel": "take the skin off a fruit or vegetable", "season": "add salt, pepper or spices",
          "simmer": "cook gently, just below boiling", "stir": "move food around with a spoon"}
    words = sorted(df)
    order = [4, 1, 6, 2, 7, 0, 5, 3]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:24mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what can you cook?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What can you make with eggs and potatoes?", "Who cooks in your home?", "What is the one dish you never get wrong?"], "START TALKING")}</div></div>
{sub("A", "In the kitchen. Read the definitions and write the verbs.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which of these jobs do you enjoy, and which do you hate?", "What do you usually fry, and what do you let simmer?", "What was your last kitchen disaster?"], "USE THE WORDS")}""",
    30, """<ol><li>Mime two or three verbs and let the student name them.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Spanish omelet night: order the steps · complete the tips",
                      "once + past participle, before / after / while + -ing, when cooked, having drained", "Choose · rewrite · Routines (oral)",
                      "pauses (41.2) · compare two pictures · role-play: a recipe on the phone · discussion", "food idioms · word building · writing: a recipe", listen_label="Listening"),
        """MAY. The second Sunday of the car-free trial is in two days. MRS. LIMA teaches DANNY to make a Spanish omelet; BRUNO watches. Danny turns it over and half of it falls on the floor. English for Life 18 is the source topic; the dialogue is original.""",
        """<i>Once peel</i>; <i>after to mix</i>; a different subject in the two parts (<i>While frying, the phone rang</i>); <i>cooker</i> for a person who cooks (say cook).""",
        "Track 41.1 Spanish omelet night (Mrs. Lima, Danny and Bruno; natural and slow) · Track 41.2 Repeat: time clauses"))

    # Page 2 - Listening
    steps = [("Drain the potatoes and keep the oil.", "4"), ("Heat the oil and test it with one slice.", "2"), ("Turn the omelet over with a plate.", "6"),
             ("Peel, slice and dry the potatoes.", "1"), ("Mix the potatoes with the eggs and wait.", "5"), ("Add the chopped onion.", "3")]
    stl = "".join(f'<div style="margin:0">{A(n, "min-width:9mm")} {s}</div>' for s, n in steps)
    cp = [("If the potatoes are wet, …", "the oil jumps"), ("The oil is ready when you see …", "small bubbles"),
          ("The potatoes are cooked when …", "they break easily with a fork"), ("The secret is to …", "let the potatoes rest in the egg for five minutes")]
    cpl = "".join(f'<li>{s} {A(n, "min-width:70mm")}</li>' for s, n in cp)
    b.page(f"""{sec(2, "Listening: Spanish omelet night", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Five ingredients, one teacher and a nervous student.</p>
{sub("A", "Listen and number the steps 1–6.", "4 min")}
<div style="font-size:8.3pt;line-height:1.6">{stl}</div></div>{img('B', 38, 26)}</div>
{audiocard(["41.1 · NATURAL", "41.1 · SLOW"])}
{sub("B", "Listen again and complete Mrs. Lima's tips.", "4 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.65">{cpl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> What goes wrong, and what does Danny have to do? {A("half falls on the floor; he has to buy six more eggs", "min-width:60mm")}</p>
{talk(["Who taught you to cook, if anyone?", "Are you a patient student in the kitchen? Why?"])}""",
    30, """<ol><li>Before playing, ask the student to guess the five ingredients.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.reduced_time_clauses)

    # Page 4 - Practice
    ex = [(["boiled", "boiling"], "boiled", "Once", ", the eggs are easy to peel."), (["mixing", "mixed"], "mixing", "After", "the flour, add the milk."),
          (["to serve", "serving"], "serving", "Taste the soup before", "it."), (["heated", "heating"], "heated", "When", ", butter melts quickly."),
          (["chopping", "chopped"], "chopping", "I always cry while", "onions."), (["Having finished", "Have finished"], "Having finished", "", "dinner, he did the dishes.")]
    exl = "".join(f"<li>{a}{' ' if a else ''}{ch(o, r_)}{'' if e.startswith(',') else ' '}{e}</li>" for o, r_, a, e in ex)
    rw = [("Once the potatoes are peeled, slice them.", "Once peeled, slice the potatoes."),
          ("After you beat the eggs, add salt.", "After beating the eggs, add salt."),
          ("Before you fry the onion, chop it.", "Before frying the onion, chop it."),
          ("When it is cooked, the rice should be soft.", "When cooked, the rice should be soft."),
          ("After I had eaten, I felt sleepy. (having)", "Having eaten, I felt sleepy.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: step by step", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite with a shorter time clause.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["Before going to bed, I usually…", "After finishing work, I…", "While cooking, I like…"], "USE IT: YOUR ROUTINES ALOUD")}""",
    30, """<ol><li>A and B: check participle or -ing: is something done to it, or does somebody do it?</li></ol>""")

    # Page 5 - Speaking
    card = ("You have guests in an hour and you can't cook. Call your friend and ask for a simple recipe. You are very nervous. Ask: How long does it take? How do I know it is ready? What if I don't have that ingredient?")
    b.page(f"""{sec(5, "Speaking: a recipe on the phone", "18 min")}
{audiocard(["41.2"])}
{sub("A", "Listen and repeat. Pause after the time clause: once WASHED, / they need PEELing.", "2 min", "41.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S412))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two ways of having dinner. Which is better for a busy week? And for a birthday?", "5 min")}
<div class="box sand"><h4>GIVING INSTRUCTIONS</h4><p style="margin:0;font-size:8.3pt"><i>First of all, … · Once that's done, … · Keep an eye on… · Turn the heat down. · Leave it to simmer. · That's the secret.</i></p></div>
{sub("C", "Role-play: help! Your teacher has guests coming. Explain a recipe you know.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Should everybody know how to cook?", "3 min")}""",
    32, """<ol><li>C: play the nervous friend and interrupt. Listen for at least four time clauses.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("a piece of cake", "something very easy"), ("a recipe for disaster", "a plan that will surely go wrong"), ("spill the beans", "tell a secret"),
           ("take it with a pinch of salt", "don't believe it completely"), ("in a nutshell", "in very few words"), ("too many cooks spoil the broth", "too many people make a job worse")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:58mm')}</li>" for k in order2)
    nn = [("boil (adjective)", "boiled"), ("mix (noun)", "mixture"), ("taste (adjective)", "tasty"), ("heat (verb: make hot again)", "reheat"), ("bake (person)", "baker"), ("cooked (opposite)", "raw")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:22mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Food idioms. Match: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("Once peel, slice them.", "Once peeled, slice them.", "participle."), ("After to mix, add salt.", "After mixing, add salt.", "-ing."), ("My father is a good cooker.", "My father is a good cook.", "a cooker is a stove.")])}
{lean.writing_task(sub, "Write a recipe for a friend who can't cook. Choose a dish from any country.", "This is the easiest way to make … . Once you have tried it, …", ["a title and the ingredients", "the steps in order", "four reduced time clauses", "one warning and one secret tip", "150–200 words"], "I can explain a recipe clearly, step by step.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the recipe, check the subject of each reduced clause. Next class: Unit 42, Talking about food.</p>""")

    b.extra("Audio script", f"""
{sub("41.1", "Spanish omelet night (natural and slow; Mrs. Lima, Danny and Bruno)")}
<div style="line-height:1.15;font-size:7.6pt">{"".join(f"<p style='margin:.3mm 0'><b>{n}:</b> {t}</p>" for n, t in S411)}</div>
{sub("41.2", "Repeat: time clauses")}
<p>{" · ".join(S412)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 41 - Describing a recipe")
