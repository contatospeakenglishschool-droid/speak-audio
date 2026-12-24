# Speak! Essenziell A1 - Einheit 16 "Wohnen" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L14) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 16", audio_json=os.path.join(HERE, "audio_de-a1-einheit-16.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "die Küche", "die küche"), ("B", "das Haus", "das haus"), ("C", "der Balkon", "der balkon"), ("D", "das Schlafzimmer", "das schlafzimmer"),
          ("E", "die Tür", "die tür"), ("F", "das Wohnzimmer", "das wohnzimmer"), ("G", "der Garten", "der garten"), ("H", "das Bad", "das bad")]
BANK = ["das Bad", "der Balkon", "der Garten", "das Haus", "die Küche", "das Schlafzimmer", "die Tür", "das Wohnzimmer"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Café."), ("Aylin", "Rafael, ich suche eine Wohnung."),
          ("Rafael", "Herr Schneider hat eine Wohnung. Seine Wohnung ist hier in Altona."), ("Aylin", "Super!"),
          ("Erzählerin", "Dialog zwei. In der Wohnung."), ("Herr Schneider", "Guten Tag! Hier ist die Küche. Und hier ist das Wohnzimmer."),
          ("Aylin", "Hat die Wohnung einen Balkon?"), ("Herr Schneider", "Ja. Und das Haus hat einen Garten."), ("Aylin", "Was kostet die Wohnung?"),
          ("Herr Schneider", "800 Euro im Monat."),
          ("Erzählerin", "Dialog drei. Im Treppenhaus."), ("Jonas", "Wer ist das?"), ("Rafael", "Das ist Aylin. Das ist jetzt ihre Wohnung."),
          ("Jonas", "Und das Fahrrad?"), ("Rafael", "Das ist Aylins Fahrrad."), ("Jonas", "Und der Garten?"),
          ("Rafael", "Das ist sein Garten. Der Garten von Herrn Schneider.")]
S162 = BANK
S163 = ["Ich suche eine Wohnung.", "Die Wohnung hat einen Balkon.", "Was kostet die Wohnung?", "Das ist seine Küche.", "Das ist ihr Zimmer.", "Das ist Aylins Fahrrad."]

# Floor plan (clean, muted); X = Du bist hier (front door)
def plan_svg():
    s = '<svg viewBox="0 0 700 300" style="width:100%;display:block;background:#f4f2ee;border-radius:2mm;font-family:Inter,sans-serif">'
    def room(x, y, w, h, n, c="#fff"):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#444" stroke-width="3"/>'
                f'<text x="{x+w/2}" y="{y+h/2+4}" text-anchor="middle" font-size="12" font-weight="600" letter-spacing="0.8" fill="#222">{n}</text>')
    s += room(120, 20, 240, 130, "WOHNZIMMER") + room(360, 20, 190, 130, "SCHLAFZIMMER")
    s += room(120, 150, 160, 110, "KÜCHE") + room(280, 150, 150, 110, "FLUR", "#ebe8e1") + room(430, 150, 120, 110, "BAD")
    s += room(30, 20, 90, 130, "BALKON", "#dde5da")
    s += '<line x1="330" y1="260" x2="380" y2="260" stroke="#f4f2ee" stroke-width="5"/>'
    s += '<path d="M347 232 L363 248 M363 232 L347 248" stroke="#000" stroke-width="4"/>'
    s += '<text x="355" y="284" text-anchor="middle" font-size="12" fill="#222">die Tür</text><text x="572" y="254" font-size="12" fill="#222">X = Du bist hier</text></svg>'
    return s


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 16", "Wohnen", "Haus und Wohnung · sein und ihr · Aylins Wohnung",
                       [("DU KANNST", "eine Wohnung beschreiben und sagen, wem etwas gehört"),
                        ("SPRACHE", "sein / seine (er) · ihr / ihre (sie) · Aylins Fahrrad · die Wohnung hat …"),
                        ("AUSSPRACHE", "ü wie in Küche, Tür · sch wie in Schlafzimmer · z wie in Wohnzimmer")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ ja ☐ nein</span></td>' for w in ["Balkon", "Garten", "Küche", "Bad"])
    b.page(f"""{sec(1, "Einstieg: Mein Zuhause", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "16.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und deine Wohnung? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 16.2 (Seite 4). Wiederholung zuerst: <i>Wo ist der Supermarkt? Neben …</i></li>
<li>B: <i>Ich habe einen Balkon. Ich habe keinen Garten.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Haus und Wohnung</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Aylin sucht eine Wohnung</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>sein / ihr</i> · <i>Aylins</i> …</td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · ü · sch · z</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>sein / ihr, ordnen, Namen mit s</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Aylins Wohnung und meine Wohnung</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu ist eine Idee: <b>Wem gehört es?</b> <i>sein</i> (er) oder <i>ihr</i> (sie), mit <i>-e</i> bei <i>die</i>-Wörtern. Dazu der Name mit <i>s</i>. Nur diese Formen üben.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Aylin sucht eine Wohnung. Herr Schneider zeigt ihr eine Wohnung in Altona: Küche, Wohnzimmer, Balkon und ein Garten im Haus, 800 Euro. Jetzt wohnt Aylin dort – neben Rafael und Jonas.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Seu / sua“ sagt nicht, wem etwas gehört. Auf Deutsch zählt zuerst die Person (<i>er → sein, sie → ihr</i>), dann das Ding (<i>die Küche → sein<b>e</b> / ihr<b>e</b></i>). Kein Apostroph: <i>Aylin's</i> ✗ → <b>Aylins</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 16.1 Drei Dialoge (langsam und natürlich) · Track 16.2 Haus und Wohnung · Track 16.3 Sätze</div>""")

    # Seite 2
    gr = [("Aylin sucht …", ["ein Haus", "eine Wohnung"], "eine Wohnung"), ("Die Wohnung hat …", ["einen Balkon", "einen Keller"], "einen Balkon"), ("Die Wohnung kostet …", ["800 Euro", "600 Euro"], "800 Euro")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Rafael, ich", "suche", " eine Wohnung."), ("", "Seine", " Wohnung ist hier in Altona."), ("Hat die Wohnung", "einen", " Balkon?"),
          ("Das ist jetzt", "ihre", " Wohnung."), ("Das ist", "Aylins", " Fahrrad."), ("Das ist", "sein", " Garten.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Die Wohnung", "10 Min.")}
<p>Aylin sucht eine Wohnung. Rafael hat eine Idee.</p>
{audiocard(["16.1 · SLOW", "16.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "16.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "16.1 · NATURAL")}
<div class="bank">Aylins · einen · ihre · sein · Seine · suche</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>die Miete</i> = was die Wohnung im Monat kostet.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Der Lernende ist Aylin (<i>Sie</i> mit Herrn Schneider), dann Jonas.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("der Garten", "sein Garten", "ihr Garten"), ("das Bad", "sein Bad", "ihr Bad"), ("die Küche", "sein<b>e</b> Küche", "ihr<b>e</b> Küche")]
    tv = "".join(f"<tr><td>{n}</td><td>{x}</td><td>{y}</td></tr>" for n, x, y in vb)
    chk = [("Jonas und", ["sein", "ihr"], "sein", "Fahrrad."), ("Aylin und", ["sein", "ihr"], "ihr", "Café."), ("Jonas hat eine Küche. Das ist", ["sein", "seine"], "seine", "Küche."),
           ("Lena hat ein Büro. Das ist", ["ihr", "ihre"], "ihr", "Büro."), ("Das ist", ["Aylin's", "Aylins"], "Aylins", "Balkon.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: sein · ihr · Aylins", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>er (Jonas)</th><th>sie (Aylin)</th></tr>{tv}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>er</b> → sein · <b>sie</b> → ihr<br><b>die</b>-Wörter: + <b>e</b> (seine, ihre)<br><br>Name + <b>s</b>: <i>Aylins Wohnung, Ottos Haus</i> (kein Apostroph)<br><br>Auch: <i>die Wohnung <b>von</b> Aylin</i>.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Denk an einen Freund oder eine Freundin. Schreib.", "3 Min.")}
<div class="two"><div class="wline">Sein / Ihr Name ist</div><div class="wline">Seine / Ihre Wohnung ist</div></div>""",
    32, """<ol><li>A: Mit zwei Gegenständen zeigen: <i>sein Buch, ihr Buch, seine Tasche, ihre Tasche</i>.</li>
<li>B: Zuerst fragen: <i>Er oder sie?</i> Dann: <i>der, die oder das?</i></li>
<li>C: In C selbst wählen: <i>Sein</i> oder <i>Ihr</i>.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Aylin und sein Café</td><td><b>Aylin und ihr Café</b></td></tr>
<tr><td>Das ist sein Küche.</td><td><b>Das ist seine Küche.</b></td></tr>
<tr><td>Aylin's Fahrrad</td><td><b>Aylins Fahrrad</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["16.2", "16.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "16.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S162)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "16.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S163)}</div>
<div class="box"><h4>LAUTE</h4><b>ü</b>: <i>K<b>ü</b>che, T<b>ü</b>r</i> (Lippen wie „u“, Zunge wie „i“) &nbsp;·&nbsp; <b>sch</b>: <i><b>Sch</b>lafzimmer</i> &nbsp;·&nbsp; <b>z</b> = „ts“: <i>Wohn<b>z</b>immer</i></div>""",
    36, """<ol><li>Fehler: <i>sein / ihr</i> mit Fotos oder Personen im Buch üben.</li>
<li>4A/4B: <i>Küche</i> und <i>Kuchen</i> kontrastieren.</li></ol>""")

    # Seite 5
    gw = ["sein", "ihr", "seine", "ihre", "Sein", "Ihre"]
    gs = [("Das ist Jonas und", " Fahrrad."), ("Das ist Lena und", " Büro."), ("Herr Schneider und", " Wohnung."), ("Aylin und", " Küche."), ("Rafael wohnt hier.", " Balkon ist klein."), ("Lena ist in Hamburg.", " Schwester ist in Berlin.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("eine / ich / Wohnung / suche", "Ich suche eine Wohnung."), ("die / hat / Wohnung / Balkon / einen / ?", "Hat die Wohnung einen Balkon?"), ("ist / ihr / das / Zimmer", "Das ist ihr Zimmer.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("das Fahrrad von Aylin", "Aylins Fahrrad"), ("die Wohnung von Rafael", "Rafaels Wohnung"), ("die Schwester von Lena", "Lenas Schwester")]
    cpl = "".join(f'<li>{a} = {A(x, "min-width:34mm")}</li>' for a, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "sein oder ihr? Ergänze.", "3 Min.")}
<div class="bank">ihr · ihre · Ihre · sein · Sein · seine</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Schreib mit Name + s.", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Satz 6: <i>Ihre</i> = Lenas Schwester (Katrin, Einheit 12).</li>
<li>B: Satz 2 ist eine Frage: Verb zuerst.</li></ol>""")

    # Seite 6
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Aylins Wohnung. Lies den Plan.", "2 Min.")}
{plan_svg()}
{sub("B", "Beschreib Aylins Wohnung. Dann spiel mit der Lehrkraft.", "6 Min.")}
<div class="two"><div class="msg"><b>A:</b> Wie ist Aylins Wohnung?<br><b>B:</b> Ihre Wohnung hat ein Wohnzimmer, ein Schlafzimmer …<br><b>A:</b> Wo ist die Küche?<br><b>B:</b> Neben dem Flur.</div>
<div class="msg"><b>A:</b> Hat die Wohnung einen Balkon?<br><b>B:</b> Ja, neben dem Wohnzimmer.<br><b>A:</b> Hat sie einen Garten?<br><b>B:</b> Nein, aber das Haus hat einen Garten.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Wohnst du in einem Haus oder in einer Wohnung?</li><li>Wie viele Zimmer hat deine Wohnung?</li><li>Wo ist deine Küche?</li><li>Was ist in deinem Wohnzimmer?</li></ol>""",
    30, """<ol><li>B: <i>der Flur</i> = der Gang hinter der Tür. Die Wohnung ist <i>sie</i>.</li>
<li>C: <i>in einem, in einer, deinem</i> als feste Ausdrücke. Möbel nur, wenn der Lernende sie kennt.</li></ol>""")

    # Seite 7
    pc = [("Einheit 14", "Ich kann von einer Reise erzählen."), ("Einheit 15", "Ich kann sagen, wo etwas ist."),
          ("Einheit 16", "Ich kann eine Wohnung beschreiben."), ("Einheit 16", "Ich kann sein und ihr benutzen."), ("Einheit 16", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Meine Wohnung.</b> Schreib 4 Sätze.</p>
<div class="msg">Meine Wohnung hat … · Die Küche ist neben … · Ich habe einen / keinen …</div>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Person.</b> Schreib über einen Freund oder eine Freundin mit <i>sein</i> oder <i>ihr</i>.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Der Lernende liest seine Sätze vor. Danach kommt Einheit 17.</p>""")

    b.extra("Hörtexte", f"""
{sub("16.1", "Die Wohnung (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("16.2", "Haus und Wohnung")}
<p>{" · ".join(S162)}</p>
{sub("16.3", "Sätze")}
<p>{" · ".join(S163)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 16 - Wohnen")
