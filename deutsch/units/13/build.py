# Speak! Essenziell A1 - Einheit 13 "Was hast du gemacht?" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L11) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 13", audio_json=os.path.join(HERE, "audio_de-a1-einheit-13.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order, photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "kochen", "kochen"), ("B", "schlafen", "schlafen"), ("C", "arbeiten", "arbeiten"), ("D", "telefonieren", "telefonieren"),
          ("E", "einkaufen", "einkaufen"), ("F", "lesen", "lesen"), ("G", "frühstücken", "frühstücken"), ("H", "lernen", "lernen")]
BANK = ["arbeiten", "einkaufen", "frühstücken", "kochen", "lernen", "lesen", "schlafen", "telefonieren"]

SCRIPT = [("Erzählerin", "Dialog eins. Am Montag im Büro."), ("Lena", "Rafael, was hast du am Sonntag gemacht?"),
          ("Rafael", "Ich habe lange geschlafen. Dann habe ich gefrühstückt. Und du?"), ("Lena", "Ich habe ein Buch gelesen."),
          ("Erzählerin", "Dialog zwei. Im Café."), ("Aylin", "Hast du am Sonntag gekocht?"), ("Rafael", "Nein, ich habe nicht gekocht. Ich habe eingekauft."),
          ("Aylin", "Am Sonntag?"), ("Rafael", "Ja, am Bahnhof. Und ich habe mit Mama telefoniert."),
          ("Erzählerin", "Dialog drei. Am Abend."), ("Jonas", "Hallo, Rafael! Was hast du heute gemacht?"),
          ("Rafael", "Ich habe von neun bis fünf gearbeitet. Dann habe ich Deutsch gelernt."), ("Jonas", "Hast du jetzt Zeit?"),
          ("Rafael", "Ja, ab sieben Uhr habe ich Zeit."), ("Jonas", "Super! Ich habe eine Pizza gekauft.")]
S132 = ["arbeiten – gearbeitet", "einkaufen – eingekauft", "frühstücken – gefrühstückt", "kochen – gekocht", "lernen – gelernt", "lesen – gelesen", "schlafen – geschlafen", "telefonieren – telefoniert"]
S133 = ["Was hast du gemacht?", "Ich habe gearbeitet.", "Ich habe ein Buch gelesen.", "Hast du gekocht?", "Ich habe nicht gekocht.", "Ich habe von neun bis fünf gearbeitet.", "Ab sieben Uhr habe ich Zeit."]
DAY = [("9.00 – 10.00", "frühstücken"), ("10.00 – 12.00", "Deutsch lernen"), ("12.00 – 13.00", "kochen"), ("14.00 – 15.00", "einkaufen"), ("15.00 – 17.00", "ein Buch lesen"), ("ab 18.00", "mit Lena telefonieren")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 13", "Was hast du gemacht?", "Mein Tag · Perfekt mit haben · von … bis, ab",
                       [("DU KANNST", "sagen, was du gestern gemacht hast, und danach fragen"),
                        ("SPRACHE", "ich habe … gearbeitet · gelesen · eingekauft · telefoniert · von neun bis fünf · ab sieben Uhr"),
                        ("AUSSPRACHE", "ge- ohne Akzent: geKOCHT · EINgekauft · telefoNIERT")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["kochen", "lesen", "lernen", "einkaufen"])
    b.page(f"""{sec(1, "Einstieg: Mein Tag", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "13.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 13.2 (Seite 4). Auf dem Track kommt nach jedem Verb schon die Perfektform: nur hören und nachsprechen. Wiederholung zuerst: <i>Wie fährst du zur Arbeit? Wo steigst du aus?</i></li>
<li>B: Kurz sprechen: <i>Kochen? Oft. Lesen? Nie.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Aktivitäten mit Fotos</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Büro, Café, Abend: drei kurze Dialoge</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Perfekt mit <i>haben</i> · <i>von … bis, ab</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Partizipien und Sätze · Akzent</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Partizipien, ordnen, von/bis/ab</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Der Samstag von Jonas und mein Tag</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu ist eine Idee: <b>haben</b> auf Position 2, das <b>Partizip</b> am Ende. Die Partizipien als Wörter lernen (8 Stück), keine Liste von Regeln. Nur Verben mit <i>haben</i>; <i>sein</i> kommt in Einheit 14.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Am Montag erzählt Rafael von seinem Sonntag: lange schlafen, frühstücken, einkaufen, mit Mama telefonieren. Lena hat gelesen. Am Abend hat Rafael ab sieben Uhr Zeit und Jonas hat eine Pizza gekauft.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Eu li“ ist ein Wort, auf Deutsch sind es zwei: <b>ich habe gelesen</b>. Und <i>ich habe</i> heißt hier nicht „tenho feito“: <i>Ich habe gestern gearbeitet</i> = „trabalhei ontem“. Das Partizip steht am Ende.</div>
<div class="box"><h4>AUDIO</h4>Track 13.1 Drei Dialoge (langsam und natürlich) · Track 13.2 Aktivitäten · Track 13.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael hat lange …", ["gearbeitet", "geschlafen"], "geschlafen"), ("Lena hat … gelesen.", ["ein Buch", "eine E-Mail"], "ein Buch"), ("Jonas hat … gekauft.", ["einen Salat", "eine Pizza"], "eine Pizza")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Was hast du am Sonntag", "gemacht", "?"), ("Dann habe ich", "gefrühstückt", "."), ("Nein, ich", "habe", " nicht gekocht."),
          ("Ich habe mit Mama", "telefoniert", "."), ("Ich habe von neun", "bis", " fünf gearbeitet."), ("", "Ab", " sieben Uhr habe ich Zeit.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Was hast du gemacht?", "10 Min.")}
<p>Am Montag fragen alle: Was hast du gemacht?</p>
{audiocard(["13.1 · SLOW", "13.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "13.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "13.1 · NATURAL")}
<div class="bank">Ab · bis · gefrühstückt · gemacht · habe · telefoniert</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Der Lernende ist Rafael. Viele Geschäfte sind am Sonntag zu, aber im Bahnhof kann man einkaufen: darum fragt Aylin.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("ich", "habe", "gearbeitet"), ("du", "hast", "gelesen"), ("er / sie", "hat", "eingekauft"), ("Sie / wir", "haben", "telefoniert")]
    tv = "".join(f"<tr><td>{p}</td><td><b>{h}</b></td><td>… {g}</td></tr>" for p, h, g in vb)
    chk = [("Ich", ["habe gelesen ein Buch", "habe ein Buch gelesen"], "habe ein Buch gelesen", "."), ("Ich habe Pasta", ["gekocht", "gekochen"], "gekocht", "."),
           ("Er hat", ["einkauft", "eingekauft"], "eingekauft", "."), ("Wir haben", ["telefoniert", "getelefoniert"], "telefoniert", "."), ("Ich habe", ["geschlaft", "geschlafen"], "geschlafen", ".")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Perfekt mit haben", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>haben</th><th>Partizip</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th></th><th>haben</th><th></th><th>Ende</th></tr>
<tr><td>Ich</td><td><b>habe</b></td><td>lange</td><td><b>geschlafen</b>.</td></tr><tr><td>Was</td><td><b>hast</b></td><td>du</td><td><b>gemacht</b>?</td></tr></table></div>
<div class="box" style="margin:0"><h4>REGELN</h4>Gestern = <b>haben</b> + Partizip am <b>Ende</b>.<br><br><b>ge … t</b>: gemacht, gekocht, gelernt, gearbeitet<br><b>ge … en</b>: gelesen, geschlafen<br><b>ein·ge … t</b>: eingekauft<br><b>-iert</b> (ohne ge): telefoniert<br><br><b>von</b> neun <b>bis</b> fünf · <b>ab</b> sieben Uhr (= um sieben und später)</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Gestern habe ich {R("… gearbeitet / gelernt")}</div><div class="wline">Ich habe von {R("… bis …")}</div></div>""",
    32, """<ol><li>A: <i>haben</i> und Partizip mit zwei Händen zeigen: die Klammer. <i>frühstücken → gefrühstückt</i> (ge … t).</li>
<li>B: Satz 1 ist der wichtigste.</li>
<li>C: Die Lehrkraft fragt nach: <i>Und was hast du dann gemacht?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich habe gelesen ein Buch.</td><td><b>Ich habe ein Buch gelesen.</b></td></tr>
<tr><td>Ich habe einkauft.</td><td><b>Ich habe eingekauft.</b></td></tr>
<tr><td>Ich habe getelefoniert.</td><td><b>Ich habe telefoniert.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["13.2", "13.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "13.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S132)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "13.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S133)}</div>
<div class="box"><h4>LAUTE</h4><b>ge-</b> ist kurz und leise: <i>ge<b>kocht</b>, ge<b>le</b>sen</i> &nbsp;·&nbsp; bei trennbaren Verben Akzent vorn: <i><b>ein</b>gekauft</i> &nbsp;·&nbsp; bei <i>-ieren</i> Akzent hinten: <i>telefo<b>niert</b></i></div>""",
    36, """<ol><li>Fehler 1: Wortkarten legen und das Partizip ans Ende schieben.</li>
<li>4A/4B: beim Akzent mit dem Finger auf den Tisch klopfen.</li></ol>""")

    # Seite 5
    gw = ["gearbeitet", "gekocht", "gelesen", "gelernt", "eingekauft", "telefoniert"]
    gs = [("Ich habe im Büro", " (arbeiten)."), ("Hast du Pasta", " (kochen)?"), ("Lena hat ein Buch", " (lesen)."), ("Wir haben Deutsch", " (lernen)."), ("Er hat am Samstag", " (einkaufen)."), ("Ich habe mit Jonas", " (telefonieren).")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:22mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("habe / ich / gearbeitet / gestern", "Ich habe gestern gearbeitet."), ("du / hast / gemacht / was / ?", "Was hast du gemacht?"), ("Buch / ich / ein / gelesen / habe", "Ich habe ein Buch gelesen.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Ich arbeite", "von", " neun Uhr bis fünf Uhr."), ("Der Kurs ist von zwei", "bis", " vier."), ("", "Ab", " acht Uhr habe ich Zeit. Vorher nicht.")]
    cpl = "".join(f'<li>{a} {A(x, "min-width:16mm")}{c}</li>' for a, x, c in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Schreib das Partizip.", "3 Min.")}
<ol>{"".join(gl5)}</ol>
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "von, bis oder ab?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Die Liste auf Seite 3 darf offen sein.</li>
<li>B: Zu Satz 1 auch richtig: <i>Gestern habe ich gearbeitet.</i></li></ol>""")

    # Seite 6
    dr = "".join(f"<tr><td style='width:34mm'>{t}</td><td>{a}</td></tr>" for t, a in DAY)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Jonas und sein Samstag. Lies den Kalender.", "2 Min.")}
<table style="margin:0"><tr><th colspan="2">Samstag</th></tr>{dr}</table>
{sub("B", "Du bist Jonas. Antworte der Lehrkraft.", "6 Min.")}
<div class="two"><div class="msg"><b>A:</b> Was hast du am Samstag gemacht?<br><b>B:</b> Ich habe gefrühstückt.<br><b>A:</b> Und dann?<br><b>B:</b> Dann habe ich Deutsch gelernt.</div>
<div class="msg"><b>A:</b> Wann hast du gekocht?<br><b>B:</b> Von zwölf bis eins.<br><b>A:</b> Hast du gearbeitet?<br><b>B:</b> Nein, ich habe nicht gearbeitet.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Was hast du gestern gemacht?</li><li>Hast du gestern gekocht?</li><li>Was hast du am Wochenende gelesen?</li><li>Ab wann hast du heute Zeit?</li></ol>""",
    30, """<ol><li>B: Die Lehrkraft fragt zuerst, dann tauschen.<br><span class="red">Beispiel: Ich habe gefrühstückt, Deutsch gelernt, gekocht, eingekauft, ein Buch gelesen und mit Lena telefoniert.</span></li>
<li>C: <i>Nichts!</i> ist auch eine Antwort (<i>Ich habe nichts gelesen</i>).</li></ol>""")

    # Seite 7
    pc = [("Einheit 11", "Ich kann im Café bestellen (Ich möchte …)."), ("Einheit 12", "Ich kann sagen, wie ich fahre."),
          ("Einheit 13", "Ich kann sagen, was ich gemacht habe."), ("Einheit 13", "Ich kann fragen: Was hast du gemacht?"), ("Einheit 13", "Ich kann Zeiten sagen (von … bis, ab).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Was hast du gestern gemacht?</b> Schreib 4 Sätze.</p>
<div class="msg">Ich habe gefrühstückt. · Ich habe von … bis … gearbeitet. · Dann habe ich …</div>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Nachricht an Lena.</b> Frag: Was hast du am Samstag gemacht? Und erzähl von deinem Samstag.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Der Lernende liest seine Sätze vor. In Einheit 14 kommt das Perfekt mit <i>sein</i> (<i>Ich bin nach Berlin gefahren</i>).</p>""")

    b.extra("Hörtexte", f"""
{sub("13.1", "Was hast du gemacht? (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("13.2", "Aktivitäten")}
<p>{" · ".join(S132)}</p>
{sub("13.3", "Sätze")}
<p>{" · ".join(S133)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 13 - Was hast du gemacht")
