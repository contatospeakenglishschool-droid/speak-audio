# Speak! Independence B2 - Unit 16 "Money" (all English) - lean format, B2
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
setup(band="B2 · UNIT 16", audio_json="audio_b2-unit-16.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-16"]
S161 = [x.split(": ", 1) for x in _r["16.1 Can we afford it?"].split("\n")]
S162 = [x.split(": ", 1)[1] for x in _r["16.2 Repeat: inverted conditionals"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 16", "Money", "Budgets and deposits · <b>inverted conditionals and alternatives to if</b>",
                       [("YOU CAN", "talk about budgets and spending, discuss imaginary situations and set conditions"),
                        ("LANGUAGE", "budget · deposit · afford · should you · had I · were I to · provided · otherwise"),
                        ("PRONUNCIATION", "stress in inverted clauses")])
    df = {"afford": "have enough money to pay for something", "bargain": "something bought for less than usual",
          "budget": "a plan of what you earn and spend", "debt": "money that you owe",
          "deposit": "money paid in advance and returned later", "income": "the money you receive regularly",
          "instalment": "one of several regular payments", "savings": "money kept for the future"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: saver or spender?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Are you a saver or a spender?", "What was the last thing you bought on impulse?", "Is it rude to talk about money?"], "START TALKING")}</div></div>
{sub("A", "Money words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Do you keep a budget?", "Would you buy something in instalments?", "What is worth saving for?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>instalment</i> is British spelling; American English writes <i>installment</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny and Bruno's budget: true or false · who says it? · infer",
                      "inverted conditionals (should, were, had) · supposing, provided, as long as, otherwise", "Choose and rewrite · collocations · Use it (oral)",
                      "stress in inverted clauses (16.2) · compare two pictures · role-play: asking for a loan · discussion", "money idioms · word building · writing: an article", "Listening"),
        """JUNE. DANNY and BRUNO are still waiting for NEIDE's answer about the two-bedroom flat and check whether they can afford it. The deposit is three months' rent; BRUNO has just bought a bike. MRS. LIMA advises putting aside ten percent a month and says that is how she could open the hostel. They do NOT yet have the flat. VtG 6 is the source topic; the dialogue is original.""",
        """<i>Should you will need</i>; <i>If had I known</i>; <i>Would I have known</i> for <i>Had I known</i>; <i>Was I to sell</i> in formal style; <i>unless you don't pay</i> (double negative).""",
        "Track 16.1 Can we afford it? (Danny, Bruno and Mrs. Lima; natural and slow) · Track 16.2 Repeat: inverted conditionals"))

    # Page 2 - Listening
    tf = [("Bruno thinks at first that they can easily afford the flat.", "T"), ("Lunch at the hostel will stay free.", "F: they will pay"),
          ("The deposit is one month's rent.", "F: three months"), ("Bruno bought the bike before he knew about the deposit.", "T"),
          ("Mrs. Lima suggests saving ten percent.", "T"), ("Danny and Bruno have got the flat.", "F: not yet")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("Had I known that, I wouldn't have bought it.", "Bruno"), ("Should you move out, you'll be paying.", "Mrs. Lima"), ("Supposing the deposit is covered…", "Danny"), ("Were I to sell it…", "Bruno"), ("Had we not saved…", "Mrs. Lima")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:20mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: can we afford it?", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Danny and Bruno are waiting to hear about the two-bedroom flat.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["16.1 · NATURAL", "16.1 · SLOW"])}
{sub("B", "Listen again. Who says it: Danny, Bruno or Mrs. Lima?", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Is Danny serious about the second job? {A("No, he is teasing Bruno about the bike", "min-width:60mm")}</p>
{talk(["Who is more careful with money, Danny or Bruno?", "Is ten percent a realistic amount to save?"])}""",
    30, """<ol><li>Before listening: <i>What costs do people forget when they move?</i></li>
<li>Ask the student to note every condition without <i>if</i>.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.inverted_conditionals)

    # Page 4 - Practice
    ex = [(["Should", "Would"], "Should", "", "you need a loan, call us."), (["Had", "Have"], "Had", "", "I known the price, I'd have waited."),
          (["Were", "Would"], "Were", "", "I to win, I'd buy a house."), (["provided", "unless"], "provided", "I'll lend it", "you pay me back."),
          (["unless", "as long as"], "unless", "We can't go", "we save more."), (["otherwise", "supposing"], "otherwise", "Pay today;", "it costs more.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("If you should have any questions, email me. (Should)", "Should you have any questions, email me."),
          ("If I had saved more, I could have bought it. (Had)", "Had I saved more, I could have bought it."),
          ("If they were to raise the rent, we'd move. (Were)", "Were they to raise the rent, we'd move."),
          ("You can borrow it if you return it Friday. (as long as)", "You can borrow it as long as you return it Friday."),
          ("If you don't pay now, you'll lose the offer. (unless)", "You'll lose the offer unless you pay now.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    cl = [("pay", "a deposit"), ("take out", "a loan"), ("run into", "debt"), ("make", "ends meet"), ("open", "an account")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: without if", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite with the word in brackets.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Money collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["Were you to win a lot of money, what would you do first?", "Had you known something, what would you not have bought?", "Would you lend money to a friend? Under what conditions?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A and B: in inverted clauses there is no <i>if</i> and the auxiliary comes first.</li></ol>""")

    # Page 5 - Speaking
    card = ("You work at a bank. The student wants a loan to start a small business. Ask about income, debts and plans, and set two conditions (provided that…, as long as…).")
    b.page(f"""{sec(5, "Speaking: money talks", "18 min")}
{audiocard(["16.2"])}
{sub("A", "Listen and repeat. Notice the stress on Should, Had and Were.", "2 min", "16.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S162))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which person would you trust with your money?", "5 min")}
<div class="box sand"><h4>SETTING CONDITIONS</h4><p style="margin:0;font-size:8.3pt"><i>Provided that… · As long as… · Supposing you…? · Should there be a problem,… · Otherwise,…</i></p></div>
{sub("C", "Role-play: you want a loan for a small business. Your teacher works at the bank.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Should schools teach children how to manage money?", "3 min")}""",
    32, """<ol><li>C: listen for conditions without <i>if</i>.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("break the bank", "cost more than you can pay"), ("tighten your belt", "spend less than usual"), ("cost an arm and a leg", "be very expensive"),
           ("save for a rainy day", "keep money for future problems"), ("splash out", "spend a lot on something enjoyable"), ("be hard up", "have very little money")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:44mm')}</li>" for k in order2)
    nn = [("save (plural noun)", "savings"), ("spend (noun)", "spending"), ("afford (adj.)", "affordable"), ("invest (noun)", "investment"), ("economy (adj., careful)", "economical"), ("pay (noun)", "payment")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Money idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("If had I known, I'd have waited.", "Had I known, I'd have waited.", "no <i>if</i> with inversion."), ("Would you need help, call me.", "Should you need help, call me.", "<i>should</i> for possibility."), ("Unless you don't pay, we'll cancel.", "Unless you pay, we'll cancel.", "<i>unless</i> is already negative.")])}
{lean.writing_task(sub, "Write an article for a student magazine: “How to live on a small budget”. Give practical advice and say what to do if something goes wrong.", "Had I known these five things a year ago,…", ["a title and a clear introduction", "three pieces of advice, one per paragraph", "one inverted conditional", "<i>provided</i>, <i>as long as</i> or <i>otherwise</i>", "150–200 words"], "I can talk about budgets and spending, discuss imaginary situations and set conditions.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the article, check the title, paragraphs and conditions. Next class: Unit 17.</p>""")

    b.extra("Audio script", f"""
{sub("16.1", "Can we afford it? (natural and slow; Bruno, Danny and Mrs. Lima)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S161)}</div>
{sub("16.2", "Repeat: inverted conditionals")}
<p>{" · ".join(S162)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 16 - Money")
