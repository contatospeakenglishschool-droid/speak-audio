# Speak! Essenziell A1 - Einheit 19 "Termine" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L16) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 19", audio_json=os.path.join(HERE, "audio_de-a1-einheit-19.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "der Zahnarzt", "der zahnarzt"), ("B", "die Heizung", "die heizung"), ("C", "das Mittagessen", "das mittagessen"), ("D", "der Friseur", "der friseur"),
          ("E", "die Prüfung", "die prüfung"), ("F", "die Besprechung", "die besprechung"), ("G", "die Einladung", "die einladung"), ("H", "der Sport", "der sport")]
BANK = ["die Besprechung", "die Einladung", "der Friseur", "die Heizung", "das Mittagessen", "die Prüfung", "der Sport", "der Zahnarzt"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Büro."), ("Lena", "Rafael, hast du heute Zeit für einen Kaffee?"), ("Rafael", "Ja, nach der Besprechung."),
          ("Lena", "Wann ist die Besprechung?"), ("Rafael", "In einer Stunde."), ("Lena", "Gut. Dann bis nach der Besprechung!"),
          ("Erzählerin", "Dialog zwei. Am Telefon."), ("Rafael", "Herr Schneider, ich habe ein Problem. Die Heizung ist kaputt."),
          ("Herr Schneider", "Oh! Ich komme in einer Stunde."), ("Rafael", "In einer Stunde bin ich nicht da. Geht es nach der Arbeit?"),
          ("Herr Schneider", "Ja, um sechs Uhr. Ich habe dann für eine Stunde Zeit."), ("Rafael", "Vielen Dank!"),
          ("Erzählerin", "Dialog drei. Im Treppenhaus."), ("Jonas", "Rafael, hier ist eine Einladung. Am Samstag ist eine Party."),
          ("Rafael", "Gern! Kochen wir vor der Party?"), ("Jonas", "Ja! Und nach der Party fahre ich für zwei Tage nach Wien."), ("Rafael", "Dann gute Reise!")]
S192 = BANK
S193 = ["Wann hast du Zeit?", "Vor dem Mittagessen.", "Nach der Arbeit.", "In einer Stunde.", "In zwei Tagen.", "Wie lange?", "Für eine Stunde.", "Ich habe einen Termin beim Zahnarzt."]
PLAN = [("9 Uhr", "die Besprechung", "eine Stunde"), ("12 Uhr", "das Mittagessen", "eine Stunde"), ("14 Uhr", "der Zahnarzt", "eine Stunde"),
        ("16 Uhr", "der Friseur", "eine Stunde"), ("18 Uhr", "der Sport", "zwei Stunden"), ("20 Uhr", "die Party", "drei Stunden")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 19", "Termine", "Termine und Einladungen · Wann? · Wie lange?",
                       [("DU KANNST", "einen Termin machen und sagen, wann und wie lange"),
                        ("SPRACHE", "vor dem Sport · nach der Arbeit · in einer Stunde · für eine Stunde"),
                        ("AUSSPRACHE", "ü wie in Prüfung · z wie „ts“ in Zahnarzt · Akzent: beSPREchung")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ gern ☐ nicht gern</span></td>' for w in ["Zahnarzt", "Friseur", "Sport", "Prüfung"])
    b.page(f"""{sec(1, "Einstieg: Mein Kalender", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "19.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 19.2 (Seite 4).</li>
<li>B: <i>Der Sport? Gern!</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Termine</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Büro, Telefon, Treppenhaus</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>vor, nach, in</i> + Dativ · <i>für</i> + Akkusativ</td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · ü · z</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>dem / der, ordnen, Wann? / Wie lange?</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Rafaels Tag · einen Termin machen</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Block 3 beginnt. Neu sind zwei Fragen: <b>Wann?</b> (vor, nach, in) und <b>Wie lange?</b> (für). Als Chunks lernen; <i>am</i> und <i>um</i> sind schon bekannt. <i>Geht es …?, Gute Reise!</i> sind feste Ausdrücke.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Lena möchte mit Rafael Kaffee trinken, aber erst ist eine Besprechung. Rafaels Heizung ist kaputt: Herr Schneider kommt nach der Arbeit. Jonas lädt Rafael zur Party ein und fährt dann nach Wien.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Daqui a uma hora“ = <b>in einer Stunde</b>. „Depois do trabalho“ = <b>nach der Arbeit</b> (die Arbeit, obwohl <i>o trabalho</i>). „Por dois dias“ = <b>für zwei Tage</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 19.1 Drei Dialoge (langsam und natürlich) · Track 19.2 Termine · Track 19.3 Sätze</div>""")

    # Seite 2
    gr = [("Die Besprechung ist …", ["in einer Stunde", "um sechs Uhr"], "in einer Stunde"), ("Die … ist kaputt.", ["Uhr", "Heizung"], "Heizung"), ("Jonas fährt nach …", ["Berlin", "Wien"], "Wien")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ja,", "nach", " der Besprechung."), ("Ich komme", "in", " einer Stunde."), ("Geht es nach der", "Arbeit", "?"),
          ("Ich habe dann", "für", " eine Stunde Zeit."), ("Kochen wir", "vor", " der Party?"), ("Ich fahre für zwei", "Tage", " nach Wien.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Wann hast du Zeit?", "10 Min.")}
<p>Rafael hat heute viele Termine. Wann hat er Zeit?</p>
{audiocard(["19.1 · SLOW", "19.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "19.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "19.1 · NATURAL")}
<div class="bank">Arbeit · für · in · nach · Tage · vor</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>kaputt</i> mit Geste zeigen.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Dialog zwei ist formell (<i>Herr Schneider</i>).</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("der Sport", "vor <b>dem</b> Sport"), ("das Mittagessen", "nach <b>dem</b> Mittagessen"), ("die Arbeit", "nach <b>der</b> Arbeit"),
          ("eine Stunde", "in <b>einer</b> Stunde"), ("zwei Tage", "in zwei Tage<b>n</b>")]
    tv = "".join(f"<tr><td>{p}</td><td>{d}</td></tr>" for p, d in vb)
    chk = [("Vor", ["dem", "der"], "dem", "Sport."), ("Nach", ["dem", "der"], "der", "Prüfung."), ("In", ["ein", "einer"], "einer", "Stunde."),
           ("Nach", ["dem", "der"], "dem", "Mittagessen."), ("Für", ["eine", "einer"], "eine", "Stunde.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Wann? Wie lange?", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>Wann?</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th></th><th>Wie lange?</th></tr><tr><td>der Tag</td><td>für <b>einen</b> Tag</td></tr><tr><td>die Stunde</td><td>für <b>eine</b> Stunde</td></tr><tr><td>das Jahr</td><td>für <b>ein</b> Jahr</td></tr></table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>Wann?</b> vor · nach · in + <b>Dativ</b><br>der / das → <b>dem</b> · die → <b>der</b><br><br><b>Wie lange?</b> für + <b>Akkusativ</b><br><br>Schon bekannt: <b>am</b> Montag · <b>um</b> drei Uhr · <b>beim</b> Zahnarzt.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Nach der Stunde {R("habe ich / gehe ich …")}</div><div class="wline">Ich lerne Deutsch für {R("eine Stunde …")}</div></div>""",
    32, """<ol><li>A: Eine Zeitlinie mit dem Finger zeigen: <i>vor</i> ← der Termin → <i>nach</i>.</li>
<li>B: Zuerst fragen: <i>der, die oder das? Wann oder wie lange?</i></li>
<li>C: Nach der Zeit kommt das Verb auf Platz 2: <i>Nach der Stunde <b>gehe</b> ich …</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Nach die Arbeit.</td><td><b>Nach der Arbeit.</b></td></tr>
<tr><td>Ich komme in eine Stunde.</td><td><b>Ich komme in einer Stunde.</b></td></tr>
<tr><td>Nach der Arbeit ich habe Zeit.</td><td><b>Nach der Arbeit habe ich Zeit.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["19.2", "19.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "19.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "19.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>LAUTE</h4><b>ü</b>: <i>Pr<b>ü</b>fung, f<b>ü</b>r</i> &nbsp;·&nbsp; <b>z</b> = „ts“: <i><b>Z</b>ahnar<b>z</b>t</i> &nbsp;·&nbsp; Akzent: <i>be<b>SPRE</b>chung, <b>EIN</b>ladung</i></div>""",
    36, """<ol><li>Fehler 3: Das Verb steht auf Platz 2 (schon bekannt aus Einheit 10).</li>
<li><i>ü</i>: „i“ sagen und die Lippen rund machen.</li></ol>""")

    # Seite 5
    gs = [("Ich habe vor", "dem", " Mittagessen Zeit."), ("Lena geht nach", "der", " Arbeit zum Sport."), ("Herr Schneider kommt in", "einer", " Stunde."),
          ("Jonas fährt für", "einen", " Tag nach Wien."), ("Nach", "dem", " Zahnarzt esse ich nicht."), ("Die Prüfung ist in zwei", "Tagen", ".")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gs)]
    od = [("habe / Zeit / ich / nach der Arbeit", "Ich habe nach der Arbeit Zeit. / Nach der Arbeit habe ich Zeit."), ("in einer Stunde / komme / ich", "Ich komme in einer Stunde. / In einer Stunde komme ich."), ("du / wie lange / Zeit / hast / ?", "Wie lange hast du Zeit?")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("In einer Stunde.", "Wann?"), ("Für zwei Tage.", "Wie lange?"), ("Nach dem Sport.", "Wann?"), ("Für ein Jahr.", "Wie lange?")]
    cpl = "".join(f'<li>{a} → {ch(["Wann?", "Wie lange?"], x)}</li>' for a, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">dem · dem · der · einen · einer · Tagen</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Wann? oder Wie lange?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: <i>zum Sport</i> nur lesen.</li>
<li>C: Danach fragt der Lernende die Lehrkraft: <i>Wann …? Wie lange …?</i></li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:25%'><b>{u}</b></td><td>{w}</td><td style='width:30%'>{d}</td></tr>" for u, w, d in PLAN)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Rafaels Tag. Frag und antworte: Wann ist …? Wie lange?", "4 Min.")}
<table style="margin:0"><tr><th>Zeit</th><th>Termin</th><th>Dauer</th></tr>{pr}</table>
{sub("B", "Mach einen Termin. Spiel mit der Lehrkraft.", "5 Min.")}
<div class="two"><div class="msg"><b>A:</b> Hast du heute Zeit?<br><b>B:</b> Ja, nach der Arbeit.<br><b>A:</b> Wie lange?<br><b>B:</b> Für eine Stunde.</div>
<div class="msg"><b>A:</b> Guten Tag, ich habe ein Problem.<br><b>B:</b> Ich komme in zwei Stunden.<br><b>A:</b> Geht es um fünf Uhr?<br><b>B:</b> Ja, gern.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Was machst du nach der Arbeit?</li><li>Was machst du vor dem Frühstück?</li><li>Wie lange lernst du heute Deutsch?</li></ol>""",
    28, """<ol><li>A: <i>Wann ist der Zahnarzt? Nach dem Mittagessen. / Um 14 Uhr.</i> Beides ist richtig; zuerst <i>vor / nach</i> üben.</li>
<li>B: Dann Rollen tauschen; Dialog zwei mit <i>Sie</i>.</li>
<li>C: <i>Nach der Arbeit mache ich Sport.</i></li></ol>""")

    # Seite 7
    pc = [("Einheit 16", "Ich kann eine Wohnung beschreiben."), ("Einheit 17", "Ich kann sagen, was mir gefällt."),
          ("Einheit 19", "Ich kann sagen, wann ich Zeit habe."), ("Einheit 19", "Ich kann sagen, wie lange etwas ist."), ("Einheit 19", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Mein Tag.</b> Schreib 4 Sätze.</p>
<div class="msg">Vor dem Frühstück … · Nach der Arbeit … · Am Abend … · Ich lerne für …</div>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Nachricht an Jonas.</b> Du kommst zur Party. Wann kommst du? Wie lange hast du Zeit?</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Einheit 20 <i>Pläne und Wünsche</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("19.1", "Wann hast du Zeit? (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("19.2", "Termine")}
<p>{" · ".join(S192)}</p>
{sub("19.3", "Sätze")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 19 - Termine")
