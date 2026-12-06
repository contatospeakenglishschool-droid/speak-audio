# Speak! Essenziell A1 - Wiederholung 1 (Einheiten 01-08), alles auf Deutsch - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · WIEDERHOLUNG 1", audio_json=os.path.join(HERE, "audio_de-a1-wiederholung-1.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Foto-Memory: one photo per unit, photos in unit order (exception to the warm-up shuffle rule); bank alphabetical
PHOTOS = [("A", "Hallo!", "Einheit 01"), ("B", "Deutschland", "Einheit 02"), ("C", "die Köchin", "Einheit 03"), ("D", "die Oma", "Einheit 04"),
          ("E", "die Lampe", "Einheit 05"), ("F", "der Schlüssel", "Einheit 06"), ("G", "der Drucker", "Einheit 07"), ("H", "Rad fahren", "Einheit 08")]
BANK = ["Deutschland", "der Drucker", "Hallo!", "die Köchin", "die Lampe", "die Oma", "Rad fahren", "der Schlüssel"]

SCRIPT = [("Erzählerin", "Lena schreibt für die Firmenzeitung: Neue Kollegen bei Nordlicht. Heute: Rafael."),
          ("Lena", "Hallo, Rafael! Wie geht’s?"), ("Rafael", "Gut, danke. Und dir?"), ("Lena", "Super. Also: Wie heißt du und woher kommst du?"),
          ("Rafael", "Ich heiße Rafael Costa. Ich komme aus Brasilien, aus Curitiba."), ("Lena", "Wo wohnst du?"), ("Rafael", "Ich wohne in Hamburg, in Altona."),
          ("Lena", "Und was bist du von Beruf?"), ("Rafael", "Ich bin Informatiker. Ich arbeite hier bei Nordlicht."), ("Lena", "Wie alt bist du?"),
          ("Rafael", "Ich bin neunundzwanzig. Ich bin ledig."), ("Lena", "Hast du Geschwister?"),
          ("Rafael", "Ja, eine Schwester. Sie heißt Bia. Meine Eltern wohnen in Curitiba."), ("Lena", "Wie ist deine Wohnung?"),
          ("Rafael", "Klein, aber schön. Ich habe ein Sofa, ein Bett und eine Lampe vom Flohmarkt. Ich brauche noch einen Tisch."),
          ("Lena", "Und was machst du gern in der Freizeit?"), ("Rafael", "Ich lese gern und ich fahre gern Rad. Und ich kann gut Fußball spielen!"),
          ("Lena", "Sprichst du kein Englisch?"), ("Rafael", "Doch! Ich spreche Portugiesisch, Englisch und ein bisschen Deutsch."), ("Lena", "Danke, Rafael!")]
DIKTAT = [("Rafael ist", "29", "."), ("Die Lampe kostet", "15", " Euro."), ("Bia ist", "24", "."), ("Das Sofa kostet", "90", " Euro."),
          ("Mein Name ist", "Krüger", "."), ("Ich wohne in", "Altona", "."), ("Max ist", "41", "."), ("Der Tisch kostet", "36", " Euro.")]
DIALOGE = [("Erzählerin", "Dialog eins. Auf dem Flohmarkt."), ("Rafael", "Entschuldigung, was kostet der Stuhl?"), ("Verkäufer", "Er kostet zwölf Euro."),
           ("Rafael", "Und die Uhr?"), ("Verkäufer", "Sie kostet acht Euro. Sie ist alt, aber schön."), ("Rafael", "Gut, ich nehme die Uhr."),
           ("Erzählerin", "Dialog zwei. Am Empfang."), ("Frau Krüger", "Guten Morgen, Herr Costa! Wie geht es Ihnen?"), ("Rafael", "Gut, danke. Und Ihnen?"),
           ("Frau Krüger", "Auch gut. Was brauchen Sie?"), ("Rafael", "Ich brauche einen Kalender und einen Kuli."),
           ("Frau Krüger", "Hier, bitte. Brauchen Sie auch eine Maus?"), ("Rafael", "Nein, danke. Ich habe eine Maus.")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1: Foto-Memory
    cover = cover_html(T, "NIVEAU A1 · WIEDERHOLUNG 1", "Wiederholung 1", "Einheiten 01–08 · ich und die anderen · Dinge · Freizeit",
                       [("DU KANNST", "prüfen, was du in Einheit 01–08 gelernt hast, und entscheiden, was du noch üben willst"),
                        ("SPRACHE", "sein · haben · mein / meine · der / die / das · ein / kein · Akkusativ · gern · können"),
                        ("AUSSPRACHE", "Zahlen und Buchstabieren · am Empfang und auf dem Flohmarkt")])
    b.page(f"""{sec(1, "Einstieg: Foto-Memory", "5 Min.")}
{sub("A", "Ein Foto für jede Einheit. Schreib das Wort. Dann sag einen Satz mit dem Wort.", "5 Min.")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Beispiel:</b> die Lampe → <i>Die Lampe ist schön. Sie kostet 15 Euro.</i></p>""",
    22, """<p>Die Fotos A–H kommen aus den Einheiten 01–08, in dieser Reihenfolge (darum hier nicht gemischt). Jeden richtigen Satz akzeptieren: <i>Hallo! Wie geht’s? · Ich komme aus Brasilien, nicht aus Deutschland. · Aylin ist Köchin. · Meine Oma heißt … · Ich habe keinen Drucker. · Ich fahre gern Rad.</i> Auf Artikel und Verbposition achten.</p>""", cover=cover)

    b.extra("Überblick über die Wiederholung · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Einheiten</th><th>Seite</th></tr>
<tr><td>1 Einstieg: Foto-Memory</td><td>5 Min.</td><td>01–08</td><td>1</td></tr>
<tr><td>2 Hören: das Interview mit Rafael</td><td>10 Min.</td><td>01–08</td><td>2</td></tr>
<tr><td>3 Grammatik: sein, heißen, haben, du / Sie, mein, -in</td><td>9 Min.</td><td>01–04</td><td>3</td></tr>
<tr><td>4 Grammatik: der / die / das, ein / kein, Akkusativ, gern, können, doch</td><td>10 Min.</td><td>05–08</td><td>4</td></tr>
<tr><td>5 Wortschatz</td><td>8 Min.</td><td>02–08</td><td>5</td></tr>
<tr><td>6 Aussprache und Alltagsdeutsch</td><td>8 Min.</td><td>02–07</td><td>6</td></tr>
<tr><td>7 Reflexion und Hausaufgaben</td><td>5 Min.</td><td>01–08</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Das ist eine Wiederholung: Nicht alles neu erklären. Die kleinen Kästen „Kurz erinnert“ zeigen die Regel noch einmal; dann arbeitet der Lernende allein und du korrigierst die Fehler, die oft kommen.</div>
<div class="box sand"><h4>DIE GESCHICHTE BIS JETZT</h4>Lena schreibt für die Firmenzeitung von Nordlicht und macht ein Interview mit Rafael: Name, Herkunft und Wohnort (Einheit 01–02), Beruf (03), Familie und Alter (04), die Wohnung und der Flohmarkt (05–06), das Büro (07) und die Freizeit (08).</div>
<div class="box"><h4>DIE 5 FEHLER ZUM KONTROLLIEREN</h4>1. <i>Bin Rafael</i> → <b>Ich bin Rafael</b>. 2. <i>Ich habe 29 Jahre</i> → <b>Ich bin 29</b>. 3. <i>mein Mutter</i> → <b>meine Mutter</b>. 4. <i>Ich brauche ein Tisch</i> → <b>einen Tisch</b>. 5. <i>Ich kann schwimmen gut</i> → <b>Ich kann gut schwimmen</b>.</div>
<div class="box"><h4>AUDIO</h4>Track W1.1 Interview (langsam und natürlich) · Track W1.2 Diktat: Zahlen und Namen · Track W1.3 Zwei Dialoge</div>""")

    # Seite 2: Hören
    topics = [("Name und Herkunft", True), ("Wohnort", True), ("Beruf", True), ("das Wetter in Hamburg", False), ("Familie", True), ("die Wohnung", True), ("Freizeit und Sprachen", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Rafael kommt aus Curitiba.", "R"), ("Rafael wohnt in Berlin.", "F: in Hamburg, in Altona."), ("Rafael ist Informatiker.", "R"),
          ("Rafael ist verheiratet.", "F: Er ist ledig."), ("Rafael hat einen Bruder.", "F: eine Schwester, Bia."), ("Rafael braucht noch einen Tisch.", "R"),
          ("Rafael kann nicht Fußball spielen.", "F: Er kann gut Fußball spielen."), ("Rafael spricht Englisch.", "R")]
    tfl = "".join(f"<li>{s} <b>R / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Hören: das Interview", "10 Min.")}
<p>Lena schreibt für die Firmenzeitung: „Neue Kollegen bei Nordlicht“. Heute macht sie ein Interview mit Rafael.</p>
{audiocard(["W1.1 · SLOW", "W1.1 · NATURAL"])}
{sub("A", "Hör zu. Worüber sprechen sie? Kreuz sechs Themen an. Ein Thema ist zu viel.", "3 Min.", "W1.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Hör noch einmal zu. Richtig (R) oder falsch (F)? Korrigiere die falschen Sätze.", "5 Min.", "W1.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Finde im Interview ein Beispiel für …", "2 Min.")}
<table style="table-layout:fixed"><tr><td>mein / meine</td><td>{R("Meine Eltern wohnen in Curitiba.")}</td></tr><tr><td>Akkusativ: einen</td><td>{R("Ich brauche noch einen Tisch.")}</td></tr>
<tr><td>gern</td><td>{R("Ich lese gern. Ich fahre gern Rad.")}</td></tr><tr><td>können + Verb am Ende</td><td>{R("Ich kann gut Fußball spielen.")}</td></tr></table>""",
    18, """<p>A: Thema zu viel = <span class="red">das Wetter in Hamburg</span>. B: Der Lernende korrigiert die falschen Sätze mündlich, dann schriftlich. C: Wenn nötig, darf der Lernende den Hörtext auf der letzten Seite des Handbuchs lesen.</p>""")

    # Seite 3: Grammatik 01-04
    vt = [("ich", "bin", "heiße", "habe"), ("du", "bist", "heißt", "hast"), ("Sie", "sind", "heißen", "haben")]
    vtr = "".join(f"<tr><td>{p}</td><td>{A(a, 'min-width:16mm')}</td><td>{A(h, 'min-width:16mm')}</td><td>{A(c, 'min-width:16mm')}</td></tr>" for p, a, h, c in vt)
    ds = [("Wie heißt du?", "Wie heißen Sie?"), ("Woher kommst du?", "Woher kommen Sie?"), ("Wie geht’s?", "Wie geht es Ihnen?"), ("Was bist du von Beruf?", "Was sind Sie von Beruf?")]
    dsl = "".join(f"<li>{a}<div class='wline'>{R(x)}</div></li>" for a, x in ds)
    mm = [("Das ist", "mein", "Vater."), ("Das ist", "meine", "Schwester."), ("Ist das", "deine", "Familie?"), ("Wie heißt", "dein", "Bruder?")]
    mml = "".join(f"<li>{a} {A(x, 'min-width:16mm')} {c}</li>" for a, x, c in mm)
    fm = [("der Lehrer", "die Lehrerin"), ("der Koch", "die Köchin"), ("der Student", "die Studentin"), ("der Arzt", "die Ärztin")]
    fml = "".join(f"<li>{m} → {A(f, 'min-width:26mm')}</li>" for m, f in fm)
    b.page(f"""{sec(3, "Grammatik: Einheit 01–04", "9 Min.")}
<div class="box" style="margin:0 0 1.5mm"><h4>KURZ ERINNERT</h4>Das Subjekt steht immer da: <b>Ich</b> bin … · Zu Herr / Frau: <b>Sie</b> (Verb wie bei <i>sie</i> Plural) · <b>der</b> → mein, <b>die</b> → mein<b>e</b> · Frau: meistens <b>-in</b>.</div>
{sub("A", "Einheit 01–04. Ergänze die Tabelle.", "2 Min.")}
<table style="margin:0"><tr><th></th><th>sein</th><th>heißen</th><th>haben</th></tr>{vtr}</table>
<div class="two"><div>{sub("B", "Einheit 01–03. Von du zu Sie.", "3 Min.")}<ol>{dsl}</ol></div>
<div>{sub("C", "Einheit 04. mein / meine, dein / deine.", "2 Min.")}<ol>{mml}</ol>
{sub("D", "Einheit 03. Die Form für Frauen.", "2 Min.")}<ol>{fml}</ol></div></div>""",
    20, """<p>Zuerst den Kasten „Kurz erinnert“ laut lesen. A: Formen nur für <i>ich / du / Sie</i>. B: <i>Wie geht’s?</i> wird zu <i>Wie geht es Ihnen?</i> C/D: Bei Fehlern nach dem Artikel fragen: <i>der oder die?</i></p>""")

    # Seite 4: Grammatik 05-08
    pr = [("Der Tisch?", "Er", "kostet 36 Euro."), ("Die Uhr?", "Sie", "ist alt."), ("Das Sofa?", "Es", "ist teuer.")]
    prl = "".join(f"<li>{a} {A(x, 'min-width:12mm')} {c}</li>" for a, x, c in pr)
    ek = [("Das ist", ["ein", "eine"], "eine", "Brille."), ("Nein, das ist", ["kein", "keine"], "kein", "Handy."), ("Ich brauche", ["ein", "einen"], "einen", "Tisch."),
          ("Ich habe", ["keinen", "kein"], "keinen", "Drucker."), ("Ich suche", ["der", "den"], "den", "Schlüssel.")]
    ekl = "".join(f"<li>{s} {ch(o, a)} {c}</li>" for s, o, a, c in ek)
    od = [("gern / ich / Rad / fahre", "Ich fahre gern Rad."), ("kann / ich / schwimmen / gut", "Ich kann gut schwimmen."), ("du / Deutsch / sprichst / ?", "Sprichst du Deutsch?")]
    odl = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    dj = [("Sprichst du Englisch?", "Ja"), ("Hast du keinen Laptop?", "Doch"), ("Kannst du nicht tanzen?", "Doch"), ("Liest du gern?", "Ja")]
    djl = "".join(f"<li>{q} → {ch(['Ja!', 'Doch!'], a + '!')}</li>" for q, a in dj)
    b.page(f"""{sec(4, "Grammatik: Einheit 05–08", "10 Min.")}
<div class="box" style="margin:0 0 1.5mm"><h4>KURZ ERINNERT</h4>der → <b>er</b>, die → <b>sie</b>, das → <b>es</b> · nach <i>brauchen, suchen, haben</i>: nur der ändert sich (<b>den / einen / keinen</b>) · <b>gern</b> nach dem Verb · <b>können</b> + Verb am Ende · negative Frage → <b>Doch!</b></div>
<div class="two"><div>{sub("A", "Einheit 05. er, sie oder es?", "2 Min.")}<ol>{prl}</ol></div>
<div>{sub("B", "Einheit 06–07. Wähle.", "3 Min.")}<ol>{ekl}</ol></div></div>
<div class="two"><div>{sub("C", "Einheit 08. Ordne.", "3 Min.")}<ol>{odl}</ol></div>
<div>{sub("D", "Einheit 08. Ja oder Doch?", "2 Min.")}<ol>{djl}</ol></div></div>""",
    20, """<p>B: Bei jedem Satz zuerst fragen: <i>der, die oder das?</i> C: Das Verb steht auf Platz 2; bei <i>können</i> das zweite Verb ganz hinten. D: <i>Doch</i> nur nach <i>kein / nicht</i> in der Frage.</p>""")

    # Seite 5: Wortschatz
    co = [("Rafael", "Brasilien"), ("Jonas", "Österreich"), ("Lena", "Deutschland"), ("Frau Tanaka", "Japan")]
    col = "".join(f"<li>{n} kommt aus {A(c, 'min-width:26mm')}</li>" for n, c in co)
    fa = [("Paulo ist Rafaels", "Vater"), ("Ana ist Rafaels", "Mutter"), ("Bia ist Rafaels", "Schwester"), ("Elif ist Aylins", "Tochter"), ("Max ist Herrn Schneiders", "Sohn")]
    fal = "".join(f"<li>{a} {A(x, 'min-width:24mm')}.</li>" for a, x in fa)
    odd = [("Tisch · Stuhl · Bett · Kuli", "Kuli"), ("Drucker · Maus · Sofa · Tastatur", "Sofa"), ("rot · blau · billig · grün", "billig"), ("lesen · tanzen · schwimmen · Lehrer", "Lehrer")]
    odl2 = "".join(f"<li>{w} {R('→ ' + x) if T else ''}</li>" for w, x in odd)
    gr = [("Wohnung", "das Sofa, das Bett, die Lampe"), ("Büro", "der Drucker, die Tastatur, der Kalender"), ("Tasche", "der Schlüssel, das Handy, die Brille")]
    grl = "".join(f"<tr><td><b>{g}</b></td><td>{R(w) if T else ''}</td></tr>" for g, w in gr)
    b.page(f"""{sec(5, "Wortschatz", "8 Min.")}
<div class="two"><div>{sub("A", "Einheit 02. Woher kommen sie?", "2 Min.")}<ol>{col}</ol></div>
<div>{sub("B", "Einheit 04. Familie.", "2 Min.")}<ol>{fal}</ol></div></div>
{sub("C", "Einheit 05–08. Welches Wort passt nicht?", "2 Min.")}
<ol>{odl2}</ol>
{sub("D", "Einheit 05–07. Schreib drei Wörter mit Artikel.", "2 Min.")}
<div class="bank" style="background:#fff">die Brille · die Lampe · das Bett · das Handy · das Sofa · der Drucker · der Kalender · der Schlüssel · die Tastatur</div>
<table style="margin:0">{grl}</table>""",
    18, """<p>A: Jonas kommt aus Wien (Österreich), Frau Tanaka aus Tokio (Einheit 02, Seite 6). B: <i>Rafaels Vater</i> nur lesen, nicht erklären. C: Der Lernende sagt, warum: <i>Der Kuli ist kein Möbel.</i> D: Andere richtige Zuordnungen akzeptieren.</p>""")

    # Seite 6: Aussprache und Alltagsdeutsch
    b.page(f"""{sec(6, "Aussprache und Alltagsdeutsch", "8 Min.")}
{audiocard(["W1.2", "W1.3"])}
{sub("A", "Einheit 02, 04, 05. Diktat. Hör zu und schreib die Zahlen und Namen.", "3 Min.", "W1.2")}
{twocol([f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(DIKTAT)], 4)}
{sub("B", "Einheit 05 und 07. In jedem Dialog sind Fehler. Korrigiere. Dann hör zu und kontrolliere.", "3 Min.", "W1.3")}
<div class="two"><div class="msg"><b>Rafael:</b> Entschuldigung, was kostet {R("der") if T else "die"} Stuhl?<br><b>Verkäufer:</b> {R("Er") if T else "Es"} kostet zwölf Euro.<br><b>Rafael:</b> Und die Uhr?<br><b>Verkäufer:</b> Sie kostet acht Euro.<br><b>Rafael:</b> Gut, ich nehme die Uhr.</div>
<div class="msg"><b>Frau Krüger:</b> Wie geht{(" " + R("es Ihnen")) if T else "’s"}, Herr Costa?<br><b>Rafael:</b> Gut, danke. Und Ihnen?<br><b>Frau Krüger:</b> Was brauchen Sie?<br><b>Rafael:</b> Ich brauche {R("einen") if T else "ein"} Kalender und {R("einen") if T else "ein"} Kuli.</div></div>
{sub("C", "Spiel die Dialoge mit der Lehrkraft. Dann ändere die Dinge und die Preise.", "2 Min.")}""",
    22, """<p>A: Jede Zeile zweimal hören, Pause nach jedem Satz. Lösungen: 29 · 15 · 24 · 90 · Krüger · Altona · 41 · 36. B: Fehler: <i>die Stuhl → der Stuhl</i>, <i>Es kostet → Er kostet</i>, <i>Wie geht’s, Herr Costa → Wie geht es Ihnen</i>, <i>ein Kalender / ein Kuli → einen</i>. C: Andere Dinge von Seite 1 (Einheit 05–07) benutzen.</p>""")

    # Seite 7: Reflexion
    rows = [("01–02", "Ich kann begrüßen, mich vorstellen und sagen, woher ich komme und wo ich wohne."), ("03–04", "Ich kann über Beruf, Familie und Alter sprechen."),
            ("05–06", "Ich kann nach dem Preis fragen und Dinge mit der / die / das und ein / kein nennen."), ("07", "Ich kann sagen, was ich brauche (einen / den / keinen)."),
            ("08", "Ich kann sagen, was ich gern mache und was ich kann.")]
    rr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in rows)
    b.page(f"""{sec(7, "Reflexion und Hausaufgaben", "5 Min.")}
{sub("A", "Wie geht’s? Kreuz für jede Zeile ein Kästchen an.", "2 Min.")}
<table class="ck"><tr><th style="width:15mm">Einheit</th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{rr}</table>
{sub("B", "Meine Ziele. Was willst du noch üben? Schreib zwei Dinge.", "2 Min.")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Hausaufgaben", "1 Min.")}
<p><b>Mein Steckbrief.</b> Schreib 6–8 Sätze über dich wie Rafael im Interview: Name, Herkunft, Wohnort, Beruf, Familie, Wohnung, Freizeit, Sprachen.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>A: Bei „Noch nicht“ die Seiten der Einheit zeigen und eine kurze Übung als Extra-Hausaufgabe geben. Nächste Stunde: Der Lernende liest seinen Steckbrief vor. Danach beginnt Block 2 mit Einheit 10 <i>Hast du Zeit?</i> (Uhrzeit, Termine).</p>""")

    b.extra("Hörtexte", f"""
{sub("W1.1", "Das Interview (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("W1.2", "Diktat (mit Pause nach jedem Satz)")}
<p>{" · ".join(f"{i+1}. {a} {x}{c}" for i, (a, x, c) in enumerate(DIKTAT))} (5: K – R – Ü – G – E – R · 6: A – L – T – O – N – A)</p>
{sub("W1.3", "Zwei Dialoge (richtige Versionen)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in DIALOGE)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 09 - Wiederholung 1")
