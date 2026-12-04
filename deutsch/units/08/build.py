# Speak! Essenziell A1 - Einheit 08 "Freizeit" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L7) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 08", audio_json=os.path.join(HERE, "audio_de-a1-einheit-08.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order, photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "schwimmen", "schwimmen"), ("B", "Musik hören", "musik hören"), ("C", "kochen", "kochen"), ("D", "reisen", "reisen"),
          ("E", "lesen", "lesen"), ("F", "tanzen", "tanzen"), ("G", "Fußball spielen", "fußball spielen"), ("H", "Rad fahren", "rad fahren")]
BANK = ["Fußball spielen", "kochen", "lesen", "Musik hören", "Rad fahren", "reisen", "schwimmen", "tanzen"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Büro."), ("Lena", "Rafael, was machst du gern in der Freizeit?"),
          ("Rafael", "Ich lese gern. Und ich fahre gern Rad. Und du?"), ("Lena", "Ich tanze gern. Aber ich koche nicht gern!"),
          ("Erzählerin", "Dialog zwei. Im Park."), ("Jonas", "Kannst du Fußball spielen?"), ("Rafael", "Ja, natürlich! Ich bin Brasilianer!"),
          ("Jonas", "Und kannst du gut schwimmen?"), ("Rafael", "Nein, nicht so gut."),
          ("Erzählerin", "Dialog drei. Im Café."), ("Aylin", "Rafael, sprichst du Englisch?"),
          ("Rafael", "Ja. Ich spreche Portugiesisch, Englisch und ein bisschen Deutsch."), ("Aylin", "Sprichst du kein Spanisch?"), ("Rafael", "Doch! Ein bisschen.")]
S082 = BANK
S083 = ["Ich lese gern.", "Ich koche nicht gern.", "Liest du gern?", "Fährst du gern Rad?", "Ich kann gut schwimmen.", "Kannst du Fußball spielen?",
        "Sprichst du Deutsch? – Ein bisschen.", "Sprichst du kein Spanisch? – Doch!"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 08", "Freizeit", "Hobbys · gern · können · Sprachen",
                       [("DU KANNST", "sagen, was du gern machst und was du kannst, und über Sprachen sprechen"),
                        ("SPRACHE", "gern / nicht gern · können + Verb am Ende · du liest, fährst, sprichst · doch"),
                        ("AUSSPRACHE", "sp / st = schp / scht · ä · ö")])
    me = ["sehr gern", "gern", "nicht so gern", "nicht gern"]
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b></td>' for w in me)
    b.page(f"""{sec(1, "Einstieg: Freizeit", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "08.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Wähle drei Hobbys und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>
<p class="small" style="margin:1mm 0 0">Ich schwimme sehr gern. Ich koche nicht gern. …</p>""",
    30, """<ol><li>A: Track 08.2 (Seite 4). Die Lehrkraft macht Pantomime (lesen, schwimmen, tanzen …), der Lernende sagt das Wort. Wiederholung zuerst: <i>Was brauchst du? Was hast du?</i></li>
<li>B: Nur Sätze mit <i>ich</i>: <i>Ich lese gern.</i> Die Formen kommen auf Seite 3. Viele Hobbys sind <i>Verb + Nomen</i>: <i>Rad fahren, Musik hören</i>.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Hobbys mit Fotos · Was machst du gern?</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Freizeit: drei kurze Dialoge</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>gern / nicht gern</i> · <i>können</i> · <i>du liest / fährst / sprichst</i> · <i>doch</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Hobbys und Sätze · <i>sp / st</i> · ä · ö</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Ergänzen, ordnen, verbinden</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Interview: Was machst du gern? Was kannst du?</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu sind: <i>gern / nicht gern</i> nach dem Verb, <i>können</i> mit dem zweiten Verb am Ende (<i>Ich kann gut <b>schwimmen</b>.</i>), drei Verben mit neuem Vokal bei <i>du</i> (<i>liest, fährst, sprichst</i>) und die Antwort <i>doch</i>. Nach dieser Einheit kommt die Wiederholung 1 (Nummer 09).</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Lena fragt Rafael nach seinen Hobbys: Er liest gern und fährt gern Rad. Lena tanzt gern, aber kocht nicht gern. Im Park spielen Rafael und Jonas Fußball – Rafael ist Brasilianer! Aber schwimmen kann er nicht so gut. Im Café sprechen sie über Sprachen.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Gosto de ler“ = <b>Ich lese gern</b> (nicht <i>Ich mag lesen</i> – das klingt seltsam). „Sei nadar“ = <b>Ich kann schwimmen</b>: das zweite Verb steht <b>am Ende</b>. Auf eine negative Frage antwortet man mit <b>Doch!</b>, nicht mit <i>Ja</i>: <i>Sprichst du kein Spanisch? – <b>Doch!</b></i></div>
<div class="box"><h4>AUDIO</h4>Track 08.1 Drei Dialoge (langsam und natürlich) · Track 08.2 Hobbys · Track 08.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael …", ["liest gern", "kocht gern"], "liest gern"), ("Lena …", ["kocht gern", "tanzt gern"], "tanzt gern"), ("Rafael kann … schwimmen.", ["gut", "nicht so gut"], "nicht so gut")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich lese", "gern", "."), ("Aber ich koche", "nicht", " gern!"), ("", "Kannst", " du Fußball spielen?"),
          ("Und kannst du gut", "schwimmen", "?"), ("Rafael,", "sprichst", " du Englisch?"), ("", "Doch", "! Ein bisschen.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Freizeit", "10 Min.")}
<p>Was macht Rafael gern? Was kann er? Er spricht mit Lena, Jonas und Aylin.</p>
{audiocard(["08.1 · SLOW", "08.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "08.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "08.1 · NATURAL")}
<div class="bank">Doch · gern · Kannst · nicht · schwimmen · sprichst</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>in der Freizeit</i>, <i>natürlich</i>, <i>ein bisschen</i> nur verstehen. In A: <i>er liest, kocht, tanzt</i> nur lesen.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen. Bei Satz 6 die Frage davor zeigen: <i>Sprichst du <b>kein</b> Spanisch?</i></li>
<li>C: Der Lernende ist Rafael, dann tauschen.</li></ol>""")

    # Seite 3 (explanation first)
    vc = [("lesen", "ich lese", "du l<b>ie</b>st"), ("fahren", "ich fahre", "du f<b>ä</b>hrst"), ("sprechen", "ich spreche", "du spr<b>i</b>chst")]
    tvc = "".join(f"<tr><td>{a}</td><td>{b_}</td><td>{c}</td></tr>" for a, b_, c in vc)
    kn = [("ich", "kann"), ("du", "kannst"), ("Sie", "können")]
    tk = "".join(f"<td style='text-align:center'>{p}<br><b>{v}</b></td>" for p, v in kn)
    chk = [("Ich", ["lese gern", "gern lese"], "lese gern", "."), ("Ich kann gut", ["schwimmen", "schwimme"], "schwimmen", "."),
           ("", ["Fährst", "Fahrst"], "Fährst", "du gern Rad?"), ("Sprichst du kein Englisch? –", ["Ja!", "Doch!"], "Doch!", "Ein bisschen.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: gern · können · doch", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th>gern</th></tr>
<tr><td>Ich lese <b>gern</b>.</td></tr><tr><td>Ich koche <b>nicht gern</b>.</td></tr><tr><td>Was machst du <b>gern</b>?</td></tr></table>
<table style="margin:1.5mm 0 0"><tr><th colspan="3">können</th></tr><tr>{tk}</tr></table>
<p class="small" style="margin-top:1mm">Ich <b>kann</b> gut <u>schwimmen</u>. · <b>Kannst</b> du Fußball <u>spielen</u>?</p></div>
<div><table style="margin:0"><tr><th>Verb</th><th>ich</th><th>du (neuer Vokal!)</th></tr>{tvc}</table>
<div class="box" style="margin:1.5mm 0 0"><h4>REGELN</h4><b>gern</b> steht nach dem Verb. &nbsp;·&nbsp; <b>können</b> + zweites Verb <b>am Ende</b> (Infinitiv). &nbsp;·&nbsp; Negative Frage → Antwort <b>Doch!</b> (= ja): <i>Sprichst du kein Spanisch? – Doch!</i></div></div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich … gern. {R("Ich reise gern.")}</div><div class="wline">Ich kann … {R("Ich kann gut kochen.")}</div></div>""",
    32, """<ol><li>A: Zuerst <i>gern</i>, dann <i>können</i>, dann die drei Verben. Bild für die Satzklammer: <i>kann</i> auf Platz 2, das zweite Verb ganz hinten. Nur <i>du</i> hat den neuen Vokal (bei <i>er / sie</i> auch – das kommt später).</li>
<li>B: Satz 4: <i>Doch</i> nur nach einer negativen Frage (<i>kein / nicht</i>).</li>
<li>C: Eigene Antworten. Die Lehrkraft fragt nach: <i>Kannst du auch gut tanzen?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich kann schwimmen gut.</td><td><b>Ich kann gut schwimmen.</b></td></tr>
<tr><td>Du lesst gern?</td><td><b>Liest du gern?</b></td></tr>
<tr><td>Sprichst du kein Spanisch? – Ja!</td><td><b>Doch!</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["08.2", "08.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "08.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S082)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "08.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S083)}</div>
<div class="box"><h4>LAUTE</h4><b>sp</b> am Anfang = „schp“: <i><b>sp</b>ielen, <b>sp</b>rechen</i> &nbsp;·&nbsp; <b>sch</b>: <i><b>sch</b>wimmen</i> &nbsp;·&nbsp; <b>ä</b> wie „é“: <i>f<b>ä</b>hrst</i> &nbsp;·&nbsp; <b>ö</b>: <i>h<b>ö</b>ren</i> (Lippen rund, Zunge wie bei „e“)</div>""",
    36, """<ol><li>Fehler: <i>gut</i> kommt vor das Infinitiv am Ende. Bei <i>lesen</i>: <i>du liest</i> mit langem „i“. <i>Doch</i> mit Geste üben (Kopf nicken, aber „trotzdem ja“).</li>
<li>4A/4B: <i>spielen</i> = „schpielen“, nicht „ss-pielen“. Jedes Wort zweimal nachsprechen.</li></ol>""")

    # Seite 5
    gw = ["gern", "kann", "kochen", "Liest", "Fährst", "Doch"]
    gs = [("Ich tanze", "."), ("Ich", " gut schwimmen."), ("Kannst du", "?"), ("", " du gern?"), ("", " du gern Rad?"), ("Sprichst du kein Englisch? –", "!")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("gern / ich / Musik / höre", "Ich höre gern Musik."), ("du / kannst / kochen / ?", "Kannst du kochen?"), ("Deutsch / ich / sprechen / kann / ein bisschen", "Ich kann ein bisschen Deutsch sprechen.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    mt = [("Was machst du gern?", "c", "Doch, ein bisschen."), ("Kannst du schwimmen?", "d", "Nein, ich koche nicht gern."), ("Sprichst du kein Deutsch?", "a", "Ich lese gern."), ("Kochst du gern?", "b", "Ja, aber nicht so gut.")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">Doch · Fährst · gern · kann · kochen · Liest</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "2 Min.")}
<ol>{ol5}</ol>
{sub("C", "Verbinde.", "3 Min.")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A: Satz 3: das zweite Verb am Ende (<i>kochen</i>). Sätze 4–5: neuer Vokal bei <i>du</i>.</li>
<li>B: Satz 3 ist schwer: <i>kann</i> auf Platz 2, <i>sprechen</i> am Ende. C: Danach die Paare laut lesen.</li></ol>""")

    # Seite 6
    qs = ["Was machst du gern in der Freizeit?", "Was machst du nicht gern?", "Kannst du gut kochen / tanzen / schwimmen?", "Welche Sprachen sprichst du?",
          "Fährst du gern Rad?", "Liest du gern? Was?"]
    rows = "".join(f'<tr><td>{q}</td><td style="width:38%"></td></tr>' for q in qs)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Interview. Frag die Lehrkraft und notiere die Antworten.", "6 Min.")}
<table style="margin:0"><tr><th>Frage</th><th>Antwort der Lehrkraft</th></tr>{rows}</table>
{sub("B", "Jetzt antwortest du. Die Lehrkraft fragt.", "4 Min.")}
<div class="bank" style="background:#fff">Ich … sehr gern / gern / nicht gern. · Ich kann (nicht so) gut … · Ich spreche … und ein bisschen … · Doch!</div>
{sub("C", "Doch oder Ja? Antworte schnell.", "2 Min.")}
<div class="msg">Sprichst du Portugiesisch? → … &nbsp;·&nbsp; Sprichst du kein Deutsch? → … &nbsp;·&nbsp; Kannst du nicht tanzen? → …</div>""",
    30, """<ol><li>A: Der Lernende fragt mit <i>du</i>, die Lehrkraft antwortet kurz und langsam. Der Lernende notiert Stichwörter.</li>
<li>B: Dieselben Fragen an den Lernenden. Auf <i>gern</i> nach dem Verb und das Verb am Ende nach <i>können</i> achten.</li>
<li>C: Antworten: <i>Ja!</i> · <i>Doch!</i> · <i>Doch!</i> (oder <i>Nein, ich kann nicht tanzen.</i>). Noch 2–3 eigene Fragen stellen.</li></ol>""")

    # Seite 7
    pc = [("Einheit 07", "Ich kann sagen, was ich brauche (einen / eine / ein)."), ("Einheit 08", "Ich kann sagen, was ich gern / nicht gern mache."),
          ("Einheit 08", "Ich kann sagen, was ich kann (können + Verb am Ende)."), ("Einheit 08", "Ich kann über Sprachen sprechen und mit Doch! antworten.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("lesen", "liest"), ("fahren", "fährst"), ("sprechen", "sprichst"), ("können", "kannst")]
    hl = [f'<li value="{i+1}">{v} → du {A(f, "min-width:20mm")}</li>' for i, (v, f) in enumerate(hw)]
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Schreib die du-Form.</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Meine Freizeit.</b> Schreib 5 Sätze: Was machst du gern? Was nicht gern? Was kannst du gut? Welche Sprachen sprichst du?</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Der Lernende liest seinen Text vor. Danach kommt die <b>Wiederholung 1</b> (Nummer 09) mit Einheit 01–08: Foto-Memory, Hören, Grammatik-Wiederholung und Sprechen.</p>""")

    b.extra("Hörtexte", f"""
{sub("08.1", "Freizeit (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("08.2", "Hobbys")}
<p>{" · ".join(S082)}</p>
{sub("08.3", "Sätze")}
<p>{" · ".join(S083)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 08 - Freizeit")
