# Speak! Progress B1 - Unit 66 "Calling and texting - part 1" (all English) - lean B1 format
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
setup(band="B1 · UNIT 66", audio_json="audio_b1-unit-66.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-66"]
S661 = [l.split(": ", 1) for l in _r["66.1 Two phone calls"].split("\n")]
S662 = [x.split(": ", 1)[1] for x in _r["66.2 Repeat: so and not"].split("\n")]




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
    cover = cover_html(T, "LEVEL B1 · UNIT 66", "Calling and texting – part 1", "Phone calls and text messages · <b>Who's this? · You're breaking up · I think so</b>",
                       [("YOU CAN", "make and answer informal phone calls, deal with a bad connection and write short text messages"),
                        ("LANGUAGE", "charger · SIM card · voicemail · give someone a ring · call back · break up · I think so / I hope not"),
                        ("PRONUNCIATION", "intonation of short answers: I think so ↘ / I think so ↗")])
    words = ["a charger", "cracked", "earphones", "a network", "a signal", "a SIM card", "tap", "voicemail"]
    defs = {"a charger": "the cable and plug you use to give your phone battery power", "cracked": "broken, with thin lines on the surface (a screen)",
            "earphones": "small speakers you put in your ears, so your hands are free", "a network": "the phone company's system that connects calls and data",
            "a signal": "the strength of the connection your phone receives", "a SIM card": "the small chip that connects your phone to your number",
            "tap": "touch the screen quickly with your finger", "voicemail": "messages that people leave when you don't answer"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:24mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: you and your phone", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Look at the photo. What's wrong with this phone? Has it ever happened to you?", "When did you last send a text, make a video call or check your voicemail?", "Have you ever spoken on the phone in English? How did it feel?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["Where do you usually have a bad signal?", "Do you listen to your voicemail, or do you just call back?", "What do you do when your phone screen is cracked?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. Ask how confident the student feels on the phone in English: it's often harder than speaking face to face, because you can't see the other person.</li>
<li>A comes from the Linguahouse warm-up pictures. British English: <i>mobile (phone)</i>; American English: <i>cellphone</i> or just <i>phone</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("two phone calls: Bruno and Danny make plans; Paula calls Danny with a bad connection · do they know each other well? · complete the phrases · Talk about it",
                      "so and not in short answers: I think so / I don't think so, I hope so / I hope not, I'm afraid so / not, I guess so; if so / if not", "Choose the correct words · texting abbreviations · Use it (oral)",
                      "intonation of short answers (66.2) · phone language by function · two role-play calls · long turn: a phone call in English", "Bruno's text message · watch out · writing: a voicemail and a text"),
        """The Linguahouse lesson has two short phone calls between people we don't know, phone vocabulary, a phrase-function matching task, two role-plays and texting abbreviations. We rewrote the calls with our characters. Call 1: Bruno gives Danny a ring to watch the game (the final) at the bar near the hostel tonight; Danny thinks he's free after his last class at six; Bruno is afraid it'll be busy, so he'll go early, grab a table and text the details. Call 2: Paula, a student from Danny's Thursday conversation group (new, one-off, Studio-O), calls about visiting Chicago; Danny didn't recognize the number; the call breaks up, and Paula will call back in the afternoon (Danny teaches until six). We kept the Linguahouse phrases, the role-plays and the abbreviations, and added a new B1 grammar point that the calls use naturally: so and not in short answers.""",
        """<i>I think yes</i> (→ <i>I think so</i>); <i>I hope no</i> (→ <i>I hope not</i>); <i>I'm afraid no</i> (→ <i>I'm afraid not</i>); <i>I hope.</i> alone (→ <i>I hope so</i>). Phone language: <i>Who is speaking?</i> to a friend (→ <i>Who's this?</i>); <i>I'll return you later</i> (→ <i>I'll call you back</i>).""",
        "Track 66.1 Two phone calls (natural and slow; Danny, Bruno and Paula) · Track 66.2 Repeat: so and not"))

    # Page 2 - Listening
    gaps = [("Danny", "Hey Bruno, how's it", "going", "?"), ("Bruno", "I'm just giving you a", "ring", "to see if you want to watch the game."),
            ("Bruno", "I'll get there early, grab a table and", "text", "you the details."), ("Bruno", "Bye for", "now", "!"),
            ("Danny", "Hello? Who's", "this", "?"), ("Paula", "Hi Danny.", "It's", "Paula, from your Thursday conversation group."),
            ("Danny", "I didn't", "recognize", "the number. What can I do for you?"), ("Paula", "Is this a good", "time", "?"),
            ("Danny", "I can't hear you very well. You're", "breaking up", "."), ("Paula", "I'm going to have to call you", "back", "this afternoon.")]
    gl = "".join(f'<li><b>{n}:</b> {a} {A(w, "min-width:16mm")}{"" if z[0] in "?!." else " "}{z}</li>' for n, a, w, z in gaps)
    b.page(f"""{sec(2, "Listening: two phone calls", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Danny gets two phone calls on the same day: one from Bruno, and one from Paula, a student in his Thursday conversation group.</p>
{sub("A", "Listen. Do the people in each call know each other well? How do you know?", "3 min")}
<p style="margin:0;font-size:8.6pt;line-height:1.6">Call 1 {A("yes: no introduction, very relaxed", "min-width:44mm")}<br>Call 2 {A("not very well: Paula says who she is and why she's calling", "min-width:44mm")}</p></div>{img('B', 38, 26)}</div>
{audiocard(["66.1 · NATURAL", "66.1 · SLOW"])}
{sub("B", "Listen again. Complete the phrases.", "5 min")}
<ol style="line-height:1.5;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{gl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Paula have to call back? {A("the connection is bad: there's a problem with the network", "min-width:30mm")}</p>
{talk(["Which call is more like the calls you make? Why?", "What do you do when a call keeps breaking up?", "Do you answer calls from numbers you don't recognize?"])}""",
    35, """<ol><li>A: play the natural version; play the slow one if needed. The pauses in Paula's question imitate a bad connection.</li>
<li>Then ask the student to find the short answers with <i>so</i> and <i>not</i>: <i>I think so</i> (twice), <i>I'm afraid so</i>, <i>I'm afraid not</i>. They come back on page 3. Read the calls aloud together, copying the intonation.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.so_not_substitution)

    # Page 4 - Practice
    pc = [("\"Is Rafa coming?\" \"I", ["hope it", "hope so"], "hope so", ".\""), ("\"Will it rain?\" \"I", ["hope not", "don't hope so"], "hope not", ".\""),
          ("\"Is the bar open on Mondays?\" \"I", ["think not", "don't think so"], "don't think so", ".\""), ("\"Did we miss the start?\" \"I'm", ["afraid so", "afraid yes"], "afraid so", ".\""),
          ("\"Can you hear me now?\" \"I'm", ["afraid no", "afraid not"], "afraid not", ".\""), ("\"Is Danny free tonight?\" \"I", ["guess so", "guess yes"], "guess so", ".\""),
          ("Is the table booked?", ["If not", "If no"], "If not", ", I'll call the bar."), ("\"Are you coming?\" \"I", ["suppose it", "suppose so"], "suppose so", ".\"")]
    cl = "".join(f"<li>{a} {ch(o, r)}{z}</li>" for a, o, r, z in pc)
    ab = [("BTW", "by the way"), ("LMK", "let me know"), ("IMO", "in my opinion"), ("THX", "thanks"), ("JW", "just wondering"), ("BRB", "be right back"), ("GR8", "great")]
    abl = "".join(f'<li><b>{x}</b> {A(y, "min-width:22mm")}</li>' for x, y in ab)
    use = ["Will you travel this year?", "Is it going to rain tomorrow?", "Will your team win this weekend?", "Do you have to work on Saturday?", "Will you have time to study this week?"]
    b.page(f"""{sec(4, "Practice: I think so, I hope not", "10 min")}
{sub("A", "Choose the correct words.", "3 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Texting abbreviations. What do they mean?", "3 min")}
<ol style="line-height:1.55;font-size:8.6pt;margin:0;columns:2;column-gap:6mm">{abl}</ol>
{talk(use, "USE IT: ANSWER WITH SO OR NOT, THEN GIVE A REASON")}""",
    30, """<ol><li>A: 3 minutes. Item 3: <i>I think not</i> exists, but it is very formal; in conversation always use <i>I don't think so</i>.</li>
<li>B comes from the Linguahouse texting abbreviations. Ask: <i>Which do you use? Which other abbreviations do you know?</i> (<i>TBH, ASAP, OMW…</i>)</li>
<li>Use it: 4 minutes, all oral. Insist on a short answer first, then a reason.</li></ol>""")

    # Page 5 - Speaking
    fun = [("opening", "Hi…, how's it going? · Hello? Who's this?"), ("identifying yourself", "It's… / This is…, from…"), ("the reason", "I'm just giving you a ring / call to… · You said to give you a call if…"),
           ("offering help", "What can I do for you? · How can I help?"), ("a bad connection", "I can't hear you very well. · You're breaking up. · There's a problem with the network."),
           ("calling back", "I'll call you back. · Can I call you back later?"), ("extra information", "I'll text you the details. · I'll send you a message."), ("closing", "Bye for now! · Talk to you later! · Talk soon!")]
    fl = "".join(f"<tr><td style='width:32mm'><b>{a}</b></td><td><i>{b_}</i></td></tr>" for a, b_ in fun)
    card = f"""<div class="box" style="margin-top:1mm;font-size:8.2pt">{R("<b>Teacher's card:</b> Call 1 — you call the student (a friend) to make plans for the weekend; agree, then the connection breaks up and you say you'll call back. Call 2 — the student calls you; you don't know them: answer with <i>Hello? Who's this?</i>, offer help, answer their question and say you'll text extra information. In an online class, turn off both cameras, so you can only hear each other, like on a real phone.")}</div>""" if T else ""
    b.page(f"""{sec(5, "Speaking: on the phone", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: PHONE CALLS</h4><table style="margin:0;font-size:8.1pt">{fl}</table></div>
{audiocard(["66.2"])}
{sub("A", "Listen and repeat. Then say each one with a falling voice (sure) and a rising voice (not sure).", "2 min", "66.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S662))}</p>
{sub("B", "Role-play two calls with your teacher. Call 1: a friend calls you to make plans, but the connection is bad. Call 2: you call someone you don't know well to ask for information.", "8 min")}{card}
{sub("C", "Discuss. Do you prefer calling or texting? Why? What makes phone calls in English difficult?", "3 min")}
{sub("D", "Long turn. Tell your teacher about a phone call you remember: a difficult one, a funny one or one in English.", "3 min")}""",
    30, """<ol><li>B comes from the Linguahouse role-plays, adapted for 1:1. Give the student a minute to plan; then focus on fluency and natural intonation, not perfect grammar.</li>
<li>Last 3 minutes: wrap-up (two corrections, and ask <i>Can you now make and answer an informal phone call in English?</i>).</li></ol>""")

    # Homework
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Bruno got a table at the bar for 7:30. Write his text message to Danny. Invent any details you need, and use at least three abbreviations.", "")}</div>{img('C', 30, 19)}</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt">{R("Sample: Got a table at the bar near the hostel, 7:30. GR8 spot by the TV! Rafa's coming BTW. Can u bring the hostel flag? LMK if you're late. THX!") if T else lines(3)}</div>
{sub("B", "Answer with so or not, and add a reason.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>Will you have a vacation this year?{R(" I hope so. / I don't think so…") if T else lines(1)}</li><li>Is your phone battery going to last all day?{R(" I think so. / I'm afraid not…") if T else lines(1)}</li><li>Will it be hot this weekend?{R(" I guess so. / I hope not…") if T else lines(1)}</li></ol>
{lean.watch_out([("\"Are you free?\" \"I think yes.\"", "\"I think so.\"", "<i>so</i> replaces the idea; never <i>yes / no</i>."), ("Who is speaking? (to a friend)", "Who's this?", "informal calls: <i>Who's this?</i>; formal: <i>Who's calling, please?</i>"), ("I'll return you later.", "I'll call you back later.", "<i>call back</i> = return a call.")])}
{lean.writing_task(sub, "You called a friend, but there was no answer. Write your voicemail message (what you'd say) and a text message after it.", "Hi…, it's… I'm just calling to…", ["who you are and why you're calling", "a plan or a question", "what you'll do next (call back, text the details)", "a text with two abbreviations", "60–100 words"], "I can make and answer informal phone calls, deal with a bad connection and write short text messages.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse text message task. Read the writing at home and choose two mistakes to discuss in class. Part 2 of this topic (Unit 67) deals with more phone problems.</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("66.1", "Two phone calls (natural and slow; Danny, Bruno and Paula)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S661)}</div>
{sub("66.2", "Repeat: so and not")}
<p>{" · ".join(S662)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 66 - Calling and texting - part 1")
