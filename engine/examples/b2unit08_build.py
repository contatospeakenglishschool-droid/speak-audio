# Speak! Independence B2 - Unit 08 "Feelings" (all English) - lean format, B2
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
setup(band="B2 · UNIT 08", audio_json="audio_b2-unit-08.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-08"]
S081 = [x.split(": ", 1) for x in _r["08.1 A call to Chicago"].split("\n")]
S082 = [x.split(": ", 1)[1] for x in _r["08.2 Repeat: wishes and regrets"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def img(l, w, h):
        return f'<div style="width:{w}mm;flex-shrink:0;border-radius:2mm;overflow:hidden;border:.8pt solid #c9dfe3"><img src="{photo(l)}" style="width:{w}mm;height:{h}mm;object-fit:cover;display:block"></div>'
    def gap(w, mm=24):
        return R(w) if T else f'<span style="display:inline-block;border-bottom:.6pt solid #888;min-width:{mm}mm">&nbsp;</span>'

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B2 · UNIT 08", "Feelings", "Emotions, regrets and complaints · <b>wish and if only + past perfect, wish + would</b>",
                       [("YOU CAN", "describe feelings with precise and extreme adjectives, talk about regrets, and complain politely about other people's habits"),
                        ("LANGUAGE", "cheerful · content · envious · frustrated · grateful · indifferent · miserable · moody · furious · heartbroken · terrified · thrilled · mixed feelings · over the moon · deep down"),
                        ("PRONUNCIATION", "the hidden 'd in I wish I'd called")])
    df = {"cheerful": "smiling a lot and always positive", "content": "satisfied with what you have", "envious": "wanting what somebody else has",
          "frustrated": "annoyed because you can't do what you want", "grateful": "thankful to someone who has helped you",
          "indifferent": "not caring one way or the other", "miserable": "very unhappy because everything is going wrong",
          "moody": "happy one minute and sad the next"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:20mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: how are you really feeling?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How do you usually tell your family big news: in person, on a call or by message?", "Is it easy for you to talk about your feelings? Why or why not?", "When was the last time you felt really grateful to someone?"], "START TALKING")}</div></div>
{sub("A", "Feelings. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which of these feelings are pleasant, unpleasant or neutral?", "What makes you feel frustrated at work or in your studies?", "Do you know someone who is always cheerful? How do they do it?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: introduces the listening (Danny tells his mother big news on a call).</li>
<li>A: the Linguahouse "pleasant and unpleasant feelings" list. Then ask the student to sort the words: pleasant (<i>cheerful, content, grateful</i>), unpleasant (<i>envious, frustrated, miserable, moody</i>), neutral (<i>indifferent</i>). Note that <i>content</i> (adjective) is stressed con<b>TENT</b>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny calls his mother: true or false · who says it? · infer feelings",
                      "wish / if only + past perfect (regrets) · wish + would (complaints) · wish + past simple / could (present)", "Extreme adjectives · regrets and complaints · Use it (oral)",
                      "the hidden 'd (08.2) · wishes and regrets · role-play: big news · long turn: regrets", "feelings idioms · nouns from adjectives · writing: a story", "Listening"),
        """APRIL. Danny finally video-calls his mother RITA in Chicago (she has been trying to call all week). He has mixed feelings: CITY STEPS has offered him a full-time job as a SENIOR GUIDE until December, so he WON'T go home in May as he promised. He will go home at the end of the year. Rita has cleaned his room twice; part of her is heartbroken, but deep down she is proud. She only wishes he would call more often (they agree: every Sunday) and that Danny's uncle (Uncle Mike) would stop asking when Danny is coming home. Danny says Mrs. Lima feeds him like a king; Rita may come and see "this famous hostel" one day (not a plan). This is Danny's decision to stay for his second year (block 1 of the B2 story). The Linguahouse lesson is vocabulary only (feelings, extreme adjectives, nouns, idioms); we wrote the listening and added the B2 grammar point.""",
        """<i>I wish I didn't promise</i> for a past regret; <i>would have</i> after <i>wish</i> and <i>if only</i> (<i>If only I would have listened</i>); <i>I wish I would…</i> about yourself; very + extreme adjective (<i>very furious</i>).""",
        "Track 08.1 A call to Chicago (Danny and Rita; natural and slow) · Track 08.2 Repeat: wishes and regrets"))

    # Page 2 - Listening
    tf = [("Rita has been trying to call Danny for a week.", "T"), ("Danny's new job is part-time.", "F: full time"),
          ("Danny had promised to be home in May.", "T"), ("Rita is furious with Danny.", "F: frustrated, but proud"),
          ("They agree to talk once a month.", "F: every Sunday"), ("Rita has booked a flight to São Paulo.", "F: maybe one day")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("I wish I hadn't promised.", "Danny"), ("I wish you weren't so far away.", "Rita"), ("I've already cleaned your room twice.", "Rita"),
           ("I was terrified you'd be furious.", "Danny"), ("If only you could meet them all.", "Danny")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:16mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: a call to Chicago", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">April. Danny promised his mother, Rita, that he would be home in Chicago in May. Now he has some news for her.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["08.1 · NATURAL", "08.1 · SLOW"])}
{sub("B", "Listen again. Who says it: Danny or Rita?", "3 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.55">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> How does Rita really feel? Find two different feelings. And why does she say <i>Then wear sunscreen!</i> at the end? {A("heartbroken / frustrated, but deep down proud · she is joking: she still wants to take care of him", "min-width:30mm")}</p>
{talk(["Do you think Danny made the right decision? Why?", "How would your family react to news like this?", "Have you ever broken a promise for a good reason?"])}""",
    30, """<ol><li>A: play the natural version first; the slow version is only for checking. Before listening, ask: <i>What news do you think Danny has?</i></li>
<li>Ask the student to find sentences with <i>wish</i> and <i>if only</i> (<i>I wish I had called · I wish I hadn't promised · I wish you weren't · I wish you would call · If only you could…</i>). They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.wish_past_regrets)

    # Page 4 - Practice
    ex = [("She was very pleased with her exam results.", "thrilled / delighted"), ("I felt very bad after I forgot my best friend's birthday.", "terrible / awful"),
          ("He was very angry when someone scratched his new car.", "furious"), ("We were very scared when the plane started shaking.", "terrified / petrified"),
          ("After the twelve-hour flight, I was very tired.", "exhausted"), ("She was very sad when her dog died.", "heartbroken")]
    exl = "".join(f"<li>{s} → absolutely {A(a, 'min-width:28mm')}</li>" for s, a in ex)
    wi = [("I didn't bring a jacket, and now I'm freezing.", "I wish I had brought a jacket."),
          ("I told my boss what I really thought of him.", "I wish I hadn't told my boss what I really thought of him."),
          ("My neighbor plays loud music every night.", "I wish my neighbor would stop playing loud music every night."),
          ("I can't speak Italian, and my partner's family is from Rome.", "I wish I could speak Italian."),
          ("My brother always borrows my things without asking.", "I wish my brother wouldn't borrow my things without asking.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    b.page(f"""{sec(4, "Practice: absolutely furious, if only…", "10 min")}
{sub("A", "Rewrite with an extreme adjective: delighted · exhausted · furious · heartbroken · terrible · terrified.", "3 min")}
<ol style="line-height:1.6;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Write a wish or a complaint with I wish.", "4 min")}
<ol style="line-height:1.4;font-size:8.4pt;margin:0">{wil}</ol>
{talk(["What do you wish you had done differently when you were younger?", "What do you wish people would stop doing in public places?", "What skill do you wish you could learn quickly?", "Complete: If only I had…"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: the Linguahouse extreme adjectives, with new sentences. Remind the student: <i>absolutely</i> or <i>really</i> with extreme adjectives, never <i>very</i> (<i>very furious</i> is wrong).</li>
<li>B: item 1 and 2 are past regrets (past perfect); 3 and 5 are complaints (<i>would</i>); 4 is a present ability (<i>could</i>).</li></ol>""")

    # Page 5 - Speaking
    card = ("You are the student's parent (or partner). They have just been offered a great job abroad for one year. You have mixed feelings: you are proud, but you will miss them and you are worried. React with feelings, ask questions (Where will you live? When will you come back? Why didn't you tell me earlier?) "
            "and make a few complaints with I wish you would… / I wish you had… Accept the news at the end.")
    b.page(f"""{sec(5, "Speaking: mixed feelings", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: SHARING FEELINGS AND BREAKING NEWS</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>breaking news</th><th>reacting</th><th>regrets and complaints</th></tr>
<tr><td><i>I've got some news, and I have mixed feelings about it. · I don't know how to say this, but… · Please don't be upset, but…</i></td><td><i>I'm over the moon for you! · Part of me is…, but deep down… · I can't believe it!</i></td><td><i>I wish you had told me earlier. · If only I'd known. · I just wish you would…</i></td></tr></table></div>
{audiocard(["08.2"])}
{sub("A", "Listen and repeat. Notice the weak 'd: I wish I'd = I wish I had.", "2 min", "08.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S082))}</p>
{sub("B", "Wishes and regrets. Complete the sentences for you. Then tell your teacher and explain.", "5 min")}
<p style="font-size:8.5pt;line-height:1.9;margin:0">I wish I had… {gap("", 40)} &nbsp; I wish I hadn't… {gap("", 40)}<br>I wish I could… {gap("", 40)} &nbsp; I wish people would… {gap("", 36)}</p>
{sub("C", "Role-play. You have just been offered a great job abroad for a year. Tell your teacher, who is your parent or partner and has mixed feelings.", "5 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Long turn (1 minute to plan, 2 minutes to talk): Is it worse to regret something you did or something you didn't do? Give examples.", "4 min")}""",
    32, """<ol><li>B: the student's sentences are personal; correct only the form. Share one of your own regrets so it becomes a conversation.</li>
<li>C: inspired by the listening. Push for feelings vocabulary and <i>wish</i> in the reactions. Then change roles if there is time.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("was over the moon", "was extremely happy"), ("deep down", "behind the outward appearance"), ("had a change of heart", "changed her attitude or feelings"),
           ("have mixed feelings", "have conflicting emotions"), ("save face", "avoid embarrassment and keep your dignity"), ("swallow your pride", "accept something embarrassing, like admitting you were wrong")]
    isent = [("When Danny called with the news, Rita had", "mixed feelings", "about it."), ("Uncle Mike looks tough, but", "deep down", "he's very sensitive."),
             ("My sister didn't want a dog, but she", "had a change of heart", "when she saw the puppy."), ("I was", "over the moon", "when I got the job."),
             ("Just", "swallow your pride", "and say sorry to her."), ("He said he left the team because he was tired, just to", "save face", ".")]
    ibank = sorted(i for _, i, _ in isent)
    isl = "".join(f"<li>{a} {gap(w, 30)}{'' if z.startswith('.') else ' '}{z}</li>" for a, w, z in isent)
    nn = [("anxious", "anxiety"), ("exhausted", "exhaustion"), ("frustrated", "frustration"), ("grateful", "gratitude"), ("envious", "envy"), ("indifferent", "indifference")]
    nnl = "".join(f"<li>{a} → {A(n, 'min-width:20mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Feelings idioms. Complete with: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.5;font-size:8.3pt;margin:0">{isl}</ol></div>{img('C', 30, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: NOUNS FOR FEELINGS</h4>
<ol style="line-height:1.6;font-size:8.5pt;margin:0;columns:3;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I wish I didn't say that.", "I wish I hadn't said that.", "past regret = past perfect."), ("I was very furious.", "I was absolutely furious.", "no <i>very</i> with extreme adjectives."), ("I wish I would have a car.", "I wish I had a car.", "no <i>would</i> about yourself.")])}
{lean.writing_task(sub, "Write a short story for a website's writing competition. The story must end with the words: “If only I had listened.”", "It was a beautiful morning, and nobody could have imagined that…", ["a clear beginning, middle and end", "at least three feelings words (extreme adjectives or idioms)", "past tenses: past simple, past continuous, past perfect", "the final line: If only I had listened.", "150–200 words"], "I can describe feelings with precise and extreme adjectives, talk about regrets, and complain politely about other people's habits.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. A comes from the Linguahouse idioms exercise, with new sentences; the nouns come from its adjectives + nouns table (<i>gratitude</i> is more common than <i>gratefulness</i>). Read the story at home and choose two mistakes to discuss in class. Next class: Unit 09, Photography.</p>""")

    b.extra("Audio script", f"""
{sub("08.1", "A call to Chicago (natural and slow; Danny and Rita)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S081)}</div>
{sub("08.2", "Repeat: wishes and regrets")}
<p>{" · ".join(S082)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 08 - Feelings")
