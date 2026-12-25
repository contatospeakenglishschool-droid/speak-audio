# Speak! Independence B2 - Unit 29 "Colloquial English" (all English) - lean format, B2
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
setup(band="B2 · UNIT 29", audio_json="audio_b2-unit-29.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-29"]
S291 = [x.split(": ", 1) for x in _r["29.1 On the roof"].split("\n")]
S292 = [x.split(": ", 1)[1] for x in _r["29.2 Repeat: the way people talk"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 29", "Colloquial English", "Sounding natural with friends · <b>spoken grammar</b>",
                       [("YOU CAN", "follow relaxed conversation between friends and sound more natural yourself"),
                        ("LANGUAGE", "kind of · -ish · or so · and stuff · bit mad · starving"),
                        ("PRONUNCIATION", "stress and tone in short spoken sentences")])
    df = {"starving": "very hungry", "knackered": "very tired (informal, British)", "gorgeous": "very beautiful",
          "mad": "crazy, not sensible", "chill": "relax and do nothing special", "mess up": "do something badly or make a mistake",
          "hang out": "spend free time with people", "no big deal": "not important or serious"}
    words = sorted(df)
    order = [6, 0, 3, 7, 2, 5, 1, 4]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:24mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: between friends", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Do you speak differently with friends and at work?", "Where do you hang out?", "Which word do you say too much in your own language?"], "START TALKING")}</div></div>
{sub("A", "Informal words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["What do you do to chill?", "When were you last knackered?", "Is it easy to understand English speakers in films?"], "USE THE WORDS")}""",
    30, """<ol><li><i>Knackered</i> is British; an American would say <i>wiped out</i> or <i>beat</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("On the roof: true or false · what did they actually say? · infer",
                      "fronting, tails, ellipsis, vague language", "Make it spoken · make it formal · Use it (oral)",
                      "tone (29.2) · compare two pictures · role-play: catching up · discussion", "informal idioms · word building · writing: an informal email"),
        """DECEMBER, a warm night on the hostel roof. BRUNO arrives late: he has been running for two weeks and wants to run the Chicago marathon next October. DANNY offers him his mom's sofa. FERNANDA has brought cold cheese bread. This opens the thread of block 4. VtG 34 is the source topic; the dialogue is original.""",
        """translating <i>né?</i> with <i>no?</i> after everything; <i>a stuff</i> (some stuff); using slang in formal writing; dropping the subject in the wrong place (<i>Is nice</i>).""",
        "Track 29.1 On the roof (Danny, Fernanda and Bruno; natural and slow) · Track 29.2 Repeat: the way people talk"))

    # Page 2 - Listening
    tf = [("Bruno is late because of work.", "F: he was running"), ("He started running about two weeks ago.", "T"), ("The marathon is next month.", "F: next October"),
          ("Bruno ran thirty-nine kilometers this morning.", "F: three"), ("Danny thinks the plan is a good one.", "T: a bit mad, but great"), ("The cheese bread is warm.", "F: cold")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("This is a nice night.", "Nice night, this."), ("Would you like some lemonade?", "Want some lemonade?"), ("I ran three kilometers.", "Three kilometers I did."),
           ("Your friend is very funny.", "He's very funny, your friend."), ("I am very hungry.", "Starving.")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:52mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: on the roof", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">A warm evening. Bruno is late.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["29.1 · NATURAL", "29.1 · SLOW"])}
{sub("B", "Listen again. How did they actually say it?", "4 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.6">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Bruno need Danny? {A("he needs somewhere to stay in Chicago", "min-width:60mm")}</p>
{talk(["Could you run a marathon?", "What would you say to a friend with a mad plan?"])}""",
    30, """<ol><li>Play once without stopping: ask only who is there and what the news is.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.spoken_grammar)

    # Page 4 - Practice
    sp = [("This coffee is good. (fronting)", "Good coffee, this."), ("Your sister is really nice. (tail)", "She's really nice, your sister."),
          ("Have you ever been there? (ellipsis)", "Ever been there?"), ("I will arrive at about nine. (-ish)", "I'll arrive nine-ish."), ("I loved that concert. (fronting)", "That concert, I loved.")]
    spl = "".join(f"<li>{s}<br>{A(w, 'min-width:80mm')}</li>" for s, w in sp)
    fm = [("Bit tired, me.", "I am a little tired."), ("Great bloke, your boss.", "Your manager is a very nice person."), ("Coming tonight or what?", "Will you be able to join us this evening?")]
    fml = "".join(f"<li><i>{s}</i><br>{A(w, 'min-width:90mm')}</li>" for s, w in fm)
    vg = [("I've got a lot of work and", "stuff", "."), ("It takes an hour or", "so", "."), ("I'm sort", "of", "busy."), ("The shirt is kind of green", "ish", ".")]
    vgl = "".join(f"<li>{a} {gap(w, 14)}{'' if e == '.' else ' '}{e}</li>" for a, w, e in vg[:3]) + f"<li>The shirt is a green{gap('ish', 12)} color.</li>"
    b.page(f"""{sec(4, "Practice: say it like a friend", "10 min")}
{sub("A", "Make it sound spoken.", "4 min")}
<ol style="line-height:1.3;font-size:8.3pt;margin:0">{spl}</ol>
{sub("B", "Now you are writing to a manager. Make it formal.", "3 min")}
<ol style="line-height:1.3;font-size:8.3pt;margin:0">{fml}</ol>
{sub("C", "Vague language: ish · of · so · stuff.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{vgl}</ol>
{talk(["Nice day, this? Answer like a friend.", "What time do you get up, more or less?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>B: accept any polite, complete version.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are an old friend the student meets by chance. Use short spoken forms: Long time, this! Busy, are you? Ask about work, weekends and plans. Announce a mad plan of your own and let the student react.")
    b.page(f"""{sec(5, "Speaking: long time no see", "18 min")}
{audiocard(["29.2"])}
{sub("A", "Listen and repeat. Copy the tone.", "2 min", "29.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S292))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. Which is your idea of a good free morning?", "5 min")}
<div class="box sand"><h4>REACTING</h4><p style="margin:0;font-size:8.3pt"><i>No way! · Since when? · Good for you. · Bit mad, that. · Fair enough. · Tell me about it!</i></p></div>
{sub("C", "Role-play: you meet an old friend (your teacher) by chance. Catch up for five minutes.", "7 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Should language classes teach slang?", "3 min")}""",
    32, """<ol><li>C: praise natural reactions; do not expect every pattern.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("give it a go", "try something"), ("call it a day", "stop working for now"), ("take it easy", "relax and not worry"),
           ("up in the air", "not decided yet"), ("a piece of cake", "something very easy"), ("I'm beat", "I'm very tired")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:48mm')}</li>" for k in order2)
    nn = [("run (person)", "runner"), ("train (noun, activity)", "training"), ("tired (noun)", "tiredness"), ("comfort (adj.)", "comfortable"), ("friend (adj.)", "friendly"), ("relax (noun)", "relaxation")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:24mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Informal idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I have a stuff to do.", "I have some stuff to do.", "uncountable."), ("Is very nice here.", "It's very nice here. / Very nice here.", "drop both or neither."), ("I'm boring today.", "I'm bored today.", "<i>boring</i> describes others.")])}
{lean.writing_task(sub, "A friend who lives abroad asks what you have been doing. Write an informal email: give your news, one plan and an invitation.", "Hi! Sorry, been kind of busy lately…", ["friendly greeting and closing", "news in the present perfect", "two spoken features (not more)", "one question and an invitation", "150–200 words"], "I can follow relaxed conversation and sound more natural with friends.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. Next class: Review 3 (units 21–29).</p>""")

    b.extra("Audio script", f"""
{sub("29.1", "On the roof (natural and slow; Danny, Fernanda and Bruno)")}
<div style="line-height:1.22;font-size:7.9pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S291)}</div>
{sub("29.2", "Repeat: the way people talk")}
<p>{" · ".join(S292)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 29 - Colloquial English")
