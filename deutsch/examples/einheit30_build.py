# Speak! Essenziell A1 - Einheit 30 "Bei der Post und der Bank" (alles auf Deutsch, für absolute Anfänger; Block 4, Alltag) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 30", audio_json=os.path.join(HERE, "audio_de-a1-einheit-30.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [('A', 'das Paket', 'das paket'), ('B', 'das Geld', 'das geld'), ('C', 'der Briefkasten', 'der briefkasten'), ('D', 'die Karte', 'die karte'), ('E', 'die Postkarte', 'die postkarte'), ('F', 'der Brief', 'der brief'), ('G', 'der Geldautomat', 'der geldautomat'), ('H', 'die Briefmarke', 'die briefmarke')]
BANK = ['der Brief', 'der Briefkasten', 'die Briefmarke', 'das Geld', 'der Geldautomat', 'die Karte', 'das Paket', 'die Postkarte']

SCRIPT = [('Erzählerin', 'Dialog eins. Bei der Post.'), ('Postangestellter', 'Guten Tag. Was möchten Sie?'), ('Rafael', 'Guten Tag. Ich möchte ein Paket nach Brasilien schicken.'), ('Postangestellter', 'Gern. Haben Sie Ihr Formular?'), ('Rafael', 'Ja, hier ist es.'), ('Postangestellter', 'Gut. Das macht siebzehn Euro.'), ('Rafael', 'Ich brauche auch eine Briefmarke.'), ('Postangestellter', 'Für einen Brief oder eine Postkarte?'), ('Rafael', 'Für eine Postkarte.'), ('Erzählerin', 'Dialog zwei. Am Geldautomaten.'), ('Rafael', 'Lena, ich brauche Geld.'), ('Lena', 'Da ist ein Geldautomat. Hast du deine Karte?'), ('Rafael', 'Ja, hier ist meine Karte. Aber ich brauche meine Geheimzahl.'), ('Lena', 'Und? Wie ist deine Geheimzahl?'), ('Rafael', 'Das sage ich nicht!')]
S3 = ['Was möchten Sie?', 'Ich möchte ein Paket schicken.', 'Ich brauche eine Briefmarke.', 'Haben Sie Ihren Pass?', 'Das macht siebzehn Euro.', 'Wo ist der Geldautomat?', 'Ich brauche Geld.', 'Hier ist meine Karte.']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 30", "Bei der Post und der Bank", "Ein Paket, eine Briefmarke, Geld am Automaten",
                       [("DU KANNST", "bei der Post und bei der Bank um Hilfe bitten"),
                        ("SPRACHE", "Ich brauche einen / ein / eine … · Ich möchte … · Ihr, Ihre"),
                        ("AUSSPRACHE", "ie wie in Brief · ei wie in drei")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["mit Karte zahlen", "mit Bargeld zahlen", "Pakete schicken", "Postkarten schreiben"])
    b.page(f"""{sec(1, "Einstieg: Post und Geld", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "30.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 30.2 (Seite 4).</li>
<li>B: <i>Ich zahle oft mit Karte. Ich schreibe nie Postkarten.</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Post und Geld</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Paket, Briefmarke, Geldautomat</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Akkusativ · <i>Ihr</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>ie, ei</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Artikel, Gespräch ordnen</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Preise · Rollenspiele</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>BLOCK 4: A1 IM ALLTAG</h4>Keine neue große Grammatik: Der Akkusativ kommt wieder. <i>Das macht …, Geheimzahl, ein Konto eröffnen</i> als ganze Sätze lernen oder nur verstehen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael schickt ein Paket nach Brasilien und kauft eine Briefmarke. Dann braucht er Geld: Am Geldautomaten hilft Lena. Die Geheimzahl sagt er natürlich nicht.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Nur <b>der</b>-Wörter ändern sich im Akkusativ: <i>der Brief → ein<b>en</b> Brief</i>. Das Genus ist oft anders als im Portugiesischen: <i><b>die</b> Karte, <b>das</b> Paket</i>. In Deutschland zahlt man noch oft mit <b>Bargeld</b>.</div>
<div class="box"><h4>AUDIO</h4>Track 30.1 Post und Geldautomat (langsam und natürlich) · Track 30.2 Wörter · Track 30.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael schickt ein …", ["Paket", "Buch"], "Paket"), ("Er braucht auch eine …", ["Briefmarke", "Karte"], "Briefmarke"), ("Am Automaten hilft …", ["Lena", "Jonas"], "Lena")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich möchte ein Paket nach Brasilien", "schicken", "."), ("Haben Sie", "Ihr", " Formular?"), ("Das macht siebzehn", "Euro", "."),
          ("Ich brauche auch", "eine", " Briefmarke."), ("Lena, ich brauche", "Geld", "."), ("Hast du deine", "Karte", "?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Post und Geld", "10 Min.")}
<p>Rafael ist bei der Post. Was macht er?</p>
{audiocard(["30.1 · SLOW", "30.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "30.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "30.1 · NATURAL")}
<div class="bank">eine · Euro · Geld · Ihr · Karte · schicken</div>
{twocol(gl, 4)}
{sub("C", "Lies die Gespräche mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Gespräch stoppen.</li>
<li>C: Mit dem Hörtext auf der letzten Seite; der Lernende liest Rafael.</li></ol>""")

    # Seite 3
    md = "".join(f"<tr><td>{g}</td><td>{n}</td><td><b>{a}</b></td></tr>" for g, n, a in [("der Brief", "ein Brief", "einen Brief"), ("das Paket", "ein Paket", "ein Paket"), ("die Karte", "eine Karte", "eine Karte")])
    ih = "".join(f"<tr><td>{g}</td><td><b>{m}</b></td><td><b>{i}</b></td></tr>" for g, m, i in [("der Pass", "meinen Pass", "Ihren Pass"), ("das Geld", "mein Geld", "Ihr Geld"), ("die Karte", "meine Karte", "Ihre Karte")])
    chk = [("Ich brauche", ["ein", "einen"], "einen", "Stempel."), ("Ich möchte", ["ein", "einen"], "ein", "Paket schicken."), ("Haben Sie", ["eine", "einen"], "eine", "Briefmarke?"),
           ("Ich suche", ["ein", "einen"], "einen", "Geldautomaten."), ("Haben Sie", ["Ihr", "Ihren"], "Ihren", "Pass?")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Akkusativ · Ihr", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>Das ist …</th><th>Ich brauche …</th></tr>{md}</table></div>
<div><table style="margin:0"><tr><th></th><th>ich habe …</th><th>haben Sie …?</th></tr>{ih}</table></div></div>
<div class="box" style="margin-top:2mm"><h4>REGELN</h4><b>Ich brauche, ich möchte, haben Sie</b> + <b>Akkusativ</b>. Nur <b>der</b> ändert sich: <b>einen, meinen, Ihren</b>. <b>Ihr</b> (mit großem I) passt zu <b>Sie</b>.</div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Was brauchst du heute?", "3 Min.")}
<div class="two"><div class="wline">Ich brauche {R("einen Kaffee.")}</div><div class="wline">Ich möchte {R("ein Buch kaufen.")}</div></div>""",
    30, """<ol><li>A: <i>der</i> und <i>einen</i> mit derselben Farbe markieren.</li>
<li><i>der Geldautomat → einen Geldautomaten</i>: nur als Ausdruck lernen.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich möchte schicken ein Paket.</td><td><b>Ich möchte ein Paket schicken.</b></td></tr>
<tr><td>Ich brauche ein Briefmarke.</td><td><b>Ich brauche eine Briefmarke.</b></td></tr>
<tr><td>siebzehn Euros</td><td><b>siebzehn Euro</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["30.2", "30.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "30.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "30.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>LAUTE</h4><b>ie</b> = langes i: <i>Br<b>ie</b>f, v<b>ie</b>r, s<b>ie</b>ben</i> &nbsp;·&nbsp; <b>ei</b> = ai: <i>dr<b>ei</b>, <b>ei</b>ne, m<b>ei</b>n</i></div>""",
    36, """<ol><li>Gegensatz üben: <i>vier – frei, Brief – breit, Sie – sei</i>.</li></ol>""")

    # Seite 5
    od1 = [("Ich brauche eine Briefmarke für eine Postkarte.", "2"), ("Guten Tag. Was möchten Sie?", "1"), ("Danke. Auf Wiedersehen!", "5"), ("Gern. Das macht einen Euro.", "3"), ("Hier, bitte.", "4")]
    o1 = "".join(f'<tr><td style="width:14mm;text-align:center">{A(n, "min-width:8mm")}</td><td>{s}</td></tr>' for s, n in od1)
    od = [("brauche / ich / Geld", "Ich brauche Geld."), ("Sie / haben / Ihren Pass / ?", "Haben Sie Ihren Pass?")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Du hast kein Geld.", ["Wo ist der Geldautomat?", "Wo ist der Briefkasten?"], "Wo ist der Geldautomat?"),
          ("Du möchtest den Preis wissen.", ["Was kostet das?", "Wie heißt das?"], "Was kostet das?")]
    cpl = "".join(f'<li>{a} → {ch(o, x)}</li>' for a, o, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ordne das Gespräch. Schreib 1–5.", "3 Min.")}
<table style="margin:0">{o1}</table>
{sub("B", "Ordne die Wörter.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Was sagst du?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Danach das Gespräch zu zweit laut lesen.</li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:50%'><b>{u}</b></td><td>{w}</td></tr>" for u, w in [("eine Briefmarke", "1 €"), ("eine Postkarte", "2 €"), ("ein Karton", "3 €"), ("ein Paket nach Brasilien", "17 €")])
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Frag und antworte: Was kostet …?", "3 Min.")}
<table style="margin:0"><tr><th>Bei der Post (Beispielpreise)</th><th>Preis</th></tr>{pr}</table>
{sub("B", "Spiel mit der Lehrkraft.", "6 Min.")}
<div class="two"><div class="msg"><b>Bei der Post</b><br>Du möchtest zwei Postkarten und zwei Briefmarken.<br>Frag: Was kostet das?<br>Frag: Wo ist der Briefkasten?</div>
<div class="msg"><b>Bei der Bank</b><br>Deine Karte ist weg.<br>Sag: Ich brauche eine neue Karte.<br>Frag: Brauchen Sie meinen Pass?</div></div>
<div class="bank" style="margin-top:3mm">Ich möchte … · Ich brauche … · Haben Sie …? · Was kostet das? · Danke schön!</div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Zahlst du gern mit Karte?</li><li>Wem schickst du Pakete oder Karten?</li><li>Was hast du in deiner Tasche?</li></ol>""",
    26, """<ol><li>B, Post: <i>Guten Tag. Was möchten Sie? … Das macht sechs Euro. Der Briefkasten ist dort.</i></li>
<li>B, Bank: <i>Ja, ich brauche Ihren Pass. Haben Sie Ihren Pass dabei?</i></li>
<li>C, Frage 2: <i>Wem</i> nur als Chunk; Antwort: <i>Meiner Mutter.</i> (vorsprechen)</li></ol>""")

    # Seite 7
    pc = [("Einheit 28", "Ich kann am Telefon nach einer Person fragen."), ("Einheit 29", "Ich kann ein Formular ausfüllen."),
          ("Einheit 30", "Ich kann ein Paket schicken."), ("Einheit 30", "Ich kann sagen, was ich brauche."), ("Einheit 30", "Ich kann nach dem Preis fragen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Eine Postkarte.</b> Schreib eine Postkarte aus Hamburg (3–4 Sätze).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Deine Liste.</b> Was brauchst du für eine Reise? <i>Ich brauche einen / ein / eine …</i></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Beispiel: <i>Liebe Mama, Hamburg ist schön. Heute ist es kalt. Viele Grüße, …</i><br>Nächste Stunde: Am Bahnhof.</p>""")

    b.extra("Hörtexte", f"""
{sub("30.1", "Post und Geldautomat (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("30.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("30.3", "Sätze")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 30 - Bei der Post und der Bank")
