# Speak! Essenziell A1 - Einheit 35 "Bist du fit für A1?" (alles auf Deutsch, für absolute Anfänger; Block 4, Alltag) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 35", audio_json=os.path.join(HERE, "audio_de-a1-einheit-35.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [('A', 'das Paket', 'das paket'), ('B', 'der Wecker', 'der wecker'), ('C', 'die Fahrkarte', 'die fahrkarte'), ('D', 'die Rechnung', 'die rechnung'), ('E', 'der Zug', 'der zug'), ('F', 'das Handy', 'das handy'), ('G', 'der Pass', 'der pass'), ('H', 'das Formular', 'das formular')]
BANK = ['die Fahrkarte', 'das Formular', 'das Handy', 'das Paket', 'der Pass', 'die Rechnung', 'der Wecker', 'der Zug']

SCRIPT = [('Erzählerin', 'Eins. Eine Ansage im Zug.'), ('Katrin', 'Liebe Fahrgäste! Der Zug nach Berlin kommt heute um zehn Uhr fünfzehn an.'), ('Erzählerin', 'Zwei. Eine Nachricht am Telefon.'), ('Lena', 'Hallo Rafael, hier ist Lena. Wir kochen am Freitag bei Jonas. Kommst du auch? Wir fangen um sieben Uhr an.'), ('Erzählerin', 'Drei. Im Café.'), ('Rafael', 'Was kostet der Salat?'), ('Aylin', 'Der Salat kostet acht Euro.'), ('Rafael', 'Gut. Und ein Wasser, bitte.'), ('Aylin', 'Sehr gern. Das macht zehn Euro fünfzig.')]
S3 = ['Wie heißt du?', 'Woher kommst du?', 'Wo wohnt ihr?', 'Habt ihr Zeit?', 'Wir kommen gern.', 'Kann ich bitte das Salz haben?', 'Entschuldigung, wo ist der Bahnhof?', 'Vielen Dank!']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 35", "Bist du fit für A1?", "Hören · Lesen · Schreiben · Sprechen",
                       [("DU KANNST", "zeigen, was du in A1 kannst"),
                        ("SPRACHE", "ich, du, wir, ihr · Fragen · Woher? Wo? Wohin?"),
                        ("AUSSPRACHE", "Fragen und höfliche Bitten")])
    sk = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ gut ☐ üben</span></td>' for w in ["Hören", "Lesen", "Schreiben", "Sprechen"])
    b.page(f"""{sec(1, "Einstieg: Bist du fit?", "6 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "4 Min.", "35.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Was ist leicht? Kreuz an und sprich.", "2 Min.")}
<table class="ck"><tr>{sk}</tr></table>""",
    30, """<ol><li>A: Track 35.2 (Seite 4).</li>
<li>B: Am Ende der Stunde noch einmal fragen.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>6 Min.</td><td>8 Wörter aus A1</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Ansage, Nachricht, Café</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>Präsens · Fragen · Woher? Wo? Wohin?</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Fragen und Bitten</td><td>4</td></tr>
<tr><td>5 Lesen und Schreiben</td><td>12 Min.</td><td>E-Mail, Formular, Antwort</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>10 Min.</td><td>sich vorstellen, fragen, bitten</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>ÜBUNGSTEST</h4>Die Aufgaben folgen den vier Teilen von <i>Start Deutsch 1</i>. Es ist <b>keine offizielle Prüfung</b>. Keine Note geben: Notiere, was der Lernende vor A2 noch üben soll.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Katrin macht eine Ansage im Zug, Lena lädt Rafael ein, Rafael bestellt bei Aylin. Jonas hat am Samstag Geburtstag.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>In der Prüfung hilft es, die Frage zuerst zu lesen und dann zu hören. Bei <i>ihr</i> nicht <i>sind</i> sagen: <b>ihr seid</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 35.1 Drei Hörtexte (langsam und natürlich) · Track 35.2 Wörter · Track 35.3 Sätze</div>""")

    # Seite 2
    q = [("1. Der Zug nach Berlin kommt um …", ["10:15", "10:50"], "10:15"), ("2. Sie kochen bei …", ["Lena", "Jonas"], "Jonas"),
         ("3. Sie fangen um … an.", ["sieben", "acht"], "sieben"), ("4. Der Salat kostet …", ["8 Euro", "18 Euro"], "8 Euro")]
    ql = "".join(f"<li>{t[3:]} {ch(o, a)}</li>" for t, o, a in q)
    rf = [("Der Zug kommt heute nicht.", "F"), ("Lena fragt: Kommst du auch?", "R"), ("Rafael trinkt Kaffee.", "F"), ("Rafael bestellt auch ein Wasser.", "R")]
    rt = "".join(f"<tr><td>{s}</td><td style='width:25mm;text-align:center'>{ch(['R', 'F'], a)}</td></tr>" for s, a in rf)
    b.page(f"""{sec(2, "Hören: Drei Situationen", "10 Min.")}
<p>Lies zuerst die Fragen. Dann hör zu.</p>
{audiocard(["35.1 · SLOW", "35.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "4 Min.", "35.1 · NATURAL")}
<ol style="line-height:1.8">{ql}</ol>
{sub("B", "Richtig (R) oder falsch (F)?", "4 Min.", "35.1 · NATURAL")}
<table style="margin:0">{rt}</table>
{sub("C", "Lies den Hörtext mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A und B: <b>natürliche</b> Version, zweimal. Wenn es zu schwer ist, die langsame Version.</li>
<li>C: Der Lernende liest Rafael.</li></ol>""")

    # Seite 3
    vt = "".join(f"<tr><td><b>{p}</b></td><td>{s}</td><td>{h}</td><td>{k}</td></tr>" for p, s, h, k in [
        ("ich", "bin", "habe", "komme"), ("du", "bist", "hast", "kommst"), ("er / sie", "ist", "hat", "kommt"),
        ("wir", "sind", "haben", "kommen"), ("ihr", "seid", "habt", "kommt"), ("sie / Sie", "sind", "haben", "kommen")])
    pt = "".join(f"<tr><td><b>{a}</b></td><td>{b_}</td><td>{c}</td></tr>" for a, b_, c in [
        ("Woher?", "aus Brasilien · vom Bahnhof", "Woher kommt ihr?"), ("Wo?", "in Hamburg · bei Lena", "Wo seid ihr?"), ("Wohin?", "nach Berlin · zum Arzt", "Wohin geht ihr?")])
    chk = [("Wir", ["seid", "sind"], "sind", "aus Brasilien."), ("Ihr", ["habt", "haben"], "habt", "Zeit."), ("Wo", ["wohnst", "wohnt"], "wohnt", "ihr?"),
           ("Ich fahre", ["nach", "zu"], "nach", "Berlin."), ("Am Freitag", ["wir kochen", "kochen wir"], "kochen wir", "."), ("Ich habe", ["kein", "nicht"], "kein", "Auto.")]
    cl = "".join(f'<li>{s} {ch(o, a)}{"" if c == "." else " "}{c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Das Wichtigste aus A1", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<table style="margin:0"><tr><th style="width:24%">Person</th><th>sein</th><th>haben</th><th>kommen</th></tr>{vt}</table>
<table style="margin:2mm 0 0"><tr><th style="width:18%">Frage</th><th>Antwort</th><th>Mit ihr</th></tr>{pt}</table>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Frag zwei Freunde. Schreib mit ihr.", "3 Min.")}
<div class="two"><div class="wline">Woher {R("kommt ihr?")}</div><div class="wline">Habt {R("ihr Zeit?")}</div></div>""",
    22, """<ol><li>B: Die Lösung erklären lassen: Wer ist die Person?</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ihr sind nett.</td><td><b>Ihr seid nett.</b></td></tr>
<tr><td>Am Freitag wir kochen.</td><td><b>Am Freitag kochen wir.</b></td></tr>
<tr><td>Ich habe nicht Auto.</td><td><b>Ich habe kein Auto.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["35.2", "35.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "35.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "35.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>MELODIE</h4>W-Frage: die Stimme geht nach unten: <i>Wo wohnt ihr? ↘</i> &nbsp;·&nbsp; Ja/Nein-Frage: nach oben: <i>Habt ihr Zeit? ↗</i></div>""",
    36, """<ol><li>Die Melodie mit der Hand zeigen.</li></ol>""")

    # Seite 5
    mail = "Hallo Rafael und Lena,<br>am Samstag habe ich Geburtstag. Wir feiern bei mir in Altona, ab 18 Uhr. Habt ihr Zeit? Bringt bitte Getränke mit!<br>Liebe Grüße, Jonas"
    lr = [("Jonas hat am Sonntag Geburtstag.", "F"), ("Die Party ist in Altona.", "R"), ("Rafael und Lena bringen Getränke mit.", "R")]
    lt = "".join(f"<tr><td>{s}</td><td style='width:25mm;text-align:center'>{ch(['R', 'F'], a)}</td></tr>" for s, a in lr)
    form = "".join(f"<tr><td style='width:35%'><b>{a}</b></td><td>{A(x, "min-width:80mm")}</td></tr>" for a, x in [("Vorname", ""), ("Familienname", ""), ("Land", ""), ("Wohnort", ""), ("Beruf", "")])
    b.page(f"""{sec(5, "Lesen und Schreiben", "12 Min.")}
{sub("A", "Lies die E-Mail. Richtig (R) oder falsch (F)?", "4 Min.")}
<div class="msg">{mail}</div>
<table style="margin:2mm 0 0">{lt}</table>
{sub("B", "Füll das Formular aus.", "3 Min.")}
<table style="margin:0">{form}</table>
{sub("C", "Antworte Jonas (circa 30 Wörter): Kommst du? Was bringst du mit? Wann kommst du?", "5 Min.")}
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    16, """<ol><li>C: Beispiel: <i>Hallo Jonas, vielen Dank! Ich komme gern. Ich bringe Saft mit. Ich komme um sieben Uhr. Bis Samstag!</i></li></ol>""")

    # Seite 6
    cards = lambda items: "".join(f'<td style="width:25%;text-align:center;border:1px solid #cbbca0"><b>{x}</b></td>' for x in items)
    b.page(f"""{sec(6, "Sprechen", "10 Min.")}
{sub("A", "Stell dich vor.", "3 Min.")}
<div class="bank">Name · Alter · Land · Wohnort · Sprachen · Beruf · Hobby</div>
{sub("B", "Frag und antworte. Nimm eine Karte.", "4 Min.")}
<table class="ck"><tr><th colspan="4">Thema: Mein Tag</th></tr><tr>{cards(["aufstehen?", "Mittag?", "Wochenende?", "Abend?"])}</tr>
<tr><th colspan="4">Thema: Essen</th></tr><tr>{cards(["Frühstück?", "Lieblingsessen?", "kochen?", "Restaurant?"])}</tr></table>
{sub("C", "Bitte um etwas. Die Lehrkraft antwortet.", "3 Min.")}
<table class="ck"><tr>{cards(["das Salz", "die Rechnung", "ein Stift", "das Fenster"])}</tr></table>
<div class="bank" style="margin-top:3mm">Kann ich bitte … haben? · Machen Sie bitte … auf. · Danke schön!</div>""",
    22, """<ol><li>B: Der Lernende fragt auch die Lehrkraft: <i>Wann stehst du auf?</i> Dann mit <i>ihr</i>: Du spielst zwei Freunde.</li></ol>""")

    # Seite 7
    pc = [("Hören", "Ich verstehe Ansagen und Nachrichten."), ("Lesen", "Ich verstehe eine kurze E-Mail."), ("Schreiben", "Ich kann ein Formular ausfüllen und antworten."),
          ("Sprechen", "Ich kann mich vorstellen, fragen und bitten."), ("wir · ihr", "Ich kann mit wir und ihr sprechen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:22mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Ich stelle mich vor.</b> Schreib 5–6 Sätze.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Meine Freunde und ich.</b> Was macht ihr zusammen? Schreib mit <i>wir</i>.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Beispiel: <i>Am Samstag kochen wir. Wir hören Musik.</i><br>Nächste Stunde: Wiederholung 4.</p>""")

    b.extra("Hörtexte", f"""
{sub("35.1", "Drei Situationen (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("35.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("35.3", "Sätze")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 35 - Bist du fit für A1")
