# Speak! Essenziell A1 - Einheit 11 "Essen und Trinken" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L9) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 11", audio_json=os.path.join(HERE, "audio_de-a1-einheit-11.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "die Suppe", "die suppe"), ("B", "der Apfel", "der apfel"), ("C", "der Fisch", "der fisch"), ("D", "das Brot", "das brot"),
          ("E", "der Käse", "der käse"), ("F", "das Ei", "das ei"), ("G", "der Kaffee", "der kaffee"), ("H", "der Salat", "der salat")]
BANK = ["der Apfel", "das Brot", "das Ei", "der Fisch", "der Kaffee", "der Käse", "der Salat", "die Suppe"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Café, am Morgen."), ("Aylin", "Guten Morgen, Rafael! Was möchtest du?"),
          ("Rafael", "Ich möchte einen Kaffee und ein Brot, bitte."), ("Aylin", "Mit Käse?"), ("Rafael", "Ja, gern. Ich mag Käse."),
          ("Erzählerin", "Dialog zwei. In der Kantine."), ("Lena", "Was isst du, Rafael?"), ("Rafael", "Ich esse Fisch und Salat. Ich mag Fisch. Und du?"),
          ("Lena", "Ich esse eine Suppe. Ich mag keinen Fisch."),
          ("Erzählerin", "Dialog drei. Im Restaurant."), ("Kellner", "Guten Abend! Was möchten Sie?"), ("Jonas", "Ich möchte eine Pizza und einen Apfelsaft, bitte."),
          ("Rafael", "Und ich möchte die Tomatensuppe und ein Wasser."), ("Kellner", "Gern.")]
S112 = BANK
S113 = ["Ich mag Käse.", "Ich mag keinen Fisch.", "Magst du Salat?", "Ich möchte einen Kaffee, bitte.", "Was möchten Sie?", "Was isst du?", "der Apfel, der Saft, der Apfelsaft"]
MENU = [("Tomatensuppe", 6), ("Salat mit Ei", 8), ("Pizza Margherita", 10), ("Fisch mit Reis", 15), ("Apfelsaft", 3), ("Wasser", 3), ("Kaffee", 3)]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 11", "Essen und Trinken", "Lebensmittel · mögen · ich möchte · im Restaurant",
                       [("DU KANNST", "sagen, was du magst, und im Café oder Restaurant bestellen"),
                        ("SPRACHE", "ich mag / du magst · ich möchte + einen / eine / ein · essen: du isst · Apfel + Saft = Apfelsaft"),
                        ("AUSSPRACHE", "ä wie in Käse · ö wie in möchte · Akzent in langen Wörtern")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ Ich mag … ☐ Ich mag kein …</span></td>' for w in ["Fisch", "Käse", "Salat", "Kaffee"])
    b.page(f"""{sec(1, "Einstieg: Essen und Trinken", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "11.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 11.2 (Seite 4). Fast alle Wörter sind <i>der</i>-Wörter (wichtig für <i>einen</i> beim Bestellen). Wiederholung zuerst: <i>Hast du am Samstag Zeit? Um wie viel Uhr?</i></li>
<li>B: Nur nachsprechen: <i>Ich mag Fisch. / Ich mag keinen Fisch.</i> <i>kein</i> kennt der Lernende aus Einheit 06–07.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Lebensmittel mit Fotos · Was magst du?</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Café, Kantine, Restaurant: drei kurze Dialoge</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>mögen</i> · <i>ich möchte</i> · <i>essen</i> · Komposita</td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Essen und Sätze · ä · ö · Akzent</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>mag / möchte, ordnen, Komposita</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Im Restaurant: bestellen mit der Speisekarte</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu sind zwei Verben: <b>mögen</b> (was man allgemein gern isst oder trinkt) und <b>ich möchte</b> (bestellen, jetzt). Dazu <i>essen</i> mit Vokalwechsel (<i>du isst</i>) und zusammengesetzte Nomen (<i>der Apfelsaft</i>). Der Akkusativ aus Einheit 07 kommt wieder: <i>Ich möchte <b>einen</b> Kaffee.</i></div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Am Morgen bestellt Rafael bei Aylin einen Kaffee und ein Brot mit Käse. Mittags in der Kantine isst er Fisch und Salat – Lena mag keinen Fisch. Am Abend gehen Rafael und Jonas ins Restaurant: Pizza, Tomatensuppe, Apfelsaft und Wasser.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Beim Bestellen nicht <i>Ich mag einen Kaffee</i> (= gosto de café), sondern <b>Ich möchte einen Kaffee</b> (= eu gostaria de / quero). <i>Ich möchte ein Kaffee</i> ✗ → <b>einen</b> (der Kaffee). Und <i>du esst</i> ✗ → <b>du isst</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 11.1 Drei Dialoge (langsam und natürlich) · Track 11.2 Essen und Trinken · Track 11.3 Sätze</div>""")

    # Seite 2
    gr = [("Am Morgen bestellt Rafael …", ["einen Tee", "einen Kaffee"], "einen Kaffee"), ("Lena mag …", ["Fisch", "keinen Fisch"], "keinen Fisch"), ("Jonas möchte …", ["eine Pizza", "eine Suppe"], "eine Pizza")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Was", "möchtest", " du?"), ("Ich möchte", "einen", " Kaffee und ein Brot."), ("Ja, gern. Ich", "mag", " Käse."),
          ("Was", "isst", " du, Rafael?"), ("Ich mag", "keinen", " Fisch."), ("Ich möchte eine Pizza und einen", "Apfelsaft", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Was möchtest du?", "10 Min.")}
<p>Ein Tag mit Essen: am Morgen im Café, mittags in der Kantine, am Abend im Restaurant.</p>
{audiocard(["11.1 · SLOW", "11.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "11.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "11.1 · NATURAL")}
<div class="bank">Apfelsaft · einen · isst · keinen · mag · möchtest</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>die Kantine</i> = Restaurant in der Firma. <i>die Pizza, das Wasser, die Tomatensuppe</i> sind leicht zu verstehen.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Der Lernende ist Rafael, dann Jonas, dann der Kellner.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("ich", "mag", "möchte", "esse"), ("du", "magst", "möchtest", "<b>isst</b>"), ("Sie", "mögen", "möchten", "essen")]
    tv = "".join(f"<tr><td>{p}</td><td>{a}</td><td>{m}</td><td>{e}</td></tr>" for p, a, m, e in vb)
    chk = [("Im Restaurant: Ich", ["mag", "möchte"], "möchte", "eine Suppe, bitte."), ("Allgemein: Ich", ["mag", "möchte"], "mag", "Fisch."),
           ("Ich möchte", ["ein", "einen"], "einen", "Kaffee."), ("Was", ["esst", "isst"], "isst", "du?"), ("Apfel + Saft =", ["der Apfelsaft", "das Apfelsaft"], "der Apfelsaft", "")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: mögen · ich möchte · essen", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>mögen</th><th>möchten</th><th>essen</th></tr>{tv}</table>
<p class="small" style="margin-top:1mm">Ich <b>mag</b> Käse. (allgemein) · Ich <b>möchte</b> einen Kaffee, bitte. (jetzt, bestellen) · Was <b>isst</b> du?</p></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>mögen</b> = etwas allgemein gern essen / trinken. &nbsp;·&nbsp; <b>ich möchte</b> = höflich bestellen. &nbsp;·&nbsp; Nach beiden: Akkusativ (<i>einen Kaffee, keinen Fisch</i>). &nbsp;·&nbsp; <b>essen</b>: du <b>isst</b>. &nbsp;·&nbsp; Zusammengesetzte Nomen: der Artikel kommt vom <b>letzten</b> Wort: der Apfel + <b>der</b> Saft = <b>der</b> Apfelsaft; die Tomate + <b>die</b> Suppe = <b>die</b> Tomatensuppe.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich mag {R("… / Ich mag keinen …")}</div><div class="wline">Im Café: Ich möchte {R("einen / eine / ein …, bitte.")}</div></div>""",
    32, """<ol><li>A: Zuerst die Tabelle, dann die Regeln. Wichtigster Unterschied: <i>mag</i> = allgemein, immer; <i>möchte</i> = jetzt, beim Bestellen. <i>möchten</i> nur in diesen drei Formen.</li>
<li>B: Satz 3: <i>der Kaffee → einen</i>. Satz 5: Artikel vom letzten Wort.</li>
<li>C: Die Lehrkraft spielt Aylin und reagiert: <i>Gern! Mit Milch?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>(im Café) Ich mag einen Kaffee.</td><td><b>Ich möchte einen Kaffee.</b></td></tr>
<tr><td>Ich möchte ein Kaffee.</td><td><b>Ich möchte einen Kaffee.</b></td></tr>
<tr><td>Was esst du?</td><td><b>Was isst du?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["11.2", "11.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "11.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S112)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "11.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S113)}</div>
<div class="box"><h4>LAUTE</h4><b>ä</b> wie „é“: <i>K<b>ä</b>se</i> &nbsp;·&nbsp; <b>ö</b>: <i>m<b>ö</b>chte, m<b>ö</b>gen</i> (Lippen rund, Zunge wie bei „e“) &nbsp;·&nbsp; <b>ch</b> in <i>möchte</i> = weich (wie <i>ich</i>) &nbsp;·&nbsp; lange Wörter: Akzent auf dem <b>ersten</b> Teil: <i><b>Ap</b>felsaft, To<b>ma</b>tensuppe</i></div>""",
    36, """<ol><li>Fehler: <i>mag</i> vs. <i>möchte</i> mit zwei Situationen üben: Gespräch über Vorlieben (<i>mag</i>) und Bestellung (<i>möchte</i>).</li>
<li>4A/4B: <i>möchte</i> nicht wie „mochte“ – das <i>ö</i> ist wichtig. Bei <i>Tomatensuppe</i> liegt der Akzent auf <i>ma</i> in <i>Tomate</i>.</li></ol>""")

    # Seite 5
    gw = ["möchte", "mag", "magst", "möchten", "isst", "einen"]
    gs = [("Im Café: Ich", " ein Wasser, bitte."), ("Ich", " Käse. Käse ist super!"), ("", " du Fisch?"), ("Was", " Sie, bitte?"), ("Was", " du am Morgen?"), ("Ich möchte", " Salat.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("möchte / Kaffee / ich / einen / bitte /,", "Ich möchte einen Kaffee, bitte."), ("du / Salat / magst / ?", "Magst du Salat?"), ("keinen / ich / Fisch / mag", "Ich mag keinen Fisch.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("der Apfel + der Saft", "der Apfelsaft"), ("die Tomate + die Suppe", "die Tomatensuppe"), ("der Käse + das Brot", "das Käsebrot"), ("der Fisch + der Salat", "der Fischsalat")]
    cpl = [f'<li value="{i+1}">{a} = {A(x, "min-width:32mm")}</li>' for i, (a, x) in enumerate(cp)]
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">einen · isst · mag · magst · möchte · möchten</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "2 Min.")}
<ol>{ol5}</ol>
{sub("C", "Ein Wort aus zwei Wörtern. Schreib mit Artikel.", "3 Min.")}
{twocol(cpl, 3)}""",
    24, """<ol><li>A: Satz 1 und 4 = bestellen (<i>möchte</i>), Satz 2 und 3 = allgemein (<i>mag</i>). Satz 6: <i>der Salat → einen</i>.</li>
<li>C: Der Artikel kommt immer vom letzten Wort: <i>das Brot → das Käsebrot</i>.</li></ol>""")

    # Seite 6
    mr = "".join(f"<tr><td>{d}</td><td style='text-align:right'>{p} €</td></tr>" for d, p in MENU)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
<div class="two"><div>{sub("A", "Im Restaurant. Lies die Speisekarte.", "2 Min.")}
<table style="margin:0"><tr><th colspan="2">Speisekarte</th></tr>{mr}</table></div>
<div>{sub("B", "Spiel mit der Lehrkraft. Du bist der Gast.", "6 Min.")}
<div class="msg"><b>Kellner:</b> Guten Abend! Was möchten Sie?<br><b>Gast:</b> Ich möchte die Tomatensuppe, bitte.<br><b>Kellner:</b> Und was möchten Sie trinken?<br><b>Gast:</b> Einen Apfelsaft, bitte.<br><b>Kellner:</b> Gern.<br>…<br><b>Gast:</b> Die Rechnung, bitte! / Zahlen, bitte!<br><b>Kellner:</b> Das macht neun Euro.</div></div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Was isst du am Morgen?</li><li>Magst du Fisch? Magst du Käse?</li><li>Was trinkst du gern?</li><li>Was möchtest du jetzt essen?</li></ol>""",
    30, """<ol><li>B: Die Lehrkraft ist zuerst Kellner(in), dann tauschen. Neu und nützlich: <i>Die Rechnung, bitte! / Zahlen, bitte!</i> Preise addieren (Suppe 6 € + Saft 3 € = 9 €). Internationale Gerichte, wie in jedem Restaurant auf Reisen.</li>
<li>C: Frage 4 mit <i>möchte</i>, Fragen 2–3 mit <i>mag</i> / <i>gern</i>. <i>trinken</i> ist regelmäßig.</li></ol>""")

    # Seite 7
    pc = [("Einheit 10", "Ich kann jemanden einladen (Hast du Zeit?)."), ("Einheit 11", "Ich kann sagen, was ich mag und was ich nicht mag."),
          ("Einheit 11", "Ich kann im Café und im Restaurant bestellen (Ich möchte …)."), ("Einheit 11", "Ich kann 8 Lebensmittel mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Was magst du? Was magst du nicht?</b> Schreib 4 Sätze.</p>
<div class="msg">Ich mag Käse. · Ich mag keinen Fisch. · Ich trinke gern Kaffee. · …</div>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Im Restaurant.</b> Schreib einen kleinen Dialog: Du bestellst ein Essen und ein Getränk von der Speisekarte (Seite 6).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Der Lernende spielt seinen Dialog mit der Lehrkraft. In Einheit 12 kommen Verkehrsmittel und trennbare Verben (<i>einsteigen, umsteigen, ankommen</i>).</p>""")

    b.extra("Hörtexte", f"""
{sub("11.1", "Was möchtest du? (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("11.2", "Essen und Trinken")}
<p>{" · ".join(S112)}</p>
{sub("11.3", "Sätze")}
<p>{" · ".join(S113)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 11 - Essen und Trinken")
