# Speak! Essenziell A1 - Wiederholung 4 (Einheiten 28-35), alles auf Deutsch - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · WIEDERHOLUNG 4", audio_json=os.path.join(HERE, "audio_de-a1-wiederholung-4.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Foto-Memory: one photo per unit
PHOTOS = [('A', 'das Telefon', 'Einheit 28'), ('B', 'das Schild', 'Einheit 29'), ('C', 'der Brief', 'Einheit 30'), ('D', 'der Bahnsteig', 'Einheit 31'), ('E', 'die Speisekarte', 'Einheit 32'), ('F', 'der Wecker', 'Einheit 33'), ('G', 'der Koffer', 'Einheit 34'), ('H', 'der Stift', 'Einheit 35')]
BANK = ['der Bahnsteig', 'der Brief', 'der Koffer', 'das Schild', 'die Speisekarte', 'der Stift', 'das Telefon', 'der Wecker']

SCRIPT = [('Erzählerin', 'Lena und Jonas sprechen mit Rafael. Heute ist A1 fertig!'), ('Lena', 'Rafael, habt ihr heute Abend Zeit, du und Jonas?'), ('Rafael', 'Ja, wir haben Zeit. Aber zuerst muss ich zur Post.'), ('Jonas', 'Und wann stehst du morgen auf?'), ('Rafael', 'Um sieben Uhr. Katrin kommt um zehn Uhr am Bahnhof an.'), ('Lena', 'Seid ihr dann am Mittag im Café?'), ('Rafael', 'Ja, wir sind bei Aylin. Ich hätte gern eine Suppe, und Katrin trinkt einen Kaffee.'), ('Jonas', 'Kein Kuchen?'), ('Rafael', 'Nein, heute nicht. Am Abend kochen wir bei Lena.'), ('Lena', 'Super! Bringt ihr Getränke mit?'), ('Rafael', 'Ja, und Jonas bringt eine Pizza mit.'), ('Jonas', 'Klar! Aber ich komme erst um acht Uhr, denn ich muss arbeiten.')]
DIKTAT = [('Der Zug kommt um', '9', ' Uhr an.'), ('Das Paket kostet', '6', ' Euro.'), ('Ich stehe um', '7', ' Uhr auf.'), ('Gleis', '12', ', bitte.'), ('Ich hätte gern eine', 'Suppe', '.'), ('Wir wohnen in', 'Hamburg', '.'), ('Seid ihr aus', 'Berlin', '?'), ('Hier darf man nicht', 'rauchen', '.')]
DIALOGE = [('Erzählerin', 'Dialog eins. Am Telefon.'), ('Frau Krüger', 'Firma Nordlicht, Krüger, guten Tag.'), ('Rafael', 'Guten Tag, hier ist Rafael Costa. Kann ich bitte Lena sprechen?'), ('Frau Krüger', 'Einen Moment, bitte. Lena ist nicht da.'), ('Rafael', 'Gut, ich rufe später an.'), ('Erzählerin', 'Dialog zwei. Im Café.'), ('Aylin', 'Was möchtet ihr?'), ('Rafael', 'Wir möchten zwei Kaffee, bitte.'), ('Aylin', 'Habt ihr auch Hunger?'), ('Rafael', 'Nein, danke. Die Rechnung, bitte.')]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def gaps(items, w=16):
        return "".join(f"<li>{a} {A(x, f'min-width:{w}mm')} {c}</li>" for a, x, c in items)
    def lines(items):
        return "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in items)
    def choose(items):
        return "".join(f"<li>{a} {ch(o, x)} {c}</li>" for a, o, x, c in items)

    cover = cover_html(T, "NIVEAU A1 · WIEDERHOLUNG 4", "Wiederholung 4", "Einheiten 28–35 · Telefon · Post · Bahnhof · Restaurant · Mein Tag",
                       [("DU KANNST", "prüfen, was du in Einheit 28–35 gelernt hast, und A1 abschließen"),
                        ("SPRACHE", "Fragen · müssen / dürfen · Akkusativ · trennbare Verben · kein / nicht · Präsens · wir / ihr · Woher? Wo? Wohin?"),
                        ("AUSSPRACHE", "Zahlen · am Telefon und im Café")])
    b.page(f"""{sec(1, "Einstieg: Foto-Memory", "5 Min.")}
{sub("A", "Ein Foto für jede Einheit. Schreib das Wort. Dann sag einen Satz mit dem Wort.", "5 Min.")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Beispiel:</b> das Telefon → <i>Das Telefon ist neu.</i></p>""",
    22, """<p>Fotos A–H = Einheiten 28–35 (darum nicht gemischt). Jeden richtigen Satz akzeptieren, z. B. <i>Ich habe ein Telefon. · Der Wecker ist neu. · Wo ist mein Koffer?</i> Auf Artikel und Verbposition achten.</p>""", cover=cover)

    b.extra("Überblick über die Wiederholung · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Einheiten</th><th>Seite</th></tr>
<tr><td>1 Einstieg: Foto-Memory</td><td>5 Min.</td><td>28–35</td><td>1</td></tr>
<tr><td>2 Hören: A1 ist fertig!</td><td>10 Min.</td><td>28–35</td><td>2</td></tr>
<tr><td>3 Grammatik: Fragen, müssen, Akkusativ, trennbare Verben</td><td>10 Min.</td><td>28–31</td><td>3</td></tr>
<tr><td>4 Grammatik: kein / nicht, Präsens, Woher? Wo? Wohin?</td><td>10 Min.</td><td>32–35</td><td>4</td></tr>
<tr><td>5 Wortschatz</td><td>7 Min.</td><td>28–35</td><td>5</td></tr>
<tr><td>6 Aussprache und Alltagsdeutsch</td><td>8 Min.</td><td>28–35</td><td>6</td></tr>
<tr><td>7 Reflexion und Hausaufgaben</td><td>5 Min.</td><td>28–35</td><td>7</td></tr></table>
<div class="box"><h4>SO ARBEITEST DU</h4>Das ist die Wiederholung zu Block 4 und das Ende von A1. Nicht alles neu erklären. Die Kästen „Kurz erinnert“ zeigen die Regel noch einmal; dann arbeitet der Lernende allein und du korrigierst die häufigen Fehler. <span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch.</div>
<div class="box sand"><h4>DIE GESCHICHTE BIS JETZT</h4>Rafael telefoniert (Einheit 28), füllt Formulare aus (29), geht zur Post und zur Bank (30), steht am Bahnhof (31), isst im Restaurant (32), erzählt von seinem Tag (33) und von seinen Wegen (34). Dann macht er den Test (35).</div>
<div class="box"><h4>DIE 5 FEHLER ZUM KONTROLLIEREN</h4>1. <i>Ihr sind</i> → <b>Ihr seid</b>. 2. <i>Ich habe nicht Auto</i> → <b>Ich habe kein Auto</b>. 3. <i>Ich aufstehe um sieben</i> → <b>Ich stehe um sieben auf</b>. 4. <i>Am Freitag wir kochen</i> → <b>Am Freitag kochen wir</b>. 5. <i>ein Kaffee, bitte</i> (Akkusativ) → <b>einen Kaffee</b>.</div>
<div class="box"><h4>AUDIO</h4>Track W4.1 Gespräch (langsam und natürlich) · Track W4.2 Diktat · Track W4.3 Zwei Dialoge</div>""")

    topics = [("die Post", True), ("aufstehen", True), ("der Bahnhof", True), ("das Café", True), ("das Wetter", False), ("Kochen am Abend", True), ("die Arbeit", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Rafael und Jonas haben heute Abend Zeit.", "R"), ("Rafael muss zuerst zur Bank.", "F: zur Post."), ("Katrin kommt um zehn Uhr an.", "R"),
          ("Am Mittag sind sie im Café.", "R"), ("Rafael hätte gern eine Pizza.", "F: eine Suppe."), ("Katrin trinkt einen Tee.", "F: einen Kaffee."),
          ("Am Abend kochen sie bei Jonas.", "F: bei Lena."), ("Jonas kommt um acht Uhr.", "R")]
    tfl = "".join(f"<li>{s} <b>R / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Hören: A1 ist fertig!", "10 Min.")}
<p>Lena und Jonas sprechen mit Rafael. Was ist der Plan?</p>
{audiocard(["W4.1 · SLOW", "W4.1 · NATURAL"])}
{sub("A", "Hör zu. Worüber sprechen sie? Kreuz sechs Themen an. Ein Thema ist zu viel.", "3 Min.", "W4.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Hör noch einmal zu. Richtig (R) oder falsch (F)? Korrigiere die falschen Sätze.", "5 Min.", "W4.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Finde im Gespräch ein Beispiel für …", "2 Min.")}
<table style="table-layout:fixed"><tr><td>habt ihr</td><td>{R("Habt ihr heute Abend Zeit?")}</td></tr><tr><td>seid ihr</td><td>{R("Seid ihr am Mittag im Café?")}</td></tr>
<tr><td>trennbares Verb</td><td>{R("Katrin kommt um zehn Uhr an.")}</td></tr><tr><td>kein</td><td>{R("Kein Kuchen?")}</td></tr></table>""",
    18, """<p>A: Thema zu viel = <span class="red">das Wetter</span>. B: Die falschen Sätze erst mündlich, dann schriftlich korrigieren. C: Wenn nötig, darf der Lernende den Hörtext auf der letzten Seite des Handbuchs lesen.</p>""")

    fr = [("", ["Kann", "Kannst"], "Kann", "ich Lena sprechen?"), ("", ["Wann", "Wer"], "Wann", "kommt der Zug?"), ("Was", ["möchtest", "möchtet"], "möchtet", "ihr?")]
    mu = [("Sie", ["müssen", "dürfen"], "müssen", "hier unterschreiben."), ("Hier", ["muss", "darf"], "darf", "man nicht rauchen."), ("Ich", ["muss", "musst"], "muss", "zur Post.")]
    ak = [("Ich brauche", "einen", "Stift. (der)"), ("Ich habe", "ein", "Paket. (das)"), ("Ich möchte", "einen", "Kaffee. (der)"), ("Ich nehme", "die", "Karte. (die)")]
    tr = [("ich · um sieben · aufstehen", "Ich stehe um sieben auf."), ("der Zug · um neun · ankommen", "Der Zug kommt um neun an."), ("du · heute · anrufen · ?", "Rufst du heute an?")]
    b.page(f"""{sec(3, "Grammatik: Einheit 28–31", "10 Min.")}
<div class="box" style="margin:0 0 1.5mm"><h4>KURZ ERINNERT</h4>Ja/Nein-Frage: Verb auf Platz 1 · <b>müssen</b> = Pflicht, <b>nicht dürfen</b> = verboten · Akkusativ: <b>einen</b> (der), <b>ein</b> (das), <b>eine</b> (die) · trennbar: <b>Ich stehe … auf.</b></div>
<div class="two"><div>{sub("A", "Einheit 28. Wähle.", "2 Min.")}<ol>{choose(fr)}</ol></div>
<div>{sub("B", "Einheit 29. Wähle.", "2 Min.")}<ol>{choose(mu)}</ol></div></div>
{sub("C", "Einheit 30. Ergänze.", "3 Min.")}<ol>{gaps(ak, 22)}</ol>
{sub("D", "Einheit 31. Schreib Sätze.", "3 Min.")}<ol>{lines(tr)}</ol>""",
    20, """<p>Zuerst den Kasten „Kurz erinnert“ laut lesen. C: Zuerst nach dem Artikel fragen. D: Fragen: <i>Wo steht „auf“, „an“?</i></p>""")

    kn = [("Ich habe", ["kein", "nicht"], "kein", "Auto."), ("Ich komme", ["kein", "nicht"], "nicht", "heute."), ("Ich hätte", ["gern", "gut"], "gern", "eine Suppe.")]
    ws = [("Wir", "sind", "aus Brasilien. (sein)"), ("Ihr", "seid", "nett. (sein)"), ("Ihr", "habt", "Zeit. (haben)"), ("Wir", "kochen", "heute. (kochen)")]
    v2 = [("Am Freitag · wir · Karten spielen", "Am Freitag spielen wir Karten."), ("Ich komme. · Aber · ich · spät kommen", "Aber ich komme spät.")]
    ww = [("Katrin kommt", "aus", "Berlin."), ("Ich bin", "bei", "Lena."), ("Wir fahren", "nach", "Berlin."), ("Ich gehe", "zum", "Arzt.")]
    b.page(f"""{sec(4, "Grammatik: Einheit 32–35", "10 Min.")}
<div class="box" style="margin:0 0 1.5mm"><h4>KURZ ERINNERT</h4><b>kein</b> + Nomen, <b>nicht</b> + Verb · wir <b>sind, haben</b> · ihr <b>seid, habt</b> · Verb auf Platz 2 (nach <b>und, aber, oder</b> normale Ordnung) · <b>Woher?</b> aus, von · <b>Wo?</b> in, bei · <b>Wohin?</b> nach, zu.</div>
<div class="two"><div>{sub("A", "Einheit 32. Wähle.", "3 Min.")}<ol>{choose(kn)}</ol></div>
<div>{sub("B", "Einheit 33. Ergänze.", "3 Min.")}<ol>{gaps(ws, 18)}</ol></div></div>
{sub("C", "Einheit 33. Schreib Sätze.", "2 Min.")}<ol>{lines(v2)}</ol>
{sub("D", "Einheit 34. aus, bei, nach oder zum?", "2 Min.")}<ol>{gaps(ww, 22)}</ol>""",
    20, """<p>B: Nach der Person fragen: <i>Wer ist „ihr“?</i> D: Danach fragen: <i>Woher kommst du? Wo bist du? Wohin gehst du?</i></p>""")

    odd = [("der Brief · das Paket · die Briefmarke · die Suppe", "die Suppe"), ("der Zug · das Gleis · der Bahnsteig · der Kuchen", "der Kuchen"), ("die Suppe · der Salat · das Wasser · der Pass", "der Pass"), ("der Name · die Adresse · das Geburtsdatum · der Wecker", "der Wecker")]
    ol = "".join(f"<li>{w} {R('→ ' + x) if T else ''}</li>" for w, x in odd)
    adj = [("morgens → Ich", "stehe", "auf."), ("am Telefon → Ich", "rufe", "an."), ("am Bahnhof → Ich", "steige", "ein.")]
    op = [("früh ↔", "spät", ""), ("kommen ↔", "gehen", ""), ("billig ↔", "teuer", "")]
    gr = [("Post und Bank", "der Brief, das Paket, das Geld"), ("Bahnhof", "der Zug, das Gleis, die Fahrkarte"), ("Restaurant", "die Speisekarte, die Suppe, die Rechnung")]
    grl = "".join(f"<tr><td><b>{g}</b></td><td>{R(w) if T else ''}</td></tr>" for g, w in gr)
    b.page(f"""{sec(5, "Wortschatz", "7 Min.")}
{sub("A", "Einheit 28–35. Welches Wort passt nicht?", "2 Min.")}
<ol>{ol}</ol>
<div class="two"><div>{sub("B", "Ergänze das Verb.", "1 Min.")}<ol>{gaps(adj, 18)}</ol></div>
<div>{sub("C", "Was ist das Gegenteil?", "2 Min.")}<ol>{gaps(op, 26)}</ol></div></div>
{sub("D", "Schreib drei Wörter mit Artikel.", "2 Min.")}
<div class="bank" style="background:#fff">der Brief · die Fahrkarte · das Geld · das Gleis · das Paket · die Rechnung · die Speisekarte · die Suppe · der Zug</div>
<table style="margin:0">{grl}</table>""",
    18, """<p>A: Der Lernende sagt, warum: <i>Die Suppe ist Essen.</i> D: Andere richtige Zuordnungen akzeptieren.</p>""")

    fix = lambda bad, good: R(good) if T else bad
    b.page(f"""{sec(6, "Aussprache und Alltagsdeutsch", "8 Min.")}
{audiocard(["W4.2", "W4.3"])}
{sub("A", "Diktat. Hör zu und schreib die Zahlen und Wörter.", "3 Min.", "W4.2")}
{twocol([f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(DIKTAT)], 4)}
{sub("B", "In jedem Dialog sind Fehler. Korrigiere. Dann hör zu und kontrolliere.", "3 Min.", "W4.3")}
<div class="two"><div class="msg"><b>Frau Krüger:</b> Firma Nordlicht, Krüger, guten Tag.<br><b>Rafael:</b> Guten Tag, hier {fix("bin", "ist")} Rafael Costa. Kann ich bitte Lena {fix("spreche", "sprechen")}?<br><b>Frau Krüger:</b> Einen Moment, bitte. Lena ist {fix("kein", "nicht")} da.<br><b>Rafael:</b> Gut, ich {fix("anrufe später", "rufe später an")}.</div>
<div class="msg"><b>Aylin:</b> Was {fix("möchtest", "möchtet")} ihr?<br><b>Rafael:</b> Wir {fix("möchtet", "möchten")} zwei Kaffee, bitte.<br><b>Aylin:</b> {fix("Haben", "Habt")} ihr auch Hunger?<br><b>Rafael:</b> Nein, danke. {fix("Der", "Die")} Rechnung, bitte.</div></div>
{sub("C", "Spiel die Dialoge mit der Lehrkraft. Dann ändere die Namen und die Bestellung.", "2 Min.")}""",
    22, """<p>A: Jeden Satz zweimal hören, mit Pause. Lösungen: 9 · 6 · 7 · 12 · Suppe · Hamburg · Berlin · rauchen. B: <i>ist, sprechen, nicht, rufe später an, möchtet, möchten, Habt, Die</i>. Aussprache: <b>z</b> (zwölf), <b>ch</b> (ich, rauchen), <b>ü</b> (Krüger).</p>""")

    rows = [("28", "Ich kann telefonieren und Fragen stellen."), ("29", "Ich kann Formulare und Schilder verstehen (müssen, dürfen)."), ("30", "Ich kann bei der Post und der Bank sprechen."),
            ("31", "Ich kann am Bahnhof fragen (ankommen, abfahren)."), ("32", "Ich kann im Restaurant bestellen."), ("33", "Ich kann über meinen Tag sprechen."), ("34–35", "Ich kann Woher? Wo? Wohin? sagen und mit wir und ihr sprechen.")]
    rr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in rows)
    b.page(f"""{sec(7, "Reflexion und Hausaufgaben", "5 Min.")}
{sub("A", "Wie geht’s? Kreuz für jede Zeile ein Kästchen an.", "2 Min.")}
<table class="ck"><tr><th style="width:15mm">Einheit</th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{rr}</table>
{sub("B", "Meine Ziele. Was willst du noch üben? Schreib zwei Dinge.", "2 Min.")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Hausaufgaben", "1 Min.")}
<p><b>Eine E-Mail an Lena.</b> Schreib 8 Sätze: Wann stehst du auf? Was machst du am Abend? Was machst du mit Freunden (wir)? Was isst du gern? Wohin gehst du am Samstag?</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>A: Bei „Noch nicht“ die Seiten der Einheit zeigen und eine kurze Übung als Extra-Hausaufgabe geben. Beispiel für die Hausaufgabe: <i>Liebe Lena, ich stehe um sieben Uhr auf. Am Abend koche ich. Am Samstag gehe ich zu Freunden.</i> Damit ist A1 fertig. Danach beginnt A2 Brücke.</p>""")

    b.extra("Hörtexte", f"""
{sub("W4.1", "Das Gespräch (langsam und natürlich)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("W4.2", "Diktat (mit Pause nach jedem Satz)")}
<p>{" · ".join(f"{i+1}. {a} {x}{c}" for i, (a, x, c) in enumerate(DIKTAT))}</p>
{sub("W4.3", "Zwei Dialoge (richtige Versionen)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in DIALOGE)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 36 - Wiederholung 4")
