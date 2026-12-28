# Speak! Independence B2 - Review 4 (Units 31-39), all English - review format (8 pages)
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"), os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
_se.SERIES = "Independence"
setup(band="B2 · REVIEW 4", audio_json="audio_b2-review-4.json", img_dir="img")

PHOTOS = [("A", "an umbrella", "Unit 38"), ("B", "a gym", "Unit 34"), ("C", "thumbs up", "Unit 31"), ("D", "a marathon", "Unit 36"),
          ("E", "a ballot box", "Unit 37"), ("F", "a knee", "Unit 32"), ("G", "a referee", "Unit 35"), ("H", "a worried face", "Unit 33")]
_r = json.load(open("roteiro.json"))["units"]["b2-review-4"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["R4.1 A call from home"].split("\n")]
S12 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["R4.2 Dictation: linking and weak forms"].split("\n")]
S13 = [tuple(x.split(": ", 1)) for x in _r["R4.3 Dialogues"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def lines(n):
        return '<div class="wline"></div>' * n
    def cho(items):
        return "".join(f"<li>{a + ' ' if a else ''}{ch(o, r_)}{e}</li>" for o, r_, a, e in items)
    def rw(items, mm=60):
        return "".join(f'<li><i>{d}</i> {A(i, f"min-width:{mm}mm")}</li>' for d, i in items)

    cover = cover_html(T, "LEVEL B2 · REVIEW 4", "Review 4", "Units 31–39 · <b>body language · health · sport · success · get</b>",
                       [("YOU CAN", "check what you learned in Units 31–39 and see how far you have come"),
                        ("LANGUAGE", "seem to have · but for · Never have I · so as not to · a two-hour match · however · insist on · bound to · get over"),
                        ("PRONUNCIATION", "linking, weak forms and stress")])
    b.page(f"""{sec(1, "Warm-up: photo memory", "6 min")}
{sub("A", "One photo for each of Units 31–38. Write the word. Then say one sentence about it with the language of that unit.", "6 min")}
<div class="bank">a ballot box · a gym · a knee · a marathon · a referee · thumbs up · an umbrella · a worried face</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Example:</b> a knee → <i>If it weren't for my knee, I'd run every day.</i></p>""",
        25, """<p>Push each unit's language: <i>seems to, looks as if</i> (31); <i>if it weren't for, but for</i> (32); <i>Never have I, Not only</i> (33); <i>so that, so as not to</i> (34); <i>a two-hour match</i> (35); <i>however, whatever, much as</i> (36); <i>succeed in, insist on</i> (37); <i>bound to, chances are</i> (38). Unit 39 is in the listening.</p>""", cover=cover)

    b.extra("Review overview · 60 min", """
<table><tr><th>Stage</th><th>Time</th><th>Units</th><th>SB page</th></tr>
<tr><td>1 Warm-up: photo memory</td><td>6 min</td><td>31–38</td><td>1</td></tr>
<tr><td>2 Listening: a call from home</td><td>10 min</td><td>31–39</td><td>2</td></tr>
<tr><td>3 Grammar 1: seem, but for, inversion, purpose</td><td>8 min</td><td>31–34</td><td>3</td></tr>
<tr><td>4 Grammar 2: correct Bruno's post</td><td>8 min</td><td>35–39</td><td>4</td></tr>
<tr><td>5 Vocabulary and word choice</td><td>7 min</td><td>31–39</td><td>5</td></tr>
<tr><td>6 Pronunciation and social English</td><td>8 min</td><td>31–39</td><td>6</td></tr>
<tr><td>7 Speaking: long turn and role-play</td><td>9 min</td><td>31–39</td><td>7</td></tr>
<tr><td>8 Reflect and homework</td><td>4 min</td><td>31–39</td><td>8</td></tr></table>
<div class="box"><h4>HOW THIS GUIDE WORKS</h4>Every page looks like the Student Book page with the same number. Your notes are in the <b>yellow box</b>; <span class="red">answers in red</span> are not in the Student Book. This is a review: don't teach everything again. Let the student work, then focus on the mistakes that come back. The Grammar reference pages of Units 31–39 are useful here.</div>
<div class="box sand"><h4>THE STORY SO FAR</h4>It is the end of April. RITA, DANNY's mother, calls from Chicago. BRUNO's knee is better and he ran fifteen kilometers. The car-free Sunday vote was lost, but MRS. LIMA got a three-month trial: the first Sunday was wet at first and sixty-two neighbors came. Rita reminds Danny about January.</div>
<div class="box"><h4>THE TOP 5 MISTAKES TO WATCH</h4>1. <i>He seems that he is</i> → <b>He seems to be</b>. 2. <i>Never I have seen</i> → <b>Never have I seen</b>. 3. <i>for to train</i> → <b>to train</b>; <i>a two-hours match</i> → <b>a two-hour match</b>. 4. <i>However I am tired</i> → <b>However tired I am</b>. 5. <i>succeed to do</i> → <b>succeed in doing</b>; <i>get over of</i> → <b>get over</b>.</div>
<div class="box"><h4>AUDIO</h4>Track R4.1 A call from home (natural and slow) · Track R4.2 Dictation: linking and weak forms (6-second pauses) · Track R4.3 Two dialogues (correct versions)</div>""")

    topics = [("sleep and being busy", True), ("Bruno's knee", True), ("a gym", True), ("the vote", True), ("the rain", True),
              ("Fernanda's job", False), ("the marathon training", True), ("Mr. Nogueira", True), ("January", True)]
    tl = " &nbsp; ".join(f"☐ {t}{(' ' + R('✓')) if ok else ''}" for t, ok in topics)
    tf = [("Rita thinks Danny looks rested.", "F: as if he hasn't slept"), ("Dona Irene made Bruno rest.", "T"),
          ("The neighbors voted for car-free Sunday.", "F: they lost; there is a trial"), ("Sixty-two people came to the first Sunday.", "T"),
          ("Bruno ran fifteen kilometers on his first attempt.", "F: it took four"), ("Danny admits he is happy.", "T")]
    tfl = [f'<li value="{i+1}">{s} <b>T / F</b> {R(a)}</li>' for i, (s, a) in enumerate(tf)]
    find = [("seem + perfect infinitive (31)", "I seem to have lost a whole month."), ("if it weren't for (32)", "If it weren't for Dona Irene…"),
            ("inversion (33)", "Never have I been · Not only do you sound"), ("purpose (34)", "so that it could heal · so as not to"),
            ("concession (36)", "However hard it rained · Much as"), ("preposition + -ing (37)", "insisted on trying"),
            ("probability (38)", "bound to be · Chances are"), ("a phrasal verb with get (39)", "can't get over")]
    fl = "".join(f"<li>{x} {R(y)}</li>" for x, y in find)
    b.page(f"""{sec(2, "Listening: a call from home", "10 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0">The end of April. It is Sunday evening, and Rita is calling Danny from Chicago.</p>
{audiocard(["R4.1 · NATURAL", "R4.1 · SLOW"])}</div><div style="width:40mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo('I')}" style="width:40mm;height:24mm;object-fit:cover;display:block"></div></div>
{sub("A", "Listen at natural speed. Which topics do they talk about? Check eight. One topic is extra.", "2 min", "R4.1")}
<p style="font-weight:600;font-size:8.8pt;line-height:1.6">{tl}</p>
{sub("B", "Listen again. True (T) or false (F)? Correct the false sentences.", "4 min")}
<div style="font-size:8.6pt">{twocol(tfl, 3)}</div>
{sub("C", "Find one example in the call of each form.", "4 min")}
<ol style="font-size:8.4pt;line-height:1.55;margin:0">{fl}</ol>""",
        20, """<p>A: the extra topic is Fernanda's job. C: let the student read the script (last page of this guide) or play the slow version and pause. Ask: <i>Who do you call when you have news?</i></p>""")

    q = [(["seems to", "seems that"], "seems to", "He", " be tired."), (["as if", "as like"], "as if", "You look", " you need a rest."),
         (["weren't", "wouldn't be"], "weren't", "If it", " for you, I'd stop."), (["But for", "Except of"], "But for", "", " the rain, we'd have gone.")]
    pf = [(["have I", "I have"], "have I", "Never", " felt better."), (["do they", "they"], "do they", "Not only", " run, they swim."),
          (["so as not to", "for not"], "so as not to", "Start slowly", " get hurt."), (["so that", "so as"], "so that", "I wrote it down", " I wouldn't forget.")]
    pas = [("It looks like he has left. (He seems…)", "He seems to have left."),
           ("I didn't stop only because you helped me. (But for…)", "But for your help, I would have stopped."),
           ("I have rarely seen such a crowd. (Rarely…)", "Rarely have I seen such a crowd.")]
    b.page(f"""{sec(3, "Grammar 1: Units 31–34", "8 min")}
{sub("A", "Units 31 and 32. Choose.", "2 min")}
<ol style="line-height:1.75;font-size:8.8pt;margin:0">{cho(q)}</ol>
{sub("B", "Units 33 and 34. Choose.", "2 min")}
<ol style="line-height:1.75;font-size:8.8pt;margin:0">{cho(pf)}</ol>
{sub("C", "Units 31–33. Rewrite.", "4 min")}
<ol style="line-height:1.9;font-size:8.8pt;margin:0">{rw(pas, 70)}</ol>
<div class="box sand"><h4>REMEMBER</h4><b>seem / appear + to have</b> + past participle · <b>but for</b> + noun · after <b>Never, Rarely, Not only</b>: question word order · <b>so as not to</b> + verb; <b>so that</b> + subject + verb.</div>""",
        28, """<ol><li>Ask the student to explain each choice and to say one personal example after each section: <i>Never have I…</i></li></ol>""")

    errs = [("two-hour", "two-hour"), ("However I was tired", "However tired I was"), ("insisted to finish", "insisted on finishing"), ("may well", "may well"),
            ("bound that rain", "bound to rain"), ("get over of", "get over"), ("looking forward to see", "looking forward to seeing"), ("got through", "got through")]
    def e(i):
        w, c = errs[i]
        return f"<u>{w}</u>" + (f" {R('→ ' + c)}" if T and w != c else (f" {R('✓')}" if T else ""))
    b.page(f"""{sec(4, "Grammar 2: Units 35–39", "8 min")}
{sub("A", "Bruno posts about his long run. Eight words or phrases are underlined. Five are wrong. Correct them.", "6 min")}
<div class="box" style="line-height:1.95;font-size:9pt">Fifteen kilometers! It was a {e(0)} run. {e(1)}, I {e(2)}. The marathon in October {e(3)} be harder, and in Chicago it's {e(4)}. I can't {e(5)} how good it felt. I'm {e(6)} the next one. Thanks to everyone who helped me. I {e(7)} it!</div>
{sub("B", "Units 36–39. Complete the sentences so they are true for you. Then tell your teacher.", "2 min")}
<ol style="line-height:1.35;font-size:8.9pt;margin:0"><li>However busy I am, I…<div class="wline"></div></li><li>I once succeeded in…<div class="wline"></div></li><li>This year, chances are…<div class="wline"></div></li><li>I still haven't got over…<div class="wline"></div></li></ol>
<div class="box sand"><h4>REMEMBER</h4><b>number + singular noun</b> before a noun · <b>however</b> + adjective + subject + verb · preposition + <b>-ing</b> · <b>bound to</b> + verb · <b>get over</b> + object, no <i>of</i>.</div>""",
        22, """<ol><li>A: phrases 1 (<i>two-hour</i>), 4 (<i>may well</i>) and 8 (<i>got through</i>) are correct.</li>
<li>B: correct with the student, then ask follow-up questions in the same structures.</li></ol>""")

    vw = [("a movement of the hand with a meaning", "a gesture"), ("damage to part of your body", "an injury"), ("make your muscles longer", "stretch"),
          ("the person who controls a match", "a referee"), ("a problem that stops your progress", "a setback"), ("an important success after a long effort", "a breakthrough"),
          ("a person who expects the worst", "a pessimist"), ("manage with what you have", "get by"), ("the payment to use a club", "a membership")]
    order = [4, 7, 0, 6, 1, 8, 3, 5, 2]
    vcl = [f'<li value="{k+1}">{vw[i][0]} → {A(vw[i][1], "min-width:24mm")}</li>' for k, i in enumerate(order)]
    ff = [(["did", "made"], "did", "I", " three sets."), (["on", "of"], "on", "It depends", " the weather."),
          (["watched", "assisted"], "watched", "We", " the game."), (["gave up", "gave up of"], "gave up", "She", " smoking."),
          (["off", "down"], "off", "I got", " the bus."), (["capable of", "capable to"], "capable of", "He's", " winning."),
          (["pessimistic", "pessimist"], "pessimistic", "Don't be so", "."), (["in", "to"], "in", "They succeeded", " stopping the cars.")]
    b.page(f"""{sec(5, "Vocabulary and word choice", "7 min")}
{sub("A", "Units 31–39. Write the word or phrase.", "3 min")}
<div class="bank">a breakthrough · a gesture · get by · an injury · a membership · a pessimist · a referee · a setback · stretch</div>
<div style="font-size:8.7pt">{twocol(vcl, 5)}</div>
{sub("B", "Watch out! Choose the correct words.", "4 min")}
<ol style="line-height:1.75;font-size:8.9pt;margin:0;columns:2;column-gap:5mm">{cho(ff)}</ol>
<div class="box sand"><h4>YOUR WORD BANK</h4>Choose five words from Units 31–39 that you want to use more. Write a personal sentence with each one in your notebook.</div>""",
        22, """<ol><li>A: after each word, ask a personal question: <i>Have you ever had an injury? When did you last have a breakthrough?</i></li>
<li>B: these come from the WATCH OUT boxes of the units.</li></ol>""")

    d1 = [("Danny", "You look <u>as if</u> you've had a long day."), ("Bruno", "I have. Never <u>I have</u> run so far."),
          ("Danny", "If it <u>wouldn't be</u> for your knee, would you run again tomorrow?"), ("Bruno", "I'm looking forward to <u>rest</u>."),
          ("Danny", "You're <u>likely</u> to change your mind.")]
    d2 = [("Fernanda", "Did you succeed <u>to get</u> the permit?"), ("Mrs. Lima", "Yes. It was a <u>two-hours</u> meeting."),
          ("Fernanda", "<u>Whatever</u> he says, don't give in."), ("Mrs. Lima", "I went early <u>for</u> I could speak first."),
          ("Fernanda", "<u>Chances are</u> you'll get your way.")]
    def dlg(ls):
        return "<br>".join(f"<b>{n}:</b> {t}" for n, t in ls)
    b.page(f"""{sec(6, "Pronunciation and social English", "8 min")}
{audiocard(["R4.2", "R4.3"])}
{sub("A", "Dictation. Listen and write the six sentences. Notice the linking and weak forms: seems_to, but_for, bound_to, get_over.", "4 min", "R4.2")}
<ol style="font-size:8.8pt;margin:0;line-height:1.3">{"".join(f"<li>{R(s) if T else '<div class=wline></div>'}</li>" for s in S12)}</ol>
{sub("B", "Each dialogue has mistakes (underlined; some underlined parts are correct). Correct them. Then listen and check.", "4 min", "R4.3")}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 1</b><br>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 2</b><br>{dlg(d2)}</div></div>
<p class="small">{R("1: as if ✓ · have I · weren't · resting · likely ✓ — 2: in getting · two-hour · Whatever ✓ · so that · Chances are ✓")}</p>""",
        28, """<ol><li>A: the track has a 6-second pause after each sentence; pause more if needed.</li>
<li>B: then act out the dialogues; change roles and details.</li></ol>""")

    b.page(f"""{sec(7, "Speaking: long turn and role-play", "9 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE FROM UNITS 31–39</h4>
<table style="margin:0;font-size:8.4pt"><tr><th>noticing</th><th>encouraging</th><th>predicting</th><th>telling a story</th></tr>
<tr><td><i>You look as if… · You seem…</i></td><td><i>Don't give up. · However hard it is…</i></td><td><i>Chances are… · It may well…</i></td><td><i>We got through it. · I couldn't get over…</i></td></tr></table></div>
{sub("A", "Long turn. Choose one card. Prepare for one minute, then talk for two minutes.", "5 min")}
<div style="display:flex;gap:2mm;font-size:8.5pt;margin:.5mm 0">
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 1: Health</b><br>your habits · an injury or problem · what you do about it · advice for others</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 2: A challenge</b><br>what you tried · what made it hard · what happened · what you learned</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 3: The future</b><br>a hope · a worry · how likely each is · what you can do</div></div>
{sub("B", "Role-play. A call from a relative who lives far away. Your teacher asks about your health, your month and your plans. Then change roles.", "4 min")}
<p style="margin:.3mm 0;font-size:8.6pt">{R("Teacher's questions: You look tired, are you all right? Have you been exercising? What went wrong this month? Will you come and visit?") if T else ""}</p>""",
        28, """<ol><li>A: let the student choose; note mistakes for the reflection on page 8. Fluency option (3-2-1): the same talk in 2 minutes, then in 1 minute.</li>
<li>B: combines Units 31, 32, 34, 38 and 39.</li></ol>""")

    ck = [("31", "I can say what people seem to be feeling."), ("32", "I can talk about health and imagine a different situation."),
          ("33", "I can add emphasis with Never and Not only."), ("34", "I can explain why I do things."),
          ("35", "I can talk about sport."), ("36", "I can say what will not stop me."),
          ("37", "I can talk about successes and failures."), ("38", "I can say how likely something is."), ("39", "I can tell a story with get.")]
    ckr = "".join(f"<tr><td><b>Unit {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in ck)
    b.page(f"""{sec(8, "Reflect and homework", "4 min")}
{sub("A", "How are you doing? Check one box for each line.", "1 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:15mm"></th><th>In English…</th><th style="width:15mm">Easy!</th><th style="width:15mm">Sometimes</th><th style="width:15mm">Not yet</th></tr>{ckr}</table>
{sub("B", "What can you do now that you couldn't do in Review 3? Which mistake do you still make? What are your two goals for the next block?", "2 min")}
{lines(3)}
{sub("C", "Homework: writing (150–200 words)", "1 min")}
<p style="margin:.3mm 0"><b>An email to a friend far away.</b> Tell them about your last month: your health, something difficult, something that went well and what you expect next. Use at least five of these: <i>seem to have · If it weren't for · Not only · so that · much as · succeed in · chances are · get over</i></p>
{lines(6)}""",
        22, """<p>Check organization (greeting, one paragraph per idea, a clear ending) and an informal register. Use the "Not yet" lines and the student's two goals to plan the next block. Next class: Unit 41, the first of block 5.</p>""")

    def scr(lst):
        return "<br>".join(f"<b>{n}:</b> {t}" if n != "Narrator" else f"<i>{t}</i>" for n, t in lst)
    b.extra("Audio scripts", f"""
{sub("R4.1", "A call from home (natural and slow)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(SCRIPT)}</p>
{sub("R4.2", "Dictation: linking and weak forms (6-second pauses)")}
<p style="font-size:8.6pt">{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S12))}</p>
{sub("R4.3", "Two dialogues (correct versions)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 40 - Review 4")
