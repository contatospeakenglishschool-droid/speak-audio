# Speak! Essenziell A1 - Einheit 17 "Stadt oder Land?" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L15) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 17", audio_json=os.path.join(HERE, "audio_de-a1-einheit-17.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "der Wald", "der wald"), ("B", "die Insel", "die insel"), ("C", "das Dorf", "das dorf"), ("D", "der Baum", "der baum"),
          ("E", "die Stadt", "die stadt"), ("F", "der Fluss", "der fluss"), ("G", "die Wiese", "die wiese"), ("H", "das Feld", "das feld")]
BANK = ["der Baum", "das Dorf", "das Feld", "der Fluss", "die Insel", "die Stadt", "der Wald", "die Wiese"]

SCRIPT = [("Erzählerin", "Dialog eins. In Aylins Wohnung."), ("Jonas", "Hallo, Aylin! Ich helfe dir."), ("Aylin", "Danke, das ist nett!"),
          ("Jonas", "Gefällt dir die Wohnung?"), ("Aylin", "Ja, sie gefällt mir sehr."),
          ("Erzählerin", "Dialog zwei. Am Sonntag auf dem Land."), ("Lena", "Gefällt dir das Dorf, Rafael?"),
          ("Rafael", "Ja, der Wald und die Wiesen gefallen mir."), ("Lena", "Und? Stadt oder Land?"),
          ("Rafael", "Die Stadt. Hier ist es ruhig, aber in Hamburg gibt es Cafés und Museen."), ("Lena", "Mir gefällt das Land."),
          ("Erzählerin", "Dialog drei. Im Treppenhaus."), ("Herr Schneider", "Herr Costa, gefällt Ihnen Hamburg?"),
          ("Rafael", "Ja, Hamburg gefällt mir sehr. Ich helfe Ihnen, Herr Schneider."), ("Herr Schneider", "Ich danke Ihnen!")]
S172 = BANK
S173 = ["Gefällt dir die Stadt?", "Ja, sie gefällt mir.", "Die Berge gefallen mir.", "Gefällt Ihnen Hamburg?", "Ich helfe dir.", "Ich danke Ihnen.", "Auf dem Land ist es ruhig."]
PRO = [("In der Stadt gibt es Cafés und Museen.", "Auf dem Land gibt es Wälder und Wiesen."), ("Die U-Bahn ist nah.", "Es ist ruhig."),
       ("Es ist laut.", "Der Bus kommt nicht oft."), ("Die Wohnung ist teuer.", "Die Wohnung ist billig.")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 17", "Stadt oder Land?", "Landschaft · Gefällt dir …? · mir, dir, Ihnen",
                       [("DU KANNST", "sagen, was dir gefällt, und Hilfe anbieten"),
                        ("SPRACHE", "es gefällt mir / dir / Ihnen · die Berge gefallen mir · ich helfe dir · ich danke Ihnen"),
                        ("AUSSPRACHE", "ä wie in gefällt · ie wie in Wiese · langes i in Ihnen")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ schön ☐ nicht schön</span></td>' for w in ["Stadt", "Dorf", "Wald", "Insel"])
    b.page(f"""{sec(1, "Einstieg: Stadt und Land", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "17.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 17.2 (Seite 4). Wiederholung zuerst: <i>Hat deine Wohnung einen Balkon?</i></li>
<li>B: <i>Die Insel? Schön!</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Stadt und Land</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Wohnung, Dorf, Treppenhaus</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>mir, dir, Ihnen</i> · <i>gefallen, helfen, danken</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · ä · ie</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>gefällt / gefallen, ordnen, mir / dir</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Stadt oder Land? Meine Meinung</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu sind drei Wörter: <b>mir, dir, Ihnen</b>, mit drei Verben als Chunks: <i>Es gefällt mir. Ich helfe dir. Ich danke Ihnen.</i> <i>gibt es, lieber, auf dem Land</i> sind feste Ausdrücke.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Jonas hilft Aylin in der neuen Wohnung. Am Sonntag sind Lena und Rafael auf dem Land: Lena gefällt das Land, Rafael die Stadt. Im Treppenhaus hilft Rafael Herrn Schneider.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4><i>gefallen</i> funktioniert wie <i>agradar</i>: Die Sache ist das Subjekt. „Eu gosto da cidade“ = <b>Die Stadt gefällt mir</b> (nicht <i>Ich gefalle die Stadt</i> ✗). Und „eu te ajudo“ = <b>Ich helfe dir</b> (nicht <i>dich</i>).</div>
<div class="box"><h4>AUDIO</h4>Track 17.1 Drei Dialoge (langsam und natürlich) · Track 17.2 Stadt und Land · Track 17.3 Sätze</div>""")

    # Seite 2
    gr = [("Jonas … Aylin.", ["hilft", "dankt"], "hilft"), ("Rafael wählt …", ["die Stadt", "das Land"], "die Stadt"), ("Lena gefällt …", ["die Stadt", "das Land"], "das Land")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich helfe", "dir", "."), ("Ja, sie gefällt", "mir", " sehr."), ("Der Wald und die Wiesen", "gefallen", " mir."),
          ("Hier ist es", "ruhig", "."), ("Gefällt", "Ihnen", " Hamburg?"), ("Ich", "danke", " Ihnen!")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Gefällt dir das?", "10 Min.")}
<p>Stadt oder Land? Was gefällt Aylin, Lena und Rafael?</p>
{audiocard(["17.1 · SLOW", "17.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "17.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "17.1 · NATURAL")}
<div class="bank">danke · dir · gefallen · Ihnen · mir · ruhig</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>ruhig</i> mit Geste (Finger vor den Mund), <i>laut</i> mit den Ohren.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Der Lernende ist zuerst Aylin, dann Rafael (<i>Sie</i> mit Herrn Schneider).</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("ich", "mir", "Die Stadt gefällt mir."), ("du", "dir", "Ich helfe dir."), ("Sie", "Ihnen", "Ich danke Ihnen.")]
    tv = "".join(f"<tr><td>{p}</td><td><b>{d}</b></td><td>{e}</td></tr>" for p, d, e in vb)
    chk = [("Das Dorf", ["gefällt", "gefallen"], "gefällt", "mir."), ("Die Wiesen", ["gefällt", "gefallen"], "gefallen", "mir."), ("Aylin, ich helfe", ["dich", "dir"], "dir", "."),
           ("Herr Schneider, gefällt", ["dir", "Ihnen"], "Ihnen", "der Park?"), ("Du hilfst", ["mir", "mich"], "mir", ". Danke!")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: mir · dir · Ihnen", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th></th><th>Beispiel</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th>Sache</th><th>Verb</th><th>Person</th></tr><tr><td>Die Stadt</td><td><b>gefällt</b></td><td>mir.</td></tr><tr><td>Die Berge</td><td><b>gefallen</b></td><td>mir.</td></tr></table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>gefallen · helfen · danken</b> + mir / dir / Ihnen.<br><br>Eine Sache: <b>gefällt</b> · zwei oder mehr: <b>gefallen</b>.<br><br><b>helfen</b>: ich helfe, du <b>hilfst</b>.<br><br>Frage: <i>Gefällt dir …? / Gefällt Ihnen …?</i></div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Mir gefällt {R("die Stadt / das Land …")}</div><div class="wline">Mir gefallen {R("die Berge / die Inseln …")}</div></div>""",
    32, """<ol><li>A: Mit dem Finger zeigen: die Sache → das Verb → die Person.</li>
<li>B: Zuerst fragen: <i>eine Sache oder mehr?</i></li>
<li>C: <i>Mir gefällt …</i> steht oft am Anfang: gleiche Bedeutung.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich gefalle die Stadt.</td><td><b>Die Stadt gefällt mir.</b></td></tr>
<tr><td>Ich helfe dich.</td><td><b>Ich helfe dir.</b></td></tr>
<tr><td>Die Berge gefällt mir.</td><td><b>Die Berge gefallen mir.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["17.2", "17.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "17.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S172)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "17.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S173)}</div>
<div class="box"><h4>LAUTE</h4><b>ä</b>: <i>gef<b>ä</b>llt</i> (kurz) &nbsp;·&nbsp; <b>ie</b> und <b>ih</b> = langes „i“: <i>W<b>ie</b>se, <b>Ih</b>nen</i> &nbsp;·&nbsp; <b>ss</b>: Vokal davor kurz: <i>Flu<b>ss</b></i></div>""",
    36, """<ol><li>Fehler 1 mit <i>agradar</i> erklären (nur die Idee), dann drei Sätze bilden.</li>
<li>4A/4B: <i>mir</i> und <i>mich</i> nur hören lassen, <i>mich</i> noch nicht üben.</li></ol>""")

    # Seite 5
    gw = ["gefällt", "gefallen", "mir", "dir", "Ihnen", "danke"]
    gs = [("Der Fluss", " mir."), ("Die Bäume", " mir."), ("Ich wohne auf dem Land. Das gefällt", " sehr."), ("Lena, gefällt", " die Insel?"), ("Herr Schneider, ich helfe", "."), ("Ich", " dir!")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:18mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("gefällt / dir / das Dorf / ?", "Gefällt dir das Dorf?"), ("dir / ich / helfe", "Ich helfe dir."), ("gefallen / die Wiesen / mir", "Die Wiesen gefallen mir.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Hier ist es nicht laut. Es ist", "ruhig"), ("800 Euro? Die Wohnung ist", "teuer"), ("Nur 2 Euro? Das ist", "billig")]
    cpl = "".join(f'<li>{a} {A(x, "min-width:20mm")}.</li>' for a, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">danke · dir · gefallen · gefällt · Ihnen · mir</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "billig, ruhig oder teuer?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Satz 1 eine Sache, Satz 2 mehr als eine.</li>
<li>C: Wörter von Seite 6.</li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:50%'>{x}</td><td>{y}</td></tr>" for x, y in PRO)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Stadt und Land. Lies. Was ist gut? Markiere + oder −.", "3 Min.")}
<table style="margin:0"><tr><th>die Stadt</th><th>das Land</th></tr>{pr}</table>
{sub("B", "Sprich mit der Lehrkraft.", "5 Min.")}
<div class="two"><div class="msg"><b>A:</b> Stadt oder Land?<br><b>B:</b> Die Stadt. Die Cafés gefallen mir.<br><b>A:</b> Aber es ist laut!<br><b>B:</b> Ja, aber die U-Bahn ist nah.</div>
<div class="msg"><b>A:</b> Gefällt Ihnen das Land?<br><b>B:</b> Ja, es gefällt mir. Es ist ruhig.<br><b>A:</b> Ich helfe Ihnen.<br><b>B:</b> Danke, das ist nett!</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Wo wohnst du: in der Stadt oder auf dem Land?</li><li>Was gefällt dir in deiner Stadt?</li><li>Was gefällt dir nicht?</li><li>Wer hilft dir oft?</li></ol>""",
    30, """<ol><li>A: Keine feste Lösung: der Lernende entscheidet. Kurz begründen lassen.</li>
<li>B: Zweiter Dialog formell (<i>Ihnen</i>).</li>
<li>C: <i>Mir gefällt … nicht.</i> Frage 4: <i>Meine Familie hilft mir.</i></li></ol>""")

    # Seite 7
    pc = [("Einheit 15", "Ich kann sagen, wo etwas ist."), ("Einheit 16", "Ich kann eine Wohnung beschreiben."),
          ("Einheit 17", "Ich kann sagen, was mir gefällt."), ("Einheit 17", "Ich kann Hilfe anbieten und danken."), ("Einheit 17", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Stadt oder Land?</b> Schreib 4 Sätze.</p>
<div class="msg">Mir gefällt … · Mir gefallen … · In der Stadt gibt es … · Auf dem Land ist es …</div>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Nachricht an Lena.</b> Frag: Gefällt dir …? Und biete Hilfe an.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Wiederholung 2 (Einheiten 10–17).</p>""")

    b.extra("Hörtexte", f"""
{sub("17.1", "Gefällt dir das? (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("17.2", "Stadt und Land")}
<p>{" · ".join(S172)}</p>
{sub("17.3", "Sätze")}
<p>{" · ".join(S173)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 17 - Stadt oder Land")
