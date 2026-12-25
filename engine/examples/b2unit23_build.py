# Speak! Independence B2 - Unit 23 "The media" (all English) - lean format, B2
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
setup(band="B2 · UNIT 23", audio_json="audio_b2-unit-23.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-23"]
S231 = [x.split(": ", 1) for x in _r["23.1 Front page"].split("\n")]
S232 = [x.split(": ", 1)[1] for x in _r["23.2 Repeat: headlines and be to"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 23", "The media", "News, headlines and fair reporting · <b>headline English and be to</b>",
                       [("YOU CAN", "understand headlines, discuss how news is reported and report official plans"),
                        ("LANGUAGE", "headline · source · editor · coverage · misleading · be to + verb"),
                        ("PRONUNCIATION", "stress in headlines and weak <i>to</i>")])
    df = {"broadcast": "send out a program on TV or radio", "correction": "a note that fixes a mistake in a news story",
          "coverage": "the amount of attention the news gives a subject", "editor": "the person who decides what is published",
          "headline": "the title of a news story", "misleading": "giving a wrong idea",
          "source": "a person or document that gives information", "subscribe": "pay or sign up to receive something regularly"}
    words = sorted(df)
    order = [4, 2, 7, 0, 5, 1, 6, 3]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: in the news", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Where do you get your news?", "Do you read the whole story or only the headline?", "Would you like to be in the newspaper?"], "START TALKING")}</div></div>
{sub("A", "Media words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["How do you check if a story is true?", "Which news source do you trust, and why?", "Is local news still important?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>news</i> is singular: <i>The news is good</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Front page: true or false · who says it? · infer",
                      "headline rules · be to + base verb", "Headlines into sentences · be to · Use it (oral)",
                      "headlines and weak to (23.2) · compare two pictures · role-play: interviewing a candidate · discussion", "news idioms · word building · writing: a letter to the editor", "Listening"),
        """OCTOBER, election week. A local paper, <i>The Corner Post</i>, prints HOSTEL OWNER TO BAN CARS on its front page, although MRS. LIMA only wants one car-free block on Sundays. DANNY offers to interview her on his podcast (thirty-two listeners). The vote is on Saturday and the result is not known yet. VtG 23 is the source topic; the newspaper and the dialogue are fictional.""",
        """<i>the news are</i> (is); <i>a news</i> (a piece of news); <i>notice</i> used as <i>news</i> (notícia → news story); <i>is to announce</i> instead of <i>is to be announced</i>.""",
        "Track 23.1 Front page (Bruno, Danny and Mrs. Lima; natural and slow) · Track 23.2 Repeat: headlines and be to"))

    # Page 2 - Listening
    tf = [("Danny reads the article before Bruno.", "F: Bruno showed it to him"), ("Mrs. Lima wants to ban cars every day.", "F: one block on Sundays"),
          ("Only one neighbor in the article is angry.", "T"), ("Mrs. Lima has spoken to the editor.", "T"),
          ("The paper printed a long answer from Mrs. Lima.", "F: she was not available"), ("The interview is tonight.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("Read the headline before you celebrate.", "Bruno"), ("You should demand a correction.", "Danny"), ("I was in my kitchen all day.", "Mrs. Lima"), ("Your podcast has thirty-one listeners.", "Bruno"), ("No dramatic titles.", "Mrs. Lima")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:20mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: front page", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Election week: Mrs. Lima is in the local paper.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["23.1 · NATURAL", "23.1 · SLOW"])}
{sub("B", "Listen again. Who says it: Danny, Bruno or Mrs. Lima?", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why is the headline misleading? {A("it says she will ban cars, but the plan is only one block on Sundays", "min-width:60mm")}</p>
{talk(["Was the editor's answer fair?", "Would a podcast with 32 listeners help a campaign?"])}""",
    30, """<ol><li>Before listening: write HOSTEL OWNER TO BAN CARS on the board and ask what the story is.</li>
<li>Then ask what the story really is.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.headlines_be_to)

    # Page 4 - Practice
    hd = [("MAYOR TO VISIT MARKET", "The mayor is to visit the market."), ("STORM CLOSES AIRPORT", "A storm has closed the airport."),
          ("NEW LIBRARY OPENED", "A new library has been opened."), ("RENTS RISING", "Rents are rising."), ("PARENTS BACK SCHOOL PLAN", "Parents support the school plan.")]
    hdl = "".join(f"<li><b>{h}</b><br>{A(w, 'min-width:90mm')}</li>" for h, w in hd)
    bt = [("The president", "is to speak", "tonight.", "speak"), ("Two new bus lines", "are to be opened", "in May.", "open, passive"),
          ("The museum", "is not to close", "after all.", "not close"), ("The results", "are to be announced", "on Friday.", "announce, passive"),
          ("She", "was to sing", ", but the concert was canceled.", "sing, past plan")]
    btl = "".join(f"<li>{a} {gap(w, 32)} {e} <span class='small'>({c})</span></li>" for a, w, e, c in bt)
    wd = ["ban", "back", "bid", "row", "vow"]
    mean = [("an argument", "row"), ("forbid", "ban"), ("promise", "vow"), ("support", "back"), ("an attempt", "bid")]
    ml = "".join(f"<li>{m} {gap(w, 16)}</li>" for m, w in mean)
    b.page(f"""{sec(4, "Practice: read all about it", "10 min")}
{sub("A", "Turn each headline into a full sentence.", "4 min")}
<ol style="line-height:1.3;font-size:8.3pt;margin:0">{hdl}</ol>
{sub("B", "Complete with be to and the verb.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{btl}</ol>
{sub("C", "Headline words: " + " · ".join(sorted(wd)) + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{ml}</ol>
{talk(["What is the biggest story this week?", "Invent a headline about your last weekend."], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A5: <i>are backing</i> or <i>have backed</i> are also fine.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are Mrs. Lima. Answer calmly: one car-free block on Sundays, a shared repair list, a monthly lunch for people who live alone, no higher fee. Sidewalks first. If the question is unfair, say so politely.")
    b.page(f"""{sec(5, "Speaking: breaking silence", "18 min")}
{audiocard(["23.2"])}
{sub("A", "Listen and repeat. Keep to weak; stress the headline words.", "2 min", "23.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S232))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which way of getting news is more reliable?", "5 min")}
<div class="box sand"><h4>INTERVIEWING</h4><p style="margin:0;font-size:8.3pt"><i>Is it true that…? · According to The Corner Post,… · What exactly are you planning? · How would you respond to…? · Anything you'd like to correct?</i></p></div>
{sub("C", "Role-play: you are Danny, interviewing the candidate. Your teacher is Mrs. Lima. Then give your interview a fair headline.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Should newspapers be punished for misleading headlines?", "3 min")}""",
    32, """<ol><li>C: prepare four questions first. Praise a headline that is short but true.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("make headlines", "be important news"), ("hit the newsstands", "go on sale, as a paper or magazine"), ("off the record", "not to be published"),
           ("a scoop", "a story that one reporter gets first"), ("get the wrong end of the stick", "misunderstand completely"), ("spread like wildfire", "become known very quickly")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:52mm')}</li>" for k in order2)
    nn = [("journal (person)", "journalist"), ("publish (noun)", "publication"), ("correct (noun)", "correction"), ("mislead (adj.)", "misleading"), ("rely (adj.)", "reliable"), ("report (person)", "reporter")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "News idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("The news are bad.", "The news is bad.", "<i>news</i> is singular."), ("I have a news.", "I have some news.", "uncountable."), ("I saw a notice on TV.", "I saw a news story on TV.", "a <i>notice</i> is a sign.")])}
{lean.writing_task(sub, "A local paper printed a misleading headline about you, your school or your street. Write a letter to the editor: say what was published, correct it and ask for a correction.", "Dear Editor, I am writing about the article published on…", ["the article and the date", "what is wrong and what is true", "one <i>be to</i> (<i>The plan is to be discussed…</i>)", "a polite request, formal style", "150–200 words"], "I can understand headlines, discuss how news is reported and report official plans.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the letter, check the tone: firm and polite. Next class: Unit 24.</p>""")

    b.extra("Audio script", f"""
{sub("23.1", "Front page (natural and slow; Bruno, Danny and Mrs. Lima)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S231)}</div>
{sub("23.2", "Repeat: headlines and be to")}
<p>{" · ".join(S232)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 23 - The media")
