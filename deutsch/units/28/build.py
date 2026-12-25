# Speak! Essenziell A1 - Einheit 28 "Am Telefon" (alles auf Deutsch, für absolute Anfänger; Block 4, Alltag) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 28", audio_json=os.path.join(HERE, "audio_de-a1-einheit-28.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [('A', 'die Telefonzelle', 'die telefonzelle'), ('B', 'das Ladekabel', 'das ladekabel'), ('C', 'der Kalender', 'der kalender'), ('D', 'das Handy', 'das handy'), ('E', 'der Kopfhörer', 'der kopfhörer'), ('F', 'der Zettel', 'der zettel'), ('G', 'das Telefon', 'das telefon'), ('H', 'der Laptop', 'der laptop')]
BANK = ['das Handy', 'der Kalender', 'der Kopfhörer', 'das Ladekabel', 'der Laptop', 'das Telefon', 'die Telefonzelle', 'der Zettel']

SCRIPT = [('Erzählerin', 'Dialog eins. In der Firma.'), ('Frau Krüger', 'Guten Tag, Krüger.'), ('Rafael', 'Guten Tag, hier ist Rafael Costa. Kann ich bitte Lena sprechen?'), ('Frau Krüger', 'Tut mir leid, Lena ist nicht da. Möchten Sie eine Nachricht hinterlassen?'), ('Rafael', 'Nein, danke. Ich rufe später wieder an.'), ('Erzählerin', 'Dialog zwei. Die Mailbox.'), ('Jonas', 'Hallo, hier ist Jonas. Ich bin nicht da. Bitte sprich nach dem Ton.'), ('Rafael', 'Hallo Jonas, hier ist Rafael. Wir treffen uns um sieben Uhr, nicht um sechs. Ruf mich bitte zurück!'), ('Erzählerin', 'Dialog drei. Am Telefon.'), ('Lena', 'Hallo Rafael, hier ist Lena.'), ('Rafael', 'Hallo Lena! Kannst du am Freitag ins Kino gehen?'), ('Lena', 'Am Freitag kann ich nicht. Geht es am Samstag?'), ('Rafael', 'Ja, Samstag ist gut. Tschüs!')]
S282 = BANK
S283 = ['Hier ist Rafael.', 'Kann ich bitte Lena sprechen?', 'Tut mir leid, sie ist nicht da.', 'Ich rufe später wieder an.', 'Ruf mich bitte zurück!', 'Wie ist deine Telefonnummer?', 'Null vier null, drei acht, sieben zwei.', 'Auf Wiederhören!']
NUMMERN = [("Lena", "040 – 38 72"), ("Jonas", "0176 – 55 19"), ("Zahnarzt", "040 – 61 03"), ("Café Aylin", "040 – 24 90")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 28", "Am Telefon", "Anrufen · Nachricht auf der Mailbox · Kannst du am Freitag?",
                       [("DU KANNST", "am Telefon nach einer Person fragen und eine Nachricht sagen"),
                        ("SPRACHE", "Hier ist … · Kann ich … sprechen? · Ich rufe wieder an."),
                        ("AUSSPRACHE", "ch wie in ich und in acht · Telefonnummern")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["telefonieren", "Nachrichten schreiben", "E-Mails schreiben", "Videoanrufe"])
    b.page(f"""{sec(1, "Einstieg: Telefon und Handy", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "28.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Wie oft? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 28.2 (Seite 4).</li>
<li>B: <i>Ich telefoniere oft. Ich schreibe nie E-Mails.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Telefon</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Firma, Mailbox, Verabredung</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Fragen · <i>können, möchten</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · ch</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Gespräch ordnen, Sätze, Reaktionen</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Nummern · Rollenspiele am Telefon</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>BLOCK 4: A1 IM ALLTAG</h4>Keine neue große Grammatik: Fragen, <i>können, möchten</i> und trennbare Verben kommen wieder. <i>hinterlassen, nach dem Ton, Tut mir leid</i> als ganze Sätze lernen oder nur verstehen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael ruft in der Firma an und möchte Lena sprechen. Er spricht auf Jonas' Mailbox. Dann ruft Lena zurück: Am Samstag gehen sie ins Kino.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Am Telefon sagt man <b>Hier ist Rafael</b> (nicht <i>Aqui quem fala</i> Wort für Wort). Viele melden sich nur mit dem Nachnamen: <i>Krüger.</i> Zum Schluss: <b>Auf Wiederhören</b> (formell), <b>Tschüs</b> (informell).</div>
<div class="box"><h4>AUDIO</h4>Track 28.1 Drei Telefongespräche (langsam und natürlich) · Track 28.2 Telefon und Handy · Track 28.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael möchte … sprechen.", ["Lena", "Jonas"], "Lena"), ("Die Mailbox ist von …", ["Lena", "Jonas"], "Jonas"), ("Rafael und Lena gehen am … ins Kino.", ["Freitag", "Samstag"], "Samstag")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Guten Tag, hier", "ist", " Rafael Costa."), ("Kann ich bitte Lena", "sprechen", "?"), ("Ich rufe später wieder", "an", "."),
          ("Wir treffen uns um", "sieben", " Uhr."), ("Ruf mich bitte", "zurück", "!"), ("Am Freitag", "kann", " ich nicht.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Am Telefon", "10 Min.")}
<p>Rafael telefoniert. Wen ruft er an?</p>
{audiocard(["28.1 · SLOW", "28.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "28.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "28.1 · NATURAL")}
<div class="bank">an · ist · kann · sieben · sprechen · zurück</div>
{twocol(gl, 4)}
{sub("C", "Lies die Gespräche mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Gespräch stoppen.</li>
<li>C: Rücken an Rücken sitzen (online: Kamera aus), wie am Telefon.</li></ol>""")

    # Seite 3 (explanation first)
    fr = [("W-Frage", "Wann", "hast", "du Zeit?"), ("W-Frage", "Wie", "ist", "deine Nummer?"), ("Ja / Nein", "", "Kannst", "du am Freitag?"), ("Ja / Nein", "", "Möchten", "Sie eine Nachricht hinterlassen?")]
    tf = "".join(f"<tr><td>{t}</td><td>{w}</td><td><b>{v}</b></td><td>{r}</td></tr>" for t, w, v, r in fr)
    md = "".join(f"<tr><td>{p}</td><td><b>{k}</b></td><td><b>{m}</b></td></tr>" for p, k, m in [("ich", "kann", "möchte"), ("du", "kannst", "möchtest"), ("er / sie", "kann", "möchte"), ("Sie", "können", "möchten")])
    chk = [("", ["Kann", "Kannst"], "Kannst", "du am Samstag?"), ("", ["Kann", "Können"], "Kann", "ich Lena sprechen?"), ("Wie", ["ist", "bist"], "ist", "deine Telefonnummer?"),
           ("Ich rufe dich", ["an", "zurück an"], "an", "."), ("Ich kann", ["heute nicht kommen", "kommen heute nicht"], "heute nicht kommen", ".")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Fragen · können · möchten", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<table style="margin:0"><tr><th>Frage</th><th>Platz 1</th><th>Verb</th><th></th></tr>{tf}</table>
<div class="two" style="margin-top:2mm"><div><table style="margin:0"><tr><th></th><th>können</th><th>möchten</th></tr>{md}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>W-Frage</b>: Verb auf Platz <b>2</b>.<br><b>Ja / Nein</b>: Verb auf Platz <b>1</b>.<br><b>kann, möchte</b> + Verb am <b>Ende</b>.<br><br>anrufen: <i>Ich rufe dich <b>an</b>.</i></div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib zwei Fragen für die Lehrkraft.", "3 Min.")}
<div class="two"><div class="wline">Wann {R("hast du Zeit?")}</div><div class="wline">Kannst du {R("am Montag kommen?")}</div></div>""",
    30, """<ol><li>A: Laut lesen und auf das Verb zeigen.</li>
<li>C: Die Fragen direkt beantworten.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Kann ich sprechen mit Lena?</td><td><b>Kann ich Lena sprechen?</b></td></tr>
<tr><td>Ich rufe an dich.</td><td><b>Ich rufe dich an.</b></td></tr>
<tr><td>Geht am Samstag?</td><td><b>Geht es am Samstag?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["28.2", "28.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "28.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S282)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "28.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S283)}</div>
<div class="box"><h4>LAUTE</h4><b>ch</b> weich: <i>i<b>ch</b>, spre<b>ch</b>en, ni<b>ch</b>t</i> &nbsp;·&nbsp; <b>ch</b> hart: <i>a<b>ch</b>t, Na<b>ch</b>richt, na<b>ch</b></i></div>""",
    36, """<ol><li>Nummern langsam in Gruppen sagen. Am Telefon sagt man oft <i>zwo</i> statt <i>zwei</i> (nur verstehen).</li></ol>""")

    # Seite 5
    od1 = [("Nein, sie ist nicht da.", "3"), ("Guten Tag, Krüger.", "1"), ("Auf Wiederhören!", "5"), ("Guten Tag. Kann ich Frau Lima sprechen?", "2"), ("Gut, ich rufe später an.", "4")]
    o1 = "".join(f'<tr><td style="width:14mm;text-align:center">{A(n, "min-width:8mm")}</td><td>{s}</td></tr>' for s, n in od1)
    od = [("du / am Freitag / kannst / ?", "Kannst du am Freitag?"), ("ist / wie / deine Nummer / ?", "Wie ist deine Nummer?"), ("rufe / ich / später / an", "Ich rufe später an.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Jemand möchte Jonas sprechen. Jonas ist nicht da.", ["Tut mir leid, er ist nicht da.", "Ja, ich bin da."], "Tut mir leid, er ist nicht da."), ("Du verstehst die Nummer nicht.", ["Noch einmal, bitte.", "Bis dann!"], "Noch einmal, bitte."),
          ("Das Gespräch mit dem Zahnarzt ist zu Ende.", ["Tschüs, du!", "Auf Wiederhören!"], "Auf Wiederhören!")]
    cpl = "".join(f'<li>{a} → {ch(o, x)}</li>' for a, o, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ordne das Gespräch. Schreib 1–5.", "3 Min.")}
<table style="margin:0">{o1}</table>
{sub("B", "Ordne die Wörter.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Was sagst du?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Danach das Gespräch zu zweit laut lesen.</li>
<li>B: Fragen: <i>Wo steht das Verb?</i></li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:34%'><b>{u}</b></td><td>{w}</td></tr>" for u, w in NUMMERN)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Frag und antworte: Wie ist die Nummer von …? Dann sag deine Nummer (oder eine Fantasienummer).", "3 Min.")}
<table style="margin:0"><tr><th>Name</th><th>Telefon</th></tr>{pr}</table>
{sub("B", "Ruf an. Spiel mit der Lehrkraft.", "6 Min.")}
<div class="two"><div class="msg"><b>Anruf 1: beim Zahnarzt</b><br>Du heißt Costa.<br>Du hast am Montag um 9 Uhr einen Termin.<br>Du kannst nicht.<br>Frag: Geht es am Mittwoch?</div>
<div class="msg"><b>Anruf 2: die Mailbox</b><br>Ruf eine Freundin an.<br>Sie ist nicht da.<br>Sag: deinen Namen, Tag und Uhrzeit, „Ruf mich bitte zurück!“</div></div>
<div class="bank" style="margin-top:3mm">Hier ist … · Ich habe einen Termin. · Ich kann nicht. · Geht es am …? · Auf Wiederhören!</div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Telefonierst du gern?</li><li>Wen rufst du oft an?</li><li>Was machst du mit dem Handy?</li></ol>""",
    26, """<ol><li>B, Anruf 1: Du spielst die Praxis: <i>Zahnarztpraxis, guten Tag.</i> Mittwoch geht um 11 Uhr.</li>
<li>B, Anruf 2: Du spielst die Mailbox: <i>Ich bin nicht da. Bitte sprich nach dem Ton. Piep!</i></li></ol>""")

    # Seite 7
    pc = [("Einheit 25", "Ich kann das Wetter beschreiben."), ("Einheit 26", "Ich kann gratulieren."),
          ("Einheit 28", "Ich kann am Telefon nach einer Person fragen."), ("Einheit 28", "Ich kann eine Nachricht auf die Mailbox sprechen."), ("Einheit 28", "Ich kann eine Telefonnummer sagen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Eine Nachricht.</b> Du kommst heute nicht zum Kaffee. Schreib Lena eine Nachricht (3–4 Sätze).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Drei Fragen.</b> Schreib drei Fragen für einen Anruf.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Beispiel: <i>Hallo Lena, ich kann heute nicht kommen. Geht es morgen? Liebe Grüße, …</i><br>Nächste Stunde: Formulare und Schilder.</p>""")

    b.extra("Hörtexte", f"""
{sub("28.1", "Am Telefon (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("28.2", "Telefon und Handy")}
<p>{" · ".join(S282)}</p>
{sub("28.3", "Sätze")}
<p>{" · ".join(S283)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 28 - Am Telefon")
