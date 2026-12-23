# Speak! Independence B2 - Unit 09 "Photography" (all English) - lean format, B2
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
setup(band="B2 · UNIT 09", audio_json="audio_b2-unit-09.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-09"]
S092 = [x.split(": ", 1)[1] for x in _r["09.2 Repeat: participle clauses and word stress"].split("\n")]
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
    cover = cover_html(T, "LEVEL B2 · UNIT 09", "Photography", "Pictures, memories and taking your time · <b>perfect participle clauses</b>",
                       [("YOU CAN", "talk about photos and photography, compare two pictures, and link actions with Having done…"),
                        ("LANGUAGE", "portrait · landscape · close-up · candid shot · action shot · aerial view · still life · selfie · focus · zoom in · crop"),
                        ("PRONUNCIATION", "PHOtograph · phoTOgrapher · photoGRAPHic")])
    df = {"action shot": "a picture of something moving fast, like a goal", "aerial view": "a picture taken from high above",
          "candid shot": "a picture of people who are not posing", "close-up": "a picture taken very near the subject",
          "landscape": "a picture of the countryside or scenery", "portrait": "a picture of a person, usually the face",
          "selfie": "a picture you take of yourself", "still life": "a picture of objects, like fruit or flowers in a vase"}
    words = sorted(df)
    order = [5, 2, 7, 0, 4, 6, 1, 3]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: what's on your phone?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How many photos are there on your phone? How often do you look at them?", "What was the last picture you took? Why did you take it?", "Do you enjoy having your photo taken? Why or why not?"], "START TALKING")}</div></div>
{sub("A", "Kinds of pictures. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which kind of picture do you take most often?", "Which is the most difficult to take well? Why?", "Describe your favorite photo without showing it."], "USE THE WORDS")}""",
    30, """<ol><li>A: elicit examples from the student's own phone. Note: in English we <i>take</i> a photo, never <i>make</i> or <i>pull</i> one.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Nadia's article: paragraph headings · true, false or not given · find the words",
                      "perfect participle clauses: Having / Having been / Not having + past participle", "Join sentences · photo verbs · Use it (oral)",
                      "stress in photo words (09.2) · compare two photos · choose a cover picture · debate: phones at concerts", "photography idioms · word building · writing: a formal email", "Reading"),
        """MAY. NADIA writes in Slow Paulista about a photo walk in the old center: one roll of film, 24 pictures, three hours. DANNY, back from the Amazon with almost 2,000 photos, is confident. The guide, SEU ANTÔNIO, a retired newspaper photographer of 73 (one-off, no voice), makes them look for half an hour before taking anything. Nadia asks a flower seller, DONA CÉLIA, about herself before taking her portrait; it is slightly out of focus and her favorite. Danny opens his camera and ruins most of the film: only a pigeon, his shoe and an old man's hands survive. Comments by Danny, Bruno and Rita (who fully supports the 24-picture rule). VtG 27 is vocabulary only; we wrote an original article and added the B2 grammar point.""",
        """<i>Having took</i>; <i>after to have…</i>; dangling participles; <i>make / pull a photo</i> (say <i>take</i>); <i>photograph</i> used for the person (that is a <i>photographer</i>).""",
        "Track 09.1 Twenty-four chances (Nadia reads her article; comments by Danny, Bruno and Rita; natural and slow) · Track 09.2 Repeat: participle clauses and word stress"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .7mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    com = "".join(f"<p style='margin:0 0 .4mm'><b style='color:#176074'>{s}</b> {t}</p>" for s, t in COMMENTS)
    heads = [("The rules of the day", 1), ("Waiting before shooting", 2), ("Fewer pictures, more thinking", 3), ("Talk first, then shoot", 4), ("An expensive mistake", 5), ("What stays with me", 6)]
    hl = " · ".join(h for h in sorted(h for h, _ in heads))
    ans = " &nbsp; ".join(f"<b style='white-space:nowrap'>{n}</b> {gap(h, 20)}" for h, n in heads)
    tf = [("Nadia's camera had been used recently.", "F: not since 2004"), ("Seu Antônio once worked for a newspaper.", "T"),
          ("Dona Célia has three grandchildren.", "NG"), ("Danny meant to photograph the old man's hands.", "F: Nadia says he didn't"),
          ("Nadia is going to stop using her phone camera.", "F: she isn't going to give it up")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Reading: twenty-four chances", "12 min")}
{audiocard(["09.1 · NATURAL", "09.1 · SLOW"])}
<h4 style="margin:.6mm 0;color:#176074">{TITLE} <span class="small">· {INTRO}</span></h4>
<div style="font-size:8.0pt;line-height:1.3">{text}</div>
<div class="box" style="margin:.6mm 0;font-size:7.8pt;line-height:1.25">{com}</div>
{sub("A", "Choose a heading for each paragraph: " + hl + ".", "3 min")}
<p style="margin:0;font-size:8.2pt;line-height:1.7">{ans}</p>
{sub("B", "True (T), false (F) or not given (NG)?", "3 min")}
<ol style="margin:0;font-size:8.1pt;line-height:1.35">{tfl}</ol>""",
    30, """<ol><li>Let the student read while listening to the natural version; use the slow one only for difficult paragraphs.</li>
<li>Extra question: <i>Why does Nadia think Danny's hands picture wasn't intentional?</i> Ask for the writer's attitude to phones (balanced, not against them).</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.perfect_participle_clauses)

    # Page 4 - Practice
    ex = [("I finished the course. Then I bought a better camera.", "Having finished the course, I bought a better camera."),
          ("She had lived in Rio for years, so she knew where to go.", "Having lived in Rio for years, she knew where to go."),
          ("We didn't charge the battery, so we missed the sunset.", "Not having charged the battery, we missed the sunset."),
          ("He was warned about pickpockets, so he hid his camera.", "Having been warned about pickpockets, he hid his camera."),
          ("They had never seen snow, so they took hundreds of pictures.", "Never having seen snow, they took hundreds of pictures."),
          ("I was invited to the exhibition, so I had to go.", "Having been invited to the exhibition, I had to go.")]
    exl = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in ex)
    pv = [("zoom in", "make something far away look bigger"), ("crop", "cut off the edges of a picture"), ("focus", "make the image sharp and clear"),
          ("pose", "stand or sit in a position for a picture"), ("edit", "change a picture to improve it"), ("capture", "record a moment or a feeling")]
    order3 = [4, 0, 3, 5, 1, 2]
    pvl = "".join(f"<li>{pv[k][1]} {A(pv[k][0], 'min-width:18mm')}</li>" for k in order3)
    b.page(f"""{sec(4, "Practice: having looked, I shot", "10 min")}
{sub("A", "Join the sentences with Having…, Having been… or Not having…", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Photo verbs: " + " · ".join(sorted(p for p, _ in pv)) + ".", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{pvl}</ol>
{talk(["Having lived where you live, what would you tell a visitor to photograph?", "Finish this: Having finished work yesterday, I…", "Do you edit your photos? Is a heavily edited photo still true?", "Finish this: Not having … , I once missed …"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: item 5 can also be <i>Not having seen snow before…</i>. Check the subject is the same in both parts.</li></ol>""")

    # Page 5 - Speaking
    b.page(f"""{sec(5, "Speaking: looking at pictures", "18 min")}
{audiocard(["09.2"])}
{sub("A", "Listen and repeat. Where is the stress in photograph, photographer, photographic?", "2 min", "09.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S092))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 38)}{img('E', 62, 38)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two pictures. What is each person trying to capture? Which one would you keep, and why?", "5 min")}
<div class="box sand"><h4>COMPARING AND GUESSING</h4><p style="margin:0;font-size:8.3pt"><i>Both pictures show… · Whereas the first one is…, the second one… · It looks as if they… · They must have just… · Having looked at both, I'd choose…</i></p></div>
{sub("C", "Decide together. City Steps needs one picture for the cover of its new brochure: a close-up of street food, an aerial view of the city, tourists taking a selfie, or a candid shot of a guide laughing. Discuss all four and agree on one.", "5 min")}
{sub("D", "Debate: Phones should not be allowed at concerts and museums. You agree; your teacher disagrees. Then change sides.", "4 min")}""",
    32, """<ol><li>B: push for speculation (<i>must have, might be, looks as if</i>) rather than simple description.</li>
<li>C: disagree politely with the student's first choice so there is something to negotiate.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("picture-perfect", "looking exactly right, without any problem"), ("the big picture", "the whole situation, not only the details"),
           ("out of focus", "not clear or sharp"), ("in the frame", "inside the area of the picture"),
           ("a photo finish", "a race so close that you need a picture to know who won"), ("put someone in the picture", "give someone the information they need")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:34mm')}</li>" for k in order2)
    nn = [("a person who takes pictures", "photographer"), ("the art of taking pictures", "photography"), ("looks good in pictures (adj.)", "photogenic"),
          ("a ___ memory (adj.)", "photographic"), ("a single picture", "photograph"), ("to copy on a machine (verb)", "photocopy")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:22mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Picture idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 32, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: THE PHOTO FAMILY</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I made a lot of photos.", "I took a lot of photos.", "we <i>take</i> photos."), ("My cousin is a photograph.", "My cousin is a photographer.", "a <i>photograph</i> is the picture."), ("Having took it, I left.", "Having taken it, I left.", "use the past participle.")])}
{lean.writing_task(sub, "A city gallery is organizing an exhibition called “Ordinary moments”. Write a formal email to the organizer: introduce yourself, describe one photo you would like to send (real or imagined), explain how you took it and ask two questions about the exhibition.", "Dear Sir or Madam, I am writing in response to…", ["a formal opening and closing", "a clear description of the photo", "at least one Having… clause", "two polite questions (<i>Could you tell me…?</i>)", "150–200 words"], "I can talk about photos and photography, compare two pictures, and link actions with Having done…", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the email, check the formal register (no contractions) and that each <i>Having…</i> clause has the right subject. Next class: Review 1 (Units 01–09).</p>""")

    def scr():
        out = f"<p style='margin:.4mm 0'><b>Nadia:</b> {TITLE}. {INTRO}.</p>"
        out += "".join(f"<p style='margin:.4mm 0'>{p}</p>" for p in PARAS)
        return out + "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in COMMENTS)
    b.extra("Audio script", f"""
{sub("09.1", "Twenty-four chances (natural and slow; Nadia reads her article; comments by Danny, Bruno and Rita)")}
<div style="line-height:1.25;font-size:8.1pt">{scr()}</div>
{sub("09.2", "Repeat: participle clauses and word stress")}
<p>{" · ".join(S092)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 09 - Photography")
