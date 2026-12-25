# Speak! Independence B2 - Unit 25 "Talking about crime and the law" (all English) - lean format, B2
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
setup(band="B2 · UNIT 25", audio_json="audio_b2-unit-25.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-25"]
S251 = [x.split(": ", 1) for x in _r["25.1 The missing bike"].split("\n")]
S252 = [x.split(": ", 1)[1] for x in _r["25.2 Repeat: some of whom, all of which"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 25", '<span style="font-size:78%">Talking about crime and the law</span>', "Theft, rules and safety · <b>relative clauses with quantifiers</b>",
                       [("YOU CAN", "report a theft, discuss rules and safety and add information about a group"),
                        ("LANGUAGE", "theft · burglary · fine · witness · some of whom · all of which"),
                        ("PRONUNCIATION", "pausing before the relative clause")])
    df = {"arrest": "take someone to a police station for a possible crime", "burglary": "entering a building illegally to steal",
          "evidence": "information that shows if something is true", "fine": "money you pay for breaking a rule",
          "punishment": "what happens to someone who breaks the law", "theft": "the crime of taking something that isn't yours",
          "victim": "a person who suffers because of a crime", "witness": "a person who saw what happened"}
    words = sorted(df)
    order = [5, 1, 7, 3, 0, 6, 2, 4]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: law and order", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Do you lock everything, or do you sometimes forget?", "What do you do to stay safe?", "Which rule do people often break where you live?"], "START TALKING")}</div></div>
{sub("A", "Crime and law words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Are fines a good punishment?", "Would you be a good witness? Why?", "Which law would you like to change?"], "USE THE WORDS")}""",
    30, """<ol><li>Keep the talk general. Do not ask the student to tell a personal experience of crime; invented examples are fine.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("The missing bike: true or false · who says it? · infer",
                      "some of whom, all of which, none of which", "Join the sentences · rob or steal · Use it (oral)",
                      "pausing (25.2) · compare two pictures · role-play: reporting a theft · discussion", "crime idioms · word building · writing: a for-and-against essay"),
        """NOVEMBER. MRS. LIMA has been president for two weeks. BRUNO's green bike disappears. Six neighbors saw nothing; MR. NOGUEIRA, now treasurer, asks for cameras again. The baker found the bike outside at midnight, unlocked, and took it in. S&C 7 is the source topic; the dialogue is original and the numbers belong to the story.""",
        """<i>rob</i> for <i>steal</i> (you rob a place or person, you steal a thing); <i>both of them are</i> after a comma (both of whom); <i>the police is</i> (are).""",
        "Track 25.1 The missing bike (Bruno, Danny, Mrs. Lima and Mr. Nogueira; natural and slow) · Track 25.2 Repeat: some of whom, all of which"))

    # Page 2 - Listening
    tf = [("Bruno is sure he locked the bike.", "F: he only thinks so"), ("None of the six neighbors saw anything.", "T"),
          ("Last year's thefts all happened at night.", "F: two of the three"), ("Bruno knows the serial number.", "F: he only has a photo"),
          ("The bike was in the bakery.", "T"), ("Mrs. Lima agrees that cameras are the answer.", "F: a lock is quicker")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("That means no.", "Danny"), ("That is exactly why we need cameras.", "Mr. Nogueira"), ("There's a green bike behind the counter.", "Mrs. Lima"), ("I have a photo of me with the bike.", "Bruno"), ("The only crime here was Bruno's memory.", "Danny")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:24mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: the missing bike", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">November. Something is missing from outside the building.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["25.1 · NATURAL", "25.1 · SLOW"])}
{sub("B", "Listen again. Who says it: Bruno, Danny, Mrs. Lima or Mr. Nogueira?", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why did the baker take the bike in? {A("it had no lock and he wanted to keep it safe", "min-width:60mm")}</p>
{talk(["Would cameras make you feel safer or watched?", "What would you have done if you were the baker?"])}""",
    30, """<ol><li>Before listening: <i>What would you do if something disappeared from outside your home?</i></li>
<li>Ask the student to note the two <i>of which / of whom</i> sentences.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.relative_quantifiers)

    # Page 4 - Practice
    jn = [("We asked five people. Two of them saw the man.", "We asked five people, two of whom saw the man."),
          ("The city has many parking rules. Most of them are ignored.", "The city has many parking rules, most of which are ignored."),
          ("I met two officers. Both of them were helpful.", "I met two officers, both of whom were helpful."),
          ("He had three locks. None of them worked.", "He had three locks, none of which worked."),
          ("The building has thirty residents. All of them have keys.", "The building has thirty residents, all of whom have keys.")]
    jnl = "".join(f"<li>{s}<br>{A(w, 'min-width:100mm')}</li>" for s, w in jn)
    rs = [(["robbed", "stole"], "stole", "Someone", "my phone."), (["robbed", "stole"], "robbed", "Two men", "the bank."),
          (["theft", "burglary"], "burglary", "There was a", "at the house last night."), (["is", "are"], "are", "The police", "looking into it."),
          (["fine", "fee"], "fine", "I got a", "for parking there.")]
    rsl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in rs)
    b.page(f"""{sec(4, "Practice: none of whom", "10 min")}
{sub("A", "Join the sentences with a quantifier + of whom / of which.", "4 min")}
<ol style="line-height:1.3;font-size:8.3pt;margin:0">{jnl}</ol>
{sub("B", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{rsl}</ol>
{talk(["Name three apps on your phone, one of which you could delete.", "Describe your colleagues or classmates using most of whom.", "Which home rules do you have, all of which are followed?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: check the comma and <i>whom</i> for people, <i>which</i> for things.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are a police officer. Ask: What exactly is missing? When did you last see it? Was it locked? Any witnesses? Serial number or photos? Explain politely what happens next, without promising to find it.")
    b.page(f"""{sec(5, "Speaking: I'd like to report a theft", "18 min")}
{audiocard(["25.2"])}
{sub("A", "Listen and repeat. Pause at the comma.", "2 min", "25.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S252))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. What is happening, and what may happen next?", "5 min")}
<div class="box sand"><h4>REPORTING A THEFT</h4><p style="margin:0;font-size:8.3pt"><i>I'd like to report a theft. · The last time I saw it was… · As far as I know,… · There were two people nearby, one of whom… · What happens now?</i></p></div>
{sub("C", "Role-play: your bag was taken at a café. Invent the details and report it. Your teacher is the police officer.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Cameras on every street: a good idea?", "3 min")}""",
    32, """<ol><li>C: listen for past forms and one <i>of whom / of which</i>.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("break the law", "do something illegal"), ("get away with", "do something wrong without being punished"), ("caught red-handed", "found while doing something wrong"),
           ("behind bars", "in prison"), ("a slap on the wrist", "a very light punishment"), ("take the law into your own hands", "punish someone yourself")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:56mm')}</li>" for k in order2)
    nn = [("steal (person, noun)", "thief"), ("burglary (person)", "burglar"), ("punish (noun)", "punishment"), ("legal (opposite)", "illegal"), ("safe (noun)", "safety"), ("investigate (noun)", "investigation")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Law idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("They robbed my bike.", "They stole my bike.", "you <i>steal</i> a thing."), ("The police is here.", "The police are here.", "<i>police</i> is plural."), ("two friends, both of them agreed", "two friends, both of whom agreed", "after a comma.")])}
{lean.writing_task(sub, "Should there be security cameras on your street? Write a for-and-against essay: introduction, arguments for, arguments against and your conclusion.", "Security cameras have become a common sight, some of which…", ["two arguments for and two against", "linking words (<i>however, on the other hand</i>)", "one <i>of which</i> or <i>of whom</i>", "a balanced conclusion", "150–200 words"], "I can report a theft, discuss rules and safety and add information about a group.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the essay, check the balance and the linking words. Next class: Unit 26.</p>""")

    b.extra("Audio script", f"""
{sub("25.1", "The missing bike (natural and slow; Bruno, Danny, Mrs. Lima and Mr. Nogueira)")}
<div style="line-height:1.22;font-size:7.9pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S251)}</div>
{sub("25.2", "Repeat: some of whom, all of which")}
<p>{" · ".join(S252)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 25 - Talking about crime and the law")
