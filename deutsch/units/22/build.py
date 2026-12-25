# Speak! Essenziell A1 - Einheit 22 "Früher und heute" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L19) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 22", audio_json=os.path.join(HERE, "audio_de-a1-einheit-22.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "die Schallplatte", "die schallplatte"), ("B", "die Brille", "die brille"), ("C", "die Schule", "die schule"), ("D", "der Bart", "der bart"),
          ("E", "die Schreibmaschine", "die schreibmaschine"), ("F", "das Foto", "das foto"), ("G", "die Haare", "die haare"), ("H", "das Telefon", "das telefon")]
BANK = ["der Bart", "die Brille", "das Foto", "die Haare", "die Schallplatte", "die Schreibmaschine", "die Schule", "das Telefon"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Café."), ("Aylin", "Rafael, wer ist das auf dem Foto?"), ("Rafael", "Das bin ich. Ich war zehn."),
          ("Aylin", "Du hattest lange Haare!"), ("Rafael", "Ja. Und ich war oft unpünktlich."),
          ("Erzählerin", "Dialog zwei. Im Treppenhaus."), ("Rafael", "Herr Schneider, wie war Hamburg früher?"), ("Herr Schneider", "Früher waren die Wohnungen billig."),
          ("Rafael", "Hatten Sie ein Auto?"), ("Herr Schneider", "Nein, ich hatte nur ein Fahrrad. Und ich hatte einen Bart!"),
          ("Erzählerin", "Dialog drei. Im Büro."), ("Lena", "Was hast du gestern gemacht?"), ("Rafael", "Ich habe Herrn Schneider besucht. Er hat viel erzählt."),
          ("Lena", "War es langweilig?"), ("Rafael", "Nein, es war sehr interessant. Ich habe auch Kuchen bekommen.")]
S222 = BANK
S223 = ["Früher war ich dünn.", "Ich hatte lange Haare.", "Wie war das früher?", "Heute habe ich ein Handy.", "Ich habe ihn besucht.", "Er hat viel erzählt.", "Ich habe Kuchen bekommen.", "Er ist unpünktlich."]
PLAN = [("Rafael", "Er hatte lange Haare.", "Er hat kurze Haare."), ("Rafael", "Er war in Curitiba.", "Er ist in Hamburg."), ("Rafael", "Er war oft unpünktlich.", "Er ist pünktlich."),
        ("Hamburg", "Die Wohnungen waren billig.", "Die Wohnungen sind teuer."), ("Herr Schneider", "Er hatte einen Bart.", "Er hat keinen Bart.")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 22", "Früher und heute", "Aussehen und Charakter · Ich war … · Ich hatte …",
                       [("DU KANNST", "sagen, wie du früher warst und wie du heute bist"),
                        ("SPRACHE", "ich war · ich hatte · besucht, erzählt, bekommen · unpünktlich"),
                        ("AUSSPRACHE", "langes a in Haare · sch wie in Schule · Akzent: erZÄHLT, UNpünktlich")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ ja ☐ nein</span></td>' for w in ["Brille", "Bart", "Schallplatte", "Schreibmaschine"])
    b.page(f"""{sec(1, "Einstieg: Früher", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "22.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Hat deine Familie das? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 22.2 (Seite 4). <i>die Haare</i> ist Plural.</li>
<li>B: <i>Eine Schallplatte? Ja, mein Vater hat Schallplatten.</i> „Ja“ genügt.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: früher</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Café, Treppenhaus, Büro</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>war, hatte</i> · <i>besucht, erzählt</i> · <i>un-</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · a · sch</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>war / hatte, ordnen, un-</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Früher und heute · mein Leben</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu sind zwei Formen: <b>war</b> und <b>hatte</b>. Drei Partizipien ohne <i>ge-</i> als Chunks: <b>besucht, erzählt, bekommen</b>. <i>auf dem Foto, ihn, nur, Herrn Schneider</i> nur verstehen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Aylin sieht ein altes Foto: Rafael war zehn und hatte lange Haare. Herr Schneider erzählt von Hamburg früher. Rafael hat ihn besucht und Kuchen bekommen.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Eu era / estava“ = <b>ich war</b>, „eu tinha / tive“ = <b>ich hatte</b>. Mit <i>sein</i> und <i>haben</i> spricht man meist nicht im Perfekt. <i>bekommen</i> = <b>receber</b>, nicht „tornar-se“.</div>
<div class="box"><h4>AUDIO</h4>Track 22.1 Drei Dialoge (langsam und natürlich) · Track 22.2 Früher · Track 22.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael war … Jahre alt.", ["zehn", "zwölf"], "zehn"), ("Herr Schneider hatte …", ["ein Auto", "ein Fahrrad"], "ein Fahrrad"), ("Es war …", ["langweilig", "interessant"], "interessant")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich", "war", " zehn."), ("Du", "hattest", " lange Haare!"), ("Früher", "waren", " die Wohnungen billig."),
          ("Ich", "hatte", " einen Bart!"), ("Ich habe Herrn Schneider", "besucht", "."), ("Er hat viel", "erzählt", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Wie war das früher?", "10 Min.")}
<p>Ein altes Foto, ein alter Nachbar. Wie war das früher?</p>
{audiocard(["22.1 · SLOW", "22.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "22.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "22.1 · NATURAL")}
<div class="bank">besucht · erzählt · hatte · hattest · war · waren</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>früher</i>: mit der Hand nach hinten zeigen.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Mit Herrn Schneider <i>Sie</i>.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("ich", "war", "hatte"), ("du", "warst", "hattest"), ("er / sie", "war", "hatte"), ("Sie / sie (Plural)", "waren", "hatten")]
    tv = "".join(f"<tr><td>{p}</td><td><b>{w}</b></td><td><b>{x}</b></td></tr>" for p, w, x in vb)
    chk = [("Ich", ["war", "hatte"], "war", "in Curitiba."), ("Ich", ["war", "hatte"], "hatte", "ein Fahrrad."), ("Du", ["warst", "war"], "warst", "dünn."),
           ("Sie", ["hatten", "hatte"], "hatten", "einen Bart, Herr Schneider."), ("Ich habe Lena", ["besucht", "gebesucht"], "besucht", ".")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: ich war · ich hatte", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>sein</th><th>haben</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th>heute</th><th>früher / gestern</th></tr><tr><td>Ich <b>bin</b> pünktlich.</td><td>Ich <b>war</b> unpünktlich.</td></tr><tr><td>Ich <b>habe</b> ein Handy.</td><td>Ich <b>hatte</b> kein Handy.</td></tr></table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>sein</b> und <b>haben</b>: <b>war</b> und <b>hatte</b>.<br><br><b>be-, er-</b>: kein <i>ge-</i>:<br><i>besucht, erzählt, bekommen</i>.<br><br><b>un-</b> = nicht:<br>pünktlich → <b>un</b>pünktlich<br>freundlich → <b>un</b>freundlich</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Früher war ich {R("klein / dünn …")}</div><div class="wline">Früher hatte ich {R("lange Haare / ein Fahrrad …")}</div></div>""",
    32, """<ol><li>A: <i>früher / heute</i> an die Tafel: die Form zeigen.</li>
<li>B: Zuerst fragen: <i>sein oder haben? Wer?</i></li>
<li>C: Nach <i>früher</i> steht das Verb auf Platz 2 (Einheit 10).</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Früher ich hatte lange Haare.</td><td><b>Früher hatte ich lange Haare.</b></td></tr>
<tr><td>Ich habe gebesucht.</td><td><b>Ich habe besucht.</b></td></tr>
<tr><td>Ich hatte zehn Jahre.</td><td><b>Ich war zehn.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["22.2", "22.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "22.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S222)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "22.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S223)}</div>
<div class="box"><h4>LAUTE</h4><b>aa</b> = langes a: <i>H<b>aa</b>re</i> &nbsp;·&nbsp; <b>sch</b>: <i><b>Sch</b>ule, <b>Sch</b>allplatte</i> &nbsp;·&nbsp; ohne Akzent: <b>be-, er-</b>: <i>be<b>SUCHT</b>, er<b>ZÄHLT</b></i> &nbsp;·&nbsp; mit Akzent: <i><b>UN</b>pünktlich</i></div>""",
    36, """<ol><li>Fehler 3: Beim Alter <i>sein</i>, nicht <i>haben</i> (Einheit 04).</li>
<li>Akzent klatschen: <i>be-SUCHT</i>, <i>UN-pünktlich</i>.</li></ol>""")

    # Seite 5
    gs = [("Früher", "war", " ich klein."), ("Heute", "bin", " ich groß."), ("Als Kind", "hatte", " ich einen Hund."),
          ("", "Warst", " du gestern im Büro?"), ("Herr Schneider, wo", "waren", " Sie gestern?"), ("Ich habe eine E-Mail", "bekommen", ".")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gs)]
    od = [("war / früher / ich / dünn", "Früher war ich dünn. / Ich war früher dünn."), ("du / hattest / ein Fahrrad / ?", "Hattest du ein Fahrrad?"), ("habe / besucht / ich / Lena", "Ich habe Lena besucht.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    un = [("Er kommt immer zu spät. Er ist", "unpünktlich"), ("Sie sagt nie „Hallo“. Sie ist", "unfreundlich"), ("Ich bin traurig. Ich bin", "unglücklich")]
    unl = "".join(f'<li>{a} {A(x, "min-width:28mm")}.</li>' for a, x in un)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">bekommen · bin · hatte · war · waren · Warst</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Ergänze mit un-: pünktlich · freundlich · glücklich.", "2 Min.")}
<ol>{unl}</ol>""",
    24, """<ol><li>A: <i>Als Kind</i> (= als ich klein war) als Chunk erklären.</li>
<li>C: <i>zu spät, traurig</i> mit Gesten zeigen.</li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:24%'><b>{u}</b></td><td>{w}</td><td>{d}</td></tr>" for u, w, d in PLAN)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Früher und heute. Deck eine Spalte zu und sprich.", "4 Min.")}
<table style="margin:0"><tr><th>Wer?</th><th>früher</th><th>heute</th></tr>{pr}</table>
{sub("B", "Ein altes Foto. Sprich mit der Lehrkraft.", "4 Min.")}
<div class="two"><div class="msg"><b>A:</b> Wer ist das?<br><b>B:</b> Das bin ich. Ich war acht.<br><b>A:</b> Du hattest eine Brille!<br><b>B:</b> Ja, heute nicht mehr.</div>
<div class="msg"><b>A:</b> Wie war Ihre Schule?<br><b>B:</b> Sie war klein.<br><b>A:</b> Waren die Lehrer nett?<br><b>B:</b> Ja, sehr nett.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Wo warst du gestern?</li><li>Was hattest du als Kind?</li><li>Wen hast du am Wochenende besucht?</li></ol>""",
    28, """<ol><li>A: Erst <i>Er hatte …</i>, dann <i>Heute hat er …</i>.</li>
<li>B: Der Lernende kann ein eigenes Foto zeigen. <i>nicht mehr</i> als Chunk.</li>
<li>C: <i>Niemanden</i> ist auch eine Antwort: <i>Ich war zu Hause.</i></li></ol>""")

    # Seite 7
    pc = [("Einheit 20", "Ich kann sagen, was ich machen will."), ("Einheit 21", "Ich kann sagen, was weh tut."),
          ("Einheit 22", "Ich kann sagen, wie ich früher war."), ("Einheit 22", "Ich kann sagen, was ich früher hatte."), ("Einheit 22", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Früher und heute.</b> Schreib 4 Sätze über dich.</p>
<div class="msg">Früher war ich … · Früher hatte ich … · Heute bin ich … · Heute habe ich …</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Drei Fragen an Herrn Schneider.</b> Schreib mit <i>Waren Sie …? / Hatten Sie …?</i></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Einheit 23 <i>Regeln</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("22.1", "Wie war das früher? (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("22.2", "Früher")}
<p>{" · ".join(S222)}</p>
{sub("22.3", "Sätze")}
<p>{" · ".join(S223)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 22 - Früher und heute")
