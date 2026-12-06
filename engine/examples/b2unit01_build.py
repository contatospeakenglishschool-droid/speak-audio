# Speak! Independence B2 - Unit 01 "Meeting people" (all English) - lean format, B2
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
setup(band="B2 · UNIT 01", audio_json="audio_b2-unit-01.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-01"]
S011 = [l.split(": ", 1) for l in _r["01.1 New faces"].split("\n")]
S012 = [x.split(": ", 1)[1] for x in _r["01.2 Repeat: negative and subject questions"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def lines(n):
        return '<div class="wline"></div>' * n
    def gap(w, mm=24):
        return R(w) if T else f'<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:{mm}mm">&nbsp;</span>'

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B2 · UNIT 01", "Meeting people", "Introductions and small talk · <b>negative questions · subject and object questions</b>",
                       [("YOU CAN", "introduce yourself and others in formal and informal situations, and start and end a conversation naturally"),
                        ("LANGUAGE", "You must be… · I've heard a lot about you · Have you two met? · I should be going · I won't keep you · give my regards to · Haven't we met before? · Who told you?"),
                        ("PRONUNCIATION", "intonation of negative questions: checking ↘ or surprise ↗")])
    ph = {"give my regards to": "Please ___ your team. (formal goodbye)", "Have you two met": "Danny! Nadia! ___? – Not yet!",
          "how's it going": "Hi Bruno, ___? – Not too bad, thanks.", "I should be going": "Oh, is that the time? ___. My bus leaves at six.",
          "I won't keep you": "You're busy, so ___. Talk soon!", "I've heard a lot about you": "Nice to meet you. ___. All good things, I promise!",
          "say hello to": "___ Ana for me! (informal goodbye)", "you must be": "Hello, ___ Nadia. – Yes, that's right."}
    words = sorted(ph, key=str.lower)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    def fill(w):
        return ph[w].replace("___", A(w, "min-width:30mm") if T else '<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:30mm">&nbsp;</span>')
    kwl = "".join(f"<li>{fill(words[i])}</li>" for i in order)
    b.page(f"""{sec(1, "Warm-up: first impressions", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How do you usually introduce yourself to a stranger at a party?", "Is it different at a job interview or a business meeting? How?", "How long does it take you to form a first impression of someone?"], "START TALKING")}</div></div>
{sub("A", "Social expressions. Complete the sentences.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["Which expressions are formal? Which are informal?", "What do you say in Brazil when you want to end a conversation politely?", "Has a first impression of someone ever been completely wrong?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. At B2, push for longer answers with examples: <i>Can you give me an example?</i></li>
<li>A comes from the Linguahouse introductions and "people you know" dialogues. Formal: <i>give my regards to, I won't keep you</i> (also neutral). Informal: <i>how's it going, say hello to</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("New faces · true or false · who says it? · think about it",
                      "negative questions (checking, surprise, suggestions; yes / no answers) · subject vs object questions", "Choose the question form · write negative questions · Use it (oral)",
                      "intonation (01.2) · formal or informal? · two role-plays · long turn: first impressions", "correct Nadia's message · word building · writing: a formal email introducing yourself"),
        """This is the first unit of B2 Independence and of Danny's second year in Brazil (January). The Linguahouse lesson practices introductions (to a stranger, a receptionist, an employer, between friends) and conversations with people you know, informal and formal, including ways to end a conversation. We kept all the expressions in two scenes. Scene 1 (informal): Mrs. Lima introduces Danny to NADIA, a new guest at the hostel, a travel writer from Toronto writing a book about solo travel in South America; she chose the hostel because she listens to Danny's podcast <i>Slow Paulista</i>; Bruno asks about the coffee (<i>Who drank it all?</i>); Nadia leaves for an online meeting with her editor (<i>I should be going · I won't keep you</i>). Scene 2 (formal): at City Steps, Carla introduces Danny to Mr. Duarte, manager of the fictional Avenue Plaza Hotel; his guests love the food tour; Danny designs the day tours and Rafa the night tours; Mr. Duarte must be on his way (<i>give my regards to your team</i>). New B2 grammar: negative questions and subject / object questions, both used naturally in the story.""",
        """Answering negative questions the Portuguese way (<i>“Didn't you go?” “No, I went.”</i>); adding <i>did</i> to subject questions (<i>Who did tell you?</i>); too few social expressions to end a conversation, so goodbyes sound abrupt.""",
        "Track 01.1 New faces (natural and slow; Mrs. Lima, Nadia (new), Danny, Bruno, Carla and Mr. Duarte) · Track 01.2 Repeat: negative and subject questions"))

    # Page 2 - Listening
    tf = [("Nadia found the hostel by chance.", "F: she listens to Danny's podcast"), ("Nadia is writing a book about traveling alone.", "T"),
          ("Danny thinks tourists miss the museums.", "F: the markets"), ("Bruno introduces Nadia to Danny.", "F: Mrs. Lima does"),
          ("Danny and Mr. Duarte have spoken before.", "T: on the phone, last month"), ("Mr. Duarte stays for the meeting.", "F: he has another meeting")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("You must be the famous tour guide.", "Nadia"), ("Who drank it all?", "Mrs. Lima"), ("I won't keep you. Good luck with the book!", "Danny"),
           ("I've been looking forward to meeting you.", "Mr. Duarte"), ("Please give my regards to your team.", "Carla")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:18mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: new faces", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt"><b>Scene 1:</b> January. Mrs. Lima introduces Danny to a new guest at the hostel. <b>Scene 2:</b> At City Steps, Carla introduces Danny to a hotel manager.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["01.1 · NATURAL", "01.1 · SLOW"])}
{sub("B", "Listen again. Who says it?", "3 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.55">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Which scene is formal and which is informal? Find two expressions that show it. {A("scene 1 informal (Morning! · Have you two met? · I should be going); scene 2 formal (I'd like you to meet… · It's a pleasure · I must be on my way · give my regards to)", "min-width:30mm")}</p>
{talk(["Why do you think Nadia chose to travel alone?", "Do you prefer meeting new people in informal or formal situations? Why?", "How do you end a conversation when you're in a hurry but don't want to be rude?"])}""",
    32, """<ol><li>A: play the natural version first; the slow version is only for checking. Item 4: Mrs. Lima introduces them; Bruno arrives later.</li>
<li>Ask the student to find the questions in the dialogue and say which are negative (<i>Haven't I heard your voice before? Isn't that a lot of work? Isn't there any coffee left? Haven't we spoken…?</i>) and which are subject questions (<i>Who told you? Who drank it all? Who designs the routes?</i>).</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.negative_subject_questions)

    # Page 4 - Practice
    pc = [("Who", ["told", "did tell"], "told", "you about the hostel?"), ("Who", ["did you meet", "you met"], "did you meet", "at the party?"),
          ("What", ["happened", "did happen"], "happened", "in Patagonia?"), ("Which tour", ["do guests ask", "guests ask"], "do guests ask", "for most?"),
          ("How many people", ["came", "did come"], "came", "on the tour?"), ("Who", ["does Nadia work", "works Nadia"], "does Nadia work", "for?"),
          ("What", ["made", "did make"], "made", "you choose this hostel?"), ("Who", ["designs", "does design"], "designs", "the night tours?")]
    cl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in pc)
    ng = [("You think you know this person.", "Haven't we met before?"), ("You're surprised the store is closed.", "Isn't it open on Sundays?"),
          ("You want your friend to agree the view is amazing.", "Isn't this view amazing?"), ("You're surprised your friend hasn't eaten.", "Haven't you had lunch yet?"),
          ("You suggest a coffee break to a colleague.", "Why don't we take a break?")]
    ngl = "".join(f"<li>{s}<br>{R(a) if T else lines(1)}</li>" for s, a in ng)
    b.page(f"""{sec(4, "Practice: haven't we met before?", "10 min")}
{sub("A", "Subject or object question? Choose the correct form.", "3 min")}
<ol style="line-height:1.7;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Write a negative question for each situation.", "4 min")}
<ol style="line-height:1.4;font-size:8.5pt;margin:0">{ngl}</ol>
{talk(["Didn't you study English at school? (Answer with yes or no correctly!)", "Isn't it hard to make friends as an adult?", "Who taught you the most in your life?", "Who did you last meet for the first time?", "What made you choose your job or course?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Ask: <i>Is the question word the subject?</i> Items 1, 3, 5, 7 and 8 are subject questions.</li>
<li>B: other answers are possible (<i>Don't I know you from somewhere? Isn't it open today? Shouldn't you eat something?</i>). Check the intonation: surprise ↗, checking ↘.</li>
<li>Use it: question 1 practices the answer: <i>Yes, I did</i> (= I studied) / <i>No, I didn't</i>.</li></ol>""")

    # Page 5 - Speaking
    fi = [("How do you do?", "formal"), ("How's it going?", "informal"), ("I'd like you to meet…", "formal"), ("Have you two met?", "informal"),
          ("I must be on my way.", "formal"), ("I should get going.", "informal"), ("Please give my regards to…", "formal"), ("Say hi to… for me!", "informal")]
    fil = "".join(f"<li>{e} {A(k, 'min-width:16mm')}</li>" for e, k in fi)
    card = ("Card 1 (informal): you are a guest at a party; you think you know the student from somewhere (a gym? a course?); use negative questions; then introduce the student to an imaginary friend; end the conversation politely. "
            "Card 2 (formal): you are a visitor from a partner company; the student introduces themselves, asks two questions about your company (one subject, one object question) and ends the meeting formally.")
    b.page(f"""{sec(5, "Speaking: it's a pleasure", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: MEETING AND LEAVING</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>introducing</th><th>reacting</th><th>leaving</th></tr>
<tr><td><i>I'd like to introduce myself. · I'd like you to meet… · Have you met…?</i></td><td><i>It's a pleasure. · I've heard a lot about you. · You must be…</i></td><td><i>I should be going. · I won't keep you. · Give my regards to… · Say hi to… for me.</i></td></tr></table></div>
{audiocard(["01.2"])}
{sub("A", "Listen and repeat. Negative questions: checking ↘ or surprise ↗?", "2 min", "01.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S012))}</p>
{sub("B", "Formal or informal? Write F or I.", "2 min")}
<ol style="line-height:1.5;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{fil}</ol>
{sub("C", "Two role-plays. Your teacher has the cards. Introduce yourself, keep the conversation going and end it naturally.", "8 min")}
{('<div class="box" style="font-size:8.2pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Long turn (1 minute to plan, 2 minutes to talk). How do people make a good first impression at work and in social situations? Compare the two and give examples from your life.", "5 min")}""",
    30, """<ol><li>A: in 01.2, sentences 1, 3 and 6 are checking (↘); 2 is surprise (↗); 4 and 5 contrast subject and object questions.</li>
<li>C replaces the Linguahouse "walk around the class" activity. Play both cards; in card 2 insist on formal language.</li>
<li>D: 3-2-1 option (the same talk in 2 minutes, then 1). Last 2 minutes: wrap-up (two corrections, and ask the can-do question).</li></ol>""")

    # Homework
    msg = [("Who did tell you", "Who told you"), ("Who you met", "Who did you meet"), ("No, I did", "Yes, I did"), ("What did happen", "What happened"), ("Isn't it a great city?", "Isn't it a great city?"), ("I must to go", "I must go")]
    def e(i):
        w, c = msg[i]
        return f"<u>{w}</u>" + (f" {R('→ ' + c)}" if T and w != c else (f" {R('✓')}" if T else ""))
    wb = [("introduce", "introduction", "Thanks for the ___ to Mr. Duarte."), ("impress", "impression", "She made a great first ___."),
          ("acquaint", "acquaintance", "He isn't a friend, just an ___."), ("confident", "confidence", "Speaking to strangers gives you ___."),
          ("polite", "politely", "End the conversation ___."), ("formal", "formality", "There's less ___ in a hostel.")]
    wbl = "".join(f"<li>({v}) {p.replace('___', gap(n, 22))}</li>" for v, n, p in wb)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Nadia writes to her editor. Six phrases are underlined. Five are wrong. Correct them.", "")}
<div class="box" style="line-height:1.8;font-size:8.6pt;margin:.5mm 0">Hi Joanne! {e(0)} about this hostel? Danny's podcast! {e(1)} first? The owner, Mrs. Lima. She asked, “Didn't you sleep on the plane?” and I said, {e(2)}, I slept the whole time.” {e(3)} next? I met Danny! São Paulo is huge and noisy. {e(4)} Anyway, I {e(5)} now. Talk soon, Nadia</div></div>{img('C', 30, 22)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: NOUNS AND ADVERBS</h4>
<ol style="line-height:1.6;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{wbl}</ol></div>
{lean.watch_out([("“Didn't you go?” “No, I went.”", "“Yes, I went.”", "answer the facts."), ("Who did call you?", "Who called you?", "subject question: no <i>did</i>."), ("OK, bye. (ending a long talk)", "Well, I should be going. Great to see you!", "soften the goodbye.")])}
{lean.writing_task(sub, "You are starting a new job. Write a formal email to a client you will work with: introduce yourself, explain your role, mention someone you both know and suggest a first meeting.", "Dear Mr. Duarte, I would like to introduce myself. My name is…", ["formal greeting and closing", "who you are and your role", "a mutual contact", "two questions (one negative?)", "a suggestion for a meeting", "150–200 words"], "I can introduce myself and others in formal and informal situations, and start and end a conversation naturally.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In A, <i>Isn't it a great city?</i> is correct; <i>No, I did</i> → <i>Yes, I did</i> (she slept). Read the email at home and choose two mistakes to discuss in class. Next class: Unit 02, Making friends.</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("01.1", "New faces (natural and slow; Mrs. Lima, Nadia, Danny, Bruno, Carla and Mr. Duarte)")}
<div style="line-height:1.25;font-size:8.1pt">{scr(S011)}</div>
{sub("01.2", "Repeat: negative and subject questions")}
<p>{" · ".join(S012)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 01 - Meeting people")
