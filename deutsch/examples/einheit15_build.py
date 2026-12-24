# Speak! Essenziell A1 - Einheit 15 "In der Stadt" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L13) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 15", audio_json=os.path.join(HERE, "audio_de-a1-einheit-15.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "das Museum", "das museum"), ("B", "die Apotheke", "die apotheke"), ("C", "der Park", "der park"), ("D", "die Bank", "die bank"),
          ("E", "die Kirche", "die kirche"), ("F", "die Bäckerei", "die bäckerei"), ("G", "der Supermarkt", "der supermarkt"), ("H", "der Bahnhof", "der bahnhof")]
BANK = ["die Apotheke", "die Bäckerei", "der Bahnhof", "die Bank", "die Kirche", "das Museum", "der Park", "der Supermarkt"]

SCRIPT = [("Erzählerin", "Dialog eins. Am Bahnhof."), ("Rafael", "Entschuldigung, wo ist das Museum?"),
          ("Mann", "Gehen Sie geradeaus und dann links. Das Museum ist neben dem Park."), ("Rafael", "Vielen Dank!"),
          ("Erzählerin", "Dialog zwei. Am Telefon."), ("Lena", "Rafael, wo bist du?"), ("Rafael", "Ich bin vor dem Museum. Und du?"),
          ("Lena", "Ich bin im Supermarkt, neben der Apotheke."), ("Rafael", "Und wo ist die Kirche?"), ("Lena", "Die Kirche ist hinter dem Museum."),
          ("Erzählerin", "Dialog drei. Im Café."), ("Rafael", "Aylin, wo ist die Apotheke?"), ("Aylin", "Zwischen der Bank und dem Supermarkt."),
          ("Rafael", "Und die Bäckerei am Bahnhof?"), ("Aylin", "Die ist beim Bahnhof, rechts. Aber mein Brot ist besser!")]
S152 = BANK
S153 = ["Entschuldigung, wo ist das Museum?", "Gehen Sie geradeaus.", "Dann links. Dann rechts.", "Ich bin im Park.", "Die Apotheke ist neben der Bank.", "Die Kirche ist hinter dem Museum.", "Ich bin beim Bahnhof."]

# Street map (muted, white streets, small uppercase labels); X = Du bist hier
def city_svg():
    s = '<svg viewBox="0 0 700 300" style="width:100%;display:block;background:#eceae4;border-radius:2mm;font-family:Inter,sans-serif">'
    s += '<rect x="0" y="136" width="700" height="38" fill="#fff"/><rect x="331" y="155" width="38" height="145" fill="#fff"/>'
    s += '<text x="12" y="159" font-size="11" letter-spacing="1.5" fill="#888">PARKSTRASSE</text>'
    s += '<text x="355" y="262" font-size="11" letter-spacing="1.5" fill="#888" transform="rotate(-90 355 262)">BAHNHOFSTR.</text>'
    def box(x, y, w, h, n, c="#d8d3c8"):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}" stroke="#b9b3a5"/>'
                f'<text x="{x+w/2}" y="{y+h/2+4}" text-anchor="middle" font-size="12" font-weight="600" letter-spacing="0.4" fill="#222">{n}</text>')
    s += box(20, 70, 150, 58, "PARK", "#cddcc4") + box(182, 70, 140, 58, "MUSEUM") + box(182, 8, 140, 50, "KIRCHE")
    s += box(380, 70, 90, 58, "BANK") + box(480, 70, 100, 58, "APOTHEKE") + box(590, 70, 100, 58, "SUPERMARKT")
    s += box(190, 232, 130, 58, "BAHNHOF", "#cfd8dd") + box(380, 232, 120, 58, "BÄCKEREI")
    s += '<path d="M342 262 L358 278 M358 262 L342 278" stroke="#000" stroke-width="4"/>'
    s += '<text x="520" y="280" font-size="12" fill="#222">X = Du bist hier</text></svg>'
    return s


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 15", "In der Stadt", "Orte · Wo ist …? · links, rechts, geradeaus",
                       [("DU KANNST", "nach dem Weg fragen und sagen, wo etwas ist"),
                        ("SPRACHE", "neben dem / neben der · vor, hinter, zwischen · im, am, beim · Gehen Sie geradeaus"),
                        ("AUSSPRACHE", "ch wie in Kirche · Akzent: ApoTHEke, MuSEum, SUpermarkt")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ nah ☐ nicht nah</span></td>' for w in ["Supermarkt", "Apotheke", "Park", "Bahnhof"])
    b.page(f"""{sec(1, "Einstieg: Orte in der Stadt", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "15.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und bei dir? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 15.2 (Seite 4). Auf die Artikel achten: <i>der / das</i> → später <i>dem</i>; <i>die</i> → <i>der</i>. Wiederholung zuerst: <i>Wohin bist du im Urlaub gefahren?</i></li>
<li>B: <i>nah</i> mit Gesten zeigen. <i>Der Supermarkt? Nah!</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Orte mit Fotos</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Bahnhof, Telefon, Café: Wo ist …?</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Wo? + Dativ · im, am, beim</td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Orte und Sätze · ch · Akzent</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>dem / der, ordnen, der Weg</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Stadtplan: nach dem Weg fragen</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu ist eine Idee: Auf die Frage <b>Wo?</b> ändert sich der Artikel: <i>der/das → <b>dem</b></i>, <i>die → <b>der</b></i>. Das Wort „Dativ“ nur nennen, keine ganze Tabelle der Fälle.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael ist am Bahnhof und sucht das Museum. Ein Mann hilft ihm. Am Telefon ist Lena im Supermarkt. Im Café fragt Rafael nach der Apotheke, und Aylin verteidigt ihr Brot.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Ao lado do banco“ = <b>neben der Bank</b> (die Bank!). Das Geschlecht ist oft anders: <i>o banco</i> → <b>die</b> Bank, <i>a estação</i> → <b>der</b> Bahnhof. Und <i>in der Park</i> ✗ → <b>im Park</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 15.1 Drei Dialoge (langsam und natürlich) · Track 15.2 Orte · Track 15.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael sucht …", ["den Bahnhof", "das Museum"], "das Museum"), ("Lena ist …", ["im Supermarkt", "im Park"], "im Supermarkt"), ("Die Kirche ist … dem Museum.", ["vor", "hinter"], "hinter")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Gehen Sie", "geradeaus", " und dann links."), ("Das Museum ist neben", "dem", " Park."), ("Ich bin", "vor", " dem Museum."),
          ("Ich bin", "im", " Supermarkt."), ("Zwischen der Bank", "und", " dem Supermarkt."), ("Die ist", "beim", " Bahnhof.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Wo ist das Museum?", "10 Min.")}
<p>Rafael sucht Orte in der Stadt.</p>
{audiocard(["15.1 · SLOW", "15.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "15.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "15.1 · NATURAL")}
<div class="bank">beim · dem · geradeaus · im · und · vor</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. Mit dem Finger auf dem Plan (Seite 6) zeigen.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Der Lernende ist Rafael, dann der Mann (<i>Sie</i>!).</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("der Park", "neben <b>dem</b> Park", "<b>im</b> Park"), ("das Museum", "neben <b>dem</b> Museum", "<b>im</b> Museum"), ("die Bank", "neben <b>der</b> Bank", "<b>in der</b> Bank")]
    tv = "".join(f"<tr><td>{n}</td><td>{x}</td><td>{y}</td></tr>" for n, x, y in vb)
    chk = [("Die Apotheke ist neben", ["die Bank", "der Bank"], "der Bank", "."), ("Ich bin", ["im", "in der"], "im", "Park."),
           ("Die Kirche ist hinter", ["dem", "der"], "dem", "Museum."), ("Ich bin", ["in dem", "in der"], "in der", "Apotheke."), ("Die Bäckerei ist", ["beim", "bei die"], "beim", "Bahnhof.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Wo? + Dativ", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th>Wer / Was?</th><th>Wo?</th><th>Wo?</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th>kurz</th><th>lang</th></tr><tr><td><b>im</b></td><td>in dem</td></tr><tr><td><b>am</b></td><td>an dem</td></tr><tr><td><b>beim</b></td><td>bei dem</td></tr></table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>Wo</b> ist …? → <b>Dativ</b>:<br>der / das → <b>dem</b> &nbsp;·&nbsp; die → <b>der</b><br><br><b>in</b> (drinnen) · <b>an</b> (ganz nah) · <b>bei</b> (in der Nähe)<br><b>neben</b> · <b>vor</b> · <b>hinter</b> · <b>zwischen … und …</b><br><br>Weg: <b>Gehen Sie</b> geradeaus / links / rechts.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich wohne neben {R("dem … / der …")}</div><div class="wline">Jetzt bin ich {R("im / in der / am / beim …")}</div></div>""",
    32, """<ol><li>A: Mit einem Stift und zwei Büchern <i>neben, vor, hinter, zwischen</i> zeigen.</li>
<li>B: Zuerst fragen: <i>der, die oder das?</i></li>
<li>C: <i>Ich wohne neben …</i>: auch ein Haus oder eine Schule ist gut.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Die Apotheke ist neben die Bank.</td><td><b>Die Apotheke ist neben der Bank.</b></td></tr>
<tr><td>Ich bin in der Park.</td><td><b>Ich bin im Park.</b></td></tr>
<tr><td>Gehe Sie geradeaus.</td><td><b>Gehen Sie geradeaus.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["15.2", "15.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "15.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S152)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "15.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S153)}</div>
<div class="box"><h4>LAUTE</h4><b>ch</b> weich: <i>Kir<b>ch</b>e, re<b>ch</b>ts, i<b>ch</b></i> &nbsp;·&nbsp; Akzent: <i>Apo<b>the</b>ke, Mu<b>se</b>um, <b>Su</b>permarkt, ge<b>ra</b>de<b>aus</b></i></div>""",
    36, """<ol><li>Fehler: <i>neben die</i> ist sehr häufig; mit <i>die Bank → der Bank</i> mehrmals üben.</li>
<li>4A/4B: <i>rechts</i> nicht wie „reks“.</li></ol>""")

    # Seite 5
    gw = ["dem", "der", "dem", "der", "im", "am"]
    gs = [("neben", " Supermarkt (der)"), ("vor", " Kirche (die)"), ("hinter", " Museum (das)"), ("zwischen", " Bank (die) und dem Park"), ("Lena ist", " Museum. (in dem)"), ("Rafael ist", " Bahnhof. (an dem)")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("ist / wo / Bahnhof / der / ?", "Wo ist der Bahnhof?"), ("Sie / geradeaus / gehen", "Gehen Sie geradeaus."), ("neben / das Museum / ist / dem Park", "Das Museum ist neben dem Park.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Die Kirche ist", "hinter", " dem Museum."), ("Die Apotheke ist", "zwischen", " der Bank und dem Supermarkt."), ("Die Bank ist", "neben", " der Apotheke.")]
    cpl = "".join(f'<li>{a} {A(x, "min-width:24mm")}{c}</li>' for a, x, c in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "dem, der, im oder am?", "3 Min.")}
{twocol(gl5, 4)}
{sub("B", "Ordne.", "2 Min.")}
<ol>{ol5}</ol>
{sub("C", "Schau auf den Plan (Seite 6). hinter, neben oder zwischen?", "3 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Der Artikel in Klammern hilft.</li>
<li>B: Zu Satz 3 auch richtig: <i>Neben dem Park ist das Museum.</i></li></ol>""")

    # Seite 6
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Lies den Stadtplan.", "2 Min.")}
{city_svg()}
{sub("B", "Frag nach dem Weg. Dann antworte du.", "6 Min.")}
<div class="two"><div class="msg"><b>A:</b> Entschuldigung, wo ist die Bank?<br><b>B:</b> Gehen Sie geradeaus und dann rechts.<br><b>A:</b> Rechts. Danke!</div>
<div class="msg"><b>A:</b> Wo ist die Apotheke?<br><b>B:</b> Sie ist zwischen der Bank und dem Supermarkt.<br><b>A:</b> Vielen Dank!</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Was ist neben deinem Haus?</li><li>Wo ist der Supermarkt?</li><li>Gibt es ein Museum in deiner Stadt?</li><li>Wo bist du jetzt?</li></ol>""",
    30, """<ol><li>B: Alle Wege beginnen beim X. <i>Sie</i> ist die Antwort für <i>die</i>-Wörter, <i>er</i> für <i>der</i>, <i>es</i> für <i>das</i>.</li>
<li>C: <i>deinem, deiner, Gibt es …?</i> als feste Ausdrücke.</li></ol>""")

    # Seite 7
    pc = [("Einheit 13", "Ich kann sagen, was ich gemacht habe."), ("Einheit 14", "Ich kann von einer Reise erzählen."),
          ("Einheit 15", "Ich kann nach dem Weg fragen."), ("Einheit 15", "Ich kann sagen, wo etwas ist."), ("Einheit 15", "Ich kann 8 Orte mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Meine Straße.</b> Schreib 4 Sätze.</p>
<div class="msg">Der Supermarkt ist neben … · Die Apotheke ist zwischen … und … · Ich wohne beim …</div>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Der Weg.</b> Schreib den Weg vom Bahnhof zum Museum (Plan auf Seite 6).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p><span class="red">Beispiel zu 2: Gehen Sie geradeaus und dann links. Das Museum ist neben dem Park.</span></p><p>Nächste Stunde: Der Lernende liest seine Sätze vor. In Einheit 16 geht es ums Wohnen.</p>""")

    b.extra("Hörtexte", f"""
{sub("15.1", "Wo ist das Museum? (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("15.2", "Orte")}
<p>{" · ".join(S152)}</p>
{sub("15.3", "Sätze")}
<p>{" · ".join(S153)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 15 - In der Stadt")
