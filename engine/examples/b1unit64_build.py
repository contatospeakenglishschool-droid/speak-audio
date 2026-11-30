# Speak! Progress B1 - Unit 64 "Gadgets and appliances" (all English) - lean B1 format
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"),
           os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
import grammar_ref
_se.SERIES = "Progress"
import lean
from lean import talk
setup(band="B1 · UNIT 64", audio_json="audio_b1-unit-64.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-64"]
S641 = [l.split(": ", 1) for l in _r["64.1 At the appliance store"].split("\n")]
S642 = [x.split(": ", 1)[1] for x in _r["64.2 Repeat: stress in compound nouns"].split("\n")]




def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def lines(n):
        return '<div class="wline"></div>' * n

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B1 · UNIT 64", "Gadgets and appliances", "Machines at home and what they do · <b>do the laundry · make a noise · It's used for…</b>",
                       [("YOU CAN", "describe gadgets and appliances, say what they're for and talk about housework"),
                        ("LANGUAGE", "blender · freezer · iron · plug in · charge · run on batteries · It's used for -ing · make or do"),
                        ("PRONUNCIATION", "stress in compound nouns: WASHing machine, CAN opener")])
    rooms = [("In the kitchen", "a blender · a dishwasher · a freezer · an oven · a toaster"), ("In the laundry room", "an iron · a vacuum cleaner · a washing machine"),
             ("In the living room", "a flat-screen TV · a sound system")]
    rl = "".join(f'<tr><td style="width:34mm"><b>{r}</b></td><td>{R(a) if T else lines(1)}</td></tr>' for r, a in rooms)
    b.page(f"""{sec(1, "Warm-up: machines at home", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Look at the photo. Do you use a toaster? What do you usually have for breakfast?", "Which machine in your home do you use most?", "Which appliance broke last in your home? What happened?"], "START TALKING")}</div></div>
{sub("A", "Where do you usually find these appliances? Write them in the table.", "3 min")}
<div class="bank">a blender · a dishwasher · a flat-screen TV · a freezer · an iron · an oven · a sound system · a toaster · a vacuum cleaner · a washing machine</div>
<table style="font-size:8.6pt;margin:.5mm 0">{rl}</table>
{talk(["Rank the ten appliances from 1 (most necessary) to 10 (least necessary). Explain your top three.", "Which one could you live without?", "Is there an appliance you want to buy?"], "RANK AND EXPLAIN")}""",
    30, """<ol><li>A comes from the Linguahouse classification and ranking. Some appliances can go in two rooms (an iron in the bedroom, a freezer in the laundry room): accept them if the student explains.</li>
<li>American English: <i>laundry room</i> (British: <i>utility room</i>), <i>flat-screen TV</i>. Stress: <i>a VACuum cleaner, a DISHwasher</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("At the appliance store: Mrs. Lima buys new machines for the hostel · what does she buy? · true or false · Talk about it",
                      "make or do: do for tasks and housework (do the laundry, do a load), make for results (make coffee, make a noise, make a mistake); fixed phrases", "Choose make or do · It's used for -ing · Use it (oral)",
                      "compound noun stress (64.2) · asking about a machine · guess the object · long turn: a gadget you can't live without", "American and British English · watch out · writing: a review of an appliance"),
        """The Linguahouse lesson is a vocabulary worksheet with no listening or reading: classifying appliances by room, American and British names, what each machine is used for, questions to guess an object (active and passive: <i>Can it be operated by remote control? Does it run on batteries?</i>) and talking points. We created a listening: Mrs. Lima's washing machine died after fifteen years, so she goes to an appliance store with Danny. The salesperson (Charon) shows a quiet washing machine that does a full load in forty minutes (it has an app, but Mrs. Lima is always at home), a clothes dryer for the laundry of twenty guests, a milk frother (no, thanks) and a robot vacuum cleaner that charges by itself (her old vacuum makes a terrible noise and Pipoca hates it; Danny says Pipoca will chase the robot). Free delivery and installation. She buys three machines and tells Danny he's making the coffee tonight. We kept all the Linguahouse vocabulary and tasks, and added a new B1 point that fits housework: make or do.""",
        """<i>make my homework</i> (→ <i>do</i>); <i>I did a mistake</i> (→ <i>made</i>); <i>Can you make me a favor?</i> (→ <i>do</i>); <i>Who makes the dishes?</i> (→ <i>does</i>). Vocabulary: <i>connect the TV</i> for switching it on (→ <i>turn on</i>); <i>It serves to boil water</i> (→ <i>It's used for boiling / to boil water</i>).""",
        "Track 64.1 At the appliance store (natural and slow; Mrs. Lima, Danny and the salesperson) · Track 64.2 Repeat: stress in compound nouns"))

    # Page 2 - Listening
    tf = [("Mrs. Lima's old washing machine was five years old.", "F: fifteen years old."), ("The new washing machine makes a lot of noise.", "F: hardly any."),
          ("Mrs. Lima is excited about the app.", "F: she doesn't need it; she's always at home."), ("The robot vacuum cleaner charges by itself.", "T"),
          ("The store charges for installation.", "F: delivery and installation are free.")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    qs = [("Does it make a lot of noise?", "Hardly any."), ("Can it be operated from your phone?", "Yes, there's an app."),
          ("What's this little machine used for?", "making foam for your coffee"), ("How does the robot charge?", "it goes back to charge by itself")]
    ql = "".join(f'<li><i>{q}</i> {A(a, "min-width:40mm")}</li>' for q, a in qs)
    b.page(f"""{sec(2, "Listening: at the appliance store", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Mrs. Lima's washing machine has died. She goes to an appliance store with Danny to buy a new one.</p>
{sub("A", "Listen. Which three machines does Mrs. Lima buy?", "3 min")}
<p style="margin:0;font-size:8.7pt;line-height:1.7">{A("a washing machine · a clothes dryer · a robot vacuum cleaner", "min-width:80mm")}</p></div>{img('B', 38, 26)}</div>
{audiocard(["64.1 · NATURAL", "64.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("B", "Listen again. True (T) or false (F)?", "3 min")}
<ol style="line-height:1.4;font-size:8.3pt;margin:0">{tfl}</ol></div><div style="flex:1">
{sub("C", "What's the answer to each question?", "3 min")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{ql}</ol></div></div>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why is Danny making the coffee tonight? {A("Mrs. Lima says she has spent all her money (a joke)", "min-width:30mm")}</p>
{talk(["Would you buy a robot vacuum cleaner? Why or why not?", "Do you prefer to buy appliances in a store or online?", "What do you ask before you buy an appliance?"])}""",
    35, """<ol><li>A: play the natural version; play the slow one if needed.</li>
<li>Then ask the student to find <i>make</i> and <i>do</i>: <i>It does a full load, Does it make a lot of noise?, Doing the laundry, it does everything, making foam, makes a terrible noise, you're making the coffee</i>. They come back on page 3.</li>
<li>Also from the Linguahouse lesson: <i>set it to start automatically, use up, run on a battery, charge, operated by</i>.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.make_do)

    # Page 4 - Practice
    pc = [("Who", ["makes", "does"], "does", "the dishes in your house?"), ("Please", ["make", "do"], "make", "your bed before breakfast."),
          ("I", ["made", "did"], "made", "a mistake in the email."), ("The washing machine", ["does", "makes"], "does", "a full load in forty minutes."),
          ("Can you", ["make", "do"], "do", "me a favor?"), ("Don't", ["make", "do"], "make", "so much noise!"),
          ("I have to", ["do", "make"], "do", "the ironing tonight."), ("We need to", ["do", "make"], "make", "a decision today.")]
    cl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in pc)
    rw = [("a kettle (boil water)", "A kettle is used for boiling water. / You use it to boil water."),
          ("a remote control (change the TV channel)", "A remote control is used for changing the TV channel."),
          ("a lawnmower (cut grass)", "A lawnmower is used for cutting grass.")]
    rwl = "".join(f'<li><i>{d}</i><br>{R(i) if T else lines(1)}</li>' for d, i in rw)
    use = ["Who does the housework in your home? Who makes dinner?", "Do you make your bed every morning?", "What's the last mistake you made in English?",
           "Which housework do you hate doing? Which machine helps you?", "Have you made any big decisions this year?"]
    b.page(f"""{sec(4, "Practice: make or do? What's it for?", "10 min")}
{sub("A", "Choose make or do.", "3 min")}
<ol style="line-height:1.7;font-size:8.6pt;margin:0;columns:2;column-gap:6mm">{cl}</ol>
{sub("B", "What's it for? Write a sentence with It's used for -ing or You use it to.", "4 min")}
<ol style="line-height:1.45;font-size:8.7pt;margin:0">{rwl}</ol>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Item 4: a machine <i>does</i> a load (a task). Ask the student to explain each choice: task or result?</li>
<li>B comes from the Linguahouse "What's it for?" exercise. <i>used for</i> + -ing; <i>use it to</i> + base form.</li>
<li>Use it: 3 minutes, all oral.</li></ol>""")

    # Page 5 - Speaking
    gad = ["an air conditioner", "an e-reader", "a flashlight", "a laptop", "a microwave", "a smartphone", "a stove", "a water heater"]
    qs2 = ["Is it powered by electricity or gas?", "Does it run on batteries, or do you need to plug it in?", "How long does it take to charge?",
           "Can it be operated by remote control?", "Does it use up a lot of energy?", "Can you set it to work automatically?"]
    card = f"""<div class="box" style="margin-top:1mm;font-size:8.2pt">{R("<b>Teacher's card:</b> choose an object first and answer the student's questions (yes / no / it depends). Then the student chooses and you ask. After guessing, ask the student to describe the object's function: <i>It's used for… / You use it to…</i>")}</div>""" if T else ""
    b.page(f"""{sec(5, "Speaking: guess the object", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: DESCRIBING A MACHINE</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>what it is</th><th>what it does</th><th>how it works</th><th>opinion</th></tr>
<tr><td><i>It's a kind of… · It's a machine that…</i></td><td><i>It's used for -ing · You use it to… · It makes / does…</i></td><td><i>You plug it in. · It runs on batteries. · You can set it to…</i></td><td><i>It's really handy. · I couldn't live without it. · It's a waste of money.</i></td></tr></table></div>
{audiocard(["64.2"])}
{sub("A", "Listen and repeat. Stress the first word: WASHing machine, CAN opener.", "2 min", "64.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S642))}</p>
{sub("B", "Guess the object. Your teacher chooses one object from the box. Ask yes / no questions to guess it. Then change roles.", "8 min")}
<div class="bank">{" · ".join(gad)}</div>
<ol style="line-height:1.35;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{"".join(f"<li><i>{q}</i></li>" for q in qs2)}</ol>{card}
{sub("C", "Discuss. Have new gadgets made our lives better, or have they spoiled us? Is technology always easier?", "3 min")}
{sub("D", "Long turn. Tell your teacher about a gadget or appliance you couldn't live without. What do you use it for? How did you live before it?", "3 min")}""",
    30, """<ol><li>B comes from the Linguahouse guess the object game, adapted for 1:1. The questions mix active and passive forms (<i>Is it powered…? Can it be operated…?</i>): point them out.</li>
<li>C and D come from the Linguahouse talking points. Last 3 minutes: wrap-up (two corrections, and ask <i>Can you now describe a machine and say what it's for?</i>).</li></ol>""")

    # Homework
    uk = ["aerial", "hoover", "mobile", "torch", "tumble dryer"]
    us = [("a vacuum cleaner", "hoover"), ("a flashlight", "torch"), ("an antenna", "aerial"), ("a clothes dryer", "tumble dryer"), ("a cellphone", "mobile")]
    usl = "".join(f'<li>{a} → {A(b_, "min-width:24mm")}</li>' for a, b_ in us)
    pc2 = [(["do", "make"], "do"), (["makes", "does"], "makes"), (["doing", "making"], "doing"), (["made", "did"], "made"), (["make", "do"], "make")]
    p = [ch(o, a) for o, a in pc2]
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "American and British English. Write the British word.", "")}
<div class="bank">{" · ".join(uk)}</div>
<ol style="line-height:1.55;font-size:8.6pt;margin:0;columns:2;column-gap:5mm">{usl}</ol></div>{img('C', 30, 22)}</div>
{sub("B", "Mrs. Lima writes to her cousin Dora. Choose make or do.", "")}
<div class="box" style="line-height:1.85;font-size:8.8pt;margin:.5mm 0">My new machines arrived today! Now I don't have to {p[0]} the laundry by hand when the old machine breaks down. The robot vacuum cleaner {p[1]} almost no noise, and Pipoca spent the whole afternoon chasing it. I think I'm {p[2]} more housework than ever, because I love pressing the buttons! I {p[3]} the right decision, but please don't tell Danny. He has to {p[4]} the coffee for a week. Hugs!</div>
{lean.watch_out([("I need to make my homework.", "I need to do my homework.", "<i>do</i> homework, an exercise, a course."), ("Can you connect the TV?", "Can you turn on the TV?", "<i>turn on / off</i> = switch on / off; <i>connect</i> = join with a cable."), ("It serves to boil water.", "It's used for boiling water. / You use it to boil water.", "<i>used for</i> + -ing; <i>use it to</i> + verb.")])}
{lean.writing_task(sub, "Write a short review of an appliance or gadget you have, for a shopping website.", "I bought this… last year, and…", ["what it is and what it's used for", "how it works (plug in, batteries, app…)", "good and bad points", "how many stars you give it", "100–150 words"], "I can describe gadgets and appliances, say what they're for and talk about housework.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse UK / US English exercise: <i>vacuum cleaner</i> is also used in British English, but <i>hoover</i> is not used in American English. Read the writing at home and choose two mistakes to discuss in class.</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("64.1", "At the appliance store (natural and slow; Mrs. Lima, Danny and the salesperson)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S641)}</div>
{sub("64.2", "Repeat: stress in compound nouns")}
<p>{" · ".join(S642)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 64 - Gadgets and appliances")
