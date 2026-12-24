# Speak! Independence B2 - Unit 19 "Talking about home" (all English) - lean format, B2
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
setup(band="B2 · UNIT 19", audio_json="audio_b2-unit-19.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-19"]
S192 = [x.split(": ", 1)[1] for x in _r["19.2 Repeat: advanced comparisons"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 19", "Talking about home", "Old home, new home · <b>advanced comparisons</b>",
                       [("YOU CAN", "compare places precisely, show how big a difference is and describe what home means to you"),
                        ("LANGUAGE", "nowhere near · nothing like · considerably · a great deal · by far · the more, the more"),
                        ("PRONUNCIATION", "stress in comparisons")])
    df = {"chore": "a boring job you have to do at home", "cozy": "warm, comfortable and pleasant",
          "cramped": "too small for the people or things in it", "household": "all the people who live in one home",
          "homesick": "sad because you are away from home", "roomy": "with plenty of space",
          "settle in": "start to feel comfortable in a new place", "storage": "space for keeping things"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what makes a home?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Where do you feel most at home?", "How is your home different from the one you grew up in?", "What is one object that makes a place yours?"], "START TALKING")}</div></div>
{sub("A", "Home words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which chore do you hate most?", "How long did it take you to settle in?", "Have you ever been homesick?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>cozy</i> is American spelling; British English writes <i>cosy</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: paragraph headings · true, false or not given · find the words",
                      "nowhere near, nothing like · considerably, a great deal, slightly · by far · the more, the more", "Choose · rewrite · Use it (oral)",
                      "comparison stress (19.2) · compare two pictures · role-play: choosing a home · debate", "home idioms · word building · writing: a comparative essay", "Reading"),
        """AUGUST. DANNY and BRUNO have been in the flat for a month. NEIDE has fixed almost everything. The flat is quieter and roomier but less lively and more expensive; Danny cannot cook like MRS. LIMA; they still eat at the hostel often. FERNANDA now has Danny's old room. S&C 4 is the source topic; the text is original.""",
        """<i>more quieter</i>; <i>nowhere near so big than</i> (say <i>as big as</i>); <i>nothing like as</i> without a second <i>as</i>; <i>very better</i> (say <i>much better</i>); <i>the more I cook, more I learn</i>.""",
        "Track 19.1 Nothing like home (Danny reads his blog; comments by Bruno, Mrs. Lima and Fernanda; natural and slow) · Track 19.2 Repeat: advanced comparisons"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("A quieter life", 1), ("Space to spare", 2), ("The price of independence", 3), ("A disaster in the kitchen", 4), ("Slowly becoming ours", 5), ("Never far away", 6)]
    hl = " · ".join(sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("Danny finds the flat more interesting than the hostel.", "F: nowhere near as interesting"), ("Danny's new bedroom is bigger than the old one.", "T: twice as big"),
          ("Bruno pays more of the bills than Danny.", "NG"), ("Bruno finished the beans.", "F: he didn't"), ("Mrs. Lima now buys less rice.", "F: the same amount")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: nothing like home", "12 min")}
{audiocard(["19.1 · NATURAL", "19.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.7">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.35">{tfl}</ol>""",
    30, """<ol><li>Extra question: <i>Underline every comparison and say if the difference is big or small.</i> They lead into page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.advanced_comparisons)

    # Page 4 - Practice
    ex = [(["much", "very"], "much", "My room is", "bigger now."), (["as", "than"], "as", "It isn't nearly as noisy", "the hostel."),
          (["by far", "far by"], "by far", "That was", "the worst meal."), (["twice as", "two times more"], "twice as", "The rent is", "high as I expected."),
          (["the more", "more"], "the more", "The more I cook,", "I learn."), (["slightly", "slight"], "slightly", "The flat is", "colder.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("The hostel is much livelier than the flat. (nowhere near)", "The flat is nowhere near as lively as the hostel."),
          ("My cooking is very different from hers. (nothing like)", "My cooking is nothing like hers."),
          ("The new shower is much hotter. (a great deal)", "The new shower is a great deal hotter."),
          ("This chair is as ugly as that one. (every bit)", "This chair is every bit as ugly as that one."),
          ("When the bills are bigger, he is more careful. (the…, the…)", "The bigger the bills, the more careful he is.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    cl = [("do", "the dishes"), ("make", "the bed"), ("take out", "the trash"), ("mop", "the floor"), ("hang out", "the washing")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: how big a difference?", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite with the words in brackets.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Chores: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["Compare your home now with your childhood home.", "What is by far the best room in your home?", "Finish: The older I get, the…"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: check the order of the two halves in item 5.</li></ol>""")

    # Page 5 - Speaking
    card = ("Offer the student two homes: a small flat downtown, expensive but near work, and a large house an hour away, cheap but quiet. Defend whichever one the student rejects.")
    b.page(f"""{sec(5, "Speaking: old home, new home", "18 min")}
{audiocard(["19.2"])}
{sub("A", "Listen and repeat. Notice which words are stressed.", "2 min", "19.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S192))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. How different is life in these two places?", "5 min")}
<div class="box sand"><h4>COMPARING PRECISELY</h4><p style="margin:0;font-size:8.3pt"><i>It's nowhere near as… · It's nothing like… · It's considerably… · It's every bit as… · It's by far the…</i></p></div>
{sub("C", "Role-play: choose between two homes your teacher offers. Compare them and decide.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Debate: Young adults should leave home by twenty-five. You agree; your teacher disagrees. Then change sides.", "3 min")}""",
    32, """<ol><li>B and C: push for modifiers, not only <i>more</i> and <i>-er</i>.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("feather your nest", "make your home comfortable"), ("there's no place like home", "home is the best place"), ("keep the house in order", "keep your home tidy and organized"),
           ("live out of a suitcase", "travel so much that you never unpack"), ("under one roof", "in the same building"), ("hit home", "be understood in a strong, personal way")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:40mm')}</li>" for k in order2)
    nn = [("comfort (adj.)", "comfortable"), ("noise (adj.)", "noisy"), ("live (adj., full of life)", "lively"), ("tidy (opposite)", "untidy"), ("decorate (noun)", "decoration"), ("independent (noun)", "independence")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:20mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Home idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("It's more quieter.", "It's much quieter.", "one comparative only."), ("It's very better.", "It's much better.", "no <i>very</i> with comparatives."), ("The more I work, more I earn.", "The more I work, the more I earn.", "<i>the</i> in both halves.")])}
{lean.writing_task(sub, "Write an essay comparing living alone with living in a shared house. Discuss both and say which is better for a young adult, and why.", "Where we live affects how we live…", ["introduction, two body paragraphs, conclusion", "three modified comparisons (<i>considerably, nowhere near, by far</i>)", "linking words for contrast", "formal style", "150–200 words"], "I can compare places precisely and describe what home means to me.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the essay, check the paragraphs and the comparisons. Next class: Review 2.</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Danny:</b> {TITLE}. {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("19.1", "Nothing like home (natural and slow; Danny reads his blog; comments by Bruno, Mrs. Lima and Fernanda)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("19.2", "Repeat: advanced comparisons")}
<p>{" · ".join(S192)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 19 - Talking about home")
