# Speak! Independence B2 - Unit 12 "Chatting and small talk" (all English) - lean format, B2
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
setup(band="B2 · UNIT 12", audio_json="audio_b2-unit-12.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-12"]
S121 = [x.split(": ", 1) for x in _r["12.1 The chatting lesson"].split("\n")]
S122 = [x.split(": ", 1)[1] for x in _r["12.2 Repeat: short responses and echo questions"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 12", '<span style="font-size:78%">Chatting and small talk</span>', "Keeping it going · <b>short responses and echo questions</b>",
                       [("YOU CAN", "start and keep a conversation going, show interest and agreement, and avoid repeating words"),
                        ("LANGUAGE", "chatty · awkward · gossip · So do I · Neither do I · I'd love to · I hope not"),
                        ("PRONUNCIATION", "rising intonation in echo questions")])
    df = {"awkward": "uncomfortable or embarrassing", "chatty": "fond of talking in a friendly way",
          "compliment": "something nice you say about a person", "gossip": "talk about other people's private lives",
          "interrupt": "start speaking while someone else is speaking", "nod": "move your head to say yes",
          "silence": "a moment when nobody speaks", "topic": "the thing you are talking about"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:20mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: lovely day, isn't it?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["Do you enjoy small talk? When is it easy, and when is it hard?", "What do people in your country usually chat about with strangers?", "What do you do when there is a long silence?"], "START TALKING")}</div></div>
{sub("A", "Conversation words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Who is the chattiest person you know?", "When is it rude to interrupt? When is it OK?", "What was the last compliment you received?"], "USE THE WORDS")}""",
    30, """<ol><li>A: <i>gossip</i> is also a verb and a person (<i>he's a terrible gossip</i>).</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny teaches Fernanda small talk: true or false · safe and risky topics · find the responses",
                      "ellipsis and substitution (So do I · I'd love to · I hope not) · echo questions", "Short responses · echo questions · Use it (oral)",
                      "intonation (12.2) · keep it going · compare two situations · role-play at a meeting point", "conversation idioms · word building · writing: an informal email of advice", "Listening"),
        """JUNE. FERNANDA, one of the two new guides, knows all the dates but panics when tourists are silent. DANNY pretends to be a tourist from Vancouver and teaches her to show interest and give something back. MRS. LIMA joins in with cheese bread and says she could teach Fernanda because she never stops talking. Safe topics: food, weather, travel, music; risky: money, politics, weight. Fernanda's group is due at ten. EfL 6 is the source topic; the dialogue is original.""",
        """<i>Me too</i> after a negative (say <i>Neither do I / Me neither</i>); <i>So do I</i> with the wrong auxiliary; <i>I'd love</i> (without <i>to</i>); <i>I hope no</i> (say <i>I hope not</i>); echo questions with the wrong tense.""",
        "Track 12.1 The chatting lesson (Fernanda, Danny and Mrs. Lima; natural and slow) · Track 12.2 Repeat: short responses and echo questions"))

    # Page 2 - Listening
    tf = [("Fernanda finds the history difficult.", "F: the chatting"), ("Danny pretends to be from Canada.", "T"),
          ("June is summer in São Paulo.", "F: winter"), ("Fernanda's mother talks a lot.", "T"),
          ("Danny says politics is a safe topic.", "F: avoid it"), ("The group is due at ten.", "T")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    rs = [("Lovely day, isn't it? — Yes,", "it is"), ("I'm from Canada. —", "Are you?"), ("I've never been anywhere so warm. —", "Haven't you?"),
          ("Neither does my mother. / Would you like some cheese bread? —", "I'd love to / some"), ("I hope nobody asks that. —", "I hope not")]
    rsl = "".join(f'<li><i>{s}</i> {A(n, "min-width:26mm")}</li>' for s, n in rs)
    rsl = rsl.replace("Neither does my mother. / Would you", "Would you")
    b.page(f"""{sec(2, "Listening: the chatting lesson", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">Fernanda, a new City Steps guide, is nervous about talking to tourists. Danny helps her on the roof of the hostel.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["12.1 · NATURAL", "12.1 · SLOW"])}
{sub("B", "Listen again. Write the answers you hear.", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.7">{rsl}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> What two things does Danny tell Fernanda to do after "Yes"? {A("add something · ask something back", "min-width:60mm")}</p>
{talk(["Which topics are safe or risky in your country?", "Is Danny's advice useful? What would you add?"])}""",
    30, """<ol><li>Before listening: <i>What makes small talk difficult?</i></li>
<li>Ask the student to notice the echo questions (<i>Are you? Is it? Do they?</i>); they come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.ellipsis_echo_questions)

    # Page 4 - Practice
    ex = [("I love street food.", "So do I."), ("I've never tried açaí.", "Neither have I."), ("I'm exhausted.", "So am I."),
          ("I didn't sleep well.", "Neither did I."), ("I can cook.", "So can I.")]
    exl = "".join(f"<li>{s} (you agree) {A(w, 'min-width:30mm')}</li>" for s, w in ex)
    eq = [("I've just been to the Amazon.", "Have you?"), ("My sister speaks five languages.", "Does she?"), ("We won't be here tomorrow.", "Won't you?"),
          ("I met a famous singer.", "Did you?"), ("It's my birthday.", "Is it?")]
    eql = "".join(f"<li>{s} {A(w, 'min-width:24mm')}</li>" for s, w in eq)
    el = [(["I'd love to.", "I'd love."], "I'd love to.", "Fancy a coffee?"), (["I hope not.", "I don't hope."], "I hope not.", "Is it going to rain?"),
          (["I think so.", "I think it."], "I think so.", "Is the museum open?"), (["I'd rather not.", "I'd rather no."], "I'd rather not.", "Do you want to sing?")]
    ell = "".join(f"<li>{a} {ch(o, r_)}</li>" for o, r_, a in el)
    b.page(f"""{sec(4, "Practice: So do I!", "10 min")}
{sub("A", "Agree with So… I or Neither… I.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Show interest with an echo question.", "3 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0">{eql}</ol>
{sub("C", "Choose the correct short answer.", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{ell}</ol>
{talk(["Your teacher says five things about their week. Answer each one with an echo question and a follow-up question.", "Say three things you like. Your teacher agrees or disagrees."], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>To disagree: <i>Oh, I don't. · Really? I have.</i> Practise both after A.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are a tourist waiting for a walking tour. You answer briefly at first and get chattier if the student shows interest. Mention: you're from Ireland, you don't like the heat, your suitcase is lost, you love samba.")
    b.page(f"""{sec(5, "Speaking: keep it going", "18 min")}
{audiocard(["12.2"])}
{sub("A", "Listen and repeat. Make your voice go up in the echo questions.", "2 min", "12.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S122))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two situations. Where is small talk easier? What would you say to start?", "5 min")}
<div class="box sand"><h4>KEEPING A CONVERSATION GOING</h4><p style="margin:0;font-size:8.3pt"><i>So, what brings you here? · Really? Tell me more. · That reminds me… · Speaking of food,… · Anyway, it's been great chatting.</i></p></div>
{sub("C", "Role-play. You are the guide; your teacher is a tourist waiting for the tour. Keep the conversation going for three minutes and finish politely.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Is small talk a waste of time, or the start of every friendship?", "3 min")}""",
    32, """<ol><li>C: count the student's echo questions and follow-ups. Change roles.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("break the ice", "make people feel relaxed when they first meet"), ("hit it off", "like each other immediately"), ("talk shop", "talk about work outside work"),
           ("beat around the bush", "avoid saying something directly"), ("get a word in edgeways", "manage to speak when someone talks a lot"), ("on the tip of my tongue", "almost remembered")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:34mm')}</li>" for k in order2)
    nn = [("chat (adj.)", "chatty"), ("talk (adj.)", "talkative"), ("friend (adj.)", "friendly"), ("polite (opposite)", "impolite"), ("converse (noun)", "conversation"), ("interrupt (noun)", "interruption")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:22mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Conversation idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 32, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: TALKING AND PEOPLE</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("“I don't like it.” “Me too.”", "“Me neither.”", "agreeing with a negative."), ("“Come with us!” “I'd love.”", "“I'd love to.”", "keep <i>to</i>."), ("I hope no.", "I hope not.", "<i>not</i> replaces the clause.")])}
{lean.writing_task(sub, "A friend from abroad is going to work in your city. Write an informal email with advice about small talk: good topics, topics to avoid, and how to show interest.", "Hi! Great news about your job. You asked me about chatting to people here, so…", ["a friendly opening and closing", "two safe topics and one to avoid", "one short response or echo question as an example", "informal phrases and contractions", "150–200 words"], "I can start and keep a conversation going, show interest and agreement, and avoid repeating words.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the email, check the informal register. Next class: Unit 13, Born to snooze.</p>""")

    b.extra("Audio script", f"""
{sub("12.1", "The chatting lesson (natural and slow; Fernanda, Danny and Mrs. Lima)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S121)}</div>
{sub("12.2", "Repeat: short responses and echo questions")}
<p>{" · ".join(S122)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 12 - Chatting and small talk")
