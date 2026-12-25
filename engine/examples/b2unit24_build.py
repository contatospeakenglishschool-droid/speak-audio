# Speak! Independence B2 - Unit 24 "Truth and lies" (all English) - lean format, B2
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
setup(band="B2 · UNIT 24", audio_json="audio_b2-unit-24.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-24"]
S241 = [x.split(": ", 1) for x in _r["24.1 The message that nobody wrote"].split("\n")]
S242 = [x.split(": ", 1)[1] for x in _r["24.2 Repeat: as if, suppose, what if"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 24", "Truth and lies", "Rumors, honesty and imagined situations · <b>as if, suppose, what if</b>",
                       [("YOU CAN", "discuss honesty, imagine other situations and follow a story about a rumor"),
                        ("LANGUAGE", "rumor · fib · deceive · trust · as if · as though · suppose · what if"),
                        ("PRONUNCIATION", "linking in as if and what if")])
    df = {"rumor": "information that people repeat but that may not be true", "fib": "a small, unimportant lie",
          "deceive": "make someone believe something false", "exaggerate": "make something sound bigger than it is",
          "honest": "telling the truth", "trustworthy": "able to be believed and relied on",
          "gossip": "talk about other people's private lives", "admit": "agree that something bad is true"}
    words = sorted(df)
    order = [6, 2, 0, 5, 7, 3, 1, 4]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: did you hear?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Is it ever right to tell a lie?", "Are you a good liar?", "Have you ever believed something that was completely false?"], "START TALKING")}</div></div>
{sub("A", "Truth and lies words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["How do rumors start?", "What makes a person trustworthy?", "Do people exaggerate more online?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>gossip</i> is uncountable and also a verb. The student does not need to share anything private.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("The message that nobody wrote: headings · true, false or not given",
                      "unreal past: as if, as though, suppose, what if", "Choose and complete · rewrite · Use it (oral)",
                      "linking (24.2) · compare two pictures · truth-or-lie game · dilemmas", "truth idioms · word building · writing: an article", listen_label="Reading"),
        """END OF OCTOBER. A false message says MRS. LIMA will double the fee. DANNY wants to answer with another rumor; she refuses. They trace it to her own sentence about sidewalk costs, changed as people repeated it. She knocks on every door and MR. NOGUEIRA walks with her. SHE WINS BY THREE VOTES and keeps him as treasurer. VtG 11 is the source topic; the text is original.""",
        """<i>like if</i> (say <i>as if</i>); <i>suppose you would win</i> (won); <i>I'd rather you don't</i> (didn't); <i>pretend</i> used for <i>pretender</i> (say <i>intend</i>).""",
        "Track 24.1 The message that nobody wrote (Danny reads his blog; comments by Mr. Nogueira, Bruno and Mrs. Lima; natural and slow) · Track 24.2 Repeat: as if, suppose, what if"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("A message with no name", 1), ("Dirty looks", 2), ("A tempting idea", 3), ("How might became will", 4), ("Door to door", 5), ("Back to the sidewalks", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("The message was signed by Mr. Nogueira.", "F: it had no name"), ("Danny knew the message was false.", "T: he saw her write the program"),
          ("The rumor began with something Mrs. Lima really said.", "T"), ("The cousin lives on the same street.", "NG"), ("Mrs. Lima won easily.", "F: by three votes")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: the message", "12 min")}
{audiocard(["24.1 · NATURAL", "24.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:7.9pt;line-height:1.27">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.7pt;line-height:1.22">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.1pt;line-height:1.65">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.0pt;line-height:1.3">{tfl}</ol>""",
    28, """<ol><li>Extra: <i>Find every as if, as though, suppose and what if.</i> Which situations are real?</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.unreal_past)

    # Page 4 - Practice
    ex = [(["knows", "knew"], "knew", "He isn't a doctor, but he talks as if he", "everything."), (["is", "were"], "is", "Look at those clouds. It looks as if it", "going to rain."),
          (["found", "would find"], "found", "Suppose you", "a wallet in the street."), (["saw", "had seen"], "had seen", "She looked as though she", "a ghost the night before."),
          (["go", "went"], "went", "It's midnight. It's time we", "home."), (["don't", "didn't"], "didn't", "I'd rather you", "tell my parents.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    rw = [("She isn't my boss, but she behaves like one. (as if)", "She behaves as if she were my boss."),
          ("Imagine you win the lottery. (suppose)", "Suppose you won the lottery."),
          ("Maybe he didn't get your message. (what if)", "What if he didn't get your message?"),
          ("Please don't smoke here. (I'd rather)", "I'd rather you didn't smoke here."),
          ("We should leave now. (It's time)", "It's time we left.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    cl = [("tell", "a lie"), ("spread", "a rumor"), ("keep", "a secret"), ("break", "a promise"), ("tell", "the truth")]
    cbank = " · ".join(["break", "keep", "spread", "tell", "tell"])
    cll = "".join(f"<li>{gap(cl[k][0], 20)} {cl[k][1]}</li>" for k in [2, 0, 3, 1, 4])
    b.page(f"""{sec(4, "Practice: as if!", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite with the words in parentheses.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{sub("C", "Collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["Do you know someone who talks as if they knew everything?", "What if you couldn't tell a lie for a week?", "Is it time you stopped doing something?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B1: <i>as though she was</i> is fine in conversation.</li></ol>""")

    # Page 5 - Speaking
    card = ("Truth or lie: ask at least four follow-up questions about each story, then decide. Dilemmas: Suppose a shop gave you too much change. What if a friend asked you to lie to their boss? Suppose you had heard the rumor first: what would you have done?")
    b.page(f"""{sec(5, "Speaking: truth or lie?", "18 min")}
{audiocard(["24.2"])}
{sub("A", "Listen and repeat. Link as if and what if.", "2 min", "24.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S242))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('B', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. What might have happened before each one?", "5 min")}
<div class="box sand"><h4>REACTING TO A STORY</h4><p style="margin:0;font-size:8.3pt"><i>You're making it up! · It sounds as if it's true. · Suppose I believed you… · Come on, what really happened? · I'd rather not say.</i></p></div>
{sub("C", "Truth or lie: tell two short stories about yourself, one true and one false. Your teacher asks questions and guesses. Then swap.", "7 min")}
{sub("D", "Dilemmas: answer your teacher's questions with would.", "3 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}""",
    32, """<ol><li>C: tell your own stories when you swap, and let the student question you.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("a white lie", "a harmless lie told to be kind"), ("come clean", "finally tell the truth"), ("pull someone's leg", "tell someone something false as a joke"),
           ("through the grapevine", "by hearing it from other people"), ("see through someone", "realize what someone is really doing"), ("take it with a grain of salt", "not believe something completely")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    nn = [("honest (noun)", "honesty"), ("deceive (noun)", "deception"), ("true (adj. person)", "truthful"), ("trust (opposite noun)", "distrust"), ("exaggerate (noun)", "exaggeration"), ("lie (person)", "liar")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Truth idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("He talks like if he knew.", "He talks as if he knew.", "never <i>like if</i>."), ("He said me a lie.", "He told me a lie.", "<i>tell</i> a lie."), ("I pretend to travel next year.", "I intend to travel next year.", "<i>pretend</i> = fingir.")])}
{lean.writing_task(sub, "Write an article for a magazine: Is it ever right to lie? Give a title, two situations, your opinion and a question to the reader.", "Suppose your best friend showed you a present you hated. Would you…", ["a title and a lively opening", "two clear examples", "<i>suppose</i> or <i>what if</i> and one <i>as if</i>", "your conclusion", "150–200 words"], "I can discuss honesty, imagine other situations and follow a story about a rumor.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the article, check the verb forms after <i>suppose</i> and <i>as if</i>. Next class: Unit 25.</p>""")

    b.extra("Audio script", f"""
{sub("24.1", "The message that nobody wrote (natural and slow; Danny; comments by Mr. Nogueira, Bruno and Mrs. Lima)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S241)}</div>
{sub("24.2", "Repeat: as if, suppose, what if")}
<p>{" · ".join(S242)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 24 - Truth and lies")
