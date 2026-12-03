# Speak! Progress B1 - Unit 76 "Say and tell" (all English) - lean B1 format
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
setup(band="B1 · UNIT 76", audio_json="audio_b1-unit-76.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-76"]
S761 = [l.split(": ", 1) for l in _r["76.1 Dinner with Uncle Beto"].split("\n")]
S762 = [x.split(": ", 1)[1] for x in _r["76.2 Repeat: vague language and say or tell"].split("\n")]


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
    cover = cover_html(T, "LEVEL B1 · UNIT 76", "Say and tell", "Family stories · <b>say and tell · vague language: kind of, -ish, or so</b>",
                       [("YOU CAN", "tell a funny story about the past and sound relaxed and natural"),
                        ("LANGUAGE", "say a word · say goodbye · say sorry · tell a joke · tell a lie · tell a story · tell the difference · tell the truth · kind of · -ish · or so · and stuff like that"),
                        ("PRONUNCIATION", "kind of and sort of in fast speech")])
    words = ["say a word", "say goodbye", "say sorry", "tell a joke", "tell a lie", "tell a story", "tell the difference", "tell the truth"]
    defs = {"say a word": "(not…) stay completely silent",
            "say goodbye": "say the words people use when they leave",
            "say sorry": "apologize",
            "tell a joke": "say something funny to make people laugh",
            "tell a lie": "say something that you know isn't true",
            "tell a story": "describe events, real or invented, to other people",
            "tell the difference": "see or notice how two things are different",
            "tell the truth": "say what really happened; be honest"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:28mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: family stories", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Who tells the best stories in your family?", "Is there a funny story about you as a child that everybody tells?", "Do you like it when people tell stories about you?"], "START TALKING")}</div></div>
{sub("A", "Say or tell? Write the expressions from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["Are you good at telling jokes?", "Can you tell the difference between two similar drinks or foods?", "When was the last time you had to say sorry?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes, personal and light.</li>
<li>A comes from the Linguahouse special expressions with <i>say</i> and <i>tell</i>. Point out the pattern: <i>say</i> + words (<i>sorry, goodbye, a word</i>); <i>tell</i> + a person or a kind of text (<i>a story, a joke, the truth</i>). The basic difference (<i>tell me</i>, not <i>say me</i>) was in B1 Unit 22.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Dinner with Uncle Beto · choose the answer · find the vague expressions · think about it",
                      "vague language: about, or so, -ish, kind of, sort of, and stuff like that, or something", "Choose the correct form · make Danny's message sound natural · Use it (oral)",
                      "kind of / sort of (76.2) · telling and reacting to a story · truth or lie game · storytellers", "say or tell (expressions) · watch out · writing: a family story"),
        """The Linguahouse lesson presents <i>say</i> and <i>tell</i>, with practice and special expressions. We kept the expressions (warm-up and homework) and the practice, and set the unit at the dinner the whole block has been waiting for: Uncle Beto has just arrived from Porto Alegre, and Danny booked a table for three at the steakhouse (Unit 71). Uncle Beto is very serious about meat (picanha, medium rare, no sauce) and tells stories about Bruno as a child: the Pantanal trip twenty years ago or so (Units 32 and 52), when Bruno, eight-ish, didn't say a word for an hour while the jaguar drank; on the bus home he told everyone he was going to be a jaguar photographer (every week a new job); the sailor suit (Unit 74). He promised no more old photos online, "not stories". Three hours or so later the waiter is putting the chairs on the tables. Because <i>say / tell</i> was already taught in Unit 22, the new B1 point is vague language, which storytellers like Uncle Beto use all the time.""",
        """<i>He said me</i> (→ <i>He told me / He said to me</i>); <i>tell sorry</i> (→ <i>say sorry</i>); <i>say a lie</i> (→ <i>tell a lie</i>); <i>kind of a tired</i> (→ <i>kind of tired</i>); <i>and stuffs</i> (→ <i>and stuff</i>). Students also sound too exact in stories (<i>It was in 2004, at 3:15</i>).""",
        "Track 76.1 Dinner with Uncle Beto (natural and slow; Uncle Beto, Bruno, Danny and a waiter) · Track 76.2 Repeat: vague language and say or tell"))

    # Page 2 - Listening
    mc = [("How does Uncle Beto want the picanha?", ["well done, with sauce", "medium rare, no sauce", "medium, with farofa"], 1),
          ("What happened when the jaguar came to drink?", ["Bruno screamed.", "Bruno didn't say a word.", "Bruno took a photo."], 1),
          ("What did Bruno tell everyone on the bus home?", ["that he was hungry", "that he was going to be a jaguar photographer", "that he saw a snake"], 1),
          ("Why can Uncle Beto still talk about the sailor suit?", ["He promised no more photos online, not stories.", "Bruno said it was OK.", "Danny asked him to."], 0),
          ("What is happening at the end?", ["The waiter brings dessert.", "The waiter is putting the chairs on the tables.", "Bruno pays the bill."], 1)]
    def mcl(q, opts, k):
        o = " &nbsp; ".join((R(f"<b>{'abc'[i]}</b> {x}") if (T and i == k) else f"<b>{'abc'[i]}</b> {x}") for i, x in enumerate(opts))
        return f"<li>{q}<br><span style='font-size:8.1pt'>{o}</span></li>"
    mch = "".join(mcl(*m) for m in mc)
    vg = [("Uncle Beto is", "kind of", "serious about meat."), ("It was twenty years ago", "or so", "."), ("Bruno was", "eight-ish", "."),
          ("fishing rods, mosquito spray", "and stuff like that", ""), ("he didn't say a word for", "about", "an hour"), ("Danny, tell him a joke", "or something", ". Please.")]
    vgl = "".join(f"<li><i>{a}</i> {gap(w, 20)}{'' if (not z or z[0] in '.,') else ' '}<i>{z}</i></li>" for a, w, z in vg)
    b.page(f"""{sec(2, "Listening: dinner with Uncle Beto", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Uncle Beto has just arrived from Porto Alegre. He takes Bruno and Danny to the steakhouse that Danny booked, and he has a lot of stories.</p>
{sub("A", "Listen. Choose the correct answer.", "4 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.4">{mch}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["76.1 · NATURAL", "76.1 · SLOW"])}
{sub("B", "Listen again. Complete what they say with the vague expressions you hear.", "4 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.55;columns:2;column-gap:5mm">{vgl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Danny says "I can tell!" What does he mean? {A("he can see it / notice it easily", "min-width:30mm")}</p>
{talk(["Is Uncle Beto a good storyteller? Why?", "Would you be embarrassed in Bruno's place?", "What did you want to be when you were a child?"])}""",
    32, """<ol><li>A: play the natural version; use the slow one if needed. Picanha is a popular cut in Brazilian steakhouses; the student can explain it in English.</li>
<li>B: after checking, ask the student to find <i>say</i> and <i>tell</i> in the script: <i>Tell me the truth, has Bruno told you, he said, let me tell you, didn't say a word, told everyone, tell him a joke, telling jokes, didn't say anything, tell the difference, tell your friends, say goodbye</i>.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.vague_language)

    # Page 4 - Practice
    pc = [("It took two hours", ["or so", "-ish"], "or so", "."), ("He's kind of", ["tired", "a tired"], "tired", "today."),
          ("We bought chips, drinks", ["and stuff like that", "or so"], "and stuff like that", "."), ("Let's meet at", ["seven-ish", "kind of seven"], "seven-ish", "."),
          ("There were", ["about", "-ish"], "about", "fifty people."), ("It's", ["sort of a", "sort"], "sort of a", "soup with beans."),
          ("Do you want a coffee", ["or something", "and so"], "or something", "?"), ("The meat was", ["kind of", "a kind"], "kind of", "salty.")]
    cl = "".join(f"<li>{a} {ch(o, r)}{'' if z[0] in '.?' else ' '}{z}</li>" for a, o, r, z in pc)
    ex = [("The dinner lasted 2 hours and 47 minutes.", "The dinner lasted three hours or so."), ("Uncle Beto told 14 stories.", "Uncle Beto told about fifteen stories."),
          ("We left the restaurant at 11:03 p.m.", "We left the restaurant at eleven-ish."), ("The meat was 82% perfect.", "The meat was kind of perfect. / The meat was almost perfect.")]
    exl = "".join(f"<li>{s}<br>{R(a) if T else lines(1)}</li>" for s, a in ex)
    use = ["How long does it take you to get to work or school?", "What time do you usually have dinner?", "How old were you when you started learning English?",
           "What do you take to the beach? (… and stuff like that)", "How would you describe your neighborhood? (kind of…)"]
    b.page(f"""{sec(4, "Practice: twenty years ago or so", "10 min")}
{sub("A", "Choose the correct form.", "3 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Danny's message to his mom is too exact. Rewrite each sentence with vague language.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{exl}</ol>
{talk(use, "USE IT: ANSWER OUT LOUD WITH VAGUE LANGUAGE")}""",
    30, """<ol><li>A: 3 minutes. Item 6: <i>sort of a</i> + noun; item 8: <i>kind of</i> + adjective, no <i>a</i>.</li>
<li>B: accept any natural answer (<i>around three hours, three-ish hours</i> is less common). Rita is Danny's mother, in Chicago.</li>
<li>Use it: 3 minutes, all oral; one vague expression in each answer.</li></ol>""")

    # Page 5 - Speaking
    prompts = ["a trip you took as a child", "a time you got lost", "your first job", "a family party that went wrong", "a time you laughed at the wrong moment", "a strange teacher or boss"]
    b.page(f"""{sec(5, "Speaking: let me tell you a story", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: TELLING AND REACTING</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>starting</th><th>keeping it going</th><th>reacting</th></tr>
<tr><td><i>Let me tell you a story. · Did I ever tell you about…? · It was ten years ago or so…</i></td><td><i>So anyway… · And then… · You won't believe what happened next. · Long story short…</i></td><td><i>No way! · Really? · That's hilarious! · I can tell! · Tell me the truth!</i></td></tr></table></div>
{audiocard(["76.2"])}
{sub("A", "Listen and repeat. In fast speech: kind of → kinda, sort of → sorta.", "2 min", "76.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S762))}</p>
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("B", "Your story. Choose one topic. Tell your teacher the story in 2 minutes. Use three vague expressions and a phrase to start, to continue and to finish.", "6 min")}
<div class="bank">{" · ".join(prompts)}</div></div>{img('C', 30, 22)}</div>
{sub("C", "Truth or lie? Tell your teacher three short stories about your life. One is a lie. Your teacher asks questions and guesses. Then change roles.", "6 min")}
{('<div class="box" style="font-size:8.2pt;margin:.5mm 0">' + R("Teacher: react with the functional language and ask two questions for each story (When was it? Who was with you?). Then tell three stories of your own; the student must guess which one is a lie and say why.") + '</div>') if T else ''}
{sub("D", "Discuss. Who is the storyteller in your family? Is it OK to tell small lies to make a story better? Why do older people love telling stories about the past?", "3 min")}""",
    30, """<ol><li>B: listen without correcting; note two mistakes with <i>say/tell</i> or vague language for the wrap-up.</li>
<li>C turns the Linguahouse <i>tell the truth / tell a lie</i> into a 1:1 game.</li>
<li>Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now tell a funny story about the past?</i>).</li></ol>""")

    # Homework
    hw = [("Jerry is a comedian. He's good at", "telling", "jokes."), ("Brian is very honest. He never", "tells", "lies."), ("It was late, so I", "said", "goodbye and went home."),
          ("My grandfather has lots of stories to", "tell", "."), ("They're twins. I can't", "tell", "the difference between them."), ("It was my fault, so I had to", "say", "sorry."),
          ("Don't", "say", "a word to Bruno!"), ("Can you", "tell", "me how to get to the station?")]
    hwl = "".join(f"<li>{a} {A(w, 'min-width:14mm')}{'' if z[0] in '.,' else ' '}{z}</li>" for a, w, z in hw)
    b.page(f"""{sec("H", "Homework", "at home")}
{sub("A", "Complete the sentences with say or tell in the correct form.", "")}
<ol style="line-height:1.65;font-size:8.6pt;margin:0;columns:2;column-gap:5mm">{hwl}</ol>
{sub("B", "Finish the sentences so they are true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>When I was six-ish, I{R(" …") if T else lines(1)}</li><li>My family always tells the story about{R(" …") if T else lines(1)}</li><li>On weekends I like movies, music and stuff like that, but{R(" …") if T else lines(1)}</li></ol>
{lean.watch_out([("He said me the truth.", "He told me the truth.", "<i>tell</i> + person; <i>say</i> + words."), ("I have to tell sorry.", "I have to say sorry.", "<i>say sorry / goodbye / a word</i>."), ("He's kind of a tired.", "He's kind of tired.", "no <i>a</i> before an adjective.")])}
{lean.writing_task(sub, "Write a funny family story about you or someone in your family. It can be true or a little invented!", "Let me tell you a story about my…", ["when and where it happened (vague is fine!)", "what happened, step by step", "how it ended and how people react now", "say or tell three times and three vague expressions", "100–150 words"], "I can tell a funny story about the past and sound relaxed and natural.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse practice with <i>say</i> and <i>tell</i> (special expressions). Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 77, Vacation or holidays?</p>""")

    def scr(lst):
        nm = {"Beto": "Uncle Beto"}
        return "".join(f"<p style='margin:.4mm 0'><b>{nm.get(n, n)}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("76.1", "Dinner with Uncle Beto (natural and slow; Uncle Beto, Bruno, Danny and a waiter)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S761)}</div>
{sub("76.2", "Repeat: vague language and say or tell")}
<p>{" · ".join(S762)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 76 - Say and tell")
