# Speak! Independence B2 - Unit 13 "Born to snooze" (all English) - lean format, B2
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
setup(band="B2 · UNIT 13", audio_json="audio_b2-unit-13.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-13"]
S132 = [x.split(": ", 1)[1] for x in _r["13.2 Repeat: intensifiers and softeners"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 13", "Born to snooze", "Sleep and body clocks · <b>intensifiers and softeners</b>",
                       [("YOU CAN", "talk about sleep and routines, make opinions stronger or softer, and give careful advice"),
                        ("LANGUAGE", "nap · yawn · snore · doze off · oversleep · insomnia · quite · rather · fairly · wide awake · fast asleep"),
                        ("PRONUNCIATION", "stress on intensifiers")])
    df = {"doze off": "fall asleep without meaning to", "insomnia": "when you regularly can't sleep",
          "lie-in": "staying in bed late in the morning", "nap": "a short sleep during the day",
          "oversleep": "sleep longer than you planned", "snooze": "sleep lightly for a short time",
          "snore": "breathe noisily while you are asleep", "yawn": "open your mouth wide because you are tired"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:20mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: lark or owl?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Are you a morning person or a night person?", "How many hours do you sleep? Is it enough?", "Have you ever fallen asleep somewhere unusual?"], "START TALKING")}</div></div>
{sub("A", "Sleep words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What makes you yawn?", "Do you take naps? Do they help?", "What do you do when you can't sleep?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>snooze</i> is informal and also the button on an alarm. <i>Lie-in</i> is mainly British (American: <i>sleeping in</i>).</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: paragraph headings · true, false or not given · find the words",
                      "quite, rather, fairly, pretty · a bit, slightly, somewhat · absolutely, completely · wide awake, fast asleep", "Choose · make it softer or stronger · Use it (oral)",
                      "intensifiers (13.2) · compare two pictures · problem-solving: a friend with insomnia · debate", "sleep idioms · word building · writing: a proposal", "Reading"),
        """JUNE. DANNY has been leading the night tour for three weeks and falls asleep on the metro. He is wide awake at night and useless in the morning; BRUNO is the opposite. He reads about larks and owls, tries no phone in bed, no coffee after four and short naps in his hammock. Comments by Bruno, Mrs. Lima (the hammock is in front of her washing line) and Fernanda (an owl too). EfL 7 is the source topic; the text is original. The points about body clocks are deliberately general.""",
        """<i>very exhausted</i>; <i>quite</i> read only as "very"; <i>a quite long day</i> (say <i>quite a long day</i>); <i>strongly asleep</i> (say <i>fast asleep</i>); <i>I have sleep</i> (say <i>I'm sleepy</i>).""",
        "Track 13.1 Born to snooze (Danny reads his blog; comments by Bruno, Mrs. Lima and Fernanda; natural and slow) · Track 13.2 Repeat: intensifiers and softeners"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("A journey too far", 1), ("Two very different clocks", 2), ("It isn't just laziness", 3), ("The teenage years", 4), ("Experiments at home", 5), ("Finding a balance", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("Danny was carrying food when he woke up.", "T"), ("Bruno hates getting up early.", "F: fairly cheerfully"),
          ("Danny's mother is a night owl.", "NG"), ("A two-hour nap made Danny feel great.", "F: exhausted"), ("Danny now loves mornings.", "F: not a morning person")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: born to snooze", "12 min")}
{audiocard(["13.1 · NATURAL", "13.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.7">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.35">{tfl}</ol>""",
    30, """<ol><li>Extra question: <i>Find three expressions that make an adjective stronger and three that make it softer.</i> They lead into page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.intensifiers_softeners)

    # Page 4 - Practice
    ex = [(["absolutely", "very"], "absolutely", "After the night shift I was", "exhausted."), (["quite a", "a quite"], "quite a", "It was", "long day."),
          (["fast", "strongly"], "fast", "The baby is", "asleep."), (["wide", "large"], "wide", "It's 3 a.m. and I'm", "awake."),
          (["a bit", "a bit of"], "a bit", "I'm feeling", "sleepy."), (["rather", "rather of"], "rather", "That's", "a strange dream.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("Your room is messy. (softer)", "Your room is a bit messy."), ("I'm hungry. (much stronger)", "I'm absolutely starving."),
          ("This mattress is uncomfortable. (softer)", "This mattress isn't very comfortable."), ("You snore. It's loud. (polite)", "You snore rather loudly, I'm afraid."),
          ("The film was boring. (softer)", "The film was slightly boring.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    cl = [("fast", "asleep"), ("wide", "awake"), ("light", "sleeper"), ("sleepless", "night"), ("heavy", "eyelids")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: stronger or softer?", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{exl}</ol>
{sub("B", "Rewrite as the brackets say.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Sleep collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["When are you wide awake?", "Are you a light or a heavy sleeper?", "Describe your week using quite, rather and a bit."], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: several answers are possible. Check that the softened version still sounds natural and polite.</li></ol>""")

    # Page 5 - Speaking
    card = ("You haven't slept well for two weeks. You drink coffee at night, watch series in bed, work late and your neighbor has a new dog. Reject the first suggestion politely (That's not a bad idea, but…).")
    b.page(f"""{sec(5, "Speaking: a good night's sleep", "18 min")}
{audiocard(["13.2"])}
{sub("A", "Listen and repeat. Notice which word is stressed.", "2 min", "13.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S132))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. How do these people feel? Which routine is closer to yours?", "5 min")}
<div class="box sand"><h4>GIVING CAREFUL ADVICE</h4><p style="margin:0;font-size:8.3pt"><i>Have you thought about…? · It might be worth…ing · You could always… · If I were you, I'd… · That's not a bad idea, but…</i></p></div>
{sub("C", "Problem-solving. Your teacher can't sleep. Ask questions, then agree on a three-step plan.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Debate: Schools and offices should start at ten o'clock. You agree; your teacher disagrees. Then change sides.", "3 min")}""",
    32, """<ol><li>B and C: push for softened language (<i>a bit, rather, not very</i>).</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("sleep like a log", "sleep very deeply"), ("hit the sack", "go to bed"), ("a night owl", "a person who likes staying up late"),
           ("an early bird", "a person who likes getting up early"), ("sleep on it", "wait until tomorrow before deciding"), ("burn the candle at both ends", "go to bed late and get up early, again and again")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:40mm')}</li>" for k in order2)
    nn = [("I feel ___ (sleep, adj.)", "sleepy"), ("a ___ night (sleep, without)", "sleepless"), ("I'm already ___ (wake, adj.)", "awake"),
          ("a ___ night (rest, without)", "restless"), ("a ___ weekend (rest, full of)", "restful"), ("I ___ this morning (sleep, too long)", "overslept")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:20mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Sleep idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: SLEEP, WAKE, REST</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("It was a quite long day.", "It was quite a long day.", "<i>quite</i> before <i>a</i>."), ("I was very exhausted.", "I was absolutely exhausted.", "no <i>very</i> with extreme adjectives."), ("I have sleep.", "I'm sleepy.", "use <i>be</i> + adjective.")])}
{lean.writing_task(sub, "Your company or school is tired in the afternoons. Write a short proposal to your manager or director suggesting a quiet room for short naps. Use headings.", "Introduction: The aim of this proposal is to…", ["headings: Introduction · The problem · Suggestion · Benefits", "two intensifiers or softeners", "polite suggestions (<i>We could…, It might be worth…</i>)", "formal style, no contractions", "150–200 words"], "I can talk about sleep and routines, make opinions stronger or softer, and give careful advice.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the proposal, check headings and formal register. Next class: Unit 14.</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Danny:</b> {TITLE}. {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("13.1", "Born to snooze (natural and slow; Danny reads his blog; comments by Bruno, Mrs. Lima and Fernanda)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("13.2", "Repeat: intensifiers and softeners")}
<p>{" · ".join(S132)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 13 - Born to snooze")
