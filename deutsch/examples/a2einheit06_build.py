# Speak! Brücke A2 - Einheit 06 "Gefällt dir das?" (alles auf Deutsch) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
import speak_engine as _se
import grammar_ref_de
_se.SERIES = "Brücke"
setup(band="A2 · EINHEIT 06", audio_json=os.path.join(HERE, "audio_de-a2-einheit-06.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [('A', 'der Schal', 'der schal'), ('B', 'die Tasse', 'die tasse'), ('C', 'die Kette', 'die kette'), ('D', 'die Uhr', 'die uhr'), ('E', 'die Mütze', 'die mütze'), ('F', 'die Handschuhe', 'die handschuhe'), ('G', 'die Tasche', 'die tasche'), ('H', 'der Ring', 'der ring')]
BANK = ['die Handschuhe', 'die Kette', 'die Mütze', 'der Ring', 'der Schal', 'die Tasche', 'die Tasse', 'die Uhr']

SCRIPT = [('Erzählerin', 'Es ist Sonntag auf dem Fischmarkt. Rafael sucht ein Geschenk für seine Mutter. Sie fliegt am Freitag zurück.'), ('Lena', 'Schau mal, der blaue Schal! Gefällt er dir?'), ('Rafael', 'Ja, der gefällt mir sehr. Aber meiner Mutter gefällt Blau nicht.'), ('Lena', 'Und die Tasse mit dem Hafen? Gefällt sie ihr?'), ('Rafael', 'Vielleicht. Aber sie hat schon so viele Tassen.'), ('Verkäufer', 'Guten Morgen! Die Mützen sind aus Wolle. Sehr warm!'), ('Rafael', 'Danke, aber in Brasilien ist es zu warm für eine Mütze.'), ('Lena', 'Sieh mal, die Kette hier. Die ist schön!'), ('Rafael', 'Oh ja! Die passt sehr gut zu ihr. Was kostet sie?'), ('Verkäufer', 'Zwölf Euro. Sie ist aus Glas.'), ('Rafael', 'Gut, die nehme ich.'), ('Verkäufer', 'Entschuldigung, gehört Ihnen die Tasche da?'), ('Rafael', 'Oh! Ja, die gehört mir. Vielen Dank!')]
S3 = ['gefällt', 'der Käse', 'das Mädchen', 'spät', 'die Männer', 'er fährt', 'die Äpfel', 'Das gefällt mir später.']

def _stall(x, y, c, items):
    s = f'<path d="M{x} {y+30}l12-30h176l12 30z" fill="{c}"/><rect x="{x+8}" y="{y+34}" width="184" height="{len(items)*30+8}" fill="#fff" stroke="#7a5a3c" stroke-width="2"/>'
    for i, (n, pr) in enumerate(items):
        s += f'<text x="{x+22}" y="{y+58+i*30}">{n}</text><text x="{x+178}" y="{y+58+i*30}" text-anchor="end" font-weight="700">{pr} €</text>'
    return s

ROOM = ('<svg viewBox="0 0 680 190" style="width:100%;display:block;margin:0 auto"><rect width="680" height="190" fill="#eeebe4"/>'
        '<g font-family="Inter" font-size="14" fill="#111">'
        + _stall(18, 14, "#176074", [("der Schal, rot", 9), ("die Mütze, grau", 7), ("die Handschuhe, blau", 10)])
        + _stall(240, 14, "#bc8a5f", [("die Tasse, weiß", 5), ("das Buch über Hamburg", 8), ("die Teedose, grün", 6)])
        + _stall(462, 14, "#8a3b3b", [("die Kette, rot", 12), ("der Ring, klein", 6), ("die Uhr, schwarz", 25)])
        + '<text x="340" y="176" text-anchor="middle" font-weight="700" fill="#0f4a5a">FLOHMARKT · Du hast 30 €.</text></g></svg>')


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A2 · EINHEIT 06", "Gefällt dir das?", "Geschenke und Meinungen · <b>Der Schal gefällt mir.</b>",
                       [("DU KANNST", "ein Geschenk aussuchen und deine Meinung sagen"),
                        ("SPRACHE", "Gefällt dir die Kette? · Die Tasche gehört mir."),
                        ("AUSSPRACHE", "ä: gefällt, Käse")])
    b.page(f"""{sec(1, "Einstieg: Geschenke", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Dann schreib.", "4 Min.", "06.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Sprich mit der Lehrkraft.", "4 Min.")}
<ol><li>Wem machst du gern Geschenke?</li><li>Was schenkst du oft?</li><li>Welches Geschenk auf Seite 1 findest du schön?</li></ol>""",
    20, """<ol><li>A: Immer mit Artikel nachsprechen lassen. <i>Die Handschuhe</i> ist Plural.</li><li>B: <i>Wem?</i> = para quem? Kurze Antworten reichen.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>Geschenke</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>auf dem Fischmarkt</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Verben mit Dativ</td><td>3</td></tr>
<tr><td>+ Grammatik-Überblick</td><td>–</td><td>zum Nachschlagen</td><td>4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>4 Min.</td><td>ä</td><td>5</td></tr>
<tr><td>5 Üben</td><td>9 Min.</td><td>Pronomen · Sätze · Wortbau</td><td>6</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Flohmarkt</td><td>7</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>8</td></tr></table>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Am Sonntag sind Rafael und Lena auf dem Fischmarkt. Rafaels Mutter fliegt am Freitag zurück, und Rafael sucht ein Geschenk für sie.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Nicht <i>ich gefalle</i>! Die Sache ist das Subjekt: <i>Der Schal gefällt mir</i> (wie <i>o cachecol me agrada</i>).</div>
<div class="box"><h4>RUHIG ANFANGEN</h4>Aktiv nur <i>mir, dir, ihm, ihr</i>. <i>Ihnen</i> und <i>meiner Mutter</i> nur verstehen.</div>
<div class="box"><h4>AUDIO</h4>Track 06.1 Gespräch (langsam und natürlich) · Track 06.2 Wörter · Track 06.3 ä</div>""")

    # Seite 2
    qs = [("Was sucht Rafael?", "ein Geschenk für seine Mutter"), ("Warum kauft er den Schal nicht?", "Blau gefällt ihr nicht."), ("Warum kauft er keine Mütze?", "In Brasilien ist es zu warm."),
          ("Was kauft Rafael?", "die Kette"), ("Was kostet sie?", "zwölf Euro")]
    ql = "".join(f"<li>{q} {A(a, 'min-width:60mm')}</li>" for q, a in qs)
    rf = [("Rafaels Mutter fliegt am Freitag zurück.", "R"), ("Der Schal gefällt Rafael nicht.", "F"), ("Die Kette ist aus Gold.", "F"), ("Die Tasche gehört Rafael.", "R")]
    rt = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:25mm;text-align:center'>{ch(['R', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(rf))
    b.page(f"""{sec(2, "Hören: Ein Geschenk für Mama", "10 Min.")}
<p>Rafael und Lena sind auf dem Fischmarkt.</p>
{audiocard(["06.1 · SLOW", "06.1 · NATURAL"])}
{sub("A", "Hör zu und antworte.", "5 Min.", "06.1 · SLOW")}
<ol style="line-height:1.6">{ql}</ol>
{sub("B", "Hör noch einmal. Richtig (R) oder falsch (F)?", "3 Min.", "06.1 · NATURAL")}
<table style="margin:0">{rt}</table>
{sub("C", "Korrigiere die falschen Sätze.", "2 Min.")}
<div class="wline">{R("Der Schal gefällt Rafael sehr.")}</div><div class="wline">{R("Die Kette ist aus Glas.")}</div>""",
    22, """<ol><li>A: <b>langsame</b> Version. B: <b>natürliche</b> Version.</li><li><i>Das Geschenk</i> = presente. <i>Aus Wolle / aus Glas</i> = de lã / de vidro. <i>Die passt zu ihr</i> = combina com ela.</li></ol>""")

    # Seite 3
    rl = [("Der Ring", ["gefällt", "gefallen"], "gefällt", "mir."), ("Die Handschuhe", ["gefällt", "gefallen"], "gefallen", "mir."),
          ("Ich habe eine Tasche. Sie gehört", ["mir", "ich"], "mir", ""), ("Hast du eine Uhr? Gehört sie", ["dir", "du"], "dir", "?"),
          ("Das ist Jonas. Die Tasse gehört", ["ihm", "ihr"], "ihm", ""), ("Das ist Lena. Der Schal passt", ["ihm", "ihr"], "ihr", "")]
    rll = "".join(f"<li>{s} {ch(o, a)}{(' ' if e and e[0] not in '.?' else '') + (e or '.')}</li>" for s, o, a, e in rl)
    tab = "".join(f"<tr><td><b>{a}</b></td><td><b>{d}</b></td><td>{x}</td></tr>" for a, d, x in [
        ("ich", "mir", "Der Schal gefällt <b>mir</b>."), ("du", "dir", "Gefällt <b>dir</b> der Schal?"),
        ("er", "ihm", "Die Uhr gehört <b>ihm</b>."), ("sie", "ihr", "Die Kette passt <b>ihr</b>.")])
    b.page(f"""{sec(3, "Grammatik: Gefällt dir das?", "10 Min.")}
{sub("A", "Lies die Tabelle. Sprich nach.", "3 Min.")}
<table style="margin:0"><tr><th>Person</th><th>Dativ</th><th>Beispiel</th></tr>{tab}</table>
<div class="box sand"><h4>REGEL</h4><b>Sache</b> + <i>gefällt / gehört / passt</i> + <b>Person im Dativ</b>. Viele Sachen: <i>gefall<b>en</b>, gehör<b>en</b>, pass<b>en</b></i>. Mehr dazu: Seite 4.</div>
{sub("B", "Wähle.", "4 Min.")}
<ol style="line-height:1.6">{rll}</ol>
{sub("C", "Zeig auf die Fotos von Seite 1. Frag und antworte.", "3 Min.")}
<div class="bank">Gefällt dir …? &nbsp;·&nbsp; Ja, der / die / das gefällt mir. &nbsp;·&nbsp; Nein, … gefällt mir nicht. &nbsp;·&nbsp; Gefallen dir die Handschuhe?</div>""",
    18, """<ol><li>A: Auf die Sache und dann auf die Person zeigen.</li><li>C: Zuerst fragt die Lehrkraft, dann der Lernende.</li></ol>""")

    grammar_ref_de.verben_mit_dativ(b)

    # Seite 5
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th><th>Warum?</th></tr>
<tr><td>Ich gefalle den Ring.</td><td><b>Der Ring gefällt mir.</b></td><td>die Sache ist das Subjekt</td></tr>
<tr><td>Die Handschuhe gefällt mir.</td><td><b>Die Handschuhe gefallen mir.</b></td><td>Plural: <i>-en</i></td></tr>
<tr><td>Die Tasche gehört ich.</td><td><b>Die Tasche gehört mir.</b></td><td>Person: Dativ</td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "4 Min.")}
{audiocard(["06.2", "06.3"])}
{sub("A", "Hör zu und sprich nach. ä klingt wie ein offenes e.", "2 Min.", "06.3")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S3)}</div>
{sub("B", "Lies laut: a oder ä?", "2 Min.")}
<div class="bank" style="font-weight:600">der Apfel – die Äpfel &nbsp;·&nbsp; der Mann – die Männer &nbsp;·&nbsp; ich fahre – er fährt &nbsp;·&nbsp; ich gefalle – es gefällt</div>""",
    34, """<ol><li>A: <i>ä</i> ist kurz (<i>gefällt, Männer</i>) oder lang (<i>Käse, spät</i>). Wie das <i>é</i> in <i>café</i>.</li></ol>""")

    # Seite 6
    gp = [("Ich finde den Ring schön. Er gefällt ", "mir", "."), ("Du trägst Größe M. Passt ", "dir", " die Jacke?"),
          ("Herr Schneider hat ein Auto. Es gehört ", "ihm", "."), ("Aylin trinkt gern Tee. Die Tasse gefällt ", "ihr", "."),
          ("Jonas liest gern. Das Buch gefällt ", "ihm", "."), ("Lena mag Rot. Der rote Schal gefällt ", "ihr", ".")]
    gpl = [f'<li value="{i+1}">{a}{A(x, "min-width:12mm")}{z}</li>' for i, (a, x, z) in enumerate(gp)]
    pf = [("Der Schal · gefallen · ich", "Der Schal gefällt mir."), ("Die Uhr · gehören · er", "Die Uhr gehört ihm."),
          ("Die Handschuhe · passen · du (?)", "Passen dir die Handschuhe?")]
    pfl = "".join(f'<li>{q}<div class="wline">{R(a)}</div></li>' for q, a in pf)
    wb = [("die Hand + der Schuh = der", "Handschuh"), ("der Tee + die Tasse = die", "Teetasse"), ("der Geburtstag + s + das Geschenk = das", "Geburtstagsgeschenk")]
    wbl = [f'<li>{a} {A(x, "min-width:44mm")}</li>' for a, x in wb]
    b.page(f"""{sec(5, "Üben", "9 Min.")}
{sub("A", "Ergänze: mir, dir, ihm oder ihr.", "3 Min.")}
<ol>{"".join(gpl)}</ol>
{sub("B", "Schreib Sätze.", "4 Min.")}
<ol>{pfl}</ol>
{sub("C", "Wortbau: ein neues Wort.", "2 Min.")}
<ol>{"".join(wbl)}</ol>
<div class="box"><h4>TIPP</h4>Das <b>letzte</b> Wort gibt den Artikel: <i>die Tasse → die Teetasse</i>.</div>""",
    24, """<ol><li>A: Zuerst fragen: <i>Wer ist die Person? Mann oder Frau?</i></li></ol>""")

    # Seite 7
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Flohmarkt: Such Geschenke für zwei Personen. Die Lehrkraft ist dein Freund.", "7 Min.")}
{ROOM}
<table style="margin:1.5mm 0"><tr><th>Deine Mutter</th><th>Jonas</th><th>Aylin</th></tr><tr><td>mag Rot, trägt gern Schmuck</td><td>liest gern, friert oft</td><td>trinkt gern Tee</td></tr></table>
<div class="two"><div class="box sand" style="margin-top:1mm"><h4>DIE LEHRKRAFT FRAGT</h4>Für wen ist das? · Gefällt dir …? · Passt … zu ihr? · Was kostet das?</div>
<div class="box" style="margin-top:1mm"><h4>SO SAGST DU</h4>Ich kaufe … für … · Das gefällt ihm / ihr bestimmt. · … ist mir zu teuer.</div></div>
{sub("B", "Erzähl: Welches Geschenk gefällt dir? Warum?", "5 Min.")}
<div class="bank">Mir gefällt … · … ist schön / praktisch / warm.</div>""",
    26, """<ol><li>A: Zwei Personen wählen, höchstens 30 €. <i>Der Schmuck</i> = joias, <i>frieren</i> = sentir frio, <i>die Teedose</i> = lata de chá. Danach Rollen tauschen.</li></ol>""")

    # Seite 8
    pc = [("A2 · 04", "Ich kann auf dem Markt einkaufen."), ("A2 · 05", "Ich kann jemandem eine Stadt zeigen."),
          ("A2 · 06", "Ich kann Geschenke nennen."), ("A2 · 06", "Ich kann sagen, was mir gefällt."), ("A2 · 06", "Ich kann sagen, wem etwas gehört.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:18mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>Mein Geschenk (50–75 Wörter).</b> Du kaufst ein Geschenk. Für wen? Was? Warum gefällt es ihm oder ihr?</p>
<div class="bank">Ich kaufe ein Geschenk für … · Er / Sie mag … · … gefällt ihm / ihr bestimmt. · Es kostet …</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    26, """<p>Beispiel: <i>Ich kaufe ein Geschenk für meine Schwester. Sie hat bald Geburtstag. Meine Schwester trinkt gern Kaffee und mag die Farbe Grün. Deshalb kaufe ich eine große grüne Tasse. Die Tasse gefällt ihr bestimmt. Sie kostet nicht viel, nur zwanzig Real. Ich schreibe auch eine schöne Karte. Das gefällt ihr immer sehr.</i><br>Nächste Stunde: Einheit 07, <i>Mit wem fährst du?</i></p>""")

    b.extra("Hörtexte", f"""
{sub("06.1", "Ein Geschenk für Mama (langsam und natürlich)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("06.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("06.3", "ä")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Brücke 06 - Gefällt dir das")
