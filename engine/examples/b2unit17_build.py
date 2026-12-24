# Speak! Independence B2 - Unit 17 "Buying a home" (all English) - lean format, B2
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
setup(band="B2 · UNIT 17", audio_json="audio_b2-unit-17.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-17"]
S172 = [x.split(": ", 1)[1] for x in _r["17.2 Repeat: relative adverbs and reduced relatives"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 17", "Buying a home", "Houses and how we get them · <b>relative adverbs and reduced relatives</b>",
                       [("YOU CAN", "talk about buying and renting, describe places and people concisely, and recommend an area"),
                        ("LANGUAGE", "mortgage · down payment · lease · where · when · why · whereby · the man selling it"),
                        ("PRONUNCIATION", "pauses in long sentences")])
    df = {"down payment": "the first part of the price, paid at once", "landlord": "a person who owns a place and rents it",
          "lease": "a contract for renting a property", "mortgage": "a loan from a bank to buy a house",
          "neighborhood": "the area around your home", "property": "a building or land that someone owns",
          "renovate": "repair and improve an old building", "tenant": "a person who pays rent to live somewhere"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: rent or buy?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Do you rent or own the place where you live?", "What is the first thing you look at in a house?", "Would you buy a house that needs a lot of work?"], "START TALKING")}</div></div>
{sub("A", "Home words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What makes a good neighborhood?", "What would a perfect landlord do?", "Is it better to renovate or to move?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>lease</i> is also a verb: <i>We leased the flat for a year</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: paragraph headings · true, false or not given · find the words",
                      "where, when, why, whereby · reduced relatives (-ing, past participle, adjective)", "Choose · make it shorter · Use it (oral)",
                      "pauses (17.2) · compare two pictures · role-play: at the real estate agent's · debate", "home idioms · word building · writing: a report", "Reading"),
        """JUNE. NEIDE has said yes: DANNY and BRUNO get the two-bedroom flat and pick up the keys at the beginning of next month (they have NOT moved yet). Danny asks MRS. LIMA how she got the house: she was twenty-eight, she and her husband saved for six years, bought a house in bad condition, needed two guarantors (her sister and the baker) and rented rooms to pay the mortgage. That is how the hostel began. VtG 46 is the source topic; the text is original.""",
        """<i>the house where I live in</i>; <i>the reason because</i> (say <i>the reason why</i>); <i>the man is selling it smiled</i> (say <i>the man selling it</i>); <i>the house building in 1950</i> (say <i>built</i>).""",
        "Track 17.1 The house where it started (Danny reads his blog; comments by Bruno, Mrs. Lima and Fernanda; natural and slow) · Track 17.2 Repeat: relative adverbs and reduced relatives"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("Good news and a question", 1), ("One room behind a bakery", 2), ("Full of character", 3), ("Two guarantors", 4), ("Soup and a broom", 5), ("Only two streets away", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("Danny and Bruno have already moved into the flat.", "F: keys next month"), ("Mrs. Lima saved for six years before buying.", "T"),
          ("Her husband immediately loved the house.", "F: he wanted to run away"), ("The baker was Mrs. Lima's relative.", "NG"), ("Mrs. Lima talks at length about her husband's illness.", "F: she goes to check the rice")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: the house where it started", "12 min")}
{audiocard(["17.1 · NATURAL", "17.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.7">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.35">{tfl}</ol>""",
    30, """<ol><li>Extra question: <i>Underline every <i>where, when, why</i> and <i>whereby</i>.</i> They lead into page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.relative_adverbs_reduced)

    # Page 4 - Practice
    ex = [(["where", "when"], "where", "That's the café", "we first met."), (["when", "why"], "when", "I remember the day", "we moved."),
          (["why", "where"], "why", "Tell me the reason", "you left."), (["whereby", "why"], "whereby", "They have an agreement", "he pays monthly."),
          (["living", "lived"], "living", "The woman", "next door is a nurse."), (["building", "built"], "built", "It's a house", "in the 1950s.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("The man who is selling the flat is friendly.", "The man selling the flat is friendly."),
          ("The photos which were taken by the agent are misleading.", "The photos taken by the agent are misleading."),
          ("Anyone who wants to see the house should call.", "Anyone wanting to see the house should call."),
          ("Tenants who are unable to pay must tell us.", "Tenants unable to pay must tell us."),
          ("This is the town. I grew up there. (where)", "This is the town where I grew up.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    cl = [("take out", "a mortgage"), ("sign", "a lease"), ("make", "an offer"), ("pay", "the rent"), ("move", "house")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: say it shorter", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Make it shorter, or join the sentences.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["Describe a place where you were very happy.", "Is there a reason why you live in your neighborhood?", "Describe someone living near you."], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: in 1–4 cut the relative pronoun (and <i>be</i>); in 3 the verb becomes <i>-ing</i>.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are a real estate agent with a small old house to sell. Describe it very positively (full of character). Answer questions, but admit one problem only if you are asked about it directly.")
    b.page(f"""{sec(5, "Speaking: full of character", "18 min")}
{audiocard(["17.2"])}
{sub("A", "Listen and repeat. Notice the pauses and the stress.", "2 min", "17.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S172))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which home would you choose, and why?", "5 min")}
<div class="box sand"><h4>ASKING ABOUT A PROPERTY</h4><p style="margin:0;font-size:8.3pt"><i>Is there anything that needs repairing? · How old is the roof? · What are the neighbors like? · Would the owner accept a lower offer?</i></p></div>
{sub("C", "Role-play: you want to buy a house. Your teacher is the real estate agent.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Debate: It is better to rent than to buy. You agree; your teacher disagrees. Then change sides.", "3 min")}""",
    32, """<ol><li>B and C: push for <i>a house built…, a street where…</i>.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("feel at home", "feel comfortable and relaxed"), ("get on the property ladder", "buy your first home"), ("a fixer-upper", "a cheap house that needs repairs"),
           ("home away from home", "a place as comfortable as your own house"), ("on the house", "free, paid for by the business"), ("bring the house down", "make an audience laugh or clap a lot")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:40mm')}</li>" for k in order2)
    nn = [("own (person)", "owner"), ("rent (person)", "renter"), ("renovate (noun)", "renovation"), ("neighbor (noun, area)", "neighborhood"), ("spacious (noun)", "space"), ("convenient (adj., opposite)", "inconvenient")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:20mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "House and home idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("The house where I live in is old.", "The house where I live is old.", "<i>where</i> already means <i>in which</i>."), ("That's the reason because I left.", "That's the reason why I left.", "<i>reason why</i>."), ("A house building in 1950.", "A house built in 1950.", "passive: past participle.")])}
{lean.writing_task(sub, "A foreign friend is moving to your city. Write a short report on one neighborhood where they could live: homes, transport, shops and one problem. Finish with a recommendation.", "The aim of this report is to describe…", ["headings for each section", "two relative adverbs (<i>where, when, why, whereby</i>)", "two reduced relatives", "a clear recommendation", "150–200 words"], "I can talk about buying and renting, describe places and people concisely, and recommend an area.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the report, check headings and relative clauses. Next class: Unit 18.</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Danny:</b> {TITLE}. {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("17.1", "The house where it started (natural and slow; Danny reads his blog; comments by Bruno, Mrs. Lima and Fernanda)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("17.2", "Repeat: relative adverbs and reduced relatives")}
<p>{" · ".join(S172)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 17 - Buying a home")
