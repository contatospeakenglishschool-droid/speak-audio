# Speak! Essenziell A1 - Einheit 32 "Im Restaurant" (alles auf Deutsch, für absolute Anfänger; Block 4, Alltag) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 32", audio_json=os.path.join(HERE, "audio_de-a1-einheit-32.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [('A', 'die Suppe', 'die suppe'), ('B', 'die Speisekarte', 'die speisekarte'), ('C', 'das Curry', 'das curry'), ('D', 'die Rechnung', 'die rechnung'), ('E', 'die Pizza', 'die pizza'), ('F', 'das Sushi', 'das sushi'), ('G', 'der Salat', 'der salat'), ('H', 'die Lasagne', 'die lasagne')]
BANK = ['das Curry', 'die Lasagne', 'die Pizza', 'die Rechnung', 'der Salat', 'die Speisekarte', 'die Suppe', 'das Sushi']

SCRIPT = [('Erzählerin', 'Dialog eins. Im Restaurant.'), ('Kellner', 'Guten Abend. Hier ist die Speisekarte.'), ('Lena', 'Danke. Ich hätte gern eine Pizza, bitte.'), ('Rafael', 'Und ich hätte gern ein Curry.'), ('Kellner', 'Scharf oder nicht scharf?'), ('Rafael', 'Nicht scharf, bitte. Und kein Fleisch.'), ('Kellner', 'Und zu trinken?'), ('Lena', 'Ein Wasser, bitte.'), ('Rafael', 'Für mich eine Apfelschorle.'), ('Erzählerin', 'Dialog zwei. Die Rechnung.'), ('Kellner', 'Hat es geschmeckt?'), ('Rafael', 'Ja, sehr gut. Aber jetzt habe ich keinen Hunger mehr.'), ('Lena', 'Die Rechnung, bitte.'), ('Kellner', 'Zusammen oder getrennt?'), ('Rafael', 'Zusammen. Heute zahle ich.'), ('Kellner', 'Das macht zweiunddreißig Euro.'), ('Rafael', 'Fünfunddreißig. Stimmt so.')]
S3 = ['Die Speisekarte, bitte.', 'Ich hätte gern eine Suppe.', 'Ich hätte gern einen Salat.', 'Ich esse kein Fleisch.', 'Nicht scharf, bitte.', 'Die Rechnung, bitte.', 'Zusammen oder getrennt?', 'Stimmt so.']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 32", "Im Restaurant", "Bestellen und bezahlen · Essen aus aller Welt",
                       [("DU KANNST", "im Restaurant bestellen und bezahlen"),
                        ("SPRACHE", "Ich hätte gern … · kein und nicht · Die Rechnung, bitte."),
                        ("AUSSPRACHE", "ä wie in hätte · sch wie in scharf")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ gern ☐ nicht gern</span></td>' for w in ["italienisch", "japanisch", "indisch", "mexikanisch"])
    b.page(f"""{sec(1, "Einstieg: Essen aus aller Welt", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "32.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Was isst du gern? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 32.2 (Seite 4).</li>
<li>B: <i>Ich esse gern italienisch. Ich esse nicht gern indisch.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Restaurant</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>bestellen, bezahlen</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>ich hätte gern · kein, nicht</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>ä, sch</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>kein/nicht, Gespräch ordnen</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Speisekarte · Rollenspiel</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>BLOCK 4: A1 IM ALLTAG</h4>Keine neue große Grammatik: <i>kein, nicht</i> und der Akkusativ kommen wieder. <i>Ich hätte gern, Hat es geschmeckt?, Stimmt so</i> als ganze Sätze lernen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael und Lena essen in einem Restaurant: Pizza und Curry ohne Fleisch. Heute zahlt Rafael und gibt Trinkgeld.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4><b>Ich habe keinen Hunger</b> (nicht <i>nicht Hunger</i>). <b>Trinkgeld:</b> etwa 5–10 %; man sagt beim Bezahlen die Summe oder <i>Stimmt so</i>. <i>Ich will …</i> klingt unhöflich: besser <i>Ich hätte gern …</i></div>
<div class="box"><h4>AUDIO</h4>Track 32.1 Im Restaurant (langsam und natürlich) · Track 32.2 Wörter · Track 32.3 Sätze</div>""")

    # Seite 2
    gr = [("Lena möchte …", ["eine Pizza", "eine Suppe"], "eine Pizza"), ("Rafaels Curry ist …", ["scharf", "nicht scharf"], "nicht scharf"), ("Heute zahlt …", ["Lena", "Rafael"], "Rafael")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich hätte", "gern", " eine Pizza."), ("Nicht", "scharf", ", bitte."), ("Und kein", "Fleisch", "."),
          ("Die", "Rechnung", ", bitte."), ("Zusammen oder", "getrennt", "?"), ("Fünfunddreißig.", "Stimmt", " so.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Ein Abend im Restaurant", "10 Min.")}
<p>Rafael und Lena haben Hunger. Was essen sie?</p>
{audiocard(["32.1 · SLOW", "32.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "32.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "32.1 · NATURAL")}
<div class="bank">Fleisch · gern · getrennt · Rechnung · scharf · Stimmt</div>
{twocol(gl, 4)}
{sub("C", "Lies die Gespräche mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Gespräch stoppen.</li>
<li>C: Mit dem Hörtext auf der letzten Seite; der Lernende liest Rafael.</li></ol>""")

    # Seite 3
    hg = "".join(f"<tr><td>{g}</td><td><b>{a}</b></td></tr>" for g, a in [("der Salat", "Ich hätte gern einen Salat."), ("das Curry", "Ich hätte gern ein Curry."), ("die Suppe", "Ich hätte gern eine Suppe.")])
    kn = "".join(f"<tr><td><b>{k}</b></td><td>{e}</td></tr>" for k, e in [("kein, keinen, keine", "Ich esse <b>kein</b> Fleisch. Ich habe <b>keinen</b> Hunger."), ("nicht", "Das ist <b>nicht</b> scharf. Ich trinke <b>nicht</b>.")])
    chk = [("Ich esse", ["kein", "nicht"], "kein", "Fleisch."), ("Die Suppe ist", ["keine", "nicht"], "nicht", "warm."), ("Ich habe", ["keinen", "nicht"], "keinen", "Hunger."),
           ("Ich komme heute", ["kein", "nicht"], "nicht", "."), ("Ich hätte gern", ["ein", "einen"], "einen", "Salat.")]
    cl = "".join(f'<li>{s} {ch(o, a)}{"" if c == "." else " "}{c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Ich hätte gern · kein, nicht", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<table style="margin:0"><tr><th style="width:30%">Wort</th><th>Höflich bestellen</th></tr>{hg}</table>
<table style="margin:2mm 0 0"><tr><th style="width:30%">Verneinung</th><th>Beispiele</th></tr>{kn}</table>
<div class="box" style="margin-top:2mm"><h4>REGELN</h4><b>kein</b> steht vor einem <b>Nomen</b> (wie <i>ein</i>: der → <b>keinen</b>). <b>nicht</b> steht bei <b>Verb</b> oder <b>Adjektiv</b>.</div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Was isst oder trinkst du nicht?", "3 Min.")}
<div class="two"><div class="wline">Ich esse kein {R("Fleisch.")}</div><div class="wline">Ich trinke nicht gern {R("Kaffee.")}</div></div>""",
    30, """<ol><li>A: Nach dem Nomen fragen: <i>der, das oder die?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich habe nicht Hunger.</td><td><b>Ich habe keinen Hunger.</b></td></tr>
<tr><td>Das ist kein scharf.</td><td><b>Das ist nicht scharf.</b></td></tr>
<tr><td>Ich will die Rechnung.</td><td><b>Die Rechnung, bitte.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["32.2", "32.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "32.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "32.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>LAUTE</h4><b>ä</b>: <i>h<b>ä</b>tte, K<b>ä</b>se</i> &nbsp;·&nbsp; <b>sch</b>: <i><b>sch</b>arf, ge<b>sch</b>meckt</i> &nbsp;·&nbsp; <b>st</b> = scht: <i><b>St</b>immt so</i></div>""",
    36, """<ol><li><i>ä</i> wie offenes <i>e</i> (<i>pé</i>).</li></ol>""")

    # Seite 5
    od1 = [("Ich hätte gern eine Suppe.", "2"), ("Guten Abend. Was möchten Sie?", "1"), ("Ein Wasser, bitte.", "4"), ("Gern. Und zu trinken?", "3"), ("Kommt sofort!", "5")]
    o1 = "".join(f'<tr><td style="width:14mm;text-align:center">{A(n, "min-width:8mm")}</td><td>{s}</td></tr>' for s, n in od1)
    od = [("hätte / ich / gern / einen Salat", "Ich hätte gern einen Salat."), ("esse / kein / ich / Fleisch", "Ich esse kein Fleisch.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Du möchtest bezahlen.", ["Die Rechnung, bitte.", "Die Speisekarte, bitte."], "Die Rechnung, bitte."),
          ("Der Kellner fragt: Zusammen oder getrennt? Du zahlst nur dein Essen.", ["Zusammen.", "Getrennt."], "Getrennt."),
          ("Das Essen ist sehr gut.", ["Es schmeckt sehr gut!", "Ich habe keinen Hunger."], "Es schmeckt sehr gut!")]
    cpl = "".join(f'<li>{a} → {ch(o, x)}</li>' for a, o, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ordne das Gespräch. Schreib 1–5.", "3 Min.")}
<table style="margin:0">{o1}</table>
{sub("B", "Ordne die Wörter.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Was sagst du?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Danach das Gespräch zu zweit laut lesen.</li></ol>""")

    # Seite 6
    menu = "".join(f"<tr><td style='width:60%'><b>{a}</b></td><td>{p}</td></tr>" for a, p in [("Gemüsesuppe", "5,50 €"), ("Griechischer Salat", "8,90 €"), ("Pizza Margherita", "9,50 €"), ("Lasagne mit Fleisch", "11,00 €"), ("Gemüsecurry mit Reis", "12,00 €"), ("Sushi-Teller", "14,50 €"), ("Wasser · Apfelschorle", "2,50 € · 3,00 €")])
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Lies die Speisekarte. Frag und antworte: Was kostet …?", "3 Min.")}
<table style="margin:0"><tr><th>Speisekarte (Beispielpreise)</th><th>Preis</th></tr>{menu}</table>
{sub("B", "Im Restaurant. Spiel mit der Lehrkraft.", "6 Min.")}
<div class="two"><div class="msg"><b>Gast</b><br>Bestell ein Essen und ein Getränk.<br>Sag, was du nicht isst.<br>Bitte um die Rechnung.</div>
<div class="msg"><b>Kellner oder Kellnerin</b><br>Guten Abend. Was möchten Sie?<br>Und zu trinken?<br>Zusammen oder getrennt?</div></div>
<div class="bank" style="margin-top:3mm">Ich hätte gern … · Ich esse kein … · Nicht scharf, bitte. · Die Rechnung, bitte. · Stimmt so.</div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Was ist dein Lieblingsessen?</li><li>Gehst du oft ins Restaurant?</li><li>Was isst du nicht gern?</li></ol>""",
    22, """<ol><li>B: Erst spielst du den Kellner, dann Rollen tauschen. Mit Trinkgeld bezahlen.</li></ol>""")

    # Seite 7
    pc = [("Einheit 30", "Ich kann sagen, was ich brauche."), ("Einheit 31", "Ich kann eine Fahrkarte kaufen."),
          ("Einheit 32", "Ich kann höflich bestellen."), ("Einheit 32", "Ich kann sagen, was ich nicht esse."), ("Einheit 32", "Ich kann bezahlen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Mein Essen.</b> Was isst du gern? Was isst du nicht? (3–4 Sätze)</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Ein Gespräch.</b> Schreib ein kurzes Gespräch im Restaurant.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Beispiel: <i>Ich esse gern Pizza. Ich esse kein Fleisch. Ich trinke nicht gern Cola.</i><br>Nächste Stunde: Mein Tag.</p>""")

    b.extra("Hörtexte", f"""
{sub("32.1", "Im Restaurant (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("32.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("32.3", "Sätze")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 32 - Im Restaurant")
