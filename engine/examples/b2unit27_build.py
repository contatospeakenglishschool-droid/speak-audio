# Speak! Independence B2 - Unit 27 "Talking about films and movies" (all English) - lean format, B2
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
setup(band="B2 · UNIT 27", audio_json="audio_b2-unit-27.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-27"]
S271 = [x.split(": ", 1) for x in _r["27.1 The last ferry"].split("\n")]
S272 = [x.split(": ", 1)[1] for x in _r["27.2 Repeat: telling a plot"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 27", '<span style="font-size:78%">Talking about films and movies</span>', "Plots, reviews and recommendations · <b>present tenses for stories</b>",
                       [("YOU CAN", "tell the plot of a film without spoiling it, give your opinion and write a review"),
                        ("LANGUAGE", "plot · scene · ending · set in · played by · it tells the story of"),
                        ("PRONUNCIATION", "third person -s: /s/ /z/ /ɪz/")])
    df = {"director": "the person who tells the actors and crew what to do", "scene": "one short part of a film",
          "soundtrack": "the music of a film", "subtitles": "written words at the bottom of the screen",
          "trailer": "a short advertisement for a film", "twist": "a surprising change in a story",
          "sequel": "a film that continues an earlier one", "performance": "the way an actor plays a part"}
    words = sorted(df)
    order = [5, 2, 7, 0, 3, 6, 1, 4]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: movie night", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Do you prefer the cinema or your sofa?", "Which film could you watch again and again?", "Do you cry at films?"], "START TALKING")}</div></div>
{sub("A", "Film words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Dubbing or subtitles?", "Are sequels ever better than the first film?", "What makes a good ending?"], "USE THE WORDS")}""",
    30, """<ol><li><i>Film</i> and <i>movie</i> mean the same; <i>movie</i> is more common in American English.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("The last ferry: put in order · who thinks it? · infer",
                      "present tenses for plots and reviews", "Complete a plot · review phrases · Use it (oral)",
                      "third person -s (27.2) · compare two pictures · tell a plot, guess the film · discussion", "film idioms · word building · writing: a film review"),
        """DECEMBER. DANNY and FERNANDA go to see <i>The Last Ferry</i> (an invented film) and tell BRUNO about it, giving away more than they should. S&C 5 is the source topic; the dialogue is original.""",
        """<i>the film passes in</i> (is set in); <i>history</i> for <i>story</i>; missing third person <i>-s</i>; <i>make a character</i> (play).""",
        "Track 27.1 The last ferry (Bruno, Danny and Fernanda; natural and slow) · Track 27.2 Repeat: telling a plot"))

    # Page 2 - Listening
    ev = [("She hears stories about a family.", 4), ("A woman is waiting for a boat.", 1), ("The screen goes black.", 6), ("The ferry is canceled.", 2), ("She gets on the ferry.", 5), ("An old man starts talking to her.", 3)]
    evl = "".join(f'<li>{A(str(n), "min-width:7mm")} {s}</li>' for s, n in ev)
    who = [("The actor is wonderful.", "Danny"), ("The ending doesn't work.", "Fernanda"), ("The ending is the best part.", "Danny"), ("It is better on a big screen.", "Fernanda"), ("I prefer a car chase.", "Bruno")]
    whol = "".join(f'<li>{s} {A(n, "min-width:22mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: the last ferry", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Danny and Fernanda tell Bruno about a film.</p>
{sub("A", "Listen. Number the events of the film 1 to 6.", "4 min")}
<ul style="margin:0;font-size:8.3pt;line-height:1.55;list-style:none;padding:0">{evl}</ul></div>{img('B', 38, 26)}</div>
{audiocard(["27.1 · NATURAL", "27.1 · SLOW"])}
{sub("B", "Listen again. Whose opinion is it: Danny's, Fernanda's or Bruno's?", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Who are the old man's stories about, and why does Fernanda stop Danny? {A("her family; it is a spoiler", "min-width:60mm")}</p>
{talk(["Would you go and see The Last Ferry?", "Do open endings annoy you?"])}""",
    30, """<ol><li>Before listening: show the photo and ask the student to invent the plot.</li>
<li>Then ask what information sounds like a spoiler.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.plot_present_tenses)

    # Page 4 - Practice
    pl = [("When the film starts, a man", "is running", "through a station.", "run, scene in progress"), ("He", "has missed", "the last train.", "miss, before this moment"),
          ("A stranger", "offers", "him a ride.", "offer"), ("They", "drive", "all night.", "drive"),
          ("He doesn't know that she", "is going to change", "his life.", "change, later")]
    pll = "".join(f"<li>{a} {gap(w, 34)} {e} <span class='small'>({c})</span></li>" for a, w, e, c in pl)
    rv = [("The film is", "set", "in 1950s Recife."), ("It tells the", "story", "of two sisters."), ("The mother is", "played", "by a newcomer."),
          ("It's based", "on", "a novel."), ("I'd give it four", "stars", ".")]
    rvb = "on · played · set · stars · story"
    rvl = "".join(f"<li>{a} {gap(w, 18)}{'' if e == '.' else ' '}{e}</li>" for a, w, e in rv)
    ch_ = [(["saw", "see"], "saw", "I", "it last Friday."), (["opens", "opened"], "opens", "In the first scene, a door", "."),
           (["shot", "shoot"], "shot", "They", "it in only three weeks."), (["dies", "died"], "dies", "At the end of the story, the king", ".")]
    chl = "".join(f"<li>{a} {ch(o, r_)}{'' if e == '.' else ' '}{e}</li>" for o, r_, a, e in ch_)
    b.page(f"""{sec(4, "Practice: no spoilers", "10 min")}
{sub("A", "Complete the plot with the correct present form.", "4 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{pll}</ol>
{sub("B", "Review phrases: " + rvb + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{rvl}</ol>
{sub("C", "Plot or real life? Choose.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{chl}</ol>
{talk(["Tell me the first five minutes of a film you love.", "Which actor's performance do you remember best?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A5: <i>will change</i> is also correct.</li></ol>""")

    # Page 5 - Speaking
    card = ("Listen to the plot and ask questions (Where is it set? Who plays…? What happens next?). Stop the student before the ending. Guess the film. Then tell a plot yourself and let them ask.")
    b.page(f"""{sec(5, "Speaking: guess the film", "18 min")}
{audiocard(["27.2"])}
{sub("A", "Listen and repeat. Pronounce every final -s.", "2 min", "27.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S272))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): the first picture is the start of a film, the second is its audience. Invent the story and their reaction.", "5 min")}
<div class="box sand"><h4>TALKING ABOUT A FILM</h4><p style="margin:0;font-size:8.3pt"><i>It's set in… · It tells the story of… · At first…, but then… · What I loved was… · I won't give away the ending.</i></p></div>
{sub("C", "Tell your teacher the plot of a real film without saying the title or the ending. Your teacher guesses.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Can a film change the way people think?", "3 min")}""",
    32, """<ol><li>C: listen for present forms and <i>-s</i>; correct after the story, not during it.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("a box-office hit", "a film that sells a lot of tickets"), ("a tearjerker", "a film made to make you cry"), ("steal the show", "get more attention than anyone else"),
           ("behind the scenes", "what happens away from the camera"), ("the big screen", "the cinema"), ("a flop", "a complete failure")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:48mm')}</li>" for k in order2)
    nn = [("direct (person)", "director"), ("produce (person)", "producer"), ("perform (noun)", "performance"), ("act (noun, activity)", "acting"), ("disappoint (adj. film)", "disappointing"), ("move (adj., emotional)", "moving")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Film idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("The film passes in Rio.", "The film is set in Rio.", "<i>pass</i> ≠ take place."), ("The history is boring.", "The story is boring.", "<i>history</i> = the past."), ("She makes the doctor.", "She plays the doctor.", "actors <i>play</i> parts.")])}
{lean.writing_task(sub, "Write a film review for a website: what it is about (no spoilers), the actors, one thing that works, one that doesn't, and your recommendation.", "The Last Ferry is a quiet film set in…", ["title, director or actors", "plot in the present tense", "one strength and one weakness", "a recommendation", "150–200 words"], "I can tell the plot of a film without spoiling it and give my opinion.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the review, check the present tense in the plot. Next class: Unit 28.</p>""")

    b.extra("Audio script", f"""
{sub("27.1", "The last ferry (natural and slow; Bruno, Danny and Fernanda)")}
<div style="line-height:1.22;font-size:7.9pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S271)}</div>
{sub("27.2", "Repeat: telling a plot")}
<p>{" · ".join(S272)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 27 - Talking about films and movies")
