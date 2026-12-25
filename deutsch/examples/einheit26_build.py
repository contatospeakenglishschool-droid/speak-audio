# Speak! Essenziell A1 - Einheit 26 "Feste" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L24) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 26", audio_json=os.path.join(HERE, "audio_de-a1-einheit-26.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "die Kerze", "die kerze"), ("B", "das Feuerwerk", "das feuerwerk"), ("C", "das Geschenk", "das geschenk"), ("D", "der Weihnachtsbaum", "der weihnachtsbaum"),
          ("E", "die Blumen", "die blumen"), ("F", "der Kuchen", "der kuchen"), ("G", "der Sekt", "der sekt"), ("H", "der Luftballon", "der luftballon")]
BANK = ["die Blumen", "das Feuerwerk", "das Geschenk", "die Kerze", "der Kuchen", "der Luftballon", "der Sekt", "der Weihnachtsbaum"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Büro."), ("Lena", "Rafael, wann hast du Geburtstag?"), ("Rafael", "Am dritten Mai."),
          ("Lena", "Und was würdest du gern machen?"), ("Rafael", "Ich würde gern eine Party im Garten machen."),
          ("Erzählerin", "Dialog zwei. Im Café."), ("Rafael", "Aylin, hast du am dritten Mai Zeit?"), ("Aylin", "Ja, natürlich!"), ("Aylin", "Ich würde gern einen Kuchen backen."), ("Rafael", "Oh, super! Vielen Dank!"),
          ("Erzählerin", "Dialog drei. Am dritten Mai, im Garten."), ("Herr Schneider", "Herzlichen Glückwunsch, Herr Costa!"), ("Jonas", "Alles Gute zum Geburtstag! Hier ist dein Geschenk."), ("Rafael", "Danke! Das ist mein schönster Geburtstag!")]
S262 = BANK
S263 = ["Wann hast du Geburtstag?", "Am dritten Mai.", "Heute ist der erste Januar.", "Ich würde gern eine Party machen.", "Herzlichen Glückwunsch!", "Alles Gute zum Geburtstag!", "Frohe Weihnachten!", "Ein frohes neues Jahr!"]
PLAN = [("1. Januar", "Neujahr"), ("1. Mai", "Tag der Arbeit"), ("7. September", "Unabhängigkeitstag in Brasilien"), ("3. Oktober", "Tag der Deutschen Einheit"), ("24. Dezember", "Heiligabend"), ("31. Dezember", "Silvester")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 26", "Feste", "Geburtstag und Feiertage · Ich würde gern … · am ersten Mai",
                       [("DU KANNST", "ein Datum sagen, Wünsche äußern und gratulieren"),
                        ("SPRACHE", "am dritten Mai · ich würde gern · Herzlichen Glückwunsch!"),
                        ("AUSSPRACHE", "ü wie in würde · v wie „f“ in vierte · ei in Feier")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ gern ☐ nicht gern</span></td>' for w in ["Geburtstag", "Silvester", "Weihnachten", "Feuerwerk"])
    b.page(f"""{sec(1, "Einstieg: Feste", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "26.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Was feierst du gern? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 26.2 (Seite 4). <i>die Blumen</i> ist Plural.</li>
<li>B: Niemand muss über Religion sprechen.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Feste</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Büro, Café, Garten</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>würde</i> · Ordnungszahlen · Datum</td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · ü · v</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Datum, ordnen, Glückwünsche</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Feiertage · eine Einladung</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4><b>würde gern</b> als Wunsch lernen (wie <i>möchte</i>). Ordnungszahlen nur für Daten. <i>zum Geburtstag, natürlich, backen, schönster</i> nur verstehen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael wird im Mai dreißig. Er plant eine Party im Garten, Aylin backt einen Kuchen, und am dritten Mai gratulieren alle.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Em três de maio“ = <b>am dritten Mai</b> (Ordnungszahl + <i>am</i>). „Eu gostaria de fazer“ = <b>Ich würde gern machen</b>: <i>machen</i> steht am Ende.</div>
<div class="box"><h4>AUDIO</h4>Track 26.1 Drei Dialoge (langsam und natürlich) · Track 26.2 Feste · Track 26.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael hat im … Geburtstag.", ["März", "Mai"], "Mai"), ("Er würde gern eine Party … machen.", ["im Garten", "im Büro"], "im Garten"), ("Aylin würde gern … backen.", ["Brot", "einen Kuchen"], "einen Kuchen")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Am", "dritten", " Mai."), ("Was", "würdest", " du gern machen?"), ("Ich würde gern eine Party im Garten", "machen", "."),
          ("Herzlichen", "Glückwunsch", ", Herr Costa!"), ("Alles", "Gute", " zum Geburtstag!"), ("Hier ist dein", "Geschenk", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Der Geburtstag", "10 Min.")}
<p>Rafael wird dreißig. Wie feiert er?</p>
{audiocard(["26.1 · SLOW", "26.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "26.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "26.1 · NATURAL")}
<div class="bank">dritten · Geschenk · Glückwunsch · Gute · machen · würdest</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("1.", "der erste", "am ersten"), ("2.", "der zweite", "am zweiten"), ("3.", "der <b>dritte</b>", "am dritten"), ("4.", "der vierte", "am vierten"), ("7.", "der <b>siebte</b>", "am siebten"), ("20.", "der zwanzigste", "am zwanzigsten")]
    tv = "".join(f"<tr><td>{p}</td><td>{k}</td><td>{s} Mai</td></tr>" for p, k, s in vb)
    wd = "".join(f"<tr><td>{p}</td><td><b>{f}</b></td></tr>" for p, f in [("ich", "würde"), ("du", "würdest"), ("er / sie", "würde"), ("Sie", "würden")])
    chk = [("Ich", ["würde", "würdest"], "würde", "gern tanzen."), ("Was", ["würdest", "würde"], "würdest", "du gern machen?"), ("Die Party ist", ["am dritten", "in drei"], "am dritten", "Mai."),
           ("Heute ist der", ["erste", "ersten"], "erste", "Januar."), ("Ich würde gern", ["eine Party machen", "machen eine Party"], "eine Party machen", ".")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: würde gern · am ersten Mai", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>Heute ist …</th><th>Wann?</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th></th><th>Wunsch</th></tr>{wd}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>Heute ist der</b> …<b>te</b>.<br><b>Wann? Am</b> …<b>ten</b>.<br><br>1–19: <b>-te</b><br>ab 20: <b>-ste</b><br><br><b>würde gern</b> + Verb am <b>Ende</b>.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich habe am {R("… (Datum)")} Geburtstag.</div><div class="wline">Ich würde gern {R("tanzen / Freunde besuchen …")}</div></div>""",
    32, """<ol><li>A: Mit den Fingern zählen: <i>erste, zweite, dritte …</i></li>
<li>B: Zuerst fragen: <i>Welches Datum (der) oder wann (am)?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>in drei Mai</td><td><b>am dritten Mai</b></td></tr>
<tr><td>Ich würde gern machen eine Party.</td><td><b>Ich würde gern eine Party machen.</b></td></tr>
<tr><td>Ich mache Jahre im Mai.</td><td><b>Ich habe im Mai Geburtstag.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["26.2", "26.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "26.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S262)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "26.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S263)}</div>
<div class="box"><h4>LAUTE</h4><b>ü</b>: <i>w<b>ü</b>rde, Gl<b>ü</b>ckwunsch</i> &nbsp;·&nbsp; <b>v</b> = „f“: <i><b>v</b>ierte, <b>v</b>ielen</i> &nbsp;·&nbsp; <b>ei</b> wie „ai“: <i>W<b>ei</b>hnachten</i></div>""",
    36, """<ol><li><i>Fehler 3</i>: „Fazer anos“ gibt es nicht auf Deutsch.</li></ol>""")

    # Seite 5
    dt = [("3.5. → am", "dritten", " Mai"), ("1.1. → am", "ersten", " Januar"), ("7.9. → am", "siebten", " September"),
          ("2.4. → Heute ist der", "zweite", " April"), ("20.6. → am", "zwanzigsten", " Juni"), ("4.10. → am", "vierten", " Oktober")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}.</li>' for i, (a, x, c) in enumerate(dt)]
    od = [("wann / hast / du / Geburtstag / ?", "Wann hast du Geburtstag?"), ("würde / gern / ich / tanzen", "Ich würde gern tanzen."), ("Sie / würden / was / machen / gern / ?", "Was würden Sie gern machen?")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Deine Freundin hat Geburtstag.", ["Alles Gute zum Geburtstag!", "Frohe Weihnachten!"], "Alles Gute zum Geburtstag!"), ("Es ist der 24. Dezember.", ["Gute Besserung!", "Frohe Weihnachten!"], "Frohe Weihnachten!"),
          ("Es ist der 31. Dezember, 24 Uhr.", ["Ein frohes neues Jahr!", "Herzlichen Glückwunsch zum Geburtstag!"], "Ein frohes neues Jahr!")]
    cpl = "".join(f'<li>{a} → {ch(o, x)}</li>' for a, o, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Schreib das Datum in Wörtern.", "3 Min.")}
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Was sagst du?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Bei 3 und 3.5. zeigen: <i>dritt-, siebt-</i> sind besonders.</li>
<li>C: Dazu <i>Gute Besserung!</i> aus Einheit 21 erinnern.</li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:34%'><b>{u}</b></td><td>{w}</td></tr>" for u, w in PLAN)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Feiertage. Frag und antworte: Wann ist …?", "4 Min.")}
<table style="margin:0"><tr><th>Datum</th><th>Fest</th></tr>{pr}</table>
{sub("B", "Lade zur Party ein. Spiel mit der Lehrkraft.", "5 Min.")}
<div class="two"><div class="msg"><b>A:</b> Am Samstag ist meine Party. Kommst du?<br><b>B:</b> Gern! Wann?<br><b>A:</b> Um acht Uhr.<br><b>B:</b> Ich würde gern einen Kuchen machen.</div>
<div class="msg"><b>A:</b> Wann haben Sie Geburtstag?<br><b>B:</b> Am zweiten Juli.<br><b>A:</b> Was würden Sie gern machen?<br><b>B:</b> Ich würde gern reisen.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Wann hast du Geburtstag?</li><li>Was würdest du an deinem Geburtstag gern machen?</li><li>Was feiert man in Brasilien am liebsten?</li></ol>""",
    28, """<ol><li>A: <i>Wann ist Silvester? Am einunddreißigsten Dezember.</i> Bei langen Zahlen helfen.</li>
<li>B: Zweiter Dialog formell.</li>
<li>C: <i>Karneval, Weihnachten</i> sind gute Antworten.</li></ol>""")

    # Seite 7
    pc = [("Einheit 24", "Ich kann Kleidung vergleichen."), ("Einheit 25", "Ich kann das Wetter beschreiben."),
          ("Einheit 26", "Ich kann ein Datum sagen."), ("Einheit 26", "Ich kann sagen, was ich gern machen würde."), ("Einheit 26", "Ich kann gratulieren.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Eine Einladung.</b> Schreib eine Einladung zu deiner Party (Datum, Uhrzeit, Ort).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Drei Wünsche.</b> Schreib mit <i>Ich würde gern …</i></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Wiederholung 3 (Einheiten 19–26), das Ende von A1.</p>""")

    b.extra("Hörtexte", f"""
{sub("26.1", "Der Geburtstag (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("26.2", "Feste")}
<p>{" · ".join(S262)}</p>
{sub("26.3", "Sätze")}
<p>{" · ".join(S263)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 26 - Feste")
