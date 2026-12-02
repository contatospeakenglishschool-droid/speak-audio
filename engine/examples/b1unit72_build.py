# Speak! Progress B1 - Unit 72 "Troubleshooting" (all English) - lean B1 format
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
setup(band="B1 · UNIT 72", audio_json="audio_b1-unit-72.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-72"]
S721 = [l.split(": ", 1) for l in _r["72.1 Two calls for help"].split("\n")]
S722 = [x.split(": ", 1)[1] for x in _r["72.2 Repeat: troubleshooting"].split("\n")]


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
    cover = cover_html(T, "LEVEL B1 · UNIT 72", "Troubleshooting", "Tech problems and solutions · <b>whatever · whenever · however long · keep -ing</b>",
                       [("YOU CAN", "describe a problem with a device, ask for help, suggest causes and solutions"),
                        ("LANGUAGE", "crash · down · plug in · reboot · repair shop · reset · settings · socket · It might be… · Did you try -ing? · -ever words"),
                        ("PRONUNCIATION", "sentence stress in problems and suggestions")])
    words = ["crash", "down", "plug in", "reboot", "repair shop", "reset", "settings", "socket"]
    defs = {"crash": "(a computer or app) suddenly stop working", "down": "(the internet, a website) not working at the moment",
            "plug in": "connect a device to the electricity", "reboot": "turn a computer off and on again",
            "repair shop": "a place where they fix phones, laptops, etc.", "reset": "put a device back to how it was at the start",
            "settings": "the options you choose to control how a device works", "socket": "the place in the wall where you connect a plug"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:22mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: it isn't working!", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Look at the photo. What do you think happened?", "When did a device last stop working for you?", "Who do you call when you have a tech problem?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["What do you do when the internet is down?", "Has your phone or computer ever crashed at a bad moment?", "Do you change the settings on your phone or leave them as they are?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. Recycle Unit 71 (Danny's slow internet, Uncle Beto's visit).</li>
<li>A comes from the Linguahouse technical vocabulary and problems/solutions. Point out <i>reboot</i> (computer) and <i>restart</i> (any device), and <i>plug in</i> vs <i>unplug</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("two calls for help: Uncle Beto and Bruno (new phone), Grandma Lourdes and Danny (tablet) · multiple choice · expressions by function",
                      "-ever words: whatever, whenever, wherever, whoever, however + adjective · keep + -ing", "Choose the correct words · complete Uncle Beto's message · Use it (oral)",
                      "sentence stress (72.2) · problems and solutions · role-play: two tech (and non-tech) problems · talking point", "complete the dialogue · watch out · writing: a message asking for help"),
        """The Linguahouse lesson has technical vocabulary, problems and solutions, two calls (a customer and an internet company, two friends and a laptop that won't start), useful expressions by function and role-plays. We rewrote the calls with our characters. Call 1: Uncle Beto (Bruno's uncle, the one who took him to the Pantanal; FIRST TIME HE SPEAKS, voice Chirp 3 HD Iapetus) calls Bruno from his landline in Porto Alegre: whatever he presses on his new phone, nothing happens, the screen keeps going black, and the video call asks for a password; the man at the store wrote the password on the box, and Beto threw the box away; Bruno tells him to take it back to the store; Beto wants to see Bruno on video before he flies to São Paulo. Call 2: Grandma Lourdes calls Danny because her tablet won't turn on (Ana calls her on it every evening at seven); the problem is the old socket next to her armchair; it charges in the kitchen. We kept the Linguahouse expressions, the problems and solutions and the role-plays, and added a new B1 point the calls use naturally: -ever words and keep + -ing.""",
        """<i>What I press, nothing happens</i> (→ <i>Whatever I press</i>); <i>Whenever I will call</i> (→ <i>Whenever I call</i>); <i>It keeps to crash</i> (→ <i>keeps crashing</i>). Vocabulary: <i>The phone is broken</i> for every problem (→ <i>It won't turn on / It keeps crashing / The screen is cracked</i>); <i>connect the phone in the socket</i> (→ <i>plug the phone in</i>); <i>outlet</i> (US) and <i>socket</i> are both fine.""",
        "Track 72.1 Two calls for help (natural and slow; Bruno, Uncle Beto, Danny and Grandma Lourdes) · Track 72.2 Repeat: troubleshooting"))

    # Page 2 - Listening
    mc = [("What is Uncle Beto's problem?", ["His phone is broken.", "Nothing happens when he presses anything.", "He can't find his phone."], 1),
          ("Why can't he make a video call?", ["It asks for a password.", "The battery is dead.", "Bruno isn't online."], 0),
          ("What does Bruno suggest in the end?", ["buying a new phone", "taking it back to the store", "restarting it again"], 1),
          ("What is Lourdes's problem?", ["Her tablet won't turn on.", "She can't hear Ana.", "The internet is down."], 0),
          ("What was the cause?", ["the cable", "the tablet's battery", "the socket next to her armchair"], 2)]
    def mcl(q, opts, k):
        o = " &nbsp; ".join((R(f"<b>{'abc'[i]}</b> {x}") if (T and i == k) else f"<b>{'abc'[i]}</b> {x}") for i, x in enumerate(opts))
        return f"<li>{q}<br><span style='font-size:8.1pt'>{o}</span></li>"
    mch = "".join(mcl(*m) for m in mc)
    cats = [("saying there's a problem", "I have a problem with… · Something's wrong with…"), ("checking what someone did", "Did you try restarting it? · Did you try plugging it into…?"),
            ("asking for an opinion", "Do you think it could be…?"), ("giving a possible reason", "Maybe it's… · It might be… · There must be something wrong with… · Maybe the cable stopped working."),
            ("making a suggestion", "The best thing to do is to…")]
    cath = "".join(f"<tr><td style='width:38mm'><b>{c}</b></td><td>{R(e) if T else lines(1)}</td></tr>" for c, e in cats)
    b.page(f"""{sec(2, "Listening: two calls for help", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Uncle Beto calls Bruno from Porto Alegre about his new phone. Then Grandma Lourdes calls Danny about her tablet.</p>
{sub("A", "Listen. Choose the correct answer.", "4 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.4">{mch}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["72.1 · NATURAL", "72.1 · SLOW"])}
{sub("B", "Listen again. Write the expressions you hear in the right group.", "4 min")}
<table style="font-size:8.2pt;margin:.3mm 0">{cath}</table>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why is the video call so important to Uncle Beto? {A("he wants to see Bruno's face before he flies to São Paulo", "min-width:30mm")}</p>
{talk(["Who is better with technology, Uncle Beto or Lourdes?", "Have you ever thrown away something important by mistake?", "Who helps the older people in your family with technology?"])}""",
    32, """<ol><li>A: play the natural version; use the slow one if needed. Uncle Beto speaks for the first time: he is Bruno's uncle from Porto Alegre and is coming to São Paulo soon (Unit 71).</li>
<li>B comes from the Linguahouse useful expressions. Then ask the student to find <i>whatever, whenever, whoever, however long, wherever</i> and <i>keeps going</i> in the script (page 3).</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.ever_words)

    # Page 4 - Practice
    pc = [("", ["Whatever", "What"], "Whatever", "I do, the printer won't print."), ("Call me", ["whenever", "however"], "whenever", "you need help."),
          ("", ["Whoever", "Who"], "Whoever", "used my laptop changed the settings."), ("", ["However", "Whatever"], "However", "hard I try, I can't remember the password."),
          ("You can sit", ["wherever", "whenever"], "wherever", "you like."), ("My laptop keeps", ["to crash", "crashing"], "crashing", "."),
          ("", ["Whenever", "Wherever"], "Whenever", "it rains, the internet goes down."), ("Take", ["whatever", "whoever"], "whatever", "cable you need.")]
    cl = "".join(f"<li>{a + ' ' if a else ''}{ch(o, r)}{'' if z == '.' else ' '}{z}</li>" for a, o, r, z in pc)
    msg = (f"Bruno, good news! I took the phone back to the store. {gap('Whoever')} designed this phone really loves passwords! A young woman at the store helped me. "
           f"She reset it, and now it doesn't keep {gap('asking')} for a password. She said I can call her {gap('whenever')} I have a problem. "
           f"I want to try a video call tonight. {gap('Whatever')} happens, don't laugh at me! And this time, I kept the box. {gap('However')} small my apartment is, it stays!")
    use = ["Whenever you have a tech problem, what do you do first?", "What does your phone keep doing that annoys you?", "Is there an app that keeps crashing?",
           "Whoever invented… was a genius. Finish the sentence.", "However busy you are, what do you always find time for?"]
    b.page(f"""{sec(4, "Practice: whatever happens…", "10 min")}
{sub("A", "Choose the correct words.", "3 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Complete Uncle Beto's message to Bruno. Use whatever, whenever, whoever, however or one word with -ing.", "4 min")}
<div class="msg" style="max-width:none;font-size:8.6pt;line-height:1.75">{msg}</div>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Item 4: <i>However hard</i> (however + adjective); item 6: <i>keeps crashing</i>.</li>
<li>B: a connected message; the story continues in Unit 74 (Uncle Beto on social media).</li>
<li>Use it: 3 minutes, all oral.</li></ol>""")

    # Page 5 - Speaking
    ps = [("There's a virus.", "Reinstall the operating system or run an antivirus."), ("The internet is down.", "Reset your router."), ("The computer has crashed.", "Reboot it."),
          ("The screen is broken.", "Take it to a repair shop."), ("The tablet keeps beeping.", "Recharge the battery or plug it in.")]
    sol = ["Reboot it.", "Recharge the battery or plug it in.", "Reinstall the operating system or run an antivirus.", "Reset your router.", "Take it to a repair shop."]
    psl = "".join(f"<li>{p} {A(chr(97 + sol.index(s)), 'min-width:8mm')}</li>" for p, s in ps)
    soll = "".join(f"<li style='list-style:none'><b>{chr(97 + i)}</b> {s}</li>" for i, s in enumerate(sol))
    cards = [("Your car won't start. You want to know if it's the battery.", "Ask if they checked the battery. You think it's the electrical system. Suggest calling a mechanic."),
             ("The water in your shower is very weak. Is a pipe blocked?", "Ask if they cleaned the shower head. You think it's an old pipe. Suggest calling a plumber."),
             ("Your laptop keeps crashing whenever you open a video.", "Ask if they restarted it. You think it's a virus or an old program. Suggest reinstalling the app.")]
    cardl = "".join(f"<tr><td>{a}</td><td>{R(t) if T else ''}</td></tr>" for a, t in cards)
    b.page(f"""{sec(5, "Speaking: what's wrong with it?", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: TROUBLESHOOTING</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>the problem</th><th>checking / possible reason</th><th>suggestion</th></tr>
<tr><td><i>I have a problem with… · Something's wrong with… · It won't turn on. · It keeps -ing.</i></td><td><i>Did you try -ing…? · Do you think it could be…? · It might be… · There must be something wrong with…</i></td><td><i>The best thing to do is to… · Why don't you…? · If that doesn't work, try -ing…</i></td></tr></table></div>
{audiocard(["72.2"])}
{sub("A", "Listen and repeat. Stress the important words: I have a PROBLEM with my PHONE.", "2 min", "72.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S722))}</p>
{sub("B", "Problems and solutions. Match.", "3 min")}
<div style="display:flex;gap:4mm"><ol style="flex:1;line-height:1.5;font-size:8.3pt;margin:0">{psl}</ol><ul style="flex:1.2;line-height:1.5;font-size:8.3pt;margin:0;padding:0">{soll}</ul></div>
{sub("C", "Role-play. You have the problem. Call your teacher and ask for help. Then change roles.", "8 min")}
<table style="font-size:8.2pt;margin:.5mm 0"><tr><th>your problem</th><th>{"teacher's card" if T else ""}</th></tr>{cardl}</table>
{sub("D", "Discuss. What are the good and bad sides of new technology? Will people have more technical problems in the future, or fewer?", "3 min")}""",
    30, """<ol><li>B comes from the Linguahouse problems and solutions. C comes from the Linguahouse role-plays (1:1: you are Student B). Make the student use an -ever word or <i>keep -ing</i> in each call.</li>
<li>D comes from the Linguahouse talking point. Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now describe a tech problem and ask for help?</i>).</li></ol>""")

    # Homework
    dl = [("A", f"Hi, {gap('I have a problem with', 30)} my new smartphone."), ("B", "What's wrong with it?"), ("A", "For some reason, I can't make any calls."),
          ("B", f"{gap('Did you try', 22)} restarting it?"), ("A", f"Yes. {gap('Do you think it could be', 34)} a virus?"),
          ("B", f"I don't know. {gap('It might be', 22)} your network provider."), ("A", "What can I do?"), ("B", f"{gap('The best thing to do is to', 36)} take it back to the store.")]
    dlh = "".join(f"<p style='margin:.2mm 0'><b>{s}:</b> {t}</p>" for s, t in dl)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Complete the dialogue with expressions from the unit.", "")}
<div style="font-size:8.6pt;line-height:1.55">{dlh}</div></div>{img('C', 30, 22)}</div>
{sub("B", "Finish the sentences so they are true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>Whenever I'm stressed, I{R(" …") if T else lines(1)}</li><li>My phone keeps{R(" …-ing") if T else lines(1)}</li><li>However busy I am, I always{R(" …") if T else lines(1)}</li></ol>
{lean.watch_out([("My phone is broken. (it's just slow)", "My phone is really slow. / It keeps crashing.", "be specific about the problem."), ("Connect the charger in the socket.", "Plug the charger in.", "<i>plug in</i> / <i>unplug</i>."), ("The internet fell.", "The internet is down.", "<i>be down</i> / <i>go down</i>.")])}
{lean.writing_task(sub, "Write a message to a friend who is good with technology. Describe a problem with one of your devices, what you tried, and ask for help.", "Hi! Something's wrong with my…", ["the device and the problem", "what you tried", "a possible reason (It might be…)", "an -ever word and keep -ing", "100–150 words"], "I can describe a problem with a device, ask for help and suggest solutions.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A is the Linguahouse useful-expressions dialogue. Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 73, Slow television.</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("72.1", "Two calls for help (natural and slow; Bruno, Uncle Beto, Danny and Grandma Lourdes)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S721)}</div>
{sub("72.2", "Repeat: troubleshooting")}
<p>{" · ".join(S722)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 72 - Troubleshooting")
