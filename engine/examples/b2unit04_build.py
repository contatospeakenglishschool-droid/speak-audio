# Speak! Independence B2 - Unit 04 "Wildlife" (all English) - lean format, B2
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
setup(band="B2 · UNIT 04", audio_json="audio_b2-unit-04.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-04"]
S041 = [x.split(": ", 1) for x in _r["04.1 Slow Paulista: the Amazon special"].split("\n")]
S042 = [x.split(": ", 1)[1] for x in _r["04.2 Repeat: future perfect continuous"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 04", "Wildlife", "Animals and their habitats · <b>the future perfect continuous</b>",
                       [("YOU CAN", "describe animals, their habitats and behavior, discuss how to protect wildlife, and say how long something will have been happening"),
                        ("LANGUAGE", "habitat · endangered species · beak · claws · fin · gills · hooves · paws · stripes · tusks · graze · pounce · scavenge · howl · squawk · butterflies in my stomach · no spring chicken"),
                        ("PRONUNCIATION", "weak forms in will have been (we'll've been sailing)")])
    df = {"beak": "the hard, pointed mouth of a bird", "claws": "the sharp, curved nails of a cat or a bird", "fin": "a thin, flat part a fish uses to swim",
          "gills": "the parts a fish uses to breathe under water", "hooves": "the hard feet of horses and cows", "paws": "the soft feet of dogs and cats",
          "stripes": "long lines of color, as on a zebra or a tiger", "tusks": "the two very long teeth of an elephant"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:18mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: wild Brazil", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What habitats and wildlife do you have in Brazil? Think of the rainforest, the coast, the wetlands, the savanna.", "Do you know any endangered species? Why are they in danger?", "Have you ever visited a protected area or a wildlife park?"], "START TALKING")}</div></div>
{sub("A", "Animal body parts. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which animals have hooves? And tusks?", "Name an animal with stripes and one with spots.", "Choose an animal: a shark, an eagle or a cheetah. Name as many body parts as you can."], "USE THE WORDS")}""",
    30, """<ol><li>Top box: the Linguahouse talking point on habitats, endangered species and protected areas, focused on Brazil. Teach <i>habitat</i> (countable and uncountable) and remind the student that <i>wildlife</i> is always uncountable.</li>
<li>A: the Linguahouse body-parts labeling, with definitions instead of pictures. Point out the irregular plural <i>hoof → hooves</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's podcast from the Amazon: true or false · what do the animals do? · infer meaning",
                      "the future perfect continuous (will have been + -ing) vs the future perfect simple", "How long by then? · simple or continuous? · Use it (oral)",
                      "weak forms (04.2) · describe and guess · agree or disagree · long turn: keeping a pet", "wildlife idioms · nature sounds · writing: an opinion essay"),
        """FEBRUARY: Danny is on his Amazon river boat trip (booked in B1 Review 8: ten days, sleeping in a hammock). He records a special episode of his podcast, Slow Paulista, with JONAS, the boat's guide (a one-off character; in May he'll have been guiding for twenty years). They talk about the howler monkeys that woke the whole boat at 5 a.m., macaws that squawk, vultures scavenging on the riverbank, cattle grazing on farms where there used to be forest, protected areas, the two jaguars Jonas has seen in twenty years (one ready to pounce), and the pink dolphins in the evening. Danny still hasn't seen a jaguar. The Linguahouse lesson is vocabulary only (habitats, nature sounds, body parts, animal verbs with video clips, idioms, talking points); we wrote the listening and added the B2 grammar point.""",
        """<i>By May I'll be working here for twenty years</i> instead of <i>I'll have been working</i>; the continuous form with state verbs (<i>will have been knowing</i>); <i>wildlifes</i> (uncountable).""",
        "Track 04.1 Slow Paulista: the Amazon special (Danny and Jonas; natural and slow) · Track 04.2 Repeat: future perfect continuous"))

    # Page 2 - Listening
    tf = [("Danny is recording the episode in São Paulo.", "F: on a river boat in the Amazon"), ("Jonas started working as a guide at nineteen.", "T"),
          ("The howler monkeys woke up everybody on the boat.", "T"), ("Jonas thinks vultures are useless.", "F: they keep the river clean"),
          ("Jonas has seen a lot of jaguars.", "F: only two in twenty years"), ("Danny has already seen a jaguar on this trip.", "F: not yet")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    wh = [("howler monkeys", "howl, to tell other groups the forest is theirs"), ("macaws", "squawk; their beak can crack a nut"),
          ("vultures", "scavenge: they feed on dead animals"), ("cows on the farms", "graze by the water"), ("the jaguar on the beach", "was watching birds, ready to pounce")]
    whl = "".join(f'<li><b>{s}</b> {A(n, "min-width:40mm")}</li>' for s, n in wh)
    b.page(f"""{sec(2, "Listening: Slow Paulista, the Amazon special", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">February. Danny is on his ten-day river boat trip in the Amazon. He records an episode of his podcast with <b>Jonas</b>, the boat's guide.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["04.1 · NATURAL", "04.1 · SLOW"])}
{sub("B", "Listen again. What do these animals do, according to Jonas?", "3 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.55">{whl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> What does Jonas mean by <i>Welcome to my office</i>? And why does he say <i>I'm no spring chicken</i>? {A("the river and the forest are where he works · he is not young anymore, but he was still nervous (he had butterflies in his stomach)", "min-width:30mm")}</p>
{talk(["Would you like to sleep in a hammock on a boat for ten days? Why or why not?", "Which animal from the podcast would you most like to see?", "Jonas says protected areas are very important. Do you agree?"])}""",
    30, """<ol><li>A: play the natural version first; the slow version is only for checking. Before listening, ask: <i>What animals do you think Danny will see?</i></li>
<li>Ask the student to find three sentences with <i>will have been</i> + -ing (<i>I'll have been guiding · we'll have been sailing · I'll have been sleeping</i>). They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.future_perfect_continuous)

    # Page 4 - Practice
    fp = [("By May, Jonas", "guide", "will have been guiding", "visitors for twenty years."),
          ("By the time Danny gets back to São Paulo, he", "travel", "will have been traveling", "for almost two weeks."),
          ("By the end of this year, my sister", "study", "will have been studying", "medicine for four years."),
          ("At ten o'clock, the passengers", "watch", "will have been watching", "the dolphins for an hour."),
          ("Next year, scientists", "monitor", "will have been monitoring", "this reef for half a century."),
          ("Don't call me at seven. I", "work", "will have been working", "all day, and I'll be exhausted.")]
    fpl = "".join(f"<li>{a} {gap(c, 36)} ({v}) {z}</li>" for a, v, c, z in fp)
    sc = [(["will have taken", "will have been taking"], "will have taken", "By the end of the trip, I {} over two thousand photos."),
          (["will have waited", "will have been waiting"], "will have been waiting", "When you arrive, the guide {} for two hours."),
          (["will have rained", "will have been raining"], "will have been raining", "By the time it stops, it {} for three days."),
          (["will have learned", "will have been learning"], "will have learned", "By the end of the course, you {} five hundred new words."),
          (["will have known", "will have been knowing"], "will have known", "In June, my parents {} each other for forty years.")]
    scl = "".join(f"<li>{s.format(ch(o, a))}</li>" for o, a, s in sc)
    b.page(f"""{sec(4, "Practice: by Sunday, we'll have been sailing for ten days", "10 min")}
{sub("A", "Complete with the future perfect continuous of the verbs.", "4 min")}
<ol style="line-height:1.75;font-size:8.5pt;margin:0">{fpl}</ol>
{sub("B", "Simple or continuous? Choose the correct form.", "3 min")}
<ol style="line-height:1.65;font-size:8.5pt;margin:0">{scl}</ol>
{talk(["How long will you have been studying English by the end of this year?", "By your next birthday, how long will you have been living in your home?", "What will you have been doing all day by 6 p.m. today?", "How long will you have been working or studying when you retire or graduate?", "Which wild animal would you love to see in its natural habitat?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: ask the student to say the contracted form aloud (<i>he'll have been traveling</i>).</li>
<li>B: item 1 and item 4 have a number (simple); item 5 is a state verb (<i>know</i>), so the continuous form is wrong.</li>
<li>Use it: push for full answers with <i>by</i> and <i>for</i>.</li></ol>""")

    # Page 5 - Speaking
    animals = ["a shark", "a zebra", "an eagle", "an elephant", "a cheetah", "a snake", "a jaguar", "a pink dolphin"]
    st = ["Zoos do more good than harm.", "Wild animals should never be kept as pets.", "Wearing fur should be illegal.", "Tourism helps to protect wildlife."]
    b.page(f"""{sec(5, "Speaking: wild, wonderful and in danger", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: DESCRIBING ANIMALS AND GIVING OPINIONS</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>describing</th><th>giving an opinion</th><th>suggesting solutions</th></tr>
<tr><td><i>It has… (sharp claws, a long beak) · It lives in… · It feeds on… · It's known for…</i></td><td><i>As far as I'm concerned, … · I can see both sides, but… · It's a shame that…</i></td><td><i>One solution would be to… · The government ought to… · If more people…, …</i></td></tr></table></div>
{audiocard(["04.2"])}
{sub("A", "Listen and repeat. Notice the weak forms: we'll have been = /wiːləv bɪn/.", "2 min", "04.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S042))}</p>
{sub("B", "Describe and guess. Choose an animal and describe its body, habitat and behavior without saying its name. Your teacher guesses. Then change roles.", "5 min")}
<div class="bank">{" · ".join(animals)}</div>
{sub("C", "Agree or disagree? Give reasons and examples.", "5 min")}
<ol style="line-height:1.4;font-size:8.4pt;margin:0">{"".join(f"<li>{s}</li>" for s in st)}</ol>
{sub("D", "Long turn (1 minute to plan, 2 minutes to talk): What are the pros and cons of keeping a pet? What is the most unusual pet you have ever seen?", "4 min")}""",
    32, """<ol><li>B: from the Linguahouse body-parts game. Encourage the verbs from the podcast (<i>graze, pounce, scavenge</i>) and the sounds from the homework.</li>
<li>C and D come from the Linguahouse talking points. Push for <i>As far as I'm concerned…</i> and a concrete example.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("My boss shouts a lot, but she never fires anyone. She's all bark and no", "bite", "."),
           ("I had", "butterflies", "in my stomach before my first class."),
           ("Since he started acting classes, he has really come out of his", "shell", "."),
           ("Trying to change my father's mind is like beating a dead", "horse", "."),
           ("My uncle is no spring", "chicken", ", but he still plays soccer every weekend."),
           ("With no password on your Wi-Fi, you're a sitting", "duck", "for hackers."),
           ("He said he was working late again. His wife is starting to smell a", "rat", "."),
           ("We had a", "whale", "of a time at the beach.")]
    idl = "".join(f"<li>{a} {gap(w, 18)}{'' if z[0] in '.,' else ' '}{z}</li>" for a, w, z in idi)
    ibank = sorted(w for _, w, _ in idi)
    snd = [("roar", "a lion"), ("chirp", "a bird"), ("howl", "a wolf"), ("grunt", "a pig"), ("quack", "a duck"), ("cluck", "a chicken"), ("squawk", "a parrot"), ("neigh", "a horse")]
    sndl = "".join(f"<li>{v} like {A(a, 'min-width:16mm')}</li>" for v, a in snd)
    sbank = sorted(a for _, a in snd)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Wildlife idioms. Complete with: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.5;font-size:8.4pt;margin:0">{idl}</ol></div>{img('C', 30, 22)}</div>
<div class="box" style="margin:1mm 0"><h4>NATURE SOUNDS: COMPLETE THE SIMILES</h4><div class="bank" style="margin:0 0 .5mm">{" · ".join(sbank)}</div>
<ol style="line-height:1.6;font-size:8.5pt;margin:0;columns:4;column-gap:4mm">{sndl}</ol></div>
{lean.watch_out([("Brazil has amazing wildlifes.", "Brazil has amazing wildlife.", "<i>wildlife</i> is uncountable."), ("By May I'll be working here for twenty years.", "By May I'll have been working here for twenty years.", "duration up to a future point."), ("The dog is smelling my bag.", "The dog is sniffing my bag.", "<i>sniff</i> = smell on purpose, in short breaths.")])}
{lean.writing_task(sub, "Write an opinion essay: “Zoos should be closed.” Do you agree or disagree? Give two or three reasons, mention the opposite view, and finish with your conclusion.", "Many people love visiting zoos, but…", ["an introduction with your opinion", "two or three reasons with examples", "the opposite view (Some people argue that…)", "a conclusion", "150–200 words"], "I can describe animals and their habitats, discuss how to protect wildlife, and say how long something will have been happening.", words="150–200")}""",
    25, """<p>Check A and the similes in 3 minutes at the start of the next class. A and the similes come from the Linguahouse lesson, with new original sentences for the idioms (<i>beat a dead horse</i> is the American form). Read the essay at home and choose two mistakes to discuss in class. Next class: Unit 05, Visiting Brazil.</p>""")

    b.extra("Audio script", f"""
{sub("04.1", "Slow Paulista: the Amazon special (natural and slow; Danny and Jonas)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S041)}</div>
{sub("04.2", "Repeat: future perfect continuous")}
<p>{" · ".join(S042)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 04 - Wildlife")
