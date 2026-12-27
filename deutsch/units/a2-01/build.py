# Speak! Brücke A2 - Einheit 01 "Meine Familie früher" (alles auf Deutsch) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
import speak_engine as _se
import grammar_ref_de
_se.SERIES = "Brücke"
setup(band="A2 · EINHEIT 01", audio_json=os.path.join(HERE, "audio_de-a2-einheit-01.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [("A", "der Koch", "der koch"), ("B", "die Ärztin", "die ärztin"), ("C", "der Mechaniker", "der mechaniker"), ("D", "der Bauer", "der bauer"),
          ("E", "die Verkäuferin", "die verkäuferin"), ("F", "die Großeltern", "die großeltern"), ("G", "der Bäcker", "der bäcker"), ("H", "die Lehrerin", "die lehrerin")]
BANK = ["die Ärztin", "der Bäcker", "der Bauer", "die Großeltern", "der Koch", "die Lehrerin", "der Mechaniker", "die Verkäuferin"]

SCRIPT = [("Erzählerin", "Rafaels Mutter kommt bald nach Hamburg. Rafael, Lena und Katrin sehen alte Fotos."),
          ("Rafael", "Schaut mal, das ist unser Haus in Curitiba."),
          ("Lena", "Schön! Und wer ist das? Eure Großeltern?"),
          ("Rafael", "Ja. Unser Großvater war Bauer. Er hatte einen Garten."),
          ("Katrin", "Und eure Mutter? Was war sie von Beruf?"),
          ("Rafael", "Sie war Lehrerin. Sie hat dreißig Jahre in einer Schule gearbeitet."),
          ("Lena", "Unsere Mutter war Ärztin. Sie hatte wenig Zeit."),
          ("Katrin", "Aber unser Vater hat jeden Abend gekocht. Er war Koch."),
          ("Rafael", "Und wo habt ihr früher gewohnt?"),
          ("Lena", "Wir haben in Lübeck gewohnt. Dann sind wir nach Hamburg gezogen."),
          ("Rafael", "Meine Mutter kommt in zwei Wochen. Dann könnt ihr sie kennenlernen!"),
          ("Katrin", "Super! Und wir zeigen ihr unsere Stadt.")]
S3 = ["unser Haus", "unsere Mutter", "euer Vater", "eure Eltern", "der Lehrer", "die Lehrerin", "Er war Bäcker.", "Wir haben dort gewohnt."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A2 · EINHEIT 01", "Meine Familie früher", "Familie und Berufe · <b>unser, euer · war, hatte · Perfekt</b>",
                       [("DU KANNST", "über deine Familie und ihre Berufe früher sprechen"),
                        ("SPRACHE", "unser Vater · eure Mutter · Sie war … · Er hat gearbeitet."),
                        ("AUSSPRACHE", "-er und -e am Ende: unser, unsere")])
    b.page(f"""{sec(1, "Einstieg: Familie und Berufe", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Dann schreib.", "4 Min.", "01.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Sprich mit der Lehrkraft.", "4 Min.")}
<ol><li>Was bist du von Beruf? Und deine Eltern?</li><li>Was waren deine Großeltern von Beruf?</li><li>Welchen Beruf findest du interessant?</li></ol>""",
    20, """<ol><li>A: <i>die Großeltern</i> = Großvater + Großmutter (nur Plural). Bei Berufen ohne Artikel: <i>Sie ist Ärztin.</i></li>
<li>B: Kurze Antworten reichen. Fehler noch nicht korrigieren.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>Familie und Berufe</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Alte Fotos</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>unser, euer · war, hatte · Perfekt</i></td><td>3</td></tr>
<tr><td>+ Grammatik-Überblick</td><td>–</td><td>Possessivartikel und Vergangenheit zum Nachschlagen</td><td>4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>4 Min.</td><td>-er und -e am Ende</td><td>5</td></tr>
<tr><td>5 Üben</td><td>9 Min.</td><td>Possessivartikel · Perfekt · Wortbau</td><td>6</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Familien-Interview</td><td>7</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>8</td></tr></table>
<div class="box sand"><h4>DIE GESCHICHTE: A2 BEGINNT</h4>Rafael wohnt in Altona und sucht bald eine neue Wohnung. In zwei Wochen besucht ihn seine Mutter Ana. Er zeigt Lena und ihrer Schwester Katrin alte Familienfotos.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4><b>Nosso / nossa</b> richtet sich auch nach dem Wort: <i>unser Vater, unsere Mutter</i>. <i>Vocês</i> = <b>ihr</b>, also <b>euer / eure</b> (nicht <i>Ihr</i>, das ist formell). Im Portugiesischen gibt es nur <i>ter</i>; im Deutschen Perfekt mit <b>haben</b> oder <b>sein</b>.</div>
<div class="box"><h4>ZUM START IN A2</h4>Perfekt und <i>war / hatte</i> kennt der Lernende aus A1: hier nur wiederholen. Neu sind <b>unser</b> und <b>euer</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 01.1 Gespräch (langsam und natürlich) · Track 01.2 Wörter · Track 01.3 -er und -e</div>""")

    # Seite 2
    qs = [("Was zeigt Rafael?", "alte Familienfotos"), ("Was war Rafaels Großvater von Beruf?", "Bauer"), ("Wo hat Rafaels Mutter gearbeitet?", "in einer Schule"),
          ("Was war Lenas und Katrins Vater von Beruf?", "Koch"), ("Wann kommt Rafaels Mutter?", "in zwei Wochen")]
    ql = "".join(f"<li>{q} {A(a, 'min-width:50mm')}</li>" for q, a in qs)
    rf = [("Rafaels Familie hatte ein Haus in Curitiba.", "R"), ("Lenas Mutter war Lehrerin.", "F"), ("Lenas Mutter hatte viel Zeit.", "F"), ("Lena und Katrin haben in Lübeck gewohnt.", "R")]
    rt = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:25mm;text-align:center'>{ch(['R', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(rf))
    b.page(f"""{sec(2, "Hören: Alte Fotos", "10 Min.")}
<p>Rafael, Lena und Katrin trinken Kaffee. Wie waren ihre Familien früher?</p>
{audiocard(["01.1 · SLOW", "01.1 · NATURAL"])}
{sub("A", "Hör zu und antworte.", "5 Min.", "01.1 · SLOW")}
<ol style="line-height:1.6">{ql}</ol>
{sub("B", "Hör noch einmal. Richtig (R) oder falsch (F)?", "3 Min.", "01.1 · NATURAL")}
<table style="margin:0">{rt}</table>
{sub("C", "Korrigiere die falschen Sätze.", "2 Min.")}
<div class="wline">{R("Lenas Mutter war Ärztin.")}</div><div class="wline">{R("Sie hatte wenig Zeit.")}</div>""",
    22, """<ol><li>A: <b>langsame</b> Version. B: <b>natürliche</b> Version.</li><li><i>Schaut mal!</i> = Seht her. <i>Zeigen</i> = mostrar (mit der Hand erklären).</li></ol>""")

    # Seite 3
    rl = [("<i>unser</i> = von", ["mir und dir / uns", "euch"], "mir und dir / uns"), ("<i>euer</i> = von", ["uns", "euch"], "euch"),
          ("Bei <i>die Mutter</i> sagt man", ["unser", "unsere"], "unsere"), ("Bei <i>der Vater</i> sagt man", ["euer", "eure"], "euer"),
          ("Mit <i>sein</i> und <i>haben</i> sagt man meistens", ["war, hatte", "Perfekt"], "war, hatte"), ("<i>ziehen</i> (nach Hamburg) hat das Perfekt mit", ["haben", "sein"], "sein")]
    rll = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rl)
    tab = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td></tr>" for a, x, y in [
        ("der Vater", "unser Vater", "euer Vater"), ("das Haus", "unser Haus", "euer Haus"), ("die Mutter", "unsere Mutter", "eure Mutter"), ("die Eltern (Pl.)", "unsere Eltern", "eure Eltern")])
    b.page(f"""{sec(3, "Grammatik: unser, euer · war, hatte, Perfekt", "10 Min.")}
{sub("A", "Lies die Sätze aus dem Gespräch.", "2 Min.")}
<div class="box" style="margin-top:1mm;line-height:1.6">1. Das ist <b>unser</b> Haus. &nbsp; 2. <b>Eure</b> Großeltern? &nbsp; 3. <b>Unsere</b> Mutter <b>war</b> Ärztin. &nbsp; 4. Sie <b>hatte</b> wenig Zeit.<br>
5. <b>Unser</b> Vater <b>hat</b> jeden Abend <b>gekocht</b>. &nbsp; 6. Dann <b>sind</b> wir nach Hamburg <b>gezogen</b>.</div>
{sub("B", "Wähle.", "5 Min.")}
<ol style="line-height:1.6">{rll}</ol>
{sub("C", "Lies die Tabelle. Sprich nach.", "3 Min.")}
<table style="margin:0"><tr><th></th><th>wir</th><th>ihr</th></tr>{tab}</table>
<div class="box sand"><h4>REGEL</h4>wir → <b>unser</b> · ihr → <b>euer</b>. Bei <b>die</b> und im Plural mit <b>-e</b>: <i>unsere, eure</i>. Mehr dazu: Seite 4.</div>""",
    18, """<ol><li>B: Die Lernenden zeigen mit der Hand: <i>wir</i> (ich + andere), <i>ihr</i> (du + andere).</li></ol>""")

    grammar_ref_de.possessiv_und_vergangenheit(b)

    # Seite 5
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th><th>Warum?</th></tr>
<tr><td>Unser Mutter war Lehrerin.</td><td><b>Unsere Mutter war Lehrerin.</b></td><td><i>die</i> Mutter → -e</td></tr>
<tr><td>Er war ein Koch.</td><td><b>Er war Koch.</b></td><td>Beruf ohne Artikel</td></tr>
<tr><td>Wir haben nach Hamburg gezogen.</td><td><b>Wir sind nach Hamburg gezogen.</b></td><td>von A nach B: <i>sein</i></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "4 Min.")}
{audiocard(["01.2", "01.3"])}
{sub("A", "Hör zu und sprich nach. -er klingt fast wie a, -e ist kurz und schwach.", "2 Min.", "01.3")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S3)}</div>
{sub("B", "Lies die Paare laut. Die Lehrkraft rät: -er oder -e?", "2 Min.")}
<div class="bank" style="font-weight:600">unser – unsere &nbsp;·&nbsp; euer – eure &nbsp;·&nbsp; Lehrer – Lehre &nbsp;·&nbsp; bitter – bitte</div>""",
    34, """<ol><li>A: <i>-er</i> [ɐ] wie in <i>unser</i>: kein r rollen. <i>-e</i> [ə] wie in <i>unsere</i>.</li></ol>""")

    # Seite 6
    gp = [("Wir haben ein Haus. ", "Unser", " Haus ist alt."), ("Wir haben eine Oma. ", "Unsere", " Oma war Bäckerin."), ("Ihr habt einen Vater. Wie heißt ", "euer", " Vater?"),
          ("Ihr habt eine Tante. Ist ", "eure", " Tante Ärztin?"), ("Wir haben Eltern. ", "Unsere", " Eltern wohnen in Curitiba."), ("Ihr habt ein Auto. Wo ist ", "euer", " Auto?")]
    gpl = [f'<li value="{i+1}">{a}{A(x, "min-width:16mm")}{z}</li>' for i, (a, x, z) in enumerate(gp)]
    pf = [("Meine Oma · als Verkäuferin · arbeiten", "Meine Oma hat als Verkäuferin gearbeitet."), ("Wir · in Curitiba · wohnen", "Wir haben in Curitiba gewohnt."),
          ("Ich · nach Deutschland · kommen", "Ich bin nach Deutschland gekommen.")]
    pfl = "".join(f'<li>{q}<div class="wline">{R(a)}</div></li>' for q, a in pf)
    wb = [("der Lehrer → die", "Lehrerin"), ("der Arzt → die", "Ärztin"), ("der Koch → die", "Köchin"), ("der Bäcker → die", "Bäckerin")]
    wbl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")}</li>' for i, (a, x) in enumerate(wb)]
    b.page(f"""{sec(5, "Üben", "9 Min.")}
{sub("A", "Ergänze: unser, unsere, euer, eure.", "3 Min.")}
{twocol(gpl, 4)}
{sub("B", "Schreib Sätze im Perfekt.", "4 Min.")}
<ol>{pfl}</ol>
{sub("C", "Wortbau: männlich und weiblich.", "2 Min.")}
{twocol(wbl, 3)}
<div class="box"><h4>TIPP</h4>Weiblich: <b>+ in</b>. Oft mit Umlaut: <i>Arzt → Ärztin, Koch → Köchin, Bauer → Bäuerin</i>.</div>""",
    24, """<ol><li>A: Zuerst fragen: <i>der, das oder die?</i> B: <i>kommen</i> mit <b>sein</b>.</li></ol>""")

    # Seite 7
    ul = "Was war dein Vater / deine Mutter von Beruf? · Wo habt ihr früher gewohnt? · Was habt ihr am Wochenende gemacht? · Hattet ihr ein Haustier? · Wart ihr oft bei den Großeltern?"
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Familien-Interview. Die Lehrkraft fragt, du antwortest. Dann fragst du.", "7 Min.")}
<div class="box sand"><h4>FRAGEN</h4>{ul}</div>
<div class="two"><div class="box" style="margin-top:1mm"><h4>SO ANTWORTEST DU</h4>Unser Vater war … · Unsere Mutter hat als … gearbeitet. · Wir haben in … gewohnt. · Am Wochenende haben wir …</div>
<div class="box" style="margin-top:1mm"><h4>NACHFRAGEN</h4>Und eure Großeltern? · Wirklich? · Wie war das? · Was hat dir gefallen?</div></div>
{sub("B", "Zeig ein Familienfoto (oder beschreib es). Erzähl 5 Sätze.", "5 Min.")}
<div class="bank">Das ist unser … · Früher … · Er / Sie war … · Wir hatten … · Wir haben … ge…t.</div>""",
    26, """<ol><li>A: Für <i>ihr</i>-Fragen spricht der Lernende für sich und die Geschwister (<i>wir</i>). Ohne Geschwister: <i>meine Familie und ich</i>.</li>
<li>Fehler notieren und am Ende korrigieren (nur <i>unser/euer</i> und Perfekt).</li></ol>""")

    # Seite 8
    pc = [("A1", "Ich kann über meinen Tag sprechen."), ("A2 · 01", "Ich kann Berufe in der Familie nennen."), ("A2 · 01", "Ich kann unser und euer benutzen."),
          ("A2 · 01", "Ich kann mit war, hatte und Perfekt über früher sprechen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:18mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>Meine Familie früher (50–75 Wörter).</b> Schreib über deine Familie: Wo habt ihr gewohnt? Was waren deine Eltern oder Großeltern von Beruf? Was habt ihr zusammen gemacht?</p>
<div class="bank">Unsere Familie … · Früher haben wir … · Meine Mutter war … · Mein Opa hat als … gearbeitet.</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    18, """<p>Beispiel: <i>Früher haben wir in Recife gewohnt. Unser Haus war klein, aber schön. Meine Mutter war Verkäuferin und mein Vater hat als Mechaniker gearbeitet. Mein Opa war Bäcker.</i><br>Nächste Stunde: Einheit 02, <i>Wohin mit dem Sofa?</i></p>""")

    b.extra("Hörtexte", f"""
{sub("01.1", "Alte Fotos (langsam und natürlich)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("01.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("01.3", "-er und -e")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Brücke 01 - Meine Familie früher")
