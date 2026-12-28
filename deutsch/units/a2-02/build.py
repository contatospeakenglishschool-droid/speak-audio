# Speak! Brücke A2 - Einheit 02 "Wohin mit dem Sofa?" (alles auf Deutsch) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
import speak_engine as _se
import grammar_ref_de
_se.SERIES = "Brücke"
setup(band="A2 · EINHEIT 02", audio_json=os.path.join(HERE, "audio_de-a2-einheit-02.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [("A", "das Sofa", "das sofa"), ("B", "der Teppich", "der teppich"), ("C", "die Lampe", "die lampe"), ("D", "der Tisch", "der tisch"),
          ("E", "das Regal", "das regal"), ("F", "das Bett", "das bett"), ("G", "der Spiegel", "der spiegel"), ("H", "der Schrank", "der schrank")]
BANK = ["das Bett", "die Lampe", "das Regal", "der Schrank", "das Sofa", "der Spiegel", "der Teppich", "der Tisch"]

SCRIPT = [("Erzählerin", "Rafael hat eine neue Wohnung. Lena und Jonas helfen beim Umzug."),
          ("Jonas", "So, hier ist das Sofa. Wohin mit dem Sofa?"),
          ("Rafael", "An die Wand, neben das Fenster, bitte."),
          ("Lena", "Und der Tisch? Wohin kommt der Tisch?"),
          ("Rafael", "Vor das Sofa. Und der Teppich kommt unter den Tisch."),
          ("Jonas", "Wo ist die Lampe? Ich finde sie nicht."),
          ("Lena", "Sie ist in der Kiste. Die Kiste steht im Flur."),
          ("Rafael", "Die Lampe kommt neben das Sofa."),
          ("Jonas", "Und das Bett? Wo steht das Bett jetzt?"),
          ("Rafael", "Es steht schon im Schlafzimmer."),
          ("Lena", "Deine Mutter kommt bald. Wo schläft sie?"),
          ("Rafael", "Sie schläft in meinem Bett. Und ich schlafe auf dem Sofa!")]
S3 = ["das Sofa steht", "der Spiegel", "die Straße", "der Stuhl", "Stell den Schrank an die Wand.", "der Sport", "die Kiste", "das Fenster"]

ROOM = """<svg viewBox="0 0 680 290" style="width:100%;display:block;margin:0 auto">
<rect x="0" y="0" width="680" height="225" fill="#f4efe8"/><rect x="0" y="225" width="680" height="65" fill="#d9cbb5"/>
<rect x="40" y="35" width="120" height="95" fill="#cfe4ea" stroke="#176074" stroke-width="4"/><path d="M100 35v95M40 82h120" stroke="#176074" stroke-width="3"/>
<ellipse cx="250" cy="260" rx="135" ry="24" fill="#77acb5"/>
<rect x="155" y="130" width="190" height="55" rx="12" fill="#176074"/><rect x="140" y="160" width="220" height="55" rx="12" fill="#1f7389"/><path d="M160 215v12M340 215v12" stroke="#333" stroke-width="6"/>
<rect x="190" y="228" width="125" height="10" fill="#7a5a3c"/><path d="M200 238v24M305 238v24" stroke="#7a5a3c" stroke-width="7"/><rect x="230" y="217" width="40" height="11" fill="#b9483c"/>
<path d="M400 227V95" stroke="#444" stroke-width="5"/><path d="M378 100l10-35h24l10 35z" fill="#e8c766"/>
<rect x="455" y="55" width="100" height="170" fill="#a9825a"/><path d="M462 100h86M462 145h86M462 190h86" stroke="#f4efe8" stroke-width="6"/>
<path d="M470 97V70M482 97V74M496 142v-28M510 142v-25M470 187v-30" stroke="#176074" stroke-width="8"/>
<ellipse cx="610" cy="100" rx="30" ry="50" fill="#dcecf0" stroke="#7a5a3c" stroke-width="6"/>
<rect x="575" y="232" width="60" height="42" fill="#c49a6c" stroke="#7a5a3c" stroke-width="3"/><path d="M575 246h60" stroke="#7a5a3c" stroke-width="3"/>
</svg>"""


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A2 · EINHEIT 02", "Wohin mit dem Sofa?", "Umzug und Möbel · <b>in, an, auf, unter, vor, neben · Wo? Wohin?</b>",
                       [("DU KANNST", "sagen, wo die Möbel sind und wohin sie kommen"),
                        ("SPRACHE", "Wo ist …? · Wohin kommt …? · auf dem Tisch · auf den Tisch"),
                        ("AUSSPRACHE", "sp und st am Anfang: Spiegel, Stuhl")])
    b.page(f"""{sec(1, "Einstieg: Möbel", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Dann schreib.", "4 Min.", "02.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Sprich mit der Lehrkraft.", "4 Min.")}
<ol><li>Was ist in deinem Zimmer?</li><li>Welches Möbelstück findest du wichtig?</li><li>Was möchtest du kaufen?</li></ol>""",
    20, """<ol><li>A: Die Wörter kennt der Lernende zum Teil aus A1 (Einheit 05). Immer mit Artikel nachsprechen lassen: heute ist der Artikel wichtig.</li>
<li>B: Kurze Antworten reichen.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>Möbel</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Der Umzug</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>Wo?</i> + Dativ · <i>Wohin?</i> + Akkusativ</td><td>3</td></tr>
<tr><td>+ Grammatik-Überblick</td><td>–</td><td>Wechselpräpositionen zum Nachschlagen</td><td>4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>4 Min.</td><td>sp und st am Anfang</td><td>5</td></tr>
<tr><td>5 Üben</td><td>9 Min.</td><td>dem, der, den, das · Wortbau</td><td>6</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Bild beschreiben · Zimmer einrichten</td><td>7</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>8</td></tr></table>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael zieht in eine neue Wohnung in Altona. Lena und Jonas helfen. Bald kommt Rafaels Mutter Ana zu Besuch.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Im Portugiesischen ist <i>na mesa</i> immer gleich. Im Deutschen nicht: <i>Es ist auf <b>dem</b> Tisch</i> (Wo?) und <i>Es kommt auf <b>den</b> Tisch</i> (Wohin?). Auch: <b>die</b> Wand, aber an <b>der</b> Wand. Das ist kein Femininum-Fehler, das ist Dativ.</div>
<div class="box"><h4>RUHIG ANFANGEN</h4>Aktiv nur <i>in, an, auf, unter, vor, neben</i>. <i>Hinter, über, zwischen</i> nur verstehen. <i>Stell …</i> als feste Form (stellen/stehen kommt in Einheit 09).</div>
<div class="box"><h4>AUDIO</h4>Track 02.1 Gespräch (langsam und natürlich) · Track 02.2 Wörter · Track 02.3 sp und st</div>""")

    # Seite 2
    qs = [("Wer hilft Rafael?", "Lena und Jonas"), ("Wohin kommt das Sofa?", "an die Wand, neben das Fenster"), ("Wohin kommt der Tisch?", "vor das Sofa"),
          ("Wo ist die Lampe?", "in der Kiste"), ("Wo schläft Rafael bald?", "auf dem Sofa")]
    ql = "".join(f"<li>{q} {A(a, 'min-width:62mm')}</li>" for q, a in qs)
    rf = [("Der Teppich kommt unter den Tisch.", "R"), ("Die Kiste steht in der Küche.", "F"), ("Das Bett steht schon im Schlafzimmer.", "R"), ("Die Mutter schläft auf dem Sofa.", "F")]
    rt = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:25mm;text-align:center'>{ch(['R', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(rf))
    b.page(f"""{sec(2, "Hören: Der Umzug", "10 Min.")}
<p>Rafael hat eine neue Wohnung. Wohin kommen die Möbel?</p>
{audiocard(["02.1 · SLOW", "02.1 · NATURAL"])}
{sub("A", "Hör zu und antworte.", "5 Min.", "02.1 · SLOW")}
<ol style="line-height:1.6">{ql}</ol>
{sub("B", "Hör noch einmal. Richtig (R) oder falsch (F)?", "3 Min.", "02.1 · NATURAL")}
<table style="margin:0">{rt}</table>
{sub("C", "Korrigiere die falschen Sätze.", "2 Min.")}
<div class="wline">{R("Die Kiste steht im Flur.")}</div><div class="wline">{R("Die Mutter schläft in Rafaels Bett.")}</div>""",
    22, """<ol><li>A: <b>langsame</b> Version. B: <b>natürliche</b> Version.</li><li><i>Der Umzug</i> = a mudança. <i>Die Kiste</i> = a caixa. <i>Der Flur</i> = o corredor. Mit Gesten zeigen.</li></ol>""")

    # Seite 3
    rl = [("<i>Wo ist die Lampe?</i> Das ist", ["ein Ort (kein Weg)", "ein Weg"], "ein Ort (kein Weg)"), ("<i>Wohin kommt der Tisch?</i> Das ist", ["ein Ort (kein Weg)", "ein Weg"], "ein Weg"),
          ("Bei <i>Wo?</i> steht der", ["Dativ", "Akkusativ"], "Dativ"), ("Bei <i>Wohin?</i> steht der", ["Dativ", "Akkusativ"], "Akkusativ"),
          ("<i>der Tisch</i>: Das Buch ist auf", ["dem", "den"], "dem"), ("<i>die Wand</i>: Der Spiegel kommt an", ["der", "die"], "die")]
    rll = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rl)
    tab = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td></tr>" for a, x, y in [
        ("der", "auf <b>dem</b> Tisch", "auf <b>den</b> Tisch"), ("das", "auf <b>dem</b> Sofa", "auf <b>das</b> Sofa"), ("die", "an <b>der</b> Wand", "an <b>die</b> Wand")])
    b.page(f"""{sec(3, "Grammatik: Wo? oder Wohin?", "10 Min.")}
{sub("A", "Lies die Tabelle. Sprich nach.", "3 Min.")}
<table style="margin:0"><tr><th></th><th>Wo? → Dativ (ist, steht)</th><th>Wohin? → Akkusativ (kommt, stell)</th></tr>{tab}</table>
<div class="box sand"><h4>REGEL</h4>Kein Weg → <b>Wo?</b> → Dativ: <i>dem, dem, der</i>. &nbsp; Mit Weg → <b>Wohin?</b> → Akkusativ: <i>den, das, die</i>.<br>in, an, auf, unter, vor, neben. <b>in + dem = im</b>, <b>in + das = ins</b>. Mehr dazu: Seite 4.</div>
{sub("B", "Wähle.", "4 Min.")}
<ol style="line-height:1.6">{rll}</ol>
{sub("C", "Frag und antworte mit der Lehrkraft. Zeig auf die Fotos von Seite 1.", "3 Min.")}
<div class="bank">Wo ist das Buch? – Auf dem … / Unter dem … &nbsp;·&nbsp; Wohin kommt die Lampe? – Neben das … / An die …</div>""",
    18, """<ol><li>C: Mit echten Gegenständen (Stift, Buch, Glas): erst hinlegen (<i>Wohin?</i>), dann fragen <i>Wo ist er jetzt?</i></li></ol>""")

    grammar_ref_de.wechselpraepositionen(b)

    # Seite 5
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th><th>Warum?</th></tr>
<tr><td>Das Buch ist auf den Tisch.</td><td><b>Das Buch ist auf dem Tisch.</b></td><td><i>Wo?</i> → Dativ</td></tr>
<tr><td>Die Lampe kommt neben dem Sofa.</td><td><b>Die Lampe kommt neben das Sofa.</b></td><td><i>Wohin?</i> → Akkusativ</td></tr>
<tr><td>Wo kommt der Tisch?</td><td><b>Wohin kommt der Tisch?</b></td><td>mit Weg: <i>wohin</i></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "4 Min.")}
{audiocard(["02.2", "02.3"])}
{sub("A", "Hör zu und sprich nach. Am Anfang: sp = schp, st = scht.", "2 Min.", "02.3")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S3)}</div>
{sub("B", "Lies laut. Wo hörst du sch?", "2 Min.")}
<div class="bank" style="font-weight:600">Stuhl – Kiste &nbsp;·&nbsp; Spiegel – Wespe &nbsp;·&nbsp; stellen – Fenster &nbsp;·&nbsp; Sport – Post</div>""",
    34, """<ol><li>A: <i>sp/st</i> nur am Anfang (auch im Wort: <i>ver<b>st</b>ehen</i>) = [ʃp, ʃt]. In <i>Kiste, Fenster, Wespe, Post</i> bleibt [s]. Ohne <i>i</i> davor: nicht <i>ischpiegel</i>.</li></ol>""")

    # Seite 6
    gp = [("Die Lampe ist neben ", "dem", " Bett. (das)"), ("Stell die Lampe neben ", "das", " Bett. (das)"), ("Der Teppich liegt unter ", "dem", " Tisch. (der)"),
          ("Der Teppich kommt unter ", "den", " Tisch. (der)"), ("Der Spiegel ist an ", "der", " Wand. (die)"), ("Der Spiegel kommt an ", "die", " Wand. (die)")]
    gpl = [f'<li value="{i+1}">{a}{A(x, "min-width:14mm")}{z}</li>' for i, (a, x, z) in enumerate(gp)]
    pf = [("das Sofa · vor · der Schrank (Wo?)", "Das Sofa steht vor dem Schrank."), ("die Kiste · unter · das Bett (Wohin?)", "Die Kiste kommt unter das Bett."),
          ("das Regal · in · das Schlafzimmer (Wohin?)", "Das Regal kommt ins Schlafzimmer.")]
    pfl = "".join(f'<li>{q}<div class="wline">{R(a)}</div></li>' for q, a in pf)
    wb = [("wohnen + das Zimmer = das", "Wohnzimmer"), ("schlafen + das Zimmer = das", "Schlafzimmer"), ("die Bücher + das Regal = das", "Bücherregal"), ("die Kleider + der Schrank = der", "Kleiderschrank")]
    wbl = [f'<li value="{i+1}">{a} {A(x, "min-width:32mm")}</li>' for i, (a, x) in enumerate(wb)]
    b.page(f"""{sec(5, "Üben", "9 Min.")}
{sub("A", "Ergänze: dem, der, den, das, die.", "3 Min.")}
{twocol(gpl, 3)}
{sub("B", "Schreib Sätze. Nimm steht oder kommt.", "4 Min.")}
<ol>{pfl}</ol>
{sub("C", "Wortbau: ein neues Wort.", "2 Min.")}
<ol>{"".join(wbl)}</ol>
<div class="box"><h4>TIPP</h4>Das <b>letzte</b> Wort gibt den Artikel: <i>der Schrank → der Kleiderschrank</i>.</div>""",
    24, """<ol><li>A: Zuerst fragen: <i>Wo oder wohin?</i> Dann: <i>der, das oder die?</i></li></ol>""")

    # Seite 7
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Beschreib das Bild. Die Lehrkraft fragt: Wo ist …?", "6 Min.")}
{ROOM}
<div class="bank">das Sofa · der Tisch · der Teppich · die Lampe · das Regal · der Spiegel · das Buch · die Kiste · das Fenster</div>
{sub("B", "Du ziehst um. Die Lehrkraft hilft und fragt: Wohin mit dem Sofa?", "6 Min.")}
<div class="two"><div class="box sand" style="margin-top:1mm"><h4>DIE LEHRKRAFT FRAGT</h4>Wohin mit dem Sofa? · Wohin kommt der Schrank? · Wo ist jetzt die Lampe?</div>
<div class="box" style="margin-top:1mm"><h4>SO ANTWORTEST DU</h4>An die Wand, bitte. · Neben das Fenster. · Jetzt ist sie neben dem Bett.</div></div>""",
    26, """<ol><li>A: Das Buch ist auf dem Tisch, die Kiste steht vor dem Spiegel, der Teppich liegt unter dem Tisch, die Lampe steht zwischen dem Sofa und dem Regal (nur verstehen).</li>
<li>B: Der Lernende sagt, die Lehrkraft „trägt“ die Möbel. Nur <i>Dativ/Akkusativ</i> am Ende korrigieren. Danach Rollen tauschen.</li></ol>""")

    # Seite 8
    pc = [("A2 · 01", "Ich kann mit war, hatte und Perfekt über früher sprechen."), ("A2 · 02", "Ich kann Möbel nennen."),
          ("A2 · 02", "Ich kann sagen, wo etwas ist (Dativ)."), ("A2 · 02", "Ich kann sagen, wohin etwas kommt (Akkusativ).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:18mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>Mein Zimmer (50–75 Wörter).</b> Beschreib dein Zimmer: Was ist im Zimmer? Wo sind die Möbel? Was möchtest du ändern? Wohin kommt es?</p>
<div class="bank">In meinem Zimmer ist … · Neben dem … steht … · An der Wand … · Ich möchte … an die Wand stellen.</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    26, """<p>Beispiel: <i>In meinem Zimmer sind ein Bett, ein Schrank und ein Tisch. Das Bett steht an der Wand. Neben dem Bett steht eine Lampe. Der Tisch steht vor dem Fenster. Der Stuhl steht vor dem Tisch. Ich möchte einen Teppich kaufen. Er kommt vor das Bett.</i><br>Nächste Stunde: Einheit 03, <i>Raus in die Natur</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("02.1", "Der Umzug (langsam und natürlich)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("02.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("02.3", "sp und st")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Brücke 02 - Wohin mit dem Sofa")
