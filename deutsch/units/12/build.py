# Speak! Essenziell A1 - Einheit 12 "Unterwegs" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L10) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 12", audio_json=os.path.join(HERE, "audio_de-a1-einheit-12.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "der Zug", "der zug"), ("B", "das Fahrrad", "das fahrrad"), ("C", "das Schiff", "das schiff"), ("D", "das Auto", "das auto"),
          ("E", "die U-Bahn", "die u-bahn"), ("F", "das Flugzeug", "das flugzeug"), ("G", "der Bus", "der bus"), ("H", "das Taxi", "das taxi")]
BANK = ["das Auto", "der Bus", "das Fahrrad", "das Flugzeug", "das Schiff", "das Taxi", "die U-Bahn", "der Zug"]

SCRIPT = [("Erzählerin", "Dialog eins. Am Telefon, am Samstag."), ("Lena", "Guten Morgen, Rafael! Wo bist du?"),
          ("Rafael", "Ich bin im Bus. Ich steige am Hauptbahnhof aus. Und du?"), ("Lena", "Ich nehme die U-Bahn."),
          ("Erzählerin", "Dialog zwei. Am Hauptbahnhof."), ("Rafael", "Lena! Da ist der Zug nach Berlin."), ("Lena", "Gut. Wir steigen ein."),
          ("Rafael", "Steigen wir um?"), ("Lena", "Nein, wir steigen nicht um."),
          ("Erzählerin", "Dialog drei. Im Zug."), ("Katrin", "Guten Tag! Die Fahrkarten, bitte!"), ("Lena", "Katrin! Hallo! Rafael, das ist meine Schwester."),
          ("Rafael", "Hallo, Katrin! Wann kommt der Zug in Berlin an?"), ("Katrin", "Um elf Uhr. Nehmen Sie ein Taxi, Herr Costa?"),
          ("Rafael", "Nein, ich fahre mit der U-Bahn.")]
S122 = BANK
S123 = ["Ich nehme den Bus.", "Nimmst du die U-Bahn?", "Ich fahre mit dem Zug.", "Ich steige am Hauptbahnhof ein.", "Wo steigen Sie um?", "Ich steige hier aus.", "Wann kommt der Zug an?"]

# Schematic route (muted, real transit-map style); X = Du bist hier
def route_svg():
    stops = [(40, "Altona"), (250, "Hauptbahnhof"), (500, "Berlin Hbf"), (660, "Museum")]
    legs = [(40, 250, "#176074", "BUS 15", "8.00 – 8.30"), (250, 500, "#a5532f", "ZUG", "9.00 – 11.00"), (500, 660, "#4d7c57", "U-BAHN U5", "11.15 – 11.25")]
    s = '<svg viewBox="0 0 700 118" style="width:100%;display:block;background:#f4f2ee;border-radius:2mm;font-family:Inter,sans-serif">'
    for x1, x2, c, n, t in legs:
        m = (x1 + x2) / 2
        s += (f'<line x1="{x1}" y1="58" x2="{x2}" y2="58" stroke="{c}" stroke-width="7"/>'
              f'<text x="{m}" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="{c}">{n}</text>'
              f'<text x="{m}" y="82" text-anchor="middle" font-size="13" fill="#444">{t}</text>')
    for x, n in stops:
        s += (f'<circle cx="{x}" cy="58" r="8" fill="#fff" stroke="#333" stroke-width="3"/>'
              f'<text x="{x}" y="104" text-anchor="middle" font-size="12" letter-spacing="0.6" fill="#222">{n.upper()}</text>')
    s += '<path d="M32 14 L48 30 M48 14 L32 30" stroke="#000" stroke-width="4"/><text x="58" y="26" font-size="12" fill="#222">X = Du bist hier</text></svg>'
    return s


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 12", "Unterwegs", "Bus und Bahn · einsteigen, umsteigen, ankommen · nehmen",
                       [("DU KANNST", "sagen, wie du fährst, und nach Umsteigen und Ankunft fragen"),
                        ("SPRACHE", "ich steige … ein / aus / um · der Zug kommt … an · ich nehme / du nimmst · mit dem Bus, mit der U-Bahn"),
                        ("AUSSPRACHE", "z wie „ts“ in Zug · st wie „scht“ in steigen · Akzent: AUSsteigen")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["Bus", "U-Bahn", "Auto", "Fahrrad"])
    b.page(f"""{sec(1, "Einstieg: Unterwegs", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "12.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 12.2 (Seite 4). Auf den Artikel achten: <i>der Bus, der Zug</i> · <i>die U-Bahn</i> · die anderen sind <i>das</i>. Wiederholung zuerst: <i>Was isst du am Morgen? Was möchtest du trinken?</i></li>
<li>B: Nur kurz: <i>Bus? Oft. Fahrrad? Nie.</i> <i>oft</i> und <i>nie</i> mit Gesten erklären.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Verkehrsmittel mit Fotos</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Telefon, Bahnhof, Zug: drei kurze Dialoge</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>trennbare Verben · <i>nehmen</i> · <i>mit dem / mit der</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Verkehrsmittel und Sätze · z · st · Akzent</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>nehmen, ordnen, Vorsilben</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Nach Berlin: den Weg erklären</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu ist eine Idee: <b>trennbare Verben</b>. Die Vorsilbe steht am <b>Ende</b>: <i>Ich steige am Hauptbahnhof <b>aus</b>.</i> Dazu <i>nehmen</i> (<i>du nimmst</i>) und <i>mit dem / mit der</i> als feste Ausdrücke (den Dativ noch nicht erklären).</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Am Samstag fahren Rafael und Lena nach Berlin. Rafael kommt mit dem Bus zum Hauptbahnhof, Lena nimmt die U-Bahn. Im Zug kontrolliert Katrin, Lenas Schwester, die Fahrkarten. Der Zug kommt um elf Uhr an.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Auf Portugiesisch bleibt das Verb zusammen. Auf Deutsch geht die Vorsilbe ans Ende: <i>Ich einsteige</i> ✗ → <b>Ich steige ein</b>. Auch: „pegar o ônibus“ = <b>den Bus nehmen</b>, und „de ônibus“ = <b>mit dem Bus</b> (nicht <i>von Bus</i>).</div>
<div class="box"><h4>AUDIO</h4>Track 12.1 Drei Dialoge (langsam und natürlich) · Track 12.2 Verkehrsmittel · Track 12.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael ist …", ["im Bus", "im Zug"], "im Bus"), ("Lena nimmt …", ["ein Taxi", "die U-Bahn"], "die U-Bahn"), ("Katrin ist Lenas …", ["Schwester", "Mutter"], "Schwester")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich steige am Hauptbahnhof", "aus", "."), ("Ich", "nehme", " die U-Bahn."), ("Gut. Wir steigen", "ein", "."),
          ("Nein, wir steigen nicht", "um", "."), ("Wann kommt der Zug in Berlin", "an", "?"), ("Nein, ich fahre mit", "der", " U-Bahn.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Nach Berlin!", "10 Min.")}
<p>Am Samstag fahren Rafael und Lena mit dem Zug nach Berlin.</p>
{audiocard(["12.1 · SLOW", "12.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "12.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "12.1 · NATURAL")}
<div class="bank">an · aus · der · ein · nehme · um</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>die Fahrkarte</i> = Ticket; <i>der Hauptbahnhof</i> = der große Bahnhof.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Der Lernende ist Rafael. Katrin sagt <i>Sie, Herr Costa</i>: Im Dienst ist sie formell (und macht ein bisschen Spaß).</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("ich", "nehme", "steige … ein"), ("du", "<b>nimmst</b>", "steigst … ein"), ("er / sie", "<b>nimmt</b>", "steigt … ein"), ("Sie / wir", "nehmen", "steigen … ein")]
    tv = "".join(f"<tr><td>{p}</td><td>{a}</td><td>{m}</td></tr>" for p, a, m in vb)
    chk = [("Ich", ["einsteige in Altona", "steige in Altona ein"], "steige in Altona ein", "."), ("Was", ["nehmst", "nimmst"], "nimmst", "du?"),
           ("Ich fahre", ["mit dem", "mit der"], "mit dem", "Bus."), ("Ich fahre", ["mit dem", "mit der"], "mit der", "U-Bahn."), ("Ich nehme", ["der", "den"], "den", "Zug.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: trennbare Verben · nehmen", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>nehmen</th><th>einsteigen</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th></th><th>Verb</th><th></th><th>Ende</th></tr>
<tr><td>Ich</td><td><b>steige</b></td><td>hier</td><td><b>aus</b>.</td></tr><tr><td>Der Zug</td><td><b>kommt</b></td><td>um elf Uhr</td><td><b>an</b>.</td></tr></table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>ein</b>steigen (hinein) · <b>aus</b>steigen (hinaus) · <b>um</b>steigen (wechseln) · <b>an</b>kommen (am Ziel).<br>Die Vorsilbe steht am <b>Ende</b>.<br><br>der Bus → Ich nehme <b>den</b> Bus. · die U-Bahn → <b>die</b> · das Taxi → <b>das</b>.<br><br><b>mit dem</b> Bus / Zug / Fahrrad · <b>mit der</b> U-Bahn.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich fahre mit {R("dem … / der …")}</div><div class="wline">Ich nehme {R("den / die / das …")}</div></div>""",
    32, """<ol><li>A: Die kleine Tabelle mit dem Finger zeigen: Verb auf Position 2, Vorsilbe am Ende. Mit Gesten: <i>ein, aus, um, an</i>.</li>
<li>B: Satz 1 ist der wichtigste. Satz 5: nur <i>der → den</i>.</li>
<li>C: Die Lehrkraft fragt zurück: <i>Und wo steigst du ein?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich einsteige in Altona.</td><td><b>Ich steige in Altona ein.</b></td></tr>
<tr><td>Du nehmst den Bus.</td><td><b>Du nimmst den Bus.</b></td></tr>
<tr><td>Ich fahre von Bus.</td><td><b>Ich fahre mit dem Bus.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["12.2", "12.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "12.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S122)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "12.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S123)}</div>
<div class="box"><h4>LAUTE</h4><b>z</b> = „ts“: <i><b>Z</b>ug, Flug<b>z</b>eug</i> &nbsp;·&nbsp; <b>st</b> am Anfang = „scht“: <i><b>st</b>eigen, ein<b>st</b>eigen</i> &nbsp;·&nbsp; Akzent auf der Vorsilbe: <i><b>ein</b>steigen, <b>um</b>steigen, <b>an</b>kommen</i></div>""",
    36, """<ol><li>Fehler 1 mehrmals üben: <i>einsteigen → Ich steige ein. aussteigen → Ich steige aus.</i></li>
<li>4A/4B: <i>Zug</i> nicht wie „zugue“ mit weichem z. Am Ende klingt das <i>g</i> wie „k“.</li></ol>""")

    # Seite 5
    gw = ["nehme", "Nimmst", "nehmen", "nimmt", "dem", "der"]
    gs = [("Ich", " den Bus."), ("", " du die U-Bahn?"), ("Wir", " ein Taxi."), ("Lena", " das Fahrrad."), ("Ich fahre mit", " Zug."), ("Er fährt mit", " U-Bahn.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("steige / hier / ich / aus", "Ich steige hier aus."), ("um / wo / Sie / steigen / ?", "Wo steigen Sie um?"), ("der Zug / wann / an / kommt / ?", "Wann kommt der Zug an?")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Der Bus ist da. Ich steige", "ein"), ("Berlin! Wir steigen", "aus"), ("Bus 15, dann die U-Bahn. Ich steige", "um"), ("Der Zug kommt um elf Uhr", "an")]
    cpl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}.</li>' for i, (a, x) in enumerate(cp)]
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">dem · der · nehme · nehmen · nimmst · nimmt</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "2 Min.")}
<ol>{ol5}</ol>
{sub("C", "Ein, aus, um oder an?", "3 Min.")}
<ol>{"".join(cpl)}</ol>""",
    24, """<ol><li>A: Satz 1–4 <i>nehmen</i>, Satz 5–6 <i>mit dem / mit der</i>.</li>
<li>B: Nach dem Ordnen laut lesen und die Vorsilbe betonen.</li></ol>""")

    # Seite 6
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Der Weg zum Museum. Lies den Plan.", "2 Min.")}
{route_svg()}
{sub("B", "Erkläre den Weg. Sprich mit der Lehrkraft.", "6 Min.")}
<div class="two"><div class="msg"><b>A:</b> Wie fährst du zum Hauptbahnhof?<br><b>B:</b> Ich nehme den Bus. Ich steige in Altona ein.<br><b>A:</b> Wo steigst du um?<br><b>B:</b> Am Hauptbahnhof.</div>
<div class="msg"><b>A:</b> Wann kommt der Zug in Berlin an?<br><b>B:</b> Um … Uhr.<br><b>A:</b> Und dann?<br><b>B:</b> Ich fahre mit der U-Bahn zum Museum.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Wie fährst du zur Arbeit?</li><li>Nimmst du oft den Bus?</li><li>Wo steigst du ein? Wo steigst du aus?</li><li>Fährst du gern mit dem Zug?</li></ol>""",
    30, """<ol><li>B: Die Lehrkraft fragt zuerst, dann tauschen. <i>zum Hauptbahnhof, zum Museum, zur Arbeit</i> = feste Ausdrücke. Zeiten: 8.30 = <i>acht Uhr dreißig</i>; Ankunft in Berlin: <i>um elf Uhr</i>.</li>
<li>C: Ohne Arbeitsweg: <i>Wie fährst du zum Supermarkt?</i> Auch <i>Ich gehe zu Fuß</i> ist möglich.</li></ol>""")

    # Seite 7
    pc = [("Einheit 10", "Ich kann jemanden einladen (Hast du Zeit?)."), ("Einheit 11", "Ich kann im Café bestellen (Ich möchte …)."),
          ("Einheit 12", "Ich kann sagen, wie ich fahre."), ("Einheit 12", "Ich kann nach Umsteigen und Ankunft fragen."), ("Einheit 12", "Ich kann 8 Verkehrsmittel mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Wie fährst du?</b> Schreib 4 Sätze.</p>
<div class="msg">Ich nehme den Bus. · Ich steige … ein. · Ich steige … um. · Ich komme um … Uhr an.</div>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Am Bahnhof.</b> Schreib einen kleinen Dialog mit zwei Fragen: <i>Wann …? Wo …?</i></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Der Lernende liest seine Sätze vor. In Einheit 13 kommt das Perfekt mit <i>haben</i> (<i>Was hast du gemacht?</i>).</p>""")

    b.extra("Hörtexte", f"""
{sub("12.1", "Nach Berlin! (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("12.2", "Verkehrsmittel")}
<p>{" · ".join(S122)}</p>
{sub("12.3", "Sätze")}
<p>{" · ".join(S123)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 12 - Unterwegs")
