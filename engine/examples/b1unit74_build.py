# Speak! Progress B1 - Unit 74 "Social networking" (all English) - lean B1 format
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
setup(band="B1 · UNIT 74", audio_json="audio_b1-unit-74.json", img_dir="img")

_r = json.load(open("roteiro.json"))["units"]["b1-unit-74"]
S741 = [l.split(": ", 1) for l in _r["74.1 Uncle Beto is online"].split("\n")]
S742 = [x.split(": ", 1)[1] for x in _r["74.2 Repeat: I'd rather and it's time"].split("\n")]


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
    cover = cover_html(T, "LEVEL B1 · UNIT 74", "Social networking", "Life online · <b>I'd rather you didn't… · it's time you…</b>",
                       [("YOU CAN", "talk about social media habits and ask people politely to change what they do online"),
                        ("LANGUAGE", "comment · follower · friend request · log in · news feed · profile · sign up · tag · would rather + past · it's time + past"),
                        ("PRONUNCIATION", "the contraction 'd: I'd rather you didn't")])
    words = ["comment", "follower", "friend request", "log in", "news feed", "profile", "sign up", "tag"]
    defs = {"comment": "a short message you write under someone's post or photo",
            "follower": "a person who sees and reads everything you post",
            "friend request": "an invitation to connect with someone on a social network",
            "log in": "enter a website or app with your name and password",
            "news feed": "the list of new posts from your friends that you scroll through",
            "profile": "your personal page, with your photo and information about you",
            "sign up": "register on a website or app for the first time",
            "tag": "put someone's name on a photo or post, so it links to them"}
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{A(words[i], "min-width:24mm")} <span style="color:#6b7377">= {defs[words[i]]}</span></li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: you and social media", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Which social networks or apps do you use? How often?", "What do you usually post, if anything?", "Do any older people in your family use social media?"], "START TALKING")}</div></div>
{sub("A", "Key words. Write the words from the box next to their meanings.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.6pt;line-height:1.7;margin:0">{kwl}</ol>
{talk(["Do you accept friend requests from people you hardly know?", "Have you ever asked someone to remove a tag? Why?", "What do you usually see first in your news feed?"], "USE THE WORDS")}""",
    30, """<ol><li>Top box: 3 minutes, personal and light. Avoid brand names if the student prefers; the words are general.</li>
<li>A comes from the Linguahouse reading and features list (<i>log in, sign up, create a profile, tag, browse your news feed, send a friend request</i>). We added <i>comment</i> and <i>follower</i>, which are in the listening.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Uncle Beto is online · choose the answer · complete what they say · think about it",
                      "would rather + person + past · it's time to / it's time + person + past · it's about time", "Choose the correct form · complete Mrs. Lima's note · Use it (oral)",
                      "the 'd contraction (74.2) · social network features · polite complaints about online behavior (role-play) · good and bad sides", "words from the history of social networks · watch out · writing: rules for a group chat"),
        """The Linguahouse lesson is a vocabulary lesson: a short history of social networks, a list of features (friend request, tag, news feed, unfriend…), a dialogue, uses of social networks and a talking point. The history text has many real names, dates and numbers, so we left it out and kept the vocabulary, the features and the talking point. Story: Uncle Beto (Porto Alegre) has signed up for social media, sent friend requests to the whole family and comments on everything Bruno posts (<i>Too thin! Eat more meat!</i>); he tagged Bruno in a photo of him at six in a sailor suit. Mrs. Lima asks Bruno not to post Pipoca's photos where strangers can see them (a man asked if he was for sale). Rafa's band launched a page on Monday and has twelve followers, and Uncle Beto is their biggest fan. Danny tells Bruno to stop complaining; Uncle Beto promises no more old photos and wants a band T-shirt. The vocabulary lesson has no grammar, so we added a new B1 point that fits polite requests about online behavior: <i>would rather</i> and <i>it's time</i> + past.""",
        """<i>I'd rather you don't post it</i> (→ <i>didn't post</i>); <i>It's time we leave</i> (→ <i>It's time we left</i>); <i>It's time to you go</i> (→ <i>It's time you went / for you to go</i>). Vocabulary: <i>friendship request</i> (→ <i>friend request</i>); <i>mark someone in a photo</i> (→ <i>tag someone</i>); <i>enter the app</i> for the first time (→ <i>sign up</i>, then <i>log in</i>).""",
        "Track 74.1 Uncle Beto is online (natural and slow; Danny, Bruno, Mrs. Lima, Rafa and Uncle Beto) · Track 74.2 Repeat: I'd rather and it's time"))

    # Page 2 - Listening
    mc = [("Why is Bruno worried?", ["His uncle comments on everything he posts.", "His uncle can't use his new phone.", "Nobody likes his photos."], 0),
          ("Which photo has forty likes?", ["the sunset photo", "the running photo", "Bruno at six in a sailor suit"], 2),
          ("Why doesn't Mrs. Lima want Pipoca's photos online?", ["Pipoca is shy.", "A man she doesn't know asked if he was for sale.", "The photos are bad."], 1),
          ("What does Rafa want?", ["a new drummer", "Bruno to share the band's page", "Uncle Beto to stop writing"], 1),
          ("What does Uncle Beto promise in his message?", ["no more old photos", "no more comments", "to unfriend Bruno"], 0)]
    def mcl(q, opts, k):
        o = " &nbsp; ".join((R(f"<b>{'abc'[i]}</b> {x}") if (T and i == k) else f"<b>{'abc'[i]}</b> {x}") for i, x in enumerate(opts))
        return f"<li>{q}<br><span style='font-size:8.1pt'>{o}</span></li>"
    mch = "".join(mcl(*m) for m in mc)
    cs = [("Bruno", "It's time he", "learned", "how this works."), ("Bruno", "I'd rather he", "sent", "me private messages."),
          ("Mrs. Lima", "I'd rather you", "didn't post", "Pipoca's photos where strangers can see them."), ("Uncle Beto (comment)", "It's about time this band", "played", "in Porto Alegre!"),
          ("Danny", "Maybe it's time you", "stopped", "complaining.")]
    csl = "".join(f"<li><b>{n}:</b> <i>{a}</i> {gap(v, 18)} <i>{z}</i></li>" for n, a, v, z in cs)
    b.page(f"""{sec(2, "Listening: Uncle Beto is online", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Saturday morning in the hostel kitchen. Uncle Beto has discovered social media, and Bruno isn't happy.</p>
{sub("A", "Listen. Choose the correct answer.", "4 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.4">{mch}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["74.1 · NATURAL", "74.1 · SLOW"])}
{sub("B", "Listen again. Complete what they say with one or two words.", "4 min")}
<ol style="margin:0;font-size:8.4pt;line-height:1.6">{csl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Danny think Bruno should stop complaining? {A("his uncle just wants to be part of his life", "min-width:30mm")}</p>
{talk(["Is Uncle Beto annoying or sweet? Why?", "Would you post photos of a pet online? Why (not)?", "Is there a family member who comments on everything you post?"])}""",
    32, """<ol><li>A: play the natural version; use the slow one if needed. Uncle Beto learned to use his phone after the store reset it (Unit 72).</li>
<li>B: all five sentences use the grammar of the unit. Ask: <i>Is Bruno talking about the past?</i> (No, about now: the past form is the grammar of page 3.)</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.rather_time_past)

    # Page 4 - Practice
    pc = [("I'd rather you", ["didn't tag", "don't tag"], "didn't tag", "me in that photo."), ("It's time", ["to log", "logging"], "to log", "off and go to bed."),
          ("It's time we", ["left", "leave"], "left", ". The party's over."), ("I'd rather", ["stay", "stayed"], "stay", "home tonight."),
          ("Would you rather I", ["called", "call"], "called", "you later?"), ("It's about time you", ["created", "create"], "created", "a profile!"),
          ("My mom would rather I", ["didn't post", "not post"], "didn't post", "photos of her."), ("I'd rather", ["not", "don't"], "not", "share my location.")]
    cl = "".join(f"<li>{a} {ch(o, r)}{'' if z.startswith('.') else ' '}{z}</li>" for a, o, r, z in pc)
    DP, DT = "didn’t post".replace("’", "'"), "didn’t tag".replace("’", "'")
    note = (f"Dear guests, I love your photos of the hostel! But I'd rather you {gap(DP)} <span style='color:#6b7377'>(not post)</span> photos of other guests without asking. "
            f"And it's time somebody {gap('cleaned')} <span style='color:#6b7377'>(clean)</span> the kitchen before you take pictures of it! Pipoca is shy online: I'd rather people {gap(DT)} <span style='color:#6b7377'>(not tag)</span> him. "
            f"Would you rather I {gap('organized')} <span style='color:#6b7377'>(organize)</span> a photo session with him on Sunday? Finally, it's late. It's time {gap('to turn')} <span style='color:#6b7377'>(turn)</span> off your phones and talk to each other. Mrs. Lima")
    use = ["What would you rather people didn't post about you?", "Is there something it's time you did? (It's time I…)", "Would you rather your friends called you or sent messages?",
           "What's something it's about time your city did?", "Would you rather I gave you more homework or less?"]
    b.page(f"""{sec(4, "Practice: I'd rather you didn't…", "10 min")}
{sub("A", "Choose the correct form.", "3 min")}
<ol style="line-height:1.7;font-size:8.5pt;margin:0;columns:2;column-gap:5mm">{cl}</ol>
{sub("B", "Complete Mrs. Lima's note on the hostel board. Use the verbs in brackets.", "4 min")}
<div class="msg" style="max-width:none;font-size:8.6pt;line-height:1.75">{note}</div>
{talk(use, "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: 3 minutes. For each item ask: <i>Same person or another person? General or a specific person?</i> Items 4 and 8: same person, so base form (Unit 15).</li>
<li>B: a connected note; gap 5 is general (<i>it's time to turn</i>), so it uses <i>to</i>.</li>
<li>Use it: 3 minutes, all oral; insist on the past form after <i>you / he / she</i>.</li></ol>""")

    # Page 5 - Speaking
    ft = [("send a friend request", "try to connect with someone who isn't on your list"), ("tag someone", "label another person in a photo or post"),
          ("post a status update", "write a public message for your friends to read"), ("browse your news feed", "see what your friends are doing"),
          ("like a comment", "give positive feedback about what someone wrote"), ("unfriend somebody", "remove a friend from your list")]
    fns = sorted(f for _, f in ft)
    ftl = "".join(f"<li>{a} {A(chr(97 + fns.index(f)), 'min-width:8mm')}</li>" for a, f in ft)
    fnl = "".join(f"<li style='list-style:none'><b>{chr(97 + i)}</b> {f}</li>" for i, f in enumerate(fns))
    cards = [("A friend tagged you in an embarrassing photo from a party.", "You think the photo is funny. Agree to remove it only if the student asks politely."),
             ("A colleague posted a video of the office party, and you're in it.", "You didn't know it was a problem. Offer to cut that part."),
             ("A relative comments on everything you post, and your friends laugh.", "You just want to be part of their life. Ask what you can do instead.")]
    cardl = "".join(f"<tr><td>{a}</td><td>{R(t) if T else ''}</td></tr>" for a, t in cards)
    b.page(f"""{sec(5, "Speaking: please don't post that!", "18 min")}
<div class="box sand" style="margin-top:0"><h4>FUNCTIONAL LANGUAGE: ASKING POLITELY</h4>
<table style="margin:0;font-size:8.2pt"><tr><th>asking</th><th>explaining</th><th>answering</th></tr>
<tr><td><i>I'd rather you didn't… · Would you mind not… -ing? · Could you take it down, please?</i></td><td><i>It's not that I'm angry, but… · I just feel a bit… · It's time we talked about…</i></td><td><i>Sorry, I didn't realize. · I'll take it down right away. · I didn't mean to… · Would you rather I…?</i></td></tr></table></div>
{audiocard(["74.2"])}
{sub("A", "Listen and repeat. Say the 'd clearly: I'd rather, not I rather.", "2 min", "74.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.6">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S742))}</p>
{sub("B", "Social network features. Match.", "3 min")}
<div style="display:flex;gap:4mm"><ol style="flex:1;line-height:1.5;font-size:8.3pt;margin:0">{ftl}</ol><ul style="flex:1.3;line-height:1.5;font-size:8.3pt;margin:0;padding:0">{fnl}</ul></div>
{sub("C", "Role-play. Ask your teacher politely to change what they do online. Then change roles.", "8 min")}
<table style="font-size:8.2pt;margin:.5mm 0"><tr><th>the situation</th><th>{"teacher's card" if T else ""}</th></tr>{cardl}</table>
{sub("D", "Discuss. What are the good and bad sides of social networks? What information are you happy to show to everyone, and what do you keep private?", "3 min")}""",
    30, """<ol><li>B comes from the Linguahouse features list (six of the nine features).</li>
<li>C: you have the card; the student must use <i>I'd rather you didn't…</i> or <i>It's time we…</i> at least once in each conversation.</li>
<li>D comes from the Linguahouse talking point. Last 2 minutes: wrap-up (two corrections, and ask <i>Can you now ask someone politely to change what they do online?</i>).</li></ol>""")

    # Homework
    hw = (f"Rafa's band {gap('launched')} a new page on Monday. Fans can {gap('sign up')} with an email address and {gap('log in')} to listen to new songs. "
          f"On Wednesday night somebody tried to {gap('hack into')} the page, so Rafa changed the password. In one week, the new page {gap('overtook')} the band's old blog in followers. Uncle Beto is very proud.")
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Complete the text with the words in the correct form.", "")}
<div class="bank">hack into · launch · log in · overtake · sign up</div>
<div style="font-size:8.6pt;line-height:1.8">{hw}</div></div>{img('C', 30, 22)}</div>
{sub("B", "Finish the sentences so they are true for you.", "")}
<ol style="line-height:1.35;font-size:8.7pt;margin:0"><li>I'd rather people didn't{R(" …") if T else lines(1)}</li><li>It's time I{R(" … (past form)") if T else lines(1)}</li><li>It's about time my city{R(" … (past form)") if T else lines(1)}</li></ol>
{lean.watch_out([("I'd rather you don't post it.", "I'd rather you didn't post it.", "past form after <i>would rather</i> + person."), ("I sent him a friendship request.", "I sent him a friend request.", "fixed expression."), ("It's time to you go.", "It's time you went.", "or <i>It's time for you to go.</i>")])}
{lean.writing_task(sub, "Write a message to your family or work group chat with three polite rules for the group.", "Hi everyone! It's time we agreed on a few rules…", ["three rules (photos, messages at night, tags…)", "a reason for each rule", "I'd rather you didn't… and it's time we…", "a friendly ending", "100–150 words"], "I can talk about social media habits and ask people politely to change what they do online.")}""",
    25, """<p>Check A and B in 3 minutes at the start of the next class. A uses the words from the Linguahouse reading (<i>launch, sign up, log in, hack into, overtake</i>) in an original text. Read the writing at home and choose two mistakes to discuss in class. Next class: Unit 75, Learning languages.</p>""")

    def scr(lst):
        return "".join(f"<p style='margin:.4mm 0'><b>{'Uncle Beto' if n == 'Beto' else n}:</b> {t}</p>" if n != "Narrator" else f"<p style='margin:1mm 0 .3mm'><i>{t}</i></p>" for n, t in lst)
    b.extra("Audio script", f"""
{sub("74.1", "Uncle Beto is online (natural and slow; Danny, Bruno, Mrs. Lima, Rafa and Uncle Beto)")}
<div style="line-height:1.28;font-size:8.2pt">{scr(S741)}</div>
{sub("74.2", "Repeat: I'd rather and it's time")}
<p>{" · ".join(S742)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B1 Progress 74 - Social networking")
