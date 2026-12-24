# Speak! Essenziell A1 - Einheit 14 "Auf Reisen" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L12) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 14", audio_json=os.path.join(HERE, "audio_de-a1-einheit-14.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "der Strand", "der strand"), ("B", "der Koffer", "der koffer"), ("C", "die Berge", "die berge"), ("D", "das Hotel", "das hotel"),
          ("E", "das Zelt", "das zelt"), ("F", "der See", "der see"), ("G", "der Flughafen", "der flughafen"), ("H", "das Meer", "das meer")]
BANK = ["die Berge", "der Flughafen", "das Hotel", "der Koffer", "das Meer", "der See", "der Strand", "das Zelt"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Büro."), ("Lena", "Rafael, bist du im Januar nach Brasilien geflogen?"),
          ("Rafael", "Ja, ich bin nach Curitiba geflogen. In Brasilien ist im Januar Sommer! Und du?"), ("Lena", "Ich bin im Juli nach Spanien geflogen."),
          ("Erzählerin", "Dialog zwei. Im Café."), ("Rafael", "Aylin, wohin bist du im August gefahren?"),
          ("Aylin", "Ich bin nach Italien gefahren. Ich bin jeden Tag zum Strand gegangen."), ("Rafael", "Bist du im Hotel geblieben?"),
          ("Aylin", "Nein, ich habe im Zelt geschlafen!"),
          ("Erzählerin", "Dialog drei. Im Treppenhaus."), ("Jonas", "Ich bin im September nach Österreich gefahren."), ("Rafael", "Nach Wien?"),
          ("Jonas", "Ja, nach Wien. Und dann in die Berge. Ich bin viel gewandert."), ("Rafael", "Super!")]
S142 = BANK
S143 = ["Wohin bist du gefahren?", "Ich bin nach Italien gefahren.", "Ich bin nach Brasilien geflogen.", "Bist du im Hotel geblieben?", "Ich bin viel gewandert.", "Ich bin zum Strand gegangen.", "Im Juli, im August, im Sommer."]
TRIPS = [("Wann?", "im Juli", "im August", "im September"), ("Wohin?", "nach Spanien", "nach Italien", "nach Österreich"),
         ("Wie?", "mit dem Flugzeug", "mit dem Auto", "mit dem Zug"), ("Wo?", "im Hotel", "im Zelt", "bei Freunden"), ("Was?", "schwimmen: nein · lesen: ja", "zum Strand gehen", "wandern")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 14", "Auf Reisen", "Urlaub · Perfekt mit sein · nach Italien · im Sommer",
                       [("DU KANNST", "von einer Reise erzählen und nach einer Reise fragen"),
                        ("SPRACHE", "ich bin … gefahren · geflogen · gegangen · geblieben · gewandert · nach Brasilien · im Juli"),
                        ("AUSSPRACHE", "ei und ie: bleiben, geblieben · w wie „v“: Wien, wandern")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ gern ☐ nicht gern</span></td>' for w in ["Meer", "Berge", "Hotel", "Zelt"])
    b.page(f"""{sec(1, "Einstieg: Urlaub", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "14.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 14.2 (Seite 4). <i>die Berge</i> ist Plural. Wiederholung zuerst: <i>Was hast du gestern gemacht?</i></li>
<li>B: <i>Meer? Gern! Zelt? Nicht gern.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Reisewörter mit Fotos</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Büro, Café, Treppenhaus: drei Reisen</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Perfekt mit <i>sein</i> · <i>nach</i> · <i>im</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · ei / ie · w</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>bin / habe, ordnen, nach / im</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Drei Reisen und meine Reise</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu ist eine Idee: Verben der <b>Bewegung</b> (und <i>bleiben</i>) nehmen <b>sein</b>. Nur fünf Partizipien lernen. <i>zum Strand, in die Berge, im Zelt, bei Freunden</i> sind feste Ausdrücke (nicht erklären).</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Alle erzählen vom Urlaub: Rafael war im Januar in Curitiba, Lena in Spanien (Juli), Aylin in Italien mit dem Zelt (August), Jonas in Wien und in den Bergen (September).</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Im Portugiesischen gibt es nur eine Form (<i>fui, viajei</i>). Auf Deutsch wählt man: <i>Ich <b>habe</b> gelesen</i>, aber <i>Ich <b>bin</b> gefahren</i>. „Fui para o Brasil“ = <b>Ich bin nach Brasilien geflogen</b> (nicht <i>zu Brasilien</i>).</div>
<div class="box"><h4>AUDIO</h4>Track 14.1 Drei Dialoge (langsam und natürlich) · Track 14.2 Reisewörter · Track 14.3 Sätze</div>""")

    # Seite 2
    gr = [("Lena ist nach … geflogen.", ["Italien", "Spanien"], "Spanien"), ("Aylin hat im … geschlafen.", ["Hotel", "Zelt"], "Zelt"), ("Jonas ist viel …", ["gewandert", "geschwommen"], "gewandert")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich bin nach Curitiba", "geflogen", "."), ("Wohin bist du im August", "gefahren", "?"), ("Ich bin jeden Tag zum Strand", "gegangen", "."),
          ("Bist du im Hotel", "geblieben", "?"), ("Ich bin im September", "nach", " Österreich gefahren."), ("In Brasilien ist", "im", " Januar Sommer.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Wohin bist du gefahren?", "10 Min.")}
<p>Rafael, Lena, Aylin und Jonas sprechen über Reisen.</p>
{audiocard(["14.1 · SLOW", "14.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "14.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "14.1 · NATURAL")}
<div class="bank">geblieben · gefahren · geflogen · gegangen · im · nach</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen. <i>das Treppenhaus</i> = dort, wo die Treppe ist.</li>
<li>C: Der Lernende ist Rafael, dann Aylin.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("ich", "bin", "gefahren"), ("du", "bist", "geflogen"), ("er / sie", "ist", "gegangen"), ("Sie / wir", "sind", "geblieben")]
    tv = "".join(f"<tr><td>{p}</td><td><b>{h}</b></td><td>… {g}</td></tr>" for p, h, g in vb)
    chk = [("Ich", ["habe", "bin"], "bin", "nach Berlin gefahren."), ("Ich", ["habe", "bin"], "habe", "ein Buch gelesen."),
           ("Er ist", ["zu", "nach"], "nach", "Brasilien geflogen."), ("Wir sind", ["im", "in"], "im", "Juli gewandert."), ("Ich bin im Hotel", ["gebleibt", "geblieben"], "geblieben", ".")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Perfekt mit sein", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>sein</th><th>Partizip</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th>Infinitiv</th><th>Partizip</th></tr><tr><td>fahren · fliegen</td><td>gefahren · geflogen</td></tr><tr><td>gehen · wandern</td><td>gegangen · gewandert</td></tr><tr><td>bleiben</td><td>geblieben</td></tr></table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>sein</b>: Bewegung von A nach B (fahren, fliegen, gehen, wandern) und <i>bleiben</i>.<br><b>haben</b>: fast alle anderen Verben.<br><br><b>nach</b> + Stadt / Land: nach Wien, nach Italien.<br><b>im</b> + Monat / Jahreszeit: im Juli, im Sommer.<br><br>Januar · Februar · März · April · Mai · Juni · Juli · August · September · Oktober · November · Dezember<br>der Frühling · der Sommer · der Herbst · der Winter</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich bin nach {R("… gefahren / geflogen")}</div><div class="wline">Das war im {R("… (Monat)")}</div></div>""",
    32, """<ol><li>A: Mit der Hand eine Bewegung von A nach B zeigen: <i>sein</i>. Monate laut lesen.</li>
<li>B: Satz 1 und 2 vergleichen.</li>
<li>C: <i>Das war …</i> als fester Ausdruck. Nachfragen: <i>Und was hast du dort gemacht?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich habe nach Berlin gefahren.</td><td><b>Ich bin nach Berlin gefahren.</b></td></tr>
<tr><td>Ich bin zu Italien geflogen.</td><td><b>Ich bin nach Italien geflogen.</b></td></tr>
<tr><td>in Juli</td><td><b>im Juli</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["14.2", "14.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "14.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S142)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "14.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S143)}</div>
<div class="box"><h4>LAUTE</h4><b>ei</b> = „ai“: <i>bl<b>ei</b>ben</i> &nbsp;·&nbsp; <b>ie</b> = langes „i“: <i>gebl<b>ie</b>ben, W<b>ie</b>n</i> &nbsp;·&nbsp; <b>w</b> = „v“: <i><b>W</b>ien, <b>w</b>andern, <b>w</b>ohin</i></div>""",
    36, """<ol><li>Fehler: <i>bin</i> oder <i>habe</i>? Drei Verben rufen, der Lernende antwortet nur <i>bin</i> / <i>habe</i>.</li>
<li>4A/4B: <i>bleiben / geblieben</i> langsam kontrastieren.</li></ol>""")

    # Seite 5
    gw = ["bin", "Bist", "ist", "sind", "habe", "habe"]
    gs = [("Ich", " nach Spanien geflogen."), ("", " du zum Strand gegangen?"), ("Aylin", " im Zelt geblieben."), ("Wir", " im Sommer gewandert."), ("Ich", " viel gelesen."), ("Ich", " im Hotel gefrühstückt.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("bin / ich / gefahren / nach Wien", "Ich bin nach Wien gefahren."), ("du / wohin / bist / geflogen / ?", "Wohin bist du geflogen?"), ("im / geblieben / ist / Hotel / er", "Er ist im Hotel geblieben.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Ich bin", "nach", " Österreich gefahren."), ("Lena ist", "im", " Juli geflogen."), ("", "Im", " Winter bin ich in Hamburg geblieben.")]
    cpl = "".join(f'<li>{a} {A(x, "min-width:16mm")}{c}</li>' for a, x, c in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "sein oder haben? Ergänze.", "3 Min.")}
<div class="bank">bin · bist · habe · ist · sind</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "nach oder im?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: <i>habe</i> passt zweimal (Satz 5 und 6).</li>
<li>B: Zu Satz 3 auch richtig: <i>Im Hotel ist er geblieben.</i> (nur erwähnen)</li></ol>""")

    # Seite 6
    tr = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td><td>{z}</td></tr>" for a, x, y, z in TRIPS)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Drei Reisen. Lies.", "2 Min.")}
<table style="margin:0"><tr><th></th><th>Lena</th><th>Aylin</th><th>Jonas</th></tr>{tr}</table>
{sub("B", "Wähl eine Person. Die Lehrkraft fragt und rät: Wer bist du?", "6 Min.")}
<div class="two"><div class="msg"><b>A:</b> Wann bist du gefahren?<br><b>B:</b> Im August.<br><b>A:</b> Wohin?<br><b>B:</b> Nach Italien.</div>
<div class="msg"><b>A:</b> Bist du im Hotel geblieben?<br><b>B:</b> Nein, im Zelt.<br><b>A:</b> Du bist Aylin!<br><b>B:</b> Richtig!</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Wohin bist du gefahren oder geflogen?</li><li>Wann? In welchem Monat?</li><li>Bist du im Hotel geblieben?</li><li>Was hast du dort gemacht?</li></ol>""",
    30, """<ol><li>B: Nach einer Runde tauschen.</li>
<li>C: Auch eine alte Reise ist gut. Ohne Reise: <i>Ich bin zu Hause geblieben.</i></li></ol>""")

    # Seite 7
    pc = [("Einheit 12", "Ich kann sagen, wie ich fahre."), ("Einheit 13", "Ich kann sagen, was ich gemacht habe."),
          ("Einheit 14", "Ich kann sagen, wohin ich gefahren bin."), ("Einheit 14", "Ich kann nach einer Reise fragen."), ("Einheit 14", "Ich kann Monate und Jahreszeiten nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Meine Reise.</b> Schreib 4 Sätze.</p>
<div class="msg">Ich bin im … nach … gefahren / geflogen. · Ich bin … geblieben. · Ich habe …</div>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Nachricht an Jonas.</b> Frag zwei Fragen über Wien.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Der Lernende erzählt von seiner Reise. In Einheit 15 geht es in die Stadt: Wege und Orte.</p>""")

    b.extra("Hörtexte", f"""
{sub("14.1", "Wohin bist du gefahren? (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("14.2", "Reisewörter")}
<p>{" · ".join(S142)}</p>
{sub("14.3", "Sätze")}
<p>{" · ".join(S143)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 14 - Auf Reisen")
