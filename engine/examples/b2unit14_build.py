# Speak! Independence B2 - Unit 14 "Procrastination" (all English) - lean format, B2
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
setup(band="B2 · UNIT 14", audio_json="audio_b2-unit-14.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-14"]
S141 = [x.split(": ", 1) for x in _r["14.1 We'll do it tomorrow"].split("\n")]
S142 = [x.split(": ", 1)[1] for x in _r["14.2 Repeat: perfect infinitive and gerund"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 14", "Procrastination", "Putting things off · <b>perfect infinitive and perfect gerund</b>",
                       [("YOU CAN", "talk about habits and excuses, admit or deny what you have done, and express regret"),
                        ("LANGUAGE", "put off · postpone · get around to · distraction · willpower · seem to have · regret having"),
                        ("PRONUNCIATION", "weak 'have': to have /təv/")])
    df = {"distraction": "something that takes your attention away", "excuse": "a reason you give for not doing something",
          "get around to": "finally find the time to do something", "motivation": "the wish to do something",
          "postpone": "arrange something for a later time", "priority": "the thing you must do first",
          "to-do list": "the things you have to do, written down", "willpower": "the strength to control what you do"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: I'll do it tomorrow", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What are you putting off at the moment?", "What do you do when you should be doing something else?", "Do you work better with a deadline close?"], "START TALKING")}</div></div>
{sub("A", "Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What is your biggest distraction?", "What is the worst excuse you have ever given?", "Do to-do lists help you?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>put off</i> = <i>postpone</i>. Both take <i>-ing</i>: <i>I put off calling her</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny and Bruno's apartment hunt: true or false · who says it? · infer",
                      "perfect infinitive (to have done) · perfect gerund (having done)", "Choose and rewrite · collocations · Use it (oral)",
                      "weak 'have' (14.2) · compare two pictures · role-play: excuses · discussion", "idioms · word building · writing: a for-and-against essay", "Listening"),
        """JUNE, Sunday night. DANNY and BRUNO should have been looking for an apartment (they have talked about it since May). Danny is cleaning his sneakers; Bruno forgot to call the agency. MRS. LIMA says her cousin NEIDE has a two-bedroom apartment two streets away and wants to find someone by the end of the month. They agree to call. They have NOT moved or seen it yet. EfL 9 is the source topic; the dialogue is original.""",
        """<i>I seem to forgot</i>; <i>I regret to have said</i> for the past (say <i>regret having said</i>); <i>deny to have</i>; <i>I put off to call</i>; <i>of</i> instead of <i>have</i> (<i>to of done</i>).""",
        "Track 14.1 We'll do it tomorrow (Bruno, Danny and Mrs. Lima; natural and slow) · Track 14.2 Repeat: perfect infinitive and gerund"))

    # Page 2 - Listening
    tf = [("Danny and Bruno planned to look for apartments this weekend.", "T"), ("Bruno called the agency.", "F: he forgot"),
          ("Danny's list has many apartments on it.", "F: it's things he needs first"), ("Mrs. Lima believes they stayed because of her.", "F: they hate phone calls"),
          ("The cousin's apartment is near the hostel.", "T"), ("Danny and Bruno have already seen the apartment.", "F: not yet")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("I seem to have forgotten.", "Bruno"), ("Don't pretend to have thought about me.", "Mrs. Lima"), ("I deny having hidden.", "Bruno"), ("I regret not having started earlier.", "Danny"), ("You could pay for lunch here.", "Mrs. Lima")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:20mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: we'll do it tomorrow", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Sunday night. Danny and Bruno have been talking about renting an apartment since May.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["14.1 · NATURAL", "14.1 · SLOW"])}
{sub("B", "Listen again. Who says it: Danny, Bruno or Mrs. Lima?", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why is the end funny? {A("Bruno finds his own excuse: he has to finish Danny's sneakers", "min-width:60mm")}</p>
{talk(["Who is the bigger procrastinator, Danny or Bruno?", "Would you rent an apartment from a friend's relative? Why?"])}""",
    30, """<ol><li>Before listening: <i>Which jobs do people put off most?</i></li>
<li>Ask the student to note the verbs before <i>to have</i> and <i>having</i>.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.perfect_infinitive_gerund)

    # Page 4 - Practice
    ex = [(["to have left", "having left"], "to have left", "He seems", "his keys at home."), (["to have broken", "having broken"], "having broken", "She denied", "the printer."),
          (["to have met", "having met"], "having met", "I don't remember", "him."), (["to have finished", "having finished"], "to have finished", "I'd like", "by Friday."),
          (["to have read", "having read"], "to have read", "He pretended", "the report."), (["to have waited", "having waited"], "having waited", "I regret", "so long.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("It seems that I have lost my list. (seem)", "I seem to have lost my list."),
          ("I'm sorry I didn't call you. (regret)", "I regret not having called you."),
          ("He says he has read the whole contract. (claim)", "He claims to have read the whole contract."),
          ("She said she hadn't taken the money. (deny)", "She denied having taken the money."),
          ("I'm happy that I have met you. (happy)", "I'm happy to have met you.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    cl = [("make", "an excuse"), ("meet", "a deadline"), ("set", "priorities"), ("waste", "time"), ("lose", "motivation")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: I seem to have forgotten", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.5;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{exl}</ol>
{sub("B", "Rewrite with the word in brackets.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["What do you regret not having done last year?", "What would you like to have finished by December?", "What do people often pretend to have done?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: <i>regret not having called</i> and <i>regret not calling</i> are both correct.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are the student's flatmate or colleague. They promised to do something (pay a bill, send a report, clean the kitchen) and haven't. Ask what happened, don't accept the first excuse, and agree on a deadline.")
    b.page(f"""{sec(5, "Speaking: excuses, excuses", "18 min")}
{audiocard(["14.2"])}
{sub("A", "Listen and repeat. Notice the weak 'have': to have /təv/.", "2 min", "14.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S142))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. What might each person have done, or not done, this week?", "5 min")}
<div class="box sand"><h4>APOLOGIZING AND EXPLAINING</h4><p style="margin:0;font-size:8.3pt"><i>I'm sorry not to have told you. · I seem to have… · I meant to, but… · I can't deny having… · I promise to have it done by…</i></p></div>
{sub("C", "Role-play. You haven't done something you promised. Explain, apologize and agree on a new deadline with your teacher.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Is procrastination always a bad thing?", "3 min")}""",
    32, """<ol><li>B: encourage speculation: <i>He seems to have forgotten… · She must have planned…</i></li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("drag your feet", "delay something because you don't want to do it"), ("bite the bullet", "finally do something unpleasant"), ("leave it to the last minute", "do it just before the deadline"),
           ("get your act together", "start behaving in an organized way"), ("put your mind to it", "give something your full effort"), ("there's no time like the present", "it's best to do it now")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:44mm')}</li>" for k in order2)
    nn = [("motivate (noun)", "motivation"), ("distract (noun)", "distraction"), ("decide (noun)", "decision"), ("decide (adj., opposite)", "indecisive"), ("procrastinate (person)", "procrastinator"), ("organize (adj., opposite)", "disorganized")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I seem to forgot it.", "I seem to have forgotten it.", "<i>to have</i> + past participle."), ("He denied to have done it.", "He denied having done it.", "<i>deny</i> + -ing."), ("I put off to call her.", "I put off calling her.", "<i>put off</i> + -ing.")])}
{lean.writing_task(sub, "Write a for-and-against essay: “Working under pressure brings out the best in people.” Give both sides and your opinion at the end.", "Many people claim to work best at the last minute, but…", ["an introduction, a paragraph for, a paragraph against and a conclusion", "linking words (however, on the other hand)", "one perfect infinitive or perfect gerund", "formal style", "150–200 words"], "I can talk about habits and excuses, admit or deny what I have done, and express regret.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the essay, check balance and linking words. Next class: Unit 15.</p>""")

    b.extra("Audio script", f"""
{sub("14.1", "We'll do it tomorrow (natural and slow; Bruno, Danny and Mrs. Lima)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S141)}</div>
{sub("14.2", "Repeat: perfect infinitive and gerund")}
<p>{" · ".join(S142)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 14 - Procrastination")
