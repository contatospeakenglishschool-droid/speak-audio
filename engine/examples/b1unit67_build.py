# Speak! Progress B1 - Unit 67 "Phone problems" (all English) - lean B1 format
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
setup(band="B1 · UNIT 67", audio_json="audio_b1-unit-67.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-67"]
S671 = [l.split(": ", 1) for l in _r["67.1 Three phone calls"].split("\n")]
S672 = [x.split(": ", 1)[1] for x in _r["67.2 Repeat: phone problems"].split("\n")]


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
    cover = cover_html(T, "LEVEL B1 · UNIT 67", "Phone problems", "Calls that go wrong · <b>I didn't catch that · Hang on · I can hardly hear you</b>",
                       [("YOU CAN", "deal with phone problems: a bad signal, a dead battery, a call that keeps getting cut off, someone who speaks too fast"),
                        ("LANGUAGE", "catch · follow · speak up · hang on · hang up · cut off · almost / nearly · hardly / barely"),
                        ("PRONUNCIATION", "polite, calm intonation for phone problems")])
    words = ["catch", "cut off", "dead", "follow", "hang on", "hang up", "speak up", "weak"]
    defs = {"catch": "hear or understand what someone says", "cut off": "suddenly lose the connection during a call (get…)",
            "dead": "with no power left (a battery)", "follow": "understand an explanation or what someone means",
            "hang on": "wait a moment (informal)", "hang up": "end a phone call",
            "speak up": "talk louder", "weak": "not strong (a phone signal)"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:20mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: when calls go wrong", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Look at the photo. How often does this happen to you?", "What's the most annoying problem you have with phone calls?", "Where do you usually lose the signal: in an elevator, in the subway…?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["When did you last get cut off? What did you do?", "Do you say <i>Hang on</i> or <i>Wait a minute</i> in English?", "Is it rude to hang up when the connection is bad?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. This unit is part 2 of Unit 66 (calling and texting); quickly recycle <i>break up, call back, signal, network</i>.</li>
<li>A comes from the Linguahouse warm-up (phone phrasal verbs). Point out that <i>speak up, hang up, cut off</i> and <i>hang on</i> are phrasal verbs: the small word changes the meaning (<i>hang a picture</i> vs <i>hang up</i>).</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("three phone calls with problems: Danny and Mrs. Lima, Carol and Ana, Bruno and Danny · true or false · cross out the extra word · phrases for not understanding",
                      "almost / nearly (= not completely) and hardly / barely (= almost not): hardly any, hardly ever, almost never, almost everyone; no double negatives", "Choose the correct words · correct the mistakes · Use it (oral)",
                      "repeat the phrases (67.2) · phone problems by function · situation quiz · three role-play calls with problems · long turn", "Bruno's text: Uncle Beto's news · watch out · writing: sorry about the call"),
        """The Linguahouse lesson has phone phrasal verbs, a phrase-situation matching task, three short calls between two coworkers with an extra-word task, and a role-play that rebuilds the calls. We rewrote the calls with our characters. Call 1: Danny, stuck in traffic, calls Mrs. Lima to say he'll be late for dinner, but his battery is almost dead and she can hardly hear him; he'll text her. Call 2: Carol calls Ana from Orlando: she found cheap flights and wants to come to São Paulo for Christmas, but she speaks much too fast; Ana is at the hospital, in the basement, where the signal is weak, so she'll call back from upstairs. Call 3: Bruno calls Danny from the train with exciting news about Uncle Beto (the one who took him to the Pantanal), but they keep getting cut off; we never hear the news (the homework invents it). We kept the Linguahouse phrases, the extra-word task and the situation quiz, and added a new B1 grammar point that the calls use naturally: almost / nearly and hardly / barely.""",
        """<i>Almost people</i> (→ <i>almost everyone / most people</i>); <i>I almost don't call</i> (→ <i>I hardly ever call / I almost never call</i>); <i>I can't hardly hear</i> (→ <i>I can hardly hear</i>); <i>hardly</i> for <i>hard</i>. Phone language: <i>Speak more high</i> (→ <i>Speak up</i>); <i>Wait a little</i> on the phone (→ <i>Hang on</i>); <i>The call fell</i> (→ <i>We got cut off</i>).""",
        "Track 67.1 Three phone calls (natural and slow; Danny, Mrs. Lima, Ana, Carol and Bruno) · Track 67.2 Repeat: phone problems"))

    # Page 2 - Listening
    tf = [("In call 1, Danny's phone has no credit.", "F", "his battery is almost dead"), ("In call 1, Danny is going to send Mrs. Lima a message.", "T", "\"I'll text you.\""),
          ("In call 2, Carol has already sent Ana a message.", "T", "she sent it last night"), ("In call 2, Ana is at home.", "F", "she's at the hospital, in the basement"),
          ("In call 3, Bruno is going through a tunnel.", "F", "the signal is just weak"), ("At the end of call 3, Danny and Bruno have the same idea.", "T", "hang up and call back")]
    tfl = "".join(f'<li>{s} {A(f"{v}: {w}" if T else "T / F", "min-width:14mm")}</li>' for s, v, w in tf)
    ex = [("Danny", "Listen, I'm calling", "you", "about dinner, but I need to be quick."), ("Mrs. Lima", "I'm afraid I", "really", "didn't catch that."),
          ("Danny", "I said my battery is", "very", "nearly dead!"), ("Carol", "Did you get my", "new", "message?"),
          ("Ana", "Oh, that's", "just", "wonderful!"), ("Ana", "I'll call you back", "again", "from upstairs."),
          ("Bruno", "Is that any", "now", "better?"), ("Danny", "We keep", "on", "getting cut off."),
          ("Bruno", "I'll call you back when I get off the train", "later", ".")]
    def exl(n, a, w, z):
        mid = R(f"<s>{w}</s>") if T else w
        return f"<li><b>{n}:</b> {a} {mid}{'' if z[0] in '.?!' else ' '}{z}</li>"
    exh = "".join(exl(*e) for e in ex)
    b.page(f"""{sec(2, "Listening: three calls that go wrong", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Three phone calls, three problems. Danny calls Mrs. Lima, Carol calls Ana from Orlando, and Bruno calls Danny from the train.</p>
{sub("A", "Listen. True (T) or false (F)?", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.55">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["67.1 · NATURAL", "67.1 · SLOW"])}
{sub("B", "Each line has one extra word that is not in the recording. Listen again and cross it out.", "5 min")}
<ol style="line-height:1.5;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{exh}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> What do <i>I didn't catch that</i>, <i>I don't quite follow you</i> and <i>Hang on</i> mean? Which is the most informal? {A("I didn't hear / understand · I don't understand your point · wait; Hang on is the most informal", "min-width:30mm")}</p>
{talk(["Which call is the most frustrating? Why?", "What do you think Uncle Beto's news is?", "What do you do when someone speaks too fast on the phone?"])}""",
    35, """<ol><li>A: play the natural version; play the slow one if needed. The pauses in Bruno's lines imitate a bad connection: the student doesn't need to understand the news.</li>
<li>B: let the student predict the extra words first (they are all correct English, just not in the recording), then listen to check. Then ask the student to find <i>almost, nearly, hardly, barely</i> in the calls (page 3).</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.almost_hardly)

    # Page 4 - Practice
    pc = [("My battery is", ["almost", "hardly"], "almost", "dead."), ("I can", ["nearly", "hardly"], "hardly", "hear you. Can you speak up?"),
          ("", ["Almost", "Hardly"], "Almost", "everyone in my family prefers texting."), ("There's", ["nearly", "hardly"], "hardly", "any signal in this basement."),
          ("I", ["almost", "hardly"], "almost", "never answer numbers I don't know."), ("Danny", ["nearly", "barely"], "nearly", "missed the last train."),
          ("Ana has", ["almost", "barely"], "barely", "had time to eat today."), ("Bruno worked", ["hard", "hardly"], "hard", "all week, so he's tired.")]
    cl = "".join(f"<li>{a + ' ' if a else ''}{ch(o, r)} {z}</li>" for a, o, r, z in pc)
    cm = [("I can't hardly hear you.", "I can hardly hear you."), ("Almost people text now.", "Almost everyone texts now. / Most people text now."),
          ("I have hardly no credit.", "I have hardly any credit."), ("We nearly never call each other.", "We almost never call each other.")]
    cml = "".join(f'<li>{x} {A(y, "min-width:40mm") if T else lines(1)}</li>' for x, y in cm)
    use = ["What do you almost never do on your phone?", "Is there anything you can hardly live without?", "Have you ever nearly missed a flight or a bus?",
           "What do you hardly ever do on weekends?", "Is there a place where you can barely get a signal?"]
    b.page(f"""{sec(4, "Practice: almost, hardly", "10 min")}
{sub("A", "Choose the correct words.", "3 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Correct the mistakes.", "3 min")}
<ol style="line-height:1.5;font-size:8.6pt;margin:0">{cml}</ol>
{talk(use, "USE IT: ANSWER WITH ALMOST, NEARLY, HARDLY OR BARELY")}""",
    30, """<ol><li>A: 3 minutes. Item 5: <i>nearly never</i> is not natural; with <i>never, nobody, no</i> use <i>almost</i>. Item 8: <i>hard</i> = with a lot of effort; <i>hardly</i> = almost not.</li>
<li>B: these are the most common mistakes Brazilians make with <i>quase</i>. Ask the student to explain each correction.</li>
<li>Use it: 4 minutes, all oral. Ask a follow-up question for each answer.</li></ol>""")

    # Page 5 - Speaking
    fun = [("you can't hear", "I can't hear you very well. · Can you speak up? · I can hardly hear you."),
           ("you didn't understand", "I'm afraid I didn't catch that. · I don't quite follow you. · Can you say that more slowly / another way?"),
           ("the connection", "You're breaking up. · We keep getting cut off. · The signal is weak here."),
           ("your phone", "My battery is almost dead. · I need to charge my phone. · I'm nearly out of data."),
           ("asking to wait", "Hang on. · Hold on a second."),
           ("a solution", "I'll move somewhere else. · Is that any better? · Let's hang up and I'll call you back.")]
    fl = "".join(f"<tr><td style='width:32mm'><b>{a}</b></td><td><i>{b_}</i></td></tr>" for a, b_ in fun)
    sit = [("You're in a basement.", "The signal is weak here."), ("Your friend's voice is very quiet.", "Can you speak up?"),
           ("Your phone beeps: low battery.", "My battery is almost dead."), ("Your friend speaks too fast.", "Can you say that more slowly?"),
           ("You call back after losing the connection.", "Sorry about that. I think we got cut off."), ("You need a moment to find a pen.", "Hang on a second.")]
    sl = "".join(f'<li>{s}{" " + R(a) if T else ""}</li>' for s, a in sit)
    card = f"""<div class="box" style="margin-top:1mm;font-size:8.2pt">{R("<b>Teacher's card:</b> Call 1 — you call the student with exciting news, but your battery is almost dead. Call 2 — you call to invite the student to dinner, but you speak much too fast; the student must slow you down. Call 3 — the student calls you; pretend the signal is weak and the call keeps breaking up until one of you suggests hanging up and calling back. In an online class, turn off both cameras, so you can only hear each other, like on a real phone.")}</div>""" if T else ""
    b.page(f"""{sec(5, "Speaking: phone problems", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: PHONE PROBLEMS</h4><table style="margin:0;font-size:8.1pt">{fl}</table></div>
{audiocard(["67.2"])}
{sub("A", "Listen and repeat. Keep your voice calm and polite.", "2 min", "67.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S672))}</p>
{sub("B", "Quiz. Your teacher reads a situation. Say a phrase from the box, fast.", "3 min")}
<ol style="line-height:1.45;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{sl}</ol>
{sub("C", "Role-play three calls with your teacher. Something goes wrong in each one: deal with the problem.", "8 min")}{card}
{sub("D", "Long turn. Tell your teacher about a time a phone problem caused trouble: a missed meeting, a lost message, a dead battery…", "3 min")}""",
    30, """<ol><li>B comes from the Linguahouse matching task, done as a quick quiz. Accuracy matters here: insist on the exact phrase and natural pronunciation.</li>
<li>C replaces the Linguahouse pair role-play. Give the student a minute to look at the box, then hide it for call 3.</li>
<li>Last 3 minutes: wrap-up (two corrections, and ask <i>Can you now deal with problems on a phone call in English?</i>).</li></ol>""")

    # Homework
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Bruno got off the train and texted Danny. What was Uncle Beto's news? Invent it and write Bruno's message (40–60 words).", "")}</div>{img('C', 30, 19)}</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt">{R("Sample: Sorry about the call! The signal on the train was terrible. So, Uncle Beto is coming to São Paulo next month for a few days and he wants to take us to dinner. He says he's got some photos from the Pantanal for you. Are you free on Saturday the 12th? LMK!") if T else lines(3)}</div>
{sub("B", "Complete with almost, nearly, hardly or barely. Then make them true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>I {A("hardly / almost never", "min-width:20mm")} check my voicemail.</li><li>{A("Almost / Nearly", "min-width:18mm")} all my friends prefer texting to calling.</li><li>Last week I {A("almost / nearly", "min-width:18mm")} forgot to charge my phone.</li></ol>
{lean.watch_out([("I can't hardly hear you.", "I can hardly hear you.", "<i>hardly</i> is already negative."), ("Speak more high, please.", "Can you speak up, please?", "<i>speak up</i> = talk louder."), ("The call fell.", "We got cut off.", "<i>get cut off</i> = lose the connection.")])}
{lean.writing_task(sub, "Your call with a friend went wrong: the signal was weak and then your battery died. Write a message to say sorry and explain what you wanted to tell them.", "Hi…, sorry about the call! My battery…", ["what went wrong", "what you wanted to say", "a plan or an invitation", "almost / hardly at least twice", "60–100 words"], "I can deal with phone problems: a bad signal, a dead battery, a call that keeps getting cut off.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. In B, accept every correct answer (<i>hardly ever</i>, <i>almost never</i>). Read the writing at home and choose two mistakes to discuss in class.</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("67.1", "Three phone calls (natural and slow; Danny, Mrs. Lima, Ana, Carol and Bruno)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S671)}</div>
{sub("67.2", "Repeat: phone problems")}
<p>{" · ".join(S672)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 67 - Phone problems")
