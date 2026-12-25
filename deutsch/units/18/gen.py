import json,re
src=open('../09/build.py').read()
S=[("Erzählerin","Lena schreibt wieder für die Firmenzeitung. Heute: Rafael in Hamburg."),
("Lena","Rafael, hast du am Freitag Zeit für ein Interview?"),("Rafael","Ja, am Freitag um vier Uhr habe ich Zeit."),
("Erzählerin","Am Freitag, im Café."),("Lena","Was möchtest du?"),("Rafael","Ich möchte einen Kaffee. Ich mag das Café von Aylin."),
("Lena","Wie kommst du ins Büro?"),("Rafael","Ich nehme die U-Bahn. Am Hauptbahnhof steige ich um."),
("Lena","Was hast du am Sonntag gemacht?"),("Rafael","Ich habe lange geschlafen. Dann habe ich mit Mama telefoniert."),
("Lena","Bist du viel gereist?"),("Rafael","Ja. Ich bin mit dir nach Berlin gefahren. Und im Januar bin ich nach Brasilien geflogen."),
("Lena","Wo wohnst du genau?"),("Rafael","In Altona, neben Aylin. Ihre Wohnung hat einen Balkon."),
("Lena","Wo kaufst du ein?"),("Rafael","Im Supermarkt. Er ist neben dem Bahnhof."),
("Lena","Und gefällt dir Hamburg?"),("Rafael","Ja, die Stadt gefällt mir sehr. Und die Kollegen helfen mir."),("Lena","Danke, Rafael!")]
S[10]=("Lena","Bist du schon viel gefahren?")
DIKTAT=[("Der Film ist um","8"," Uhr."),("Rafael arbeitet von 9 bis","5","."),("Der Zug kommt um","11"," Uhr an."),("Die Wohnung kostet","800"," Euro."),
("Rafael ist im","Januar"," geflogen."),("Die Party ist am","Samstag","."),("Der Kaffee kostet","3"," Euro."),("Lena ist im","Juli"," nach Spanien geflogen.")]
SAY=["Der Film ist um acht Uhr.","Rafael arbeitet von neun bis fünf.","Der Zug kommt um elf Uhr an.","Die Wohnung kostet achthundert Euro.","Rafael ist im Januar geflogen.","Die Party ist am Samstag.","Der Kaffee kostet drei Euro.","Lena ist im Juli nach Spanien geflogen."]
DIAL=[("Erzählerin","Dialog eins. Im Restaurant."),("Kellner","Guten Abend! Was möchten Sie?"),("Rafael","Ich möchte einen Apfelsaft und eine Suppe, bitte."),
("Kellner","Gern. Und Sie?"),("Lena","Ich nehme den Salat. Ich mag keinen Fisch."),
("Erzählerin","Dialog zwei. Auf der Straße."),("Herr Schneider","Herr Costa, wo ist die neue Apotheke?"),("Rafael","Sie ist neben der Bank."),
("Herr Schneider","Und wo ist die Bank?"),("Rafael","Vor dem Bahnhof. Ich helfe Ihnen."),("Herr Schneider","Ich danke Ihnen!")]
tr=lambda L:"\n".join(f"{'Narrator' if n=='Erzählerin' else n}: {t}" for n,t in L)
D="\n".join(["Narrator: Hör zu und schreib die Zahlen und Wörter."]+[f"Narrator: {w}. {t}" for w,t in zip("Eins Zwei Drei Vier Fünf Sechs Sieben Acht".split(),SAY)])
json.dump({"material":"speak-essenziell","characters":{"Rafael":"de-DE-Chirp3-HD-Iapetus","Lena":"de-DE-Chirp3-HD-Achernar","Kellner":"de-DE-Chirp3-HD-Charon","Herr Schneider":"de-DE-Studio-B","Narrator":"de-DE-Chirp3-HD-Aoede"},"pauses":{"W2.2":4000},
"units":{"de-a1-wiederholung-2":{"W2.1 Interview":tr(S),"W2.2 Diktat":D,"W2.3 Dialoge":tr(DIAL)}}},open('roteiro.json','w'),ensure_ascii=False,indent=1)

B='''def build(teacher):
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

    cover = cover_html(T, "NIVEAU A1 · WIEDERHOLUNG 2", "Wiederholung 2", "Einheiten 10–17 · Zeit und Essen · unterwegs und gestern · Stadt und Wohnung",
                       [("DU KANNST", "prüfen, was du in Einheit 10–17 gelernt hast, und entscheiden, was du noch üben willst"),
                        ("SPRACHE", "am / um · mögen / möchte · trennbare Verben · Perfekt · Dativ · sein / ihr · gefallen"),
                        ("AUSSPRACHE", "Uhrzeiten, Preise, Monate · im Restaurant und auf der Straße")])
    b.page(f"""{sec(1, "Einstieg: Foto-Memory", "5 Min.")}
{sub("A", "Ein Foto für jede Einheit. Schreib das Wort. Dann sag einen Satz mit dem Wort.", "5 Min.")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Beispiel:</b> der Balkon → <i>Die Wohnung hat einen Balkon.</i></p>""",
    22, """<p>Die Fotos A–H kommen aus den Einheiten 10–17, in dieser Reihenfolge (darum hier nicht gemischt). Jeden richtigen Satz akzeptieren: <i>Gehen wir ins Kino? · Ich mag Käse. · Ich nehme die U-Bahn. · Ich habe um acht Uhr gefrühstückt. · Mein Koffer ist rot. · Die Apotheke ist neben der Bank. · Aylin hat einen Balkon. · Das Dorf gefällt mir.</i> Auf Artikel und Verbposition achten.</p>""", cover=cover)

    b.extra("Überblick über die Wiederholung · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Einheiten</th><th>Seite</th></tr>
<tr><td>1 Einstieg: Foto-Memory</td><td>5 Min.</td><td>10–17</td><td>1</td></tr>
<tr><td>2 Hören: Rafael in Hamburg</td><td>10 Min.</td><td>10–17</td><td>2</td></tr>
<tr><td>3 Grammatik: Zeit, mögen / möchte, trennbare Verben, Perfekt mit haben</td><td>10 Min.</td><td>10–13</td><td>3</td></tr>
<tr><td>4 Grammatik: Perfekt mit sein, Dativ, sein / ihr, gefallen</td><td>10 Min.</td><td>14–17</td><td>4</td></tr>
<tr><td>5 Wortschatz</td><td>7 Min.</td><td>11–17</td><td>5</td></tr>
<tr><td>6 Aussprache und Alltagsdeutsch</td><td>8 Min.</td><td>10–17</td><td>6</td></tr>
<tr><td>7 Reflexion und Hausaufgaben</td><td>5 Min.</td><td>10–17</td><td>7</td></tr></table>
<div class="box"><h4>SO ARBEITEST DU</h4>Das ist eine Wiederholung: Nicht alles neu erklären. Die Kästen „Kurz erinnert“ zeigen die Regel noch einmal; dann arbeitet der Lernende allein und du korrigierst die häufigen Fehler. <span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch.</div>
<div class="box sand"><h4>DIE GESCHICHTE BIS JETZT</h4>Lena macht wieder ein Interview mit Rafael für die Firmenzeitung: Termine (Einheit 10), Essen (11), der Weg ins Büro (12), das Wochenende (13), Reisen (14), die Stadt (15), Aylins neue Wohnung (16) und Hamburg (17).</div>
<div class="box"><h4>DIE 5 FEHLER ZUM KONTROLLIEREN</h4>1. <i>Am Montag ich arbeite</i> → <b>Am Montag arbeite ich</b>. 2. <i>Ich einsteige</i> → <b>Ich steige ein</b>. 3. <i>Ich habe gefahren</i> → <b>Ich bin gefahren</b>. 4. <i>neben die Bank</i> → <b>neben der Bank</b>. 5. <i>Ich helfe dich</i> → <b>Ich helfe dir</b>.</div>
<div class="box"><h4>AUDIO</h4>Track W2.1 Interview (langsam und natürlich) · Track W2.2 Diktat · Track W2.3 Zwei Dialoge</div>""")

    topics = [("ein Termin", True), ("das Café", True), ("der Weg ins Büro", True), ("der Sonntag", True), ("Fußball", False), ("Reisen", True), ("die Wohnung", True), ("Hamburg", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Das Interview ist am Freitag um vier Uhr.", "R"), ("Rafael möchte einen Tee.", "F: einen Kaffee."), ("Rafael fährt mit dem Bus ins Büro.", "F: mit der U-Bahn."),
          ("Am Sonntag hat Rafael lange geschlafen.", "R"), ("Im Januar ist Rafael nach Berlin geflogen.", "F: nach Brasilien."), ("Aylins Wohnung hat einen Balkon.", "R"),
          ("Der Supermarkt ist neben der Kirche.", "F: neben dem Bahnhof."), ("Hamburg gefällt Rafael sehr.", "R")]
    tfl = "".join(f"<li>{s} <b>R / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Hören: Rafael in Hamburg", "10 Min.")}
<p>Lena schreibt wieder für die Firmenzeitung. Sie fragt Rafael: Wie ist dein Leben in Hamburg?</p>
{audiocard(["W2.1 · SLOW", "W2.1 · NATURAL"])}
{sub("A", "Hör zu. Worüber sprechen sie? Kreuz sieben Themen an. Ein Thema ist zu viel.", "3 Min.", "W2.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Hör noch einmal zu. Richtig (R) oder falsch (F)? Korrigiere die falschen Sätze.", "5 Min.", "W2.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Finde im Interview ein Beispiel für …", "2 Min.")}
<table style="table-layout:fixed"><tr><td>trennbares Verb</td><td>{R("Am Hauptbahnhof steige ich um.")}</td></tr><tr><td>Perfekt mit haben</td><td>{R("Ich habe lange geschlafen.")}</td></tr>
<tr><td>Perfekt mit sein</td><td>{R("Ich bin nach Berlin gefahren.")}</td></tr><tr><td>gefallen + mir</td><td>{R("Die Stadt gefällt mir sehr.")}</td></tr></table>""",
    18, """<p>A: Thema zu viel = <span class="red">Fußball</span>. B: Die falschen Sätze erst mündlich, dann schriftlich korrigieren. C: Wenn nötig, darf der Lernende den Hörtext auf der letzten Seite des Handbuchs lesen.</p>""")

    tm = [("Das Kino ist", ["am", "um", "im"], "am", "Samstag."), ("Der Film ist", ["am", "um", "im"], "um", "acht Uhr.")]
    mg = [("Im Café: Ich", ["mag", "möchte"], "möchte", "einen Tee."), ("Ich", ["mag", "möchte"], "mag", "Käse. Er ist lecker."), ("Was", ["isst", "esst"], "isst", "du?")]
    sv = [("am Hauptbahnhof / ich / aussteigen", "Ich steige am Hauptbahnhof aus."), ("um elf Uhr / der Zug / ankommen", "Der Zug kommt um elf Uhr an."), ("Am Montag / ich / arbeiten", "Am Montag arbeite ich.")]
    pf = [("kochen → Ich habe", "gekocht", "."), ("lesen → Ich habe", "gelesen", "."), ("einkaufen → Ich habe", "eingekauft", "."), ("telefonieren → Ich habe", "telefoniert", ".")]
    b.page(f"""{sec(3, "Grammatik: Einheit 10–13", "10 Min.")}
<div class="box" style="margin:0 0 1.5mm"><h4>KURZ ERINNERT</h4>Tag → <b>am</b>, Uhrzeit → <b>um</b> · Verb auf <b>Platz 2</b> · <b>ich möchte</b> = bestellen · Vorsilbe ans <b>Ende</b> · <b>haben</b> + Partizip am Ende.</div>
<div class="two"><div>{sub("A", "Einheit 10. Wähle.", "1 Min.")}<ol>{choose(tm)}</ol></div>
<div>{sub("B", "Einheit 11. Wähle.", "2 Min.")}<ol>{choose(mg)}</ol></div></div>
{sub("C", "Einheit 10 und 12. Schreib Sätze.", "4 Min.")}<ol>{lines(sv)}</ol>
{sub("D", "Einheit 13. Ergänze das Partizip.", "3 Min.")}<ol>{gaps(pf, 30)}</ol>""",
    20, """<p>Zuerst den Kasten „Kurz erinnert“ laut lesen. C: Bei jedem Satz fragen: <i>Wo steht das Verb? Und die Vorsilbe?</i> D: Danach fragen: <i>Was hast du gestern gemacht?</i></p>""")

    sh = [("Ich", ["habe", "bin"], "bin", "nach Wien gefahren."), ("Ich", ["habe", "bin"], "habe", "im Zelt geschlafen."), ("Er", ["hat", "ist"], "ist", "nach Italien geflogen."), ("Sie", ["hat", "ist"], "hat", "ein Buch gekauft.")]
    dv = [("Die Apotheke ist neben", "der", "Bank."), ("Ich bin vor", "dem", "Museum."), ("Rafael ist", "im", "Park. (in + dem)"), ("Die Kirche ist hinter", "dem", "Bahnhof.")]
    si = [("Rafael und", "seine", "Wohnung"), ("Aylin und", "ihr", "Café"), ("Lena und", "ihre", "Schwester"), ("Jonas und", "sein", "Fahrrad")]
    gf = [("Die Stadt", ["gefällt", "gefallen"], "gefällt", "mir."), ("Die Berge", ["gefällt", "gefallen"], "gefallen", "mir."), ("Ich helfe", ["dich", "dir"], "dir", "."), ("Herr Schneider, ich danke", ["Sie", "Ihnen"], "Ihnen", ".")]
    b.page(f"""{sec(4, "Grammatik: Einheit 14–17", "10 Min.")}
<div class="box" style="margin:0 0 1.5mm"><h4>KURZ ERINNERT</h4>Bewegung A → B: <b>sein</b> · <i>Wo?</i> → Dativ: der / das → <b>dem</b>, die → <b>der</b> · er → <b>sein</b>, sie → <b>ihr</b> · <b>gefallen, helfen, danken</b> + mir / dir / Ihnen.</div>
<div class="two"><div>{sub("A", "Einheit 14. haben oder sein?", "3 Min.")}<ol>{choose(sh)}</ol></div>
<div>{sub("B", "Einheit 15. dem, der oder im?", "3 Min.")}<ol>{gaps(dv, 12)}</ol></div></div>
<div class="two"><div>{sub("C", "Einheit 16. sein(e) oder ihr(e)?", "2 Min.")}<ol>{gaps(si, 14)}</ol></div>
<div>{sub("D", "Einheit 17. Wähle.", "2 Min.")}<ol>{choose(gf)}</ol></div></div>""",
    20, """<p>B: Zuerst fragen: <i>der, die oder das?</i> C: Erst die Person (er / sie), dann das Ding (die → +e). D: <i>Wer oder was gefällt?</i> Die Sache ist das Subjekt.</p>""")

    odd = [("der Käse · das Brot · der Apfel · die U-Bahn", "die U-Bahn"), ("der Zug · der Bus · das Ei · das Schiff", "das Ei"), ("die Küche · das Bad · der Balkon · der Fluss", "der Fluss"), ("der Wald · die Wiese · die Bank · das Feld", "die Bank")]
    ol = "".join(f"<li>{w} {R('→ ' + x) if T else ''}</li>" for w, x in odd)
    mit = [("Ich fahre mit", "dem", "Bus."), ("Ich fahre mit", "der", "U-Bahn."), ("Ich fahre mit", "dem", "Fahrrad.")]
    mo = [("Januar, Februar,", "März", ", April"), ("Montag,", "Dienstag", ", Mittwoch"), ("Juni,", "Juli", ", August"), ("Donnerstag,", "Freitag", ", Samstag")]
    gr = [("Essen", "der Fisch, die Suppe, der Salat"), ("Stadt", "die Kirche, das Museum, der Supermarkt"), ("Wohnung", "die Tür, das Wohnzimmer, der Balkon")]
    grl = "".join(f"<tr><td><b>{g}</b></td><td>{R(w) if T else ''}</td></tr>" for g, w in gr)
    b.page(f"""{sec(5, "Wortschatz", "7 Min.")}
{sub("A", "Einheit 11–17. Welches Wort passt nicht?", "2 Min.")}
<ol>{ol}</ol>
<div class="two"><div>{sub("B", "Einheit 12. mit dem oder mit der?", "1 Min.")}<ol>{gaps(mit, 14)}</ol></div>
<div>{sub("C", "Einheit 10 und 14. Was fehlt?", "2 Min.")}<ol>{gaps(mo, 20)}</ol></div></div>
{sub("D", "Einheit 11, 15, 16. Schreib drei Wörter mit Artikel.", "2 Min.")}
<div class="bank" style="background:#fff">der Balkon · der Fisch · die Kirche · das Museum · der Salat · der Supermarkt · die Suppe · die Tür · das Wohnzimmer</div>
<table style="margin:0">{grl}</table>""",
    18, """<p>A: Der Lernende sagt, warum: <i>Die U-Bahn kann man nicht essen.</i> C: Danach fragen: <i>Wann hast du Zeit? Wann machst du Urlaub?</i> D: Andere richtige Zuordnungen akzeptieren.</p>""")

    fix = lambda bad, good: R(good) if T else bad
    b.page(f"""{sec(6, "Aussprache und Alltagsdeutsch", "8 Min.")}
{audiocard(["W2.2", "W2.3"])}
{sub("A", "Diktat. Hör zu und schreib die Zahlen und Wörter.", "3 Min.", "W2.2")}
{twocol([f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(DIKTAT)], 4)}
{sub("B", "In jedem Dialog sind Fehler. Korrigiere. Dann hör zu und kontrolliere.", "3 Min.", "W2.3")}
<div class="two"><div class="msg"><b>Kellner:</b> Guten Abend! Was möchten Sie?<br><b>Rafael:</b> Ich möchte {fix("ein", "einen")} Apfelsaft und eine Suppe, bitte.<br><b>Kellner:</b> Gern. Und Sie?<br><b>Lena:</b> Ich nehme {fix("der", "den")} Salat. Ich mag {fix("nicht", "keinen")} Fisch.</div>
<div class="msg"><b>Herr Schneider:</b> Herr Costa, wo ist die neue Apotheke?<br><b>Rafael:</b> Sie ist neben {fix("die", "der")} Bank.<br><b>Herr Schneider:</b> Und wo ist die Bank?<br><b>Rafael:</b> Vor {fix("den", "dem")} Bahnhof. Ich helfe {fix("Sie", "Ihnen")}.<br><b>Herr Schneider:</b> Ich danke Ihnen!</div></div>
{sub("C", "Spiel die Dialoge mit der Lehrkraft. Dann ändere das Essen und die Orte.", "2 Min.")}""",
    22, """<p>A: Jeden Satz zweimal hören, mit Pause. Lösungen: 8 · 5 · 11 · 800 · Januar · Samstag · 3 · Juli. B: <i>einen Apfelsaft, den Salat, keinen Fisch, neben der Bank, vor dem Bahnhof, ich helfe Ihnen</i>. Aussprache: <b>z</b> (Zug), <b>ie</b> (Wiese), <b>ch</b> (Kirche).</p>""")

    rows = [("10", "Ich kann mich verabreden (am …, um …)."), ("11", "Ich kann Essen bestellen und sagen, was ich mag."), ("12", "Ich kann sagen, wie ich fahre."),
            ("13–14", "Ich kann sagen, was ich gemacht habe und wohin ich gefahren bin."), ("15", "Ich kann nach dem Weg fragen und Orte beschreiben."), ("16–17", "Ich kann über die Wohnung sprechen und sagen, was mir gefällt.")]
    rr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in rows)
    b.page(f"""{sec(7, "Reflexion und Hausaufgaben", "5 Min.")}
{sub("A", "Wie geht’s? Kreuz für jede Zeile ein Kästchen an.", "2 Min.")}
<table class="ck"><tr><th style="width:15mm">Einheit</th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{rr}</table>
{sub("B", "Meine Ziele. Was willst du noch üben? Schreib zwei Dinge.", "2 Min.")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Hausaufgaben", "1 Min.")}
<p><b>Mein Wochenende.</b> Schreib 6–8 Sätze: Was hast du am Samstag und am Sonntag gemacht? Wohin bist du gegangen oder gefahren? Was hat dir gefallen?</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>A: Bei „Noch nicht“ die Seiten der Einheit zeigen und eine kurze Übung als Extra-Hausaufgabe geben. Beispiel für die Hausaufgabe: <i>Am Samstag habe ich eingekauft. Am Sonntag bin ich in den Park gegangen. Das hat mir gefallen.</i> Danach beginnt Block 3 mit Einheit 19.</p>""")

    b.extra("Hörtexte", f"""
{sub("W2.1", "Das Interview (langsam und natürlich)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("W2.2", "Diktat (mit Pause nach jedem Satz)")}
<p>{" · ".join(f"{i+1}. {a} {x}{c}" for i, (a, x, c) in enumerate(DIKTAT))}</p>
{sub("W2.3", "Zwei Dialoge (richtige Versionen)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in DIALOGE)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 18 - Wiederholung 2")
'''
head=src[:src.index('# Foto-Memory')].replace('Wiederholung 1 (Einheiten 01-08)','Wiederholung 2 (Einheiten 10-17)').replace('WIEDERHOLUNG 1','WIEDERHOLUNG 2').replace('wiederholung-1','wiederholung-2')
P=[("das Kino",10),("der Käse",11),("die U-Bahn",12),("frühstücken",13),("der Koffer",14),("die Apotheke",15),("der Balkon",16),("das Dorf",17)]
P=[(l,w,f"Einheit {u}") for l,(w,u) in zip("ABCDEFGH",P)]
BANK=sorted([p[1] for p in P],key=lambda w:w.split()[-1].lower())
open('build.py','w').write(head+f"# Foto-Memory: one photo per unit\nPHOTOS = {P!r}\nBANK = {BANK!r}\n\nSCRIPT = {S!r}\nDIKTAT = {DIKTAT!r}\nDIALOGE = {DIAL!r}\n\n\n"+B)
