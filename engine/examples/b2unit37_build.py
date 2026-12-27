# Speak! Independence B2 - Unit 37 "Success and failure" (all English) - lean format, B2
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
setup(band="B2 · UNIT 37", audio_json="audio_b2-unit-37.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-37"]
S281 = [x.split(": ", 1) for x in _r["37.1 The vote we lost"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["37.2 Repeat: prepositions"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 37", "Success and failure", "Winning, losing and trying again · <b>succeed in, insist on, object to + -ing</b>",
                       [("YOU CAN", "talk about successes and failures and what you learned from them"),
                        ("LANGUAGE", "attempt · breakthrough · succeed in · insist on · apologize for · capable of"),
                        ("PRONUNCIATION", "linking the preposition to the -ing form")])
    df = {"ambition": "a strong wish to achieve something", "attempt": "a try at doing something",
          "breakthrough": "an important success after a long effort", "defeat": "losing a game, a fight or a vote",
          "flop": "a complete failure (informal)", "obstacle": "something that stands in your way",
          "outcome": "the final result", "triumph": "a great victory"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:28mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what counts as success?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What does success mean to you?", "Which success are you proud of?", "Have you ever learned something from a failure?"], "START TALKING")}</div></div>
{sub("A", "Winning and losing. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What was your last attempt at something new?", "What is the biggest obstacle to learning a language?", "Is a defeat always a failure?"], "USE THE WORDS")}""",
    30, """<ol><li>Accept small successes: a recipe, a phone call in English.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("The vote we lost: headings · true, false or not given",
                      "dependent prepositions + -ing", "Choose · complete · Use it (oral)",
                      "linking (37.2) · compare two pictures · apologize and insist · discuss", "success idioms · prepositions in context · writing: an article", listen_label="Reading"),
        """MARCH. The car-free Sunday was REJECTED (24 to 21). DANNY writes about it on his blog. MRS. LIMA, president of the neighborhood association, proposed a smaller trial (one Sunday a month for three months), and it was approved. BRUNO ran fifteen kilometers. Vocabulary to Go 45 is the source topic; the text is original.""",
        """<i>succeed to do</i>; <i>insist to do</i>; <i>look forward to see</i>; <i>depend of</i> (depend on); <i>capable to</i>; <i>thanks for to come</i>.""",
        "Track 37.1 The vote we lost (read by Danny; comments by Mrs. Lima, Bruno and Fernanda; natural and slow) · Track 37.2 Repeat: prepositions"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .6mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .3mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("An evening of folding chairs", 1), ("The other side worked harder", 2), ("Answers nobody heard", 3), ("A smaller second try", 4), ("What we gained", 5), ("The runner's view", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("The street will be closed every Sunday.", "F: one a month, as a trial"), ("Mr. Nogueira visited people at home.", "T"),
          ("The baker voted against the idea.", "NG"), ("Mrs. Lima said sorry to the members.", "T"),
          ("Danny is sure that losing is good for you.", "F: he is not convinced")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: the vote we lost", "12 min")}
{audiocard(["37.1 · NATURAL", "37.1 · SLOW"])}
<h4 style="margin:.5mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:7.8pt;line-height:1.26">{text}</div>
<div class="box" style="margin:.5mm 0;font-size:7.6pt;line-height:1.2">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8pt;line-height:1.55">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8pt;line-height:1.28">{tfl}</ol>""",
    28, """<ol><li>Extra: <i>How does Danny feel at the beginning and at the end? Which sentence shows the change?</i></li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.dependent_prep_ing)

    # Page 4 - Practice
    ex = [(["in", "on"], "in", "He succeeded", "finding a job."), (["on", "to"], "on", "She insisted", "driving us home."),
          (["to", "for"], "to", "They objected", "paying more."), (["of", "for"], "of", "He accused me", "taking his seat."),
          (["from", "of"], "from", "The noise prevented me", "sleeping."), (["at", "in"], "at", "Are you good", "remembering names?")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    rw = [("“I'm sorry I'm late,” he said. (apologized)", "He apologized for being late."),
          ("“No, I'll pay,” she said again and again. (insisted)", "She insisted on paying."),
          ("I can't wait to see you. (looking forward)", "I'm looking forward to seeing you."),
          ("We couldn't win. (no chance)", "We had no chance of winning."),
          ("“Well done, you passed!” I said to Ana. (congratulated)", "I congratulated Ana on passing.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: which preposition?", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite using the word in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["I'm really good at… but I have difficulty in…", "I'm looking forward to…", "I once succeeded in…"], "USE IT: FINISH THE SENTENCES ALOUD")}""",
    30, """<ol><li>B: the verb after the preposition must end in -ing.</li></ol>""")

    # Page 5 - Speaking
    card = ("Your teacher organized a party for you, but almost nobody came. They feel it was a complete flop. You were late and forgot to invite two friends. Apologize, then insist on helping to organize a second one.")
    b.page(f"""{sec(5, "Speaking: a second try", "18 min")}
{audiocard(["37.2"])}
{sub("A", "Listen and repeat. Link the preposition to the verb: succeeded_in passing.", "2 min", "37.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. How do these people feel? What might they do next?", "5 min")}
<div class="box sand"><h4>APOLOGIZING AND CHEERING UP</h4><p style="margin:0;font-size:8.3pt"><i>I'm so sorry for… · Don't blame yourself for… · I insist on… · You're capable of… · At least you succeeded in… · How about trying again?</i></p></div>
{sub("C", "Role-play with your teacher: after a flop. Then change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Do schools and companies allow people to fail?", "3 min")}""",
    32, """<ol><li>C: listen for apologize for, insist on and blame yourself for.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("pass with flying colors", "succeed with a very high result"), ("fall flat", "fail to have the effect you wanted"), ("hit the jackpot", "have a big, lucky success"),
           ("go down the drain", "be completely wasted"), ("make it", "succeed in the end"), ("blow your chance", "waste an opportunity")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    st = [("I'm thinking", "about", "changing jobs."), ("Thank you", "for", "helping me."), ("It depends", "on", "getting the money."),
          ("She's capable", "of", "running the whole team."), ("He has difficulty", "in", "getting up early."), ("I'm not used", "to", "speaking in public.")]
    stl = "".join(f"<li>{a} {A(p, 'min-width:12mm')} {e}</li>" for a, p, e in st)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Success idioms. Match: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
{sub("B", "Write the preposition.", "")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{stl}</ol>
{lean.watch_out([("It depends of the weather.", "It depends on the weather.", "always <i>on</i>."), ("I succeeded to do it.", "I managed to do it.", "or <i>succeeded in doing</i>."), ("He's capable to win.", "He's capable of winning.", "<i>able to</i>, <i>capable of</i>.")])}
{lean.writing_task(sub, "Write an article for a student website: “A failure that taught me something”.", "I used to think that failing was the worst thing that could happen…", ["a title", "what happened", "what you learned", "three dependent prepositions", "150–200 words"], "I can talk about success and failure using dependent prepositions.", words="150–200")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. In the article, check preposition + -ing. Next class: Unit 38, Optimism and pessimism.</p>""")

    b.extra("Audio script", f"""
{sub("37.1", "The vote we lost (natural and slow; Danny; comments by Mrs. Lima, Bruno and Fernanda)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("37.2", "Repeat: prepositions")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 37 - Success and failure")
