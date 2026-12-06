# Speak! Essenziell A1 - Einheit 10 "Hast du Zeit?" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L8) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 10", audio_json=os.path.join(HERE, "audio_de-a1-einheit-10.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "das Konzert", "das konzert"), ("B", "das Restaurant", "das restaurant"), ("C", "das Kino", "das kino"), ("D", "das Schwimmbad", "das schwimmbad"),
          ("E", "das Museum", "das museum"), ("F", "die Party", "die party"), ("G", "das Theater", "das theater"), ("H", "der Park", "der park")]
BANK = ["das Kino", "das Konzert", "das Museum", "der Park", "die Party", "das Restaurant", "das Schwimmbad", "das Theater"]
DAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Büro."), ("Lena", "Rafael, hast du am Samstag Zeit?"), ("Rafael", "Am Samstag? Ja. Warum?"),
          ("Lena", "Gehen wir ins Kino?"), ("Rafael", "Gern! Um wie viel Uhr?"), ("Lena", "Um acht Uhr."),
          ("Erzählerin", "Dialog zwei. Am Telefon."), ("Jonas", "Hallo, Rafael! Hast du am Freitag Zeit? Wir spielen Fußball im Park."),
          ("Rafael", "Am Freitag arbeite ich bis sechs Uhr. Um sieben?"), ("Jonas", "Ja, um sieben ist super."),
          ("Erzählerin", "Dialog drei. Im Café."), ("Aylin", "Rafael, am Sonntag ist eine Party bei mir. Kommst du?"),
          ("Rafael", "Am Sonntag? Leider nicht. Am Sonntag habe ich keine Zeit. Ich fahre nach Berlin."), ("Aylin", "Schade! Na dann, bis Montag!")]
S102 = BANK
S103 = ["Montag, Dienstag, Mittwoch, Donnerstag, Freitag, Samstag, Sonntag", "Wie spät ist es? – Es ist acht Uhr.", "Um wie viel Uhr? – Um sieben Uhr.",
        "Hast du am Samstag Zeit?", "Ja, gern!", "Leider nicht. Am Samstag habe ich keine Zeit.", "Am Montag arbeite ich."]
CLOCK = """<svg viewBox="0 0 60 60" width="15mm" height="15mm"><circle cx="30" cy="30" r="27" fill="#fff" stroke="#176074" stroke-width="2.5"/>
{ticks}<line x1="30" y1="30" x2="{hx}" y2="{hy}" stroke="#176074" stroke-width="3.5" stroke-linecap="round"/>
<line x1="30" y1="30" x2="30" y2="9" stroke="#176074" stroke-width="2" stroke-linecap="round"/><circle cx="30" cy="30" r="2.2" fill="#176074"/></svg>"""


def clock(h):
    import math
    ticks = "".join(f'<line x1="{30 + 23 * math.sin(math.radians(k * 30)):.1f}" y1="{30 - 23 * math.cos(math.radians(k * 30)):.1f}" x2="{30 + 26 * math.sin(math.radians(k * 30)):.1f}" y2="{30 - 26 * math.cos(math.radians(k * 30)):.1f}" stroke="#77acb5" stroke-width="1.5"/>' for k in range(12))
    a = math.radians((h % 12) * 30)
    return CLOCK.format(ticks=ticks, hx=f"{30 + 14 * math.sin(a):.1f}", hy=f"{30 - 14 * math.cos(a):.1f}")


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 10", "Hast du Zeit?", "Wochentage · Uhrzeit · Verabredungen",
                       [("DU KANNST", "jemanden einladen, ja oder nein sagen und einen Tag und eine Uhrzeit finden"),
                        ("SPRACHE", "am Montag · um acht Uhr · Hast du Zeit? · Am Montag arbeite ich. (Verb auf Platz 2)"),
                        ("AUSSPRACHE", "die Wochentage · -tag am Ende = „k“")])
    shuffled = ["Freitag", "Montag", "Sonntag", "Mittwoch", "Samstag", "Dienstag", "Donnerstag"]
    dl = "".join(f'<td style="width:14.28%;text-align:center"><b>{d}</b><br>{A(str(DAYS.index(d) + 1), "min-width:8mm")}</td>' for d in shuffled)
    b.page(f"""{sec(1, "Einstieg: Freizeit in der Stadt", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "10.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Die Wochentage. Hör zu und ordne: 1–7.", "3 Min.", "10.3")}
<table class="ck"><tr>{dl}</tr></table>""",
    30, """<ol><li>A: Track 10.2 (Seite 4). Fast alle Wörter sind <i>das</i>-Wörter. Fragen: <i>Was machst du gern? Gehst du gern ins Kino?</i> (nur verstehen). Wiederholung zuerst: <i>Was machst du gern? Kannst du …?</i></li>
<li>B: Track 10.3, erste Zeile. Montag = 1 … Sonntag = 7. Im Deutschen beginnt die Woche am Montag.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Orte in der Freizeit · die Wochentage</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Drei Einladungen: drei kurze Dialoge</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>am</i> + Tag · <i>um</i> + Uhrzeit · Verb auf Platz 2</td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Orte, Tage, Uhrzeiten · <i>-tag</i></td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>am / um, ordnen, Uhrzeiten</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Wochenplan: einen Termin finden</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu sind: die Wochentage mit <b>am</b>, die volle Uhrzeit mit <b>um</b> (nur volle Stunden; <i>halb</i> und <i>Viertel</i> kommen später), <i>Hast du Zeit? – Ja, gern! / Leider nicht.</i> und die Regel: Wenn der Satz mit der Zeit beginnt, steht das Verb trotzdem auf Platz 2. <i>wissen</i> nur als feste Wendung: <i>Ich weiß nicht.</i></div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Block 2 beginnt. Lena lädt Rafael ins Kino ein: Samstag, um acht Uhr. Jonas fragt: Fußball am Freitag? Rafael arbeitet bis sechs – also um sieben. Aylin macht am Sonntag eine Party, aber Rafael fährt nach Berlin.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„No sábado“ = <b>am</b> Samstag (nicht <i>in</i>). „Às oito“ = <b>um</b> acht Uhr. Und: <i>Am Montag ich arbeite</i> ✗ → <b>Am Montag arbeite ich.</b> Im Portugiesischen bleibt das Subjekt vorne, im Deutschen steht das Verb auf Platz 2.</div>
<div class="box"><h4>AUDIO</h4>Track 10.1 Drei Dialoge (langsam und natürlich) · Track 10.2 Orte · Track 10.3 Tage und Uhrzeiten</div>""")

    # Seite 2
    gr = [("Lena und Rafael gehen am Samstag …", ["ins Kino", "ins Museum"], "ins Kino"), ("Fußball am Freitag um …", ["sechs Uhr", "sieben Uhr"], "sieben Uhr"), ("Am Sonntag fährt Rafael nach …", ["Berlin", "Bremen"], "Berlin")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Rafael, hast du", "am", " Samstag Zeit?"), ("Gern! Um wie viel", "Uhr", "?"), ("", "Um", " acht Uhr."),
          ("Am Freitag", "arbeite", " ich bis sechs Uhr."), ("", "Leider", " nicht."), ("Am Sonntag habe ich keine", "Zeit", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Hast du Zeit?", "10 Min.")}
<p>Rafael bekommt drei Einladungen: von Lena, von Jonas und von Aylin. Was sagt er?</p>
{audiocard(["10.1 · SLOW", "10.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "10.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "10.1 · NATURAL")}
<div class="bank">am · arbeite · Leider · Uhr · Um · Zeit</div>
{twocol(gl, 4)}
{sub("C", "Ja oder nein? Wer sagt ja, wer sagt nein? Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. Neu und nur zum Verstehen: <i>Warum?</i>, <i>Schade!</i>, <i>bis sechs Uhr</i>, <i>ins Kino</i> (feste Wendung).</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Lena → ja (<i>Gern!</i>), Jonas → ja, aber um sieben, Aylin → nein (<i>Leider nicht</i>). Dann lesen, der Lernende ist Rafael.</li></ol>""")

    # Seite 3 (explanation first)
    chk = [("Hast du", ["am", "in"], "am", "Montag Zeit?"), ("Der Film ist", ["um", "am"], "um", "acht Uhr."), ("Am Freitag", ["ich arbeite", "arbeite ich"], "arbeite ich", "bis sechs."),
           ("Hast du am Sonntag Zeit? –", ["Leider nicht.", "Nicht leider."], "Leider nicht.", "")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: am, um · Verb auf Platz 2", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th>Wann?</th><th></th></tr>
<tr><td>Tag</td><td><b>am</b> Montag, <b>am</b> Samstag</td></tr><tr><td>Uhrzeit</td><td><b>um</b> acht Uhr, <b>um</b> 19 Uhr</td></tr>
<tr><td>Frage</td><td>Wie spät ist es? – Es ist acht Uhr.<br><b>Um wie viel Uhr?</b> – <b>Um</b> acht.</td></tr></table>
<table style="margin:1.5mm 0 0"><tr><th>Einladen</th><th>Antworten</th></tr>
<tr><td>Hast du am Samstag Zeit?<br>Gehen wir ins Kino?</td><td>Ja, gern! / Super!<br>Leider nicht. Ich habe keine Zeit.</td></tr></table></div>
<div><table style="margin:0"><tr><th>1</th><th>2 (Verb)</th><th>…</th></tr>
<tr><td>Ich</td><td><b>arbeite</b></td><td>am Montag.</td></tr><tr><td>Am Montag</td><td><b>arbeite</b></td><td>ich.</td></tr>
<tr><td>Um sieben</td><td><b>spielen</b></td><td>wir Fußball.</td></tr></table>
<div class="box" style="margin:1.5mm 0 0"><h4>REGELN</h4>Tag → <b>am</b>. Uhrzeit → <b>um</b>. &nbsp;·&nbsp; Das Verb steht immer auf <b>Platz 2</b> – auch wenn der Satz mit der Zeit beginnt: <i>Am Montag <b>arbeite</b> ich.</i></div></div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib zwei Sätze.", "3 Min.")}
<div class="two"><div class="wline">Am Montag {R("arbeite ich …")}</div><div class="wline">Am Samstag {R("spiele ich … / gehe ich …")}</div></div>""",
    32, """<ol><li>A: Zuerst <i>am / um</i>, dann die Tabelle mit den Plätzen. Mit Karten üben: <i>Am Montag</i> + <i>arbeite</i> + <i>ich</i> – der Lernende tauscht die Plätze. <i>wir</i> (spielen) nur lesen.</li>
<li>B: Satz 3 ist der typische Fehler. Satz 4: <i>Leider nicht</i> ist eine feste Wendung.</li>
<li>C: Freie Sätze. Wichtig: das Verb direkt nach dem Tag.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Hast du Zeit in Samstag?</td><td><b>Hast du am Samstag Zeit?</b></td></tr>
<tr><td>Der Film ist in acht Uhr.</td><td><b>Der Film ist um acht Uhr.</b></td></tr>
<tr><td>Am Montag ich arbeite.</td><td><b>Am Montag arbeite ich.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["10.2", "10.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "10.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S102)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "10.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S103)}</div>
<div class="box"><h4>LAUTE</h4><b>-tag</b> am Ende klingt wie „-tak“: <i>Mon<b>tag</b>, Sams<b>tag</b></i> &nbsp;·&nbsp; <b>w</b> = „v“: <i>Mitt<b>w</b>och, <b>w</b>ie viel</i> &nbsp;·&nbsp; <b>ch</b> in <i>Mittwo<b>ch</b></i> hinten im Hals &nbsp;·&nbsp; Akzent vorne: <i><b>Mon</b>tag, <b>Don</b>nerstag</i></div>""",
    36, """<ol><li>Fehler: <i>am</i> und <i>um</i> mit zwei Karten üben (Kalender = am, Uhr = um).</li>
<li>4A/4B: Am Wortende werden <i>g, d, b</i> hart: <i>Tag</i> [k], <i>und</i> [t]. Die Tage zweimal schnell hintereinander sagen lassen.</li></ol>""")

    # Seite 5
    gw = ["am", "um", "am", "um", "Am", "um"]
    gs = [("Hast du", " Dienstag Zeit?"), ("Das Konzert ist", " neun Uhr."), ("Ich arbeite", " Montag."), ("Wir essen", " zwölf Uhr."), ("", " Samstag habe ich Zeit."), ("Das Kino ist", " zwanzig Uhr.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:14mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("Zeit / am / hast / du / Freitag / ?", "Hast du am Freitag Zeit?"), ("Montag / arbeite / am / ich", "Am Montag arbeite ich."), ("ist / um / das Kino / acht Uhr", "Das Kino ist um acht Uhr.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    hrs = [7, 10, 3, 9]
    cr = "".join(f'<td style="width:25%;text-align:center">{clock(h)}<br>{A(f"Es ist {["", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn", "elf", "zwölf"][h]} Uhr.", "min-width:30mm")}</td>' for h in hrs)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze: am oder um?", "3 Min.")}
<div class="bank">am · am · Am · um · um · um</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "2 Min.")}
<ol>{ol5}</ol>
{sub("C", "Wie spät ist es? Schreib.", "3 Min.")}
<table class="ck"><tr>{cr}</tr></table>""",
    24, """<ol><li>A: <i>am</i> + Tag, <i>um</i> + Uhrzeit. Satz 5 beginnt mit <i>Am</i> – das Verb (<i>habe</i>) steht danach.</li>
<li>C: Nur volle Stunden: 7, 10, 3, 9 Uhr. Im Alltag sagt man oft 19 Uhr = sieben Uhr abends.</li></ol>""")

    # Seite 6
    plan = [("Montag", "arbeiten bis 18 Uhr", "…"), ("Dienstag", "Deutschkurs um 19 Uhr", "…"), ("Mittwoch", "–", "…"), ("Donnerstag", "Fußball um 19 Uhr", "…"),
            ("Freitag", "–", "…"), ("Samstag", "Kino mit Lena um 20 Uhr", "…"), ("Sonntag", "Berlin", "…")]
    pr = "".join(f"<tr><td><b>{d}</b></td><td>{r}</td><td>{m}</td></tr>" for d, r, m in plan)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Das ist Rafaels Woche. Schreib deine Woche daneben.", "4 Min.")}
<table style="margin:0"><tr><th>Tag</th><th>Rafael</th><th>Ich</th></tr>{pr}</table>
{sub("B", "Spiel mit der Lehrkraft: Du bist Rafael. Die Lehrkraft lädt dich ein. Findet einen Tag und eine Uhrzeit.", "4 Min.")}
<div class="msg"><b>A:</b> Hast du am Montag Zeit? Gehen wir ins Restaurant?<br><b>B:</b> Am Montag? Leider nicht. Am Montag arbeite ich bis 18 Uhr. Am Mittwoch?<br><b>A:</b> Ja, gern! Um wie viel Uhr?<br><b>B:</b> Um sieben?<br><b>A:</b> Super!</div>
{sub("C", "Jetzt mit deiner Woche. Lade die Lehrkraft ein: ins Kino, ins Museum, in den Park …", "4 Min.")}""",
    30, """<ol><li>A: Der Lernende schreibt seine echte Woche (Stichwörter reichen). B: Die Lehrkraft lädt ein (Restaurant, Konzert, Schwimmbad …), der Lernende antwortet mit Rafaels Plan: frei sind nur Mittwoch und Freitag.</li>
<li>C: Der Lernende lädt ein. <i>ins Kino, ins Museum, in den Park</i> sind feste Wendungen – nicht erklären.</li></ol>""")

    # Seite 7
    pc = [("Einheit 08", "Ich kann sagen, was ich gern mache."), ("Einheit 10", "Ich kann die Wochentage und die Uhrzeit sagen."),
          ("Einheit 10", "Ich kann jemanden einladen und ja oder nein sagen."), ("Einheit 10", "Ich kann Sätze mit der Zeit beginnen (Am Montag arbeite ich).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Meine Woche.</b> Schreib 5 Sätze. Beginne mit dem Tag.</p>
<div class="msg">Am Montag arbeite ich bis 17 Uhr. · Am Dienstag …</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Einladung.</b> Schreib eine kurze Nachricht an Lena: Lade sie ein (Tag, Uhrzeit, Ort).</p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Der Lernende liest die Einladung vor, die Lehrkraft antwortet als Lena (ja oder nein). In Einheit 11 kommen Essen und Trinken, <i>mögen</i> und <i>ich möchte</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("10.1", "Hast du Zeit? (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("10.2", "Orte")}
<p>{" · ".join(S102)}</p>
{sub("10.3", "Tage und Uhrzeiten")}
<p>{" · ".join(S103)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 10 - Hast du Zeit")
