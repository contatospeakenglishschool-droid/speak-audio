# Speak! Independence B2 - Unit 05 "Visiting Brazil" (all English) - lean format, B2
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
setup(band="B2 · UNIT 05", audio_json="audio_b2-unit-05.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-05"]
S052 = [x.split(": ", 1)[1] for x in _r["05.2 Repeat: passive infinitives and gerunds"].split("\n")]
_t = json.load(open("text.json"))
TITLE, INTRO, HEADS, PARAS, COMMENTS = _t["TITLE"], _t["INTRO"], _t["HEADS"], _t["PARAS"], _t["COMMENTS"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def lines(n):
        return '<div class="wline"></div>' * n
    def gap(w, mm=24):
        return R(w) if T else f'<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:{mm}mm">&nbsp;</span>'

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B2 · UNIT 05", "Visiting Brazil", "Travel writing and recommendations · <b>passive infinitives and gerunds</b>",
                       [("YOU CAN", "recommend places in Brazil, plan a route for a visitor and write a travel review"),
                        ("LANGUAGE", "bucket list · detour · funky · must-see · stroll · stunning · towering · up to scratch · head over · stretch · delights · contribute · being rushed · to be explored"),
                        ("PRONUNCIATION", "weak to be and being in passive forms (deserve to be photographed)")])
    df = {"bucket list": "things you want to do before you die", "detour": "a longer route to visit a place or avoid a problem", "funky": "cool and unusual, in a good way",
          "must-see": "something you really should visit or watch", "stroll": "a slow, relaxed walk", "stunning": "extremely beautiful or impressive",
          "towering": "extremely tall and impressive", "up to scratch": "good enough; of an acceptable standard"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: show me Brazil", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Which places in Brazil would you recommend to a foreign friend? Why?", "Which places in Brazil are on your own bucket list?", "Do you prefer road trips or flying? Why?"], "START TALKING")}</div></div>
{sub("A", "Travel words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What's a must-see place in your city?", "Have you ever been to a restaurant that wasn't up to scratch?", "When was the last time you took a detour on a trip? Was it worth it?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: the Linguahouse warm-up is a quiz of facts about Brazil; we made it personal instead (the student is the expert here).</li>
<li>A: words from the Linguahouse video and article vocabulary, plus the expressions <i>must-see</i> and <i>up to scratch</i> from "Focus on language". They return in the reading.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's road trip guide: match headings · true, false or not given · find the words",
                      "passive infinitives and gerunds (to be done, being done, to have been done)", "Rewrite in the passive · infinitive or gerund? · Use it (oral)",
                      "weak to be / being (05.2) · plan a route · role-play: a demanding guest · long turn: tourism in Brazil", "travel vocabulary · word building · writing: a travel review", "Reading"),
        """MARCH: back from the Amazon, Danny writes a five-day road trip guide, "Rio to São Paulo: the slow way", for City Steps, to offer to guests of the AVENUE PLAZA HOTEL (Mr. Duarte, Unit 01): why drive, Christ the Redeemer and the Selarón Steps in Rio, the historic center of Paraty, Ilhabela (beaches, waterfalls and famous insects), São Paulo (Paulista Avenue closed to cars on Sundays), and a final tip: leave time for surprises. Comments: Nadia (invited to test the route next month), Mr. Duarte (wants the tour offered from April), Bruno (a roadside lunch and a nap). The Linguahouse article lists many dates, heights and numbers; we kept only well-known, general descriptions of the same route and no statistics. The video tasks and the warm-up quiz were replaced.""",
        """The active form with a passive meaning (<i>The steps deserve to photograph</i>; <i>I don't like to rush</i> meaning <i>being rushed</i>); <i>to be built</i> instead of <i>to have been built</i> for the past; <i>a must-to-see</i>.""",
        "Track 05.1 Rio to São Paulo: the slow way (Danny reads his guide; comments by Nadia, Mr. Duarte and Bruno; natural and slow) · Track 05.2 Repeat: passive infinitives and gerunds"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {('<b>' + R(HEADS[i]) + '</b> ') if T else ''}{p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    hs = sorted(HEADS)
    hsl = "".join(f"<li>{h} {A(str(HEADS.index(h) + 1), 'min-width:8mm')}</li>" for h in hs)
    tf = [("Danny thinks a package tour shows you more of Brazil.", "F: a car does"), ("He suggests visiting Christ the Redeemer in the afternoon.", "F: early in the morning"),
          ("The streets in Paraty's historic center are flat and smooth.", "F: uneven stone streets"), ("Danny went to Ilhabela with Nadia.", "NG"),
          ("Paulista Avenue is closed to cars on Sundays.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    fw = [("possible to deal with (P1)", "manageable"), ("large groups of people (P2)", "crowds"),
          ("not flat or level (P3)", "uneven"), ("a boat that carries people and cars (P4)", "ferry")]
    fwl = "".join(f"<li>{d} {A(w, 'min-width:20mm')}</li>" for d, w in fw)
    b.page(f"""{sec(2, "Reading: Rio to São Paulo, the slow way", "12 min")}
<div class="box" style="margin:0 0 .5mm;font-size:7.8pt;line-height:1.3"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
<div class="box sand" style="margin:0 0 .5mm;font-size:7.7pt;line-height:1.28"><h4 style="margin-bottom:.5mm">COMMENTS</h4>{com}</div>
{audiocard(["05.1 · NATURAL", "05.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("A", "Match the headings to the paragraphs (1–6).", "2 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0;list-style-type:lower-alpha">{hsl}</ol></div><div style="flex:1.3">
{sub("B", "True, false or not given?", "3 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0">{tfl}</ol></div></div>
{sub("C", "Find the words.", "2 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0;columns:2;column-gap:5mm">{fwl}</ol>""",
    31, """<ol><li>Before reading, ask: <i>Have you been to Rio, Paraty, Ilhabela or São Paulo? What would you show a foreign visitor there?</i> A: skimming, 2 minutes only. The headings are in red in the text of the TB.</li>
<li>Then ask the student to underline the passive forms after verbs and prepositions (<i>being rushed, to be photographed, to have been frozen, to be explored, to be taken, being bitten, to be enjoyed, be planned</i>). They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.passive_infinitive_gerund)

    # Page 4 - Practice
    rw = [("I hate it when people interrupt me.", "I hate being interrupted."), ("Someone needs to clean the car before the trip.", "The car needs to be cleaned before the trip."),
          ("She expects that they will invite her.", "She expects to be invited."), ("He remembers that a local showed him the old town.", "He remembers being shown the old town."),
          ("It seems that someone has repaired the road.", "The road seems to have been repaired.")]
    rwl = "".join(f"<li>{s}<br>{R(a) if T else lines(1)}</li>" for s, a in rw)
    sc = [(["being bitten", "to be bitten"], "being bitten", "Nobody enjoys {} by insects."), (["to be picked up", "being picked up"], "to be picked up", "Our guests want {} at the hotel."),
          (["being told", "to be told"], "being told", "I can't stand {} what to do on vacation."), (["to be offered", "being offered"], "to be offered", "The new tour is going {} from April."),
          (["to be invited", "being invited"], "to be invited", "Danny was happy {} to present the tour."), (["being noticed", "to be noticed"], "being noticed", "She left the party without {}.")]
    scl = "".join(f"<li>{s.format(ch(o, a))}</li>" for o, a, s in sc)
    b.page(f"""{sec(4, "Practice: nobody likes being rushed", "10 min")}
{sub("A", "Rewrite the sentences with a passive infinitive or gerund.", "4 min")}
<ol style="line-height:1.4;font-size:8.5pt;margin:0">{rwl}</ol>
{sub("B", "Infinitive or gerund? Choose the correct passive form.", "3 min")}
<ol style="line-height:1.7;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{scl}</ol>
{talk(["Do you like being photographed? Why or why not?", "Which place in Brazil deserves to be better known?", "Have you ever been given a tour by a local? What was it like?", "What would you hate to be asked by a tourist?", "What do you hope to be remembered for?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: item 2 can also be <i>The car needs cleaning</i> (informal). Item 5: point out the perfect form for an earlier action.</li>
<li>B: check the verb or preposition before the gap (<i>enjoy, can't stand, without</i> + -ing; <i>want, be going, be happy</i> + infinitive).</li>
<li>Use it: push for full answers with the passive form in the question.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are Mrs. Carter, a guest at the Avenue Plaza Hotel, from Chicago, with your husband. You have five days and you hate being rushed. You love food and history but not beaches. "
            "You don't want to be driven more than three hours a day. You are worried about safety and about being bitten by insects. Ask for changes to the student's route and ask: Is it worth it? How long does it take? What should we avoid?")
    rows = "".join(f"<tr><td>day {i}</td><td></td><td></td></tr>" for i in range(1, 6))
    b.page(f"""{sec(5, "Speaking: plan the perfect route", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: RECOMMENDING PLACES</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>recommending</th><th>warning</th><th>reacting to a request</th></tr>
<tr><td><i>It's well worth a visit. · You can't leave without… · If I were you, I'd… · It's a must-see.</i></td><td><i>It's a bit overrated. · It can get really crowded. · Make sure you don't…</i></td><td><i>That makes sense. · In that case, how about…? · We could always skip… and…</i></td></tr></table></div>
{audiocard(["05.2"])}
{sub("A", "Listen and repeat. Notice the weak forms of to be and being.", "2 min", "05.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S052))}</p>
{sub("B", "Plan a five-day trip in your state or region for a foreign visitor. Take notes.", "5 min")}
<table style="font-size:8.2pt;margin:.5mm 0"><tr><th style="width:18mm"></th><th>place</th><th>why it's worth it</th></tr>{rows}</table>
{sub("C", "Role-play. Your teacher is a guest at the Avenue Plaza Hotel. Present your route and adapt it to the guest's needs.", "5 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Long turn (1 minute to plan, 2 minutes to talk): Is tourism good for Brazil? Think about jobs, the environment, prices and local people.", "4 min")}""",
    30, """<ol><li>B and C replace the Linguahouse video questions and pair discussion. Mrs. Carter is a teacher card only (no audio). Push for passive forms: <i>It's meant to be seen at sunset · You won't be disappointed</i>.</li>
<li>D: Linguahouse "Would you like to travel to or live in Brazil?", turned around for Brazilian students.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    gv = [("After lunch, we'll", "head over", "to the beach."), ("The new park", "stretches", "along the river for two miles."),
          ("The menu is full of local", "delights", ", from fresh fish to tropical fruit."), ("Every guest is invited to", "contribute", "an idea for the next tour."),
          ("The documentary", "examines", "how the city has changed."), ("The small hotel was", "founded", "by two sisters who loved the coast.")]
    gvl = "".join(f"<li>{a} {gap(w, 22)}{'' if z[0] in '.,' else ' '}{z}</li>" for a, w, z in gv)
    gbank = sorted(w for _, w, _ in gv)
    wb = [("attract", "attractive", "Paraty is a very ___ town."), ("history", "historic", "Walk around the ___ center."),
          ("relax", "relaxing", "A boat trip is so ___."), ("culture", "cultural", "São Paulo has a rich ___ life."),
          ("adventure", "adventurous", "Are you an ___ traveler?"), ("forget", "unforgettable", "It was an ___ trip.")]
    wbl = "".join(f"<li>({v}) {p.replace('___', gap(n, 22))}</li>" for v, n, p in wb)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Complete the sentences: " + " · ".join(gbank) + ".", "")}
<ol style="line-height:1.55;font-size:8.5pt;margin:0">{gvl}</ol></div>{img('C', 30, 22)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: DESCRIBING PLACES</h4>
<ol style="line-height:1.6;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{wbl}</ol></div>
{lean.watch_out([("I don't like to be rushing.", "I don't like being rushed.", "passive gerund: <i>being</i> + past participle."), ("The steps deserve to photograph.", "The steps deserve to be photographed.", "the steps don't take photos."), ("It's a must-to-see.", "It's a must-see.", "no <i>to</i> in this expression.")])}
{lean.writing_task(sub, "Write a review for a travel website of a place in Brazil you know well. Say what is worth seeing, what is overrated, and give practical tips.", "If you only have one day in…, make sure you…", ["a title and a star rating", "what is worth seeing and what is overrated", "two practical tips", "two passive infinitives or gerunds", "150–200 words"], "I can recommend places in Brazil, plan a route for a visitor and write a travel review.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. A comes from the Linguahouse vocabulary groups 1 and 2, in new sentences. The Linguahouse extension (texts about two Brazilian sports, with dates and names) was left out. Next class: Unit 06, Talking about the natural world.</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Danny:</b> {TITLE}. {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("05.1", "Rio to São Paulo: the slow way (natural and slow; Danny, Nadia, Mr. Duarte and Bruno)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("05.2", "Repeat: passive infinitives and gerunds")}
<p>{" · ".join(S052)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 05 - Visiting Brazil")
