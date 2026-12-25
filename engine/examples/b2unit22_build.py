# Speak! Independence B2 - Unit 22 "Elections and voting" (all English) - lean format, B2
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
setup(band="B2 · UNIT 22", audio_json="audio_b2-unit-22.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-22"]
S221 = [x.split(": ", 1) for x in _r["22.1 Two candidates, one street"].split("\n")]
S222 = [x.split(": ", 1)[1] for x in _r["22.2 Repeat: nouns in formal English"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 22", "Elections and voting", "Candidates, campaigns and formal English · <b>nominalization</b>",
                       [("YOU CAN", "understand a formal article, compare candidates and explain who you would choose"),
                        ("LANGUAGE", "election · proposal · participation · attendance · approval · refusal"),
                        ("PRONUNCIATION", "stress in nouns: e-LEC-tion, pro-PO-sal")])
    df = {"ballot": "the paper you use to vote", "campaign": "planned activities to win an election",
          "candidate": "a person who wants to be chosen", "fee": "money you pay to belong to a group",
          "poll": "a survey of how people plan to vote", "resident": "a person who lives in a place",
          "turnout": "the number of people who vote", "resign": "leave your job by your own choice"}
    words = sorted(df)
    order = [2, 6, 0, 4, 7, 1, 3, 5]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: cast your vote", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Have you ever voted for a class, club or building representative?", "Would you ever be a candidate for something?", "What makes you trust a candidate?"], "START TALKING")}</div></div>
{sub("A", "Election words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Should voting be compulsory? Why or why not?", "Why is turnout low in some elections?", "Do polls change how people vote?"], "USE THE WORDS")}""",
    30, """<ol><li>Keep the discussion about how voting works; there is no need to talk about parties.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Two candidates, one street: whose proposal · true, false or not given · formal nouns in the text",
                      "nominalization: noun endings and sentence changes", "Word forms and rewrite · noun + preposition · Use it (oral)",
                      "noun stress (22.2) · compare two pictures · campaign speech and questions · discussion", "election idioms · word building · writing: a report", "Reading"),
        """OCTOBER. The neighborhood association is electing a president. MR. NOGUEIRA, the pharmacist, wants lighting and cameras and a higher fee. MRS. LIMA has decided to run: car-free Sundays, a list of repair workers, a lunch for people who live alone, no new fee. DANNY is her whole campaign team. The result is not known yet. EfL Upper 4 is the source topic; the article, the association and the candidates are fictional.""",
        """<i>do a decision</i> (make); <i>an increase of prices</i> (in); <i>participate of</i> (participate in); word stress moving in <i>e-LEC-tion</i>, <i>par-ti-ci-PA-tion</i>.""",
        "Track 22.1 Two candidates, one street (reporter; comments by Mrs. Lima, Danny and Bruno; natural and slow) · Track 22.2 Repeat: nouns in formal English", listen_label="Reading"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    who = [("The fee should not go up.", "L"), ("Cameras would make the street safer.", "N"), ("Neighbors who live alone should have a monthly meal.", "L"), ("The sidewalks must be repaired.", "B"), ("Closing the street may not be a good idea.", "N")]
    whol = "".join(f'<li>{s} {A(n, "min-width:10mm")}</li>' for s, n in who)
    tf = [("The current president lost the last election.", "F: he is retiring"), ("Mr. Nogueira has worked as the association's treasurer.", "T"),
          ("The debate had three times the usual audience.", "T"), ("Mrs. Lima is ahead in the polls.", "NG"), ("Only property owners can vote.", "F: any resident over sixteen")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: two candidates, one street", "12 min")}
{audiocard(["22.1 · NATURAL", "22.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Mr. Nogueira (N), Mrs. Lima (L) or both (B)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.4">{whol}</ol>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.35">{tfl}</ol>""",
    30, """<ol><li>Extra: <i>Find five nouns made from verbs</i> (election, retirement, departure, installation, refusal). They lead into page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.nominalization)

    # Page 4 - Practice
    wf = [("The committee gave its", "approval", "to the plan.", "APPROVE"), ("There was a large", "increase", "in turnout.", "INCREASE"),
          ("Her", "refusal", "to answer surprised everyone.", "REFUSE"), ("We need more", "participation", "from young residents.", "PARTICIPATE"),
          ("The", "safety", "of children is important.", "SAFE"), ("His", "absence", "was noticed at the debate.", "ABSENT")]
    wfl = "".join(f"<li>{a} {gap(w, 26)} {e} <span class='small'>({c})</span></li>" for a, w, e, c in wf)
    rw = [("They decided quickly. → Their …", "Their decision was quick."),
          ("He retired, and that surprised us. → His …", "His retirement surprised us."),
          ("The candidates agreed on one point. → There was …", "There was agreement on one point."),
          ("We will announce the winner tonight. → The …", "The announcement of the winner will be made tonight."),
          ("Residents attended in large numbers. → There was …", "There was a large attendance of residents.")]
    rwl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in rw)
    pr = [("a rise", "in", "the monthly fee"), ("the need", "for", "cameras"), ("doubts", "about", "the plan"), ("a proposal", "for", "better lighting"), ("opposition", "to", "the new fee")]
    prl = "".join(f"<li>{a} {gap(p, 14)} {c}</li>" for a, p, c in pr)
    b.page(f"""{sec(4, "Practice: make it formal", "10 min")}
{sub("A", "Complete with the noun form of the word in parentheses.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{wfl}</ol>
{sub("B", "Rewrite in a formal style with a noun.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{sub("C", "Noun + preposition: about · for · in · to.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{prl}</ol>
{talk(["What improvement does your street need?", "What was your last important decision?", "Is attendance at meetings in your building high or low?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: accept other correct versions with the same noun.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are an undecided resident. You pay the fee every month and you are tired of promises. Ask: How much will it cost? Who will do the work? What happens if it fails? Vote at the end and explain your decision.")
    b.page(f"""{sec(5, "Speaking: why should I vote for you?", "18 min")}
{audiocard(["22.2"])}
{sub("A", "Listen and repeat. Stress the nouns.", "2 min", "22.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S222))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('B', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which shows a bigger challenge for a neighborhood?", "5 min")}
<div class="box sand"><h4>CAMPAIGN LANGUAGE</h4><p style="margin:0;font-size:8.3pt"><i>My main proposal is… · I'm committed to the improvement of… · There is an urgent need for… · With your support, … · That's a fair question.</i></p></div>
{sub("C", "You are a candidate. Give a one-minute speech with three proposals. Then answer your teacher's questions.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Who would you vote for, Mr. Nogueira or Mrs. Lima? Why?", "3 min")}""",
    32, """<ol><li>C: listen for at least three nouns from today's lesson.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("throw your hat in the ring", "announce that you will compete"), ("a landslide", "a very easy win with most votes"), ("neck and neck", "exactly level in a competition"),
           ("have a say", "have the right to give an opinion"), ("behind closed doors", "in private, without the public"), ("a show of hands", "a vote in which people raise their hands")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:48mm')}</li>" for k in order2)
    nn = [("elect (noun)", "election"), ("retire (noun)", "retirement"), ("propose (noun)", "proposal"), ("prefer (noun)", "preference"), ("close (noun)", "closure"), ("secure (noun)", "security")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Election idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("We did a decision.", "We made a decision.", "<i>make</i> a decision."), ("an increase of the fee", "an increase in the fee", "<i>in</i> + what changes."), ("the participation on the vote", "participation in the vote", "<i>participation in</i>.")])}
{lean.writing_task(sub, "You attended a residents' meeting about two problems in your neighborhood. Write a short report for the association: purpose, the two problems, what people said and your recommendation.", "The purpose of this report is to summarize the discussion at the meeting on…", ["title and headings", "formal style, no contractions", "four nouns made from verbs or adjectives", "a clear recommendation", "150–200 words"], "I can understand a formal article, compare candidates and explain who I would choose.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the report, check headings and register. Next class: Unit 23.</p>""")

    b.extra("Audio script", f"""
{sub("22.1", "Two candidates, one street (natural and slow; reporter; comments by Mrs. Lima, Danny and Bruno)")}
<div style="line-height:1.22;font-size:7.9pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S221)}</div>
{sub("22.2", "Repeat: nouns in formal English")}
<p>{" · ".join(S222)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 22 - Elections and voting")
