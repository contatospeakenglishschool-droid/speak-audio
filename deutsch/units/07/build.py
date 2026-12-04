# Speak! Essenziell A1 - Einheit 07 "Im Büro" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L6) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 07", audio_json=os.path.join(HERE, "audio_de-a1-einheit-07.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "der Drucker", "der drucker"), ("B", "die Maus", "die maus"), ("C", "der Kalender", "der kalender"), ("D", "die Tastatur", "die tastatur"),
          ("E", "der Bildschirm", "der bildschirm"), ("F", "das Telefon", "das telefon"), ("G", "der Computer", "der computer"), ("H", "der Laptop", "der laptop")]
BANK = ["der Bildschirm", "der Computer", "der Drucker", "der Kalender", "der Laptop", "die Maus", "die Tastatur", "das Telefon"]

SCRIPT = [("Erzählerin", "Dialog eins. Am Empfang."), ("Rafael", "Entschuldigung, Frau Krüger. Ich brauche einen Laptop."),
          ("Frau Krüger", "Einen Laptop? Moment … Hier, bitte. Brauchen Sie auch eine Maus?"),
          ("Rafael", "Nein, danke. Ich habe eine Maus. Aber ich habe keinen Kuli."), ("Frau Krüger", "Hier sind zwei Kulis."), ("Rafael", "Danke schön!"),
          ("Erzählerin", "Dialog zwei. Im Büro."), ("Lena", "Rafael, was suchst du?"), ("Rafael", "Ich suche den Drucker."),
          ("Lena", "Der Drucker ist da, links."), ("Rafael", "Ah, danke! Und hast du Papier?"), ("Lena", "Ja, hier."),
          ("Erzählerin", "Dialog drei. Am Abend."), ("Jonas", "Hast du einen Computer zu Hause?"),
          ("Rafael", "Nein, ich habe keinen Computer. Ich habe einen Laptop und ein Handy."), ("Jonas", "Ich brauche einen Drucker. Hast du einen?"),
          ("Rafael", "Nein, leider nicht.")]
S072 = BANK
S073 = ["Ich brauche einen Laptop.", "Ich suche den Drucker.", "Ich habe keinen Computer.", "Ich brauche eine Maus.", "Hast du ein Telefon?", "eine Maus, zwei Mäuse", "ein Kuli, zwei Kulis"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 07", "Im Büro", "Dinge im Büro · brauchen, suchen, haben",
                       [("DU KANNST", "sagen, was du brauchst, was du suchst und was du (nicht) hast"),
                        ("SPRACHE", "Akkusativ: den / einen / keinen · brauchen, suchen, haben · Plural (erste Formen)"),
                        ("AUSSPRACHE", "au / äu wie in Maus, Mäuse · Wortakzent: Bildschirm")])
    mine = ["einen Laptop", "einen Computer", "einen Drucker", "ein Telefon", "eine Tastatur", "einen Kalender"]
    mt1 = "".join(f'<td style="width:16.6%;text-align:center">☐<br><span class="small">{w}</span></td>' for w in mine)
    b.page(f"""{sec(1, "Einstieg: im Büro", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "07.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Was hast du zu Hause? Kreuz an.", "3 Min.")}
<p class="small" style="margin:0 0 1mm">Ich habe …</p>
<table class="ck"><tr>{mt1}</tr></table>""",
    30, """<ol><li>A: Track 07.2 (Seite 4). Fast alle Wörter sind <i>der</i>-Wörter – das ist wichtig für Seite 3. Wiederholung zuerst: <i>Was ist das? Das ist ein / kein …</i></li>
<li>B: Nur ankreuzen und sagen: <i>Ich habe einen Laptop.</i> Die Form <i>einen</i> nur nachsprechen; die Regel kommt auf Seite 3.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Dinge im Büro mit Fotos · Was hast du?</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Im Büro: drei kurze Dialoge</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Akkusativ: <i>den / einen / keinen</i> · <i>brauchen, suchen, haben</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Büro-Wörter und Sätze · <i>au / äu</i> · Plural</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Akkusativ ergänzen, ordnen, Plural verbinden</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Am Empfang: Ich brauche … · Hast du …?</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu ist der erste Fall nach dem Verb: der <b>Akkusativ</b>. Gute Nachricht: Nur die <i>der</i>-Wörter ändern sich (<i>den, einen, keinen</i>); <i>die</i> und <i>das</i> bleiben gleich. Dazu drei Verben: <i>brauchen, suchen, haben</i>. Der Plural kommt nur mit wenigen Beispielen (zum Erkennen, nicht zum Lernen).</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael braucht Dinge für seinen Arbeitsplatz. Frau Krüger gibt ihm einen Laptop und zwei Kulis. Lena zeigt ihm den Drucker. Am Abend braucht Jonas einen Drucker – aber Rafael hat keinen.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Im Portugiesischen ändert sich der Artikel nach dem Verb nicht („preciso de um notebook“). Im Deutschen: <b>der</b> Laptop → Ich brauche <b>einen</b> Laptop. Typisch: <i>Ich brauche ein Laptop</i> ✗. Und „não tenho computador“ = <b>Ich habe keinen Computer</b> (nicht <i>nicht einen</i>).</div>
<div class="box"><h4>AUDIO</h4>Track 07.1 Drei Dialoge (langsam und natürlich) · Track 07.2 Büro · Track 07.3 Sätze und Plural</div>""")

    # Seite 2
    gr = [("Rafael braucht …", ["einen Laptop", "eine Maus"], "einen Laptop"), ("Rafael sucht …", ["den Drucker", "den Computer"], "den Drucker"), ("Rafael hat …", ["einen Computer", "keinen Computer"], "keinen Computer")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Ich brauche", "einen", " Laptop."), ("Aber ich habe", "keinen", " Kuli."), ("Hier sind zwei", "Kulis", "."),
          ("Rafael, was", "suchst", " du?"), ("Ich suche", "den", " Drucker."), ("Ich", "brauche", " einen Drucker.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Im Büro", "10 Min.")}
<p>Rafael braucht Dinge für seinen Arbeitsplatz. Er spricht mit Frau Krüger, mit Lena und am Abend mit Jonas.</p>
{audiocard(["07.1 · SLOW", "07.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "07.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "07.1 · NATURAL")}
<div class="bank">brauche · den · einen · keinen · Kulis · suchst</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. Neue Wörter nur verstehen: <i>Moment</i>, <i>links</i> (mit der Hand zeigen), <i>das Papier</i>, <i>leider nicht</i>.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen. Auf <i>einen / keinen / den</i> achten – gleich danach kommt die Regel.</li>
<li>C: Der Lernende ist Rafael, dann tauschen.</li></ol>""")

    # Seite 3 (explanation first)
    rows = [("<b>der</b> Laptop", "Das ist <b>der</b> / <b>ein</b> / <b>kein</b> Laptop.", "Ich brauche <b>den</b> / <b>einen</b> / <b>keinen</b> Laptop."),
            ("<b>die</b> Maus", "Das ist die / eine / keine Maus.", "Ich habe die / eine / keine Maus."),
            ("<b>das</b> Telefon", "Das ist das / ein / kein Telefon.", "Ich suche das / ein / kein Telefon.")]
    tr_ = "".join(f"<tr><td>{a}</td><td>{n}</td><td>{k}</td></tr>" for a, n, k in rows)
    vb = [("ich", "brauche", "suche", "habe"), ("du", "brauchst", "suchst", "hast"), ("Sie", "brauchen", "suchen", "haben")]
    tv = "".join(f"<tr><td>{p}</td><td>{a}</td><td>{s}</td><td>{h}</td></tr>" for p, a, s, h in vb)
    chk = [("Ich brauche", ["ein", "einen"], "einen", "Drucker."), ("Ich suche", ["der", "den"], "den", "Kalender."), ("Ich habe", ["eine", "einen"], "eine", "Tastatur."),
           ("Ich habe", ["keinen", "kein"], "kein", "Telefon."), ("Ich habe", ["nicht einen", "keinen"], "keinen", "Computer.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: der Akkusativ", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<table style="margin:0"><tr><th>Artikel</th><th>Nominativ: Das ist …</th><th>Akkusativ: Ich brauche / suche / habe …</th></tr>{tr_}</table>
<div class="two" style="margin-top:2mm"><div><table style="margin:0"><tr><th></th><th>brauchen</th><th>suchen</th><th>haben</th></tr>{tv}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4>Nach <i>brauchen, suchen, haben</i> kommt der <b>Akkusativ</b>. &nbsp;·&nbsp; Nur <b>der</b> ändert sich: der → <b>den</b>, ein → <b>einen</b>, kein → <b>keinen</b>. &nbsp;·&nbsp; <b>die</b> und <b>das</b> bleiben gleich. &nbsp;·&nbsp; Plural: immer <b>die</b> (die Kulis, die Mäuse).</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich brauche {R("einen / eine / ein …")}</div><div class="wline">Ich habe keinen / keine / kein {R("…")}</div></div>""",
    32, """<ol><li>A: Zuerst die Tabelle lesen, dann die Regeln. Merksatz: <i>Nur der Mann ändert sich</i> (der → den). Die Formen von <i>brauchen, suchen, haben</i> nur für <i>ich / du / Sie</i>.</li>
<li>B: Bei jedem Satz fragen: <i>der, die oder das?</i> Erst dann wählen. Satz 4: <i>das Telefon → kein</i>.</li>
<li>C: Freie Antworten. Die Lehrkraft fragt nach: <i>Brauchst du auch einen Drucker?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich brauche ein Laptop.</td><td><b>Ich brauche einen Laptop.</b></td></tr>
<tr><td>Ich suche der Drucker.</td><td><b>Ich suche den Drucker.</b></td></tr>
<tr><td>Ich habe nicht einen Computer.</td><td><b>Ich habe keinen Computer.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["07.2", "07.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "07.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S072)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "07.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S073)}</div>
<div class="box"><h4>LAUTE</h4><b>au</b> = „au“: <i>M<b>au</b>s</i> &nbsp;·&nbsp; <b>äu</b> = „oi“ (wie <i>eu</i>): <i>M<b>äu</b>se</i> &nbsp;·&nbsp; Akzent am Anfang: <i><b>Bild</b>schirm, <b>Ka</b>lender</i>, aber: <i>Tasta<b>tur</b>, Tele<b>fon</b></i> &nbsp;·&nbsp; <b>den</b> / <b>einen</b>: das <i>-n</i> deutlich sprechen!</div>""",
    36, """<ol><li>Fehler: Beim Sprechen hört man <i>ein</i> / <i>einen</i> kaum – darum das <i>-n</i> übertrieben deutlich sprechen lassen.</li>
<li>4A/4B: <i>Maus – Mäuse</i>: der Umlaut im Plural ist häufig (<i>Mann – Männer</i>), aber jetzt nur zeigen. Jedes Wort zweimal nachsprechen.</li></ol>""")

    # Seite 5
    gw = ["einen", "eine", "ein", "den", "keinen", "keine"]
    gs = [("Ich brauche", " Kalender."), ("Brauchst du", " Maus?"), ("Ich habe", " Telefon."), ("Lena sucht", " Drucker."), ("Ich habe", " Bildschirm."), ("Jonas hat", " Tastatur.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    od = [("brauche / ich / Laptop / einen", "Ich brauche einen Laptop."), ("du / was / suchst / ?", "Was suchst du?"), ("Computer / habe / keinen / ich", "Ich habe keinen Computer.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    mt = [("ein Kuli", "c", "zwei Laptops"), ("eine Maus", "d", "zwei Telefone"), ("ein Laptop", "a", "zwei Kulis"), ("ein Telefon", "b", "zwei Mäuse")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">den · ein · eine · einen · keine · keinen</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "2 Min.")}
<ol>{ol5}</ol>
{sub("C", "Singular und Plural. Verbinde.", "3 Min.")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A: Zuerst den Artikel suchen (Seite 1): <i>der Kalender → einen</i>, <i>die Maus → eine</i>, <i>das Telefon → ein</i>.</li>
<li>C: Plural nur erkennen. Endungen: <i>-s</i> (Kulis, Laptops), <i>-e</i> (Telefone), Umlaut (Mäuse).</li></ol>""")

    # Seite 6
    items = [("Rafael", "braucht: einen Kalender · hat: keinen Drucker"), ("Lena", "sucht: den Kuli · hat: einen Laptop"),
             ("Jonas", "braucht: einen Drucker · hat: keinen Computer"), ("Frau Krüger", "sucht: das Telefon · hat: eine Tastatur")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{n}</b>{d}</div>' for n, d in items)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Am Empfang. Spiel mit der Lehrkraft.", "6 Min.")}
<div class="msg"><b>A:</b> Guten Morgen! Ich brauche einen Bildschirm.<br><b>B:</b> Einen Bildschirm? Moment … Hier, bitte. Brauchen Sie auch eine Tastatur?<br><b>A:</b> Nein, danke. Ich habe eine Tastatur. Aber ich habe keinen Kalender.<br><b>B:</b> Hier ist ein Kalender.</div>
<div class="bank" style="background:#fff">Ich brauche … · Brauchen Sie auch …? · Ich habe (k)einen / (k)eine / (k)ein … · Hier, bitte.</div>
{sub("B", "Frag und antworte: Was braucht / sucht / hat er oder sie?", "6 Min.")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
<div class="msg"><b>A:</b> Was braucht Rafael?<br><b>B:</b> Er braucht einen Kalender. Er hat keinen Drucker.</div>""",
    30, """<ol><li>A: Die Lehrkraft ist zuerst Frau Krüger (Sie). Dann tauschen und andere Dinge wählen (Seite 1).</li>
<li>B: <i>er / sie braucht, sucht, hat</i> nur nachsprechen (3. Person kommt später ausführlich). Wichtig ist der Akkusativ: <i>einen / den / keinen</i>.</li></ol>""")

    # Seite 7
    pc = [("Einheit 06", "Ich kann ein / eine und kein / keine benutzen."), ("Einheit 07", "Ich kann sagen, was ich brauche und suche."),
          ("Einheit 07", "Ich kann den Akkusativ bei der-Wörtern benutzen (einen / den / keinen)."), ("Einheit 07", "Ich kann 8 Dinge im Büro nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Ich brauche", "einen", "Computer."), ("Ich suche", "die", "Maus."), ("Ich habe", "kein", "Telefon."), ("Hast du", "einen", "Kalender?")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")} {c}</li>' for i, (a, x, c) in enumerate(hw)]
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Ergänze.</b> (den, die, einen, kein)</p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Mein Arbeitsplatz.</b> Was hast du? Was brauchst du? Schreib 4 Sätze.</p>
<div class="msg">Ich habe einen Laptop und eine Maus. · Ich habe keinen Drucker. · Ich brauche …</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Der Lernende liest seinen Text vor. In Einheit 08 kommen Freizeit und Hobbys, <i>können</i>, die Verben mit Vokalwechsel (<i>fahren, lesen, sprechen</i>) und <i>doch</i>. Danach (Nummer 09) kommt die erste Wiederholung.</p>""")

    b.extra("Hörtexte", f"""
{sub("07.1", "Im Büro (langsam und natürlich)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("07.2", "Büro")}
<p>{" · ".join(S072)}</p>
{sub("07.3", "Sätze und Plural")}
<p>{" · ".join(S073)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 07 - Im Buero")
