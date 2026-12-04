# Speak! Progress B1 - Unit 79 "Phrasal verbs" (all English) - lean B1 format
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
setup(band="B1 · UNIT 79", audio_json="audio_b1-unit-79.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-79"]
S791 = [l.split(": ", 1) for l in _r["79.1 Christmas Eve at Ana's"].split("\n")]
S792 = [x.split(": ", 1)[1] for x in _r["79.2 Repeat: three-part phrasal verbs"].split("\n")]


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
    def match(left, right_of):
        rs = sorted(set(right_of[x] for x in left))
        ll = "".join(f"<li>{x} {A(chr(97 + rs.index(right_of[x])), 'min-width:8mm')}</li>" for x in left)
        rl = "".join(f"<li style='list-style:none'><b>{chr(97 + i)}</b> {r}</li>" for i, r in enumerate(rs))
        return f'<div style="display:flex;gap:4mm"><ol style="flex:1.3;line-height:1.45;font-size:8.3pt;margin:0">{ll}</ol><ul style="flex:1;line-height:1.45;font-size:8.3pt;margin:0;padding:0">{rl}</ul></div>'

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B1 · UNIT 79", "Phrasal verbs", "Phrasal verbs for everyday life · <b>three-part phrasal verbs</b>",
                       [("YOU CAN", "use common phrasal verbs to sound natural when you visit people and talk about plans"),
                        ("LANGUAGE", "calm down · cheer up · come across · come in · get along · keep on · put out · take off · run out of · come up with · look forward to…"),
                        ("PRONUNCIATION", "stress on the particle: come UP with, run OUT of")])
    words = ["calm down", "cheer up", "come across", "come in", "get along", "keep on", "put out", "take off"]
    fm = {"calm down": "stop feeling upset or nervous", "cheer up": "make someone feel happier", "come across": "find something by chance",
          "come in": "enter", "get along": "have a good relationship", "keep on": "continue to wear (shoes, a coat)",
          "put out": "extinguish (a fire, a candle)", "take off": "remove (shoes, a coat)"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{fm[words[i]]} = {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: come in, take off your shoes!", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Where do you usually spend Christmas or the end of the year?", "What do you do when you visit someone's house?", "Do people take off their shoes at home in your family?"], "START TALKING")}</div></div>
{sub("A", "Formal or natural? Write the phrasal verb next to its formal meaning.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What cheers you up when you're in a bad mood?", "Who do you get along with in your family?", "Have you ever come across something you thought you had lost?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. Keep it light; the student doesn't need to talk about religion. The end-of-year holidays are enough.</li>
<li>A comes from the Linguahouse reading (a formal and a natural version of the same dialogue). Tell the student that the one-word verbs (<i>enter, remove, extinguish</i>) sound formal in conversation; phrasal verbs sound natural.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Christmas Eve at Ana's · true or false · who says it? · think about it",
                      "three-part phrasal verbs: verb + particle + preposition; object at the end; -ing after the preposition", "Choose the correct preposition · complete the questions · Use it (oral)",
                      "three-part verbs (79.2) · more phrasal verbs · ask your teacher · end-of-year traditions", "formal to natural · watch out · writing: your end-of-year holidays"),
        """The Linguahouse lesson shows a formal dialogue and a natural one with phrasal verbs (<i>come in, take off, keep on, get along, cheer up, come across, calm down, put out</i>) and adds ten more (<i>work out, put off, call off, ask out, drop by, move in, show up, do without, eat in, eat out</i>). We kept the formal vs natural idea in the warm-up and homework, and the ten verbs in the speaking. The listening is the end of our arc, Christmas Eve. Scene 1: Danny arrives at Ana's house (<i>Come in! · Should I take off my shoes? · keep them on</i>); he <i>ran out of</i> time and bought a pie; Grandma Lourdes wants to <i>catch up on</i> his news; she <i>came across</i> a photo of her first Christmas in São Paulo: there was no tree, so her husband <i>came up with</i> an idea and decorated a banana plant. Scene 2: Leo opened his present early and nobody can turn off the singing snowman; Carol can't <i>keep up with</i> Lourdes's Portuguese or with the food, and will <i>cut down on</i> dessert; Danny invites Carol to New Year's Eve at the hostel; they're both <i>looking forward to</i> it (Review 8). New B1 point: three-part phrasal verbs.""",
        """<i>I'm looking forward to see you</i> (→ <i>seeing</i>); dropping the last word (<i>We ran out the milk; I can't put up this</i>); and avoiding phrasal verbs completely (<i>enter, remove, extinguish</i>), which sounds formal or strange in conversation.""",
        "Track 79.1 Christmas Eve at Ana's (natural and slow; Ana, Danny, Lourdes and Carol) · Track 79.2 Repeat: three-part phrasal verbs"))

    # Page 2 - Listening
    tf = [("Danny baked a pie for the party.", "F: he bought it at the bakery"), ("Ana says Danny can keep his shoes on.", "T"),
          ("Lourdes found an old photo last week.", "T: in a drawer"), ("Lourdes had a big Christmas tree in her first year in São Paulo.", "F: a banana plant"),
          ("Carol understands Lourdes's Portuguese easily.", "F: she can't keep up with her"), ("Carol is going to the hostel on New Year's Eve.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("We never run out of food at Christmas!", "Ana"), ("I want to catch up on all your news.", "Lourdes"), ("Nobody can turn it off.", "Carol"),
           ("How do you put up with this heat?", "Danny"), ("I need to wear white, right?", "Carol")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:16mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: Christmas Eve at Ana's", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt"><b>Scene 1:</b> Danny arrives at Ana's house on Christmas Eve and meets Grandma Lourdes. <b>Scene 2:</b> Later, Carol and Danny talk in the kitchen.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["79.1 · NATURAL", "79.1 · SLOW"])}
{sub("B", "Listen again. Who says it?", "3 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.55">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why is the singing snowman a problem? {A("Leo opened his present before midnight and nobody can turn it off", "min-width:30mm")}</p>
{talk(["What is a typical end-of-year meal in your family?", "Do you have an old photo with a good story?", "What are you looking forward to next year?"])}""",
    32, """<ol><li>A: Item 6: Carol says <i>I'd love to!</i> when Danny invites her. In Brazil, many people wear white on New Year's Eve; Review 8 is the party at the hostel.</li>
<li>Ask the student to find the phrasal verbs in scene 1: two-part (<i>come in, take off, keep on, come across</i>) and three-part (<i>run out of, catch up on, get along with, come up with</i>).</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.three_part_phrasal)

    # Page 4 - Practice
    pc = [("We ran out", ["of", "with"], "of", "coffee, so I went to the bakery."), ("I don't get along", ["with", "to"], "with", "my neighbor."),
          ("She came up", ["with", "on"], "with", "a great name for the band."), ("I'm looking forward", ["to", "for"], "to", "the weekend."),
          ("I need to catch up", ["on", "of"], "on", "my emails."), ("How do you put up", ["with", "to"], "with", "the noise?"),
          ("I'm trying to cut down", ["on", "with"], "on", "sugar."), ("He walks fast. I can't keep up", ["with", "of"], "with", "him.")]
    cl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in pc)
    qq = [("What do you do when you", "run out of", "money before the end of the month?"), ("Who do you", "get along with", "best at work?"),
          ("What are you", "looking forward to", "this month?"), ("What food should you", "cut down on", "this year?"),
          ("Who was the last friend you", "caught up with", "in person?")]
    qql = "".join(f"<li>{a} {gap(v, 28)} {z}</li>" for a, v, z in qq)
    vb = sorted(["caught up with", "cut down on", "get along with", "looking forward to", "run out of"])
    b.page(f"""{sec(4, "Practice: I ran out of time", "10 min")}
{sub("A", "Choose the correct word.", "3 min")}
<ol style="line-height:1.7;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Complete the questions: " + " · ".join(vb) + ". Then answer them.", "4 min")}
<ol style="line-height:1.65;font-size:8.5pt;margin:0">{qql}</ol>
{talk(["What do you often run out of at home?", "Who came up with the best idea in your family this year?", "What do you find hard to put up with?", "Do you find it hard to keep up with the news?", "What are you looking forward to doing on your next vacation?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Read each sentence aloud with the whole phrasal verb.</li>
<li>B: the student answers each question with the full verb (<i>I'm looking forward to my trip.</i>). Item 5 is in the past: <i>caught up with</i>.</li>
<li>Use it: 3 minutes, all oral. Correct <i>looking forward to + -ing</i>.</li></ol>""")

    # Page 5 - Speaking
    mv = {"Let's work out at the park tomorrow.": "do physical exercise", "Can we put off the meeting until Friday?": "postpone",
          "I'm busy, so I have to call off our lunch.": "cancel", "He finally asked her out.": "invited her on a date",
          "Drop by if you have time!": "visit without an appointment", "They moved in last month.": "started living in a new home",
          "Don't show up late!": "arrive", "No internet, so I had to do without email.": "manage without something",
          "We eat in on weekdays.": "have a meal at home", "We eat out on Fridays.": "have a meal in a restaurant"}
    qs = ["Do you often put things off until the last minute?", "Have you ever had to call off something important?", "Do you often show up late?",
          "Did anybody drop by your house last week?", "Do you work out? Where?", "Do you prefer to eat in or eat out?"]
    b.page(f"""{sec(5, "Speaking: drop by anytime!", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: VISITING SOMEONE'S HOME</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>host</th><th>guest</th><th>leaving</th></tr>
<tr><td><i>Come in! · Make yourself at home. · You can keep your shoes on.</i></td><td><i>Should I take off my shoes? · Thanks for having me. · I brought you…</i></td><td><i>I had a great time. · Drop by anytime! · Let's catch up soon.</i></td></tr></table></div>
{audiocard(["79.2"])}
{sub("A", "Listen and repeat. Stress the particle: run OUT of, come UP with.", "2 min", "79.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S792))}</p>
{sub("B", "More phrasal verbs. Match each sentence with the meaning of the phrasal verb.", "4 min")}
{match(list(mv), mv)}
{sub("C", "Ask your teacher. Then answer the questions yourself.", "5 min")}
<ol style="line-height:1.4;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{"".join(f"<li>{q}</li>" for q in qs)}</ol>
{sub("D", "Discuss. What do people do at the end of the year in Brazil? What are you looking forward to next year? What do you want to cut down on?", "4 min")}""",
    30, """<ol><li>B comes from the Linguahouse sentences (meaning from context). C is the Linguahouse "Find someone who" adapted to 1:1: answer the questions first with true answers about yourself, then ask the student.</li>
<li>D: push for three-part verbs (<i>look forward to, cut down on, catch up with</i>).</li>
<li>Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now use phrasal verbs to sound natural when you visit people?</i>).</li></ol>""")

    # Homework
    fn = [("Please enter. Everyone is in the kitchen.", "Please come in. Everyone is in the kitchen."), ("Should I remove my coat?", "Should I take off my coat?"),
          ("I unexpectedly found my old diary.", "I came across my old diary."), ("We have no more milk.", "We've run out of milk."),
          ("She thought of a brilliant plan.", "She came up with a brilliant plan."), ("Please extinguish the candles before bed.", "Please put out the candles before bed.")]
    fnl = "".join(f"<li>{s}<br>{R(a) if T else lines(1)}</li>" for s, a in fn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "From formal to natural. Rewrite the sentences with a phrasal verb.", "")}
<ol style="line-height:1.35;font-size:8.5pt;margin:0">{fnl}</ol></div>{img('C', 30, 22)}</div>
{sub("B", "Write five true sentences about you with phrasal verbs from this unit (work out, eat out, put off…).", "")}
{R("Students' own answers.") if T else lines(3)}
{lean.watch_out([("I'm looking forward to see you.", "I'm looking forward to seeing you.", "<i>to</i> is a preposition: + -ing."), ("We ran out the milk.", "We ran out of milk.", "three parts: don't drop <i>of</i>."), ("Please remove your shoes. (at a friend's house)", "You can take off your shoes.", "phrasal verbs sound natural in conversation.")])}
{lean.writing_task(sub, "Write an email to a friend about your end-of-year holidays: what you did, who you caught up with and what you're looking forward to next year.", "Hi! I hope you had a great Christmas. I finally caught up with…", ["where you were and who came over", "one funny or surprising moment", "your plans for next year", "at least six phrasal verbs (two with three parts)", "100–150 words"], "I can use common phrasal verbs to sound natural when I visit people and talk about plans.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A uses the Linguahouse formal and natural pairs; B is the Linguahouse homework (original sentences). Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 80, Review 8 (New Year's Eve at the hostel).</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("79.1", "Christmas Eve at Ana's (natural and slow; Ana, Danny, Lourdes and Carol)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S791)}</div>
{sub("79.2", "Repeat: three-part phrasal verbs")}
<p>{" · ".join(S792)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 79 - Phrasal verbs")
