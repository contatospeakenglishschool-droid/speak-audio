# Speak! Essenziell A1 - Einheit 33 "Mein Tag" (alles auf Deutsch, für absolute Anfänger; Block 4, Alltag) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 33", audio_json=os.path.join(HERE, "audio_de-a1-einheit-33.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order, photos shuffled
PHOTOS = [('A', 'einkaufen', 'einkaufen'), ('B', 'kochen', 'kochen'), ('C', 'arbeiten', 'arbeiten'), ('D', 'frühstücken', 'frühstücken'), ('E', 'schlafen', 'schlafen'), ('F', 'duschen', 'duschen'), ('G', 'fernsehen', 'fernsehen'), ('H', 'aufstehen', 'aufstehen')]
BANK = ['arbeiten', 'aufstehen', 'duschen', 'einkaufen', 'fernsehen', 'frühstücken', 'kochen', 'schlafen']

SCRIPT = [('Erzählerin', 'Dialog eins. Am Samstag im Café.'), ('Jonas', 'Rafael, wie ist dein Tag? Am Montag zum Beispiel.'), ('Rafael', 'Ich stehe um sieben Uhr auf. Dann frühstücke ich.'), ('Jonas', 'Um sieben? Ich stehe um neun Uhr auf.'), ('Rafael', 'Du studierst. Ich arbeite!'), ('Jonas', 'Und am Mittag?'), ('Rafael', 'Am Mittag esse ich mit Lena. Wir essen in der Firma.'), ('Erzählerin', 'Dialog zwei. Und am Abend?'), ('Jonas', 'Was machst du am Abend?'), ('Rafael', 'Am Abend kaufe ich ein und koche.'), ('Jonas', 'Am Freitag spielen wir Karten, oder?'), ('Rafael', 'Ja, gern! Kommen deine Freunde auch?'), ('Jonas', 'Ja. Sie kommen um acht. Sie kochen gern.'), ('Rafael', 'Super. Aber am Samstag schlafe ich lange.')]
S3 = ['Ich stehe um sieben auf.', 'Dann frühstücke ich.', 'Wir essen in der Firma.', 'Am Abend koche ich.', 'Wir spielen Karten.', 'Sie kommen um acht.', 'Und du?', 'Ich schlafe lange.']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 33", "Mein Tag", "Aufstehen, arbeiten, kochen · Was machen wir?",
                       [("DU KANNST", "deinen Tag erzählen"),
                        ("SPRACHE", "ich koche, du kochst, wir kochen · Am Abend koche ich."),
                        ("AUSSPRACHE", "ü wie in frühstücken · st wie in aufstehen")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["kochen", "einkaufen", "fernsehen", "lange schlafen"])
    b.page(f"""{sec(1, "Einstieg: Mein Tag", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "33.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 33.2 (Seite 4).</li>
<li>B: <i>Ich koche oft. Ich sehe nie fern.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Verben: mein Tag</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>den Tag verstehen</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>Präsens: alle Personen · Verb auf Platz 2</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>ü, st</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Endungen, Wortstellung</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Rafaels Tag · dein Tag</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>BLOCK 4: A1 IM ALLTAG</h4>Hier sieht der Lernende zum ersten Mal <b>alle Personen</b> im Präsens. Schwerpunkt: <i>ich, du, er/sie</i> wiederholen, <i>wir</i> und <i>sie</i> neu. <i>ihr</i> nur zeigen: Es kommt in Einheit 34. <i>und, aber, oder</i> in ganzen Sätzen lernen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael und Jonas sprechen am Samstag im Café über den Tag. Am Freitag spielen sie Karten, auch Jonas' Freunde kommen.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Im Deutschen braucht jeder Satz das Subjekt: <b>Ich</b> koche (nicht nur <i>koche</i>). Das Verb steht auf Platz 2: <i>Am Abend <b>koche</b> ich.</i></div>
<div class="box"><h4>AUDIO</h4>Track 33.1 Mein Tag (langsam und natürlich) · Track 33.2 Verben · Track 33.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael steht um … auf.", ["sieben", "neun"], "sieben"), ("Am Mittag isst Rafael mit …", ["Jonas", "Lena"], "Lena"), ("Am Freitag spielen sie …", ["Fußball", "Karten"], "Karten")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich stehe um sieben Uhr", "auf", "."), ("Dann", "frühstücke", " ich."), ("Wir", "essen", " in der Firma."),
          ("Am Abend", "koche", " ich."), ("Am Freitag", "spielen", " wir Karten."), ("Am Samstag", "schlafe", " ich lange.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Wie ist dein Tag?", "10 Min.")}
<p>Jonas fragt Rafael: Was machst du am Montag und am Abend?</p>
{audiocard(["33.1 · SLOW", "33.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "33.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "33.1 · NATURAL")}
<div class="bank">auf · essen · frühstücke · koche · schlafe · spielen</div>
{twocol(gl, 4)}
{sub("C", "Lies die Gespräche mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version. Bei Satz 4 hört man: <i>kaufe ich ein und koche</i>.</li>
<li>C: Der Lernende liest Rafael.</li></ol>""")

    # Seite 3
    rows = [("ich", "-e", "koche", "arbeite", "stehe … auf"), ("du", "-st", "kochst", "arbeitest", "stehst … auf"), ("er / sie", "-t", "kocht", "arbeitet", "steht … auf"),
            ("wir", "-en", "kochen", "arbeiten", "stehen … auf"), ("ihr", "-t", "kocht", "arbeitet", "steht … auf"), ("sie / Sie", "-en", "kochen", "arbeiten", "stehen … auf")]
    tb = "".join(f"<tr><td><b>{p}</b></td><td>{e}</td><td>{x}</td><td>{y}</td><td>{z}</td></tr>" for p, e, x, y, z in rows)
    chk = [("Ich", ["koche", "kocht"], "koche", "."), ("Jonas", ["spiele", "spielt"], "spielt", "Gitarre."), ("Wir", ["arbeitet", "arbeiten"], "arbeiten", "heute."),
           ("Die Freunde", ["kommt", "kommen"], "kommen", "um acht."), ("Am Abend", ["ich koche", "koche ich"], "koche ich", ".")]
    cl = "".join(f'<li>{s} {ch(o, a)}{"" if c == "." else " "}{c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Präsens · Verb auf Platz 2", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<table style="margin:0"><tr><th style="width:24%">Person</th><th style="width:12%">Endung</th><th>kochen</th><th>arbeiten</th><th>aufstehen</th></tr>{tb}</table>
<div class="box" style="margin-top:2mm"><h4>REGELN</h4>Das Verb steht auf <b>Platz 2</b>: <i>Ich koche am Abend. Am Abend <b>koche</b> ich.</i><br>
<b>und · aber · oder</b>: <i>Ich koche <b>und</b> esse. Ich arbeite, <b>aber</b> Jonas schläft. Tee <b>oder</b> Kaffee?</i></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Am Morgen {R("frühstücke ich.")}</div><div class="wline">Am Abend {R("koche ich.")}</div></div>""",
    30, """<ol><li>A: <i>arbeiten</i>: <i>du arbeit<b>e</b>st, er arbeit<b>e</b>t</i>.</li><li>Die Tabelle nicht auswendig lernen lassen: mit <i>ich</i> und <i>wir</i> beginnen.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Am Abend ich koche.</td><td><b>Am Abend koche ich.</b></td></tr>
<tr><td>Wir kocht.</td><td><b>Wir kochen.</b></td></tr>
<tr><td>Ich aufstehe um sieben.</td><td><b>Ich stehe um sieben auf.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["33.2", "33.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "33.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "33.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>LAUTE</h4><b>ü</b>: <i>fr<b>ü</b>hstücken, f<b>ü</b>nf</i> &nbsp;·&nbsp; <b>st</b> = scht: <i>auf<b>st</b>ehen</i> &nbsp;·&nbsp; <b>sch</b>: <i><b>sch</b>lafen, du<b>sch</b>en</i></div>""",
    36, """<ol><li><i>ü</i>: <i>i</i> sagen und die Lippen rund machen.</li></ol>""")

    # Seite 5
    en = [("ich arbeit", "e"), ("du koch", "st"), ("er lern", "t"), ("wir spiel", "en"), ("Lena wohn", "t"), ("sie (Plural) komm", "en")]
    el = [f'<li value="{i+1}">{s}{A(x, "min-width:14mm")}</li>' for i, (s, x) in enumerate(en)]
    od = [("um sieben / ich / auf / stehe", "Ich stehe um sieben auf."), ("am Montag / arbeite / ich", "Am Montag arbeite ich. / Ich arbeite am Montag."), ("wir / am Abend / kochen", "Wir kochen am Abend.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    od1 = [("Dann arbeitet Rafael.", "3"), ("Rafael steht um sieben Uhr auf.", "1"), ("Am Abend kauft er ein.", "5"), ("Er frühstückt.", "2"), ("Am Mittag isst er mit Lena.", "4")]
    o1 = "".join(f'<tr><td style="width:14mm;text-align:center">{A(n, "min-width:8mm")}</td><td>{s}</td></tr>' for s, n in od1)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze die Endung.", "3 Min.")}
{twocol(el, 4)}
{sub("B", "Ordne die Wörter.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Rafaels Tag. Schreib 1–5.", "2 Min.")}
<table style="margin:0">{o1}</table>""",
    24, """<ol><li>C: Danach laut lesen.</li></ol>""")

    # Seite 6
    plan = "".join(f"<tr><td style='width:30%'><b>{a}</b></td><td>{p}</td></tr>" for a, p in [("7:00 Uhr", "aufstehen"), ("7:30 Uhr", "frühstücken"), ("9:00 Uhr", "arbeiten"), ("12:00 Uhr", "mit Lena essen"), ("18:00 Uhr", "einkaufen"), ("19:00 Uhr", "kochen"), ("23:00 Uhr", "schlafen")])
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Rafaels Tag. Frag und antworte: Was macht Rafael um … Uhr?", "4 Min.")}
<table style="margin:0"><tr><th>Uhrzeit</th><th>Rafael</th></tr>{plan}</table>
{sub("B", "Und dein Tag? Spiel mit der Lehrkraft.", "5 Min.")}
<div class="two"><div class="msg"><b>Du fragst</b><br>Wann stehst du auf?<br>Was machst du am Mittag?<br>Was machst du am Abend?</div>
<div class="msg"><b>Du antwortest</b><br>Ich stehe um … Uhr auf.<br>Am Mittag … ich.<br>Am Abend … ich und …</div></div>
{sub("C", "Du und deine Freunde: Erzähl mit Wir …", "3 Min.")}
<div class="bank">Wir kochen … · Wir sehen fern. · Wir spielen … · Wir kaufen ein.</div>""",
    22, """<ol><li>A: Antwort: <i>Um sieben Uhr steht er auf.</i></li><li>C: Familie, Freunde oder Kollegen.</li></ol>""")

    # Seite 7
    pc = [("Einheit 31", "Ich kann eine Fahrkarte kaufen."), ("Einheit 32", "Ich kann höflich bestellen."),
          ("Einheit 33", "Ich kann meinen Tag erzählen."), ("Einheit 33", "Ich kann sagen: Wir …"), ("Einheit 33", "Ich setze das Verb auf Platz 2.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Mein Tag.</b> Wann stehst du auf? Was machst du dann? (4–5 Sätze)</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Mein Wochenende.</b> Was machen du und deine Freunde? Schreib mit <i>Wir …</i></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Beispiel: <i>Ich stehe um sechs Uhr auf. Dann dusche ich. Am Samstag kochen wir.</i><br>Nächste Stunde: Woher? Wo? Wohin?</p>""")

    b.extra("Hörtexte", f"""
{sub("33.1", "Mein Tag (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("33.2", "Verben")}
<p>{" · ".join(BANK)}</p>
{sub("33.3", "Sätze")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 33 - Mein Tag")
