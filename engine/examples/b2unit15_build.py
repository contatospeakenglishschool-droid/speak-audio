# Speak! Independence B2 - Unit 15 "Patience and waiting" (all English) - lean format, B2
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
setup(band="B2 · UNIT 15", audio_json="audio_b2-unit-15.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-15"]
S152 = [x.split(": ", 1)[1] for x in _r["15.2 Repeat: time words"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 15", "Patience and waiting", "Queues, delays and deadlines · <b>time words</b>",
                       [("YOU CAN", "talk about waiting and delays, say exactly when and how long, and complain politely"),
                        ("LANGUAGE", "by · until · for · during · while · in time · on time · delay · queue · deadline"),
                        ("PRONUNCIATION", "weak forms: for, until")])
    df = {"deadline": "the latest time you can finish something", "delay": "when something happens later than planned",
          "patient": "able to wait without getting annoyed", "postpone": "move something to a later date",
          "punctual": "always arriving at the right time", "queue": "a line of people waiting",
          "rush hour": "the busiest time on roads and trains", "waiting list": "names of people who want something not yet available"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:20mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: how patient are you?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What was the last thing you had to wait for?", "Which is worse: a slow queue or a late bus?", "What do you do to pass the time?"], "START TALKING")}</div></div>
{sub("A", "Waiting words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Are you punctual?", "When did you last miss a deadline?", "What would you never queue for?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>queue</i> is mainly British; American English usually says <i>line</i> (<i>wait in line</i>).</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: paragraph headings · true, false or not given · find the words",
                      "by and until · for, during and while · in time and on time", "Choose · complete · Use it (oral)",
                      "time words (15.2) · compare two pictures · role-play: a long delay · debate", "time idioms · word building · writing: a formal email of complaint", "Reading"),
        """JUNE. DANNY and BRUNO have called NEIDE about the two-bedroom flat, and she will let them know by the thirtieth. Danny checks the phone all the time; Bruno does not. Danny queues for two and a half hours for a new guide badge and learns from an older guide how to make a wait feel shorter. Six days to go: the answer is still unknown. Comments by Bruno, Mrs. Lima (the mango tree) and Fernanda. EfL 10 is the source topic; the text is original.""",
        """<i>I'll wait by six</i> (say <i>until six</i>); <i>during two hours</i> (say <i>for two hours</i>); <i>during I was eating</i> (say <i>while</i>); <i>on time</i> and <i>in time</i> mixed up.""",
        "Track 15.1 Still waiting (Danny reads his blog; comments by Bruno, Mrs. Lima and Fernanda; natural and slow) · Track 15.2 Repeat: time words"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("An impatient child", 1), ("A date on the calendar", 2), ("Two ways to wait", 3), ("Number fifty-eight", 4), ("A professional trick", 5), ("Some progress", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("Danny used to open presents early.", "T"), ("Neide promised an answer within a week.", "F: by the thirtieth, eighteen days away"),
          ("Bruno wants the flat less than Danny does.", "NG"), ("The queue turned out to be useful.", "T: three new stories"), ("Danny has now stopped checking the phone.", "F: only in the shower")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: still waiting", "12 min")}
{audiocard(["15.1 · NATURAL", "15.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.7">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.35">{tfl}</ol>""",
    30, """<ol><li>Extra question: <i>Underline every sentence with <i>by, until, for, during</i> or <i>while</i>.</i> They lead into page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.time_words)

    # Page 4 - Practice
    ex = [(["by", "until"], "by", "Send me the form", "Friday."), (["by", "until"], "until", "The office is open", "five."),
          (["for", "during"], "for", "We waited", "forty minutes."), (["for", "during"], "during", "My phone rang", "the meeting."),
          (["during", "while"], "while", "She read a book", "she was waiting."), (["in time", "on time"], "on time", "The 8:15 train left", "at 8:15 exactly.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("We got there before the film started. We arrived", "in time"), ("Don't leave before I come back. Wait", "until"),
          ("The deadline is Monday. Finish it", "by"), ("I fell asleep in the middle of the talk: I slept", "during"),
          ("The interview was set for ten, and it began at ten. It started", "on time")]
    ends = ["for the film.", "I come back.", "Monday.", "the talk.", "."]
    wil = "".join(f"<li>{s} {A(w, 'min-width:26mm')} {e}</li>" for (s, w), e in zip(wi, ends))
    cl = [("waste", "time"), ("take", "your time"), ("run out of", "time"), ("save", "time"), ("jump", "the queue")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}: {m}</li>" for k, m in [(3, "do something more quickly"), (0, "use it badly"), (4, "go ahead of other people"), (2, "have none left"), (1, "don't hurry")])
    b.page(f"""{sec(4, "Practice: when and how long?", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Complete with by, until, during, in time or on time.", "4 min")}
<ol style="line-height:1.6;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Time collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.5;font-size:8.4pt;margin:0">{cll}</ol>
{talk(["What do you have to finish by Friday?", "What did you do while you were waiting last time?", "Do you usually arrive just in time?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: ask why: deadline (<i>by</i>), continuing up to (<i>until</i>), early enough (<i>in time</i>), as scheduled (<i>on time</i>).</li></ol>""")

    # Page 5 - Speaking
    card = ("Your flight is delayed by four hours and you won't arrive in time for your friend's wedding dinner. You are at the airline desk. Explain, ask what they can do, and don't accept the first offer.")
    b.page(f"""{sec(5, "Speaking: the waiting game", "18 min")}
{audiocard(["15.2"])}
{sub("A", "Listen and repeat. Notice how we say FOR and UNTIL.", "2 min", "15.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S152))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. How might these people be feeling? Which wait would you find harder?", "5 min")}
<div class="box sand"><h4>COMPLAINING POLITELY</h4><p style="margin:0;font-size:8.3pt"><i>I'm afraid there's a problem. · We've been waiting for… · Could you tell me how long…? · I need to be there by… · Is there anything you can do?</i></p></div>
{sub("C", "Role-play: a long delay. You are the passenger; your teacher works for the airline.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Debate: Queuing is a waste of time; everything should be booked by app. You agree; your teacher disagrees. Then change sides.", "3 min")}""",
    32, """<ol><li>B and C: listen for <i>by / until / for</i> and for polite forms.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("in the nick of time", "at the last possible moment"), ("hang on", "wait a short time"), ("drag on", "continue for longer than you want"),
           ("around the clock", "all day and all night"), ("once in a blue moon", "very rarely"), ("sit tight", "wait calmly and not do anything yet")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:40mm')}</li>" for k in order2)
    nn = [("Please be ___ (patience, adj.)", "patient"), ("He's very ___ (patience, not)", "impatient"), ("She waited ___ (patience, adv.)", "patiently"),
          ("My ___ is running out (patient, noun)", "patience"), ("The train is ___ (delay, past participle)", "delayed"), ("an ___ wait (end, without)", "endless")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:20mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Time idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: PATIENT, DELAY, END</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I'll finish it until Friday.", "I'll finish it by Friday.", "<i>by</i> for a deadline."), ("We waited during an hour.", "We waited for an hour.", "<i>for</i> + length of time."), ("During I was waiting, I read.", "While I was waiting, I read.", "<i>while</i> + subject and verb.")])}
{lean.writing_task(sub, "You waited a long time for a service (a delivery, a repair or a flight). Write a formal email of complaint to the company manager. Say what happened and what you expect.", "Dear Sir or Madam, I am writing to complain about…", ["greeting, reason for writing, facts in order, request, closing", "at least three time words (<i>by, until, for, during</i>)", "what you expect and by when", "formal style, no contractions", "150–200 words"], "I can talk about waiting and delays, say when and how long, and complain politely.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the email, check register and time words. Next class: Unit 16.</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Danny:</b> {TITLE}. {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("15.1", "Still waiting (natural and slow; Danny reads his blog; comments by Bruno, Mrs. Lima and Fernanda)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("15.2", "Repeat: time words")}
<p>{" · ".join(S152)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 15 - Patience and waiting")
