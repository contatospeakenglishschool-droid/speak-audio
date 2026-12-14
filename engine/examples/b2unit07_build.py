# Speak! Independence B2 - Unit 07 "Personality" (all English) - lean format, B2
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
setup(band="B2 · UNIT 07", audio_json="audio_b2-unit-07.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-07"]
S072 = [x.split(": ", 1)[1] for x in _r["07.2 Repeat: compound adjectives"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 07", "Personality", "Introverts, extroverts and first impressions · <b>compound adjectives and word building</b>",
                       [("YOU CAN", "describe people's personality with precision, talk about introverts and extroverts, and build new words with prefixes and suffixes"),
                        ("LANGUAGE", "enthusiastic · gregarious · impulsive · reflective · reserved · self-conscious · timid · witty · warm-hearted · level-headed · thick-skinned · two-faced · set in your ways"),
                        ("PRONUNCIATION", "stress in compound adjectives (warm-HEARTed)")])
    df = {"enthusiastic": "showing a lot of excitement and interest", "gregarious": "enjoying the company of other people very much",
          "impulsive": "acting suddenly, without thinking first", "reflective": "thinking carefully and deeply about things",
          "reserved": "slow to show feelings or share opinions", "self-conscious": "worried about what other people think of you",
          "timid": "shy and easily frightened", "witty": "clever and funny with words"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: who are you at a party?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["At a party, are you usually in the middle of the group or in a quiet corner?", "Do you get energy from being with people, or do you need time alone to recharge?", "Are first impressions usually right? Give an example."], "START TALKING")}</div></div>
{sub("A", "Personality traits. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which three words describe you best? And your best friend?", "Which traits are typical of extroverts? And of introverts?", "Is it better to be impulsive or reflective when you travel?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: introduces the topic of the reading (introverts and extroverts) in a personal way.</li>
<li>A: the adjectives come from the Linguahouse text and its opposites exercise. Point out the stress: <i>gre<b>GAR</b>ious, enthusi<b>AS</b>tic, im<b>PUL</b>sive</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: why is it mentioned? · true, false or not given · find the words",
                      "compound adjectives (warm-hearted, self-confident, outgoing) · prefixes and suffixes", "Compound adjectives · word building · Use it (oral)",
                      "stress in compounds (07.2) · describe someone you know · what does the job need? · long turn: can people change?", "personality idioms · nouns from adjectives · writing: a reference", "Reading"),
        """APRIL at the hostel. Two new guests arrive on the same day: TIAGO, a salesman from Recife on a three-week course, the life of the party (learns all twenty names by dinnertime, tells Mrs. Lima jokes, invites everyone to a samba bar), and INGRID, a software tester from Oslo who reads in a corner with tea ("I've already spent all my social energy for today"). Bruno thinks she is cold. By Thursday: Tiago admits he rehearses his course presentations in the bathroom mirror; Ingrid quietly washes all the dishes when Mrs. Lima hurts her back. Danny wonders if he is really an extrovert: after work he hides in the hammock he brought back from the Amazon. Nadia: "ambivert"; Bruno: "tired". Lesson: first impressions are often wrong. Comments by Nadia, Bruno (apologized to Ingrid) and Mrs. Lima ("I need both"). Tiago and Ingrid are one-off guests and have no voice. The Linguahouse lesson is a magazine text on introverts and extroverts plus vocabulary exercises; we wrote an original blog post and kept the vocabulary.""",
        """dropping <i>-ed</i> in compounds (<i>she's very warm-heart</i>); the wrong negative prefix (<i>unpatient, inresponsible</i>); adjective for noun (<i>I have a lot of confident</i>); false friends <i>sensible</i> and <i>pretentious</i>.""",
        "Track 07.1 The quiet guest and the life of the party (Danny reads his blog; comments by Nadia, Bruno and Mrs. Lima; natural and slow) · Track 07.2 Repeat: compound adjectives"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    why = [("the samba bar (P1)", "an example of how outgoing Tiago is"),
           ("the cup of tea (P2)", "she sat alone, so Bruno judged her unfriendly"),
           ("the bathroom mirror (P4)", "Tiago is less confident than he looks"),
           ("the hammock (P5)", "where Danny goes to be alone after work")]
    whyl = "".join(f"<li>{x} {A(y, 'min-width:30mm')}</li>" for x, y in why)
    tf = [("Tiago is staying at the hostel for three weeks.", "T"), ("Bruno thought Ingrid was rude when she spoke to him.", "F: he decided before she spoke"),
          ("Ingrid went to the samba bar on her second night.", "NG"), ("Ingrid told everyone that she had washed the dishes.", "F: she did it quietly"),
          ("Danny now thinks he may not be a pure extrovert.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    fw = [("relaxed and calm (P1)", "easygoing"), ("show or tell (P3)", "reveal"), ("practices before a performance (P4)", "rehearses"),
          ("too fast to form an opinion (P6)", "quick to judge")]
    fwl = "".join(f"<li>{d} {A(w, 'min-width:24mm')}</li>" for d, w in fw)
    b.page(f"""{sec(2, "Reading: the quiet guest and the life of the party", "12 min")}
<div class="box" style="margin:0 0 .5mm;font-size:7.8pt;line-height:1.3"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
<div class="box sand" style="margin:0 0 .5mm;font-size:7.7pt;line-height:1.28"><h4 style="margin-bottom:.5mm">COMMENTS</h4>{com}</div>
{audiocard(["07.1 · NATURAL", "07.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("A", "Why does Danny mention…?", "3 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0">{whyl}</ol></div><div style="flex:1.15">
{sub("B", "True, false or not given?", "3 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0">{tfl}</ol></div></div>
{sub("C", "Find the words.", "2 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0;columns:2;column-gap:5mm">{fwl}</ol>""",
    26, """<ol><li>Before reading, ask: <i>What do you think when a new person sits alone in a corner?</i> Let the student read silently first; the audio is optional support. B: NG = not given.</li>
<li>Then ask the student to underline the compound adjectives and the words with prefixes or suffixes (<i>outgoing, easygoing, fearless, unfriendly, warm-hearted, self-confident…</i>). They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.compound_adjectives_affixes)

    # Page 4 - Practice
    ca = [("Nothing you say can hurt my uncle. He's very", "thick-skinned", "."),
          ("Be careful with Marta. She's nice to your face, but she criticizes you behind your back. She's so", "two-faced", "."),
          ("Our manager stays calm even in a crisis. She's very", "level-headed", "."),
          ("He forgot his keys, his wallet and his own birthday. He's terribly", "absent-minded", "."),
          ("Since he won the prize, he talks only about himself. He's become really", "big-headed", "."),
          ("My grandfather never accepts new ideas. He can be a bit", "narrow-minded", "."),
          ("The smallest thing makes my neighbor shout. He's so", "hot-tempered", ".")]
    cbank = sorted(w for _, w, _ in ca)
    cal = "".join(f"<li>{a} {gap(w, 26)}{z}</li>" for a, w, z in ca)
    wb = [("patient", "impatient"), ("responsible", "irresponsible"), ("honest", "dishonest"), ("mature", "immature"), ("reliable", "unreliable"), ("sensitive", "insensitive")]
    wbl = "".join(f"<li>{x} → {A(y, 'min-width:24mm')}</li>" for x, y in wb)
    sf = [("Ingrid always thinks of other people. She's very", "thought", "thoughtful"), ("Tiago isn't afraid of anything. He's", "fear", "fearless"),
          ("Bruno wants to run a marathon abroad. He's very", "ambition", "ambitious"), ("Rafa writes songs and paints. He's really", "create", "creative")]
    sfl = "".join(f"<li>{a} {gap(c, 22)} ({w}).</li>" for a, w, c in sf)
    b.page(f"""{sec(4, "Practice: warm-hearted, fearless, unfriendly", "10 min")}
{sub("A", "Complete with: " + " · ".join(cbank) + ".", "4 min")}
<ol style="line-height:1.6;font-size:8.4pt;margin:0">{cal}</ol>
<div style="display:flex;gap:5mm"><div style="flex:1">
{sub("B", "Make the opposites with un-, dis-, im-, in- or ir-.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{wbl}</ol></div><div style="flex:1.3">
{sub("C", "Complete with an adjective made from the word.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{sfl}</ol></div></div>
{talk(["Are you more level-headed or hot-tempered in traffic?", "Which is worse in a friend: being two-faced or being unreliable?", "Have you ever been absent-minded at an important moment?", "Is it possible to be self-confident and self-conscious at the same time?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: the Linguahouse compound adjectives with new sentences (<i>self-centered</i> and <i>warm-hearted</i> are in the reading and the grammar page).</li>
<li>B: ask the student to say the rule for each prefix (<i>im-</i> before <i>p</i> and <i>m</i>, <i>ir-</i> before <i>r</i>).</li>
<li>Use it: push for qualifying words (<i>a bit, rather, extremely</i>).</li></ol>""")

    # Page 5 - Speaking
    jobs = ["a nurse", "a politician", "a stand-up comedian", "a tour guide", "a judge", "a flight attendant"]
    b.page(f"""{sec(5, "Speaking: what are they really like?", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: DESCRIBING PERSONALITY WITH PRECISION</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>softening</th><th>tendencies</th><th>contrast</th></tr>
<tr><td><i>She's a bit on the quiet side. · He can be rather impatient at times. · She isn't exactly outgoing.</i></td><td><i>He tends to be… · She's hardly ever… · He's the kind of person who…</i></td><td><i>At first she seems…, but deep down… · He comes across as…, but actually…</i></td></tr></table></div>
{audiocard(["07.2"])}
{sub("A", "Listen and repeat. Notice the stress on the second part: warm-HEARTed.", "2 min", "07.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S072))}</p>
{sub("B", "Describe someone you know whose first impression was wrong. What did you think at first? What are they really like? Use at least four words from this unit.", "5 min")}
{sub("C", "What personality traits do you need for these jobs? What traits would be a problem? Agree on the top two for each.", "5 min")}
<div class="bank">{" · ".join(jobs)}</div>
{sub("D", "Long turn (1 minute to plan, 2 minutes to talk): Does society reward extroverts more than introverts? Can people change their basic personality?", "4 min")}""",
    32, """<ol><li>B comes from the Linguahouse task "describe your friends"; the reading gives a model (Ingrid and Tiago). Push for the softening language.</li>
<li>C replaces the Linguahouse list (philanthropist, dictator, businessman) with jobs the student knows. D comes from the Linguahouse talking point.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("keeps to himself", "doesn't socialize much with other people"), ("speaks her mind", "says exactly what she thinks"),
           ("is set in his ways", "doesn't want to change his habits or opinions"), ("has a fiery temper", "gets angry very easily"),
           ("rubs people the wrong way", "annoys people without meaning to"), ("is generous to a fault", "gives too much to other people"),
           ("has a chip on his shoulder", "feels inferior and angry about it")]
    order2 = [3, 0, 5, 2, 6, 1, 4]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:34mm')}</li>" for k in order2)
    nn = [("generous", "generosity"), ("confident", "confidence"), ("lazy", "laziness"), ("honest", "honesty"), ("patient", "patience"), ("curious", "curiosity")]
    nnl = "".join(f"<li>{a} → {A(n, 'min-width:18mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Personality idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 32, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: NOUNS FROM ADJECTIVES (-ITY, -ENCE, -NESS, -Y)</h4>
<ol style="line-height:1.6;font-size:8.5pt;margin:0;columns:3;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("She's very warm-heart.", "She's very warm-hearted.", "compound adjectives with a noun end in <i>-ed</i>."), ("He's so unpatient.", "He's so impatient.", "<i>im-</i> before <i>p</i>."), ("I'd like more confident.", "I'd like more confidence.", "use the noun after <i>more</i>.")])}
{lean.writing_task(sub, "A friend is applying for a job as a tour guide at City Steps. Write a reference for them: how you know them, their personality, a real example of their best quality, and one small weakness (described politely).", "I am happy to recommend… I have known her/him for…", ["a formal opening and how you know the person", "three personality traits with examples", "one weakness, softened (<i>can be a bit… at times</i>)", "a clear recommendation to finish", "150–200 words"], "I can describe people's personality with precision, talk about introverts and extroverts, and build new words with prefixes and suffixes.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. A is the Linguahouse idioms exercise with definitions instead of names. A reference is a typical B2 writing genre: check the formal tone and the softened weakness. Next class: Unit 08, Feelings.</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Danny:</b> {TITLE}. {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("07.1", "The quiet guest and the life of the party (natural and slow; Danny reads his blog; comments by Nadia, Bruno and Mrs. Lima)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("07.2", "Repeat: compound adjectives")}
<p>{" · ".join(S072)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 07 - Personality")
