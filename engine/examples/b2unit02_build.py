# Speak! Independence B2 - Unit 02 "Making friends" (all English) - lean format, B2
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
setup(band="B2 · UNIT 02", audio_json="audio_b2-unit-02.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-02"]
S022 = [x.split(": ", 1)[1] for x in _r["02.2 Repeat: relative clauses"].split("\n")]
_t = json.load(open("text.json"))
TITLE, INTRO, PARAS, COMMENTS = _t["TITLE"], _t["INTRO"], _t["PARAS"], _t["COMMENTS"]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 02", "Making friends", "Friendship in the modern world · <b>relative clauses with prepositions · whom · whose</b>",
                       [("YOU CAN", "discuss how people make and keep friends today, and describe people and things in detail"),
                        ("LANGUAGE", "bump into · come across · get along with · grow apart · keep in touch · let down · open up · reach out · self-conscious · judgmental · the friends we grew up with · on whom · whose"),
                        ("PRONUNCIATION", "stress and pausing in long noun phrases (a woman whose kitchen is never empty)")])
    df = {"bump into": "meet someone by chance", "come across": "make a particular impression (as rude, as friendly…)", "get along with": "have a good relationship with",
          "grow apart": "slowly stop being close to someone", "keep in touch": "continue to talk or write to someone", "let down": "disappoint someone who trusted you",
          "open up": "talk about your feelings; become less shy", "reach out": "contact someone to offer help or friendship"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:24mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: old friends, new friends", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How often do you meet new people? In business or social situations?", "How do you keep in touch with friends you don't see often?", "How has technology changed the way we make friends?"], "START TALKING")}</div></div>
{sub("A", "Friendship phrasal verbs. Read the definitions and write the phrasal verbs.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Have you ever grown apart from a close friend? Why?", "When did you last bump into someone you hadn't seen for years?", "Do you find it easy to open up to new people?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: the Linguahouse warm-up questions. Ask for examples and follow-up details.</li>
<li>A comes from the Linguahouse vocabulary (group 1), with two extra phrases. <i>Come across</i> here = make an impression (<i>She comes across as shy</i>), not "find by chance" (B1 Unit 79).</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Nadia's article: why is it mentioned? · true, false or not given · find the words",
                      "relative clauses with prepositions (informal / formal) · whom · whose for people and things", "Rewrite formally · join with whose · Use it (oral)",
                      "stress in noun phrases (02.2) · a profile role-play · agree or disagree · long turn: technology and friendship", "friendship words · word building · writing: an article", "Reading"),
        """The Linguahouse lesson has a listening (two strangers in London fill in each other's profiles) and an article about the challenges of making friends in the modern world (phones, a friendship app, the pandemic, money), quoting real experts. We wrote an original article instead, with no real people: NADIA (Unit 01) writes on her travel blog about making friends when you travel alone: feeling self-conscious in hostels, growing apart from old friends, trying a friendship app in Lima (where she met Lucía, a nurse), meeting people naturally in São Paulo (Mrs. Lima, "a woman whose kitchen is never empty", and Danny, "a tour guide whose podcast I had been listening to"), and her advice. Comments: Danny, Carol and Bruno. The profile listening became a 1:1 role-play (page 5). We kept the Linguahouse vocabulary groups 1 and 2 and the talking points. New B2 grammar: relative clauses with prepositions, whom and whose.""",
        """Formal prepositions in conversation (<i>the person with whom I live</i> sounds stiff when speaking) or a missing final preposition (<i>the friends we grew up</i>); <i>who his / her…</i> instead of <i>whose</i>; <i>come across</i> confused with <i>find</i>.""",
        "Track 02.1 Hey, do you want to be friends? (Nadia reads her article; comments by Danny, Carol and Bruno; natural and slow) · Track 02.2 Repeat: relative clauses"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    why = [("phones (P1)", "they make it easier to scroll than to say hello"), ("a group chat (P2)", "old friends are now just names there"),
           ("Lima (P3)", "where she tried a friendship app and met Lucía"), ("money (P5)", "it can put a strain on a new friendship")]
    whyl = "".join(f"<li>{x} {A(y, 'min-width:30mm')}</li>" for x, y in why)
    tf = [("Nadia finds the transportation the hardest part of solo travel.", "F: the evenings"), ("She thinks adults need to make an effort to find friends.", "T"),
          ("She was afraid people on the app would think she was desperate.", "T"), ("Lucía now lives in São Paulo.", "NG"),
          ("Danny was the first to say hello.", "F: Nadia was")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    fw = [("nervous about what others think of you (P1)", "self-conscious"), ("depend on (P2)", "rely on"),
          ("quick to criticize people (P5)", "judgmental"), ("pressure that causes problems (P5)", "a strain")]
    fwl = "".join(f"<li>{d} {A(w, 'min-width:20mm')}</li>" for d, w in fw)
    b.page(f"""{sec(2, "Reading: hey, do you want to be friends?", "12 min")}
<div class="box" style="margin:0 0 .5mm;font-size:7.8pt;line-height:1.3"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
<div class="box sand" style="margin:0 0 .5mm;font-size:7.7pt;line-height:1.28"><h4 style="margin-bottom:.5mm">COMMENTS</h4>{com}</div>
{audiocard(["02.1 · NATURAL", "02.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("A", "Why does Nadia mention…?", "3 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0">{whyl}</ol></div><div style="flex:1.15">
{sub("B", "True, false or not given?", "3 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0">{tfl}</ol></div></div>
{sub("C", "Find the words.", "2 min")}
<ol style="line-height:1.35;font-size:8.0pt;margin:0;columns:2;column-gap:5mm">{fwl}</ol>""",
    26, """<ol><li>Before reading, ask: <i>Is it harder to make friends as an adult? Why?</i> Let the student read silently first; the audio is optional support. B: NG = not given (the text doesn't say).</li>
<li>Then ask the student to underline the relative clauses with a preposition or <i>whose</i> (P2, P3, P4; Danny's comment). They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.relative_prepositions_whose)

    # Page 4 - Practice
    fm = [("the friends I grew up with", "the friends with whom I grew up"), ("the hostel I'm staying at", "the hostel at which I'm staying"),
          ("the colleague I work with", "the colleague with whom I work"), ("the app I told you about", "the app about which I told you")]
    fml = "".join(f"<li><i>{a}</i> → {A(c, 'min-width:46mm')}</li>" for a, c in fm)
    wh = [("That's the guide. His podcast is famous.", "That's the guide whose podcast is famous."), ("I met a woman. Her kitchen is never empty.", "I met a woman whose kitchen is never empty."),
          ("It's an app. Its purpose is to connect people.", "It's an app whose purpose is to connect people."), ("Lucía is a nurse. Nadia spent a Sunday with her.", "Lucía is a nurse (who) Nadia spent a Sunday with.")]
    whl = "".join(f"<li>{s}<br>{R(a) if T else lines(1)}</li>" for s, a in wh)
    b.page(f"""{sec(4, "Practice: a woman whose kitchen is never empty", "10 min")}
{sub("A", "Make these phrases formal, as in a written article.", "3 min")}
<ol style="line-height:1.75;font-size:8.5pt;margin:0">{fml}</ol>
{sub("B", "Join the sentences. Use whose or a preposition at the end.", "4 min")}
<ol style="line-height:1.4;font-size:8.5pt;margin:0">{whl}</ol>
{talk(["Describe a friend you grew up with.", "Who is someone you can always rely on?", "Talk about a person whose job you'd love to have.", "Describe a place in which you feel completely relaxed.", "Who is someone you've lost touch with?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Point out that the informal versions are what we normally say.</li>
<li>B: in item 4, the formal version is also correct (<i>with whom Nadia spent a Sunday</i>). For item 3, remind the student that <i>whose</i> works for things.</li>
<li>Use it: accept informal answers (preposition at the end); push for <i>whose</i> in item 3.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are Mark, a new guest at the hostel. Nationality: Canadian, but born in Lisbon (your parents are Portuguese). Job: video game designer, working remotely. Visit: three weeks, to improve your Portuguese. "
            "Opinion of São Paulo: huge and noisy, but the food is amazing. Hobbies: rock climbing, photography. Future plans: to cycle across Chile next year. Ask the student the same questions back.")
    prof = ["nationality", "place of birth", "job", "purpose and length of visit", "opinion of the city", "hobbies and interests", "future plans"]
    profl = "".join(f"<tr><td>{p}</td><td>{'' if not T else ''}</td></tr>" for p in prof)
    st = ["It's harder to make friends as an adult than as a child.", "You can't be close friends with someone who earns much more than you.", "Young people today prefer messages to real conversations.", "It's OK to use an app to find friends."]
    b.page(f"""{sec(5, "Speaking: getting to know you", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: KEEPING A CONVERSATION GOING</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>follow-up questions</th><th>showing interest</th><th>finding common ground</th></tr>
<tr><td><i>What made you…? · How did you get into…? · What's that like?</i></td><td><i>Really? That sounds… · No way! · I had no idea.</i></td><td><i>Me too! · Funny, I've always wanted to… · We should… sometime.</i></td></tr></table></div>
{audiocard(["02.2"])}
{sub("A", "Listen and repeat. Notice the stress and the short pause in long noun phrases.", "2 min", "02.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S022))}</p>
{sub("B", "Role-play. Your teacher is Mark, a new guest at the hostel. Ask questions and complete his profile. Use follow-up questions.", "6 min")}
<table style="font-size:8.2pt;margin:.5mm 0"><tr><th style="width:42mm">Mark</th><th></th></tr>{profl}</table>
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("C", "Agree or disagree? Give reasons and examples.", "5 min")}
<ol style="line-height:1.4;font-size:8.4pt;margin:0">{"".join(f"<li>{s}</li>" for s in st)}</ol>
{sub("D", "Long turn (1 minute to plan, 2 minutes to talk): Has technology made it easier or harder to make and keep friends?", "3 min")}""",
    28, """<ol><li>B replaces the Linguahouse listening (two strangers fill in profiles) and the "language review – questions" role-play. Then change roles: the student is a new guest.</li>
<li>C uses the Linguahouse vocabulary statements and talking points. Push for <i>I see your point, but…</i> and examples.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    gv = [("Many people are too", "self-conscious", "about how they look."), ("Problems with your partner's family can put a", "strain", "on a relationship."),
          ("Get to know someone before you judge them. Don't be so", "judgmental", "."), ("Some new students are", "desperate", "to fit in."),
          ("People who are very", "reliant", "on others are often disappointed."), ("Being alone all day made his loneliness", "worse", ".")]
    gvl = "".join(f"<li>{a} {gap(w, 24)}{' ' if not z.startswith('.') else ''}{z}</li>" for a, w, z in gv)
    gbank = sorted(w for _, w, _ in gv)
    wb = [("rely", "reliable", "A ___ friend always keeps promises."), ("judge", "judgmental", "Try not to be ___ about new people."),
          ("friend", "friendship", "Their ___ started at the hostel."), ("depend", "independent", "Solo travel makes you more ___."),
          ("lonely", "loneliness", "___ is common in big cities."), ("trust", "trustworthy", "Is he ___? Can I tell him a secret?")]
    wbl = "".join(f"<li>({v}) {p.replace('___', gap(n, 22))}</li>" for v, n, p in wb)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Complete the sentences: " + " · ".join(gbank) + ". Do you agree with them?", "")}
<ol style="line-height:1.55;font-size:8.5pt;margin:0">{gvl}</ol></div>{img('C', 30, 22)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: ADJECTIVES AND NOUNS</h4>
<ol style="line-height:1.6;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{wbl}</ol></div>
{lean.watch_out([("the friends we grew up", "the friends we grew up with", "don't forget the preposition."), ("a guide who his podcast is famous", "a guide whose podcast is famous", "<i>whose</i> = possession."), ("She came across a nice person. (= seemed)", "She came across as a nice person.", "<i>come across as</i> + impression.")])}
{lean.writing_task(sub, "Write an article for a website: “Making friends as an adult: harder than we think?” Describe the problem, give examples and offer three pieces of advice.", "We all remember how easy it was to make friends at school. So why…", ["a title and an engaging first sentence", "examples from your life", "three pieces of advice", "two relative clauses with a preposition or whose", "150–200 words"], "I can discuss how people make and keep friends today, and describe people and things in detail.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. A comes from the Linguahouse vocabulary group 2 (<i>exacerbate</i> was replaced by <i>make worse</i>). Read the article at home and choose two mistakes to discuss in class. Next class: Unit 03, A changing world.</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Nadia:</b> {TITLE} {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("02.1", "Hey, do you want to be friends? (natural and slow; Nadia, Danny, Carol and Bruno)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("02.2", "Repeat: relative clauses")}
<p>{" · ".join(S022)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 02 - Making friends")
