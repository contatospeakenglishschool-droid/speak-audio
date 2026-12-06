# Speak! Progress B1 - Unit 78 "Winter words" (all English) - lean B1 format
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
setup(band="B1 · UNIT 78", audio_json="audio_b1-unit-78.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-78"]
S781 = [l.split(": ", 1) for l in _r["78.1 Snowed in and a summer Christmas"].split("\n")]
S782 = [x.split(": ", 1)[1] for x in _r["78.2 Repeat: contrast and winter words"].split("\n")]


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
    def match(left, right_of, title_l=None):
        rs = sorted(set(right_of[x] for x in left))
        ll = "".join(f"<li>{x} {A(chr(97 + rs.index(right_of[x])), 'min-width:8mm')}</li>" for x in left)
        rl = "".join(f"<li style='list-style:none'><b>{chr(97 + i)}</b> {r}</li>" for i, r in enumerate(rs))
        return f'<div style="display:flex;gap:4mm"><ol style="flex:1;line-height:1.45;font-size:8.3pt;margin:0">{ll}</ol><ul style="flex:1;line-height:1.45;font-size:8.3pt;margin:0;padding:0">{rl}</ul></div>'

    # Page 1 - Warm-up
    cover = cover_html(T, "LEVEL B1 · UNIT 78", "Winter words", "Winter vocabulary · <b>whereas · while · unlike · compared with</b>",
                       [("YOU CAN", "talk about winter and compare two places, seasons or people"),
                        ("LANGUAGE", "blanket · fireplace · gloves · hot chocolate · scarf · sled · snowman · sweater · winter weather · whereas · while · unlike · compared with"),
                        ("PRONUNCIATION", "whereas: stress on the second syllable (where-AS); snowed in")])
    words = ["blanket", "fireplace", "gloves", "hot chocolate", "scarf", "sled", "snowman", "sweater"]
    df = {"blanket": "You put it on your bed or on your legs to keep warm.", "fireplace": "Wood burns in it, inside the house.",
          "gloves": "You wear them on your hands.", "hot chocolate": "a warm, sweet drink for cold days",
          "scarf": "You wear it around your neck.", "sled": "You sit on it and slide down a snowy hill.",
          "snowman": "a figure made of snow, often with a carrot nose", "sweater": "a warm top, often made of wool"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: winter, near and far", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What do you like and not like about winter?", "What do you like to do in winter?", "What is the weather like in your city in winter? Do you enjoy it?"], "START TALKING")}</div></div>
{sub("A", "Winter objects. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0">{kwl}</ol>
{talk(["Do you have a scarf or gloves? When do you use them?", "Have you ever sat by a fireplace?", "Would you like to build a snowman one day?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. Many Brazilian students have never seen snow; that's fine, they can talk about cold days in the south of Brazil or about movies.</li>
<li>A comes from the Linguahouse winter objects. Ask the student which objects they use in a Brazilian winter.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Snowed in and a summer Christmas · true or false · who says it? · think about it",
                      "whereas · while + sentence · unlike · compared with + noun", "Choose the correct word · join the sentences · Use it (oral)",
                      "contrast (78.2) · winter weather · winter collocations · two winters (discussion)", "winter sports · winter phrases · watch out · writing: two places in December"),
        """The Linguahouse lesson is winter vocabulary (objects, sports, weather, collocations and phrases). We kept all the word groups and put them in our story. Scene 1: on December 20, Danny has a video call with his mother, Rita, in Chicago: a blizzard, they're snowed in, it's bitterly cold with the wind chill, a blanket of snow; Uncle Mike shoveled snow and is staying indoors. Danny, in shorts in a hot São Paulo, passed his Portuguese exam yesterday; it's his first Christmas away from home. Scene 2: Carol arrives at the airport (Ana and Danny meet her): <i>Compared with Orlando, this is a sauna</i>; she has never seen snow, like Leo, and has a singing snowman for him. The vocabulary lesson has no grammar, so we added a new B1 point the story needs: contrast with <i>whereas, while, unlike, compared with</i>.""",
        """<i>Different of you</i> (→ <i>Unlike you</i>); <i>Unlike in Chicago is cold</i> (→ a noun after <i>unlike</i>); <i>Whereas I love winter.</i> alone (→ two parts). Pronunciation: <i>whereas</i> is stressed on the second syllable. Brazilian winters are mild, so give the student words for real experiences too: <i>freezing, foggy, frosty</i>.""",
        "Track 78.1 Snowed in and a summer Christmas (natural and slow; Rita, Danny, Carol and Ana) · Track 78.2 Repeat: contrast and winter words"))

    # Page 2 - Listening
    tf = [("Rita is snowed in because of a blizzard.", "T"), ("Rita isn't cold because the heating is on.", "F: it's bitterly cold"),
          ("Danny passed his Portuguese exam.", "T: yesterday"), ("In São Paulo, the sun goes down at five in December.", "F: at seven"),
          ("Carol has seen snow many times.", "F: only in movies"), ("Carol has a present for Leo.", "T: a singing snowman")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("Unlike you, I love winter.", "Rita"), ("I speak like a local... a very slow local.", "Danny"), ("Compared with Orlando, this is a sauna.", "Carol"),
           ("He asks for snow every Christmas.", "Ana"), ("Keep warm... I mean, keep cool!", "Rita")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:16mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: snowed in and a summer Christmas", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt"><b>Scene 1:</b> December 20. Danny has a video call with his mother, Rita, in Chicago. <b>Scene 2:</b> That afternoon, Carol arrives at the airport in São Paulo.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["78.1 · NATURAL", "78.1 · SLOW"])}
{sub("B", "Listen again. Who says it?", "3 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.55">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Rita change “keep warm” to “keep cool”? {A("because it's summer and very hot in São Paulo", "min-width:30mm")}</p>
{talk(["Which winter words did you hear in the conversation?", "Would you prefer Christmas in the snow or at the beach? Why?", "Have you ever spent a holiday away from home? How did you feel?"])}""",
    32, """<ol><li>A: Item 2: Rita has the heating on, but she's wearing a scarf and gloves inside.</li>
<li>Ask the student to find the winter words in scene 1: <i>blizzard, snowed in, bitterly cold, wind chill, a blanket of snow, shovel snow, stay indoors, fireplace, hot chocolate</i>. Then the contrast words: <i>whereas, unlike, compared with, while</i>.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.contrast_whereas_unlike)

    # Page 4 - Practice
    pc = [("Chicago is freezing,", ["whereas", "unlike"], "whereas", "São Paulo is hot."), ("", ["Unlike", "Whereas"], "Unlike", "Danny, Rita loves winter."),
          ("", ["Compared with", "While"], "Compared with", "last year, this Christmas is very hot."), ("Carol has never seen snow,", ["while", "unlike"], "while", "Rita sees it every winter."),
          ("", ["Unlike", "Whereas"], "Unlike", "my brother, I hate the cold."), ("", ["Compared with", "Whereas"], "Compared with", "Orlando, São Paulo is a sauna."),
          ("Her English is perfect,", ["whereas", "unlike"], "whereas", "my Portuguese isn't."), ("", ["Like", "Unlike"], "Like", "Leo, Carol has never built a snowman.")]
    cl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in pc)
    jn = [("Chicago is dark at five. São Paulo is light until seven.", "whereas", "Chicago is dark at five, whereas São Paulo is light until seven."),
          ("Rita loves winter. Danny doesn't.", "unlike", "Unlike Danny, Rita loves winter."),
          ("Orlando is warm. São Paulo is hotter.", "compared with", "Compared with Orlando, São Paulo is hotter."),
          ("Uncle Mike is staying indoors. Danny is going to the beach.", "while", "Uncle Mike is staying indoors, while Danny is going to the beach.")]
    jnl = "".join(f'<li>{s} <b>({w})</b><br>{R(a) if T else lines(1)}</li>' for s, w, a in jn)
    use = ["Compare your city with another city you know.", "Compare summer and winter in your city.", "Name one way you are unlike your best friend.",
           "Compared with five years ago, what is different in your life?", "Compare your weekdays and your weekends with whereas."]
    b.page(f"""{sec(4, "Practice: unlike you, I love winter", "10 min")}
{sub("A", "Choose the correct word.", "3 min")}
<ol style="line-height:1.7;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Join the sentences with the word in brackets.", "4 min")}
<ol style="line-height:1.45;font-size:8.5pt;margin:0">{jnl}</ol>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Items with a full sentence after the gap take <i>whereas / while</i>; items with a noun take <i>unlike / compared with</i>. Item 8: Leo has never seen snow either, so <i>like</i> (similar).</li>
<li>B: other correct answers are possible (e.g. <i>Whereas Chicago is dark at five, São Paulo…</i>; <i>Rita loves winter, unlike Danny.</i>).</li>
<li>Use it: 3 minutes, all oral.</li></ol>""")

    # Page 5 - Speaking
    wx = {"It's cold and everything is white. Snowflakes are falling.": "snowy", "I can't see well. I see shapes, but I don't know what they are.": "foggy",
          "It's really, really cold. Put on your hat and gloves!": "freezing", "It's very windy and big black clouds are coming.": "stormy",
          "We can't go anywhere. There's too much snow and wind.": "a blizzard", "There's ice on everything. I need to clean the windshield.": "frosty"}
    co = {"build": "a snowman", "throw": "snowballs", "slip": "on the ice", "keep": "warm", "stay": "indoors", "shovel": "snow"}
    b.page(f"""{sec(5, "Speaking: two winters", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: COMPARING PLACES</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>asking</th><th>comparing</th><th>reacting</th></tr>
<tr><td><i>What's it like in… in December? · Is it colder than…?</i></td><td><i>…, whereas… · Unlike…, … · Compared with…, …</i></td><td><i>I can't imagine that! · That sounds cozy. · Really? I had no idea.</i></td></tr></table></div>
{audiocard(["78.2"])}
{sub("A", "Listen and repeat. Stress: where-AS.", "2 min", "78.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S782))}</p>
{sub("B", "Winter weather. Match the descriptions with the words.", "3 min")}
{match(list(wx), wx)}
{sub("C", "Winter collocations. Match the verbs with the words. Then say a sentence with each one.", "4 min")}
{match(list(co), co)}
{sub("D", "Discuss. What are the advantages and disadvantages of winter? How can you keep warm? Compare a winter in Brazil with a winter in a cold country.", "5 min")}""",
    30, """<ol><li>B and C come from the Linguahouse weather words and collocations. In C, ask for a personal sentence: <i>I've never thrown snowballs, whereas my cousin in Canada…</i></li>
<li>D comes from the Linguahouse talking point: push for <i>whereas, unlike, compared with</i> in every answer.</li>
<li>Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now talk about winter and compare two places?</i>).</li></ol>""")

    # Homework
    sp = [("I enjoy", "ice skating", "at the mall, but I always hold onto the side."), ("My legs go in different directions when I try", "skiing", "on a mountain."),
          ("", "Snowboarding", "is similar to surfing: you stand on one board."), ("", "Ice hockey", "is a fast game on ice with sticks and a puck."),
          ("", "Ski jumping", "is exciting to watch: athletes fly through the air."), ("We went", "sledding", "down the hill, but the seat was very hard.")]
    spl = "".join(f"<li>{a} {gap(w, 24)} {z}</li>" for a, w, z in sp)
    sports = sorted(w.lower() for _, w, _ in sp)
    ph = {"We might be snowed in tomorrow,": "so let's buy food today.", "Some animals hibernate in winter;": "they sleep until spring.",
          "With the wind chill,": "it feels colder than the forecast.", "Temperatures will stay below zero": "until March.",
          "There's a blanket of snow on the city,": "and everything is white and quiet.", "It's bitterly cold,": "so turn up the heating."}
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Winter sports. Complete the sentences: " + " · ".join(sports) + ".", "")}
<ol style="line-height:1.55;font-size:8.5pt;margin:0">{spl}</ol></div>{img('C', 30, 22)}</div>
{sub("B", "Winter phrases. Match the two halves.", "")}
{match(list(ph), ph)}
{lean.watch_out([("Different of you, I like snow.", "Unlike you, I like snow.", "<i>unlike</i> + noun or pronoun."), ("Unlike in Chicago is cold, here is hot.", "Chicago is cold, whereas São Paulo is hot.", "two sentences: <i>whereas / while</i>."), ("Compared Orlando, it's hot.", "Compared with Orlando, it's hot.", "don't forget <i>with</i> or <i>to</i>.")])}
{lean.writing_task(sub, "Write a short blog post: “December in two places”. Compare December in your city with December in a city you know or would like to visit.", "In my city, December is hot and sunny, whereas in…", ["the weather and the days", "what people wear, eat and do", "how people celebrate", "whereas, while, unlike and compared with", "100–150 words"], "I can talk about winter and compare two places, seasons or people.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse winter sports and B from the winter phrases. Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 79, Phrasal verbs (Christmas Eve at Ana's family).</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("78.1", "Snowed in and a summer Christmas (natural and slow; Rita, Danny, Carol and Ana)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S781)}</div>
{sub("78.2", "Repeat: contrast and winter words")}
<p>{" · ".join(S782)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 78 - Winter words")
