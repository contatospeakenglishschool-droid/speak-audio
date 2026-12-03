# Speak! Progress B1 - Unit 75 "Learning languages" (all English) - lean B1 format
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
setup(band="B1 · UNIT 75", audio_json="audio_b1-unit-75.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-75"]
S751 = [l.split(": ", 1) for l in _r["75.1 Two learners, one call"].split("\n")]
S752 = [x.split(": ", 1)[1] for x in _r["75.2 Repeat: I'd and I'd"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def lines(n):
        return '<div class="wline"></div>' * n
    def gap(w, mm=24):
        return R(w) if T else f'<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:{mm}mm">&nbsp;</span>'

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B1 · UNIT 75", "Learning languages", "Language learning · <b>mixed conditionals: If I had…, I'd be… now</b>",
                       [("YOU CAN", "talk about your language-learning story and imagine how things could be different"),
                        ("LANGUAGE", "alien · challenging · complicated · fluency · get by · master · pick up · slang · If I had…, I would… now · If I were…, I would have…"),
                        ("PRONUNCIATION", "'d = had or would: If I'd started, I'd be…")])
    words = ["alien", "challenging", "complicated", "fluency", "get by", "master", "pick up", "slang"]
    defs = {"alien": "strange and very different from what you know",
            "challenging": "difficult, but interesting",
            "complicated": "difficult to understand, with many parts",
            "fluency": "the ability to speak a language easily and well",
            "get by": "manage with what you have, for example a few phrases",
            "master": "learn something very well",
            "pick up": "learn something by listening and practicing, not by studying",
            "slang": "very informal words used by a group of people"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:22mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: languages in your life", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What languages do you speak, even a little?", "Which language would you like to learn next? Why?", "Which language do you think is the hardest to learn?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["What part of English is most challenging for you?", "Have you picked up any words from songs or series?", "In which languages can you get by when you travel?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. The Linguahouse warm-up (official languages of eight countries) is a quiz of facts; we kept the discussion questions.</li>
<li>A comes from the Linguahouse vocabulary. We added <i>get by</i> from the phrases section, which is in the listening; <i>rich vocabulary</i> goes to the homework.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Two learners, one call · answer the questions · complete the phrases · think about it",
                      "mixed conditionals: past → present (If I had…, I'd be… now) · present → past (If I were…, I'd have…)", "Match the halves · rewrite the facts · Use it (oral)",
                      "'d = had or would (75.2) · word questions (How do you say…? What's the opposite of…?) · your language story · talking points", "parts of speech · watch out · writing: my language-learning story"),
        """The Linguahouse lesson is a vocabulary lesson about learning languages: key words, a conversation between two learners, phrases for language learning, a talking point and a table of parts of speech. We kept all of these, but the conversation is between our characters: Carol calls Danny from Orlando to practice before her Christmas trip to São Paulo. She has used a language app for almost a year (Unit 43) but can hardly say a word when people talk fast; Danny's Portuguese course finishes on December 19 with an oral exam; he speaks well because he lives in a hostel (Mrs. Lima only answers him in Portuguese) and Bruno taught him slang; Ana's son Leo is Carol's secret teacher (voice messages with new words; she corrects his English homework); nasal sounds are alien to Carol. Carol plans to speak only Portuguese at Christmas, and Danny will be her translator. The vocabulary lesson has no grammar, so we added a new B1 point: mixed conditionals, which grow from the third conditional (Unit 49).""",
        """<i>If I would have studied…</i> (→ <i>If I had studied…</i>); one time for the whole sentence when the result is now (<i>If I had started earlier, I would have been fluent now</i> → <i>I would be fluent now</i>). Vocabulary: <i>get by with English</i> (→ <i>get by in English</i>); <i>My English is advancing</i> (→ <i>has come a long way / has improved</i>).""",
        "Track 75.1 Two learners, one call (natural and slow; Carol and Danny) · Track 75.2 Repeat: I'd and I'd"))

    # Page 2 - Listening
    qs = [("How long has Carol used her language app?", "for almost a year"), ("When does Danny's course finish?", "on December 19, with an oral exam"),
          ("Why does Danny speak Portuguese well?", "he lives in a hostel; Mrs. Lima only answers in Portuguese"), ("Who taught Danny slang?", "Bruno"),
          ("What do Leo and Carol do for each other?", "he sends her new words; she corrects his English homework"), ("What's hard for Carol to pronounce?", "the nasal sounds")]
    ql = "".join(f"<li>{q}<br>{R(a) if T else lines(1)}</li>" for q, a in qs)
    ph = [("I can still", "hardly say a word", "when people talk fast."), ("You can already", "get by", "in a café."), ("But your Portuguese has", "come a long way", "."),
          ("Some sounds are", "completely alien", "to me."), ("Can you", "say that more slowly", ", please?")]
    phl = "".join(f"<li><i>{a}</i> {gap(w, 26)}{'' if z[0] in '.,' else ' '}<i>{z}</i></li>" for a, w, z in ph)
    b.page(f"""{sec(2, "Listening: two learners, one call", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Carol calls Danny from Orlando. She flies to São Paulo for Christmas on December 20 and wants to practice first.</p>
{sub("A", "Listen. Answer the questions.", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.3;columns:2;column-gap:4mm">{ql}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["75.1 · NATURAL", "75.1 · SLOW"])}
{sub("B", "Listen again. Complete the phrases for language learning.", "4 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.6">{phl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> What sentence does Danny tell Carol to master first? {A("Can you say that more slowly, please?", "min-width:30mm")}</p>
{talk(["Who has the better method, Carol or Danny? Why?", "Would a language exchange like Carol and Leo's work for you?", "Has a language ever made you feel like Carol (“I sound like I have a cold”)?"])}""",
    32, """<ol><li>A replaces the Linguahouse listening questions. Carol started her app in Unit 43; Leo is Ana's son.</li>
<li>B comes from the Linguahouse phrases for language learning. Then ask the student to find the four <i>if</i> sentences in the script and say <b>when</b> each part happens (page 3).</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.mixed_conditionals)

    # Page 4 - Practice
    halves = [("If I had studied French at school,", "I could read this French menu now."), ("If Danny weren't so shy,", "he would have joined the club months ago."),
              ("If Carol hadn't met Leo,", "she wouldn't know any slang now."), ("If I spoke Spanish,", "I would have understood the guide in Madrid yesterday."),
              ("If we had left earlier,", "we wouldn't be stuck in traffic now."), ("If she weren't so organized,", "she would have missed the exam.")]
    ends = sorted(e for _, e in halves)
    hl = "".join(f"<li>{a} {A(chr(97 + ends.index(e)), 'min-width:8mm')}</li>" for a, e in halves)
    el = "".join(f"<li style='list-style:none'><b>{chr(97 + i)}</b> {e}</li>" for i, e in enumerate(ends))
    rw = [("I didn't learn English as a child, so I'm not bilingual.", "If I had learned English as a child, I would be bilingual."),
          ("Bruno is impatient, so he didn't finish the app course.", "If Bruno weren't so impatient, he would have finished the app course."),
          ("Carol didn't practice with people, so she isn't fluent now.", "If Carol had practiced with people, she would be fluent now."),
          ("I don't like grammar, so I didn't choose a grammar book.", "If I liked grammar, I would have chosen a grammar book.")]
    rwl = "".join(f"<li>{s}<br>{R(a) if T else lines(1)}</li>" for s, a in rw)
    use = ["If you hadn't started English classes, what would be different now?", "If you were more patient, what would you have finished?", "If you had grown up in another country, which language would you speak now?",
           "If English were easy, would you have started earlier?", "If you could go back, what would you study differently?"]
    b.page(f"""{sec(4, "Practice: if I'd started earlier…", "10 min")}
{sub("A", "Match the halves.", "3 min")}
<div style="display:flex;gap:4mm"><ol style="flex:1;line-height:1.5;font-size:8.3pt;margin:0">{hl}</ol><ul style="flex:1.1;line-height:1.5;font-size:8.3pt;margin:0;padding:0">{el}</ul></div>
{sub("B", "Rewrite the facts as mixed conditionals.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{rwl}</ol>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Ask for each one: <i>When is the condition? When is the result?</i> Time words help (<i>now, yesterday, months ago</i>).</li>
<li>B: items 1 and 3 are past → present; items 2 and 4 are present → past. Accept contractions (<i>If I'd learned…, I'd be…</i>).</li>
<li>Use it: 3 minutes, all oral; the last question is a second conditional, for contrast.</li></ol>""")

    # Page 5 - Speaking
    wq = [("What's the opposite of <i>organized</i>?", "disorganized"), ("What's another way of saying <i>hard</i>?", "difficult / challenging"),
          ("What do you call someone who isn't polite?", "rude"), ("What do you call someone who speaks two languages?", "bilingual"),
          ("What's the opposite of <i>formal</i>?", "informal"), ("What's a more polite way of saying <i>What?</i>", "Pardon? / Sorry?")]
    wql = "".join(f"<li>{q} {A(a, 'min-width:22mm')}</li>" for q, a in wq)
    story = ["a teacher who changed how you learn", "a series, a game or songs in English", "a trip or a job", "a decision you made (or didn't make)"]
    b.page(f"""{sec(5, "Speaking: your language story", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: ASKING ABOUT WORDS</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>asking</th><th>checking</th><th>talking about your level</th></tr>
<tr><td><i>How do you say… in English? · What's another way of saying…? · What's the opposite of…? · What do you call someone who…?</i></td><td><i>Can you say that more slowly, please? · Sorry, could you repeat that? · Did you say…?</i></td><td><i>I can get by in… · My English has come a long way. · I can hardly say a word in…</i></td></tr></table></div>
{audiocard(["75.2"])}
{sub("A", "Listen and repeat. In the if clause 'd = had; in the result 'd = would.", "2 min", "75.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S752))}</p>
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("B", "Word questions. Answer your teacher's questions. Then ask three of your own.", "4 min")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{wql}</ol></div>{img('C', 30, 22)}</div>
{sub("C", "Your language story. Choose two topics and tell your teacher how they changed your English. Use a mixed conditional for each one.", "6 min")}
<div class="bank">{" · ".join(story)}</div>
<p style="margin:.3mm 0;font-size:8.3pt;color:#6b7377"><i>If I hadn't watched that series, I wouldn't understand so much slang now.</i></p>
{sub("D", "Discuss. Is it more important to speak confidently or accurately? At what age should children start a foreign language? At what level will you be happy with your fluency?", "4 min")}""",
    30, """<ol><li>B comes from the Linguahouse phrases dialogues (5–8). After the six questions, the student asks you three new ones with the same phrases.</li>
<li>C: ask follow-up questions and note one mixed conditional to correct in the wrap-up.</li>
<li>D comes from the Linguahouse talking point (choose two or three questions). Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now tell your language story and imagine how it could be different?</i>).</li></ol>""")

    # Homework
    pos = [("verb", "action or state", "go, be, drive, can"), ("noun", "person, place, thing or idea", "Danny, Brazil, car, love"),
           ("adjective", "describes a noun", "small, exciting, Brazilian"), ("adverb", "describes a verb or an adjective", "well, very, often"),
           ("pronoun", "replaces a noun", "I, you, they, ours"), ("preposition", "links a word to a noun", "to, on, at, in"),
           ("conjunction", "joins sentences or clauses", "and, but, if, when"), ("interjection", "short exclamation", "Oh! Hi! Stop!")]
    posl = "".join(f"<tr><td>{A(p, 'min-width:20mm')}</td><td>{f}</td><td><i>{e}</i></td></tr>" for p, f, e in pos)
    b.page(f"""{sec("H", "Homework", "at home")}
{sub("A", "Parts of speech. Complete the table with: adjective · adverb · conjunction · interjection · noun · preposition · pronoun · verb.", "")}
<table style="font-size:8.3pt;margin:.3mm 0"><tr><th>part of speech</th><th>function</th><th>examples</th></tr>{posl}</table>
{sub("B", "Finish the sentences so they are true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>If I had started English earlier,{R(" I would… now") if T else lines(1)}</li><li>If I were more confident,{R(" I would have…") if T else lines(1)}</li><li>English has a rich vocabulary, for example{R(" …") if T else lines(1)}</li></ol>
{lean.watch_out([("If I would have studied, I would speak.", "If I had studied, I would speak.", "no <i>would</i> in the if clause."), ("I can get by with English.", "I can get by in English.", "<i>get by in</i> + language."), ("My English is advancing.", "My English has come a long way.", "natural phrase for progress.")])}
{lean.writing_task(sub, "Write your language-learning story. How did you start? What helped you most? What would be different if you had made other choices?", "I started learning English when…", ["how and when you started", "what helped and what was challenging", "two mixed conditionals", "your next goal", "100–150 words"], "I can talk about my language-learning story and imagine how things could be different.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A is the Linguahouse optional extension (parts of speech). Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 76, Say and tell (the steakhouse dinner with Uncle Beto).</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("75.1", "Two learners, one call (natural and slow; Carol and Danny)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S751)}</div>
{sub("75.2", "Repeat: I'd and I'd")}
<p>{" · ".join(S752)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 75 - Learning languages")
