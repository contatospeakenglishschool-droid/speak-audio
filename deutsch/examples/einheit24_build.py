# Speak! Essenziell A1 - Einheit 24 "Kleidung" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L22) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 24", audio_json=os.path.join(HERE, "audio_de-a1-einheit-24.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "die Jacke", "die jacke"), ("B", "die Schuhe", "die schuhe"), ("C", "das Kleid", "das kleid"), ("D", "das Hemd", "das hemd"),
          ("E", "die Mütze", "die mütze"), ("F", "die Hose", "die hose"), ("G", "das T-Shirt", "das t-shirt"), ("H", "der Pullover", "der pullover")]
BANK = ["das Hemd", "die Hose", "die Jacke", "das Kleid", "die Mütze", "der Pullover", "die Schuhe", "das T-Shirt"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Geschäft."), ("Lena", "Die Jacke hier ist schöner als die da."), ("Rafael", "Ja, aber sie ist auch teurer."),
          ("Verkäufer", "Diese Jacke ist genauso warm wie die da."), ("Rafael", "Und billiger?"), ("Verkäufer", "Ja, sie ist billiger."),
          ("Erzählerin", "Dialog zwei. An der Kasse."), ("Verkäufer", "Welche Jacke gefällt Ihnen besser?"), ("Rafael", "Die hier gefällt mir am besten."),
          ("Verkäufer", "Sie ist auch am wärmsten."), ("Rafael", "Gut, dann nehme ich sie."),
          ("Erzählerin", "Dialog drei. Im Café."), ("Aylin", "Oh, deine Jacke ist toll!"), ("Rafael", "Danke. In Curitiba trage ich lieber T-Shirts."),
          ("Aylin", "Und was trägst du am liebsten?"), ("Rafael", "Am liebsten Jeans und Pullover.")]
S242 = BANK
S243 = ["Die Jacke ist teurer.", "Das Hemd ist billiger als die Hose.", "Er ist genauso warm wie der Pullover.", "Das gefällt mir besser.", "Ich trage lieber T-Shirts.", "Was trägst du am liebsten?", "Die ist am schönsten.", "Ich nehme sie."]
PLAN = [("die Jacke A", "40 Euro", "warm"), ("die Jacke B", "80 Euro", "sehr warm"), ("die Jacke C", "120 Euro", "sehr, sehr warm")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 24", "Kleidung", "Einkaufen · Was gefällt dir besser? · vergleichen",
                       [("DU KANNST", "Kleidung vergleichen und sagen, was du lieber magst"),
                        ("SPRACHE", "teurer als · genauso … wie · besser, lieber · am besten, am liebsten"),
                        ("AUSSPRACHE", "ü wie in Mütze · sch wie in Schuhe · Akzent: puLLOver")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["Hemd", "Kleid", "Mütze", "T-Shirt"])
    b.page(f"""{sec(1, "Einstieg: Kleidung", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "24.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Was trägst du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 24.2 (Seite 4). <i>die Schuhe</i> ist Plural.</li>
<li>B: <i>Ein Hemd? Oft. Ein Kleid? Nie.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Kleidung</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Geschäft, Kasse, Café</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Komparativ · Superlativ · <i>als, wie</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · ü · sch</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>-er, als / wie, ordnen</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Jacken vergleichen · im Geschäft</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Zuerst <b>-er + als</b>, dann <b>besser / lieber</b> und <b>am besten / am liebsten</b>. <i>die da, diese, welche, an der Kasse, Jeans</i> nur verstehen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Es ist kalt in Hamburg. Rafael kauft mit Lena eine Winterjacke. Im Café sieht Aylin die neue Jacke.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Mais bonito“ = <b>schöner</b> (nicht <i>mehr schön</i>). „Do que“ = <b>als</b>, „tão … quanto“ = <b>genauso … wie</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 24.1 Drei Dialoge (langsam und natürlich) · Track 24.2 Kleidung · Track 24.3 Sätze</div>""")

    # Seite 2
    gr = [("Die Jacke kauft …", ["Rafael", "Lena"], "Rafael"), ("Er nimmt die Jacke, sie ist …", ["am billigsten", "am besten"], "am besten"), ("In Curitiba trägt er lieber …", ["T-Shirts", "Pullover"], "T-Shirts")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Die Jacke hier ist schöner", "als", " die da."), ("Ja, aber sie ist auch", "teurer", "."), ("Sie ist genauso warm", "wie", " die da."),
          ("Die hier gefällt mir am", "besten", "."), ("Ich trage", "lieber", " T-Shirts."), ("Was trägst du am", "liebsten", "?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Welche Jacke?", "10 Min.")}
<p>Rafael braucht eine Jacke. Welche ist besser?</p>
{audiocard(["24.1 · SLOW", "24.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "24.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "24.1 · NATURAL")}
<div class="bank">als · besten · lieber · liebsten · teurer · wie</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>warm, kalt</i> mit Gesten.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("billig", "billig<b>er</b>", "am billig<b>sten</b>"), ("schön", "schön<b>er</b>", "am schön<b>sten</b>"), ("warm", "w<b>ä</b>rm<b>er</b>", "am w<b>ä</b>rm<b>sten</b>"),
          ("teuer", "teur<b>er</b>", "am teuer<b>sten</b>"), ("gut", "<b>besser</b>", "am <b>besten</b>"), ("gern", "<b>lieber</b>", "am <b>liebsten</b>")]
    tv = "".join(f"<tr><td>{p}</td><td>{k}</td><td>{s}</td></tr>" for p, k, s in vb)
    chk = [("Das Hemd ist billiger", ["als", "wie"], "als", "die Hose."), ("Die Mütze ist genauso teuer", ["als", "wie"], "wie", "das T-Shirt."), ("Die Schuhe sind", ["schöner", "mehr schön"], "schöner", "."),
           ("Der Pullover gefällt mir", ["guter", "besser"], "besser", "."), ("Ich trage am", ["lieber", "liebsten"], "liebsten", "Hosen.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: besser als · am besten", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>+</th><th>++</th></tr>{tv}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4>Vergleich: <b>-er + als</b><br><i>Die Jacke ist teurer als das Hemd.</i><br><br>Gleich: <b>genauso … wie</b><br><i>genauso warm wie</i><br><br>Nummer eins: <b>am …sten</b></div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich trage lieber {R("T-Shirts als Hemden …")}</div><div class="wline">Am liebsten trage ich {R("Jeans / Pullover …")}</div></div>""",
    32, """<ol><li>A: Mit drei Dingen zeigen: klein → mehr → Nummer eins.</li>
<li>B: Zuerst fragen: <i>anders (als) oder gleich (wie)?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Die Jacke ist mehr schön.</td><td><b>Die Jacke ist schöner.</b></td></tr>
<tr><td>Sie ist teurer wie das Hemd.</td><td><b>Sie ist teurer als das Hemd.</b></td></tr>
<tr><td>Ich mag T-Shirts mehr gern.</td><td><b>Ich mag T-Shirts lieber.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["24.2", "24.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "24.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S242)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "24.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S243)}</div>
<div class="box"><h4>LAUTE</h4><b>ü</b>: <i>M<b>ü</b>tze</i> &nbsp;·&nbsp; <b>sch</b>: <i><b>Sch</b>uhe, <b>sch</b>ön</i> &nbsp;·&nbsp; <b>ä</b>: <i>w<b>ä</b>rmer</i> &nbsp;·&nbsp; Akzent: <i>PuLLOver, T-Shirt</i> wie im Englischen</div>""",
    36, """<ol><li><i>schön</i> und <i>schon</i> vergleichen.</li></ol>""")

    # Seite 5
    gs = [("billig → Das T-Shirt ist", "billiger", "."), ("schön → Das Kleid ist", "schöner", "."), ("warm → Der Pullover ist", "wärmer", "."),
          ("gut → Die Schuhe sind", "besser", "."), ("gern → Ich trage", "lieber", " Hosen."), ("teuer → Die Jacke ist am", "teuersten", ".")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gs)]
    od = [("ist / als / die Jacke / teurer / das Hemd", "Die Jacke ist teurer als das Hemd."), ("am liebsten / du / was / trägst / ?", "Was trägst du am liebsten?"), ("nehme / ich / sie", "Ich nehme sie.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Die Mütze kostet 10 Euro, die Jacke 80. Die Mütze ist billiger", "als"), ("Hemd: 30 Euro. Hose: 30 Euro. Das Hemd ist genauso teuer", "wie")]
    cpl = "".join(f'<li>{a} {A(x, "min-width:16mm")} {"die Jacke." if x == "als" else "die Hose."}</li>' for a, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "als oder wie?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Bei 3 an den Umlaut erinnern.</li>
<li>C: Dann mit echten Preisen weitersprechen.</li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:34%'><b>{u}</b></td><td>{w}</td><td>{d}</td></tr>" for u, w, d in PLAN)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Vergleiche die Jacken: billiger, teurer, wärmer, am besten.", "4 Min.")}
<table style="margin:0"><tr><th>Jacke</th><th>Preis</th><th>Wie warm?</th></tr>{pr}</table>
{sub("B", "Im Geschäft. Spiel mit der Lehrkraft.", "5 Min.")}
<div class="two"><div class="msg"><b>A:</b> Kann ich Ihnen helfen?<br><b>B:</b> Ja, ich suche eine Jacke.<br><b>A:</b> Diese Jacke ist sehr warm.<br><b>B:</b> Sie ist schön. Ich nehme sie.</div>
<div class="msg"><b>A:</b> Was gefällt dir besser?<br><b>B:</b> Das Hemd hier.<br><b>A:</b> Aber es ist teurer!<br><b>B:</b> Ja, aber es ist am schönsten.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Was trägst du am liebsten?</li><li>Was trägst du heute?</li><li>Was ist in Brasilien billiger: Schuhe oder T-Shirts?</li></ol>""",
    28, """<ol><li>A: <i>Jacke A ist billiger als B. C ist am wärmsten.</i></li>
<li>B: Dann Rollen tauschen.</li>
<li>C: Bei 3 genügt <i>T-Shirts</i>.</li></ol>""")

    # Seite 7
    pc = [("Einheit 22", "Ich kann sagen, wie ich früher war."), ("Einheit 23", "Ich kann um Hilfe bitten."),
          ("Einheit 24", "Ich kann Kleidung vergleichen."), ("Einheit 24", "Ich kann sagen, was ich lieber mag."), ("Einheit 24", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Meine Kleidung.</b> Schreib 4 Sätze mit <i>lieber … als</i> und <i>am liebsten</i>.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Vergleiche zwei Städte</b> (schöner, größer, billiger).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p><i>groß → größer</i> (mit Umlaut). Nächste Stunde: Einheit 25 <i>Das Wetter</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("24.1", "Welche Jacke? (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("24.2", "Kleidung")}
<p>{" · ".join(S242)}</p>
{sub("24.3", "Sätze")}
<p>{" · ".join(S243)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 24 - Kleidung")
