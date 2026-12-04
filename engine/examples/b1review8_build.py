# Speak! Progress B1 - Review 8 (Units 71-79), all English - B1 review format (8 pages)
import sys, os, json
_h = os.path.dirname(os.path.abspath(__file__))
for _d in ("/home/claude/speak-audio/engine", os.path.join(_h, "..", "speak-audio", "engine"), os.path.join(_h, "..", "..", "speak-audio", "engine"), os.path.join(_h, "..")):
    if os.path.exists(os.path.join(_d, "speak_engine.py")):
        sys.path.insert(0, _d); break
import speak_engine as _se
from speak_engine import *
_se.SERIES = "Progress"
setup(band="B1 · REVIEW 8", audio_json="audio_b1-review-8.json", img_dir="img")

PHOTOS = [("A", "a hammock", "Unit 71"), ("B", "a tablet", "Unit 72"), ("C", "a remote control", "Unit 73"), ("D", "a band", "Unit 74"),
          ("E", "flashcards", "Unit 75"), ("F", "a steak", "Unit 76"), ("G", "sneakers", "Unit 77"), ("H", "ice skates", "Unit 78")]
_r = json.load(open("roteiro.json"))["units"]["b1-review-8"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["R8.1 New Year's Eve at the hostel"].split("\n")]
S82 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["R8.2 Dictation: linking and weak forms"].split("\n")]
S83 = [tuple(x.split(": ", 1)) for x in _r["R8.3 Dialogues"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def lines(n):
        return '<div class="wline"></div>' * n

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B1 · REVIEW 8", "Review 8", "Units 71–79 · <b>verb patterns · -ever words · clefts · I'd rather · mixed conditionals · need · contrast · phrasal verbs</b>",
                       [("YOU CAN", "check what you learned in Units 71–79 and look back at your B1 year"),
                        ("LANGUAGE", "stop / remember / try + to or -ing · whatever · What I love is… · I'd rather you didn't · it's time · If I had…, I'd… now · kind of · need to · whereas · unlike · run out of"),
                        ("PRONUNCIATION", "linking and weak forms: remember_to, rather_you, hadn't_come, looking forward to")])
    b.page(f"""{sec(1, "Warm-up: photo memory", "6 min")}
{sub("A", "One photo from each unit. Write the word. Then say one sentence about it with the language of that unit.", "6 min")}
<div class="bank">a band · a hammock · a remote control · a steak · a tablet · flashcards · ice skates · sneakers</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Example:</b> a hammock → <i>Danny stopped reading the steakhouse reviews to look at hammocks in the Amazon.</i></p>""",
    25, """<p>Photos A–H come from Units 71–78 (Unit 79 is in the listening). Push each unit's language: <i>stop / remember / try</i> + to or -ing (71); <i>whatever, whenever, keep -ing</i> (72); clefts <i>What I love is…</i> (73); <i>I'd rather you didn't, it's time</i> (74); mixed conditionals (75); vague language and <i>say / tell</i> (76); <i>need to / don't need to</i> and US vs UK words (77); <i>whereas, unlike, compared with</i> (78).</p>""", cover=cover)

    b.extra("Review overview · 60 min", """
<table><tr><th>Stage</th><th>Time</th><th>Units</th><th>SB page</th></tr>
<tr><td>1 Warm-up: photo memory</td><td>6 min</td><td>71–78</td><td>1</td></tr>
<tr><td>2 Listening: New Year's Eve at the hostel</td><td>10 min</td><td>71–79</td><td>2</td></tr>
<tr><td>3 Grammar 1: verb patterns, -ever, clefts, I'd rather, mixed conditionals</td><td>8 min</td><td>71–75</td><td>3</td></tr>
<tr><td>4 Grammar 2: correct Carol's message</td><td>8 min</td><td>76–79</td><td>4</td></tr>
<tr><td>5 Vocabulary and word choice</td><td>7 min</td><td>71–79</td><td>5</td></tr>
<tr><td>6 Pronunciation and social English</td><td>8 min</td><td>72–79</td><td>6</td></tr>
<tr><td>7 Speaking: long turn and role-play</td><td>9 min</td><td>71–79</td><td>7</td></tr>
<tr><td>8 Reflect and homework</td><td>4 min</td><td>71–79</td><td>8</td></tr></table>
<div class="box"><h4>HOW THIS GUIDE WORKS</h4>Every page looks like the Student Book page with the same number. Your notes are in the <b>yellow box</b>; <span class="red">answers in red</span> are not in the Student Book. This is a review: don't teach everything again. Let the student work, then focus on the mistakes that come back. The Grammar reference pages of Units 71–79 are useful here. This review closes B1 Progress: page 8 looks back at the whole level.</div>
<div class="box sand"><h4>THE STORY SO FAR</h4>New Year's Eve at the hostel, everyone in white: Mrs. Lima (Vindemiatrix), Danny (Puck), Bruno (Fenrir), Ana (Neural2-F), Carol (Leda) and Rafa (Umbriel). Mrs. Lima: <i>Sit wherever you like</i> (72). Carol brought cookies; she <i>didn't need to</i> (77). Bruno: <i>remember to take the photo… try not to cut off Mrs. Lima's head</i> (71, 69). Mrs. Lima: <i>I'd rather you didn't post my photos online</i>; Uncle Beto posts everything and sends a voice message (74, 76). Ana: <i>What I love about New Year's Eve here is…</i>; <i>Unlike Christmas…</i> (73, 78). Rafa's band finally plays for a real audience (74). Carol: <i>Compared with Orlando…</i> (78). Danny has booked his Amazon trip for February (ten days on a river boat, a hammock); Bruno: <i>It's about time you went!</i> (74); Danny: <i>If I hadn't come to Brazil, I wouldn't speak Portuguese now</i> (75); maybe back to Chicago <i>in May or so</i> (76); <i>whatever I decide, I'm looking forward to next year</i> (72, 79); <i>Did we run out of cake?</i> (79). Dialogues: Hannah checks out (77, 78); Uncle Beto's phone keeps turning off (72, 74). There are no real-world facts in this review.</div>
<div class="box"><h4>THE TOP 5 MISTAKES TO WATCH</h4>1. <i>Remember locking the door</i> (future) → <b>Remember to lock</b>; <i>What I press, nothing happens</i> → <b>Whatever</b>. 2. <i>What I love it is the music</i> → <b>What I love is</b>; <i>I'd rather you don't</i> → <b>didn't</b>. 3. <i>If I studied more, I'd speak better now</i> (past) → <b>If I had studied</b>. 4. <i>Ana said me</i> → <b>told me</b>; <i>You mustn't bring a coat</i> (not necessary) → <b>don't need to</b>. 5. <i>Different of you</i> → <b>Unlike you</b>; <i>looking forward to see</i> → <b>seeing</b>; <i>ran out the cake</i> → <b>ran out of</b>.</div>
<div class="box"><h4>AUDIO</h4>Track R8.1 New Year's Eve at the hostel (natural and slow) · Track R8.2 Dictation: linking and weak forms (6-second pauses) · Track R8.3 Two dialogues (correct versions; Hannah and Uncle Beto)</div>""")

    # Page 2 - Listening
    topics = [("the photo at midnight", True), ("photos online", True), ("Uncle Beto", True), ("Rafa's band", True), ("Danny's Amazon trip", True),
              ("Lourdes's tablet", False), ("Danny's Portuguese", True), ("going back to Chicago", True), ("cake", True)]
    tl = " &nbsp; ".join(f"☐ {t}{(' ' + R('✓')) if ok else ''}" for t, ok in topics)
    tf = [("Carol needed to bring food.", "F: she didn't need to."), ("Mrs. Lima doesn't want her photos online.", "T"),
          ("Uncle Beto is at the party.", "F: he sent a voice message."), ("Danny's Amazon trip is in February.", "T"),
          ("Danny has decided to go back to Chicago in May.", "F: maybe; he doesn't know yet."), ("They ran out of cake.", "F: \"Never!\"")]
    tfl = [f'<li value="{i+1}">{s} <b>T / F</b> {R(a)}</li>' for i, (s, a) in enumerate(tf)]
    find = [("remember / try + to (71)", "remember to take the photo… try not to cut off…"), ("-ever words / keep -ing (72)", "Sit wherever you like. · Whatever I decide… · My mom keeps asking."),
            ("a cleft sentence (73)", "What I love about New Year's Eve here is…"), ("I'd rather / it's time + past (74)", "I'd rather you didn't post… · It's about time you went!"),
            ("a mixed conditional (75)", "If I hadn't come to Brazil, I wouldn't speak Portuguese now."), ("vague language (76)", "Maybe in May or so."),
            ("didn't need to (77)", "You didn't need to, but thank you!"), ("unlike / compared with (78)", "Unlike Christmas… · Compared with Orlando…"),
            ("three-part phrasal verbs (79)", "I'm really looking forward to next year. · Did we run out of cake?")]
    fl = "".join(f"<li>{x} {R(y)}</li>" for x, y in find)
    b.page(f"""{sec(2, "Listening: New Year's Eve at the hostel", "10 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0">It's New Year's Eve. Everyone is at the hostel, wearing white: Mrs. Lima, Danny, Bruno, Ana, Carol and Rafa. Pipoca is wearing a white ribbon.</p>
{audiocard(["R8.1 · NATURAL", "R8.1 · SLOW"])}</div><div style="width:40mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo('I')}" style="width:40mm;height:24mm;object-fit:cover;display:block"></div></div>
{sub("A", "Listen at natural speed. Which topics do they talk about? Check eight. One topic is extra.", "2 min", "R8.1")}
<p style="font-weight:600;font-size:8.8pt;line-height:1.6">{tl}</p>
{sub("B", "Listen again. True (T) or false (F)? Correct the false sentences.", "4 min")}
<div style="font-size:8.6pt">{twocol(tfl, 3)}</div>
{sub("C", "Find one example in the dialogue of each form. Use the audio script or listen again.", "4 min")}
<ol style="font-size:8.4pt;line-height:1.35;margin:0">{fl}</ol>""",
    20, """<p>A: the extra topic is <i>Lourdes's tablet</i> (Unit 72). Danny's Amazon dream started in Unit 62; he has finally booked the trip. C: let the student read the script (last page of this guide) or play the slow version and pause. Ask: <i>What do you love about New Year's Eve? What are you looking forward to next year?</i></p>""")

    # Page 3 - Grammar 1
    def cho(items):
        return "".join(f"<li>{a} {ch(o, r_)}{e}</li>" for o, r_, a, e in items)
    vp = [(["to take", "taking"], "to take", "Remember", " the photo at midnight."), (["to look", "looking"], "to look", "Danny stopped", " at an ad for hammocks.")]
    ev = [(["Whatever", "What"], "Whatever", "", " I press, nothing happens."), (["wherever", "where"], "wherever", "Sit", " you like.")]
    cf = [("I love the music. (What…)", "What I love is the music."), ("Bruno can't stand slow TV. (What… is…)", "What Bruno can't stand is slow TV.")]
    cfl = "".join(f'<li><i>{d}</i> {A(i, "min-width:50mm")}</li>' for d, i in cf)
    rt = [(["didn't", "don't"], "didn't", "I'd rather you", " post my photos online."), (["went", "go"], "went", "It's about time you", " to the Amazon!")]
    mc = [("Danny came to Brazil, so he speaks Portuguese now. (If he hadn't…)", "If he hadn't come to Brazil, he wouldn't speak Portuguese now."),
          ("Carol didn't study at school, so she isn't fluent now. (If she had…)", "If she had studied at school, she would be fluent now.")]
    mcl = "".join(f'<li><i>{d}</i> {A(i, "min-width:60mm")}</li>' for d, i in mc)
    b.page(f"""{sec(3, "Grammar 1: Units 71–75", "8 min")}
{sub("A", "Unit 71. Choose.", "1 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{cho(vp)}</ol>
{sub("B", "Unit 72. Choose.", "1 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{cho(ev)}</ol>
{sub("C", "Unit 73. Rewrite with the words in brackets.", "2 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{cfl}</ol>
{sub("D", "Unit 74. Choose.", "1 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{cho(rt)}</ol>
{sub("E", "Unit 75. Rewrite with the words in brackets.", "2 min")}
<ol style="line-height:1.7;font-size:8.8pt;margin:0">{mcl}</ol>
<div class="box sand"><h4>REMEMBER</h4><b>remember / forget to</b> = future duty; <b>remember -ing</b> = a memory; <b>stop to</b> = stop in order to; <b>stop -ing</b> = finish · <b>whatever / wherever / whenever</b> = it doesn't matter what / where / when · <b>What I love is…</b> (no <i>it</i>) · <b>I'd rather</b> + person + <b>past</b>; <b>it's (about) time</b> + person + <b>past</b> · mixed conditional: <b>If</b> + past perfect, <b>would</b> + base form + <b>now</b>.</div>""",
    28, """<ol><li>A–E: ask the student to explain each choice. In A2, <i>stopped looking</i> is possible but means something different (he finished looking).</li>
<li>After each section, ask one personal question with the same form: <i>What do you always forget to do? What I love about weekends is…? If you hadn't started English, what would be different now?</i></li></ol>""")

    # Page 4 - Grammar 2
    errs = [("didn't need bring", "didn't need to bring"), ("or so", "or so"), ("Different of", "Unlike"), ("unlike in Chicago it's snowing", "whereas in Chicago it's snowing"),
            ("Ana said me", "Ana told me"), ("looking forward to see", "looking forward to seeing"), ("ran out the", "ran out of"), ("catch up you", "catch up with you")]
    def e(i):
        w, c = errs[i]
        return f"<u>{w}</u>" + (f" {R('→ ' + c)}" if T and w != c else (f" {R('✓')}" if T else ""))
    b.page(f"""{sec(4, "Grammar 2: Units 76–79", "8 min")}
{sub("A", "Carol writes to her friend Linda in Miami. Eight words or phrases are underlined. Seven are wrong. Correct them.", "6 min")}
<div class="box" style="line-height:1.95;font-size:9pt">Hi Linda! Merry Christmas from São Paulo! I {e(0)} a coat, of course: it's thirty degrees {e(1)}. {e(2)} Orlando, it's really humid here. It's summer, {e(3)}! {e(4)} that New Year's Eve is a huge party, so I'm {e(5)} it. On Christmas Eve, we almost {e(6)} dessert, can you believe it? I'll {e(7)} when I'm back. Love, Carol</div>
{sub("B", "Units 76–79. Complete the sentences so they are true for you. Then tell your teacher.", "2 min")}
<ol style="line-height:1.35;font-size:8.9pt;margin:0"><li>On my last vacation, I didn't need to…<div class="wline"></div></li><li>Unlike my family, I…<div class="wline"></div></li><li>I often run out of…<div class="wline"></div></li><li>Next year, I'm looking forward to…<div class="wline"></div></li></ol>
<div class="box sand"><h4>REMEMBER</h4><b>tell</b> + person (<i>told me</i>); <b>say</b> + something (<i>said that</i>) · vague language: <i>or so, -ish, kind of, and stuff like that</i> · <b>need to</b> + base form; <b>don't need to</b> = not necessary (<b>mustn't</b> = not allowed) · <b>whereas / while</b> + sentence; <b>unlike / compared with</b> + noun · three-part phrasal verbs stay together; <b>look forward to</b> + <b>-ing</b>.</div>""",
    22, """<ol><li>A: phrase 2 (<i>or so</i>, Unit 76) is correct. Phrase 4: <i>while in Chicago it's snowing</i> is also correct.</li>
<li>B: correct with the student, then ask follow-up questions in the same structures.</li></ol>""")

    # Page 5 - Vocabulary
    vw = [("a very bad snowstorm with strong wind", "a blizzard"), ("asking someone to connect with you on social media", "a friend request"),
          ("when you start reading online and can't stop", "a rabbit hole"), ("find something by chance", "come across"),
          ("able to speak a language very well", "fluent"), ("can't stop watching or doing something", "hooked"),
          ("meat cooked a little, still pink inside", "medium rare"), ("return a device to its first settings", "reset"),
          ("can't leave home because there's too much snow", "snowed in")]
    order = [4, 7, 0, 6, 1, 8, 3, 5, 2]
    vcl = [f'<li value="{k+1}">{vw[i][0]} → {A(vw[i][1], "min-width:24mm")}</li>' for k, i in enumerate(order)]
    ff = [(["to lock", "locking"], "to lock", "Remember", " the door when you leave."), (["Whatever", "What"], "Whatever", "", " I press, nothing happens."),
          (["is", "it is"], "is", "What I love", " the music."), (["didn't", "don't"], "didn't", "I'd rather you", " post it."),
          (["had", "have"], "had", "If I", " studied more, I'd speak better now."), (["told", "said"], "told", "Ana", " me the news."),
          (["don't need to", "mustn't"], "don't need to", "You", " bring a coat. It's hot."), (["Unlike", "Different of"], "Unlike", "", " you, I love winter.")]
    ffl = "".join(f"<li>{a + ' ' if a else ''}{ch(o, r_)}{e2}</li>" for o, r_, a, e2 in ff)
    b.page(f"""{sec(5, "Vocabulary and word choice", "7 min")}
{sub("A", "Units 71–79. Write the word or phrase.", "3 min")}
<div class="bank">a blizzard · a friend request · a rabbit hole · come across · fluent · hooked · medium rare · reset · snowed in</div>
<div style="font-size:8.7pt">{twocol(vcl, 5)}</div>
{sub("B", "Watch out! Units 71–78. Choose the correct words.", "4 min")}
<ol style="line-height:1.75;font-size:8.9pt;margin:0;columns:2;column-gap:5mm">{ffl}</ol>
<div class="box sand"><h4>YOUR WORD BANK</h4>Choose five words from Units 71–79 that you want to use more. Write a personal sentence with each one in your notebook.</div>""",
    22, """<ol><li>A: after each word, ask a personal question: <i>When did you last go down a rabbit hole online? What show are you hooked on? How do you like your steak?</i></li>
<li>B: these come from the WATCH OUT boxes of Units 71–78.</li></ol>""")

    # Page 6 - Pronunciation and social English
    d1 = [("Hannah", "Danny, I'm leaving tomorrow. <u>Do I need pay</u> the bill now?"), ("Danny", "You mean <u>the check</u>? No, you <u>mustn't pay</u> now. You can pay when you leave."),
          ("Hannah", "Brilliant. You know, I hated the heat at first, whereas now I love it."), ("Danny", "And <u>different of most guests</u>, you actually wore sunscreen!")]
    d2 = [("Uncle Beto", "Bruno, my phone <u>keeps to turn off</u>!"), ("Bruno", "Try charging it, Uncle Beto. And <u>what you do</u>, don't throw the box away."),
          ("Uncle Beto", "Too late. And <u>I'd rather you don't laugh</u>."), ("Bruno", "Sorry! Call me <u>whenever</u> you need help.")]
    def dlg(ls):
        return "<br>".join(f"<b>{n}:</b> {t}" for n, t in ls)
    b.page(f"""{sec(6, "Pronunciation and social English", "8 min")}
{audiocard(["R8.2", "R8.3"])}
{sub("A", "Dictation. Listen and write the six sentences. Notice the linking and weak forms: remember_to /tə/, rather_you, hadn't_come, looking forward to /tə/.", "4 min", "R8.2")}
<ol style="font-size:8.8pt;margin:0;line-height:1.3">{"".join(f"<li>{R(s) if T else '<div class=wline></div>'}</li>" for s in S82)}</ol>
{sub("B", "Each dialogue has mistakes (underlined; one in each dialogue is correct). Correct them. Then listen and check.", "4 min", "R8.3")}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 1</b><br>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.5pt;line-height:1.45"><b>Dialogue 2</b><br>{dlg(d2)}</div></div>
<p class="small">{R("1: Do I need to pay · the check ✓ · don't need to pay · unlike most guests — 2: keeps turning off · whatever you do · I'd rather you didn't laugh · whenever ✓")}</p>""",
    28, """<ol><li>A: the track has a 6-second pause after each sentence; pause more if needed.</li>
<li>B: Hannah speaks British English (Unit 77): <i>the bill</i> = <i>the check</i>. Then role-play the dialogues with the student; change roles and change the details (a different device, a different hotel).</li></ol>""")

    # Page 7 - Speaking
    b.page(f"""{sec(7, "Speaking: long turn and role-play", "9 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE FROM UNITS 71–79</h4>
<table style="margin:0;font-size:8.4pt"><tr><th>opinions and focus</th><th>asking politely</th><th>imagining</th><th>comparing</th></tr>
<tr><td><i>What I love is… · The thing that bothers me is… · It's kind of…</i></td><td><i>I'd rather you didn't… · Do you mind…? · It's about time we…</i></td><td><i>If I hadn't…, I wouldn't… now. · Whatever happens…</i></td><td><i>…, whereas… · Unlike… · Compared with…</i></td></tr></table></div>
{sub("A", "Long turn. Choose one card. Prepare for one minute, then talk for two minutes.", "5 min")}
<div style="display:flex;gap:2mm;font-size:8.5pt;margin:.5mm 0">
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 1: Technology and me</b><br>a time you went down a rabbit hole online · a device that keeps giving you problems · social media: what you'd rather people didn't post</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 2: My English story</b><br>why you started · what you love about it · if you hadn't started, what would be different now · what you're looking forward to</div>
<div class="msg" style="max-width:none;flex:1;padding:1.5mm 2.5mm"><b>Card 3: Two places, two seasons</b><br>December in your city and in another place · what visitors need and don't need to bring · a holiday tradition you love</div></div>
{sub("B", "Role-play. A friend from another country is staying with you for New Year's Eve. Your teacher is the friend: welcome them, explain what they need and don't need to do, and plan the night. Change roles.", "4 min")}
<p style="margin:.3mm 0;font-size:8.6pt">{R("Teacher's card: arrive with a heavy coat (it's 30 °C); ask if you need to take off your shoes, what to wear, whether you need cash; use a British word or two (a jumper, the underground) so the student checks what you mean. The student must use need to / don't need to, a phrasal verb and a comparison. Next round, the student is the guest.") if T else ""}</p>""",
    28, """<ol><li>A: let the student choose; note mistakes for the reflection on page 8. Fluency option (3-2-1): the same talk in 2 minutes, then in 1 minute.</li>
<li>B: combines Units 77, 78 and 79. Keep it realistic: the student's own city and plans.</li></ol>""")

    # Page 8 - Reflect
    ck = [("71", "I can talk about how I use the internet and explain steps on a screen."), ("72", "I can describe a problem with a device, ask for help and suggest solutions."),
          ("73", "I can give strong opinions about TV and shows and put the focus on what matters to me."), ("74", "I can talk about social media habits and ask people politely to change what they do online."),
          ("75", "I can talk about my language-learning story and imagine how things could be different."), ("76", "I can tell a funny story about the past and sound relaxed and natural."),
          ("77", "I can understand common British words and say what is and isn't necessary for a trip."), ("78", "I can talk about winter and compare two places, seasons or people."),
          ("79", "I can use common phrasal verbs to sound natural when I visit people and talk about plans.")]
    ckr = "".join(f"<tr><td><b>Unit {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in ck)
    b.page(f"""{sec(8, "Reflect and homework", "4 min")}
{sub("A", "How are you doing? Check one box for each line.", "1 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:15mm"></th><th>In English…</th><th style="width:15mm">Easy!</th><th style="width:15mm">Sometimes</th><th style="width:15mm">Not yet</th></tr>{ckr}</table>
{sub("B", "Your B1 year. Look back at your notes from B1 Progress. What is the biggest change in your English? Which mistake do you still make? What are your two goals for the next level?", "2 min")}
{lines(3)}
{sub("C", "Homework: writing (100–150 words)", "1 min")}
<p style="margin:.3mm 0"><b>Looking back, looking forward.</b> Write about your year with English: what you learned, a moment you're proud of, what you'd do differently, and what you're looking forward to next year. Use at least five of these: <i>remember / try + to or -ing · whatever · What I love is… · I'd rather · If I hadn't…, I wouldn't… now · kind of / or so · don't need to · whereas / unlike · look forward to</i>.</p>
{lines(6)}""",
    22, """<p>This review closes B1 Progress. Compare this writing with the student's first B1 writings: is it longer, more accurate, more varied? Use the "Not yet" lines and the student's two goals to plan the start of the next level.</p>""")

    def scr(lst):
        return "<br>".join(f"<b>{n}:</b> {t}" if n != "Narrator" else f"<i>{t}</i>" for n, t in lst)
    b.extra("Audio scripts", f"""
{sub("R8.1", "New Year's Eve at the hostel (natural and slow)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(SCRIPT)}</p>
{sub("R8.2", "Dictation: linking and weak forms (6-second pauses)")}
<p style="font-size:8.6pt">{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S82))}</p>
{sub("R8.3", "Two dialogues (correct versions)")}
<p style="line-height:1.3;font-size:8.3pt">{scr(S83)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 80 - Review 8")
