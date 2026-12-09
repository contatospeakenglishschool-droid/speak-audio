# Speak! Independence B2 - Unit 06 "Talking about the natural world" (all English) - lean format, B2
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
setup(band="B2 · UNIT 06", audio_json="audio_b2-unit-06.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-06"]
S061 = [x.split(": ", 1) for x in _r["06.1 Slow Paulista: Nadia and the natural world"].split("\n")]
S062 = [x.split(": ", 1)[1] for x in _r["06.2 Repeat: quantifiers"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 06", "<span style=\"font-size:78%\">Talking about the natural world</span>", "Landscapes, wild places and extreme weather · <b>advanced quantifiers</b>",
                       [("YOU CAN", "describe landscapes and natural places, talk about natural disasters and protecting nature, and use quantifiers with precision"),
                        ("LANGUAGE", "cave · geyser · glacier · iceberg · lagoon · plain · stream · valley · avalanche · blizzard · drought · earthquake · flood · hurricane · tornado · tsunami"),
                        ("PRONUNCIATION", "stress in quantifiers (VEry FEW · a FEW · PLENty of)")])
    df = {"cave": "a large hole in the side of a hill or under the ground", "geyser": "a hot spring that shoots water and steam into the air",
          "glacier": "a huge mass of ice that moves very slowly", "iceberg": "a very large piece of ice floating in the sea",
          "lagoon": "an area of sea water separated from the ocean by sand or rocks", "plain": "a large area of flat land",
          "stream": "a small, narrow river", "valley": "low land between hills or mountains"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:18mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: land and water", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How important is nature to you? Why?", "Where is the best place in your country to see or experience nature?", "How does being in nature make you feel?"], "START TALKING")}</div></div>
{sub("A", "Land and water. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which of these can you find in Brazil? Where?", "Look at the photo. What can you see? Use three words from A.", "Which would you most like to see: a glacier, a geyser or an iceberg?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: three of the Linguahouse conversation questions (1, 2 and 19) as a warm-up.</li>
<li>A: the Linguahouse "Land and sea" vocabulary list, turned into definitions. The photo shows a valley with a stream running across a plain. Point out the pronunciation of <i>geyser</i> (/ˈɡaɪzər/ in American English) and <i>glacier</i> (/ˈɡleɪʃər/).</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny interviews Nadia about her road trip and the natural world: true or false · which quantifier? · infer meaning",
                      "few / a few, little / a little, quite a few, plenty of · each / every · whole / all", "Choose the quantifier · correct the mistakes · Use it (oral)",
                      "stress in quantifiers (06.2) · describe a place · discussion · long turn: could you live in nature?", "natural disasters · nature collocations · writing: an article"),
        """APRIL: Nadia (the travel writer from Toronto, staying at the hostel since January) has just tested Danny's new five-day road trip from Rio to São Paulo (B2 05). Danny interviews her on Slow Paulista: her favorite moment was a quiet waterfall in the hills near Paraty (very few tourists, freezing water); in Ilhabela she spent the whole morning on a jungle trail that opened onto an empty beach. They compare extreme weather: snowstorms in Toronto (neighbors helped each other dig out their cars) and in Chicago (Danny's uncle shovels snow), and heavy summer rain in Paraty (a shop owner once lost all her stock). Mrs. Lima's saying: little we can do about the weather, quite a lot about the planet. The trip is now a whole chapter in Nadia's book. At the end, Nadia asks Danny if he is really going back to Chicago in May: he has a few weeks to decide (cliffhanger for units 07–09). The Linguahouse lesson is a vocabulary list plus 20 conversation questions; we wrote the listening and added the B2 grammar point.""",
        """<i>a little</i> with countable nouns (<i>a little people</i>); <i>few</i> when they mean <i>a few</i> (the meaning becomes negative); <i>every</i> + plural (<i>every tourists</i>); <i>the all day</i> instead of <i>all day / the whole day</i>; <i>plenty trails</i> without <i>of</i>.""",
        "Track 06.1 Slow Paulista: Nadia and the natural world (Danny and Nadia; natural and slow) · Track 06.2 Repeat: quantifiers"))

    # Page 2 - Listening
    tf = [("Nadia is a guest on Danny's podcast for the first time.", "NG: we don't know"), ("The waterfall near Paraty was full of tourists.", "F: there were very few tourists"),
          ("In Ilhabela, Nadia could see the sea from the trail all the time.", "F: she saw very little of the sea"),
          ("After the snowstorm in Toronto, the neighbors helped each other.", "T"),
          ("The shop owner in Paraty lost part of her stock.", "F: she lost all of it"), ("Danny has already decided to stay in Brazil.", "F: he has a few weeks to decide")]
    tfl = "".join(f"<li>{s} <b>T / F / NG</b> {R(a)}</li>" for s, a in tf)
    qq = [("Every single day had a", "highlight"), ("There were just a few local", "families"), ("I saw plenty of", "butterflies"),
          ("The whole street was buried in", "snow"), ("There's little we can do about the", "weather"), ("Give people a little more time in", "Ilhabela")]
    qql = "".join(f'<li>{a} {gap(w, 22)}.</li>' for a, w in qq)
    b.page(f"""{sec(2, "Listening: Slow Paulista, Nadia and the natural world", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">April. Nadia has just tested Danny's new road trip from Rio to São Paulo. Danny invites her to his podcast to talk about the places she saw.</p>
{sub("A", "Listen. True (T), false (F) or not given (NG)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 30)}</div>
{audiocard(["06.1 · NATURAL", "06.1 · SLOW"])}
{sub("B", "Listen again and complete the sentences from the podcast.", "3 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.55;columns:2;column-gap:5mm">{qql}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Nature makes Nadia feel <i>small, in a good way</i>. What does she mean? And why does Danny say <i>Ask me again in the next episode</i>? {A("she forgets her problems and only thinks about simple things · he hasn't decided yet and doesn't want to answer now", "min-width:30mm")}</p>
{talk(["Would you prefer the quiet waterfall or the empty beach? Why?", "Have you ever had a problem with extreme weather?", "Do you agree that every visitor can make a difference?"])}""",
    30, """<ol><li>A: play the natural version first; the slow version is only for checking. Item 1: Nadia says it's nice to be on the other side of the microphone, but we don't know if she has been on this podcast before.</li>
<li>B: every sentence has a quantifier. Ask the student to underline them (<i>every single, a few, plenty of, the whole, little, a little</i>). They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.advanced_quantifiers)

    # Page 4 - Practice
    fq = [(["few", "a few"], "a few", "Don't worry, we still have {} minutes before the boat leaves."),
          (["few", "a few"], "few", "Very {} people know about this beach, so it's never crowded."),
          (["little", "a little"], "little", "There was so {} rain last summer that the river almost dried up."),
          (["little", "a little"], "a little", "Could you give me {} help with this tent?"),
          (["quite a few", "very little"], "quite a few", "We saw {} monkeys on the trail: at least twenty."),
          (["plenty of", "a little"], "plenty of", "Take it easy. We have {} time to get to the top before sunset.")]
    fql = "".join(f"<li>{s.format(ch(o, a))}</li>" for o, a, s in fq)
    cm = [("Every hikers need a map.", "Every hiker needs a map."), ("We stayed in the cabin the all weekend.", "We stayed in the cabin all weekend / the whole weekend."),
          ("There are plenty restaurants near the lake.", "There are plenty of restaurants near the lake."),
          ("I have a little friends who like camping.", "I have a few friends who like camping."),
          ("The guide gave each of us a bottle of water, and every of us drank it.", "… and each of us / every one of us drank it.")]
    cml = "".join(f"<li>{x} {A(y, 'min-width:50mm')}</li>" for x, y in cm)
    b.page(f"""{sec(4, "Practice: very few tourists, plenty of trails", "10 min")}
{sub("A", "Choose the correct quantifier.", "4 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0">{fql}</ol>
{sub("B", "Each sentence has one mistake. Correct it.", "3 min")}
<ol style="line-height:1.65;font-size:8.5pt;margin:0">{cml}</ol>
{talk(["Name a few places in your country that every visitor should see.", "Is there anything you have very little time for these days?", "Have you ever spent a whole day in nature? Where?", "What do you have plenty of at home that you never use?", "Did you have a few close friends or quite a few as a teenager?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: ask why for each answer: negative or positive meaning? countable or uncountable? Item 3: <i>so little rain</i> = not enough.</li>
<li>B: item 5: <i>every</i> is never followed by <i>of</i>; use <i>each of us</i> or <i>every one of us</i>.</li>
<li>Use it: push for the quantifiers in the answers (<i>I have very little time for…</i>).</li></ol>""")

    # Page 5 - Speaking
    qs = ["Why is it important to protect natural wonders?", "What natural disasters are common in your country? Can we prepare for them?",
          "What causes forest fires? What happens when we remove forests?", "What would trees say to humans if they could talk?",
          "In 100 years, what do you think the natural world will be like?"]
    b.page(f"""{sec(5, "Speaking: wild places", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: DESCRIBING A PLACE</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>location and landscape</th><th>what you can do</th><th>your feelings</th></tr>
<tr><td><i>It's tucked away in… · It's surrounded by… · There are plenty of… · Very few people know…</i></td><td><i>You can spend the whole day… · It's perfect for… · It's worth a visit if…</i></td><td><i>It took my breath away. · It makes me feel… · I lost track of time.</i></td></tr></table></div>
{audiocard(["06.2"])}
{sub("A", "Listen and repeat. Notice the stress: VEry FEW · a FEW · PLENty of.", "2 min", "06.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S062))}</p>
{sub("B", "Describe a place. Think of the best place in your country to experience nature. Describe it to your teacher: where it is, the landscape, what you can do there and the best time to visit. Your teacher asks questions.", "5 min")}
{sub("C", "Discuss. Choose three questions.", "5 min")}
<ol style="line-height:1.4;font-size:8.4pt;margin:0">{"".join(f"<li>{s}</li>" for s in qs)}</ol>
{sub("D", "Long turn (1 minute to plan, 2 minutes to talk): How good would you be at living in nature for a whole month? What would you miss? What would you enjoy?", "4 min")}""",
    32, """<ol><li>B: if the student chooses a place you know, act as a curious tourist: <i>When is the best time to go? Are there many tourists?</i> Push for quantifiers and the functional language.</li>
<li>C and D come from the Linguahouse conversation questions. Correct by paraphrasing and give the vocabulary the student needs.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    nd = [("After months without rain, the farmers are worried about the", "drought"),
          ("The streets were under a meter of water after the", "flood"),
          ("The skiers were caught in an", "avalanche"),
          ("The whole building shook during the", "earthquake"),
          ("A spinning column of wind destroyed a few houses: it was a", "tornado"),
          ("A huge wave hit the coast after an earthquake under the sea: a", "tsunami"),
          ("Strong winds and heavy rain from the ocean: the island was hit by a", "hurricane"),
          ("Very little traffic moved during the snowstorm with strong winds: a real", "blizzard")]
    ndl = "".join(f"<li>{a} {gap(w, 20)}.</li>" for a, w in nd)
    nbank = sorted(w for _, w in nd)
    co = [("breathtaking", "view"), ("dense", "forest"), ("steep", "hill"), ("crystal-clear", "water"), ("rolling", "hills"), ("active", "volcano")]
    cbank = sorted(n for _, n in co)
    col = "".join(f"<li>{a} {A(n, 'min-width:14mm')}</li>" for a, n in co)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Natural disasters. Complete with: " + " · ".join(nbank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{ndl}</ol></div>{img('C', 32, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>NATURE COLLOCATIONS: MATCH THE ADJECTIVES AND THE NOUNS</h4><div class="bank" style="margin:0 0 .5mm">{" · ".join(cbank)}</div>
<ol style="line-height:1.6;font-size:8.5pt;margin:0;columns:3;column-gap:4mm">{col}</ol></div>
{lean.watch_out([("There were a little tourists.", "There were a few tourists.", "<i>a few</i> + countable; <i>a little</i> + uncountable."), ("I spent the all day at the beach.", "I spent all day / the whole day at the beach.", "no <i>the</i> before <i>all day</i>."), ("Every places have a story.", "Every place has a story.", "<i>every</i> + singular noun and verb.")])}
{lean.writing_task(sub, "Write an article for a travel website: “The best place in my country to experience nature.” Describe the place, what visitors can do there, the best time to go, and one tip to protect it.", "If you want to forget the city for a few days, …", ["a catchy title and an opening that speaks to the reader", "description: landscape and things to do", "practical tips (best time, how to get there)", "at least four quantifiers (a few, very little, plenty of, the whole…)", "150–200 words"], "I can describe landscapes and natural places, talk about natural disasters and protecting nature, and use quantifiers with precision.", words="150–200")}""",
    25, """<p>Check A and the collocations in 3 minutes at the start of the next class. A comes from the Linguahouse "Natural disasters" list, with original sentences. Read the article at home and choose two mistakes to discuss in class. Next class: Unit 07, Personality.</p>""")

    b.extra("Audio script", f"""
{sub("06.1", "Slow Paulista: Nadia and the natural world (natural and slow; Danny and Nadia)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S061)}</div>
{sub("06.2", "Repeat: quantifiers")}
<p>{" · ".join(S062)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 06 - Talking about the natural world")
