# Speak! Independence B2 - Unit 26 "Talking about television" (all English) - lean format, B2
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
setup(band="B2 · UNIT 26", audio_json="audio_b2-unit-26.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-26"]
S261 = [x.split(": ", 1) for x in _r["26.1 One screen, seven opinions"].split("\n")]
S262 = [x.split(": ", 1)[1] for x in _r["26.2 Repeat: patterns after adjectives and nouns"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 26", '<span style="font-size:85%">Talking about television</span>', "Shows, habits and recommendations · <b>worth watching, no point in</b>",
                       [("YOU CAN", "talk about viewing habits, recommend or criticize a show and follow a blog post about it"),
                        ("LANGUAGE", "episode · series · plot · binge-watch · worth + -ing · no point in"),
                        ("PRONUNCIATION", "linking: worth_it, point_in")])
    df = {"binge-watch": "watch many episodes one after another", "cast": "all the actors in a show",
          "episode": "one part of a series", "plot": "the story of a film or show",
          "remote": "the object you use to change channels", "soap": "a long-running drama about people's daily lives",
          "streaming": "watching programs online whenever you want", "viewer": "a person who watches television"}
    words = sorted(df)
    order = [3, 5, 0, 7, 1, 4, 2, 6]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what's on?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What was the last thing you watched?", "Do you watch alone or with other people?", "Who has the remote at your place?"], "START TALKING")}</div></div>
{sub("A", "TV words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Do you binge-watch? When?", "Which plot is too hard to follow?", "Is traditional TV dying?"], "USE THE WORDS")}""",
    30, """<ol><li>Let the student talk about any real show; you do not need to know it. Ask for the plot in three sentences.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("One screen, seven opinions: headings · true, false or not given",
                      "worth + -ing, no point in, noun / adjective + to", "Choose and complete · rewrite · Use it (oral)",
                      "linking (26.2) · compare two pictures · pitch a show · discussion", "TV idioms · word building · writing: a review", listen_label="Reading"),
        """DECEMBER. DANNY and BRUNO have no television, so every Thursday they watch at the hostel with MRS. LIMA, FERNANDA and three guests. The soap <i>Harbor Lights</i> and the contest <i>The Last Pot</i> are invented. S&C 10 is the source topic; the text is original.""",
        """<i>worth to watch</i> (worth watching); <i>assist a movie</i> (assistir → watch); <i>novel</i> for <i>novela</i> (say <i>soap</i>); <i>the actual episode</i> meaning current (→ latest).""",
        "Track 26.1 One screen, seven opinions (Danny reads his blog; comments by Fernanda, Bruno and Mrs. Lima; natural and slow) · Track 26.2 Repeat: patterns"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("A short-lived decision", 1), ("Lost at sea", 2), ("A useful excuse", 3), ("The battle for the screen", 4), ("Better together", 5), ("To be continued", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("Danny and Bruno bought a television.", "F: they don't have one"), ("The soap is easy to summarize.", "F: impossible to explain"),
          ("Danny has watched every episode since September.", "T"), ("The hostel guests are from Europe.", "NG"), ("Danny thinks the program is excellent.", "F: the evening is good")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: one screen", "12 min")}
{audiocard(["26.1 · NATURAL", "26.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.65">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.32">{tfl}</ol>""",
    28, """<ol><li>Extra: <i>Underline what follows worth, no point, bound, chance, busy.</i> It leads into page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.adjective_noun_patterns)

    # Page 4 - Practice
    ex = [(["to see", "seeing"], "seeing", "That series is really worth", "."), (["to arrive", "arriving"], "to arrive", "She's likely", "late."),
          (["to meet", "of meeting"], "to meet", "I had the chance", "the cast."), (["to follow", "following"], "following", "I have trouble", "the plot."),
          (["to wait", "in waiting"], "in waiting", "There's no point", "."), (["to hear", "of hearing"], "of hearing", "I'm tired", "about that show.")]
    exl = "".join(f"<li>{a} {ch(o, r_)}{'' if e == '.' else ' '}{e}</li>" for o, r_, a, e in ex)
    rw = [("You should see this film. (worth)", "This film is worth seeing."),
          ("Arguing with him is useless. (no point)", "There's no point in arguing with him."),
          ("I'm sure she will win. (bound)", "She is bound to win."),
          ("It was difficult for us to choose. (difficulty)", "We had difficulty choosing."),
          ("We could see the studio. (chance)", "We had the chance to see the studio.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    cl = [("switch", "channels"), ("miss", "an episode"), ("record", "a program"), ("turn down", "the volume"), ("skip", "the ads")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: worth watching?", "10 min")}
{sub("A", "Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite with the words in parentheses.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{sub("C", "TV collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["What is worth watching right now?", "Which app is it hard to stop using?", "What are you bound to do this weekend?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A1: also <i>worth a look</i> (noun).</li></ol>""")

    # Page 5 - Speaking
    card = ("You are a busy producer. Ask: What is the plot? Who is it for? Why is it worth making? Raise two doubts (There's no point in…; Viewers are likely to…). Say yes or no at the end and explain.")
    b.page(f"""{sec(5, "Speaking: pitch me a show", "18 min")}
{audiocard(["26.2"])}
{sub("A", "Listen and repeat. Link worth_it and point_in.", "2 min", "26.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S262))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which way of watching do you prefer, and why?", "5 min")}
<div class="box sand"><h4>RECOMMENDING AND CRITICIZING</h4><p style="margin:0;font-size:8.3pt"><i>It's well worth watching. · I couldn't get into it. · The plot is hard to follow. · There's no point in watching unless… · You're bound to love it.</i></p></div>
{sub("C", "Invent a new TV show and pitch it to your teacher, a producer. Answer the questions and defend your idea.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Is it better to watch one episode a week or a whole season at once?", "3 min")}""",
    32, """<ol><li>C: give one minute to plan: title, plot, audience, one reason.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("a couch potato", "a person who watches far too much TV"), ("channel surf", "keep changing channels"), ("a cliffhanger", "an exciting ending that leaves you waiting"),
           ("a spoiler", "information that tells you what happens"), ("on the edge of your seat", "very excited and tense"), ("zone out", "stop paying attention")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    nn = [("view (person)", "viewer"), ("entertain (noun)", "entertainment"), ("perform (noun)", "performance"), ("predict (adj.)", "predictable"), ("act (female or male person)", "actor"), ("bore (adj. for a show)", "boring")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "TV idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("It's worth to watch.", "It's worth watching.", "<i>worth</i> + -ing."), ("I assisted a film.", "I watched a film.", "<i>assist</i> = help."), ("I love that novel on TV.", "I love that soap on TV.", "a <i>novel</i> is a book.")])}
{lean.writing_task(sub, "Write a review of a series or TV program for a website: say what it is about without spoilers, what is good and bad, and whether it is worth watching.", "If you are looking for something to watch after work,…", ["title and a short summary, no spoilers", "one strength and one weakness", "<i>worth + -ing</i> and one more pattern", "a clear recommendation", "150–200 words"], "I can talk about viewing habits and recommend or criticize a show.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the review, check the patterns and spoilers. Next class: Unit 27.</p>""")

    b.extra("Audio script", f"""
{sub("26.1", "One screen, seven opinions (natural and slow; Danny; comments by Fernanda, Bruno and Mrs. Lima)")}
<div style="line-height:1.2;font-size:7.8pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S261)}</div>
{sub("26.2", "Repeat: patterns after adjectives and nouns")}
<p>{" · ".join(S262)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 26 - Talking about television")
