# Speak! Essenziell A1 - Einheit 25 "Das Wetter" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L23) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 25", audio_json=os.path.join(HERE, "audio_de-a1-einheit-25.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "der Regen", "der regen"), ("B", "die Sonne", "die sonne"), ("C", "der Wind", "der wind"), ("D", "die Wolke", "die wolke"),
          ("E", "das Gewitter", "das gewitter"), ("F", "der Regenschirm", "der regenschirm"), ("G", "der Schnee", "der schnee"), ("H", "der Nebel", "der nebel")]
BANK = ["das Gewitter", "der Nebel", "der Regen", "der Regenschirm", "der Schnee", "die Sonne", "der Wind", "die Wolke"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Büro."), ("Lena", "Rafael, wie ist das Wetter in Curitiba?"), ("Rafael", "Jetzt ist es warm und sonnig."),
          ("Lena", "Und hier?"), ("Rafael", "Hier ist es kalt, und es regnet."),
          ("Erzählerin", "Dialog zwei. Im Treppenhaus."), ("Herr Schneider", "Herr Costa, nehmen Sie einen Schirm, denn es regnet."), ("Rafael", "Danke! Und wie wird das Wetter am Samstag?"),
          ("Herr Schneider", "Am Samstag schneit es. Minus zwei Grad."), ("Rafael", "Schnee! Toll!"),
          ("Erzählerin", "Dialog drei. Am Telefon."), ("Jonas", "Rafael, gehen wir am Sonntag in den Park?"), ("Rafael", "Nein, denn es ist zu windig."), ("Jonas", "Dann kochen wir zu Hause."), ("Rafael", "Gute Idee!")]
S252 = BANK
S253 = ["Wie ist das Wetter?", "Es ist sonnig.", "Es ist windig und wolkig.", "Es regnet.", "Es schneit.", "Es sind zwanzig Grad.", "Ich bleibe zu Hause, denn es ist kalt.", "Der Himmel ist wolkenlos."]
PLAN = [("Hamburg", "3 Grad", "Regen"), ("Berlin", "0 Grad", "Schnee"), ("Wien", "5 Grad", "Nebel"), ("Curitiba", "24 Grad", "Sonne"), ("München", "−4 Grad", "Wind")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 25", "Das Wetter", "Wetter und Vorhersage · Es regnet. · denn",
                       [("DU KANNST", "über das Wetter sprechen und einen Grund sagen"),
                        ("SPRACHE", "es regnet · es ist sonnig · wolkenlos · …, denn es ist kalt"),
                        ("AUSSPRACHE", "w wie „v“: Wetter, Wind · sch in Schnee · ei in schneit")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ schön ☐ nicht schön</span></td>' for w in ["Sonne", "Regen", "Schnee", "Wind"])
    b.page(f"""{sec(1, "Einstieg: Das Wetter", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "25.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Gefällt dir das? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 25.2 (Seite 4).</li>
<li>B: <i>Die Sonne gefällt mir. Der Regen gefällt mir nicht.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Wetter</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Büro, Treppenhaus, Telefon</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>es</i> + Wetter · <i>-ig, -los</i> · <i>denn</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · w · sch</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Adjektive, ordnen, denn</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Wetterbericht · Pläne</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Die Wettersätze als Chunks lernen. Neu ist <b>denn</b>: Danach ändert sich nichts. <i>wird, zu windig, Gute Idee!, Himmel</i> nur verstehen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Winter in Hamburg: kalt und Regen, in Curitiba scheint die Sonne. Herr Schneider gibt Rafael einen Rat. Am Sonntag ist es zu windig für den Park.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Está frio“ = <b>Es ist kalt</b> (immer mit <i>es</i>). „Está chovendo“ = <b>Es regnet</b> (ein Verb, ohne <i>ist</i>). <i>denn</i> = „pois“: Die Wortstellung bleibt normal.</div>
<div class="box"><h4>AUDIO</h4>Track 25.1 Drei Dialoge (langsam und natürlich) · Track 25.2 Wetter · Track 25.3 Sätze</div>""")

    # Seite 2
    gr = [("In Curitiba ist es …", ["sonnig", "neblig"], "sonnig"), ("Am Samstag …", ["regnet es", "schneit es"], "schneit es"), ("Am Sonntag ist es zu …", ["windig", "heiß"], "windig")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Jetzt ist es warm und", "sonnig", "."), ("Hier ist es kalt, und es", "regnet", "."), ("Nehmen Sie einen Schirm,", "denn", " es regnet."),
          ("Am Samstag", "schneit", " es."), ("Minus zwei", "Grad", "."), ("Nein, denn es ist zu", "windig", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Wie ist das Wetter?", "10 Min.")}
<p>Wie ist das Wetter in Hamburg und in Curitiba?</p>
{audiocard(["25.1 · SLOW", "25.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "25.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "25.1 · NATURAL")}
<div class="bank">denn · Grad · regnet · schneit · sonnig · windig</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Mit Herrn Schneider <i>Sie</i>.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("die Sonne", "Es ist sonn<b>ig</b>."), ("der Wind", "Es ist wind<b>ig</b>."), ("die Wolke", "Es ist wolk<b>ig</b>."), ("der Nebel", "Es ist nebl<b>ig</b>."),
          ("die Wolke", "Es ist wolken<b>los</b>. (= keine Wolke)"), ("der Regen", "Es <b>regnet</b>."), ("der Schnee", "Es <b>schneit</b>.")]
    tv = "".join(f"<tr><td>{p}</td><td>{d}</td></tr>" for p, d in vb)
    chk = [("Es", ["regnet", "ist regnen"], "regnet", "."), ("Es ist", ["Sonne", "sonnig"], "sonnig", "."), ("Heute ist", ["es", "er"], "es", "kalt."),
           ("Ich bleibe zu Hause, denn es", ["ist kalt", "kalt ist"], "ist kalt", "."), ("Keine Wolke: Der Himmel ist", ["wolkig", "wolkenlos"], "wolkenlos", ".")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Es ist … · denn", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th>Nomen</th><th>Wetter</th></tr>{tv}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4>Wetter immer mit <b>es</b>.<br><br><b>-ig</b>: es gibt etwas.<br><b>-los</b>: ohne.<br><br><b>denn</b> = Grund. Verb auf Platz 2:<br><i>…, denn es <b>ist</b> kalt.</i><br><br><b>Es sind</b> 20 Grad.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Heute ist es {R("warm / sonnig …")}</div><div class="wline">Ich mag den Sommer, denn {R("es ist warm …")}</div></div>""",
    32, """<ol><li>A: Aus dem Fenster schauen: <i>Wie ist das Wetter jetzt?</i></li>
<li>B: Zuerst fragen: <i>Verb oder Adjektiv?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ist kalt.</td><td><b>Es ist kalt.</b></td></tr>
<tr><td>Es ist regnen.</td><td><b>Es regnet.</b></td></tr>
<tr><td>…, denn es kalt ist.</td><td><b>…, denn es ist kalt.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["25.2", "25.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "25.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S252)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "25.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S253)}</div>
<div class="box"><h4>LAUTE</h4><b>w</b> = „v“: <i><b>W</b>etter, <b>W</b>ind, <b>W</b>olke</i> &nbsp;·&nbsp; <b>sch</b>: <i><b>Sch</b>nee, <b>Sch</b>irm</i> &nbsp;·&nbsp; <b>ei</b> wie „ai“: <i>schn<b>ei</b>t</i></div>""",
    36, """<ol><li><i>sonnig, windig</i>: <i>-ig</i> klingt am Ende wie „ich“.</li></ol>""")

    # Seite 5
    gs = [("die Sonne → Es ist", "sonnig", "."), ("der Wind → Es ist", "windig", "."), ("die Wolke → Es ist", "wolkig", "."),
          ("der Regen → Es", "regnet", "."), ("der Schnee → Es", "schneit", "."), ("der Nebel → Es ist", "neblig", ".")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gs)]
    od = [("ist / wie / das Wetter / ?", "Wie ist das Wetter?"), ("regnet / heute / es", "Heute regnet es. / Es regnet heute."), ("denn / ist / es / kalt", "…, denn es ist kalt.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Ich nehme einen Schirm,", ["denn es regnet.", "denn es ist sonnig."], "denn es regnet."), ("Wir gehen in den Park,", ["denn es schneit nicht.", "denn es ist ein Gewitter."], "denn es schneit nicht."),
          ("Ich trage eine Mütze,", ["denn es ist heiß.", "denn es ist kalt."], "denn es ist kalt.")]
    cpl = "".join(f'<li>{a} {ch(o, x)}</li>' for a, o, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Welcher Grund passt?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>B: Satz 3 ist nur der zweite Teil.</li>
<li>C: Danach eigene Gründe sagen.</li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:34%'><b>{u}</b></td><td>{w}</td><td>{d}</td></tr>" for u, w, d in PLAN)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Der Wetterbericht. Frag und antworte.", "4 Min.")}
<table style="margin:0"><tr><th>Stadt</th><th>Temperatur</th><th>Wetter</th></tr>{pr}</table>
{sub("B", "Macht einen Plan. Spiel mit der Lehrkraft.", "5 Min.")}
<div class="two"><div class="msg"><b>A:</b> Wie ist das Wetter in Berlin?<br><b>B:</b> Es schneit. Es sind null Grad.<br><b>A:</b> Oh, das ist kalt!<br><b>B:</b> Ja, ich bleibe zu Hause.</div>
<div class="msg"><b>A:</b> Gehen wir in den Park?<br><b>B:</b> Nein, denn es regnet.<br><b>A:</b> Und ins Kino?<br><b>B:</b> Ja, gern!</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Wie ist heute das Wetter bei dir?</li><li>Was machst du gern, wenn es regnet?</li><li>Magst du Schnee? Warum?</li></ol>""",
    28, """<ol><li>A: <i>Wie ist das Wetter in Wien? Es ist neblig.</i></li>
<li>B: Dann mit anderen Orten wiederholen.</li>
<li>C: Frage 2: <i>Bei Regen lese ich.</i> Frage 3: <i>Ja, denn …</i></li></ol>""")

    # Seite 7
    pc = [("Einheit 23", "Ich kann um Hilfe bitten."), ("Einheit 24", "Ich kann Kleidung vergleichen."),
          ("Einheit 25", "Ich kann das Wetter beschreiben."), ("Einheit 25", "Ich kann mit denn einen Grund sagen."), ("Einheit 25", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Das Wetter in deiner Stadt.</b> Schreib 4 Sätze (Januar und Juli).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Nachricht an Jonas.</b> Du kommst nicht in den Park. Sag den Grund mit <i>denn</i>.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Einheit 26 <i>Feste</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("25.1", "Wie ist das Wetter? (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("25.2", "Wetter")}
<p>{" · ".join(S252)}</p>
{sub("25.3", "Sätze")}
<p>{" · ".join(S253)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 25 - Das Wetter")
