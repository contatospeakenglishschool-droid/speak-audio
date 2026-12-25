# Speak! Independence B2 - Review 2 (Units 11-19), all English - review format (8 pages)
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"), os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
_se.SERIES = "Independence"
setup(band="B2 · REVIEW 2", audio_json="audio_b2-review-2.json", img_dir="img")

PHOTOS = [("A", "a meeting", "Unit 11"), ("B", "a chat", "Unit 12"), ("C", "a nap", "Unit 13"), ("D", "a to-do list", "Unit 14"),
          ("E", "an hourglass", "Unit 15"), ("F", "a piggy bank", "Unit 16"), ("G", "a set of keys", "Unit 17"), ("H", "a dripping tap", "Unit 18")]
_r = json.load(open("roteiro.json"))["units"]["b2-review-2"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["R2.1 The first dinner"].split("\n")]
S12 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["R2.2 Dictation: linking and weak forms"].split("\n")]
S13 = [tuple(x.split(": ", 1)) for x in _r["R2.3 Dialogues"].split("\n")]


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

    cover = cover_html(T, "LEVEL B2 · REVIEW 2", "Review 2", "Units 11–19 · <b>future forms · ellipsis · perfect forms · time words · conditionals · comparisons</b>",
                       [("YOU CAN", "check what you learned in Units 11–19 and see how far you have come"),
                        ("LANGUAGE", "due to · So do I · seem to have · by and until · Had I known · reduced relatives · I did · nowhere near"),
                        ("PRONUNCIATION", "linking, weak forms and stress")])
    b.page(f"""{sec(1, "Warm-up: photo memory", "6 min")}
{sub("A", "One photo from each unit. Write the word. Then say one sentence about it with the language of that unit.", "6 min")}
<div class="bank">a chat · a dripping tap · an hourglass · a meeting · a nap · a piggy bank · a set of keys · a to-do list</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Example:</b> a meeting → <i>The meeting is due to start at ten.</i></p>""",
        25, """<p>Push each unit's language: <i>about to, due to</i> (11); <i>So do I, I hope not</i> (12); <i>rather, absolutely, fast asleep</i> (13); <i>seem to have, regret having</i> (14); <i>by, until, while</i> (15); <i>Had I known, supposing</i> (16); <i>where, the house built…</i> (17); <i>does drip, did call</i> (18). Unit 19 is in the listening.</p>""", cover=cover)

    b.extra("Review overview · 60 min", """
<table><tr><th>Stage</th><th>Time</th><th>Units</th><th>SB page</th></tr>
<tr><td>1 Warm-up: photo memory</td><td>6 min</td><td>11–18</td><td>1</td></tr>
<tr><td>2 Listening: the first dinner</td><td>10 min</td><td>11–19</td><td>2</td></tr>
<tr><td>3 Grammar 1: future forms, short answers, softeners, perfect forms, time words</td><td>8 min</td><td>11–15</td><td>3</td></tr>
<tr><td>4 Grammar 2: correct Danny's email</td><td>8 min</td><td>16–19</td><td>4</td></tr>
<tr><td>5 Vocabulary and word choice</td><td>7 min</td><td>11–19</td><td>5</td></tr>
<tr><td>6 Pronunciation and social English</td><td>8 min</td><td>11–19</td><td>6</td></tr>
<tr><td>7 Speaking: long turn and role-play</td><td>9 min</td><td>11–19</td><td>7</td></tr>
<tr><td>8 Reflect and homework</td><td>4 min</td><td>11–19</td><td>8</td></tr></table>
<div class="box"><h4>HOW THIS GUIDE WORKS</h4>Every page looks like the Student Book page with the same number. Your notes are in the <b>yellow box</b>; <span class="red">answers in red</span> are not in the Student Book. This is a review: don't teach everything again. Let the student work, then focus on the mistakes that come back. The Grammar reference pages of Units 11–19 are useful here.</div>
<div class="box sand"><h4>THE STORY SO FAR</h4>DANNY and BRUNO give their first dinner in the new flat. Bruno has burnt the rice and they only have two chairs. MRS. LIMA brings beans, FERNANDA brings a plant. Carla might come later. Bruno makes a toast and the light goes out: it is the fuse box, behind the door.</div>
<div class="box"><h4>THE TOP 5 MISTAKES TO WATCH</h4>1. <i>He is due start</i> → <b>due to start</b>; <i>Me too</i> only → <b>So do I</b>. 2. <i>I seem to forgot</i> → <b>to have forgotten</b>. 3. <i>until Friday</i> (deadline) → <b>by Friday</b>; <i>during I slept</i> → <b>while</b>. 4. <i>If had I known</i> → <b>Had I known</b>; <i>the house where I live in</i> → <b>where I live</b>. 5. <i>I did sent</i> → <b>did send</b>; <i>more quieter</i> → <b>much quieter</b>.</div>
<div class="box"><h4>AUDIO</h4>Track R2.1 The first dinner (natural and slow) · Track R2.2 Dictation: linking and weak forms (6-second pauses) · Track R2.3 Two dialogues (correct versions)</div>""")

    topics = [("the burnt rice", True), ("Mrs. Lima's beans", True), ("a present for the window", True), ("the chairs", True), ("the electricity bill", False),
              ("the armchair", True), ("Carla", True), ("a toast", True), ("the lights", True)]
    tl = " &nbsp; ".join(f"☐ {t}{(' ' + R('✓')) if ok else ''}" for t, ok in topics)
    tf = [("The guests are due at nine.", "F: at eight."), ("Bruno forgot about the rice.", "T"),
          ("There are enough chairs for everyone.", "F: only two."), ("Mrs. Lima finds the armchair ugly.", "T"),
          ("The flat is smaller than Fernanda imagined.", "F: nowhere near as small."), ("The light goes out because of the bulb.", "F: the fuse box.")]
    tfl = [f'<li value="{i+1}">{s} <b>T / F</b> {R(a)}</li>' for i, (s, a) in enumerate(tf)]
    find = [("an advanced future form (11)", "They're due to arrive at eight. · The rice is about to burn."), ("an echo question (12)", "It has what?"), ("a softener (13)", "Slightly. · rather early"),
            ("a perfect form (14)", "I seem to have forgotten it. · I regret not having done it."), ("an inverted conditional (16)", "Should you need a chair… · Had I known…"),
            ("a reduced relative (17)", "The armchair standing by the window"), ("emphatic do (18)", "We did cook. · I did change that bulb!"), ("a comparison (19)", "every bit as ugly · nowhere near as small")]
    fl = "".join(f"<li>{x} {R(y)}</li>" for x, y in find)
    b.page(f"""{sec(2, "Listening: the first dinner", "10 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0">Saturday evening. Danny and Bruno are giving their first dinner in the new flat.</p>
{audiocard(["R2.1 · NATURAL", "R2.1 · SLOW"])}</div><div style="width:40mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo('I')}" style="width:40mm;height:24mm;object-fit:cover;display:block"></div></div>
{sub("A", "Listen at natural speed. Which topics do they talk about? Check eight. One topic is extra.", "2 min", "R2.1")}
<p style="font-weight:600;font-size:8.8pt;line-height:1.6">{tl}</p>
{sub("B", "Listen again. True (T) or false (F)? Correct the false sentences.", "4 min")}
<div style="font-size:8.6pt">{twocol(tfl, 3)}</div>
{sub("C", "Find one example in the dialogue of each form.", "4 min")}
<ol style="font-size:8.4pt;line-height:1.5;margin:0">{fl}</ol>""",
        20, """<p>A: the extra topic is the electricity bill. C: let the student read the script (last page of this guide) or play the slow version and pause. Ask: <i>What could go wrong at your first dinner in a new home?</i></p>""")

    q = [(["due to start", "due start"], "due to start", "The meeting is", " at ten."), (["about leaving", "about to leave"], "about to leave", "Hurry up! The bus is", "."),
         (["So do I", "So am I"], "So do I", "“I love cheese bread.” “", ".”"), (["I hope not", "I don't hope"], "I hope not", "“Is it going to rain?” “", ".”")]
    pf = [(["quite a", "a quite"], "quite a", "It was", " long day."), (["absolutely", "very"], "absolutely", "After the tour I was", " exhausted."),
          (["to have lost", "to lose"], "to have lost", "I seem", " my keys last night.")]
    pas = [("I didn't call her. I'm sorry about it. (I regret…)", "I regret not having called her."),
           ("Send it on Friday at the latest. (Send it…)", "Send it by Friday."),
           ("I fell asleep. The film was still on. (… while …)", "I fell asleep while the film was still on.")]
    b.page(f"""{sec(3, "Grammar 1: Units 11–15", "8 min")}
{sub("A", "Units 11 and 12. Choose.", "2 min")}
<ol style="line-height:1.75;font-size:8.8pt;margin:0">{cho(q)}</ol>
{sub("B", "Units 13 and 14. Choose.", "2 min")}
<ol style="line-height:1.75;font-size:8.8pt;margin:0">{cho(pf)}</ol>
{sub("C", "Units 14 and 15. Rewrite.", "4 min")}
<ol style="line-height:1.9;font-size:8.8pt;margin:0">{rw(pas, 70)}</ol>
<div class="box sand"><h4>REMEMBER</h4><b>about to / due to</b> + base verb · <b>So / Neither</b> + auxiliary + subject · <b>absolutely</b> + extreme adjectives · <b>to have / having</b> + past participle · <b>by</b> = deadline, <b>until</b> = up to then; <b>while</b> + clause, <b>during</b> + noun.</div>""",
        28, """<ol><li>Ask the student to explain each choice and to say one personal example after each section: <i>I'm about to…</i></li></ol>""")

    errs = [("If had I known", "Had I known"), ("where I live in", "where I live"), ("built", "built"), ("did fixed", "did fix"),
            ("I do love", "I do love"), ("more quieter", "much quieter"), ("as lively than", "as lively as"), ("provided we will save", "provided we save")]
    def e(i):
        w, c = errs[i]
        return f"<u>{w}</u>" + (f" {R('→ ' + c)}" if T and w != c else (f" {R('✓')}" if T else ""))
    b.page(f"""{sec(4, "Grammar 2: Units 16–19", "8 min")}
{sub("A", "Danny writes to Rita. Eight words or phrases are underlined. Six are wrong. Correct them.", "6 min")}
<div class="box" style="line-height:1.95;font-size:9pt">Hi Mom! {e(0)} how much a flat costs, I'd have started saving earlier. The building {e(1)} is old. It's a small place {e(2)} in the seventies. The first week was terrible, but Neide {e(3)} the shower, and {e(4)} it. The flat is {e(5)} than the hostel, though it's nowhere near {e(6)} it. We'll be fine, {e(7)} a little every month. Love, Danny</div>
{sub("B", "Units 16–19. Complete the sentences so they are true for you. Then tell your teacher.", "2 min")}
<ol style="line-height:1.35;font-size:8.9pt;margin:0"><li>Had I known…, I would have…<div class="wline"></div></li><li>I grew up in a house where…<div class="wline"></div></li><li>I do like…, but…<div class="wline"></div></li><li>My city is nowhere near as…<div class="wline"></div></li></ol>
<div class="box sand"><h4>REMEMBER</h4><b>Had / Were / Should</b> + subject, no <i>if</i> · <b>where</b> needs no extra preposition; <b>built</b> = which was built · <b>do / does / did</b> + base verb · <b>much</b> + comparative; <b>nowhere near as … as</b>.</div>""",
        22, """<ol><li>A: phrases 3 (<i>built</i>) and 5 (<i>I do love</i>) are correct.</li>
<li>B: correct with the student, then ask follow-up questions in the same structures.</li></ol>""")

    vw = [("chat about unimportant things", "small talk"), ("fall asleep without meaning to", "doze off"), ("delay doing something", "put off"),
          ("the latest time to finish", "a deadline"), ("money paid in advance", "a deposit"), ("a contract for renting", "a lease"),
          ("let water escape", "leak"), ("a boring job at home", "a chore"), ("at the last possible moment", "in the nick of time")]
    order = [4, 7, 0, 6, 1, 8, 3, 5, 2]
    vcl = [f'<li value="{k+1}">{vw[i][0]} → {A(vw[i][1], "min-width:24mm")}</li>' for k, i in enumerate(order)]
    ff = [(["by", "until"], "by", "Send it", " Friday."), (["for", "during"], "for", "We waited", " two hours."),
          (["on time", "in time"], "on time", "The 8:15 train left", "."), (["having said", "to have said"], "having said", "He denied", " it."),
          (["why", "because"], "why", "That's the reason", " I left."), (["much", "very"], "much", "It's", " better now."),
          (["fast", "strongly"], "fast", "She's", " asleep."), (["take out", "take off"], "take out", "We had to", " a mortgage.")]
    b.page(f"""{sec(5, "Vocabulary and word choice", "7 min")}
{sub("A", "Units 11–19. Write the word or phrase.", "3 min")}
<div class="bank">a chore · a deadline · a deposit · a lease · doze off · in the nick of time · leak · put off · small talk</div>
<div style="font-size:8.7pt">{twocol(vcl, 5)}</div>
{sub("B", "Watch out! Choose the correct words.", "4 min")}
<ol style="line-height:1.75;font-size:8.9pt;margin:0;columns:2;column-gap:5mm">{cho(ff)}</ol>
<div class="box sand"><h4>YOUR WORD BANK</h4>Choose five words from Units 11–19 that you want to use more. Write a personal sentence with each one in your notebook.</div>""",
        22, """<ol><li>A: after each word, ask a personal question: <i>When did you last doze off? What chore do you put off?</i></li>
<li>B: these come from the WATCH OUT boxes of the units.</li></ol>""")

    d1 = [("Rita", "Danny, you seem <u>to forgot</u> my birthday."), ("Danny", "I <u>did sent</u> a present, Mom! It should arrive <u>until</u> Friday."),
          ("Rita", "And is your new bedroom bigger than the old one?"), ("Danny", "It's <u>two times more</u> big. Come and see it."),
          ("Rita", "I'd love <u>to</u>.")]
    d2 = [("Fernanda", "The tour is <u>about to start</u>."), ("Bruno", "Already? I regret <u>to have not had</u> lunch."),
          ("Fernanda", "Did you rest <u>during</u> the break?"), ("Bruno", "I was <u>strongly</u> asleep. <u>During</u> I was sleeping, someone took my hat."),
          ("Fernanda", "The man <u>stood</u> by the door has it.")]
    def dlg(ls):
        return "<br>".join(f"<b>{n}:</b> {t}" for n, t in ls)
    b.page(f"""{sec(6, "Pronunciation and social English", "8 min")}
{audiocard(["R2.2", "R2.3"])}
{sub("A", "Dictation. Listen and write the six sentences. Notice the linking and weak forms: due_to, to_have, we'd_have, as_good_as.", "4 min", "R2.2")}
<ol style="font-size:8.8pt;margin:0;line-height:1.3">{"".join(f"<li>{R(s) if T else '<div class=wline></div>'}</li>" for s in S12)}</ol>
{sub("B", "Each dialogue has mistakes (underlined; some underlined parts are correct). Correct them. Then listen and check.", "4 min", "R2.3")}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 1</b><br>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 2</b><br>{dlg(d2)}</div></div>
<p class="small">{R("1: to have forgotten · did send · by · twice as · to ✓ — 2: about to start ✓ · not having had · during ✓ · fast · While · standing")}</p>""",
        28, """<ol><li>A: the track has a 6-second pause after each sentence; pause more if needed.</li>
<li>B: then act out the dialogues; change roles and details.</li></ol>""")

    b.page(f"""{sec(7, "Speaking: long turn and role-play", "9 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE FROM UNITS 11–19</h4>
<table style="margin:0;font-size:8.4pt"><tr><th>small talk</th><th>insisting and apologizing</th><th>complaining</th><th>comparing</th></tr>
<tr><td><i>So do I. · Is it? · I'd love to.</i></td><td><i>I did tell you. · I'm sorry not to have called.</i></td><td><i>I'm afraid there's a problem. · Could you send someone by Friday?</i></td><td><i>It's nowhere near as… · It's by far the…</i></td></tr></table></div>
{sub("A", "Long turn. Choose one card. Prepare for one minute, then talk for two minutes.", "5 min")}
<div style="display:flex;gap:2mm;font-size:8.5pt;margin:.5mm 0">
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 1: My home</b><br>where you live · how it compares with an old home · a problem you had · what makes it yours</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 2: A busy week</b><br>what you are due to do · what you have put off · how you sleep · something you regret not having done</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 3: Money</b><br>saver or spender · what you are saving for · what you would do, were you rich · advice for a student</div></div>
{sub("B", "Role-play. You are at a housewarming party. Your teacher is a guest you don't know. Make small talk, compare homes, mention a problem and say goodbye. Change roles.", "4 min")}
<p style="margin:.3mm 0;font-size:8.6pt">{R("Teacher's card: you have just moved too. Your flat has a leak and your landlord doesn't answer. Use echo questions and short answers, and insist on something (I do know…).") if T else ""}</p>""",
        28, """<ol><li>A: let the student choose; note mistakes for the reflection on page 8. Fluency option (3-2-1): the same talk in 2 minutes, then in 1 minute.</li>
<li>B: combines Units 12, 17, 18 and 19.</li></ol>""")

    ck = [("11", "I can talk about plans and things that are just about to happen."), ("12", "I can keep small talk going with short answers."),
          ("13", "I can talk about sleep and make opinions stronger or softer."), ("14", "I can admit, deny and regret what I have done."),
          ("15", "I can say exactly when and how long."), ("16", "I can discuss money and set conditions."),
          ("17", "I can describe places and people concisely."), ("18", "I can report problems at home and insist politely."), ("19", "I can compare places precisely.")]
    ckr = "".join(f"<tr><td><b>Unit {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in ck)
    b.page(f"""{sec(8, "Reflect and homework", "4 min")}
{sub("A", "How are you doing? Check one box for each line.", "1 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:15mm"></th><th>In English…</th><th style="width:15mm">Easy!</th><th style="width:15mm">Sometimes</th><th style="width:15mm">Not yet</th></tr>{ckr}</table>
{sub("B", "What can you do now that you couldn't do in Review 1? Which mistake do you still make? What are your two goals for the next block?", "2 min")}
{lines(3)}
{sub("C", "Homework: writing (150–200 words)", "1 min")}
<p style="margin:.3mm 0"><b>An email of advice.</b> A friend is leaving home for the first time. Write an email with advice about money, finding a place and dealing with problems. Use at least five of these: <i>Should you… · provided · by · where · I did · nowhere near · You're bound to…</i></p>
{lines(6)}""",
        22, """<p>Check organization (greeting, one paragraph per topic, closing) and the informal but careful register. Use the "Not yet" lines and the student's two goals to plan the next block. Next class: Unit 21, Discussing opinions.</p>""")

    def scr(lst):
        return "<br>".join(f"<b>{n}:</b> {t}" if n != "Narrator" else f"<i>{t}</i>" for n, t in lst)
    b.extra("Audio scripts", f"""
{sub("R2.1", "The first dinner (natural and slow)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(SCRIPT)}</p>
{sub("R2.2", "Dictation: linking and weak forms (6-second pauses)")}
<p style="font-size:8.6pt">{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S12))}</p>
{sub("R2.3", "Two dialogues (correct versions)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 20 - Review 2")
