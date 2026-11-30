# Speak! Progress B1 - Unit 65 "Generation linkster" (all English) - lean B1 format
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
setup(band="B1 · UNIT 65", audio_json="audio_b1-unit-65.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-65"]
S651 = [l.split(": ", 1)[1] for l in _r["65.1 Danny's blog: four generations, one lunch"].split("\n")]
S652 = [x.split(": ", 1)[1] for x in _r["65.2 Repeat: spend, waste, have trouble"].split("\n")]


TITLE = "Four generations, one lunch"
INTRO = S651[0].replace(TITLE + ". ", "", 1)
PARAS = S651[1:]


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
    cover = cover_html(T, "LEVEL B1 · UNIT 65", "Generation linkster", "Generations and technology · <b>spend hours -ing · have trouble -ing · it takes weeks to…</b>",
                       [("YOU CAN", "compare generations and talk about how you spend your time"),
                        ("LANGUAGE", "a generation · a landline · out of touch · cope with · criticize · tolerate · spend / waste time -ing · have trouble -ing"),
                        ("PRONUNCIATION", "linking: spent_hours, has_trouble")])
    words = ["cope with", "criticize", "a generation", "an issue", "a landline", "out of touch", "a threat", "tolerate"]
    defs = {"cope with": "deal with a difficult or stressful situation", "criticize": "say what is wrong with someone or something",
            "a generation": "a group of people born at about the same time", "an issue": "a problem or subject that people discuss",
            "a landline": "a telephone connected by wires, usually at home", "out of touch": "not aware of recent changes or ideas",
            "a threat": "the possibility that something bad will happen", "tolerate": "accept something or someone you don't agree with"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:24mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: which generation are you?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Look at the photo. Who do you think these two people are?", "Have you heard of baby boomers, Generation X, millennials and Generation Z? Which one are you?", "What's the biggest difference between you and your parents?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["Do you still have a landline at home? Who uses it?", "Who in your family is a bit out of touch with technology?", "What do older people often criticize about young people?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. Generation names are labels, and the dates vary from source to source: don't spend time on exact years. Roughly: baby boomers were born after the Second World War, then Generation X, millennials and Generation Z (also called Linksters in the Linguahouse lesson).</li>
<li>A comes from the Linguahouse key vocabulary; we added <i>out of touch, cope with, criticize, tolerate</i> from its find-the-words task.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: four generations, one lunch · true or false · find the words · Talk about it",
                      "time and effort: spend / waste time -ing, have trouble -ing, be busy -ing, there's no point -ing, can't help -ing, it takes… to", "Choose the correct words · rewrite · Use it (oral)",
                      "linking (65.2) · comparing generations · generation survey · long turn: something an older or younger person taught you", "phrasal verbs (grow up with, walk into…) · watch out · writing: my generation and my parents'",
                      listen_label="Reading"),
        """The Linguahouse lesson is a newspaper article about a real expert's views on a new generation, with percentages and dates. We did not use it, because we cannot check those facts. Instead, the student reads a post from Danny's blog (also recorded as audio): Ana invites Danny to Sunday lunch with four generations of her family. Grandma Lourdes grew up on a farm and wrote letters that took weeks to arrive; Ana's mother Rosa remembers the family's first landline (the whole street came to make calls) and has trouble understanding young people's phones; Ana grew up with a computer at school but had no smartphone until college, and prefers calling to texting; Ana's son Leo has never seen a landline working. Everyone criticizes someone (Rosa: Leo wastes time on games; Leo: Rosa sends too many good-morning messages); Lourdes says every generation thinks the next one is lazy. In the end, Leo teaches Lourdes video calls and she teaches him a card game from the farm. We kept the Linguahouse key words, the true/false task, the find-the-words, the phrasal verbs (homework) and the talking points, and added a new B1 grammar point: patterns for time and effort.""",
        """<i>I spend two hours to study</i> (→ <i>studying</i>); <i>I have difficulty to understand</i> (→ <i>understanding</i>); <i>It takes two hours for arrive</i> (→ <i>to arrive</i>); <i>lose time</i> (→ <i>waste time</i>). Vocabulary: <i>the youngs</i> (→ <i>young people / the young</i>).""",
        "Track 65.1 Danny's blog: four generations, one lunch (natural and slow; read by Danny) · Track 65.2 Repeat: spend, waste, have trouble"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .8mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    tf = [("Lourdes's letters arrived quickly.", "F: it took weeks."), ("Rosa's neighbors used to make calls at her house.", "T"),
          ("Ana prefers texting to calling.", "F: she prefers calling."), ("Leo has seen a landline working.", "F: never."),
          ("Lourdes thinks every generation criticizes the next.", "T"), ("Nobody looked at a phone for an hour.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    fw = [("a phone connected by wires (P2)", "a landline"), ("not aware of changes (P2)", "out of touch"),
          ("said what was wrong with (P5)", "criticized"), ("couldn't stop myself (P6)", "couldn't help")]
    fwl = "".join(f"<li>{d} {A(w, 'min-width:22mm')}</li>" for d, w in fw)
    b.page(f"""{sec(2, "Reading: four generations, one lunch", "12 min")}
{sub("A", "Before you read, guess: true (T) or false (F)? Then read and listen, and check.", "5 min")}
<ol style="line-height:1.4;font-size:8.3pt;margin:0;columns:2;column-gap:5mm">{tfl}</ol>
<div class="box" style="margin:.5mm 0;font-size:8.1pt;line-height:1.33"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
{audiocard(["65.1 · NATURAL", "65.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1">
{sub("B", "Who…? Write Lourdes, Rosa, Ana or Leo.", "3 min")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0"><li>prefers phone calls {A("Ana", "min-width:14mm")}</li><li>wrote letters {A("Lourdes", "min-width:14mm")}</li><li>sends a lot of messages {A("Rosa", "min-width:14mm")}</li><li>learned a card game {A("Leo", "min-width:14mm")}</li></ol></div><div style="flex:1">
{sub("C", "Find the words.", "3 min")}
<ol style="line-height:1.5;font-size:8.3pt;margin:0">{fwl}</ol></div></div>""",
    30, """<ol><li>A comes from the Linguahouse "find the information" task: the student guesses first, then reads to check.</li>
<li>After C, ask the student to find the time and effort patterns: <i>it took weeks for an answer to arrive, spent hours waiting, has trouble understanding, too busy reading, wastes too much time playing, There's no point arguing, spent twenty minutes teaching, couldn't help taking</i>. They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.time_effort_patterns)

    # Page 4 - Practice
    pc = [("I spend two hours", ["to study", "studying"], "studying", "every day."), ("It", ["takes", "spends"], "takes", "me an hour to get to work."),
          ("Do you have trouble", ["sleeping", "to sleep"], "sleeping", "?"), ("Don't", ["lose", "waste"], "waste", "time on that app."),
          ("There's no point", ["to call", "calling"], "calling", "him now."), ("She was busy", ["cooking", "to cook"], "cooking", "when I arrived."),
          ("I couldn't help", ["to laugh", "laughing"], "laughing", "."), ("How long did it take you", ["to learn", "learning"], "to learn", "to drive?")]
    cl = "".join(f"<li>{a} {ch(o, r)}{'' if z in '.?' else ' '}{z}</li>" for a, o, r, z in pc)
    rw = [("Every night I play games for two hours. (spend)", "I spend two hours playing games every night."),
          ("Understanding my grandmother's handwriting is difficult for me. (have trouble)", "I have trouble understanding my grandmother's handwriting."),
          ("I needed forty minutes to fix the Wi-Fi. (take)", "It took me forty minutes to fix the Wi-Fi.")]
    rwl = "".join(f'<li><i>{d}</i><br>{R(i) if T else lines(1)}</li>' for d, i in rw)
    use = ["How much time do you spend on your phone every day?", "What do you have trouble remembering?", "How long does it take you to get ready in the morning?",
           "What do you think people waste too much time doing?", "Is there something you can't help doing, even when you try?"]
    b.page(f"""{sec(4, "Practice: spend time, have trouble, it takes", "10 min")}
{sub("A", "Choose the correct words.", "3 min")}
<ol style="line-height:1.7;font-size:8.6pt;margin:0;columns:2;column-gap:6mm">{cl}</ol>
{sub("B", "Rewrite the sentences with the word in brackets.", "4 min")}
<ol style="line-height:1.45;font-size:8.7pt;margin:0">{rwl}</ol>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Items 2 and 8: <i>it takes</i> + time + <i>to</i>; every other pattern takes -ing.</li>
<li>B: item 3 can also be <i>I took forty minutes to fix…</i>, but <i>It took me…</i> is more natural.</li>
<li>Use it: 3 minutes, all oral.</li></ol>""")

    # Page 5 - Speaking
    tps = ["communication", "money and shopping", "work", "music and TV", "free time", "family life"]
    rows = "".join(f"<tr><td>{t}</td><td></td><td></td><td></td></tr>" for t in tps)
    b.page(f"""{sec(5, "Speaking: then and now", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: COMPARING GENERATIONS</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>the past</th><th>now</th><th>generalizing</th><th>being fair</th></tr>
<tr><td><i>When my parents were young, they used to… · Back then, people would…</i></td><td><i>Nowadays… · These days, young people…, whereas…</i></td><td><i>People of my generation tend to… · Older people often…</i></td><td><i>Not everyone, of course. · To be fair… · It depends on the person.</i></td></tr></table></div>
{audiocard(["65.2"])}
{sub("A", "Listen and repeat. Link the words: spent_hours, has_trouble.", "2 min", "65.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S652))}</p>
{sub("B", "Then and now. Make notes, then compare three generations with your teacher. Your teacher asks questions.", "8 min")}
<table style="font-size:8.4pt;margin:.5mm 0"><tr><th style="width:30mm"></th><th>my parents' generation</th><th>my generation</th><th>younger people</th></tr>{rows}</table>
{sub("C", "Discuss. What are the advantages and disadvantages of growing up with technology? Would you like to belong to a different generation?", "3 min")}
{sub("D", "Long turn. Tell your teacher about something an older (or younger) person taught you. What was it? How long did it take?", "3 min")}""",
    30, """<ol><li>B replaces the Linguahouse group discussion. Push the time patterns (<i>My parents spent hours -ing…, Young people have trouble -ing…</i>) and fair generalizations (<i>tend to, not everyone</i>).</li>
<li>C comes from the Linguahouse talking points. Last 3 minutes: wrap-up (two corrections, and ask <i>Can you now compare generations and say how you spend your time?</i>).</li></ol>""")

    # Homework
    pv = ["focus on", "go on", "grow up with", "walk into"]
    ps = [("Leo has", "grown up with", "technology all around him."), ("If you have to study, ", "focus on", "one thing at a time."),
          ("When Lourdes", "walked into", "the bank, she asked to speak to a person, not a machine."), ("Leo wants to", "go on", "a trip to the farm with his great-grandmother.")]
    psl = "".join(f'<li>{a}{"" if a.endswith(" ") else " "}{A(v, "min-width:24mm")} {z}</li>' for a, v, z in ps)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Phrasal verbs. Complete the sentences with the verbs from the box in the correct form.", "")}</div>{img('C', 30, 19)}</div>
<div class="bank">{" · ".join(pv)}</div>
<ol style="line-height:1.6;font-size:8.6pt;margin:0">{psl}</ol>
{sub("B", "Answer the questions in full sentences.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>How much time do you spend on social media every week?{lines(1)}</li><li>What did you have trouble learning when you were a child?{lines(1)}</li><li>How long did it take you to get here today?{lines(1)}</li></ol>
{lean.watch_out([("I spend two hours to study every day.", "I spend two hours studying every day.", "<i>spend time</i> + -ing."), ("I lose a lot of time on my phone.", "I waste a lot of time on my phone.", "<i>waste</i> time; <i>lose</i> = not find, or not win."), ("The youngs don't use landlines.", "Young people / The young don't use landlines.", "<i>the young</i> has no -s.")])}
{lean.writing_task(sub, "Write a post for Danny's blog: my generation and my parents' generation. What's different? What's the same?", "When my parents were my age, they…", ["communication and technology", "free time and work", "what each generation criticizes about the other", "at least three patterns (spend time -ing, have trouble -ing, it takes…)", "100–150 words"], "I can compare generations and talk about how I spend my time.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse phrasal verbs exercise, with new sentences. Read the writing at home and choose two mistakes to discuss in class.</p>""")

    b.extra("Audio script", f"""
{sub("65.1", "Danny's blog: four generations, one lunch (natural and slow; read by Danny)")}
<p style="font-size:8.4pt">The audio is the text on page 2, read in full.</p>
{sub("65.2", "Repeat: spend, waste, have trouble")}
<p>{" · ".join(S652)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 65 - Generation linkster")
