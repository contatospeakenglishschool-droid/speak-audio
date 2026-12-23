# Speak! Independence B2 - Unit 11 "Work" (all English) - lean format, B2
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
setup(band="B2 · UNIT 11", audio_json="audio_b2-unit-11.json", img_dir="img")
lean.FORMAT_BOX = lean.FORMAT_BOX_B2

_r = json.load(open("roteiro.json"))["units"]["b2-unit-11"]
S111 = [x.split(": ", 1) for x in _r["11.1 A briefing with Carla"].split("\n")]
S112 = [x.split(": ", 1)[1] for x in _r["11.2 Repeat: about to, due to, set to"].split("\n")]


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
    cover = cover_html(T, "LEVEL B2 · UNIT 11", "Work", "What's coming next · <b>be about to, due to, set to, on the verge of</b>",
                       [("YOU CAN", "talk about jobs and responsibilities, say what is going to happen very soon or as planned, and ask about working conditions"),
                        ("LANGUAGE", "colleague · deadline · shift · overtime · workload · perks · raise · promotion · take on · learn the ropes"),
                        ("PRONUNCIATION", "weak 'to': about to, due to, set to")])
    df = {"colleague": "a person you work with", "deadline": "the last day or time to finish something",
          "overtime": "extra hours you work after your normal day", "perks": "extra benefits of a job, like free lunch",
          "promotion": "a move to a higher position", "raise": "an increase in your salary",
          "shift": "a fixed period of work, such as nights", "workload": "the amount of work you have to do"}
    words = sorted(df)
    order = [4, 7, 0, 6, 1, 3, 5, 2]
    kwl = "".join(f'<li>{df[words[i]]} {A(words[i], "min-width:20mm")}</li>' for i in order)
    b.page(f"""{sec(1, "Warm-up: how's work?", "7 min")}
<div style="display:flex;gap:3mm;align-items:flex-start">{img('A', 52, 34)}<div style="flex:1">
{talk(["What do you do? What is the best and the worst part of it?", "What is about to happen at your work or studies?", "Have you ever had to train a new person? How was it?"], "START TALKING")}</div></div>
{sub("A", "Work words. Read the definitions and write the words.", "3 min")}
<div class="bank">{" · ".join(words)}</div>
<ol style="font-size:8.5pt;line-height:1.65;margin:0;columns:2;column-gap:5mm">{kwl}</ol>
{talk(["Which perks matter most to you?", "Is a promotion always a good thing? Why or why not?", "How do you feel about working overtime?"], "USE THE WORDS")}""",
    30, """<ol><li>A: ask for examples from the student's own job. <i>Raise</i> is American English; British English says <i>pay rise</i>.</li></ol>""", cover=cover)

    b.extra("Lesson overview · 55–60 min", lean.overview(
        lean.std_rows("Danny's first briefing as senior guide: true or false · complete the planner · infer",
                      "be about to · be due to · be set to · be on the verge of", "Choose and rewrite · work collocations · Use it (oral)",
                      "weak 'to' (11.2) · compare two workplaces · role-play: asking for a raise · long turn", "work idioms · word building · writing: a job application", "Listening"),
        """LATE MAY. DANNY's first briefing as SENIOR GUIDE with CARLA, the manager of City Steps. The new street art night tour is due to start on June 20 (not August) because a hotel chain is on the verge of signing a contract. Numbers are set to rise in July; Danny will train two new guides, LUCAS (about to finish a tourism degree) and FERNANDA (about to leave a bank job), who start Monday. He will do evening shifts and plan routes, with paid overtime; his raise is due with the next salary. He mentions that he and BRUNO are about to start looking for an apartment (they haven't moved yet). Carla is losing her voice, so Danny leads Friday's staff meeting. VtG 5 is vocabulary only; we wrote the listening and added the B2 grammar point.""",
        """<i>I'm about to travelling</i>; <i>on the verge of to resign</i>; using <i>about to</i> with a time (<i>I'm about to start next year</i>); <i>a work</i> for <i>a job</i>; <i>work like a guide</i> for <i>work as a guide</i>.""",
        "Track 11.1 A briefing with Carla (Carla and Danny; natural and slow) · Track 11.2 Repeat: about to, due to, set to"))

    # Page 2 - Listening
    tf = [("Danny expected the night tour to start later.", "T"), ("The hotel chain has already signed.", "F: on the verge of signing"),
          ("Danny will train the new guides.", "T"), ("Fernanda works as a tour guide now.", "F: in a bank"),
          ("The overtime in July is not paid.", "F: it's paid"), ("Danny already has a new apartment.", "F: about to start looking")]
    tfl = "".join(f"<li>{s} <b>T / F</b> {R(a)}</li>" for s, a in tf)
    pl = [("New night tour starts:", "June 20"), ("Numbers go up in:", "July"), ("New guides start:", "Monday, 9 a.m."), ("Danny's raise arrives:", "with the next salary"), ("Danny leads the staff meeting:", "Friday")]
    pll = "".join(f'<li>{s} {A(n, "min-width:30mm")}</li>' for s, n in pl)
    b.page(f"""{sec(2, "Listening: a briefing with Carla", "12 min")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
<p style="margin:0 0 1mm;font-size:8.8pt">It's Danny's first week as senior guide. Carla, the manager of City Steps, wants to talk to him.</p>
{sub("A", "Listen. True (T) or false (F)?", "4 min")}
<ol style="margin:0;font-size:8.3pt;line-height:1.4">{tfl}</ol></div>{img('B', 38, 26)}</div>
{audiocard(["11.1 · NATURAL", "11.1 · SLOW"])}
{sub("B", "Listen again. Complete Danny's planner.", "3 min")}
<ol style="margin:0;font-size:8.5pt;line-height:1.7">{pll}</ol>
<p style="margin:.6mm 0;font-size:8.6pt"><b>Think about it:</b> Why does Carla think Danny is a good person to train the new guides? How does Danny feel? {A("he was new a year ago, so he remembers how it feels · excited but nervous", "min-width:60mm")}</p>
{talk(["Would you like to have a manager like Carla? Why?", "What would you say to Lucas and Fernanda on their first day?"])}""",
    30, """<ol><li>Before listening: <i>What changes when somebody is promoted?</i></li>
<li>Ask the student to note the phrases Carla uses for the future; they come back on page 3.</li></ol>""")

    # Page 3
    lean.grammar_in_class(b, grammar_ref.advanced_future_forms)

    # Page 4 - Practice
    ex = [(["about", "due"], "about", "Hurry up! The film is", "to start."), (["due", "verge"], "due", "The report is", "to be handed in on Friday."),
          (["set", "about"], "set", "Online sales are", "to double over the next five years."), (["verge", "border"], "verge", "She was so tired that she was on the", "of quitting.")]
    exl = "".join(f"<li>{a} {ch(o, r_)} {e}</li>" for o, r_, a, e in ex)
    wi = [("The train will leave at any second. (about)", "The train is about to leave."),
          ("The new manager is expected to arrive on Monday. (due)", "The new manager is due to arrive on Monday."),
          ("Experts predict that remote work will grow. (set)", "Remote work is set to grow."),
          ("The company will probably close very soon. (verge)", "The company is on the verge of closing."),
          ("I was going to email you when you called. (about)", "I was about to email you when you called.")]
    wil = "".join(f"<li>{s}<br>{A(w, 'min-width:90mm')}</li>" for s, w in wi)
    cl = [("meet", "a deadline"), ("apply for", "a job"), ("hand in", "your notice"), ("be in charge of", "a team"), ("take on", "new staff")]
    cbank = " · ".join(sorted(c for c, _ in cl))
    cll = "".join(f"<li>{gap(cl[k][0], 22)} {cl[k][1]}</li>" for k in [3, 0, 4, 2, 1])
    b.page(f"""{sec(4, "Practice: about to start", "10 min")}
{sub("A", "Choose.", "2 min")}
<ol style="line-height:1.6;font-size:8.4pt;margin:0">{exl}</ol>
{sub("B", "Rewrite with the word in brackets.", "4 min")}
<ol style="line-height:1.35;font-size:8.4pt;margin:0">{wil}</ol>
{sub("C", "Work collocations: " + cbank + ".", "2 min")}
<ol style="line-height:1.55;font-size:8.4pt;margin:0;columns:2;column-gap:5mm">{cll}</ol>
{talk(["What were you about to do when this class started?", "What is due to happen in your life this month?", "Which jobs are set to disappear?"], "USE IT: ANSWER OUT LOUD")}""",
    30, """<ol><li>A: <i>about to</i> = seconds or minutes; <i>due to</i> = scheduled. Don't confuse <i>due to</i> here with <i>due to</i> = because of.</li></ol>""")

    # Page 5 - Speaking
    card = ("You are the student's manager. They want a raise or more flexible hours. Ask what they have achieved, say that the company is about to cut costs, and that a new contract is on the verge of being signed. Negotiate and agree on something.")
    b.page(f"""{sec(5, "Speaking: negotiating at work", "18 min")}
{audiocard(["11.2"])}
{sub("A", "Listen and repeat. Notice the weak 'to': about_to /təˈbaʊtə/, due_to, set_to.", "2 min", "11.2")}
<p style="margin:.3mm 0;font-size:8.6pt;line-height:1.55">{" &nbsp;·&nbsp; ".join(f"<b>{i+1}</b> {x}" for i, x in enumerate(S112))}</p>
<div style="display:flex;gap:4mm;justify-content:center;margin:1mm 0">{img('D', 62, 36)}{img('E', 62, 36)}</div>
{sub("B", "Long turn (1 minute to plan, 2 minutes to talk): compare the two workplaces. What are the advantages of each? Which one is set to be more common?", "5 min")}
<div class="box sand"><h4>ASKING FOR SOMETHING AT WORK</h4><p style="margin:0;font-size:8.3pt"><i>Have you got a minute? · I'd like to talk about… · Since I started, I've… · Would you be open to…? · I was about to suggest… · Let's meet halfway.</i></p></div>
{sub("C", "Role-play. Ask your manager (your teacher) for a raise or more flexible hours. Give two reasons and reach an agreement.", "6 min")}
{('<div class="box" style="font-size:8.0pt;margin:.5mm 0">' + R(card) + '</div>') if T else ''}
{sub("D", "Discuss: Would you rather have a well-paid job you don't like, or a job you love with a low salary?", "3 min")}""",
    32, """<ol><li>C: push for polite, indirect requests. Change roles if there is time.</li>
<li>Last 2 minutes: wrap-up (two corrections and the can-do question).</li></ol>""")

    # Homework
    idi = [("learn the ropes", "learn how to do a new job"), ("get the ball rolling", "start a project or activity"), ("call it a day", "stop working for now"),
           ("burn the midnight oil", "work late into the night"), ("climb the career ladder", "get better and better positions"), ("think outside the box", "find new, creative ideas")]
    order2 = [3, 0, 5, 2, 4, 1]
    ibank = sorted(i for i, _ in idi)
    idl = "".join(f"<li>{idi[k][1]} {A(idi[k][0], 'min-width:34mm')}</li>" for k in order2)
    nn = [("a person or company that gives jobs", "employer"), ("a person who works for them", "employee"), ("not having a job (adj.)", "unemployed"),
          ("a person who applies", "applicant"), ("the form you send for a job", "application"), ("when you move up (noun)", "promotion")]
    nnl = "".join(f"<li>{a}: {A(n, 'min-width:22mm')}</li>" for a, n in nn)
    b.page(f"""{sec("H", "Homework", "at home")}
<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:1">
{sub("A", "Work idioms. Match the meaning to the idiom: " + " · ".join(ibank) + ".", "")}
<ol style="line-height:1.45;font-size:8.3pt;margin:0">{idl}</ol></div>{img('C', 32, 24)}</div>
<div class="box" style="margin:1mm 0"><h4>WORD BUILDING: EMPLOY, APPLY, PROMOTE</h4>
<ol style="line-height:1.6;font-size:8.4pt;margin:0;columns:2;column-gap:4mm">{nnl}</ol></div>
{lean.watch_out([("I'm about to leaving.", "I'm about to leave.", "<i>about to</i> + base verb."), ("She's on the verge of to resign.", "She's on the verge of resigning.", "<i>of</i> + -ing."), ("I work like a guide.", "I work as a guide.", "<i>as</i> = my job.")])}
{lean.writing_task(sub, "City Steps is about to take on a part-time guide. Write an email applying for the job: why you want it, your experience and strengths, when you are available and one question about the conditions.", "Dear Carla, I am writing to apply for the position of…", ["a formal opening and closing", "two strengths with examples", "your availability, with a future form from this unit", "one polite question", "150–200 words"], "I can talk about jobs and responsibilities, say what is about to happen or is planned, and ask about working conditions.", words="150–200")}""",
    25, """<p>Check A and the word building in 3 minutes at the start of the next class. In the email, check the formal register and at least one of the new future forms. Next class: Unit 12, Chatting and small talk.</p>""")

    b.extra("Audio script", f"""
{sub("11.1", "A briefing with Carla (natural and slow; Carla and Danny)")}
<div style="line-height:1.25;font-size:8.1pt">{"".join(f"<p style='margin:.4mm 0'><b>{n}:</b> {t}</p>" for n, t in S111)}</div>
{sub("11.2", "Repeat: about to, due to, set to")}
<p>{" · ".join(S112)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Independence 11 - Work")
