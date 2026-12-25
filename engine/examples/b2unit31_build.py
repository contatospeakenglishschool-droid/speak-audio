# Speak! Independence B2 - Unit 31 "Body language" (all English) - lean format, B2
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
setup(band="B2 · UNIT 31", audio_json="audio_b2-unit-31.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-31"]
S281 = [x.split(": ", 1) for x in _r["31.1 What I thought they were saying"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["31.2 Repeat: seem, appear and look"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 31", "Body language", "What we think people are saying · <b>seem, appear, look as if</b>",
                       [("YOU CAN", "describe gestures and say carefully how people seem to feel"),
                        ("LANGUAGE", "frown · shrug · fidget · seem to be · appear to have left · look as if"),
                        ("PRONUNCIATION", "weak to in seem to and to have")])
    df = {"cross your arms": "put one arm over the other on your chest", "fidget": "keep making small nervous movements",
          "frown": "move your eyebrows down because you are worried or annoyed", "lean forward": "move your body toward the person",
          "nod": "move your head down and up to say yes", "raise your eyebrows": "show surprise with the top part of your face",
          "shrug": "lift your shoulders to say you don't know", "slouch": "sit or stand with a bent back"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:24mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what is he saying?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How do you think this man feels? Why?", "Are you good at reading people?", "What do you do with your hands when you're nervous?"], "START TALKING")}</div></div>
{sub("A", "Body language. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which of these do you do in meetings?", "Which gesture is typically Brazilian?", "Is it easier to read people on video or face to face?"], "USE THE WORDS")}""",
    30, """<ol><li>Mime the words and let the student name them, then change roles.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("What I thought they were saying: headings · true, false or not given",
                      "seem, appear, look as if", "Choose · rewrite · Use it (oral)",
                      "weak to (31.2) · compare two pictures · guess from my body · discuss", "body idioms · word building · writing: an article", listen_label="Reading"),
        """JANUARY. DANNY writes on his blog about how badly he has read people on his city tours and on his street. Comments come from FERNANDA, MRS. LIMA and BRUNO. EfL Upper 13 is the source topic; the text is original.""",
        """<i>seems that he is</i>; <i>looks like tired</i>; <i>appears to left</i>; <i>nod with the head</i> (just <i>nod</i>). Note that the finger-and-thumb circle is rude in Brazil: treat it lightly.""",
        "Track 31.1 What I thought they were saying (read by Danny; comments by Fernanda, Mrs. Lima and Bruno; natural and slow) · Track 31.2 Repeat: seem, appear and look"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("A simple system", 1), ("Cold, not bored", 2), ("A costly gesture", 3), ("Too close", 4), ("Look for groups and changes", 5), ("Just ask", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("The German visitor enjoyed the tour.", "T"), ("He had lost his jacket in the hostel.", "F: he left it on the bus"),
          ("The waiter explained why he was upset.", "NG"), ("Danny stepped back because he disliked his neighbors.", "F: he wanted his usual space"),
          ("Danny thinks one gesture is enough to know how someone feels.", "F: one signal tells very little")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: what I thought they were saying", "12 min")}
{audiocard(["31.1 · NATURAL", "31.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.65">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.32">{tfl}</ol>""",
    28, """<ol><li>Extra: <i>Underline every seem, appear and look. What comes after each one?</i></li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.seem_appear_look)

    # Page 4 - Practice
    ex = [(["seems", "looks like"], "seems", "He", "to be asleep."), (["tired", "like tired"], "tired", "You look", "today."),
          (["to leave", "to have left"], "to have left", "The lights are off. They appear", "."), (["as if", "like to"], "as if", "She looks", "she's seen a ghost."),
          (["to be waiting", "waiting"], "to be waiting", "That man seems", "for someone."), (["It", "He"], "It", "", "appears that the bus is late.")]
    exl = "".join(f"<li>{a} {ch(o, r_)}{'' if e == '.' else ' '}{e}</li>" for o, r_, a, e in ex)
    rw = [("I think she is angry. (She seems…)", "She seems to be angry."),
          ("It looks like he forgot our meeting. (He appears…)", "He appears to have forgotten our meeting."),
          ("I think they are arguing. (They seem…)", "They seem to be arguing."),
          ("Your eyes are red. I think you have been crying. (You look as if…)", "You look as if you've been crying."),
          ("Apparently he didn't notice. (He doesn't seem…)", "He doesn't seem to have noticed.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: how does it look?", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite. Start with the words in parentheses.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["Look at your teacher: what do they seem to be doing?", "Look around you: what appears to have happened today?", "Finish: After a long day, I look as if…"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: accept <i>It seems that…</i> versions too.</li></ol>""")

    # Page 5 - Speaking
    card = ("Act without words, one at a time: you have just heard bad news · you are late for something · you have been running · you are trying not to laugh · you don't believe what you hear. The student guesses; answer yes or no and tell a short story.")
    b.page(f"""{sec(5, "Speaking: read me if you can", "18 min")}
{audiocard(["31.2"])}
{sub("A", "Listen and repeat. Notice the weak to: seem_to_be, appear_to_have.", "2 min", "31.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. How do the people seem to feel? What do they appear to have been talking about?", "5 min")}
<div class="box sand"><h4>GUESSING POLITELY</h4><p style="margin:0;font-size:8.3pt"><i>You seem a bit… · You look as if… · Have I got that wrong? · Is everything OK? · I might be mistaken, but…</i></p></div>
{sub("C", "Your teacher acts a situation without words. Say how they seem and guess what has happened. Then change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Can you trust your first impression?", "3 min")}""",
    32, """<ol><li>C: listen for at least two perfect infinitives.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("get cold feet", "suddenly feel too nervous to do something planned"), ("keep a straight face", "not laugh although you want to"), ("give someone the cold shoulder", "ignore someone on purpose"),
           ("see eye to eye", "agree with each other"), ("turn a blind eye", "pretend not to notice"), ("keep your chin up", "stay cheerful in a hard moment")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    nn = [("bored (noun)", "boredom"), ("anxious (noun)", "anxiety"), ("embarrass (noun)", "embarrassment"), ("hesitate (noun)", "hesitation"), ("express (noun)", "expression"), ("comfortable (opposite noun)", "discomfort")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Body idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("He seems that he's tired.", "He seems to be tired.", "<i>seem</i> + <i>to</i>."), ("She looks like nervous.", "She looks nervous.", "<i>like</i> + noun only."), ("He nodded with the head.", "He nodded.", "the head is included.")])}
{lean.writing_task(sub, "Write an article for a magazine: Do first impressions tell the truth? Describe a time when someone seemed to be one thing and was another.", "We have all met someone who appeared to be unfriendly. …", ["a title", "a short story from your life", "seem, appear and look as if", "at least one perfect infinitive", "150–200 words"], "I can say carefully how people seem and what appears to have happened.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the article, check the infinitive after seem and appear. Next class: Unit 32, Health and lifestyle.</p>""")

    b.extra("Audio script", f"""
{sub("31.1", "What I thought they were saying (natural and slow; Danny; comments by Fernanda, Mrs. Lima and Bruno)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("31.2", "Repeat: seem, appear and look")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 31 - Body language")
