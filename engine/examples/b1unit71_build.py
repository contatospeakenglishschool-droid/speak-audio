# Speak! Progress B1 - Unit 71 "Surfing the net" (all English) - lean B1 format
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
setup(band="B1 · UNIT 71", audio_json="audio_b1-unit-71.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-71"]
S711 = [l.split(": ", 1)[1] for l in _r["71.1 Danny's blog: down the rabbit hole"].split("\n")]
S712 = [x.split(": ", 1)[1] for x in _r["71.2 Repeat: internet verbs and linking"].split("\n")]

TITLE = "Down the rabbit hole"
INTRO = S711[0].replace(TITLE + ". ", "", 1)
PARAS = S711[1:]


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
    cover = cover_html(T, "LEVEL B1 · UNIT 71", "Surfing the net", "The internet · <b>stop to / stop -ing · remember · forget · try</b>",
                       [("YOU CAN", "talk about how you use the internet and explain steps on a screen"),
                        ("LANGUAGE", "bandwidth · blog · browser · internet provider · post · rabbit hole · scroll down · subscriber · stop / remember / forget / try + to or -ing"),
                        ("PRONUNCIATION", "linking: click‿on, zoom‿in, stopped‿to")])
    words = ["bandwidth", "blog", "browser", "internet provider", "post", "rabbit hole", "scroll down", "subscriber"]
    defs = {"bandwidth": "how much information can travel through your connection per second",
            "blog": "a website where someone writes about their life, ideas or hobbies",
            "browser": "the app you use to look at web pages",
            "internet provider": "the company that connects your home to the internet",
            "post": "a message, photo or article that you put online",
            "rabbit hole": "(go down a…) a long online search that takes you far from what you wanted",
            "scroll down": "move down a page on a screen",
            "subscriber": "someone who signs up to get something regularly (a blog, a channel)"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:27mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: online life", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How many hours a day are you online? What for?", "Which websites or apps do you open every day?", "What was the last thing you searched for?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["Are you happy with your internet provider? Why (not)?", "Are you a subscriber to any blogs or channels?", "When did you last go down a rabbit hole online?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes, personal and light.</li>
<li>A comes from the Linguahouse key words. We used <i>internet provider</i> (more natural in conversation than <i>ISP</i>) and added <i>rabbit hole</i> and <i>scroll down</i>, which are in the text.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: down the rabbit hole · who…? · true or false · find the words · Talk about it",
                      "stop / remember / forget / try + to or -ing (same verb, different meaning)", "Choose the correct form · complete Bruno's message · Use it (oral)",
                      "linking (71.2) · internet verbs · explaining steps on a screen (role-play: Uncle Beto) · fair internet?", "collocations from the text · watch out · writing: a rabbit-hole blog post",
                      listen_label="Reading"),
        """The Linguahouse lesson is an article about net neutrality, with key words, collocations and a video of internet verbs. We kept the key words, the collocations (in the homework), the internet verbs and the talking point, but the student reads a post from Danny's blog (also recorded as audio): Bruno's Uncle Beto is coming to São Paulo next month and wants to take Danny and Bruno to a steakhouse; Bruno asks Danny to find one (<i>Remember to check the reviews</i>); Danny searches, zooms in on a dessert and forgets to take notes, stops to look at an Amazon hammock ad and goes down a rabbit hole; the videos stop loading (twenty guests online), and Mrs. Lima says the internet provider wants more money for a faster plan; Rafa set up a website for his band; Danny finally books a table for three on the night Uncle Beto arrives. This unit opens the last B1 block, "Countdown to Christmas" (Uncle Beto's visit, Carol's Christmas trip). The Linguahouse lesson has no grammar section, so we added a new B1 point that the text uses naturally: verbs that change meaning with <i>to</i> or <i>-ing</i>.""",
        """<i>I stopped to smoke</i> (meaning <i>I don't smoke now</i> → <i>stopped smoking</i>); <i>Remember checking…</i> for a job still to do (→ <i>remember to check</i>); <i>I remember to read it</i> for a memory (→ <i>remember reading</i>). Vocabulary: <i>enter / type</i> a word in the search bar, <i>click on</i> a link, <i>surf / browse</i> the internet, not <i>navigate on the internet</i>.""",
        "Track 71.1 Danny's blog: down the rabbit hole (natural and slow; read by Danny) · Track 71.2 Repeat: internet verbs and linking"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .8mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    who = [("is coming to São Paulo next month", "Uncle Beto"), ("asked Danny to find a restaurant", "Bruno"), ("posted a photo of every dish", "a man online"),
           ("doesn't want to pay for a fast lane", "Mrs. Lima"), ("set up a website last month", "Rafa"), ("subscribed to two travel blogs", "Danny")]
    whol = "".join(f'<li>{d} {A(n, "min-width:17mm")}</li>' for d, n in who)
    tf = [("Danny's small job took three hours.", "T"), ("Danny took notes about the dessert.", "F: he forgot to"),
          ("The internet was slow because of the rain.", "F: twenty guests were online"), ("Danny remembered the name of the restaurant.", "F: he couldn't remember it"),
          ("Rafa thinks his website is a waste of time.", "F: the only way to reach listeners")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    fw = [("looked closer at a picture (P2)", "zoomed in"), ("didn't work anymore (videos) (P4)", "stopped loading"),
          ("while that was happening (P5)", "meanwhile"), ("started or created (P5)", "set up")]
    fwl = "".join(f"<li>{d} {A(w, 'min-width:20mm')}</li>" for d, w in fw)
    b.page(f"""{sec(2, "Reading: down the rabbit hole", "12 min")}
<div class="box" style="margin:0 0 .5mm;font-size:8.0pt;line-height:1.32"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
{audiocard(["71.1 · NATURAL", "71.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("A", "Read and listen. Who…?", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0">{whol}</ol></div><div style="flex:1.1">
{sub("B", "True (T) or false (F)?", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0">{tfl}</ol></div></div>
{sub("C", "Find the words.", "3 min")}
<ol style="line-height:1.4;font-size:8.2pt;margin:0;columns:2;column-gap:5mm">{fwl}</ol>""",
    30, """<ol><li>A and B replace the Linguahouse comprehension questions. Ask the student to correct the false sentences.</li>
<li>After C, ask the student to find <i>stop, remember, forget</i> and <i>try</i> in the text: <i>Remember to check, forgot to take, stopped to look, stopped loading, tried closing, tried restarting, remember reading, try setting, stop reading</i>. They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.to_or_ing_meaning)

    # Page 4 - Practice
    pc = [("I stopped", ["to buy", "buying"], "to buy", "a coffee on my way home."), ("Please stop", ["to send", "sending"], "sending", "me links!"),
          ("Remember", ["to book", "booking"], "to book", "the table tomorrow."), ("I remember", ["to see", "seeing"], "seeing", "this video years ago."),
          ("I forgot", ["to pay", "paying"], "to pay", "the internet bill."), ("Try", ["to turn", "turning"], "turning", "it off and on again."),
          ("I tried", ["to call", "calling"], "to call", "you, but you were busy."), ("I'll never forget", ["to meet", "meeting"], "meeting", "Rafa's band.")]
    cl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in pc)
    gaps = [("forget / send", "Don't forget to send"), ("stop / read", "stop reading"), ("remember / see", "I remember seeing"), ("try / use", "Try using"), ("stop / buy", "stop to buy")]
    gp = [R(g[1]) if T else f'<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:26mm">&nbsp;</span> <span style="color:#6b7377">({g[0]})</span>' for g in gaps]
    msg = (f"Hi Danny! {gp[0]} me the name of the steakhouse, OK? And please {gp[1]} dessert reviews, ha ha. "
           f"Uncle Beto loves picanha. {gp[2]} a place on Augusta Street with great reviews last year. {gp[3]} the map app, it's faster. "
           f"Oh, and we can {gp[4]} some flowers for Mrs. Lima on the way.")
    use = ["What do you always forget to do?", "What's your earliest memory of the internet? (I remember…)", "What would you like to stop doing online?",
           "Your phone is slow. What should you try doing?", "Have you ever stopped to help someone in the street?"]
    b.page(f"""{sec(4, "Practice: stop to or stop -ing?", "10 min")}
{sub("A", "Choose the correct form.", "3 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Complete Bruno's message. Use the verbs in the correct form.", "4 min")}
<div class="msg" style="max-width:none;font-size:8.6pt;line-height:1.75">{msg}</div>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. For each item ask <i>Before or after? A job or a memory? An effort or an experiment?</i></li>
<li>B: a connected message; accept <i>Remember to send</i> in gap 1. Gap 5: <i>stop to buy</i> (in order to buy).</li>
<li>Use it: 3 minutes, all oral; ask a follow-up question each time.</li></ol>""")

    # Page 5 - Speaking
    iv = ["click on", "download", "drag", "enter", "paste", "scroll down", "zoom in"]
    steps = [("Open your browser and", "enter", "the name of the restaurant in the search bar."), ("", "Scroll down", "the page to find the website."),
             ("", "Click on", "the link that says Menu."), ("", "Zoom in", "to read the prices."),
             ("", "Download", "the menu if you want to keep it."), ("Copy the address and", "paste", "it in a message to Bruno."),
             ("", "Drag", "the photo of the steak into the message.")]
    def stp(a, w, z):
        if T:
            return f"{a + ' ' if a else ''}{R(w)} {z}"
        return f'{a + " " if a else ""}<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:18mm">&nbsp;</span> {z}'
    stl = "".join(f"<li>{stp(*s)}</li>" for s in steps)
    card = ("Teacher, you are Uncle Beto (not very good with computers): your browser is in a strange language; you click on the wrong link twice; "
            "the menu is too small to read; you can't find the copy button. Ask: <i>Where's the… ? What do I do now? It isn't working!</i>")
    b.page(f"""{sec(5, "Speaking: explaining steps on a screen", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: HELPING SOMEONE ONLINE</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>giving steps</th><th>checking</th><th>when it doesn't work</th></tr>
<tr><td><i>First, open… · Then click on… · Once you've done that, … · Make sure you…</i></td><td><i>Can you see the…? · What's on your screen now? · Are you with me?</i></td><td><i>Try clicking on… · Don't forget to… · Let's start again. · Remember to save it.</i></td></tr></table></div>
{audiocard(["71.2"])}
{sub("A", "Listen and repeat. Link the words: click‿on, zoom‿in, stopped‿to.", "2 min", "71.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S712))}</p>
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("B", "Internet verbs. Complete the steps with the verbs from the box.", "4 min")}
<div class="bank">{" · ".join(iv)}</div>
<ol style="line-height:1.5;font-size:8.3pt;margin:0">{stl}</ol></div>{img('D', 30, 22)}</div>
{sub("C", "Role-play. Uncle Beto wants to see the steakhouse menu, but he isn't good with computers. Help him step by step, on the phone.", "6 min")}
{('<div class="box" style="font-size:8.2pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss. Should internet providers treat all websites the same, or is it fair to charge more for a fast lane? Do you think the internet is fair today?", "4 min")}""",
    30, """<ol><li>B comes from the Linguahouse internet verbs (video task), written as steps.</li>
<li>C: play Uncle Beto from the card. The student must use the functional language; push <i>Try clicking…, Don't forget to…</i>. Swap: the student is Beto, you help.</li>
<li>D comes from the Linguahouse talking point (net neutrality). Explain it simply: providers treat all data the same. Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now explain steps on a screen?</i>).</li></ol>""")

    # Homework
    hw = [("Rafa wants to", "set up", "a website for his band."), ("Videos", "use", "a lot of bandwidth."), ("A good website can", "reach", "thousands of listeners."),
          ("Blogs let people", "express", "their ideas and opinions."), ("Some countries", "restrict", "access to social media.")]
    hwl = "".join(f'<li>{a} {A(w, "min-width:18mm")} {z}</li>' for a, w, z in hw)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Collocations. Complete the sentences with the verbs.", "")}
<div class="bank">express · reach · restrict · set up · use</div>
<ol style="line-height:1.6;font-size:8.6pt;margin:0">{hwl}</ol></div>{img('C', 30, 22)}</div>
{sub("B", "Finish the sentences so they are true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>I'd like to stop{R(" …-ing") if T else lines(1)}</li><li>I'll never forget{R(" …-ing") if T else lines(1)}</li><li>This week I must remember{R(" to …") if T else lines(1)}</li></ol>
{lean.watch_out([("I stopped to smoke.", "I stopped smoking.", "<i>stop + -ing</i> = not continue."), ("I navigated on the internet.", "I surfed / browsed the internet.", "natural verbs for the internet."), ("Click in the link.", "Click on the link.", "<i>click on</i> a link or a button.")])}
{lean.writing_task(sub, "Write a blog post about a time you went down a rabbit hole online. What were you looking for? Where did you end up?", "Last week I opened my browser to…", ["what you wanted to do", "what you clicked on and why", "how it ended", "stop, remember, forget or try at least three times", "100–150 words"], "I can talk about how I use the internet and explain steps on a screen.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse collocations (<i>consume bandwidth</i> became <i>use bandwidth</i>, more common in conversation). Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 72, Troubleshooting (Uncle Beto has a new phone).</p>""")

    b.extra("Audio script", f"""
{sub("71.1", "Danny's blog: down the rabbit hole (natural and slow; read by Danny)")}
<p style="font-size:8.4pt">The audio is the text on page 2, read in full.</p>
{sub("71.2", "Repeat: internet verbs and linking")}
<p>{" · ".join(S712)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 71 - Surfing the net")
