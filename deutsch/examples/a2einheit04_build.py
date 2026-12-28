# Speak! Brücke A2 - Einheit 04 "Auf dem Markt" (alles auf Deutsch) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
import speak_engine as _se
import grammar_ref_de
_se.SERIES = "Brücke"
setup(band="A2 · EINHEIT 04", audio_json=os.path.join(HERE, "audio_de-a2-einheit-04.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [("A", "die Kiste", "die kiste"), ("B", "die Tüte", "die tüte"), ("C", "die Dose", "die dose"), ("D", "die Waage", "die waage"),
          ("E", "die Flasche", "die flasche"), ("F", "der Becher", "der becher"), ("G", "der Korb", "der korb"), ("H", "das Glas", "das glas")]
BANK = ["der Becher", "die Dose", "die Flasche", "das Glas", "die Kiste", "der Korb", "die Tüte", "die Waage"]

SCRIPT = [("Erzählerin", "Am Freitag geht Rafael auf den Wochenmarkt. Aylin kauft dort für ihr Café ein."),
          ("Aylin", "Hallo Rafael! Kaufst du für deine Mutter ein?"),
          ("Rafael", "Ja. Ich brauche einen guten Käse und ein frisches Brot."),
          ("Verkäufer", "Guten Morgen! Ich habe einen milden Käse aus Holland."),
          ("Rafael", "Schön. Ich nehme 200 Gramm, bitte."),
          ("Aylin", "Schau mal, das sind rote Tomaten. Sie sind sehr lecker."),
          ("Rafael", "Gut. Ein Pfund Tomaten und eine grüne Gurke, bitte."),
          ("Verkäufer", "Möchten Sie auch ein Glas Honig? Das ist ein sehr guter Honig."),
          ("Rafael", "Ja, gern. Und eine Flasche Apfelsaft."),
          ("Verkäufer", "Haben Sie eine Tüte?"),
          ("Rafael", "Nein, aber ich habe einen großen Korb."),
          ("Verkäufer", "Sehr gut. Das macht dann vierzehn Euro fünfzig.")]
S3 = ["die Tüte", "fünf Stück", "frisches Gemüse", "Ich nehme die Tüte.", "und", "die Gurke", "die Butter", "Zum Schluss Kuchen."]

ROOM = """<svg viewBox="0 0 680 290" style="width:100%;display:block;margin:0 auto">
<rect width="680" height="290" fill="#f4efe8"/>
<path d="M30 20h620v34l-31 22-31-22-31 22-31-22-31 22-31-22-31 22-31-22-31 22-31-22-31 22-31-22-31 22-31-22-31 22-31-22-31 22-31-22-31 22-31-22z" fill="#176074"/>
<path d="M45 76v200M635 76v200" stroke="#7a5a3c" stroke-width="8"/><rect x="30" y="185" width="620" height="18" fill="#7a5a3c"/><rect x="30" y="203" width="620" height="72" fill="#d9cbb5"/>
<g fill="#c0392b"><circle cx="90" cy="172" r="13"/><circle cx="117" cy="172" r="13"/><circle cx="144" cy="172" r="13"/><circle cx="103" cy="150" r="13"/><circle cx="131" cy="150" r="13"/></g>
<g stroke="#4f7a52" stroke-width="16" stroke-linecap="round"><path d="M190 176h62M196 158h62M190 140h62"/></g>
<path d="M280 185h80l-10-55z" fill="#e8c766"/><circle cx="318" cy="168" r="5" fill="#d1a93c"/><circle cx="335" cy="176" r="4" fill="#d1a93c"/>
<ellipse cx="420" cy="163" rx="44" ry="24" fill="#c49a6c"/><path d="M398 150l10 20M416 145l10 24M436 148l8 20" stroke="#9a7248" stroke-width="4"/>
<rect x="490" y="135" width="36" height="50" rx="8" fill="#d99a2b"/><rect x="494" y="126" width="28" height="10" fill="#176074"/>
<path d="M560 185v-55l8-12v-20h14v20l8 12v55z" fill="#77acb5"/>
<g font-family="Inter" font-size="17" text-anchor="middle" fill="#0f4a5a" font-weight="700">
<text x="117" y="232">Tomaten</text><text x="117" y="254">1 Pfund 2 €</text><text x="222" y="232">Gurke</text><text x="222" y="254">1 € </text>
<text x="320" y="232">Käse</text><text x="320" y="254">100 g 3 €</text><text x="420" y="232">Brot</text><text x="420" y="254">4 €</text>
<text x="508" y="232">Honig</text><text x="508" y="254">6 €</text><text x="580" y="232">Saft</text><text x="580" y="254">3 €</text></g>
</svg>"""


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A2 · EINHEIT 04", "Auf dem Markt", "Einkaufen, Verpackungen, Mengen · <b>ein guter, eine frische, ein frisches</b>",
                       [("DU KANNST", "auf dem Markt einkaufen und Sachen beschreiben"),
                        ("SPRACHE", "Ich nehme einen guten Käse. · ein Pfund Tomaten · Das macht …"),
                        ("AUSSPRACHE", "u oder ü: und, Tüte")])
    b.page(f"""{sec(1, "Einstieg: Verpackungen", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Dann schreib.", "4 Min.", "04.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Sprich mit der Lehrkraft.", "4 Min.")}
<ol><li>Wo kaufst du ein? Im Supermarkt oder auf dem Markt?</li><li>Was kaufst du oft?</li><li>Was kaufst du in der Flasche, in der Dose, im Glas?</li></ol>""",
    20, """<ol><li>A: <i>das Glas</i> = copo und pote. <i>Die Waage</i> = balança.</li><li>B: Kurze Antworten reichen.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>Verpackungen</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Auf dem Wochenmarkt</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Adjektiv nach <i>ein, eine</i></td><td>3</td></tr>
<tr><td>+ Grammatik-Überblick</td><td>–</td><td>Endungen und Mengen zum Nachschlagen</td><td>4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>4 Min.</td><td>u und ü</td><td>5</td></tr>
<tr><td>5 Üben</td><td>9 Min.</td><td>Endungen · Mengen · Wortbau</td><td>6</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Am Marktstand</td><td>7</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>8</td></tr></table>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafaels Mutter kommt am Wochenende. Am Freitag geht Rafael auf den Wochenmarkt. Dort trifft er Aylin aus dem Bäckerei-Café.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Im Portugiesischen: <i>um queijo bom, uma fruta boa</i>: nach dem Nomen und nur <i>-o/-a</i>. Im Deutschen: <b>vor</b> dem Nomen, mit drei Endungen. Und <i>um quilo <b>de</b> tomates</i> = <i>ein Kilo Tomaten</i> (ohne <i>von</i>).</div>
<div class="box"><h4>RUHIG ANFANGEN</h4>Aktiv nur nach <i>ein, eine, einen</i> (Nominativ und Akkusativ). Nach <i>der, die, das</i> kommt in Einheit 05.</div>
<div class="box"><h4>AUDIO</h4>Track 04.1 Gespräch (langsam und natürlich) · Track 04.2 Wörter · Track 04.3 u und ü</div>""")

    # Seite 2
    qs = [("Wohin geht Rafael?", "auf den Wochenmarkt"), ("Für wen kauft Rafael ein?", "für seine Mutter"), ("Woher kommt der Käse?", "aus Holland"),
          ("Wie viele Tomaten kauft er?", "ein Pfund"), ("Was kostet alles?", "14,50 Euro")]
    ql = "".join(f"<li>{q} {A(a, 'min-width:52mm')}</li>" for q, a in qs)
    rf = [("Aylin kauft für ihr Café ein.", "R"), ("Rafael nimmt 500 Gramm Käse.", "F"), ("Rafael kauft ein Glas Honig.", "R"), ("Rafael hat eine Tüte.", "F")]
    rt = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:25mm;text-align:center'>{ch(['R', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(rf))
    b.page(f"""{sec(2, "Hören: Auf dem Wochenmarkt", "10 Min.")}
<p>Rafael kauft ein. Was braucht er?</p>
{audiocard(["04.1 · SLOW", "04.1 · NATURAL"])}
{sub("A", "Hör zu und antworte.", "5 Min.", "04.1 · SLOW")}
<ol style="line-height:1.6">{ql}</ol>
{sub("B", "Hör noch einmal. Richtig (R) oder falsch (F)?", "3 Min.", "04.1 · NATURAL")}
<table style="margin:0">{rt}</table>
{sub("C", "Korrigiere die falschen Sätze.", "2 Min.")}
<div class="wline">{R("Rafael nimmt 200 Gramm Käse.")}</div><div class="wline">{R("Er hat einen großen Korb.")}</div>""",
    22, """<ol><li>A: <b>langsame</b> Version. B: <b>natürliche</b> Version.</li><li><i>Der Wochenmarkt</i> = a feira. <i>Lecker</i> = gostoso. <i>Das macht …</i> = dá … no total.</li></ol>""")

    # Seite 3
    rl = [("der Käse → ein", ["guter", "gutes"], "guter"), ("das Brot → ein", ["frischer", "frisches"], "frisches"), ("die Gurke → eine", ["grüne", "grünes"], "grüne"),
          ("Ich nehme (der Käse)", ["ein milder", "einen milden"], "einen milden"), ("Ich nehme (das Brot)", ["ein frisches", "einen frischen"], "ein frisches"),
          ("Die Tomaten sind", ["rot", "rote"], "rot")]
    rll = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rl)
    tab = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td></tr>" for a, x, y in [
        ("der", "ein gut<b>er</b> Käse", "ein<b>en</b> gut<b>en</b> Käse"), ("das", "ein frisch<b>es</b> Brot", "ein frisch<b>es</b> Brot"), ("die", "eine grün<b>e</b> Gurke", "eine grün<b>e</b> Gurke")])
    b.page(f"""{sec(3, "Grammatik: ein guter Käse", "10 Min.")}
{sub("A", "Lies die Tabelle. Sprich nach.", "3 Min.")}
<table style="margin:0"><tr><th></th><th>Das ist … (Nominativ)</th><th>Ich nehme … (Akkusativ)</th></tr>{tab}</table>
<div class="box sand"><h4>REGEL</h4>Vor dem Nomen: <i>der</i> → <b>-er</b> (Akkusativ <b>-en</b>), <i>das</i> → <b>-es</b>, <i>die</i> → <b>-e</b>.<br>Nach <i>ist / sind</i>: keine Endung (<i>Der Käse ist gut.</i>). Mehr dazu: Seite 4.</div>
{sub("B", "Wähle.", "4 Min.")}
<ol style="line-height:1.6">{rll}</ol>
{sub("C", "Die Lehrkraft zeigt ein Foto von Seite 1. Du beschreibst.", "3 Min.")}
<div class="bank">Das ist ein großer … / eine kleine … / ein neues … &nbsp;·&nbsp; groß · klein · alt · neu · voll · leer</div>""",
    18, """<ol><li>C: Zuerst fragen: <i>der, das oder die?</i> Dann die Endung.</li></ol>""")

    grammar_ref_de.adjektiv_nach_ein(b)

    # Seite 5
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th><th>Warum?</th></tr>
<tr><td>Ich nehme ein guter Käse.</td><td><b>Ich nehme einen guten Käse.</b></td><td>Akkusativ, <i>der</i></td></tr>
<tr><td>ein Brot frisch</td><td><b>ein frisches Brot</b></td><td>Adjektiv vor dem Nomen</td></tr>
<tr><td>ein Kilo von Kartoffeln</td><td><b>ein Kilo Kartoffeln</b></td><td>Menge ohne <i>von</i></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "4 Min.")}
{audiocard(["04.2", "04.3"])}
{sub("A", "Hör zu und sprich nach. ü: Mund wie bei u, Zunge wie bei i.", "2 Min.", "04.3")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S3)}</div>
{sub("B", "Lies die Paare laut. Die Lehrkraft rät: u oder ü?", "2 Min.")}
<div class="bank" style="font-weight:600">Mutter – Mütter &nbsp;·&nbsp; Bruder – Brüder &nbsp;·&nbsp; vier – für &nbsp;·&nbsp; Kuchen – Küche</div>""",
    34, """<ol><li>A: <i>ü</i> nicht wie <i>iu</i> sprechen. Erst lang <i>iii</i>, dann die Lippen rund machen.</li></ol>""")

    # Seite 6
    gp = [("Das ist ein klein", "er", " Becher. (der)"), ("Das ist eine voll", "e", " Kiste. (die)"), ("Das ist ein leer", "es", " Glas. (das)"),
          ("Ich möchte einen groß", "en", " Korb. (der)"), ("Ich nehme ein frisch", "es", " Brot. (das)"), ("Ich kaufe eine neu", "e", " Waage. (die)")]
    gpl = [f'<li value="{i+1}">{a}{A(x, "min-width:10mm")}{z}</li>' for i, (a, x, z) in enumerate(gp)]
    pf = [("ein · Kilo · Kartoffeln · Ich · nehmen", "Ich nehme ein Kilo Kartoffeln."), ("möchten · ich · Flasche · Saft · eine", "Ich möchte eine Flasche Saft."),
          ("brauchen · Gramm · Käse · Wir · 200", "Wir brauchen 200 Gramm Käse.")]
    pfl = "".join(f'<li>{q}<div class="wline">{R(a)}</div></li>' for q, a in pf)
    wb = [("der Apfel + der Saft = der", "Apfelsaft"), ("die Tomaten + die Suppe = die", "Tomatensuppe"), ("die Woche + der Markt = der", "Wochenmarkt")]
    wbl = [f'<li>{a} {A(x, "min-width:36mm")}</li>' for a, x in wb]
    b.page(f"""{sec(5, "Üben", "9 Min.")}
{sub("A", "Ergänze die Endung: -er, -es, -e, -en.", "3 Min.")}
{twocol(gpl, 3)}
{sub("B", "Schreib Sätze.", "4 Min.")}
<ol>{pfl}</ol>
{sub("C", "Wortbau: ein neues Wort.", "2 Min.")}
<ol>{"".join(wbl)}</ol>
<div class="box"><h4>TIPP</h4>Das <b>letzte</b> Wort gibt den Artikel: <i>der Markt → der Wochenmarkt</i>.</div>""",
    24, """<ol><li>A: Zuerst fragen: <i>Nominativ oder Akkusativ? der, das, die?</i> B: Verb auf Position 2.</li></ol>""")

    # Seite 7
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Am Marktstand. Du kaufst ein, die Lehrkraft verkauft.", "8 Min.")}
{ROOM}
<div class="two"><div class="box sand" style="margin-top:1mm"><h4>DIE LEHRKRAFT SAGT</h4>Guten Morgen! · Was möchten Sie? · Sonst noch etwas? · Das macht … Euro.</div>
<div class="box" style="margin-top:1mm"><h4>SO SAGST DU</h4>Ich möchte … · Ich nehme einen … · Was kostet …? · Das ist alles, danke.</div></div>
{sub("B", "Beschreib drei Sachen auf dem Stand mit einem Adjektiv.", "4 Min.")}
<div class="bank">rot · grün · frisch · klein · groß · teuer · billig</div>""",
    26, """<ol><li>A: Der Lernende hat 20 Euro. Er kauft mindestens drei Sachen. Danach Rollen tauschen.</li>
<li>B: <i>Das ist ein teurer Honig</i> (<i>teuer → teur-</i>), nur wenn es passt.</li></ol>""")

    # Seite 8
    pc = [("A2 · 02", "Ich kann sagen, wo etwas ist und wohin es kommt."), ("A2 · 03", "Ich kann nach einem Ausflug fragen."),
          ("A2 · 04", "Ich kann Verpackungen und Mengen nennen."), ("A2 · 04", "Ich kann Adjektive nach ein und eine benutzen."), ("A2 · 04", "Ich kann auf dem Markt einkaufen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:18mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>Mein Einkauf (50–75 Wörter).</b> Du hast Besuch. Was kaufst du? Wo? Wie viel? Benutze Adjektive.</p>
<div class="bank">Am … gehe ich … · Ich brauche … · Ich kaufe ein Kilo … · Ich nehme auch einen …</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    26, """<p>Beispiel: <i>Am Samstag kommt mein Freund. Ich gehe auf den Markt. Ich brauche ein Kilo Kartoffeln, ein Pfund Tomaten und eine grüne Gurke. Ich kaufe auch ein frisches Brot und einen guten Käse. Dann nehme ich eine Flasche Apfelsaft. Am Abend kochen wir zusammen.</i><br>Nächste Stunde: Einheit 05, <i>Besuch in Hamburg</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("04.1", "Auf dem Wochenmarkt (langsam und natürlich)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("04.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("04.3", "u und ü")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Brücke 04 - Auf dem Markt")
