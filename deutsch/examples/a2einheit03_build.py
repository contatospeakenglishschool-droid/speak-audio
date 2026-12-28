# Speak! Brücke A2 - Einheit 03 "Raus in die Natur" (alles auf Deutsch) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
import speak_engine as _se
import grammar_ref_de
_se.SERIES = "Brücke"
setup(band="A2 · EINHEIT 03", audio_json=os.path.join(HERE, "audio_de-a2-einheit-03.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [("A", "der See", "der see"), ("B", "der Wald", "der wald"), ("C", "der Fluss", "der fluss"), ("D", "die Wiese", "die wiese"),
          ("E", "die Insel", "die insel"), ("F", "der Berg", "der berg"), ("G", "der Strand", "der strand"), ("H", "das Meer", "das meer")]
BANK = ["der Berg", "der Fluss", "die Insel", "das Meer", "der See", "der Strand", "der Wald", "die Wiese"]

SCRIPT = [("Erzählerin", "Rafaels Mutter kommt bald. Rafael und Lena planen ein Wochenende in der Natur."),
          ("Rafael", "Meine Mutter liebt die Natur. Was können wir machen?"),
          ("Lena", "Wir können ans Meer fahren. An der Ostsee gibt es schöne Strände."),
          ("Rafael", "Meine Mutter ist keine Schwimmerin. Und im Wasser ist es kalt!"),
          ("Lena", "Dann in die Berge. Im Harz kann man eine Wanderung machen."),
          ("Rafael", "Eine Wanderung ist gut. Sie ist eine gute Wanderin."),
          ("Lena", "Dort gibt es Wälder, Flüsse und Seen. Und eine Führung im Nationalpark."),
          ("Rafael", "Wie lange dauert die Führung?"),
          ("Lena", "Zwei Stunden. Die Besucher gehen langsam, keine Angst."),
          ("Rafael", "Super. Und die Übernachtung? Ist sie teuer?"),
          ("Lena", "Nein, es gibt kleine Pensionen. Die Buchung mache ich online."),
          ("Rafael", "Danke! Dann ist die Erholung perfekt.")]
S3 = ["die Wohnung", "die Wanderung", "die Führung", "die Übernachtung", "der Wanderer", "die Wanderin", "der Besucher", "Die Führung dauert lange."]

ROOM = """<svg viewBox="0 0 680 290" style="width:100%;display:block;margin:0 auto">
<rect width="680" height="290" fill="#dcecf0"/>
<circle cx="600" cy="55" r="28" fill="#e8c766"/>
<path d="M0 190L130 40l90 100 60-60 130 110z" fill="#8c9aa0"/><path d="M100 75l30-35 30 33-18-6-12 10-14-10z" fill="#fff"/>
<rect y="180" width="680" height="110" fill="#a9bd7a"/>
<g fill="#4f7a52"><path d="M430 195l25-70 25 70zM465 205l28-80 28 80zM505 195l25-70 25 70zM540 205l27-75 27 75z"/></g>
<ellipse cx="190" cy="230" rx="140" ry="34" fill="#77acb5"/><path d="M322 240C420 260 430 285 520 290" stroke="#77acb5" stroke-width="22" fill="none"/>
<path d="M150 218l45 0-10 14h-26zM172 218v-34l22 30z" fill="#b9483c"/>
<g fill="#fff"><circle cx="420" cy="250" r="4"/><circle cx="380" cy="272" r="4"/><circle cx="610" cy="235" r="4"/><circle cx="575" cy="262" r="4"/><circle cx="640" cy="270" r="4"/></g>
<g stroke="#333" stroke-width="5" fill="none"><path d="M70 270l10-22 10 22M80 248v-24M80 232l-12 12M80 232l14 8M94 240l4 32"/></g><circle cx="80" cy="215" r="9" fill="#333"/><rect x="62" y="224" width="14" height="20" rx="4" fill="#176074"/>
</svg>"""


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A2 · EINHEIT 03", "Raus in die Natur", "Landschaften und Reisen · <b>-er, -erin · -ung</b>",
                       [("DU KANNST", "über Natur sprechen und einen Ausflug planen"),
                        ("SPRACHE", "Wir können … · eine Wanderung machen · die Führung buchen"),
                        ("AUSSPRACHE", "-ung am Ende: Wohnung, Führung")])
    b.page(f"""{sec(1, "Einstieg: Natur", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Dann schreib.", "4 Min.", "03.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Sprich mit der Lehrkraft.", "4 Min.")}
<ol><li>Magst du das Meer oder die Berge?</li><li>Wo gibt es in Brasilien schöne Natur?</li><li>Was machst du dort gern?</li></ol>""",
    20, """<ol><li>A: <i>der See</i> (Binnensee, lago) ist nicht <i>die See</i> (Meer). Nur <i>der See</i> üben.</li><li>B: Kurze Antworten reichen.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>Landschaften</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Ein Wochenende planen</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>-er, -erin, -ung</i></td><td>3</td></tr>
<tr><td>+ Grammatik-Überblick</td><td>–</td><td>Wortbildung zum Nachschlagen</td><td>4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>4 Min.</td><td>-ung am Ende</td><td>5</td></tr>
<tr><td>5 Üben</td><td>9 Min.</td><td>Wortbau · Sätze</td><td>6</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Bild beschreiben · Tourist-Information</td><td>7</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>8</td></tr></table>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael wohnt jetzt in der neuen Wohnung. Seine Mutter Ana kommt bald. Lena hilft: Sie planen ein Wochenende in der Natur.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4><i>O lago</i> = <b>der</b> See, <i>a montanha</i> = <b>der</b> Berg, <i>a floresta</i> = <b>der</b> Wald, <i>o mar</i> = <b>das</b> Meer: das Genus ist oft anders. Aber <b>-ung</b> ist immer <b>die</b>.</div>
<div class="box"><h4>RUHIG ANFANGEN</h4>Nur die Wörter aus dem Gespräch aktiv üben. <i>Ans Meer, in die Berge</i> als feste Formen (Einheit 31).</div>
<div class="box"><h4>AUDIO</h4>Track 03.1 Gespräch (langsam und natürlich) · Track 03.2 Wörter · Track 03.3 -ung und -er</div>""")

    # Seite 2
    qs = [("Wer kommt bald?", "Rafaels Mutter"), ("Wo gibt es schöne Strände?", "an der Ostsee"), ("Was kann man im Harz machen?", "eine Wanderung"),
          ("Wie lange dauert die Führung?", "zwei Stunden"), ("Wer macht die Buchung?", "Lena")]
    ql = "".join(f"<li>{q} {A(a, 'min-width:52mm')}</li>" for q, a in qs)
    rf = [("Rafaels Mutter liebt die Natur.", "R"), ("Rafaels Mutter ist eine gute Schwimmerin.", "F"), ("Im Harz gibt es Wälder und Seen.", "R"), ("Die Pensionen sind teuer.", "F")]
    rt = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:25mm;text-align:center'>{ch(['R', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(rf))
    b.page(f"""{sec(2, "Hören: Ein Wochenende in der Natur", "10 Min.")}
<p>Rafael und Lena planen. Meer oder Berge?</p>
{audiocard(["03.1 · SLOW", "03.1 · NATURAL"])}
{sub("A", "Hör zu und antworte.", "5 Min.", "03.1 · SLOW")}
<ol style="line-height:1.6">{ql}</ol>
{sub("B", "Hör noch einmal. Richtig (R) oder falsch (F)?", "3 Min.", "03.1 · NATURAL")}
<table style="margin:0">{rt}</table>
{sub("C", "Korrigiere die falschen Sätze.", "2 Min.")}
<div class="wline">{R("Sie ist keine Schwimmerin.")}</div><div class="wline">{R("Es gibt kleine Pensionen. Sie sind nicht teuer.")}</div>""",
    22, """<ol><li>A: <b>langsame</b> Version. B: <b>natürliche</b> Version.</li><li><i>Der Harz</i>: Gebirge südlich von Hamburg. <i>Die Ostsee</i>: mar Báltico. <i>Die Pension</i> = pousada. <i>Keine Angst</i> = sem medo.</li></ol>""")

    # Seite 3
    rl = [("<i>der Wanderer</i> ist", ["eine Person", "eine Aktion"], "eine Person"), ("<i>die Wanderung</i> ist", ["eine Person", "eine Aktion"], "eine Aktion"),
          ("Wörter mit <i>-ung</i> sind immer", ["der", "die"], "die"), ("Die Frau heißt", ["Wanderer", "Wanderin"], "Wanderin"),
          ("Plural: zwei", ["Führungs", "Führungen"], "Führungen"), ("Plural: viele", ["Besucher", "Besuchers"], "Besucher")]
    rll = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rl)
    tab = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td></tr>" for a, x, y in [
        ("wandern", "der Wander<b>er</b> / die Wander<b>in</b>", "die Wander<b>ung</b>"), ("führen", "der Führ<b>er</b> / die Führ<b>erin</b>", "die Führ<b>ung</b>"),
        ("übernachten", "–", "die Übernacht<b>ung</b>"), ("besuchen", "der Besuch<b>er</b> / die Besuch<b>erin</b>", "–")])
    b.page(f"""{sec(3, "Grammatik: -er, -erin und -ung", "10 Min.")}
{sub("A", "Lies die Tabelle. Sprich nach.", "3 Min.")}
<table style="margin:0"><tr><th>Verb</th><th>Person: der / die</th><th>Aktion: die</th></tr>{tab}</table>
<div class="box sand"><h4>REGEL</h4>Verb ohne <i>-en / -n</i> + <b>-er</b> = Person (der), + <b>-erin</b> = Frau. Verb + <b>-ung</b> = Aktion (<b>immer die</b>, Plural <b>-ungen</b>).<br><i>wandern → die Wander<b>in</b></i> (kurz). Mehr dazu: Seite 4.</div>
{sub("B", "Wähle.", "4 Min.")}
<ol style="line-height:1.6">{rll}</ol>
{sub("C", "Die Lehrkraft sagt ein Verb, du sagst das Nomen.", "3 Min.")}
<div class="bank">fahren · surfen · besuchen · wohnen · buchen · erholen</div>""",
    18, """<ol><li>C: <i>der Fahrer, der Surfer, der Besucher, die Wohnung, die Buchung, die Erholung</i>. Immer mit Artikel.</li></ol>""")

    grammar_ref_de.nomen_er_ung(b)

    # Seite 5
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th><th>Warum?</th></tr>
<tr><td>der Wanderung</td><td><b>die Wanderung</b></td><td><i>-ung</i> → die</td></tr>
<tr><td>Sie ist eine Schwimmer.</td><td><b>Sie ist Schwimmerin.</b></td><td>Frau → <i>-in</i></td></tr>
<tr><td>Ich liebe die See. (lago)</td><td><b>Ich liebe den See.</b></td><td><i>der See</i> = lago</td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "4 Min.")}
{audiocard(["03.2", "03.3"])}
{sub("A", "Hör zu und sprich nach. -ung: das g hört man nicht.", "2 Min.", "03.3")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S3)}</div>
{sub("B", "Lies die Paare laut.", "2 Min.")}
<div class="bank" style="font-weight:600">Wohnung – wohnen &nbsp;·&nbsp; Führung – führen &nbsp;·&nbsp; Buchung – buchen &nbsp;·&nbsp; Wanderer – Wanderin</div>""",
    34, """<ol><li>A: <i>-ung</i> [ʊŋ] wie im englischen <i>sing</i>: kein [g] und kein nasaler Vokal wie in <i>um</i> auf Portugiesisch.</li></ol>""")

    # Seite 6
    gp = [("wandern → die ", "Wanderung", ""), ("führen → die ", "Führung", ""), ("buchen → die ", "Buchung", ""),
          ("fahren → der ", "Fahrer", ""), ("surfen → die ", "Surferin", " (Frau)"), ("besuchen → der ", "Besucher", "")]
    gpl = [f'<li value="{i+1}">{a}{A(x, "min-width:28mm")}{z}</li>' for i, (a, x, z) in enumerate(gp)]
    pf = [("Wir · im Harz · eine Wanderung · machen", "Wir machen im Harz eine Wanderung."), ("Die Führung · zwei Stunden · dauern", "Die Führung dauert zwei Stunden."),
          ("Ich · die Übernachtung · online · buchen (können)", "Ich kann die Übernachtung online buchen.")]
    pfl = "".join(f'<li>{q}<div class="wline">{R(a)}</div></li>' for q, a in pf)
    wb = [("die Berge + die Wanderung = die", "Bergwanderung"), ("die Stadt + die Führung = die", "Stadtführung"), ("der Wald + der Weg = der", "Waldweg")]
    wbl = [f'<li>{a} {A(x, "min-width:36mm")}</li>' for a, x in wb]
    b.page(f"""{sec(5, "Üben", "9 Min.")}
{sub("A", "Ergänze das Nomen.", "3 Min.")}
{twocol(gpl, 3)}
{sub("B", "Schreib Sätze.", "4 Min.")}
<ol>{pfl}</ol>
{sub("C", "Wortbau: ein neues Wort.", "2 Min.")}
<ol>{"".join(wbl)}</ol>
<div class="box"><h4>TIPP</h4>Das <b>letzte</b> Wort gibt den Artikel: <i>der Weg → der Waldweg</i>.</div>""",
    24, """<ol><li>B: Das Verb steht auf Position 2; mit <i>können</i> steht der Infinitiv am Ende.</li></ol>""")

    # Seite 7
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Beschreib das Bild. Was gibt es? Wo ist …?", "6 Min.")}
{ROOM}
<div class="bank">der Berg · der Wald · die Wiese · der See · der Fluss · das Boot · die Wanderin · die Sonne</div>
{sub("B", "In der Tourist-Information. Du fragst, die Lehrkraft antwortet.", "6 Min.")}
<div class="two"><div class="box sand" style="margin-top:1mm"><h4>DU FRAGST</h4>Was kann man hier machen? · Gibt es eine Führung? · Wie lange dauert sie? · Was kostet die Übernachtung?</div>
<div class="box" style="margin-top:1mm"><h4>DIE LEHRKRAFT SAGT</h4>Sie können eine Wanderung machen. · Die Führung dauert zwei Stunden. · Eine Übernachtung kostet 45 Euro.</div></div>""",
    26, """<ol><li>A: <i>Es gibt</i> + Akkusativ: <i>Es gibt einen Berg, einen See, eine Wiese.</i> Die Wanderin steht links auf der Wiese, das Boot ist auf dem See.</li>
<li>B: Mit <b>Sie</b>. Danach Rollen tauschen.</li></ol>""")

    # Seite 8
    pc = [("A2 · 01", "Ich kann mit war, hatte und Perfekt über früher sprechen."), ("A2 · 02", "Ich kann sagen, wo etwas ist und wohin es kommt."),
          ("A2 · 03", "Ich kann Landschaften nennen."), ("A2 · 03", "Ich kann Nomen mit -er und -ung bilden."), ("A2 · 03", "Ich kann nach einem Ausflug fragen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:18mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>Mein Lieblingsort in der Natur (50–75 Wörter).</b> Wo ist er? Was gibt es dort? Was kann man machen? Warum magst du den Ort?</p>
<div class="bank">Mein Lieblingsort ist … · Dort gibt es … · Man kann … · Ich mag den Ort, er ist …</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    26, """<p>Beispiel: <i>Mein Lieblingsort ist eine Insel in Brasilien. Sie heißt Ilha do Mel. Dort gibt es schöne Strände, das Meer und einen Berg mit einem Leuchtturm. Man kann schwimmen und eine Wanderung machen. Es gibt keine Autos. Ich mag die Insel sehr. Sie ist ruhig und die Erholung ist perfekt.</i><br>Nächste Stunde: Einheit 04, <i>Auf dem Markt</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("03.1", "Ein Wochenende in der Natur (langsam und natürlich)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("03.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("03.3", "-ung und -er")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Brücke 03 - Raus in die Natur")
