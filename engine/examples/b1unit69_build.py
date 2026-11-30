# Speak! Progress B1 - Unit 69 "The selfie revolution" (all English) - lean B1 format
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"),
           os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
import grammar_ref
_se.SERIES = "Progress"
import lean
from lean import talk
setup(band="B1 · UNIT 69", audio_json="audio_b1-unit-69.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-69"]
S691 = [l.split(": ", 1)[1] for l in _r["69.1 Danny's blog: vain trend or new language?"].split("\n")]
S692 = [x.split(": ", 1)[1] for x in _r["69.2 Repeat: it's hard to, it's nice of you"].split("\n")]

TITLE = "Selfies: vain trend or new language?"
INTRO = S691[0].replace(TITLE + " ", "", 1)
PARAS = S691[1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def lines(n):
        return '<div class="wline"></div>' * n

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B1 · UNIT 69", "The selfie revolution", "Selfies and photos · <b>It's hard to… · It's nice of you to… · I find it…</b>",
                       [("YOU CAN", "give your opinion about selfies, photos and modern trends"),
                        ("LANGUAGE", "airbrush · bother · draw attention · make a fuss · out of fashion · share · vain · viral · it's + adjective + to"),
                        ("PRONUNCIATION", "weak <i>to</i> and <i>of</i>: It's nice of you to…")])
    words = ["airbrush", "bother", "draw attention", "make a fuss", "out of fashion", "share", "vain", "viral"]
    defs = {"airbrush": "improve a photo with special software", "bother": "take the time or trouble to do something",
            "draw attention": "make people look at or notice something", "make a fuss": "show a lot of excitement or interest (maybe too much)",
            "out of fashion": "not popular anymore", "share": "let other people see a photo or a post online",
            "vain": "too proud of how you look", "viral": "(go…) become extremely popular online very fast"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:24mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: say cheese!", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Do you take selfies? When and where?", "How many photos are on your phone right now? Do you ever delete them?", "Who takes the most selfies in your family?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["Do you know anyone who is a bit vain?", "What do people make a fuss about online?", "Which things in your closet are out of fashion now?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. Keep it light and personal; the student doesn't have to show any photos.</li>
<li>A comes from the Linguahouse key words; we replaced <i>terminally (ill)</i> with <i>bother</i>, which is in the text.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: selfies, vain trend or new language? · who…? · true or false · find the words · Talk about it",
                      "introductory it: it's + adjective + to, for + person, of + person, find it + adjective + to, it's (not) worth + -ing", "Choose the correct words · rewrite with it · Use it (oral)",
                      "weak to / of (69.2) · giving opinions on trends · is it OK to…? · long turn: a photo on your phone", "complete with the key words · watch out · writing: an opinion post about selfies",
                      listen_label="Reading"),
        """The Linguahouse lesson is a newspaper article about selfies with real news events, a real person's quotes and a claim about the "first selfie". We did not use it, because we cannot check those facts. Instead, the student reads a post from Danny's blog (also recorded as audio) about the people around him: Bruno shares a selfie after every run (with Pipoca); Mrs. Lima took her first selfie last month (eight photos of her forehead; her grandchild sent twenty hearts); Carol airbrushes every photo, and Ana thinks it's silly; Grandma Lourdes has only five or six photos from when she was young, all in her best dress; Rafa's band video was watched by two thousand people in one day; Danny thinks selfies are both a vain trend and a convenient new language, and sends selfies to his mom. We kept the Linguahouse key words, the comprehension tasks, the find-the-words and the talking points. The Linguahouse grammar (present perfect simple vs continuous) was already covered in B1 Unit 07, so we added a new B1 grammar point that the text uses naturally: introductory it.""",
        """<i>Is difficult to…</i> (→ <i>It's difficult to…</i>); <i>It's nice for you to…</i> (→ <i>of you</i>); <i>I find strange to…</i> (→ <i>I find it strange to…</i>); <i>It's not worth to post</i> (→ <i>posting</i>). Vocabulary: <i>take a photo</i>, not <i>make / get a photo</i>.""",
        "Track 69.1 Danny's blog: selfies (natural and slow; read by Danny) · Track 69.2 Repeat: it's hard to, it's nice of you"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .8mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    who = [("airbrushes every photo", "Carol"), ("took her first selfie last month", "Mrs. Lima"), ("shares a photo after every run", "Bruno"),
           ("has very few photos from her youth", "Lourdes"), ("didn't use to bother with selfies", "Rafa"), ("sends selfies to his mom", "Danny")]
    whol = "".join(f'<li>{d} {A(n, "min-width:15mm")}</li>' for d, n in who)
    tf = [("Danny thinks selfies are only a vain trend.", "F: both"), ("Mrs. Lima thinks her selfie is beautiful.", "F: \"It isn't.\""),
          ("Ana agrees with Carol about airbrushing.", "F: she thinks it's silly"), ("For Lourdes, a photo was a special event.", "T"),
          ("Two thousand people watched Rafa's video.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    fw = [("the part of your face above your eyes (P2)", "forehead"), ("took the trouble (P5)", "bothered"), ("easy and practical (P6)", "convenient"), ("the person who receives a message (P6)", "recipient")]
    fwl = "".join(f"<li>{d} {A(w, 'min-width:18mm')}</li>" for d, w in fw)
    b.page(f"""{sec(2, "Reading: vain trend or new language?", "12 min")}
<div class="box" style="margin:0 0 .5mm;font-size:8.1pt;line-height:1.33"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
{audiocard(["69.1 · NATURAL", "69.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("A", "Read and listen. Who…?", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0">{whol}</ol></div><div style="flex:1.1">
{sub("B", "True (T) or false (F)?", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0">{tfl}</ol></div></div>
{sub("C", "Find the words.", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0;columns:2;column-gap:5mm">{fwl}</ol>""",
    30, """<ol><li>A and B come from the Linguahouse "find the information" and "checking understanding" tasks. Ask the student to correct the false sentences.</li>
<li>After C, ask the student to find the sentences that start with <i>it</i>: <i>He finds it important to…, it's hard not to like…, It's nice of him to say…, It's not worth posting…, it's silly of her, It's easier for me to…</i>. They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.it_adjective_to)

    # Page 4 - Practice
    pc = [("", ["Is", "It's"], "It's", "hard to take a good selfie."), ("It's easier", ["for", "of"], "for", "young people to share photos."),
          ("It was kind", ["for", "of"], "of", "you to send me the photo."), ("I find", ["it", "this"], "it", "strange to take selfies in museums."),
          ("It's not worth", ["airbrushing", "to airbrush"], "airbrushing", "every photo."), ("It was silly", ["for", "of"], "of", "him to post that."),
          ("Is it OK", ["to take", "taking"], "to take", "selfies in a restaurant?"), ("It's important", ["for", "of"], "for", "me to keep my photos private.")]
    cl = "".join(f"<li>{a + ' ' if a else ''}{ch(o, r)} {z}</li>" for a, o, r, z in pc)
    rw = [("Taking good photos at night is difficult.", "It's difficult to take good photos at night."), ("You were generous to share your photos.", "It was generous of you to share your photos."),
          ("Learning a new app is hard for me. (find)", "I find it hard to learn a new app.")]
    rwl = "".join(f'<li><i>{d}</i><br>{R(i) if T else lines(1)}</li>' for d, i in rw)
    use = ["What do you find hard to photograph?", "Is it OK to take photos of strangers?", "Is it worth paying for extra phone storage?",
           "What's something nice someone did for you recently? (It was nice of… to…)", "What's easy for you to do in English now? What's still hard?"]
    b.page(f"""{sec(4, "Practice: it's hard to, it's nice of you", "10 min")}
{sub("A", "Choose the correct words.", "3 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Rewrite the sentences. Start with It or I find it.", "4 min")}
<ol style="line-height:1.45;font-size:8.7pt;margin:0">{rwl}</ol>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Items 3 and 6: <i>of</i> + person with adjectives about behavior (<i>kind, silly</i>); items 2 and 8: <i>for</i> + person with adjectives about the action (<i>easy, important</i>).</li>
<li>B: accept <i>It's hard for me to learn a new app</i> in item 3, but ask for <i>find it</i>.</li>
<li>Use it: 3 minutes, all oral.</li></ol>""")

    # Page 5 - Speaking
    sits = ["taking selfies in a museum", "airbrushing a photo for a job profile", "posting a photo of a friend without asking", "sharing a photo of every meal",
            "checking your phone during dinner", "deleting a photo because you look tired"]
    sl = "".join(f"<tr><td>{s}</td><td style='width:16mm'></td><td style='width:16mm'></td><td style='width:20mm'></td></tr>" for s in sits)
    b.page(f"""{sec(5, "Speaking: is it OK to…?", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: OPINIONS ON TRENDS</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>giving an opinion</th><th>being fair</th><th>agreeing / disagreeing</th></tr>
<tr><td><i>I find it a bit strange to… · It's (not) OK to… · To be honest, I think it's silly / vain / harmless.</i></td><td><i>I can see why people…, but… · It depends on… · It's fine as long as…</i></td><td><i>I couldn't agree more. · I see your point, but… · I'm not so sure about that.</i></td></tr></table></div>
{audiocard(["69.2"])}
{sub("A", "Listen and repeat. Make to and of short and weak: It's nice of you to…", "2 min", "69.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S692))}</p>
{sub("B", "Is it OK to…? Tick, then explain your opinion to your teacher. Does your teacher agree?", "8 min")}
<table style="font-size:8.4pt;margin:.5mm 0"><tr><th></th><th>OK</th><th>not OK</th><th>it depends</th></tr>{sl}</table>
{sub("C", "Discuss. Do people in Brazil talk about selfies? Are people too vain nowadays? Which other modern trends do you find strange?", "3 min")}
{sub("D", "Long turn. Choose a photo on your phone that you like. Describe it: where, when, who, and why you like it.", "3 min")}""",
    30, """<ol><li>B: push the target language (<i>I find it rude to…, It's OK to… as long as…</i>). Disagree with some answers so the student has to defend an opinion.</li>
<li>C comes from the Linguahouse talking points. D: the student only describes the photo; they don't need to show it. Last 3 minutes: wrap-up (two corrections, and ask <i>Can you now give your opinion about selfies and modern trends?</i>).</li></ol>""")

    # Homework
    hw = [("Rafa didn't", "bother", "to reply to my message."), ("Paying with your phone is very", "convenient", "."), ("The", "recipient", "of the email never read it."),
          ("Those big sunglasses went", "out of fashion", "years ago."), ("Her video about cheese bread went", "viral", ".")]
    hwl = "".join(f'<li>{a} {A(w, "min-width:22mm")}{"" if z == "." else " "}{z}</li>' for a, w, z in hw)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Complete the sentences with words from the unit.", "")}
<div class="bank">bother · convenient · out of fashion · recipient · viral</div>
<ol style="line-height:1.6;font-size:8.6pt;margin:0">{hwl}</ol></div>{img('C', 30, 22)}</div>
{sub("B", "Finish the sentences so they are true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>I find it hard to{R(" …") if T else lines(1)}</li><li>It's not worth{R(" …-ing") if T else lines(1)}</li><li>It was really nice of{R(" … to …") if T else lines(1)}</li></ol>
{lean.watch_out([("Is difficult to take a good photo.", "It's difficult to take a good photo.", "English always needs a subject."), ("It's nice for you to help.", "It's nice of you to help.", "behavior adjectives + <i>of</i>."), ("Can you make a photo of us?", "Can you take a photo of us?", "<i>take</i> a photo.")])}
{lean.writing_task(sub, "Write a post for Danny's blog: selfies, vain trend or new language? Give your opinion and examples from people you know.", "To be honest, I find it a bit strange to…", ["your opinion", "two or three examples (real or invented people)", "the other side of the argument", "it's + adjective + to at least three times", "100–150 words"], "I can give my opinion about selfies, photos and modern trends.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse find-the-words sentences, rewritten. Read the writing at home and choose two mistakes to discuss in class. Next class is Review 7 (Units 61–69).</p>""")

    b.extra("Audio script", f"""
{sub("69.1", "Danny's blog: selfies, vain trend or new language? (natural and slow; read by Danny)")}
<p style="font-size:8.4pt">The audio is the text on page 2, read in full.</p>
{sub("69.2", "Repeat: it's hard to, it's nice of you")}
<p>{" · ".join(S692)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 69 - The selfie revolution")
