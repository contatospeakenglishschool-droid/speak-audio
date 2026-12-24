# Speak! Independence B2 - Unit 18 "Household problems" (all English) - lean format, B2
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
setup(band="B2 · UNIT 18", audio_json="audio_b2-unit-18.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-18"]
S181 = [x.split(": ", 1) for x in _r["18.1 Water everywhere"].split("\n")]
S182 = [x.split(": ", 1)[1] for x in _r["18.2 Repeat: emphatic do, does, did"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 18", "Household problems", "Leaks, breakdowns and repairs · <b>emphatic do, does, did</b>",
                       [("YOU CAN", "report problems at home, insist or contradict politely, and ask for repairs"),
                        ("LANGUAGE", "leak · flicker · clog · drip · valve · I did call · she does tell · you do live"),
                        ("PRONUNCIATION", "stress on the auxiliary")])
    df = {"bucket": "an open container for carrying water", "clogged": "blocked, so that water cannot go through",
          "drip": "fall in small drops", "flicker": "go on and off quickly, like a bad light",
          "fuse": "a safety part that cuts off the electricity", "leak": "let water or gas escape through a hole",
          "plumber": "a person who repairs pipes", "valve": "the part that opens or closes the water"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: it's broken again", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What was the last thing that broke at home?", "Can you repair things yourself?", "Who do you call when something goes wrong?"], "START TALKING")}</div></div>
{sub("A", "Problem words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What is the most annoying problem in a home?", "Do you know where to turn off the water?", "Have you ever had a leak?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>leak</i> and <i>drip</i> are also nouns: <i>There's a leak</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Water everywhere: true or false · who says it? · infer",
                      "emphatic do, does, did · stress on the auxiliary", "Choose and rewrite · collocations · Use it (oral)",
                      "auxiliary stress (18.2) · compare two pictures · role-play: calling the landlord · discussion", "home idioms · word building · writing: a formal email", "Listening"),
        """JULY. DANNY and BRUNO have had the keys to the flat for eight days. The pipe under the sink is leaking, the shower is cold, a window does not close, the fridge is noisy, a light flickers and the toilet keeps running. NEIDE, the owner, is not answering. MRS. LIMA comes in, finds the valve behind the washing machine and tells them to send a list with photos. VtG 43 is the source topic; the dialogue is original.""",
        """<i>I did called</i>; <i>she does tells</i>; <i>I do am</i> (stress <i>am</i> instead); using emphatic <i>do</i> in every sentence; <i>I did call you</i> said without stress.""",
        "Track 18.1 Water everywhere (Danny, Bruno and Mrs. Lima; natural and slow) · Track 18.2 Repeat: emphatic do, does, did"))

    # Page 2 - Listening
    tf = [("Bruno has not noticed the water.", "F: he did notice"), ("They have had the keys for more than a month.", "F: eight days"),
          ("Bruno has tried to call Neide.", "T"), ("The shower has no hot water.", "T"),
          ("Mrs. Lima knows where the valve is.", "T"), ("Mrs. Lima thinks Neide will refuse to help.", "F: she will fix it")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("I did call her!", "Bruno"), ("Oh, you two do live like this.", "Mrs. Lima"), ("She did say something about a washing machine.", "Danny"), ("Neide does tell people.", "Mrs. Lima"), ("I did say we should stay close.", "Bruno")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:20mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: water everywhere", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Danny and Bruno's second week in the new flat.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["18.1 · NATURAL", "18.1 · SLOW"])}
{sub("B", "Listen again. Who says it: Danny, Bruno or Mrs. Lima?", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Mrs. Lima say the list is useful <i>for once</i>? {A("Danny's lists usually do not lead to action", "min-width:60mm")}</p>
{talk(["Would you let a neighbor walk in if your door was open?", "Who is more useful in an emergency, Danny or Bruno?"])}""",
    30, """<ol><li>Before listening: <i>What can go wrong in the first week in a new home?</i></li>
<li>Ask the student to mark every stressed <i>do, does, did</i>.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.emphatic_do)

    # Page 4 - Practice
    ex = [(["do", "does"], "does", "The fridge", "make a strange noise."), (["do", "did"], "did", "I", "lock the door last night!"),
          (["call", "called"], "call", "We did", "the plumber."), (["know", "knows"], "know", "She does", "the neighbors."),
          (["do", "does"], "do", "You", "look tired."), (["is", "does"], "is", "It", "broken, I promise.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("You didn't pay the bill. (Answer: I paid it!)", "I did pay it!"),
          ("Your flatmate never cleans. (He cleans sometimes.)", "He does clean sometimes."),
          ("You don't like this flat. (I like it.)", "I do like this flat."),
          ("Nobody told you about the valve. (Neide told us.)", "Neide did tell us."),
          ("The shower isn't working. It worked yesterday.", "It did work yesterday.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    cl = [("turn off", "the water"), ("change", "a light bulb"), ("unclog", "a drain"), ("call", "a plumber"), ("fix", "a leak")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: I did call!", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Answer with emphasis, using do, does or did.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Repair collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["Name something you do enjoy about housework.", "Something you did promise to do and haven't done yet?", "What does annoy you about your home?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A6: with <i>be</i> we stress the verb itself; we do not add <i>do</i>.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are the landlord. You think the tenant broke the washing machine. Doubt what they say at first (Are you sure you didn't…?), then agree on who pays and when the repair will be done.")
    b.page(f"""{sec(5, "Speaking: hello, landlord?", "18 min")}
{audiocard(["18.2"])}
{sub("A", "Listen and repeat. Stress DO, DOES and DID.", "2 min", "18.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S182))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which problem would you fix yourself?", "5 min")}
<div class="box sand"><h4>INSISTING POLITELY</h4><p style="margin:0;font-size:8.3pt"><i>I did tell you about it. · I do understand, but… · It really does need fixing. · I did send photos. · Could you send someone by Friday?</i></p></div>
{sub("C", "Role-play: you are a tenant with a broken washing machine. Your teacher is the landlord.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Should everyone learn to do basic repairs?", "3 min")}""",
    32, """<ol><li>C: listen for one or two well-placed emphatic forms, not one in every sentence.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("hit the roof", "become very angry"), ("on the blink", "not working properly"), ("through the roof", "extremely high, especially prices"),
           ("a drop in the bucket", "a very small amount compared with what is needed"), ("make yourself at home", "relax as if it were your house"), ("do-it-yourself", "repairing things without a professional")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:44mm')}</li>" for k in order2)
    nn = [("repair (person)", "repairer"), ("leak (noun)", "leakage"), ("electric (person)", "electrician"), ("break (noun, a failure)", "breakdown"), ("damage (adj.)", "damaged"), ("install (noun)", "installation")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "House idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I did called you.", "I did call you.", "base form after <i>did</i>."), ("She does knows.", "She does know.", "base form after <i>does</i>."), ("I do am tired.", "I AM tired.", "with <i>be</i>, stress the verb.")])}
{lean.writing_task(sub, "You rent a flat with problems and your landlord has not answered your messages. Write a formal email: describe two problems, say what you did and ask for repairs by a date.", "Dear Ms. …, I am writing about two problems in the flat…", ["reason for writing, problems, what you have done, request, closing", "one emphatic <i>do</i> or <i>did</i> (<i>I did inform you…</i>)", "a clear date", "formal style, no contractions", "150–200 words"], "I can report problems at home, insist or contradict politely, and ask for repairs.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the email, check the order and the register. Next class: Unit 19.</p>""")

    b.extra("Audio script", f"""
{sub("18.1", "Water everywhere (natural and slow; Bruno, Danny and Mrs. Lima)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S181)}</div>
{sub("18.2", "Repeat: emphatic do, does, did")}
<p>{" · ".join(S182)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 18 - Household problems")
