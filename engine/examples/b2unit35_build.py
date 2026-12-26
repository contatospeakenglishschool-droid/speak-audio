# Speak! Independence B2 - Unit 35 "Talking about sport" (all English) - lean format, B2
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
setup(band="B2 · UNIT 35", audio_json="audio_b2-unit-35.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-35"]
S281 = [x.split(": ", 1) for x in _r["35.1 How to talk about sport"].split("\n")]
S282 = [x.split(": ", 1)[1] for x in _r["35.2 Repeat: compound noun phrases"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 35", "Talking about sport", "Matches, opinions and small talk · <b>a two-hour match, a day's rest</b>",
                       [("YOU CAN", "keep a conversation about sport going, even if you are not a fan"),
                        ("LANGUAGE", "referee · draw · supporter · a ninety-minute match · a week's rest"),
                        ("PRONUNCIATION", "stress in compound noun phrases")])
    df = {"draw": "a game in which both sides finish with the same score", "kickoff": "the moment a soccer match starts",
          "opponent": "the person or team you play against", "penalty": "a free shot given after a serious foul",
          "referee": "the person who makes sure the rules are followed", "score": "the number of points or goals",
          "substitute": "a player who comes on to replace another", "supporter": "a person who follows and encourages a team"}
    words = sorted(df)
    order = [3, 6, 0, 4, 7, 1, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:24mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: are you a fan?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What are these people feeling? Why?", "Which sports do people talk about where you live?", "Do you join in, or do you keep quiet?"], "START TALKING")}</div></div>
{sub("A", "Sport words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Was the last match you watched a draw?", "Should a referee be allowed to use video?", "Which team are you a supporter of?"], "USE THE WORDS")}""",
    30, """<ol><li>If the student dislikes sport, ask about the people around them who follow it.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("How to talk about sport when you know nothing: headings · true, false or not given",
                      "compound noun phrases", "Choose · shorten · Use it (oral)",
                      "compound stress (35.2) · compare two pictures · small talk after a match · discuss", "sport idioms · word building · writing: a review", listen_label="Reading"),
        """FEBRUARY. DANNY writes on his blog about surviving soccer talk in the neighborhood. Comments come from BRUNO, MRS. LIMA and FERNANDA. Speaking and Conversation 9 is the source topic; the text is original.""",
        """<i>a two-hours match</i>; <i>two weeks vacation</i>; <i>game tied zero to zero</i> (nil-nil or zero-zero); <i>torcida</i> calqued as <i>torcide</i> (fans, supporters); <i>assist a game</i> (watch).""",
        "Track 35.1 How to talk about sport (read by Danny; comments by Bruno, Mrs. Lima and Fernanda; natural and slow) · Track 35.2 Repeat: compound noun phrases"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("A new conversation", 1), ("It takes longer than you think", 2), ("Let them talk", 3), ("A borrowed opinion", 4), ("The kitchen lesson", 5), ("What it is really about", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("In Chicago, Danny used to talk about basketball.", "T"), ("Soccer talk ends on Monday.", "F: it starts on Monday"),
          ("Danny's neighbor is a referee.", "NG"), ("Danny repeated an opinion about the wrong team.", "T"),
          ("People laughed when Danny admitted he didn't know the offside rule.", "F: nobody laughed")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: how to talk about sport", "12 min")}
{audiocard(["35.1 · NATURAL", "35.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.65">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.32">{tfl}</ol>""",
    28, """<ol><li>Extra: <i>Find the phrases with numbers or an apostrophe before a noun. Which words are plural?</i></li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.compound_noun_phrases)

    # Page 4 - Practice
    ex = [(["two-hour", "two-hours"], "two-hour", "It was a", "match."), (["day's", "days"], "day's", "You need a", "rest."),
          (["weeks'", "week's"], "weeks'", "She had three", "training."), (["ten minutes", "ten-minute"], "ten minutes", "The break lasts", "."),
          (["tennis court", "court of tennis"], "tennis court", "Is there a", "near here?"), (["year-old", "years-old"], "year-old", "My six-", "niece loves judo.")]
    exl = "".join(f"<li>{a}{'' if a.endswith('-') else ' '}{ch(o, r_)}{'' if e == '.' else ' '}{e}</li>" for o, r_, a, e in ex)
    rw = [("a walk that lasts thirty minutes", "a thirty-minute walk"),
          ("a ban that lasts two games", "a two-game ban"),
          ("the work of one week", "a week's work"),
          ("a vacation of two weeks (use an apostrophe)", "two weeks' vacation"),
          ("a bag for carrying your things to the gym", "a gym bag")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    b.page(f"""{sec(4, "Practice: make it shorter", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Say it in fewer words. Put the description before the noun.", "5 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(["Describe your perfect weekend using two number phrases.", "What would you do with a month's vacation?", "What is a good length for a class, a match and a break?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: check hyphen, singular noun and apostrophe.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are a passionate fan on Monday morning. Your team drew 2–2 after a late penalty. You blame the referee, you think the players need a week's rest, and you want to know what your colleague thought. You love explaining the rules.")
    b.page(f"""{sec(5, "Speaking: Monday morning", "18 min")}
{audiocard(["35.2"])}
{sub("A", "Listen and repeat. Stress both parts: a TWO-HOUR MATCH, a DAY'S REST.", "2 min", "35.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S282))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Why do these people play? Which game would you join?", "5 min")}
<div class="box sand"><h4>KEEPING SPORT TALK GOING</h4><p style="margin:0;font-size:8.3pt"><i>Did you catch the game? · What did you make of…? · That must have hurt! · I'm not really a fan, but… · How does that rule work?</i></p></div>
{sub("C", "You don't follow sport. Your teacher is a passionate fan. Keep the conversation going for three minutes with questions. Then change roles.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Does sport bring people together or divide them?", "3 min")}""",
    32, """<ol><li>C: count the follow-up questions; praise reactions as much as opinions.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("the ball is in your court", "it is your turn to decide or act"), ("move the goalposts", "change the rules unfairly"), ("a level playing field", "a fair situation for everyone"),
           ("on the ball", "quick to understand and react"), ("a long shot", "something unlikely to succeed"), ("jump the gun", "do something too soon")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    nn = [("compete (noun)", "competition"), ("compete (person)", "competitor"), ("athlete (adjective)", "athletic"), ("win (person)", "winner"), ("perform (noun)", "performance"), ("strategy (adjective)", "strategic")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Sport idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I assisted the game.", "I watched the game.", "<i>assist</i> = help."), ("a two-hours match", "a two-hour match", "singular."), ("I'm a supporter for them.", "I support them.", "natural English.")])}
{lean.writing_task(sub, "Write a review of a sporting event or a sports film for a website: say what happened, what was good or bad and if you recommend it.", "If you only watch one match this year, …", ["a title", "a short summary", "your opinion with reasons", "two compound noun phrases", "150–200 words"], "I can talk about sport and describe things with compound noun phrases.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the review, check hyphens and apostrophes. Next class: Unit 36, Challenges.</p>""")

    b.extra("Audio script", f"""
{sub("35.1", "How to talk about sport (natural and slow; Danny; comments by Bruno, Mrs. Lima and Fernanda)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S281)}</div>
{sub("35.2", "Repeat: compound noun phrases")}
<p>{" · ".join(S282)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 35 - Talking about sport")
