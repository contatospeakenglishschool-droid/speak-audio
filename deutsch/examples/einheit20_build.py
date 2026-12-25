# Speak! Essenziell A1 - Einheit 20 "Pläne und Wünsche" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L17) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 20", audio_json=os.path.join(HERE, "audio_de-a1-einheit-20.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "das Motorrad", "das motorrad"), ("B", "die Weltreise", "die weltreise"), ("C", "der Hund", "der hund"), ("D", "das Klavier", "das klavier"),
          ("E", "der Marathon", "der marathon"), ("F", "das Boot", "das boot"), ("G", "die Gitarre", "die gitarre"), ("H", "das Kochbuch", "das kochbuch")]
BANK = ["das Boot", "die Gitarre", "der Hund", "das Klavier", "das Kochbuch", "der Marathon", "das Motorrad", "die Weltreise"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Büro."), ("Lena", "Rafael, was willst du im Urlaub machen?"), ("Rafael", "Ich will in die Berge fahren."),
          ("Lena", "Allein?"), ("Rafael", "Nein, mit Jonas. Und ohne Laptop!"),
          ("Erzählerin", "Dialog zwei. Im Café."), ("Rafael", "Aylin, was ist dein Wunsch?"), ("Aylin", "Ich will ein Kochbuch schreiben."),
          ("Rafael", "Toll! Mit deinen Rezepten?"), ("Aylin", "Ja. Und ich will eine Woche ohne Handy leben."),
          ("Erzählerin", "Dialog drei. Im Treppenhaus."), ("Jonas", "Rafael, du wirst bald dreißig, oder?"), ("Rafael", "Ja, im Mai werde ich dreißig."),
          ("Jonas", "Was willst du dann machen?"), ("Rafael", "Ich will gut Deutsch sprechen. Und du?"), ("Jonas", "Ich will Lehrer werden.")]
S202 = BANK
S203 = ["Was willst du machen?", "Ich will eine Weltreise machen.", "Ich will Gitarre spielen.", "Ich werde dreißig.", "Er will Lehrer werden.", "Mit dem Hund.", "Ohne das Handy.", "Das ist mein Wunsch."]
PLAN = [("Rafael", "in die Berge fahren", "mit Jonas, ohne Laptop"), ("Aylin", "ein Kochbuch schreiben", "mit Rezepten"), ("Jonas", "Lehrer werden", "nach dem Studium"),
        ("Lena", "einen Marathon laufen", "ohne Pause"), ("Herr Schneider", "eine Weltreise machen", "mit dem Boot")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 20", "Pläne und Wünsche", "Wünsche · Was willst du machen? · mit und ohne",
                       [("DU KANNST", "über Pläne und Wünsche sprechen"),
                        ("SPRACHE", "ich will / du willst · ich werde dreißig · mit dem Hund · ohne das Handy"),
                        ("AUSSPRACHE", "w wie „v“: will, werde, Weltreise · ei: dreißig")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ ja ☐ nein</span></td>' for w in ["Hund", "Motorrad", "Klavier", "Marathon"])
    b.page(f"""{sec(1, "Einstieg: Meine Wünsche", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "20.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Gefällt dir das? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 20.2 (Seite 4).</li>
<li>B: <i>Der Hund gefällt mir. Das Motorrad gefällt mir nicht.</i> (Einheit 17)</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Wünsche</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Büro, Café, Treppenhaus</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>wollen, werden</i> · <i>mit, ohne</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · w · ei</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>will / werde, ordnen, mit / ohne</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Wünsche der Nachbarn · meine Pläne</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu sind <b>wollen</b> (ich, du, er/sie, Sie) und <b>werden</b> (ich, du, er/sie). Die Satzklammer ist schon von <i>können</i> bekannt. <i>mit deinen Rezepten, bald, oder?</i> nur verstehen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael will mit Jonas in die Berge fahren, ohne Laptop. Aylin will ein Kochbuch schreiben. Rafael wird im Mai dreißig, und Jonas will Lehrer werden.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4><i>ich will</i> = <b>eu quero</b> (kein Futur wie englisch <i>will</i>). <i>werden</i> = <b>tornar-se</b>; <i>bekommen</i> = <b>receber</b>: <i>Ich will Lehrer bekommen</i> ✗. Höflich bestellen: <i>ich möchte</i>, nicht <i>ich will</i>.</div>
<div class="box"><h4>AUDIO</h4>Track 20.1 Drei Dialoge (langsam und natürlich) · Track 20.2 Wünsche · Track 20.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael fährt im Urlaub …", ["in die Berge", "ans Meer"], "in die Berge"), ("Aylin will … schreiben.", ["ein Kochbuch", "eine E-Mail"], "ein Kochbuch"), ("Jonas will … werden.", ["Arzt", "Lehrer"], "Lehrer")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich", "will", " in die Berge fahren."), ("Nein,", "mit", " Jonas."), ("Und", "ohne", " Laptop!"),
          ("Ich will ein Kochbuch", "schreiben", "."), ("Im Mai", "werde", " ich dreißig."), ("Ich will Lehrer", "werden", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Was willst du machen?", "10 Min.")}
<p>Was wollen Rafael, Aylin und Jonas?</p>
{audiocard(["20.1 · SLOW", "20.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "20.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "20.1 · NATURAL")}
<div class="bank">mit · ohne · schreiben · werde · werden · will</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>allein</i> mit Geste (ein Finger).</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li></ol>""")

    # Seite 3 (explanation first)
    vb = [("ich", "will", "werde"), ("du", "willst", "wirst"), ("er / sie", "will", "wird"), ("Sie", "wollen", "—")]
    tv = "".join(f"<tr><td>{p}</td><td><b>{w}</b></td><td><b>{x}</b></td></tr>" for p, w, x in vb)
    chk = [("Ich", ["will", "willst"], "will", "Klavier spielen."), ("Du", ["will", "willst"], "willst", "ein Motorrad kaufen."), ("Er", ["wird", "werde"], "wird", "im Mai dreißig."),
           ("Ich fahre mit", ["dem", "das"], "dem", "Boot."), ("Ich lebe ohne", ["dem", "das"], "das", "Handy.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: wollen · werden · mit · ohne", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>wollen</th><th>werden</th></tr>{tv}</table>
<table style="margin-top:2mm"><tr><th></th><th>Platz 2</th><th></th><th>Ende</th></tr><tr><td>Ich</td><td><b>will</b></td><td>Gitarre</td><td><b>spielen</b>.</td></tr><tr><td>Er</td><td><b>will</b></td><td>Lehrer</td><td><b>werden</b>.</td></tr></table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>wollen</b> + Verb am <b>Ende</b>.<br><br><b>werden</b> + Alter oder Beruf: <i>Ich werde dreißig. Er wird Koch.</i><br><br><b>mit</b> + Dativ: mit <b>dem</b> Hund, mit <b>der</b> Gitarre<br><b>ohne</b> + Akkusativ: ohne <b>den</b> Hund, ohne <b>das</b> Handy</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich will {R("… lernen / machen")}</div><div class="wline">Ich will nicht ohne {R("mein Handy / meine Familie …")}</div></div>""",
    32, """<ol><li>A: Mit zwei Händen die Satzklammer zeigen: <i>will … spielen</i>.</li>
<li>B: <i>mit / ohne</i>: zuerst den Artikel nennen.</li>
<li>C: <i>ohne mein Handy</i> als Chunk akzeptieren.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich will spielen Gitarre.</td><td><b>Ich will Gitarre spielen.</b></td></tr>
<tr><td>Ich will Lehrer bekommen.</td><td><b>Ich will Lehrer werden.</b></td></tr>
<tr><td>Ohne dem Handy.</td><td><b>Ohne das Handy.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["20.2", "20.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "20.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S202)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "20.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S203)}</div>
<div class="box"><h4>LAUTE</h4><b>w</b> = „v“: <i><b>w</b>ill, <b>w</b>erde, <b>W</b>eltreise</i> &nbsp;·&nbsp; <b>ei</b>: <i>dr<b>ei</b>ßig, <b>ei</b>ne</i> &nbsp;·&nbsp; Akzent: <i>GiTARre, KlaVIER, MARathon</i></div>""",
    36, """<ol><li>Fehler 2: <i>bekommen</i> = <i>receber</i>. Ein Beispiel: <i>Ich bekomme eine Pizza.</i></li>
<li><i>w</i>: Die Zähne berühren die Unterlippe.</li></ol>""")

    # Seite 5
    gs = [("Ich", "will", " eine Weltreise machen."), ("Lena,", "willst", " du auch kommen?"), ("Aylin", "will", " ein Kochbuch schreiben."),
          ("Ich", "werde", " im Mai dreißig."), ("Du", "wirst", " bald Lehrer."), ("Herr Schneider,", "wollen", " Sie ein Boot kaufen?")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gs)]
    od = [("will / ich / Klavier / spielen", "Ich will Klavier spielen."), ("du / machen / was / willst / ?", "Was willst du machen?"), ("Lena / einen Marathon / laufen / will", "Lena will einen Marathon laufen.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Ich trinke Kaffee", ["mit", "ohne"], "ohne", "Milch. Er ist schwarz."), ("Jonas wohnt", ["mit", "ohne"], "mit", "zwei Freunden."), ("Ich fahre in die Berge", ["mit", "ohne"], "ohne", "Laptop. Ich will nicht arbeiten.")]
    cpl = "".join(f'<li>{a} {ch(o, x)} {c}</li>' for a, o, x, c in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">werde · will · will · willst · wirst · wollen</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "mit oder ohne?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Zuerst die Person markieren.</li>
<li>C: Danach: <i>Trinkst du Kaffee mit oder ohne Milch?</i></li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:25%'><b>{u}</b></td><td>{w}</td><td style='width:32%'>{d}</td></tr>" for u, w, d in PLAN)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Frag und antworte: Was will …?", "4 Min.")}
<table style="margin:0"><tr><th>Wer?</th><th>Wunsch</th><th>Wie?</th></tr>{pr}</table>
{sub("B", "Sprich mit der Lehrkraft.", "4 Min.")}
<div class="two"><div class="msg"><b>A:</b> Was willst du machen?<br><b>B:</b> Ich will eine Weltreise machen.<br><b>A:</b> Mit wem?<br><b>B:</b> Mit meiner Familie.</div>
<div class="msg"><b>A:</b> Wollen Sie ein Instrument lernen?<br><b>B:</b> Ja, ich will Klavier spielen.<br><b>A:</b> Toll! Viel Glück!<br><b>B:</b> Danke!</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Was willst du im Urlaub machen?</li><li>Was willst du lernen?</li><li>Ohne was kannst du nicht leben?</li></ol>""",
    28, """<ol><li>A: <i>Was will Lena? Sie will einen Marathon laufen.</i></li>
<li>B: <i>Mit wem? Mit meiner Familie</i> als Chunk. Dann Rollen tauschen.</li>
<li>C: <i>Ohne mein Handy.</i></li></ol>""")

    # Seite 7
    pc = [("Einheit 17", "Ich kann sagen, was mir gefällt."), ("Einheit 19", "Ich kann sagen, wann und wie lange."),
          ("Einheit 20", "Ich kann sagen, was ich machen will."), ("Einheit 20", "Ich kann mit und ohne benutzen."), ("Einheit 20", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Meine drei Wünsche.</b> Schreib 3 Sätze.</p>
<div class="msg">Ich will … · mit … · ohne …</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Nachricht an Rafael.</b> Frag: Was willst du im Urlaub machen?</p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Einheit 21 <i>Beim Arzt</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("20.1", "Was willst du machen? (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("20.2", "Wünsche")}
<p>{" · ".join(S202)}</p>
{sub("20.3", "Sätze")}
<p>{" · ".join(S203)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 20 - Pläne und Wünsche")
