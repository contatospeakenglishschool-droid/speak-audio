# Speak! Essenziell A1 - Einheit 31 "Am Bahnhof" (alles auf Deutsch, für absolute Anfänger; Block 4, Alltag) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 31", audio_json=os.path.join(HERE, "audio_de-a1-einheit-31.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [('A', 'der Koffer', 'der koffer'), ('B', 'das Gleis', 'das gleis'), ('C', 'die Uhr', 'die uhr'), ('D', 'der Bahnhof', 'der bahnhof'), ('E', 'die Fahrkarte', 'die fahrkarte'), ('F', 'der Zug', 'der zug'), ('G', 'der Fahrplan', 'der fahrplan'), ('H', 'der Fahrkartenautomat', 'der fahrkartenautomat')]
BANK = ['der Bahnhof', 'die Fahrkarte', 'der Fahrkartenautomat', 'der Fahrplan', 'das Gleis', 'der Koffer', 'die Uhr', 'der Zug']

SCRIPT = [('Erzählerin', 'Dialog eins. Am Schalter.'), ('Mitarbeiter', 'Guten Tag. Was kann ich für Sie tun?'), ('Rafael', 'Eine Fahrkarte nach Berlin, bitte.'), ('Mitarbeiter', 'Einfach oder hin und zurück?'), ('Rafael', 'Hin und zurück. Wann fährt der Zug ab?'), ('Mitarbeiter', 'Um neun Uhr dreißig, von Gleis acht.'), ('Rafael', 'Und wann kommt er an?'), ('Mitarbeiter', 'Um elf Uhr fünfzehn.'), ('Erzählerin', 'Dialog zwei. Im Zug.'), ('Katrin', 'Guten Morgen. Die Fahrkarten, bitte.'), ('Rafael', 'Hallo, Katrin!'), ('Katrin', 'Rafael! Wie schön!'), ('Rafael', 'Kommen wir pünktlich an?'), ('Katrin', 'Nein, wir haben zehn Minuten Verspätung.'), ('Rafael', 'Kein Problem. Wo muss ich aussteigen?'), ('Katrin', 'Am Hauptbahnhof. Dort kannst du in die S-Bahn umsteigen.')]
S3 = ['Eine Fahrkarte nach Berlin, bitte.', 'Hin und zurück.', 'Wann fährt der Zug ab?', 'Wann kommt er an?', 'Von Gleis acht.', 'Der Zug hat Verspätung.', 'Wo muss ich umsteigen?', 'Es ist halb zehn.']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 31", "Am Bahnhof", "Fahrkarte, Gleis, Uhrzeit · Wann fährt der Zug ab?",
                       [("DU KANNST", "eine Fahrkarte kaufen und nach Zeit und Gleis fragen"),
                        ("SPRACHE", "Der Zug fährt um … ab. · Er kommt um … an. · halb zehn"),
                        ("AUSSPRACHE", "z wie in Zug und zehn")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["mit dem Zug", "mit dem Bus", "mit dem Auto", "mit dem Fahrrad"])
    b.page(f"""{sec(1, "Einstieg: Am Bahnhof", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "31.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Wie fährst du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 31.2 (Seite 4).</li>
<li>B: <i>Ich fahre oft mit dem Bus. Ich fahre nie mit dem Auto.</i> <i>mit dem</i> als Chunk.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Bahnhof</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Schalter, im Zug</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Trennbare Verben · Uhrzeit</td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>z</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Verben, Fahrplan lesen</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Uhrzeiten · am Schalter</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>BLOCK 4: A1 IM ALLTAG</h4>Keine neue große Grammatik: trennbare Verben und Uhrzeiten kommen wieder. <i>hin und zurück, Verspätung, Wie schön!</i> als ganze Sätze lernen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael fährt wieder nach Berlin. Er kauft eine Fahrkarte. Im Zug trifft er Katrin, Lenas Schwester (Einheit 12). Der Zug hat zehn Minuten Verspätung.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4><b>halb zehn</b> ist <b>9:30</b>, nicht 10:30: die halbe Stunde <b>vor</b> zehn. Das trennbare Teil (<i>ab, an, um</i>) geht ans <b>Ende</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 31.1 Am Schalter und im Zug (langsam und natürlich) · Track 31.2 Wörter · Track 31.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael fährt nach …", ["Berlin", "Bremen"], "Berlin"), ("Er nimmt eine Fahrkarte …", ["einfach", "hin und zurück"], "hin und zurück"), ("Im Zug ist …", ["Katrin", "Lena"], "Katrin")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Wann fährt der Zug", "ab", "?"), ("Von Gleis", "acht", "."), ("Und wann kommt er", "an", "?"),
          ("Wir haben zehn Minuten", "Verspätung", "."), ("Wo muss ich", "aussteigen", "?"), ("Die", "Fahrkarten", ", bitte.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Nach Berlin", "10 Min.")}
<p>Rafael ist am Bahnhof. Wohin fährt er?</p>
{audiocard(["31.1 · SLOW", "31.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "31.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "31.1 · NATURAL")}
<div class="bank">ab · acht · an · aussteigen · Fahrkarten · Verspätung</div>
{twocol(gl, 4)}
{sub("C", "Lies die Gespräche mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Gespräch stoppen.</li>
<li>C: Mit dem Hörtext auf der letzten Seite; der Lernende liest Rafael.</li></ol>""")

    # Seite 3
    tv = "".join(f"<tr><td><b>{i}</b></td><td>{s}</td></tr>" for i, s in [("abfahren", "Der Zug <b>fährt</b> um neun <b>ab</b>."), ("ankommen", "Er <b>kommt</b> um elf <b>an</b>."), ("aussteigen", "Ich <b>steige</b> in Berlin <b>aus</b>."), ("umsteigen", "Ich <b>muss</b> in Berlin <b>umsteigen</b>.")])
    uh = "".join(f"<tr><td><b>{n}</b></td><td>{o}</td><td>{a}</td></tr>" for n, o, a in [("9:00", "neun Uhr", "neun"), ("9:15", "neun Uhr fünfzehn", "Viertel nach neun"), ("9:30", "neun Uhr dreißig", "halb zehn"), ("9:45", "neun Uhr fünfundvierzig", "Viertel vor zehn")])
    chk = [("Der Zug fährt um zehn", ["ab", "an"], "ab", "."), ("Wir kommen um eins", ["an", "um"], "an", "."), ("Ich muss in Hannover", ["umsteigen", "steige um"], "umsteigen", "."),
           ("10:30 ist halb", ["zehn", "elf"], "elf", "."), ("8:45 ist Viertel", ["nach", "vor"], "vor", "neun.")]
    cl = "".join(f'<li>{s} {ch(o, a)}{"" if c == "." else " "}{c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Trennbare Verben · Uhrzeit", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th>Verb</th><th>Satz</th></tr>{tv}</table></div>
<div><table style="margin:0"><tr><th></th><th>am Bahnhof</th><th>mit Freunden</th></tr>{uh}</table></div></div>
<div class="box" style="margin-top:2mm"><h4>REGELN</h4>Verb auf Platz <b>2</b>, <b>ab / an / aus / um</b> am <b>Ende</b>. Mit <b>muss</b> oder <b>kann</b>: das Verb bleibt zusammen am Ende.<br>Frage: <b>Wie spät ist es?</b> Antwort: <b>Es ist …</b> · <b>Wann?</b> <b>Um …</b></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib die Uhrzeit.", "3 Min.")}
<div class="two"><div class="wline">Es ist jetzt {R("halb drei.")}</div><div class="wline">Mein Bus fährt um {R("acht Uhr ab.")}</div></div>""",
    30, """<ol><li>A: Eine Uhr zeichnen oder eine echte Uhr zeigen.</li>
<li>Offiziell (Bahnhof, Radio) und privat (Freunde) vergleichen.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Der Zug abfährt um neun.</td><td><b>Der Zug fährt um neun ab.</b></td></tr>
<tr><td>Ich fahre mit Zug.</td><td><b>Ich fahre mit dem Zug.</b></td></tr>
<tr><td>Es ist neun und halb.</td><td><b>Es ist halb zehn.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["31.2", "31.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "31.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "31.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>LAUTE</h4><b>z</b> = ts: <i><b>Z</b>ug, <b>z</b>ehn, <b>z</b>urück, Plat<b>z</b></i> &nbsp;·&nbsp; <b>v</b> = f: <i><b>V</b>iertel, <b>v</b>or, <b>V</b>erspätung</i></div>""",
    36, """<ol><li><i>z</i> nie wie im Portugiesischen: <i>ts</i> wie in <i>pizza</i>.</li></ol>""")

    # Seite 5
    pl = "".join(f"<tr><td><b>{t}</b></td><td>{o}</td><td>{g}</td></tr>" for t, o, g in [("09:30", "Berlin", "8"), ("10:05", "Bremen", "14"), ("10:42", "Köln", "11"), ("11:18", "München", "7")])
    qs = [("Wann fährt der Zug nach Bremen ab? Um", "10:05"), ("Von welchem Gleis fährt der Zug nach Köln? Von Gleis", "11"), ("Wohin fährt der Zug von Gleis 7? Nach", "München")]
    ql = "".join(f'<li>{q} {A(x, "min-width:22mm")}</li>' for q, x in qs)
    od = [("der Zug / ab / wann / fährt / ?", "Wann fährt der Zug ab?"), ("ich / umsteigen / muss / ?", "Muss ich umsteigen?")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Du möchtest nach Berlin und wieder nach Hause.", ["Hin und zurück, bitte.", "Einfach, bitte."], "Hin und zurück, bitte."),
          ("Der Zug kommt nicht um 9, er kommt um 9:20.", ["Er ist pünktlich.", "Er hat Verspätung."], "Er hat Verspätung.")]
    cpl = "".join(f'<li>{a} → {ch(o, x)}</li>' for a, o, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Lies den Fahrplan und antworte.", "3 Min.")}
<table style="margin:0"><tr><th>Abfahrt</th><th>nach</th><th>Gleis</th></tr>{pl}</table>
<ol>{ql}</ol>
{sub("B", "Ordne die Wörter.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Was sagst du?", "2 Min.")}
<ol>{cpl}</ol>""",
    22, """<ol><li>A: Die Zeiten sind Beispiele. Danach alle Zeiten laut lesen.</li></ol>""")

    # Seite 6
    uz = "".join(f"<td style='width:20%;text-align:center;border:2px solid #176074;font-weight:700;font-size:13pt'>{t}</td>" for t in ["7:00", "8:15", "12:30", "17:45", "20:10"])
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Wie spät ist es? Sag es zweimal: am Bahnhof und mit Freunden.", "3 Min.")}
<table class="ck" style="margin:0"><tr>{uz}</tr></table>
{sub("B", "Am Schalter. Spiel mit der Lehrkraft. Benutze den Fahrplan (Seite 5).", "6 Min.")}
<div class="two"><div class="msg"><b>Du möchtest reisen</b><br>Du möchtest nach Köln.<br>Frag: Wann fährt der Zug ab?<br>Frag: Von welchem Gleis?</div>
<div class="msg"><b>Am Schalter</b><br>Guten Tag. Was kann ich für Sie tun?<br>Einfach oder hin und zurück?<br>Gute Reise!</div></div>
<div class="bank" style="margin-top:3mm">Eine Fahrkarte nach …, bitte. · Wann fährt …? · Von welchem Gleis? · Muss ich umsteigen? · Danke!</div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Wann stehst du auf?</li><li>Wann fängt deine Arbeit an?</li><li>Wie kommst du zur Arbeit?</li></ol>""",
    26, """<ol><li>B: Erst spielst du den Schalter, dann Rollen tauschen. Köln: <i>10:42, Gleis 11.</i></li>
<li>C: <i>Ich stehe um … auf. Meine Arbeit fängt um … an.</i> (vorsprechen)</li></ol>""")

    # Seite 7
    pc = [("Einheit 29", "Ich kann ein Formular ausfüllen."), ("Einheit 30", "Ich kann sagen, was ich brauche."),
          ("Einheit 31", "Ich kann eine Fahrkarte kaufen."), ("Einheit 31", "Ich kann nach Zeit und Gleis fragen."), ("Einheit 31", "Ich kann die Uhrzeit sagen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Meine Reise.</b> Wohin fährst du? Wann fährst du ab? Wann kommst du an? (3–4 Sätze)</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Mein Tag.</b> Schreib drei Sätze mit Uhrzeit: <i>Ich stehe um … auf.</i></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Beispiel: <i>Ich fahre nach Köln. Ich fahre um halb elf ab. Ich komme um drei Uhr an.</i><br>Nächste Stunde: Im Restaurant.</p>""")

    b.extra("Hörtexte", f"""
{sub("31.1", "Am Schalter und im Zug (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("31.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("31.3", "Sätze")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 31 - Am Bahnhof")
