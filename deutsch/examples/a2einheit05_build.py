# Speak! Brücke A2 - Einheit 05 "Besuch in Hamburg" (alles auf Deutsch) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
import speak_engine as _se
import grammar_ref_de
_se.SERIES = "Brücke"
setup(band="A2 · EINHEIT 05", audio_json=os.path.join(HERE, "audio_de-a2-einheit-05.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [("A", "der Platz", "der platz"), ("B", "das Schiff", "das schiff"), ("C", "der Hafen", "der hafen"), ("D", "der Turm", "der turm"),
          ("E", "die Kirche", "die kirche"), ("F", "die Brücke", "die brücke"), ("G", "das Rathaus", "das rathaus"), ("H", "das Museum", "das museum")]
BANK = ["die Brücke", "der Hafen", "die Kirche", "das Museum", "der Platz", "das Rathaus", "das Schiff", "der Turm"]

SCRIPT = [("Erzählerin", "Rafaels Mutter ist in Hamburg. Am Abend telefoniert Rafael mit Lena."),
          ("Lena", "Hallo Rafael! Was habt ihr heute gemacht?"),
          ("Rafael", "Wir haben die schöne Stadt gesehen. Meine Mutter ist begeistert."),
          ("Lena", "Habt ihr den großen Hafen besucht?"),
          ("Rafael", "Ja. Die großen Schiffe haben ihr sehr gefallen."),
          ("Lena", "Und das alte Rathaus? Und die Speicherstadt?"),
          ("Rafael", "Das alte Rathaus haben wir gesehen. Die roten Häuser in der Speicherstadt auch."),
          ("Lena", "Wie findet deine Mutter die Elbphilharmonie?"),
          ("Rafael", "Sie sagt: Das neue Haus ist wunderbar. Aber der hohe Turm vom Michel gefällt ihr noch besser."),
          ("Lena", "Am Sonntag gehen wir zum Fischmarkt. Kommt ihr mit?"),
          ("Rafael", "Gern! Der berühmte Fischmarkt ist ein Muss."),
          ("Lena", "Dann um sieben Uhr an der alten Brücke. Bis Sonntag!")]
S3 = ["Hamburg", "der Hafen", "das Haus", "Hallo, wie geht es?", "sehen", "gehen", "wohnen", "Die Uhr geht vor."]

ROOM = """<svg viewBox="0 0 680 290" style="width:100%;display:block;margin:0 auto">
<rect width="680" height="290" fill="#eeebe4"/>
<path d="M0 235C150 215 250 255 400 232S600 215 680 228V290H0Z" fill="#bcd3da"/>
<ellipse cx="460" cy="62" rx="78" ry="42" fill="#bcd3da"/>
<g stroke="#fff" stroke-width="11" fill="none"><path d="M0 130H680M170 0V225M350 0V232M560 0V220M0 40L330 130M350 185H680"/></g>
<g fill="#cbbca0" stroke="#7a5a3c"><rect x="385" y="140" width="62" height="34"/><rect x="200" y="62" width="30" height="50"/><rect x="232" y="195" width="100" height="24"/><rect x="580" y="140" width="55" height="34"/><rect x="60" y="180" width="45" height="30"/></g>
<path d="M215 62V30l-11 32zM215 30l11 32" fill="#7a5a3c" stroke="#7a5a3c" stroke-width="3"/>
<path d="M95 250h70l-12 14h-46zM125 250v-18h18v18" fill="#176074"/>
<path d="M505 215V262" stroke="#7a5a3c" stroke-width="12"/>
<g font-family="Inter" font-size="12" font-weight="700" letter-spacing="1" fill="#0f4a5a" text-anchor="middle">
<text x="416" y="190">RATHAUS</text><text x="460" y="66">ALSTER</text><text x="245" y="92">MICHEL</text><text x="282" y="189">SPEICHERSTADT</text>
<text x="607" y="190">MUSEUM</text><text x="82" y="173">FISCHMARKT</text><text x="130" y="282">HAFEN</text><text x="350" y="280">ELBE</text><text x="547" y="259">BRÜCKE</text></g>
<g stroke="#111" stroke-width="5"><path d="M361 142l18 18M379 142l-18 18"/></g>
<g font-family="Inter" font-size="12" fill="#111"><text x="16" y="24" font-weight="700">X = Du bist hier</text></g>
</svg>"""


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A2 · EINHEIT 05", "Besuch in Hamburg", "Sehenswürdigkeiten · <b>der große Hafen, das alte Rathaus</b>",
                       [("DU KANNST", "eine Stadt zeigen und Orte beschreiben"),
                        ("SPRACHE", "Das ist das alte Rathaus. · Ich finde den großen Hafen schön."),
                        ("AUSSPRACHE", "h: Haus, aber sehen")])
    b.page(f"""{sec(1, "Einstieg: In der Stadt", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Dann schreib.", "4 Min.", "05.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Sprich mit der Lehrkraft.", "4 Min.")}
<ol><li>Was gibt es in deiner Stadt?</li><li>Was zeigst du Besuch?</li><li>Kennst du Hamburg? Was möchtest du dort sehen?</li></ol>""",
    20, """<ol><li>A: Immer mit Artikel nachsprechen lassen.</li><li>B: Kurze Antworten reichen.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>Orte in der Stadt</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Telefonat mit Lena</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Adjektiv nach <i>der, die, das</i></td><td>3</td></tr>
<tr><td>+ Grammatik-Überblick</td><td>–</td><td>Endungen zum Nachschlagen</td><td>4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>4 Min.</td><td>h</td><td>5</td></tr>
<tr><td>5 Üben</td><td>9 Min.</td><td>Endungen · Sätze · Wortbau</td><td>6</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Stadtführung</td><td>7</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>8</td></tr></table>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafaels Mutter Ana ist da. Rafael zeigt ihr Hamburg und erzählt Lena am Telefon davon. Am Sonntag wollen alle zum Fischmarkt.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Die Endung ändert sich mit dem Artikel: <i>ein großer Hafen</i>, aber <i>der große Hafen</i>. Und <b>h</b> am Anfang hört man (<i>Haus</i>), anders als in <i>hotel</i> auf Portugiesisch.</div>
<div class="box"><h4>RUHIG ANFANGEN</h4>Nur Nominativ und Akkusativ. Mit Dativ (<i>an der alten Brücke</i>) nur verstehen.</div>
<div class="box"><h4>AUDIO</h4>Track 05.1 Gespräch (langsam und natürlich) · Track 05.2 Wörter · Track 05.3 h</div>""")

    # Seite 2
    qs = [("Wer ist in Hamburg?", "Rafaels Mutter"), ("Was haben Rafaels Mutter sehr gefallen?", "die großen Schiffe"), ("Welche Häuser sind rot?", "die Häuser in der Speicherstadt"),
          ("Wohin gehen sie am Sonntag?", "zum Fischmarkt"), ("Wann treffen sie sich?", "um sieben Uhr")]
    qs[1] = ("Was gefällt der Mutter am Hafen?", "die großen Schiffe")
    ql = "".join(f"<li>{q} {A(a, 'min-width:60mm')}</li>" for q, a in qs)
    rf = [("Rafael telefoniert mit Lena.", "R"), ("Sie haben das Rathaus nicht gesehen.", "F"), ("Der Turm vom Michel gefällt der Mutter.", "R"), ("Sie treffen sich am Samstag.", "F")]
    rt = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:25mm;text-align:center'>{ch(['R', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(rf))
    b.page(f"""{sec(2, "Hören: Was habt ihr gemacht?", "10 Min.")}
<p>Die Mutter ist da. Rafael erzählt Lena vom Tag.</p>
{audiocard(["05.1 · SLOW", "05.1 · NATURAL"])}
{sub("A", "Hör zu und antworte.", "5 Min.", "05.1 · SLOW")}
<ol style="line-height:1.6">{ql}</ol>
{sub("B", "Hör noch einmal. Richtig (R) oder falsch (F)?", "3 Min.", "05.1 · NATURAL")}
<table style="margin:0">{rt}</table>
{sub("C", "Korrigiere die falschen Sätze.", "2 Min.")}
<div class="wline">{R("Sie haben das alte Rathaus gesehen.")}</div><div class="wline">{R("Sie treffen sich am Sonntag.")}</div>""",
    22, """<ol><li>A: <b>langsame</b> Version. B: <b>natürliche</b> Version.</li><li><i>Begeistert</i> = encantada. <i>Die Speicherstadt</i> = bairro dos antigos armazéns. <i>Der Michel</i> = a igreja de São Miguel. <i>Ein Muss</i> = imperdível.</li></ol>""")

    # Seite 3
    rl = [("Das ist der", ["große", "großer"], "große"), ("Das ist das", ["alte", "altes"], "alte"), ("Das ist die", ["schöne", "schönen"], "schöne"),
          ("Ich sehe den", ["neue", "neuen"], "neuen"), ("Ich sehe das", ["neue", "neuen"], "neue"), ("Das sind die", ["rote", "roten"], "roten")]
    obj = ["Turm", "Rathaus", "Kirche", "Turm", "Museum", "Häuser"]
    rll = "".join(f"<li>{s} {ch(o, a)} {n}.</li>" for (s, o, a), n in zip(rl, obj))
    tab = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td></tr>" for a, x, y in [
        ("der", "der groß<b>e</b> Hafen", "d<b>en</b> groß<b>en</b> Hafen"), ("das", "das alt<b>e</b> Rathaus", "das alt<b>e</b> Rathaus"),
        ("die", "die schön<b>e</b> Kirche", "die schön<b>e</b> Kirche"), ("Plural", "die rot<b>en</b> Häuser", "die rot<b>en</b> Häuser")])
    b.page(f"""{sec(3, "Grammatik: der große Hafen", "10 Min.")}
{sub("A", "Lies die Tabelle. Sprich nach.", "3 Min.")}
<table style="margin:0"><tr><th></th><th>Das ist … (Nominativ)</th><th>Ich sehe … (Akkusativ)</th></tr>{tab}</table>
<div class="box sand"><h4>REGEL</h4>Nach <i>der, die, das</i>: <b>-e</b>. Aber <b>-en</b> nach <i>den</i> und im <b>Plural</b>.<br>Vergleich: <i>ein groß<b>er</b> Hafen</i> → <i>der groß<b>e</b> Hafen</i>. Mehr dazu: Seite 4.</div>
{sub("B", "Wähle.", "4 Min.")}
<ol style="line-height:1.6">{rll}</ol>
{sub("C", "Zeig auf die Fotos von Seite 1 und beschreib sie.", "3 Min.")}
<div class="bank">Das ist der / das / die … &nbsp;·&nbsp; Ich finde den … schön. &nbsp;·&nbsp; alt · neu · groß · klein · hoch · schön · berühmt</div>""",
    18, """<ol><li>C: <i>hoch → der <b>hohe</b> Turm</i>. Nicht erklären, nur vormachen.</li></ol>""")

    grammar_ref_de.adjektiv_nach_der(b)

    # Seite 5
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th><th>Warum?</th></tr>
<tr><td>Ich sehe der große Hafen.</td><td><b>Ich sehe den großen Hafen.</b></td><td>Akkusativ, <i>der</i></td></tr>
<tr><td>das altes Rathaus</td><td><b>das alte Rathaus</b></td><td>nach <i>das</i> nur <i>-e</i></td></tr>
<tr><td>die alte Häuser</td><td><b>die alten Häuser</b></td><td>Plural: <i>-en</i></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "4 Min.")}
{audiocard(["05.2", "05.3"])}
{sub("A", "Hör zu und sprich nach. h am Anfang: hauchen. h nach Vokal: stumm.", "2 Min.", "05.3")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S3)}</div>
{sub("B", "Lies laut. Hörst du das h?", "2 Min.")}
<div class="bank" style="font-weight:600">Haus – aus &nbsp;·&nbsp; Hund – und &nbsp;·&nbsp; Uhr &nbsp;·&nbsp; sehen &nbsp;·&nbsp; Rathaus &nbsp;·&nbsp; Bahnhof</div>""",
    34, """<ol><li>A: <i>h</i> am Wort- oder Silbenanfang (<i>Haus, Rat<b>h</b>aus, Bahn<b>h</b>of</i>) ist ein Hauch, nicht das brasilianische <i>rr</i>. Nach Vokal (<i>sehen, Uhr, Bahn</i>) macht es den Vokal lang.</li></ol>""")

    # Seite 6
    gp = [("Das ist der alt", "e", " Turm."), ("Ich besuche den alt", "en", " Turm."), ("Das neu", "e", " Museum ist groß."),
          ("Ich mag die klein", "e", " Kirche."), ("Die groß", "en", " Schiffe sind schön."), ("Wir sehen den berühmt", "en", " Fischmarkt.")]
    gpl = [f'<li value="{i+1}">{a}{A(x, "min-width:10mm")}{z}</li>' for i, (a, x, z) in enumerate(gp)]
    pf = [("Ich · finden · der Hafen (schön)", "Ich finde den schönen Hafen."), ("Das · sein · die Brücke (alt)", "Das ist die alte Brücke."),
          ("Wir · besuchen · das Museum (neu)", "Wir besuchen das neue Museum.")]
    pf[0] = ("Ich · mögen · der Hafen (groß)", "Ich mag den großen Hafen.")
    pfl = "".join(f'<li>{q}<div class="wline">{R(a)}</div></li>' for q, a in pf)
    wb = [("die Stadt + der Plan = der", "Stadtplan"), ("der Fisch + der Markt = der", "Fischmarkt"), ("der Hafen + die Rundfahrt = die", "Hafenrundfahrt")]
    wbl = [f'<li>{a} {A(x, "min-width:36mm")}</li>' for a, x in wb]
    b.page(f"""{sec(5, "Üben", "9 Min.")}
{sub("A", "Ergänze: -e oder -en.", "3 Min.")}
{twocol(gpl, 3)}
{sub("B", "Schreib Sätze.", "4 Min.")}
<ol>{pfl}</ol>
{sub("C", "Wortbau: ein neues Wort.", "2 Min.")}
<ol>{"".join(wbl)}</ol>
<div class="box"><h4>TIPP</h4>Das <b>letzte</b> Wort gibt den Artikel: <i>die Rundfahrt → die Hafenrundfahrt</i>.</div>""",
    24, """<ol><li>A: Zuerst fragen: <i>Nominativ oder Akkusativ? Singular oder Plural?</i></li></ol>""")

    # Seite 7
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Du zeigst die Stadt. Die Lehrkraft ist dein Besuch.", "7 Min.")}
{ROOM}
<div class="two"><div class="box sand" style="margin-top:1mm"><h4>DIE LEHRKRAFT FRAGT</h4>Was ist das? · Ist das Museum alt? · Was sehen wir jetzt? · Wie findest du den Hafen?</div>
<div class="box" style="margin-top:1mm"><h4>SO SAGST DU</h4>Das ist das alte … · Hier siehst du den großen … · Ich finde die … schön.</div></div>
{sub("B", "Erzähl: Was möchtest du zuerst sehen? Warum?", "5 Min.")}
<div class="bank">Ich möchte den … sehen. · Er / Sie / Es ist schön, alt, berühmt.</div>""",
    26, """<ol><li>A: Der Lernende wählt vier Orte auf dem Plan. Der Plan ist vereinfacht, nicht maßstabsgetreu. Danach Rollen tauschen.</li></ol>""")

    # Seite 8
    pc = [("A2 · 03", "Ich kann nach einem Ausflug fragen."), ("A2 · 04", "Ich kann auf dem Markt einkaufen."),
          ("A2 · 05", "Ich kann Orte in der Stadt nennen."), ("A2 · 05", "Ich kann Adjektive nach der, die, das benutzen."), ("A2 · 05", "Ich kann jemandem eine Stadt zeigen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:18mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>Besuch in meiner Stadt (50–75 Wörter).</b> Ein Freund besucht dich. Was zeigst du? Warum? Benutze Adjektive.</p>
<div class="bank">In meiner Stadt gibt es … · Zuerst zeige ich … · Dann besuchen wir … · Ich finde den / die / das … schön.</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    26, """<p>Beispiel: <i>In meiner Stadt Recife gibt es viele schöne Orte. Zuerst zeige ich die alten Brücken und den großen Hafen. Dann besuchen wir das alte Zentrum. Ich finde die bunten Häuser sehr schön. Am Abend gehen wir an den berühmten Strand. Dort essen wir und sehen das Meer.</i><br>Nächste Stunde: Einheit 06, <i>Gefällt dir das?</i></p>""")

    b.extra("Hörtexte", f"""
{sub("05.1", "Was habt ihr gemacht? (langsam und natürlich)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("05.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("05.3", "h")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Brücke 05 - Besuch in Hamburg")
