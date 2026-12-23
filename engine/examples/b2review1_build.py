# Speak! Independence B2 - Review 1 (Units 01-09), all English - review format (8 pages)
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"), os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
_se.SERIES = "Independence"
setup(band="B2 · REVIEW 1", audio_json="audio_b2-review-1.json", img_dir="img")

PHOTOS = [("A", "a toucan", "Unit 04"), ("B", "a handshake", "Unit 01"), ("C", "a waterfall", "Unit 06"), ("D", "a video call", "Unit 08"),
          ("E", "a skyscraper", "Unit 03"), ("F", "a hammock", "Unit 07"), ("G", "a cobbled street", "Unit 05"), ("H", "a group of friends", "Unit 02")]
_r = json.load(open("roteiro.json"))["units"]["b2-review-1"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["R1.1 The photo wall"].split("\n")]
S12 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["R1.2 Dictation: linking and weak forms"].split("\n")]
S13 = [tuple(x.split(": ", 1)) for x in _r["R1.3 Dialogues"].split("\n")]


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

    cover = cover_html(T, "LEVEL B2 · REVIEW 1", "Review 1", "Units 01–09 · <b>relatives · perfect tenses · passive · quantifiers · wish · participle clauses</b>",
                       [("YOU CAN", "check what you learned in Units 01–09 and see how far you have come"),
                        ("LANGUAGE", "Haven't we met? · with whom · have been -ing · to be explored · very few · warm-hearted · If only… · Having done…"),
                        ("PRONUNCIATION", "linking and weak forms: have been, had called, having finished")])
    b.page(f"""{sec(1, "Warm-up: photo memory", "6 min")}
{sub("A", "One photo from each unit. Write the word. Then say one sentence about it with the language of that unit.", "6 min")}
<div class="bank">a cobbled street · a group of friends · a hammock · a handshake · a skyscraper · a toucan · a video call · a waterfall</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Example:</b> a toucan → <i>By the end of the trip, we had been looking for toucans for a week.</i></p>""",
        25, """<p>Push each unit's language: negative and subject questions (01); <i>with whom, whose</i> (02); <i>has changed, had been</i> (03); <i>will have been -ing</i> (04); <i>deserves to be seen</i> (05); <i>very few, hardly any</i> (06); compound adjectives (07); <i>I wish / if only</i> (08). Unit 09 is in the listening.</p>""", cover=cover)

    b.extra("Review overview · 60 min", """
<table><tr><th>Stage</th><th>Time</th><th>Units</th><th>SB page</th></tr>
<tr><td>1 Warm-up: photo memory</td><td>6 min</td><td>01–08</td><td>1</td></tr>
<tr><td>2 Listening: the photo wall</td><td>10 min</td><td>01–09</td><td>2</td></tr>
<tr><td>3 Grammar 1: questions, relatives, perfect tenses, passive forms</td><td>8 min</td><td>01–05</td><td>3</td></tr>
<tr><td>4 Grammar 2: correct Danny's email</td><td>8 min</td><td>06–09</td><td>4</td></tr>
<tr><td>5 Vocabulary and word choice</td><td>7 min</td><td>01–09</td><td>5</td></tr>
<tr><td>6 Pronunciation and social English</td><td>8 min</td><td>01–09</td><td>6</td></tr>
<tr><td>7 Speaking: long turn and role-play</td><td>9 min</td><td>01–09</td><td>7</td></tr>
<tr><td>8 Reflect and homework</td><td>4 min</td><td>01–09</td><td>8</td></tr></table>
<div class="box"><h4>HOW THIS GUIDE WORKS</h4>Every page looks like the Student Book page with the same number. Your notes are in the <b>yellow box</b>; <span class="red">answers in red</span> are not in the Student Book. This is a review: don't teach everything again. Let the student work, then focus on the mistakes that come back. The Grammar reference pages of Units 01–09 are useful here.</div>
<div class="box sand"><h4>THE STORY SO FAR</h4>A Sunday in the hostel kitchen. Mrs. Lima has cleared a wall and everyone may choose one photo. Danny picks the river where they slept in hammocks on the Amazon trip (taken on his phone: don't tell Seu Antônio). Nadia picks the flower seller from the photo walk. Bruno picks the whole hostel on the steps (by December he will have been trying to get it for a whole year). Mrs. Lima is in very few photos because she is always holding the camera; Danny takes one of her in her apron, Pipoca jumps in front, and that photo goes on the wall.</div>
<div class="box"><h4>THE TOP 5 MISTAKES TO WATCH</h4>1. <i>Who did call you?</i> → <b>Who called you?</b>; <i>the friend who I went with him</i> → <b>the friend with whom I went</b>. 2. <i>I live here since January</i> → <b>I've been living</b>. 3. <i>It needs to check</i> → <b>to be checked</b>; <i>a little hours</i> → <b>a few hours</b>. 4. <i>warm-heart</i> → <b>warm-hearted</b>; <i>I wish I didn't say it</i> → <b>hadn't said</b>. 5. <i>Having took</i> → <b>Having taken</b>.</div>
<div class="box"><h4>AUDIO</h4>Track R1.1 The photo wall (natural and slow) · Track R1.2 Dictation: linking and weak forms (6-second pauses) · Track R1.3 Two dialogues (correct versions)</div>""")

    topics = [("choosing one photo", True), ("the river trip", True), ("the flower seller", True), ("Bruno's group photo", True), ("Danny's new apartment", False),
              ("Mrs. Lima behind the camera", True), ("an apron", True), ("Pipoca", True), ("Seu Antônio", True)]
    tl = " &nbsp; ".join(f"☐ {t}{(' ' + R('✓')) if ok else ''}" for t, ok in topics)
    tf = [("Each person can put two photos on the wall.", "F: only one."), ("Danny took the river photo on his phone.", "T"),
          ("Bruno thinks the flower seller photo is very sharp.", "F: a bit out of focus."), ("Bruno has chosen a photo with everyone in it.", "T"),
          ("Mrs. Lima was ready to have her photo taken.", "F: she was in her apron."), ("The dog spoiled the picture, so they didn't use it.", "F: it goes on the wall.")]
    tfl = [f'<li value="{i+1}">{s} <b>T / F</b> {R(a)}</li>' for i, (s, a) in enumerate(tf)]
    find = [("a negative question (01)", "Haven't you seen how many I've got? · Didn't you take that on your phone?"), ("whose / with whom (02)", "the people I live with whose pictures matter"),
            ("future perfect continuous (04)", "By December I'll have been trying to get this picture for a whole year."), ("a passive infinitive (05)", "It's meant to be looked at…"),
            ("a quantifier (06)", "There are very few photos with Mrs. Lima."), ("a compound adjective (07)", "a warm-hearted person"),
            ("if only / wish (08)", "If only I had done my hair. · I wish you boys would learn."), ("a perfect participle clause (09)", "Having lost most of my film…")]
    fl = "".join(f"<li>{x} {R(y)}</li>" for x, y in find)
    b.page(f"""{sec(2, "Listening: the photo wall", "10 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0">Sunday afternoon at the hostel. Mrs. Lima has cleared a big wall in the kitchen, and Danny, Bruno and Nadia are there.</p>
{audiocard(["R1.1 · NATURAL", "R1.1 · SLOW"])}</div><div style="width:40mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo('I')}" style="width:40mm;height:24mm;object-fit:cover;display:block"></div></div>
{sub("A", "Listen at natural speed. Which topics do they talk about? Check eight. One topic is extra.", "2 min", "R1.1")}
<p style="font-weight:600;font-size:8.8pt;line-height:1.6">{tl}</p>
{sub("B", "Listen again. True (T) or false (F)? Correct the false sentences.", "4 min")}
<div style="font-size:8.6pt">{twocol(tfl, 3)}</div>
{sub("C", "Find one example in the dialogue of each form.", "4 min")}
<ol style="font-size:8.4pt;line-height:1.5;margin:0">{fl}</ol>""",
        20, """<p>A: the extra topic is Danny's new apartment (he hasn't moved yet). C: let the student read the script (last page of this guide) or play the slow version and pause. Ask: <i>Which photo would you put on the wall, and why?</i></p>""")

    q = [(["Who called", "Who did call"], "Who called", "", " you last night?"), (["Didn't you", "Don't you"], "Didn't you", "", " go to Paraty last weekend?"),
         (["with whom", "with who"], "with whom", "She's the friend", " I travelled."), (["whose", "who his"], "whose", "He's a guide", " podcast is famous.")]
    pf = [(["have lived", "live"], "have lived", "I", " here since 2024."), (["had already left", "already left"], "had already left", "When we arrived, the boat", "."),
          (["will have been working", "will be working"], "will have been working", "By June I", " here for a year.")]
    pas = [("Somebody should visit that village. (That village deserves…)", "That village deserves to be visited."),
           ("I hate it when people rush me. (I hate…)", "I hate being rushed."),
           ("They haven't explored the cave yet. (The cave has still…)", "The cave has still to be explored.")]
    b.page(f"""{sec(3, "Grammar 1: Units 01–05", "8 min")}
{sub("A", "Units 01 and 02. Choose.", "2 min")}
<ol style="line-height:1.75;font-size:8.8pt;margin:0">{cho(q)}</ol>
{sub("B", "Units 03 and 04. Choose.", "2 min")}
<ol style="line-height:1.75;font-size:8.8pt;margin:0">{cho(pf)}</ol>
{sub("C", "Unit 05. Rewrite with a passive infinitive or gerund.", "4 min")}
<ol style="line-height:1.9;font-size:8.8pt;margin:0">{rw(pas, 70)}</ol>
<div class="box sand"><h4>REMEMBER</h4>subject question: no <i>did</i> · preposition + <b>whom / which</b>; <b>whose</b> = possession · <b>present perfect</b> = up to now; <b>past perfect</b> = before another past action; <b>will have been -ing</b> = duration up to a future point · <b>to be</b> + past participle / <b>being</b> + past participle.</div>""",
        28, """<ol><li>Ask the student to explain each choice and to say one personal example after each section: <i>By December I'll have been…</i></li></ol>""")

    errs = [("very few", "very few"), ("a little", "a few"), ("warm-heart", "warm-hearted"), ("unpatient", "impatient"),
            ("didn't buy", "hadn't bought"), ("would have", "had"), ("Having took", "Having taken"), ("Having been told", "Having been told")]
    def e(i):
        w, c = errs[i]
        return f"<u>{w}</u>" + (f" {R('→ ' + c)}" if T and w != c else (f" {R('✓')}" if T else ""))
    b.page(f"""{sec(4, "Grammar 2: Units 06–09", "8 min")}
{sub("A", "Danny writes to Rita. Eight words or phrases are underlined. Six are wrong. Correct them.", "6 min")}
<div class="box" style="line-height:1.95;font-size:9pt">Hi Mom! Sorry, I've had {e(0)} free evenings lately, but I have {e(1)} minutes now. Mrs. Lima is as {e(2)} as ever, although she gets {e(3)} when we're late for dinner. I wish I {e(4)} that cheap camera, and I wish I {e(5)} more money. {e(6)} hundreds of pictures on my phone, I chose one for the kitchen wall. {e(7)} to choose only one, I nearly gave up! Love, Danny</div>
{sub("B", "Units 06–09. Complete the sentences so they are true for you. Then tell your teacher.", "2 min")}
<ol style="line-height:1.35;font-size:8.9pt;margin:0"><li>There's hardly any…<div class="wline"></div></li><li>I'd describe myself as a…-…ed person.<div class="wline"></div></li><li>If only I had…<div class="wline"></div></li><li>Having finished work, I usually…<div class="wline"></div></li></ol>
<div class="box sand"><h4>REMEMBER</h4><b>a few / very few</b> + countable; <b>a little / hardly any</b> + uncountable · compound adjectives: <i>-hearted, -headed</i> · regret: <b>wish</b> + past perfect; present wish: <b>wish</b> + past simple · <b>Having</b> + past participle; <b>Having been</b> + past participle (passive).</div>""",
        22, """<ol><li>A: phrases 1 (<i>very few</i>) and 8 (<i>Having been told</i>) are correct.</li>
<li>B: correct with the student, then ask follow-up questions in the same structures.</li></ol>""")

    vw = [("meet someone by chance", "bump into"), ("so big that you can't recognize it", "beyond recognition"), ("animals in danger of disappearing", "endangered species"),
          ("a place you really have to visit", "a must-see"), ("a long period without rain", "a drought"), ("clever and funny with words", "witty"),
          ("extremely happy", "over the moon"), ("not clear or sharp", "out of focus"), ("very unhappy", "miserable")]
    order = [4, 7, 0, 6, 1, 8, 3, 5, 2]
    vcl = [f'<li value="{k+1}">{vw[i][0]} → {A(vw[i][1], "min-width:24mm")}</li>' for k, i in enumerate(order)]
    ff = [(["Who called", "Who did call"], "Who called", "", " you?"), (["beyond recognition", "beyond recognize"], "beyond recognition", "The city has changed", "."),
          (["wildlife", "wildlifes"], "wildlife", "Brazil has amazing", "."), (["being rushed", "to be rushing"], "being rushed", "I don't like", "."),
          (["the whole day", "the all day"], "the whole day", "We spent", " outside."), (["confidence", "confident"], "confidence", "I'd like more", "."),
          (["absolutely", "very"], "absolutely", "I was", " furious."), (["took", "made"], "took", "I", " a lot of photos.")]
    b.page(f"""{sec(5, "Vocabulary and word choice", "7 min")}
{sub("A", "Units 01–09. Write the word or phrase.", "3 min")}
<div class="bank">a drought · a must-see · beyond recognition · bump into · endangered species · miserable · out of focus · over the moon · witty</div>
<div style="font-size:8.7pt">{twocol(vcl, 5)}</div>
{sub("B", "Watch out! Choose the correct words.", "4 min")}
<ol style="line-height:1.75;font-size:8.9pt;margin:0;columns:2;column-gap:5mm">{cho(ff)}</ol>
<div class="box sand"><h4>YOUR WORD BANK</h4>Choose five words from Units 01–09 that you want to use more. Write a personal sentence with each one in your notebook.</div>""",
        22, """<ol><li>A: after each word, ask a personal question: <i>Who did you last bump into? What is a must-see in your city?</i></li>
<li>B: these come from the WATCH OUT boxes of the units.</li></ol>""")

    d1 = [("Rita", "Honey, <u>don't you said</u> you were going to send me a photo?"), ("Danny", "I did, Mom. I wish I <u>sent</u> it yesterday. I'm sorry."),
          ("Rita", "And <u>who took</u> this one? It's beautiful."), ("Danny", "Nadia did. She's the friend <u>with who</u> I went on the photo walk."),
          ("Rita", "By Christmas, you'll <u>be living</u> there for almost two years. I can't believe it.")]
    d2 = [("Nadia", "Bruno, have you finished the article?"), ("Bruno", "Not yet. I'<u>m writing</u> it since this morning."),
          ("Nadia", "There are only <u>a few</u> hours left."), ("Bruno", "I know. <u>Having saw</u> the deadline, I panicked. It needs <u>to check</u>, too."),
          ("Nadia", "Don't worry. You're a very <u>hard-working</u> person when you want to be.")]
    def dlg(ls):
        return "<br>".join(f"<b>{n}:</b> {t}" for n, t in ls)
    b.page(f"""{sec(6, "Pronunciation and social English", "8 min")}
{audiocard(["R1.2", "R1.3"])}
{sub("A", "Dictation. Listen and write the six sentences. Notice the weak forms: have_been /bɪn/, I'll_have, I'd, having_finished.", "4 min", "R1.2")}
<ol style="font-size:8.8pt;margin:0;line-height:1.3">{"".join(f"<li>{R(s) if T else '<div class=wline></div>'}</li>" for s in S12)}</ol>
{sub("B", "Each dialogue has mistakes (underlined; some underlined parts are correct). Correct them. Then listen and check.", "4 min", "R1.3")}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 1</b><br>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 2</b><br>{dlg(d2)}</div></div>
<p class="small">{R("1: didn't you say · had sent · who took ✓ · with whom · have been living — 2: 've been writing · a few ✓ · Having seen · to be checked · hard-working ✓")}</p>""",
        28, """<ol><li>A: the track has a 6-second pause after each sentence; pause more if needed.</li>
<li>B: then act out the dialogues; change roles and details.</li></ol>""")

    b.page(f"""{sec(7, "Speaking: long turn and role-play", "9 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE FROM UNITS 01–09</h4>
<table style="margin:0;font-size:8.4pt"><tr><th>meeting and leaving</th><th>reacting</th><th>regrets</th><th>telling a story</th></tr>
<tr><td><i>Haven't we met before? · I've heard a lot about you. · I should be going.</i></td><td><i>I'm over the moon for you! · I have mixed feelings about it.</i></td><td><i>I wish I had… · If only I'd known…</i></td><td><i>Having arrived… · By then we had been… · …, which was amazing.</i></td></tr></table></div>
{sub("A", "Long turn. Choose one card. Prepare for one minute, then talk for two minutes.", "5 min")}
<div style="display:flex;gap:2mm;font-size:8.5pt;margin:.5mm 0">
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 1: My photo for the wall</b><br>which photo · where and when you took it · who is in it · why it matters to you</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 2: People in my life</b><br>a friend you grew up with · their personality · how your friendship has changed · something you wish you had told them</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 3: A natural place</b><br>a must-see in your country · what you can find there · the wildlife · what should be protected</div></div>
{sub("B", "Role-play. You bump into an old classmate (your teacher) at a photo exhibition. Greet them, catch up on the last five years, talk about one regret and say goodbye politely. Change roles.", "4 min")}
<p style="margin:.3mm 0;font-size:8.6pt">{R("Teacher's card: you have changed jobs, moved to another city and taken up photography. Ask negative questions (Didn't you want to be a doctor?), react with feelings, and try to leave twice before you really go.") if T else ""}</p>""",
        28, """<ol><li>A: let the student choose; note mistakes for the reflection on page 8. Fluency option (3-2-1): the same talk in 2 minutes, then in 1 minute.</li>
<li>B: combines Units 01, 02, 03 and 08.</li></ol>""")

    ck = [("01", "I can meet people, keep a conversation going and say goodbye politely."), ("02", "I can talk about friendships and give precise information about people."),
          ("03", "I can describe how places and habits have changed."), ("04", "I can talk about wildlife and how long things will have been happening."),
          ("05", "I can recommend places to visit and write a review."), ("06", "I can talk about nature and extreme weather and say how much or how many."),
          ("07", "I can describe personality with precision."), ("08", "I can talk about feelings and regrets."), ("09", "I can talk about photos and link actions with Having done…")]
    ckr = "".join(f"<tr><td><b>Unit {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in ck)
    b.page(f"""{sec(8, "Reflect and homework", "4 min")}
{sub("A", "How are you doing? Check one box for each line.", "1 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:15mm"></th><th>In English…</th><th style="width:15mm">Easy!</th><th style="width:15mm">Sometimes</th><th style="width:15mm">Not yet</th></tr>{ckr}</table>
{sub("B", "Your first B2 block. What can you do now that you couldn't do before? Which mistake do you still make? What are your two goals for the next block?", "2 min")}
{lines(3)}
{sub("C", "Homework: writing (150–200 words)", "1 min")}
<p style="margin:.3mm 0"><b>A progress report.</b> Your school wants to know how your course is going. Write a short report with headings: <i>Introduction · What I can do now · What is still difficult · Recommendations</i>. Use at least five of these: <i>have improved · have been studying · need to be + past participle · a few / very few · I wish · Having finished… · by the end of the year I'll have…</i></p>
{lines(6)}""",
        22, """<p>A report is a typical B2 genre: check the headings, the neutral-formal register and the recommendations. Use the "Not yet" lines and the student's two goals to plan the next block. Next class: Unit 11, Work.</p>""")

    def scr(lst):
        return "<br>".join(f"<b>{n}:</b> {t}" if n != "Narrator" else f"<i>{t}</i>" for n, t in lst)
    b.extra("Audio scripts", f"""
{sub("R1.1", "The photo wall (natural and slow)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(SCRIPT)}</p>
{sub("R1.2", "Dictation: linking and weak forms (6-second pauses)")}
<p style="font-size:8.6pt">{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S12))}</p>
{sub("R1.3", "Two dialogues (correct versions)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 10 - Review 1")
