# Speak! Essenziell A1 - Wiederholung 3 (Einheiten 19-26), alles auf Deutsch - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · WIEDERHOLUNG 3", audio_json=os.path.join(HERE, "audio_de-a1-wiederholung-3.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Foto-Memory: one photo per unit
PHOTOS = [('A', 'die Heizung', 'Einheit 19'), ('B', 'die Weltreise', 'Einheit 20'), ('C', 'der Rücken', 'Einheit 21'), ('D', 'der Bart', 'Einheit 22'), ('E', 'die Ampel', 'Einheit 23'), ('F', 'die Jacke', 'Einheit 24'), ('G', 'der Regen', 'Einheit 25'), ('H', 'das Geschenk', 'Einheit 26')]
BANK = ['die Ampel', 'der Bart', 'das Geschenk', 'die Heizung', 'die Jacke', 'der Regen', 'der Rücken', 'die Weltreise']

SCRIPT = [('Erzählerin', 'Lena schreibt für die Firmenzeitung. Heute: Rafael spricht schon gut Deutsch!'), ('Lena', 'Rafael, hast du jetzt Zeit für ein Interview?'), ('Rafael', 'Ja, nach der Besprechung habe ich für eine Stunde Zeit.'), ('Lena', 'Was willst du in diesem Jahr machen?'), ('Rafael', 'Ich will mit Jonas in die Berge fahren. Ohne Laptop!'), ('Lena', 'Du warst krank. Wie geht es dir?'), ('Rafael', 'Jetzt gut. Doktor Braun hat gesagt: Trinken Sie viel Tee!'), ('Lena', 'Wie warst du als Kind?'), ('Rafael', 'Ich war oft unpünktlich. Und ich hatte lange Haare.'), ('Lena', 'Und heute? Was musst du zu Hause machen?'), ('Rafael', 'Ich muss die Küche aufräumen. Jonas hilft mir.'), ('Lena', 'Was trägst du am liebsten?'), ('Rafael', 'Am liebsten Jeans und Pullover, denn in Hamburg ist es oft kalt.'), ('Lena', 'Wann hast du Geburtstag?'), ('Rafael', 'Am dritten Mai. Ich würde gern wieder eine Party im Garten machen.'), ('Lena', 'Super! Ich komme. Danke, Rafael!')]
DIKTAT = [('Der Termin ist in', '2', ' Stunden.'), ('Mein Geburtstag ist am', '3', '. Mai.'), ('Heute sind es minus', '5', ' Grad.'), ('Die Jacke kostet', '70', ' Euro.'), ('Am Sonntag ist es', 'sonnig', '.'), ('Er hatte früher einen', 'Bart', '.'), ('Die Party ist am', '21', '. Juni.'), ('Der Arzt hat um', '10', ' Uhr Zeit.')]
DIALOGE = [('Erzählerin', 'Dialog eins. Beim Arzt.'), ('Doktor Braun', 'Guten Tag, Herr Costa. Was tut Ihnen weh?'), ('Rafael', 'Mein Kopf tut weh.'), ('Doktor Braun', 'Trinken Sie viel Tee.'), ('Rafael', 'Muss ich zu Hause bleiben?'), ('Doktor Braun', 'Ja, zwei Tage.'), ('Erzählerin', 'Dialog zwei. Im Geschäft.'), ('Lena', 'Die Jacke hier ist schöner als die da.'), ('Rafael', 'Ja, aber sie ist teurer.'), ('Lena', 'Welche gefällt dir am besten?'), ('Rafael', 'Die hier. Ich nehme sie.')]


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

    cover = cover_html(T, "NIVEAU A1 · WIEDERHOLUNG 3", "Wiederholung 3", "Einheiten 19–26 · Termine · Gesundheit · Regeln · Wetter und Feste",
                       [("DU KANNST", "prüfen, was du in Einheit 19–26 gelernt hast, und entscheiden, was du noch üben willst"),
                        ("SPRACHE", "vor / nach / in / für · wollen · Imperativ · war / hatte · müssen / dürfen · Vergleiche · denn · würde"),
                        ("AUSSPRACHE", "Zahlen und Daten · beim Arzt und im Geschäft")])
    b.page(f"""{sec(1, "Einstieg: Foto-Memory", "5 Min.")}
{sub("A", "Ein Foto für jede Einheit. Schreib das Wort. Dann sag einen Satz mit dem Wort.", "5 Min.")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Beispiel:</b> die Jacke → <i>Die Jacke ist warm.</i></p>""",
    22, """<p>Fotos A–H = Einheiten 19–26 (darum nicht gemischt). Jeden richtigen Satz akzeptieren, z. B. <i>Die Heizung ist kaputt. · Mein Rücken tut weh. · Ich würde gern eine Weltreise machen.</i> Auf Artikel und Verbposition achten.</p>""", cover=cover)

    b.extra("Überblick über die Wiederholung · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Einheiten</th><th>Seite</th></tr>
<tr><td>1 Einstieg: Foto-Memory</td><td>5 Min.</td><td>19–26</td><td>1</td></tr>
<tr><td>2 Hören: Rafael spricht Deutsch</td><td>10 Min.</td><td>19–26</td><td>2</td></tr>
<tr><td>3 Grammatik: Zeit, wollen, Imperativ, war / hatte</td><td>10 Min.</td><td>19–22</td><td>3</td></tr>
<tr><td>4 Grammatik: Regeln, Vergleiche, denn, würde</td><td>10 Min.</td><td>23–26</td><td>4</td></tr>
<tr><td>5 Wortschatz</td><td>7 Min.</td><td>19–26</td><td>5</td></tr>
<tr><td>6 Aussprache und Alltagsdeutsch</td><td>8 Min.</td><td>19–26</td><td>6</td></tr>
<tr><td>7 Reflexion und Hausaufgaben</td><td>5 Min.</td><td>19–26</td><td>7</td></tr></table>
<div class="box"><h4>SO ARBEITEST DU</h4>Das ist die Wiederholung zu Block 3: Nicht alles neu erklären. Die Kästen „Kurz erinnert“ zeigen die Regel noch einmal; dann arbeitet der Lernende allein und du korrigierst die häufigen Fehler. <span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch.</div>
<div class="box sand"><h4>DIE GESCHICHTE BIS JETZT</h4>Lena macht ein neues Interview mit Rafael: Termine (Einheit 19), Pläne (20), der Arztbesuch (21), die Kindheit (22), Regeln zu Hause (23), Kleidung (24), das Wetter (25) und Rafaels Geburtstag (26).</div>
<div class="box"><h4>DIE 5 FEHLER ZUM KONTROLLIEREN</h4>1. <i>Ich will fahren in die Berge</i> → <b>Ich will in die Berge fahren</b>. 2. <i>Ich war lange Haare</i> → <b>Ich hatte lange Haare</b>. 3. <i>mehr schön wie</i> → <b>schöner als</b>. 4. <i>denn es ist kalt</i>: nach <b>denn</b> bleibt das Verb auf Platz 2. 5. <i>in drei Mai</i> → <b>am dritten Mai</b>.</div>
<div class="box"><h4>AUDIO</h4>Track W3.1 Interview (langsam und natürlich) · Track W3.2 Diktat · Track W3.3 Zwei Dialoge</div>""")

    topics = [("Termine", True), ("Pläne", True), ("die Gesundheit", True), ("die Kindheit", True), ("Autos", False), ("der Haushalt", True), ("die Kleidung", True), ("der Geburtstag", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Rafael hat nach der Besprechung Zeit.", "R"), ("Er will mit Jonas an das Meer fahren.", "F: in die Berge."), ("Doktor Braun hat gesagt: Trinken Sie viel Kaffee!", "F: viel Tee."),
          ("Als Kind war Rafael oft unpünktlich.", "R"), ("Jonas muss die Küche allein aufräumen.", "F: Rafael muss aufräumen, Jonas hilft."), ("Rafael trägt am liebsten Jeans und Pullover.", "R"),
          ("In Hamburg ist es oft warm.", "F: oft kalt."), ("Rafael hat am dritten Mai Geburtstag.", "R")]
    tfl = "".join(f"<li>{s} <b>R / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Hören: Rafael spricht Deutsch", "10 Min.")}
<p>Lena schreibt für die Firmenzeitung. Sie fragt Rafael: Was kannst du jetzt auf Deutsch erzählen?</p>
{audiocard(["W3.1 · SLOW", "W3.1 · NATURAL"])}
{sub("A", "Hör zu. Worüber sprechen sie? Kreuz sieben Themen an. Ein Thema ist zu viel.", "3 Min.", "W3.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Hör noch einmal zu. Richtig (R) oder falsch (F)? Korrigiere die falschen Sätze.", "5 Min.", "W3.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Finde im Interview ein Beispiel für …", "2 Min.")}
<table style="table-layout:fixed"><tr><td>für + Zeit</td><td>{R("Ich habe für eine Stunde Zeit.")}</td></tr><tr><td>wollen</td><td>{R("Ich will mit Jonas in die Berge fahren.")}</td></tr>
<tr><td>war oder hatte</td><td>{R("Ich war oft unpünktlich.")}</td></tr><tr><td>würde gern</td><td>{R("Ich würde gern eine Party machen.")}</td></tr></table>""",
    18, """<p>A: Thema zu viel = <span class="red">Autos</span>. B: Die falschen Sätze erst mündlich, dann schriftlich korrigieren. C: Wenn nötig, darf der Lernende den Hörtext auf der letzten Seite des Handbuchs lesen.</p>""")

    tm = [("Ich komme", ["in", "für"], "in", "einer Stunde."), ("Ich habe", ["vor", "für"], "für", "eine Stunde Zeit."), ("Nach", ["die", "der"], "der", "Arbeit.")]
    mo = [("Ich fahre", ["mit", "ohne"], "ohne", "Laptop: Er bleibt zu Hause."), ("Er fährt", ["mit", "ohne"], "mit", "dem Bus."), ("Ich", ["will", "wollen"], "will", "Deutsch sprechen.")]
    im = [("viel Tee trinken → (Sie)", "Trinken Sie viel Tee!"), ("zu Hause bleiben → (Sie)", "Bleiben Sie zu Hause!"), ("zum Arzt gehen → Du sollst …", "Du sollst zum Arzt gehen.")]
    wh = [("Früher", "war", "die Wohnung billig."), ("Ich", "hatte", "ein Fahrrad."), ("Du", "hattest", "lange Haare."), ("Die Wohnungen", "waren", "klein.")]
    b.page(f"""{sec(3, "Grammatik: Einheit 19–22", "10 Min.")}
<div class="box" style="margin:0 0 1.5mm"><h4>KURZ ERINNERT</h4><b>vor, nach, in</b> + Dativ · <b>für</b> + Akkusativ · <b>wollen</b> + Infinitiv am Ende · Imperativ: <b>Trinken Sie …!</b> · <b>sein → war</b>, <b>haben → hatte</b>.</div>
<div class="two"><div>{sub("A", "Einheit 19. Wähle.", "2 Min.")}<ol>{choose(tm)}</ol></div>
<div>{sub("B", "Einheit 20. Wähle.", "2 Min.")}<ol>{choose(mo)}</ol></div></div>
{sub("C", "Einheit 21. Schreib Sätze.", "3 Min.")}<ol>{lines(im)}</ol>
{sub("D", "Einheit 22. war, waren, hatte oder hattest?", "3 Min.")}<ol>{gaps(wh, 30)}</ol>""",
    20, """<p>Zuerst den Kasten „Kurz erinnert“ laut lesen. C: Fragen: <i>Wo steht das Verb?</i> D: Danach fragen: <i>Wie warst du als Kind? Was hattest du?</i></p>""")

    mu = [("Ich", ["muss", "darf"], "muss", "arbeiten. Es ist wichtig."), ("Hier", ["musst", "darfst"], "darfst", "du nicht rauchen."), ("", ["Räum", "Räumst"], "Räum", "die Küche auf!"), ("Ich rufe", ["du", "dich"], "dich", "an.")]
    vg = [("schön → Die Jacke ist", "schöner", "als das Hemd."), ("teuer → Sie ist auch", "teurer", "."), ("gut → Die Schuhe gefallen mir am", "besten", "."), ("gern → Ich trage", "lieber", "Jeans als ein Kleid.")]
    de = [("Ich nehme einen Schirm. Es regnet.", "Ich nehme einen Schirm, denn es regnet."), ("Wir bleiben zu Hause. Es ist windig.", "Wir bleiben zu Hause, denn es ist windig.")]
    wu = [("Ich", "würde", "gern eine Party machen."), ("Was", "würdest", "du gern machen?"), ("Die Party ist am", "ersten", "Mai. (1.)"), ("Er kommt am", "dritten", "Juni. (3.)")]
    b.page(f"""{sec(4, "Grammatik: Einheit 23–26", "10 Min.")}
<div class="box" style="margin:0 0 1.5mm"><h4>KURZ ERINNERT</h4><b>müssen</b> = Pflicht, <b>nicht dürfen</b> = verboten · Vergleich: <b>+er als</b>, <b>am +sten</b> · <b>denn</b> + Satz (Verb auf Platz 2) · <b>würde gern</b> + Infinitiv · <b>am</b> erst<b>en</b> Mai.</div>
<div class="two"><div>{sub("A", "Einheit 23. Wähle.", "3 Min.")}<ol>{choose(mu)}</ol></div>
<div>{sub("B", "Einheit 24. Vergleiche.", "3 Min.")}<ol>{gaps(vg, 16)}</ol></div></div>
{sub("C", "Einheit 25. Verbinde mit denn.", "2 Min.")}<ol>{lines(de)}</ol>
{sub("D", "Einheit 26. Ergänze.", "2 Min.")}<ol>{gaps(wu, 22)}</ol>""",
    20, """<p>A: Nach dem Satz fragen: <i>Muss man oder darf man nicht?</i> B: <i>teuer → teurer</i> (ohne e), <i>gut → besser → am besten</i>. C: <i>Und wo steht das Verb nach denn?</i></p>""")

    odd = [("die Hand · das Ohr · das Auge · der Helm", "der Helm"), ("die Jacke · das Hemd · die Schuhe · die Kerze", "die Kerze"), ("der Regen · der Wind · die Wolke · die Heizung", "die Heizung"), ("das Geschenk · das Feuerwerk · der Müll · die Party", "der Müll")]
    ol = "".join(f"<li>{w} {R('→ ' + x) if T else ''}</li>" for w, x in odd)
    adj = [("die Sonne → Es ist", "sonnig", "."), ("der Wind → Es ist", "windig", "."), ("die Wolke → Es ist", "wolkig", ".")]
    op = [("pünktlich ↔", "unpünktlich", ""), ("warm ↔", "kalt", ""), ("billig ↔", "teuer", "")]
    gr = [("Körper", "der Kopf, der Hals, der Rücken"), ("Haushalt", "der Müll, die Wäsche, die Küche"), ("Feste", "die Kerze, das Geschenk, der Weihnachtsbaum")]
    grl = "".join(f"<tr><td><b>{g}</b></td><td>{R(w) if T else ''}</td></tr>" for g, w in gr)
    b.page(f"""{sec(5, "Wortschatz", "7 Min.")}
{sub("A", "Einheit 19–26. Welches Wort passt nicht?", "2 Min.")}
<ol>{ol}</ol>
<div class="two"><div>{sub("B", "Einheit 25. Wie ist das Wetter?", "1 Min.")}<ol>{gaps(adj, 18)}</ol></div>
<div>{sub("C", "Einheit 22–25. Was ist das Gegenteil?", "2 Min.")}<ol>{gaps(op, 26)}</ol></div></div>
{sub("D", "Einheit 21, 23, 26. Schreib drei Wörter mit Artikel.", "2 Min.")}
<div class="bank" style="background:#fff">das Geschenk · der Hals · die Kerze · der Kopf · die Küche · der Müll · der Rücken · die Wäsche · der Weihnachtsbaum</div>
<table style="margin:0">{grl}</table>""",
    18, """<p>A: Der Lernende sagt, warum: <i>Der Helm ist kein Körperteil.</i> D: Andere richtige Zuordnungen akzeptieren.</p>""")

    fix = lambda bad, good: R(good) if T else bad
    b.page(f"""{sec(6, "Aussprache und Alltagsdeutsch", "8 Min.")}
{audiocard(["W3.2", "W3.3"])}
{sub("A", "Diktat. Hör zu und schreib die Zahlen und Wörter.", "3 Min.", "W3.2")}
{twocol([f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(DIKTAT)], 4)}
{sub("B", "In jedem Dialog sind Fehler. Korrigiere. Dann hör zu und kontrolliere.", "3 Min.", "W3.3")}
<div class="two"><div class="msg"><b>Doktor Braun:</b> Guten Tag, Herr Costa. Was tut Ihnen weh?<br><b>Rafael:</b> Mein Kopf {fix("tun", "tut")} weh.<br><b>Doktor Braun:</b> {fix("Trinkst", "Trinken")} Sie viel Tee.<br><b>Rafael:</b> Muss ich zu Hause {fix("bleibe", "bleiben")}?<br><b>Doktor Braun:</b> Ja, zwei Tage.</div>
<div class="msg"><b>Lena:</b> Die Jacke hier ist schöner {fix("wie", "als")} die da.<br><b>Rafael:</b> Ja, aber sie ist {fix("mehr teuer", "teurer")}.<br><b>Lena:</b> Welche gefällt dir am {fix("gutsten", "besten")}?<br><b>Rafael:</b> Die hier. Ich nehme {fix("ihr", "sie")}.</div></div>
{sub("C", "Spiel die Dialoge mit der Lehrkraft. Dann ändere die Körperteile und die Kleidung.", "2 Min.")}""",
    22, """<p>A: Jeden Satz zweimal hören, mit Pause. Lösungen: 2 · 3 · 5 · 70 · sonnig · Bart · 21 · 10. B: <i>tut, Trinken Sie, bleiben, als, teurer, am besten, sie</i>. Aussprache: <b>z</b> (zwei, zehn), <b>ch</b> (ich, acht), <b>ü</b> (fünf).</p>""")

    rows = [("19", "Ich kann Termine machen (vor, nach, in, für)."), ("20", "Ich kann über Pläne und Wünsche sprechen."), ("21", "Ich kann beim Arzt sagen, was weh tut."),
            ("22", "Ich kann über früher sprechen (war, hatte)."), ("23", "Ich kann Regeln verstehen und sagen."), ("24", "Ich kann Dinge vergleichen."), ("25–26", "Ich kann über das Wetter und über Feste sprechen.")]
    rr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in rows)
    b.page(f"""{sec(7, "Reflexion und Hausaufgaben", "5 Min.")}
{sub("A", "Wie geht’s? Kreuz für jede Zeile ein Kästchen an.", "2 Min.")}
<table class="ck"><tr><th style="width:15mm">Einheit</th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{rr}</table>
{sub("B", "Meine Ziele. Was willst du noch üben? Schreib zwei Dinge.", "2 Min.")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Hausaufgaben", "1 Min.")}
<p><b>Eine E-Mail an Rafael.</b> Schreib 8 Sätze: Wann hast du Geburtstag? Wie ist das Wetter bei dir? Wie warst du als Kind? Was willst du in diesem Jahr machen? Was würdest du gern machen?</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>A: Bei „Noch nicht“ die Seiten der Einheit zeigen und eine kurze Übung als Extra-Hausaufgabe geben. Beispiel für die Hausaufgabe: <i>Lieber Rafael, mein Geburtstag ist am ersten Mai. Hier ist es warm. Ich will nach Deutschland fliegen.</i> Danach beginnt Block 4 mit Einheit 28.</p>""")

    b.extra("Hörtexte", f"""
{sub("W3.1", "Das Interview (langsam und natürlich)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("W3.2", "Diktat (mit Pause nach jedem Satz)")}
<p>{" · ".join(f"{i+1}. {a} {x}{c}" for i, (a, x, c) in enumerate(DIKTAT))}</p>
{sub("W3.3", "Zwei Dialoge (richtige Versionen)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in DIALOGE)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 27 - Wiederholung 3")
