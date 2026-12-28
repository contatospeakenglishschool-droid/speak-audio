# Speak! Brücke (German A2+): Grammatik-Überblick pages, one function per topic, page(b) style
# (modelled on engine/grammar_ref.py of the English line). Each function adds one SB/TB page to a Book.


def _h(t):
    return f'<h4 style="color:#0f4a5a;margin:1.4mm 0 .5mm">{t}</h4>'


def _tbl(head, rows, size="8.8pt"):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table style="table-layout:fixed;margin-top:0;font-size:{size}"><tr>{th}</tr>{tr}</table>'


def _dont(items):
    return '<div class="box sand" style="margin-top:1.5mm"><h4>NICHT SAGEN</h4>' + " · ".join(f"<s>{a}</s> → {b}" for a, b in items) + "</div>"


def possessiv_und_vergangenheit(b):
    """A2 Brücke 01: Possessivartikel (all persons, Nominativ/Akkusativ) + Perfekt and war / hatte."""
    poss = _tbl(["Person", "der Vater / das Haus", "die Mutter / die Eltern", "Akkusativ: den Vater"],
                [["ich", "<b>mein</b>", "<b>meine</b>", "meinen"], ["du", "<b>dein</b>", "<b>deine</b>", "deinen"],
                 ["er / es", "<b>sein</b>", "<b>seine</b>", "seinen"], ["sie", "<b>ihr</b>", "<b>ihre</b>", "ihren"],
                 ["wir", "<b>unser</b>", "<b>unsere</b>", "unseren"], ["ihr", "<b>euer</b>", "<b>eure</b>", "euren"],
                 ["sie / Sie", "<b>ihr / Ihr</b>", "<b>ihre / Ihre</b>", "ihren / Ihren"]], "8.4pt")
    zeit = _tbl(["", "sein → war", "haben → hatte"],
                [["ich / er / sie", "war", "hatte"], ["du", "warst", "hattest"], ["wir / sie / Sie", "waren", "hatten"], ["ihr", "wart", "hattet"]], "8.4pt")
    perf = _tbl(["Perfekt", "Beispiel", "Partizip"],
                [["<b>haben</b> + Partizip", "Er <b>hat</b> jeden Abend <b>gekocht</b>.", "arbeiten → gearbeitet · wohnen → gewohnt"],
                 ["<b>sein</b> + Partizip (Weg von A nach B)", "Wir <b>sind</b> nach Hamburg <b>gezogen</b>.", "fahren → gefahren · kommen → gekommen"]], "8.4pt")
    b.page(f"""{b.sec("+", "Grammatik-Überblick: unser, euer · früher", "")}
<div class="box" style="margin-top:0"><h4>WOZU?</h4>Mit dem <b>Possessivartikel</b> sagst du, zu wem etwas gehört. Mit <b>Perfekt</b> und <b>war / hatte</b> sprichst du über früher.</div>
{_h("1. Wem gehört es?")}{poss}
<p class="small" style="margin:.8mm 0">Die Endung ist wie bei <b>ein</b>: ein Vater → unser Vater · eine Mutter → unser<b>e</b> Mutter · einen Vater → unser<b>en</b> Vater. Bei <b>euer</b> fällt ein <b>e</b> weg: eure Mutter, euren Vater.</p>
{_h("2. Früher: war und hatte (mit sein und haben)")}{zeit}
{_h("3. Früher: Perfekt (mit den anderen Verben)")}{perf}
<p class="small" style="margin:.8mm 0">Das Partizip steht am <b>Ende</b>: Sie <b>hat</b> dreißig Jahre in einer Schule <b>gearbeitet</b>.</p>
{_dont([("euere Mutter", "eure Mutter"), ("Unser Mutter", "Unsere Mutter"), ("Ich habe nach Hamburg gezogen", "Ich bin nach Hamburg gezogen"), ("Er hat gewesen Koch", "Er war Koch")])}""",
    14, """<p>Nur zum Nachschlagen. Aktiv üben: <b>unser, euer</b>.</p>""")


def wechselpraepositionen(b):
    """A2 Brücke 02: Wechselpräpositionen (Wo? Dativ · Wohin? Akkusativ)."""
    art = _tbl(["", "der Tisch", "das Sofa", "die Wand", "die Stühle (Pl.)"],
               [["<b>Wo?</b> Dativ", "auf <b>dem</b> Tisch", "auf <b>dem</b> Sofa", "an <b>der</b> Wand", "auf <b>den</b> Stühlen"],
                ["<b>Wohin?</b> Akkusativ", "auf <b>den</b> Tisch", "auf <b>das</b> Sofa", "an <b>die</b> Wand", "auf <b>die</b> Stühle"]], "8.4pt")
    prep = _tbl(["Präposition", "Wo? (ist / steht)", "Wohin? (kommt / stell)"],
                [["<b>in</b> (dentro)", "im Zimmer", "ins Zimmer"], ["<b>an</b> (junto, na parede)", "am Fenster", "ans Fenster"],
                 ["<b>auf</b> (em cima)", "auf dem Regal", "auf das Regal"], ["<b>unter</b> (embaixo)", "unter dem Tisch", "unter den Tisch"],
                 ["<b>vor</b> (na frente)", "vor dem Sofa", "vor das Sofa"], ["<b>neben</b> (ao lado)", "neben der Tür", "neben die Tür"]], "8.4pt")
    prep = prep.replace(" (dentro)", "").replace(" (junto, na parede)", "").replace(" (em cima)", "").replace(" (embaixo)", "").replace(" (na frente)", "").replace(" (ao lado)", "")
    mehr = _tbl(["Auch wichtig (nur verstehen)", "Beispiel"],
                [["<b>hinter</b>", "Die Kiste ist hinter dem Sofa."], ["<b>über</b>", "Die Lampe hängt über dem Tisch."], ["<b>zwischen</b>", "Das Regal steht zwischen dem Bett und der Tür."]], "8.4pt")
    b.page(f"""{b.sec("+", "Grammatik-Überblick: Wo? Wohin?", "")}
<div class="box" style="margin-top:0"><h4>WOZU?</h4>Du sagst, <b>wo</b> etwas ist (kein Weg) oder <b>wohin</b> etwas kommt (mit Weg). Die Präposition ist gleich, der <b>Fall</b> ist anders.</div>
{_h("1. Die Artikel")}{art}
<p class="small" style="margin:.8mm 0">in + dem = <b>im</b> · an + dem = <b>am</b> · in + das = <b>ins</b> · an + das = <b>ans</b>. Unbestimmt: in ein<b>em</b> Zimmer (Wo?) · in ein <b>Zimmer</b> (Wohin?).</p>
{_h("2. Die Präpositionen")}{prep}
{_h("3. Mehr Präpositionen")}{mehr}
{_dont([("Das Sofa ist an die Wand.", "Das Sofa ist an der Wand."), ("Stell die Lampe neben dem Sofa.", "Stell die Lampe neben das Sofa."), ("auf der Sofa", "auf dem Sofa")])}""",
    14, """<p>Nur zum Nachschlagen. Aktiv üben: <b>in, an, auf, unter, vor, neben</b>.</p>""")


def nomen_er_ung(b):
    """A2 Brücke 03: Wortbildung -er / -erin und -ung."""
    er = _tbl(["Verb", "Person (der)", "Person (die)", "Plural"],
              [["wandern", "der Wander<b>er</b>", "die Wander<b>in</b>", "die Wanderer"], ["surfen", "der Surf<b>er</b>", "die Surf<b>erin</b>", "die Surfer"],
               ["fahren", "der Fahr<b>er</b>", "die Fahr<b>erin</b>", "die Fahrer"], ["besuchen", "der Besuch<b>er</b>", "die Besuch<b>erin</b>", "die Besucher"],
               ["verkaufen", "der Verkäuf<b>er</b>", "die Verkäuf<b>erin</b>", "die Verkäufer"]], "8.4pt")
    ung = _tbl(["Verb", "Nomen (die)", "Plural", "Beispiel"],
               [["wandern", "die Wander<b>ung</b>", "die Wanderungen", "Wir machen eine Wanderung."], ["führen", "die Führ<b>ung</b>", "die Führungen", "Die Führung dauert eine Stunde."],
                ["übernachten", "die Übernacht<b>ung</b>", "die Übernachtungen", "Eine Übernachtung kostet 40 Euro."], ["buchen", "die Buch<b>ung</b>", "die Buchungen", "Ich habe die Buchung."],
                ["erholen", "die Erhol<b>ung</b>", "–", "Ich brauche Erholung."], ["wohnen", "die Wohn<b>ung</b>", "die Wohnungen", "Die Wohnung ist neu."]], "8.4pt")
    b.page(f"""{b.sec("+", "Grammatik-Überblick: -er und -ung", "")}
<div class="box" style="margin-top:0"><h4>WOZU?</h4>Aus einem Verb wird ein Nomen. So verstehst du viele neue Wörter.</div>
{_h("1. -er / -erin: eine Person")}{er}
<p class="small" style="margin:.8mm 0">Manchmal mit <b>Umlaut</b>: verkaufen → Verkäufer. <b>-erin</b> im Plural: die Wander<b>innen</b>. Kurz: die Wander<b>in</b>.</p>
{_h("2. -ung: eine Aktion oder Sache")}{ung}
<p class="small" style="margin:.8mm 0">Nomen mit <b>-ung</b> sind <b>immer die</b>. Plural immer <b>-ungen</b>.</p>
{_dont([("der Wanderung", "die Wanderung"), ("die Wanderungs", "die Wanderungen"), ("eine Surfer (Frau)", "eine Surferin"), ("Ich mache ein Wandern.", "Ich mache eine Wanderung.")])}""",
    14, """<p>Nur zum Nachschlagen. Aktiv üben: die Wörter aus dem Gespräch.</p>""")


def adjektiv_nach_ein(b):
    """A2 Brücke 04: Adjektive nach ein / eine / ein (Nominativ und Akkusativ, Plural ohne Artikel)."""
    tab = _tbl(["", "der Käse", "das Brot", "die Gurke", "Tomaten (Pl.)"],
               [["<b>Nominativ</b><br>Das ist …", "ein gut<b>er</b> Käse", "ein frisch<b>es</b> Brot", "eine grün<b>e</b> Gurke", "rot<b>e</b> Tomaten"],
                ["<b>Akkusativ</b><br>Ich nehme …", "ein<b>en</b> gut<b>en</b> Käse", "ein frisch<b>es</b> Brot", "eine grün<b>e</b> Gurke", "rot<b>e</b> Tomaten"]], "8.4pt")
    kein = _tbl(["Auch so", "Beispiel"],
                [["<b>kein</b>", "Das ist kein frisches Brot."], ["<b>mein, dein, unser …</b>", "Mein neuer Korb ist groß."], ["Nach <b>sein</b>: keine Endung", "Der Käse ist gut. Die Tomaten sind rot."]], "8.4pt")
    maß = _tbl(["Menge", "Beispiel"],
               [["<b>das Kilo</b> (1000 g)", "ein Kilo Kartoffeln"], ["<b>das Pfund</b> (500 g)", "ein Pfund Tomaten"], ["<b>das Gramm</b>", "200 Gramm Käse"],
                ["<b>der Liter</b>", "ein Liter Milch"], ["<b>die Flasche, die Dose, das Glas</b>", "eine Flasche Wasser, zwei Dosen Mais, drei Gläser Honig"]], "8.4pt")
    b.page(f"""{b.sec("+", "Grammatik-Überblick: Adjektive und Mengen", "")}
<div class="box" style="margin-top:0"><h4>WOZU?</h4>Du beschreibst, was du siehst oder kaufst. Das Adjektiv <b>vor</b> dem Nomen bekommt eine Endung.</div>
{_h("1. Nach ein / eine / ein")}{tab}
<p class="small" style="margin:.8mm 0">Die Endung zeigt das Genus: der → <b>-er</b>, das → <b>-es</b>, die → <b>-e</b>. Nur bei <b>der</b> ändert sich der Akkusativ: <b>-en</b>.</p>
{_h("2. Andere Wörter")}{kein}
{_h("3. Mengen (ohne von)")}{maß}
{_dont([("ein gute Käse", "ein guter Käse"), ("ein frische Brot", "ein frisches Brot"), ("Ich nehme ein guter Käse.", "Ich nehme einen guten Käse."), ("ein Kilo von Tomaten", "ein Kilo Tomaten")])}""",
    14, """<p>Nur zum Nachschlagen. Aktiv üben: <b>-er, -es, -e, -en</b> nach <i>ein</i>.</p>""")


def adjektiv_nach_der(b):
    """A2 Brücke 05: Adjektive nach der / die / das (Nominativ und Akkusativ, Plural)."""
    tab = _tbl(["", "der Hafen", "das Rathaus", "die Kirche", "die Häuser (Pl.)"],
               [["<b>Nominativ</b><br>Das ist …", "der groß<b>e</b> Hafen", "das alt<b>e</b> Rathaus", "die schön<b>e</b> Kirche", "die alt<b>en</b> Häuser"],
                ["<b>Akkusativ</b><br>Ich sehe …", "d<b>en</b> groß<b>en</b> Hafen", "das alt<b>e</b> Rathaus", "die schön<b>e</b> Kirche", "die alt<b>en</b> Häuser"]], "8.4pt")
    vergl = _tbl(["nach ein / eine", "nach der / die / das"],
                 [["ein groß<b>er</b> Hafen", "der groß<b>e</b> Hafen"], ["ein alt<b>es</b> Rathaus", "das alt<b>e</b> Rathaus"], ["eine schön<b>e</b> Kirche", "die schön<b>e</b> Kirche"]], "8.4pt")
    auch = _tbl(["Auch so", "Beispiel"],
                [["<b>dieser, diese, dieses</b>", "Dieses alte Haus ist schön."], ["<b>welcher, welche, welches</b>", "Welches große Schiff?"], ["Nach <b>sein</b>: keine Endung", "Das Rathaus ist alt."]], "8.4pt")
    b.page(f"""{b.sec("+", "Grammatik-Überblick: der große Hafen", "")}
<div class="box" style="margin-top:0"><h4>WOZU?</h4>Du zeigst etwas Bestimmtes: <i>der</i> alte Turm, <i>das</i> neue Museum. Das Adjektiv bekommt nur <b>-e</b> oder <b>-en</b>.</div>
{_h("1. Nach der / die / das")}{tab}
<p class="small" style="margin:.8mm 0">Singular meistens <b>-e</b>. <b>-en</b> bei <i>den</i> (Akkusativ, der-Wörter) und im <b>Plural</b>.</p>
{_h("2. Vergleich: ein oder der?")}{vergl}
<p class="small" style="margin:.8mm 0">Nach <i>ein</i> zeigt das Adjektiv das Genus (-er, -es). Nach <i>der, das</i> zeigt es schon der Artikel.</p>
{_h("3. Andere Wörter")}{auch}
{_dont([("das alten Rathaus", "das alte Rathaus"), ("Ich sehe der große Hafen", "Ich sehe den großen Hafen"), ("die alte Häuser", "die alten Häuser"), ("der großer Turm", "der große Turm")])}""",
    14, """<p>Nur zum Nachschlagen. Aktiv üben: <b>-e, -en</b> nach <i>der, die, das</i>.</p>""")


def verben_mit_dativ(b):
    """A2 Brücke 06: Verben mit Dativ (gefallen, gehören, passen)."""
    pron = _tbl(["Nominativ", "ich", "du", "er / es", "sie", "Sie"],
                [["<b>Dativ</b>", "mir", "dir", "ihm", "ihr", "Ihnen"]], "8.4pt")
    verben = _tbl(["Verb", "Beispiel", "Bedeutung"],
                  [["<b>gefallen</b>", "Der Schal gefäll<b>t</b> mir.", "Ich finde ihn schön."], ["<b>gehören</b>", "Die Tasche gehör<b>t</b> ihm.", "Es ist seine Tasche."],
                   ["<b>passen</b>", "Die Jacke pass<b>t</b> ihr.", "Die Größe ist richtig."], ["<b>schmecken</b>", "Der Fisch schmeck<b>t</b> uns.", "Er ist lecker."],
                   ["<b>helfen</b>", "Ich helfe dir.", "–"], ["<b>danken</b>", "Ich danke Ihnen.", "–"]], "8.4pt")
    zahl = _tbl(["Eine Sache → <b>gefällt</b>", "Viele Sachen → <b>gefallen</b>"],
                [["Der Ring gefällt mir.", "Die Ringe gefallen mir."], ["Die Mütze passt dir.", "Die Handschuhe passen dir."], ["Gefällt dir die Uhr?", "Gefallen dir die Uhren?"]], "8.4pt")
    b.page(f"""{b.sec("+", "Grammatik-Überblick: Gefällt dir das?", "")}
<div class="box" style="margin-top:0"><h4>WOZU?</h4>Du sagst deine Meinung. Die <b>Sache</b> ist das Subjekt, die <b>Person</b> steht im Dativ.</div>
{_h("1. Personalpronomen im Dativ")}{pron}
{_h("2. Verben mit Dativ")}{verben}
{_h("3. Singular oder Plural?")}{zahl}
{_dont([("Ich gefalle den Schal", "Der Schal gefällt mir"), ("Die Schuhe gefällt mir", "Die Schuhe gefallen mir"), ("Die Tasche gehört ich", "Die Tasche gehört mir"), ("Gefällt du das?", "Gefällt dir das?")])}""",
    14, """<p>Nur zum Nachschlagen. Aktiv üben: <b>mir, dir, ihm, ihr</b> mit <i>gefallen, gehören, passen</i>. Alle Pronomen: Einheit 07.</p>""")
