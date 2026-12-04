# Speak! Progress B1 - Unit 77 "Vacation or holidays?" (all English) - lean B1 format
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
setup(band="B1 · UNIT 77", audio_json="audio_b1-unit-77.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-77"]
S771 = [l.split(": ", 1) for l in _r["77.1 Trainers, pants and a summer Christmas"].split("\n")]
S772 = [x.split(": ", 1)[1] for x in _r["77.2 Repeat: need and US English"].split("\n")]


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
    cover = cover_html(T, "LEVEL B1 · UNIT 77", "Vacation or holidays?", "American and British English · <b>need to · don't need to · didn't need to</b>",
                       [("YOU CAN", "understand common British words and say what is and isn't necessary for a trip"),
                        ("LANGUAGE", "apartment · check · elevator · fall · movie · sneakers · subway · vacation (US) and their British words · need to · don't need to · didn't need to · needn't (UK)"),
                        ("PRONUNCIATION", "need to → “needta”; American and British sounds")])
    words = ["apartment", "check", "elevator", "fall", "movie", "sneakers", "subway", "vacation"]
    uk = {"apartment": "a flat", "check": "the bill (in a restaurant)", "elevator": "a lift", "fall": "autumn",
          "movie": "a film", "sneakers": "trainers", "subway": "the underground", "vacation": "a holiday"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li><span style="color:#6b7377">UK: {uk[words[i]]}</span> = US: {A(words[i], "min-width:22mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: one language, two countries", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Do you learn American or British English? Why?", "Which accent is easier for you to understand?", "Do you know any British words that are different in the US?"], "START TALKING")}</div></div>
{sub("A", "British or American? Write the American word next to the British word.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0;columns:2;column-gap:6mm">{kwl}</ol>
{talk(["Do you live in an apartment or a house?", "What's the last movie you saw?", "Where would you like to go on your next vacation?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. Our material is in American English; the student needs to <b>understand</b> British words, not use them.</li>
<li>A comes from the Linguahouse common words. Ask the student to use each American word in a sentence about their life.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Trainers, pants and a summer Christmas · true or false · who says it? · think about it",
                      "need to · don't need to · didn't need to · need + noun · needn't (UK, to recognize)", "Choose the correct form · complete Ana's packing list · Use it (oral)",
                      "need to (77.2) · US and UK transport words · the British tourist (role-play) · varieties of a language", "US and UK food words · watch out · writing: advice for a visitor"),
        """The Linguahouse lesson compares American and British vocabulary (common words, clothes, transportation, food) and has a dialogue between an American tourist and a British information clerk. We kept all the word groups and the tourist dialogue (as a role-play), and the listening has two scenes. Scene 1: Hannah, a guest from Manchester at the hostel, asks Danny where to buy <i>trainers</i> and <i>pants</i> (underwear in England; she means trousers); the shoe store is on the <i>first floor</i>, which is her <i>ground floor</i>, so she doesn't need to take the <i>lift</i>; she <i>needn't have gone</i> to the airport yesterday. Scene 2: Carol packs in Orlando for Christmas in São Paulo; Ana says she doesn't need to bring a coat (thirty degrees Celsius, about eighty-six Fahrenheit), doesn't need to buy presents for everyone (too late: cookies and candy), and doesn't need much cash. The vocabulary lesson has no grammar, so we added a new B1 point that the story needs: <i>need to / don't need to / didn't need to</i>.""",
        """<i>You don't need bring</i> (→ <i>don't need to bring</i>); <i>You mustn't bring cash</i> for "not necessary" (→ <i>You don't need to</i>); <i>I didn't needed</i>. Vocabulary: Brazilian learners mix US and UK words (<i>I live in a flat on the ground floor and take the subway</i>); that's OK, but in our course we use American English and recognize British words.""",
        "Track 77.1 Trainers, pants and a summer Christmas (natural and slow; Hannah (British English), Danny, Carol and Ana) · Track 77.2 Repeat: need and US English"))

    # Page 2 - Listening
    tf = [("Hannah wants to buy shoes for the beach.", "T"), ("In England, pants are trousers.", "F: they are underwear"),
          ("The shoe store is at street level.", "T: the first floor in the US"), ("Hannah had to go to the airport to change her flight.", "F: she did it online"),
          ("It's winter in São Paulo at Christmas.", "F: it's summer"), ("Carol hasn't bought any presents yet.", "F: cookies and candy")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    who = [("Then I do need to take the lift!", "Hannah"), ("You don't need to bring a coat!", "Ana"), ("I didn't need it at all.", "Carol"),
           ("We'd say: I didn't need to go to the airport.", "Danny"), ("You didn't need to do that!", "Ana")]
    whol = "".join(f'<li><i>{s}</i> {A(n, "min-width:16mm")}</li>' for s, n in who)
    b.page(f"""{sec(2, "Listening: trainers, pants and a summer Christmas", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt"><b>Scene 1:</b> Hannah, a British guest at the hostel, asks Danny for help. <b>Scene 2:</b> Carol is packing in Orlando for her Christmas trip and calls Ana.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["77.1 · NATURAL", "77.1 · SLOW"])}
{sub("B", "Listen again. Who says it?", "3 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.55">{whol}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Carol think thirty degrees is freezing? {A("in the US, temperatures are in Fahrenheit; 30 °F is below zero °C", "min-width:30mm")}</p>
{talk(["Which British words in the conversation were new for you?", "What do people from other countries usually pack wrong for Brazil?", "Have you ever packed something you didn't need at all?"])}""",
    32, """<ol><li>A: Hannah speaks British English; it's a good moment to notice the accent, but don't ask the student to copy it.</li>
<li>Ask the student to find the British words in scene 1 and their American versions: <i>trainers / sneakers, underground / subway, trousers / pants, shop / store, ground floor / first floor, lift / elevator</i>. In the US the street level is the <i>first floor</i>.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.need_not_necessary)

    # Page 4 - Practice
    pc = [("You", ["don't need to", "mustn't"], "don't need to", "bring towels. The hotel has them."), ("You", ["mustn't", "don't need to"], "mustn't", "swim here. It's dangerous."),
          ("Do I", ["need to", "need"], "need to", "print my ticket?"), ("It didn't rain, so I", ["didn't need", "didn't need to"], "didn't need", "my umbrella."),
          ("I", ["didn't need to", "needn't"], "didn't need to", "buy a new suitcase, but I bought one anyway."), ("She doesn't", ["need", "needs"], "need", "to change her flight."),
          ("We", ["need to", "need"], "need to", "leave at six to catch the bus."), ("You", ["didn't need to", "mustn't"], "didn't need to", "wait for me! Thanks.")]
    cl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in pc)
    pk = [("bring", "need to", "a bathing suit and sneakers."), ("bring", "don't need to", "a coat or boots."), ("buy", "don't need to", "presents for everyone."),
          ("charge", "need to", "your cellphone before the flight."), ("change", "don't need to", "a lot of money; you can pay with your card.")]
    pkl = "".join(f'<li>You {gap(n, 22)} {v} {z}</li>' for v, n, z in pk)
    use = ["What do you need to do this week?", "What don't you need to do on weekends?", "Name something you bought but didn't need.",
           "What does a visitor need to know about your city?", "When did you last do something you didn't need to do?"]
    b.page(f"""{sec(4, "Practice: you don't need to bring a coat", "10 min")}
{sub("A", "Choose the correct form.", "3 min")}
<ol style="line-height:1.7;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Ana's packing list for Carol. Write need to or don't need to.", "3 min")}
<ol style="line-height:1.6;font-size:8.5pt;margin:0">{pkl}</ol>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. Items 1 and 2 contrast <i>don't need to</i> (not necessary) and <i>mustn't</i> (not allowed). Item 5: <i>needn't</i> is British and not used with <i>anyway</i> in this form; American English says <i>didn't need to</i>.</li>
<li>B: Ana's list for Carol's trip (December 20).</li>
<li>Use it: 3 minutes, all oral.</li></ol>""")

    # Page 5 - Speaking
    tr = [("an intersection", "a crossroads"), ("the subway", "the underground"), ("a traffic circle", "a roundabout"), ("a parking lot", "a car park"),
          ("gas", "petrol"), ("a cab", "a taxi (both)"), ("a truck", "a lorry")]
    ukw = sorted(u for _, u in tr)
    trl = "".join(f"<li>{a} {A(chr(97 + ukw.index(u)), 'min-width:8mm')}</li>" for a, u in tr)
    ukl = "".join(f"<li style='list-style:none'><b>{chr(97 + i)}</b> {u}</li>" for i, u in enumerate(ukw))
    card = ("Teacher, you are a British tourist in São Paulo. Use only British words: <i>I need some trousers and trainers. · Is there a car park near the shop? · Can I take the underground? · Where can I buy some crisps? · Do I need to take the lift?</i> Look confused when the student uses American words, then understand.")
    b.page(f"""{sec(5, "Speaking: the British tourist", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: CHECKING WHAT SOMEONE MEANS</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>checking</th><th>explaining</th><th>saying what's necessary</th></tr>
<tr><td><i>Oh, you mean…? · Sorry, the what? · What do you call that in the UK?</i></td><td><i>In the US we say… · It's the same as… · It's a kind of…</i></td><td><i>You need to… · You don't need to… · You don't need a…</i></td></tr></table></div>
{audiocard(["77.2"])}
{sub("A", "Listen and repeat. In fast speech, need to sounds like “needta”.", "2 min", "77.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S772))}</p>
{sub("B", "Getting around. Match the American words with the British words.", "3 min")}
<div style="display:flex;gap:4mm"><ol style="flex:1;line-height:1.45;font-size:8.3pt;margin:0">{trl}</ol><ul style="flex:1;line-height:1.45;font-size:8.3pt;margin:0;padding:0">{ukl}</ul></div>
{sub("C", "Role-play. You work at a tourist information desk in São Paulo. A British tourist asks for help. Check what they mean and answer in American English.", "6 min")}
{('<div class="box" style="font-size:8.2pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss. Are there different varieties of Portuguese? What are the main differences? Which English accents are difficult for you to understand?", "4 min")}""",
    30, """<ol><li>B comes from the Linguahouse transportation words. Item 6: <i>cab</i> and <i>taxi</i> are both used in the US; <i>cab</i> is less common in the UK.</li>
<li>C is the Linguahouse tourist dialogue turned into a 1:1 role-play: you are the British tourist, the student explains in American English and uses <i>need to / don't need to</i>.</li>
<li>D comes from the Linguahouse talking point. Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now understand British words and say what is necessary for a trip?</i>).</li></ol>""")

    # Homework
    fd = [("shrimp", "prawns"), ("candy", "sweets"), ("fries", "chips"), ("potato chips", "crisps"), ("cookies", "biscuits"), ("eggplant", "aubergine")]
    fdl = "".join(f"<li>{A(us, 'min-width:22mm')} (US) = {ukf} (UK)</li>" for us, ukf in fd)
    cl2 = [("pants", "trousers"), ("sneakers", "trainers"), ("a sweater", "a jumper"), ("a bathing suit", "a swimming costume")]
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Food. Write the American word for each British word: candy · cookies · eggplant · fries · potato chips · shrimp.", "")}
<ol style="line-height:1.6;font-size:8.6pt;margin:0;columns:2;column-gap:5mm">{fdl}</ol></div>{img('C', 30, 22)}</div>
<p style="font-size:8.4pt;margin:.8mm 0"><b>Clothes:</b> {" · ".join(f"{u} (US) = {k} (UK)" for u, k in cl2)}. Careful: in the UK <i>pants</i> = underwear!</p>
{sub("B", "Finish the sentences so they are true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>On my next vacation, I don't need to{R(" …") if T else lines(1)}</li><li>Last week I didn't need to{R(" …") if T else lines(1)}</li><li>Before a long trip, I always need to{R(" …") if T else lines(1)}</li></ol>
{lean.watch_out([("You don't need bring a coat.", "You don't need to bring a coat.", "<i>need to</i> + base form."), ("You mustn't pay in cash. (= not necessary)", "You don't need to pay in cash.", "<i>mustn't</i> = not allowed."), ("I live in a flat on the ground floor.", "I live in an apartment on the first floor.", "use American words in our course.")])}
{lean.writing_task(sub, "A friend from another country is visiting your city next month. Write a message with advice: what they need to bring and do, and what they don't need to worry about.", "Hi! I'm so happy you're coming. You don't need to…", ["the weather and what to pack", "money, transportation and food", "three things they don't need to do", "need to, don't need to and need + noun", "100–150 words"], "I can understand common British words and say what is and isn't necessary for a trip.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A comes from the Linguahouse food and clothes words. Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 78, Winter words (Carol arrives on December 20).</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("77.1", "Trainers, pants and a summer Christmas (natural and slow; Hannah, Danny, Carol and Ana)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S771)}</div>
{sub("77.2", "Repeat: need and US English")}
<p>{" · ".join(S772)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 77 - Vacation or holidays")
