# Speak! Progress B1 - Unit 68 "Press one" (all English) - lean B1 format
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
setup(band="B1 · UNIT 68", audio_json="audio_b1-unit-68.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-68"]
S681 = [l.split(": ", 1)[1] for l in _r["68.1 Danny's blog: press one for patience"].split("\n")]
S682 = [x.split(": ", 1)[1] for x in _r["68.2 Repeat: customer service"].split("\n")]

TITLE = "Press one for patience"
INTRO = S681[0].replace(TITLE + ". ", "", 1)
PARAS = S681[1:]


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
    cover = cover_html(T, "LEVEL B1 · UNIT 68", "Press one", "Automated phone menus · <b>on the phone · at the bottom · over the last week</b>",
                       [("YOU CAN", "talk about automated phone menus and get help from customer service on the phone"),
                        ("LANGUAGE", "automated · claim · a department · frustrated · get through · navigate · an option · transfer · on / at / over"),
                        ("PRONUNCIATION", "polite but firm intonation on customer service calls")])
    words = ["automated", "claim", "a department", "frustrated", "get through", "navigate", "an option", "transfer"]
    defs = {"automated": "done by machines, not by people", "claim": "say something is true (but others might not believe it)",
            "a department": "a section of a company (sales, billing, technical support…)", "frustrated": "upset because you can't do what you want",
            "get through": "manage to speak to someone on the phone", "navigate": "find your way through something (a menu, a website)",
            "an option": "one of the choices you can make", "transfer": "move a call to another person or department"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:22mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: a machine answers", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["How do you feel when a machine answers your call?", "Which companies do you call most: your bank, your phone company, your internet company…?", "What's the longest you have ever waited on the phone?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["When did you last feel frustrated on the phone?", "Is it easy to get through to your bank?", "Do you prefer automated services or real people? Why?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes. Make sure the student understands what an automated phone menu is (<i>For billing, press 1…</i>). Brainstorm adjectives: <i>frustrated, annoyed, irritated, furious</i>.</li>
<li>A comes from the Linguahouse key words (<i>frustrated, get through, claim</i>); we added <i>automated, department, navigate, option, transfer</i> from the text.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's blog: press one for patience · guess, read and check · who did what · verb + noun phrases · Talk about it",
                      "prepositions on / at / over: on the phone / the website / hold, at the bottom of the page / an address, over the last week / all over the country; on vs over the phone", "Choose on, at or over · correct the mistakes · Use it (oral)",
                      "repeat the phrases (68.2) · customer service language · role-play: an automated menu and an agent · long turn", "Bruno's fridge list (on, at, over) · watch out · writing: a review of a customer service call",
                      listen_label="Reading"),
        """The Linguahouse lesson is a newspaper article about a real man who made a website listing companies' phone menus, with many numbers (calls, options, hours). We did not use it, because we cannot check those facts. Instead, the student reads a post from Danny's blog (also recorded as audio): the hostel Wi-Fi stops working; Mrs. Lima calls the internet company, hears nine options, the same song eleven times in forty minutes, and gets transferred back to the start; Danny tries the website chat that claims to answer "in seconds" (it takes twelve minutes). Bruno makes a list of the phone menus of every company the hostel calls and puts it on the fridge; guests add tips. In the end, the problem was a cable behind the sofa: Pipoca had chewed it. All the numbers are part of the story. We kept the Linguahouse key words, the guess-then-read task, the verb + noun phrases, the on / at / over grammar and the talking points.""",
        """<i>in the website</i> (→ <i>on</i>); <i>in the phone</i> (→ <i>on</i>); <i>in the bottom of the page</i> (→ <i>at</i>); <i>in all the country</i> (→ <i>all over the country</i>); <i>wait in the line</i> on the phone (→ <i>be on hold</i>). Vocabulary: <i>attendant</i> for a call center worker (→ <i>agent / customer service representative</i>).""",
        "Track 68.1 Danny's blog: press one for patience (natural and slow; read by Danny) · Track 68.2 Repeat: customer service"))

    # Page 2 - Reading
    text = "".join(f"<p style='margin:0 0 .8mm'><b>{i+1}</b> {p}</p>" for i, p in enumerate(PARAS))
    gq = [("How many options did the recorded voice give Mrs. Lima?", ["3", "9", "20"], "9"), ("How many times did she hear the same song?", ["2", "5", "11"], "11"),
          ("How long did the chat take to answer?", ["30 seconds", "2 minutes", "12 minutes"], "12 minutes"), ("Where is Bruno's list?", ["on the website", "on the fridge", "at the front desk"], "on the fridge"),
          ("What time does the guest from Recife say to call?", ["8 a.m.", "noon", "8 p.m."], "8 a.m."), ("What was wrong with the Wi-Fi?", ["the company", "the router", "a cable"], "a cable")]
    gql = "".join(f"<li>{q} {ch(o, a)}</li>" for q, o, a in gq)
    cv = [("make", "a phone call"), ("navigate", "a menu"), ("wait", "for ages"), ("press", "a number"), ("save", "time and money")]
    sh = [3, 0, 4, 1, 2]
    left = "".join(f"<li><b>{v}</b>{' ' + R('→ ' + n) if T else ''}</li>" for v, n in cv)
    right = "".join(f"<li>{cv[i][1]}</li>" for i in sh)
    b.page(f"""{sec(2, "Reading: press one for patience", "12 min")}
{sub("A", "Before you read, guess the answers. Then read and listen, and check.", "5 min")}
<ol style="line-height:1.45;font-size:8.2pt;margin:0;columns:2;column-gap:5mm">{gql}</ol>
<div class="box" style="margin:.5mm 0;font-size:8.1pt;line-height:1.33"><div style="float:right;margin:0 0 1mm 2.5mm">{img('B', 34, 23)}</div><b style="font-size:9.4pt;color:#176074">{TITLE}</b><br><i>{INTRO}</i>{text}</div>
{audiocard(["68.1 · NATURAL", "68.1 · SLOW"])}
<div style="display:flex;gap:4mm"><div style="flex:1.1">
{sub("B", "Who…? Write Mrs. Lima, Danny, Bruno or Pipoca.", "3 min")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0"><li>was transferred back to the start {A("Mrs. Lima", "min-width:16mm")}</li><li>tried the website chat {A("Danny", "min-width:16mm")}</li><li>made the list for the fridge {A("Bruno", "min-width:16mm")}</li><li>caused the problem {A("Pipoca", "min-width:16mm")}</li></ol></div><div style="flex:1">
{sub("C", "Match the verbs with the phrases.", "3 min")}
<div style="display:flex;gap:3mm;font-size:8.3pt"><ol style="margin:0;line-height:1.45">{left}</ol><ol type="a" style="margin:0;line-height:1.45">{right}</ol></div></div></div>""",
    30, """<ol><li>A comes from the Linguahouse "find the information" task: the student guesses first, then reads to check. All the numbers are part of Danny's story.</li>
<li>C: ask the student to make a sentence of their own with each phrase. Then ask them to find <i>on, at</i> and <i>over</i> in the text (<i>on the phone, over the next forty minutes, at the bottom of the page, on the fridge, over the last week, at eight a.m., on Thursday</i>). They come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.on_at_over)

    # Page 4 - Practice
    pc = [("I've been living in São Paulo", "over", "the last two years."), ("The prices are", "on", "their website."), ("The phone number is", "at", "the bottom of the page."),
          ("They kept me", "on", "hold for twenty minutes!"), ("You can find us", "at", "www.example.com."), ("Bruno's running group has members all", "over", "the city."),
          ("She's", "on", "the phone with the bank right now."), ("There's a bakery", "at", "the end of our street.")]
    cl = "".join(f"<li>{a} {ch(['on', 'at', 'over'], r)} {z}</li>" for a, r, z in pc)
    cm = [("I saw the offer in the website.", "I saw the offer on the website."), ("Mrs. Lima is in the phone.", "Mrs. Lima is on the phone."),
          ("Her name is in the top of the page.", "Her name is at the top of the page."), ("There are fans in all the country.", "There are fans all over the country.")]
    cml = "".join(f'<li>{x} {A(y, "min-width:40mm") if T else lines(1)}</li>' for x, y in cm)
    use = ["What do you usually do on the phone while you wait on hold?", "What have you learned over the last year?", "What's at the end of your street?",
           "Which websites do you use most? What do you do on them?", "Have you ever sorted out a problem over the phone? What happened?"]
    b.page(f"""{sec(4, "Practice: on, at, over", "10 min")}
{sub("A", "Choose on, at or over.", "3 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Correct the mistakes.", "3 min")}
<ol style="line-height:1.5;font-size:8.6pt;margin:0">{cml}</ol>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A comes from the Linguahouse grammar practice, with new sentences. Item 1: <i>for the last two years</i> is also possible; <i>over</i> stresses the whole period.</li>
<li>B: these are the most common mistakes Brazilians make, because Portuguese uses <i>em / no / na</i>.</li>
<li>Use it: 4 minutes, all oral.</li></ol>""")

    # Page 5 - Speaking
    fun = [("getting through", "I'd like to speak to a real person, please. · Could you transfer me to the right department?"),
           ("waiting", "I've been on hold for twenty minutes. · I've called three times today."),
           ("explaining", "I'm calling about… · My internet stopped working on Monday."),
           ("being firm", "I've already explained this twice. · The information on your website says…"),
           ("getting a solution", "When can a technician come? · Can I have a reference number, please?")]
    fl = "".join(f"<tr><td style='width:30mm'><b>{a}</b></td><td><i>{b_}</i></td></tr>" for a, b_ in fun)
    menu = """<div class="box" style="margin-top:1mm;font-size:8.2pt"><b>RECORDED VOICE:</b> <i>Thank you for calling. For billing, press 1. For a new plan, press 2. For technical problems, press 3. To speak to an agent, press 0.</i></div>"""
    card = f"""<div class="box" style="margin-top:1mm;font-size:8.2pt">{R("<b>Teacher's card:</b> First be the recorded voice: read the menu and react to the number the student says (press 3 → a second menu: For the internet, press 1; for TV, press 2…). Then be the agent: you're not very helpful at first (wrong department, ask the student to repeat the problem); the student must be polite but firm and leave with a solution, a date and a reference number. Turn the cameras off for a real phone feel.")}</div>""" if T else ""
    b.page(f"""{sec(5, "Speaking: press zero for an agent", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: CUSTOMER SERVICE CALLS</h4><table style="margin:0;font-size:8.1pt">{fl}</table></div>
{audiocard(["68.2"])}
{sub("A", "Listen and repeat. Sound polite but firm.", "2 min", "68.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S682))}</p>
{sub("B", "Role-play. Your internet stopped working three days ago. Call the internet company: navigate the menu, then talk to the agent.", "9 min")}{menu}{card}
{sub("C", "Discuss. Would a list like Bruno's be useful in your home or office? What other things about modern life do you find annoying?", "3 min")}
{sub("D", "Long turn. Tell your teacher about a frustrating call (or chat) with a company. What happened? How long did it take? Did they solve the problem?", "3 min")}""",
    30, """<ol><li>B replaces the Linguahouse discussion with a 1:1 role-play. Give the student a minute to look at the box first.</li>
<li>C comes from the Linguahouse talking points. Last 3 minutes: wrap-up (two corrections, and ask <i>Can you now get help from customer service on the phone?</i>).</li></ol>""")

    # Homework
    hl = [("Internet company: the number is", "at", "the bottom of the bill. Press 3, then 1."), ("Best time to call:", "at", "eight a.m."),
          ("Bank: the chat", "on", "the app is faster than the phone."), ("Airline: shorter waits", "on", "weekends."),
          ("", "Over", "the last week, this list has saved us hours!")]
    hll = "".join(f'<li>{a + " " if a else ""}{A(p, "min-width:12mm")} {z}</li>' for a, p, z in hl)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Bruno's list on the fridge. Complete it with on, at or over.", "")}
<ol style="line-height:1.6;font-size:8.6pt;margin:0">{hll}</ol></div>{img('C', 30, 22)}</div>
{sub("B", "Answer the questions in full sentences.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>Which app do you spend most time on?{lines(1)}</li><li>What has changed in your city over the last few years?{lines(1)}</li><li>When were you last on hold? What for?{lines(1)}</li></ol>
{lean.watch_out([("I saw it in the website.", "I saw it on the website.", "information is <i>on</i> a website."), ("They left me waiting in the line.", "They put me on hold.", "on the phone: <i>be on hold</i>."), ("I talked with an attendant.", "I talked to an agent.", "call center: <i>agent / representative</i>.")])}
{lean.writing_task(sub, "Write a short review of a customer service call or chat (real or invented) for Danny's blog. Give it from one to five stars.", "★★☆☆☆ Last week I called my phone company because…", ["why you called", "the menu and the waiting", "the agent and the result", "on, at and over at least three times", "80–120 words"], "I can talk about automated phone menus and get help from customer service on the phone.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. Read the writing at home and choose two mistakes to discuss in class.</p>""")

    b.extra("Audio script", f"""
{sub("68.1", "Danny's blog: press one for patience (natural and slow; read by Danny)")}
<p style="font-size:8.4pt">The audio is the text on page 2, read in full.</p>
{sub("68.2", "Repeat: customer service")}
<p>{" · ".join(S682)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 68 - Press one")
