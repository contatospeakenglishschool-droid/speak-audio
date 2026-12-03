# Speak! Progress B1 - Unit 73 "Slow television" (all English) - lean B1 format
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"),
           os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
import grammar_ref
_se.SERIES = "Progress"
import lean
from lean import talk
setup(band="B1 · UNIT 73", audio_json="audio_b1-unit-73.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-73"]
_L = [l.split(": ", 1) for l in _r["73.1 Nothing happens, and thousands watch"].split("\n")]
S732 = [x.split(": ", 1)[1] for x in _r["73.2 Repeat: stress in cleft sentences"].split("\n")]
TITLE = "Nothing happens, and thousands watch"
REP = [t for s, t in _L if s == "Reporter"]
INTRO = REP[0].replace(TITLE + ". ", "", 1)
PARAS = REP[1:]
COMMENTS = [(s, t) for s, t in _L if s != "Reporter"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def lines(n):
        return '<div class="wline"></div>' * n

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B1 · UNIT 73", "Slow television", "TV and the pace of life · <b>cleft sentences: What I love is… · It's the… that…</b>",
                       [("YOU CAN", "give strong opinions about TV and shows, and put the focus on what matters to you"),
                        ("LANGUAGE", "broadcast · epic · genre · knitting · log · pace · real time · viewer · What I… is… · It's/It was… that/who…"),
                        ("PRONUNCIATION", "stress on the focus: What I LOVE is the PACE.")])
    words = ["broadcast", "epic", "genre", "knitting", "log", "pace", "real time", "viewer"]
    defs = {"broadcast": "a program on radio or television; also the verb (to show it)",
            "epic": "very long and big, like a great story or film",
            "genre": "a type of film, book, music or TV program",
            "knitting": "making a sweater or scarf with wool and two long needles",
            "log": "a thick piece of wood from a tree, often burned in a fireplace",
            "pace": "the speed at which something happens",
            "real time": "(in…) at the same speed as it really happens",
            "viewer": "a person who watches a TV program"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:22mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what's on TV?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How often do you watch TV? On a TV, a laptop or a phone?", "What types of programs or series do you watch?", "Do you ever leave the TV on in the background?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["What's your favorite genre of series? Why?", "Have you ever watched a live event in real time for hours?", "Is the pace of life too fast in your city?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes, personal and light.</li>
<li>A comes from the Linguahouse key words. We left out <i>televised</i> (it comes back in the reading as <i>broadcast</i>) and added <i>real time</i> and <i>viewer</i>, which are in the text.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Article and comments: nothing happens, and thousands watch · who…? · true or false · find the words",
                      "cleft sentences: What I love is… · It's/It was… that/who… · All that happens is…", "Make it stronger (rewrite) · complete Danny's podcast intro · Use it (oral)",
                      "stress on the focus (73.2) · plan a slow TV show · pitch it to the channel director · is life too fast?", "relative clauses with extra information · watch out · writing: a review of a show",
                      listen_label="Reading"),
        """The Linguahouse lesson is a newspaper article about slow television in Norway, with key words, a prediction task, true or false questions and relative clauses. We kept the topic, the key words and the talking point, but the student reads an original article about a fictional slow-TV program: a small public channel shows a whole day on a bus from São Paulo to Florianópolis, in real time, with no host and no music. Under the article, four story characters comment: Grandma Lourdes watched every minute on her tablet (the one Danny fixed in Unit 72) and loved the rain near Curitiba; Mrs. Lima had it on all day at the hostel, and by the evening the guests didn't want her to change the channel; Bruno can't understand why anyone would watch it; Danny plans a slow podcast, one hour walking down Paulista Avenue. Relative clauses were already taught in this level, so they go to the homework as a review, and the new B1 point is cleft sentences, which the comments use naturally to give strong opinions.""",
        """<i>What I love it is the pace</i> (extra <i>it</i> → <i>What I love is the pace</i>); <i>Was the road that was the star</i> (missing <i>It</i>); <i>The thing what I hate…</i> (→ <i>The thing (that) I hate…</i>). Vocabulary: <i>a show in live</i> (→ <i>a live show</i>, <i>broadcast live</i>); <i>I watched the series all</i> (→ <i>the whole series</i>).""",
        "Track 73.1 Nothing happens, and thousands watch (natural and slow; article read by a reporter, comments read by Lourdes, Mrs. Lima, Bruno and Danny) · Track 73.2 Repeat: stress in cleft sentences"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .8mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .6mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    who = [("watched the program on a tablet", "Lourdes"), ("had it on all day at work", "Mrs. Lima"), ("can't understand why people watch it", "Bruno"),
           ("is planning a slow podcast", "Danny"), ("said it's TV for people who are asleep", "a critic"), ("sat next to the driver", "the camera")]
    whol = "".join(f'<li>{d} {A(n, "min-width:17mm")}</li>' for d, n in who)
    tf = [("The program had a host and music.", "F: no host, no music"), ("Slow TV is a completely new genre.", "F: channels have done it for years"),
          ("You can look away without missing much.", "T"), ("The bus ride was the channel's least popular broadcast.", "F: the most popular"),
          ("The hostel guests got bored by the evening.", "F: they didn't want to change it")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    fw = [("at the same speed as it happens (P1)", "in real time"), ("from the beginning to the end (P2)", "from start to finish"),
          ("the speed of something (P3)", "pace"), ("very long and big (P4)", "epic")]
    fwl = "".join(f"<li>{d} {A(w, 'min-width:20mm')}</li>" for d, w in fw)
    b.page(f"""{sec(2, "Reading: the slowest show in town", "12 min")}
<div class="box" style="margin:0 0 .5mm;font-size:8.0pt;line-height:1.32"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
<div class="box sand" style="margin:0 0 .5mm;font-size:7.9pt;line-height:1.3"><h4 style="margin-bottom:.6mm">COMMENTS</h4>{com}</div>
{audiocard(["73.1 · NATURAL", "73.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("A", "Read and listen. Who…?", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0">{whol}</ol></div><div style="flex:1.1">
{sub("B", "True (T) or false (F)?", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0">{tfl}</ol></div></div>
{sub("C", "Find the words.", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0;columns:2;column-gap:5mm">{fwl}</ol>""",
    30, """<ol><li>Before reading, ask: <i>Would you watch twelve hours of a bus trip? Why do you think thousands did?</i> (this replaces the Linguahouse prediction task). The program is fictional.</li>
<li>After C, ask the student to underline the nine sentence parts with <i>What… is, it's… that, it was… who</i> or <i>All that… is</i>. They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.cleft_sentences)

    # Page 4 - Practice
    rw = [("I love the silence.", "What…", "What I love is the silence."), ("Bruno hates the slow music.", "The thing…", "The thing Bruno hates is the slow music."),
          ("The driver became famous.", "It was…", "It was the driver who became famous."), ("Lourdes watched it on her tablet.", "It was on…", "It was on her tablet that Lourdes watched it."),
          ("I need a long vacation.", "What…", "What I need is a long vacation."), ("We're going to watch the Christmas special.", "What we're going to do…", "What we're going to do is watch the Christmas special.")]
    rwl = "".join(f'<li>{s} <span style="color:#6b7377">({p})</span><br>{R(a) if T else lines(1)}</li>' for s, p, a in rw)
    gaps = ["What", "It", "that", "All", "was", "who"]
    gp = [R(g) if T else '<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:13mm">&nbsp;</span>' for g in gaps]
    msg = (f"Hi everyone, and welcome to <i>Slow Paulista</i>. {gp[0]} you're going to hear today is one hour of the street: no music, no talking. "
           f"{gp[1]}'s the sounds {gp[2]} tell the story. My friend Bruno says {gp[3]} that happens on this show is that I walk. He's right! "
           f"But it {gp[4]} a ninety-six-year-old viewer {gp[5]} gave me the idea. So relax, and enjoy the pace.")
    use = ["What do you love most about weekends? (What I love…)", "What's the thing you hate most about TV ads?", "What are you going to do this December? (What I'm going to do is…)",
           "Who taught you the most at school? (It was… who…)", "Where did you see your best concert or show? (It was in… that…)"]
    b.page(f"""{sec(4, "Practice: make it stronger", "10 min")}
{sub("A", "Rewrite the sentences as cleft sentences. Start with the words in brackets.", "4 min")}
<ol style="line-height:1.45;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{rwl}</ol>
{sub("B", "Complete the start of Danny's podcast with: all · it · that · was · what · who.", "3 min")}
<div class="msg" style="max-width:none;font-size:8.6pt;line-height:1.75">{msg}</div>
{talk(use, "USE IT: ANSWER OUT LOUD WITH A CLEFT SENTENCE")}""",
    30, """<ol><li>A: 4 minutes. In 3, accept <i>that</i> instead of <i>who</i>. In 4, the focus is a place, so the student must keep <i>that</i>. In 6, accept <i>is to watch</i>.</li>
<li>B: the box words are in alphabetical order; the gaps are not. Ask the student to read the finished intro aloud with stress on the focus.</li>
<li>Use it: 3 minutes, all oral; insist on a full cleft sentence, then ask a follow-up question.</li></ol>""")

    # Page 5 - Speaking
    ideas = ["a ferry crossing", "a coffee farm at harvest time", "a night in a bakery", "a fireplace in a mountain cabin", "a fishing boat at sunrise", "the bus from your city to the coast"]
    card = ("Teacher, you are the channel director, and you aren't convinced: <i>But nothing happens! · Who's going to watch twelve hours of that? · It's too expensive. · What's the best moment?</i> "
            "Agree only if the student answers with strong opinions (cleft sentences).")
    b.page(f"""{sec(5, "Speaking: a slow TV show of your own", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: STRONG OPINIONS</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>saying what matters</th><th>disagreeing politely</th><th>answering doubts</th></tr>
<tr><td><i>What I really like about it is… · The thing that makes it special is… · It's the… that…</i></td><td><i>I see what you mean, but… · You're missing the point. · That's exactly what I like about it!</i></td><td><i>What people need is… · All you have to do is… · The reason it works is…</i></td></tr></table></div>
{audiocard(["73.2"])}
{sub("A", "Listen and repeat. Stress the focus: What I LOVE is the PACE.", "2 min", "73.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S732))}</p>
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("B", "Plan a slow TV show for Brazil. Choose one idea (or your own) and make notes: what viewers see, how long it lasts, the best moment.", "5 min")}
<div class="bank">{" · ".join(ideas)}</div>
{lines(2)}</div>{img('D', 30, 22)}</div>
{sub("C", "Role-play. Pitch your show to the channel director. Use at least three cleft sentences.", "6 min")}
{('<div class="box" style="font-size:8.2pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss. What do you think of slow TV? Would you listen to Danny's slow podcast? Is life too fast today, or do we just watch too much?", "3 min")}""",
    30, """<ol><li>B: the ideas replace the Linguahouse examples (train, ship, knitting, fireplace) with Brazilian scenes.</li>
<li>C: play the director from the card. Swap roles if there is time: you pitch an absurd show (twelve hours of a washing machine) and the student must say no politely.</li>
<li>D comes from the Linguahouse talking point. Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now give strong opinions with What… is… and It's… that…?</i>).</li></ol>""")

    # Homework
    ext = ["when most people were still asleep", "which is on an island", "who is ninety-six", "who runs a hostel", "which is always busy"]
    hw = [("Mrs. Lima loved the bus ride.", "Mrs. Lima, who runs a hostel, loved the bus ride."), ("The last stop was Florianópolis.", "The last stop was Florianópolis, which is on an island."),
          ("Lourdes watched every minute.", "Lourdes, who is ninety-six, watched every minute."), ("The program started at six a.m.", "The program started at six a.m., when most people were still asleep."),
          ("Danny wants to walk down Paulista Avenue.", "Danny wants to walk down Paulista Avenue, which is always busy.")]
    hwl = "".join(f"<li>{s}<br>{R(a) if T else lines(1)}</li>" for s, a in hw)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Review: relative clauses with extra information. Add the information from the box. Use commas.", "")}
<div class="bank">{" · ".join(sorted(ext))}</div>
<ol style="line-height:1.35;font-size:8.5pt;margin:0">{hwl}</ol></div>{img('C', 30, 22)}</div>
{sub("B", "Finish the sentences so they are true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>What I love about Sundays is{R(" …") if T else lines(1)}</li><li>The thing I can't stand on TV is{R(" …") if T else lines(1)}</li><li>It was my… who taught me{R(" …") if T else lines(1)}</li></ol>
{lean.watch_out([("What I love it is the pace.", "What I love is the pace.", "no extra <i>it</i>."), ("The show was in live.", "The show was live. / It was broadcast live.", "<i>live</i> is an adjective or adverb."), ("I watched the series all.", "I watched the whole series.", "<i>the whole</i> + noun.")])}
{lean.writing_task(sub, "Write a short review of a TV show or series you love or can't stand. What is it about? Why do (or don't) you like it?", "What I love about this show is…", ["what the show is and where you watch it", "what you like or don't like, and why", "who you would recommend it to", "at least three cleft sentences", "100–150 words"], "I can give strong opinions about TV and put the focus on what matters to me.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse practice of relative clauses with extra information (Type 2), as a review. Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 74, Social networking (Uncle Beto joins social media).</p>""")

    b.extra("Audio script", f"""
{sub("73.1", "Nothing happens, and thousands watch (natural and slow)")}
<p style="font-size:8.4pt">The audio is the text on page 2, read in full: the article (reporter), then the comments (Lourdes, Mrs. Lima, Bruno and Danny).</p>
{sub("73.2", "Repeat: stress in cleft sentences")}
<p>{" · ".join(S732)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 73 - Slow television")
