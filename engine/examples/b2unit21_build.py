# Speak! Independence B2 - Unit 21 "Discussing opinions" (all English) - lean format, B2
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
setup(band="B2 · UNIT 21", audio_json="audio_b2-unit-21.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-21"]
S211 = [x.split(": ", 1) for x in _r["21.1 The first episode"].split("\n")]
S212 = [x.split(": ", 1)[1] for x in _r["21.2 Repeat: comment adverbs"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 21", "Discussing opinions", "Agreeing, disagreeing and showing attitude · <b>comment adverbs</b>",
                       [("YOU CAN", "give and defend an opinion, accept the other side and disagree politely"),
                        ("LANGUAGE", "apparently · frankly · admittedly · obviously · presumably · personally"),
                        ("PRONUNCIATION", "comment adverbs: stress and pause")])
    df = {"argue": "give reasons for or against something", "biased": "unfairly preferring one side",
          "compromise": "an agreement where each side gives up something", "debate": "a formal discussion with different opinions",
          "in favor": "supporting an idea", "issue": "an important topic that people discuss",
          "object": "say that you are against something", "viewpoint": "a way of thinking about a subject"}
    words = sorted(df)
    order = [5, 2, 7, 0, 4, 1, 6, 3]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what do you think?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Do you enjoy discussing opinions, or do you avoid it?", "Which topic always starts an argument in your family?", "Who do you usually agree with?"], "START TALKING")}</div></div>
{sub("A", "Opinion words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What issue do people in your neighborhood argue about?", "When is it better to compromise?", "Is any news source completely free from being biased?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>object</i> as a verb is stressed on the second syllable: ob-JECT; then <i>object to</i> + noun / -ing.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("The first episode: true or false · who thinks it? · infer",
                      "comment adverbs: meaning and position", "Choose and rewrite · disagreeing politely · Use it (oral)",
                      "stress and pause (21.2) · compare two pictures · debate with role cards · discussion", "opinion idioms · word building · writing: an opinion essay", "Listening"),
        """BLOCK 3 opens. SEPTEMBER. DANNY starts a podcast, <i>The Second Year</i>, at his kitchen table. Episode one: should the street be closed to cars on Sundays? FERNANDA is in favor; MRS. LIMA is worried about her hostel guests and their suitcases. The neighborhood association will elect a new president soon, and Mrs. Lima is not saying whether she will run. EfL Upper 11 is the source topic; the dialogue is original and the street is fictional.""",
        """<i>Actually</i> used as <i>now</i> (atualmente → <i>currently</i>); <i>for me, I think</i> (say <i>personally</i>); <i>I'm agree</i> (say <i>I agree</i>); <i>depends of</i> (say <i>depends on</i>).""",
        "Track 21.1 The first episode (Danny, Fernanda and Mrs. Lima; natural and slow) · Track 21.2 Repeat: comment adverbs"))

    # Page 2 - Listening
    tf = [("The podcast is recorded in a studio.", "F: at Danny's kitchen table"), ("The street would close every day.", "F: only on Sundays"),
          ("Fernanda wants a quieter street.", "T"), ("Mrs. Lima admits that traffic is a problem.", "T"),
          ("The baker is against the idea.", "F: he is in favor"), ("The association will soon elect a president.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("Children could play in the street.", "Fernanda"), ("Guests with suitcases are a problem.", "Mrs. Lima"), ("Taxis could stop at the corner.", "Fernanda"), ("I can't carry bags on Sundays.", "Danny"), ("Someone should listen to both sides.", "Mrs. Lima")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:20mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: the first episode", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Danny's new podcast, <i>The Second Year</i>: a car-free street on Sundays?</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["21.1 · NATURAL", "21.1 · SLOW"])}
{sub("B", "Listen again. Whose idea is it: Danny's, Fernanda's or Mrs. Lima's?", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Mrs. Lima want the microphone off? {A("she may want to run for president but does not want to say it yet", "min-width:60mm")}</p>
{talk(["Who makes the stronger argument, Fernanda or Mrs. Lima?", "Would you vote for a car-free Sunday on your street?"])}""",
    30, """<ol><li>Before listening: <i>What would change if your street had no cars for a day?</i></li>
<li>Ask the student to write down every adverb that shows an opinion.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.comment_adverbs)

    # Page 4 - Practice
    ex = [(["Apparently", "Frankly"], "Apparently", "I haven't checked, but someone told me:", "the bakery is closing."),
          (["Admittedly", "Presumably"], "Admittedly", "You have a point.", ", it is expensive."),
          (["Frankly", "Supposedly"], "Frankly", "My honest opinion?", ", it's a terrible idea."),
          (["obviously", "actually"], "actually", "You think I hate the plan, but I", "like it."),
          (["Unfortunately", "Hopefully"], "Hopefully", "", ", they'll listen to us."),
          (["currently", "actually"], "currently", "I'm", "studying English twice a week.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("I heard that the mayor likes the plan. (apparently)", "Apparently, the mayor likes the plan."),
          ("My honest view is that nobody will come. (to be honest)", "To be honest, nobody will come."),
          ("I accept that I haven't read the proposal. (admittedly)", "Admittedly, I haven't read the proposal."),
          ("I suppose you've already voted. (presumably)", "Presumably, you've already voted."),
          ("In my opinion, it's fair. (as far as)", "As far as I'm concerned, it's fair.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    cl = [("I see your", "point, but…"), ("I'm not so", "sure about that."), ("That's true up to a", "point."), ("With all due", "respect, I disagree."), ("Let's agree to", "disagree.")]
    cbank = " · ".join(["a", "disagree", "point", "respect", "sure"])
    keys = [("I see your", "point", ", but…"), ("I'm not so", "sure", "about that."), ("That's true up to", "a", "point."), ("With all due", "respect", ", I disagree."), ("Let's agree to", "disagree", ".")]
    cll = "".join(f"<li>{keys[k][0]} {gap(keys[k][1], 18)} {keys[k][2]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: frankly speaking", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite. Start with the words in parentheses.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Disagreeing politely: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["Frankly, what do you think of social media?", "Name something you surprisingly enjoy.", "What is apparently true about your city?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A4: <i>actually</i> corrects an idea. A6: <i>currently</i> = now.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are a shop owner who is against car-free Sundays: customers can't park and you will lose money. Disagree politely, admit one advantage, and accept a compromise only if the student offers a good one.")
    b.page(f"""{sec(5, "Speaking: car-free Sundays", "18 min")}
{audiocard(["21.2"])}
{sub("A", "Listen and repeat. Stress the adverb and pause.", "2 min", "21.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S212))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which street would you rather live on, and why?", "5 min")}
<div class="box sand"><h4>GIVING AND DEFENDING AN OPINION</h4><p style="margin:0;font-size:8.3pt"><i>Personally, I'd say… · Admittedly…, but… · As far as I'm concerned… · I see your point, but… · Would you accept a compromise?</i></p></div>
{sub("C", "Debate: you are in favor of closing the street on Sundays. Your teacher is against. Find a compromise.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Is it possible to disagree with friends and stay friends?", "3 min")}""",
    32, """<ol><li>C: listen for at least three different attitude markers and one concession.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("sit on the fence", "refuse to choose a side"), ("see eye to eye", "agree completely"), ("speak your mind", "say exactly what you think"),
           ("food for thought", "something worth thinking about"), ("a bone of contention", "the thing people disagree about"), ("play devil's advocate", "argue against something just to test it")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:44mm')}</li>" for k in order2)
    nn = [("agree (noun)", "agreement"), ("argue (noun)", "argument"), ("oppose (noun)", "opposition"), ("bias (adj.)", "biased"), ("persuade (adj.)", "persuasive"), ("decide (noun)", "decision")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Opinion idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I'm agree with you.", "I agree with you.", "<i>agree</i> is a verb."), ("It depends of the day.", "It depends on the day.", "<i>depend on</i>."), ("Actually, I work at a bank. (= now)", "Currently, I work at a bank.", "<i>actually</i> = in fact.")])}
{lean.writing_task(sub, "Should streets in your city be closed to cars one day a week? Write an opinion essay: introduction, two reasons, the other side and a conclusion.", "In many cities, the question of who the street belongs to is becoming more important. Personally, …", ["clear opinion in the introduction", "two reasons with examples", "one concession (<i>Admittedly, …</i>)", "three comment adverbs", "150–200 words"], "I can give and defend an opinion, accept the other side and disagree politely.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the essay, check the concession and the adverb position. Next class: Unit 22.</p>""")

    b.extra("Audio script", f"""
{sub("21.1", "The first episode (natural and slow; Danny, Fernanda and Mrs. Lima)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S211)}</div>
{sub("21.2", "Repeat: comment adverbs")}
<p>{" · ".join(S212)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 21 - Discussing opinions")
