# Speak! Essenziell A1 - Einheit 21 "Beim Arzt" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L18) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 21", audio_json=os.path.join(HERE, "audio_de-a1-einheit-21.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "die Hand", "die hand"), ("B", "das Ohr", "das ohr"), ("C", "der Rücken", "der rücken"), ("D", "das Auge", "das auge"),
          ("E", "der Fuß", "der fuß"), ("F", "der Kopf", "der kopf"), ("G", "der Hals", "der hals"), ("H", "der Bauch", "der bauch")]
BANK = ["das Auge", "der Bauch", "der Fuß", "der Hals", "die Hand", "der Kopf", "das Ohr", "der Rücken"]

SCRIPT = [("Erzählerin", "Dialog eins. Im Büro."), ("Lena", "Rafael, wie geht’s?"), ("Rafael", "Nicht gut. Mein Kopf tut weh."), ("Lena", "Du sollst zum Arzt gehen."), ("Rafael", "Ja, vielleicht."),
          ("Erzählerin", "Dialog zwei. Beim Arzt."), ("Doktor Braun", "Guten Tag, Herr Costa. Was tut Ihnen weh?"), ("Rafael", "Mein Hals tut weh. Und mein Kopf."),
          ("Doktor Braun", "Bleiben Sie zwei Tage zu Hause. Trinken Sie viel Tee."), ("Rafael", "Soll ich Tabletten nehmen?"), ("Doktor Braun", "Nein. Schlafen Sie doch viel!"),
          ("Erzählerin", "Dialog drei. Am Telefon."), ("Aylin", "Rafael, was sagt der Arzt?"), ("Rafael", "Ich soll im Bett bleiben und Tee trinken."), ("Aylin", "Ich bringe dir eine Suppe."), ("Rafael", "Oh, das ist nett. Danke!")]
S212 = BANK
S213 = ["Was tut Ihnen weh?", "Mein Kopf tut weh.", "Die Füße tun weh.", "Bleiben Sie zu Hause!", "Trinken Sie viel Tee!", "Schlafen Sie doch!", "Ich soll im Bett bleiben.", "Gute Besserung!"]
PRO = [("Mein Kopf tut weh.", "Trinken Sie viel Wasser."), ("Mein Rücken tut weh.", "Schwimmen Sie oft."), ("Meine Augen tun weh.", "Arbeiten Sie nicht so lange."),
       ("Meine Füße tun weh.", "Bleiben Sie zu Hause."), ("Ich bin müde.", "Schlafen Sie viel.")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 21", "Beim Arzt", "Gesundheit · Was tut weh? · Trinken Sie viel Tee!",
                       [("DU KANNST", "sagen, was weh tut, und Ratschläge verstehen und geben"),
                        ("SPRACHE", "mein Kopf tut weh · Trinken Sie! · Schlafen Sie doch! · ich soll"),
                        ("AUSSPRACHE", "h in Hals und Hand · ü wie in Rücken · langes u in Fuß")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["Kopf", "Rücken", "Hals", "Bauch"])
    b.page(f"""{sec(1, "Einstieg: Der Körper", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "21.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Was tut manchmal weh? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 21.2 (Seite 4). Dann auf den Körper zeigen: <i>Das ist der Kopf.</i></li>
<li>B: <i>Der Rücken: oft.</i> Niemand muss über die Gesundheit sprechen: eine Person erfinden ist okay.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Körper</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Büro, Arzt, Telefon</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Imperativ mit <i>Sie</i> · <i>doch</i> · <i>sollen</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · h · ü</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>tut / tun weh, ordnen, sollen</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Patient und Arzt</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Neu sind der <b>Imperativ mit Sie</b> und <b>sollen</b>. <i>tut weh</i> ist ein fester Ausdruck. <i>vielleicht, zum Arzt, zu Hause, Gute Besserung!</i> nur als Chunks.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael ist krank: Kopf und Hals tun weh. Lena schickt ihn zum Arzt. Doktor Braun sagt: zwei Tage zu Hause bleiben. Aylin bringt eine Suppe.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>„Estou com dor de cabeça“ = <b>Mein Kopf tut weh.</b> Beim Imperativ steht <b>Sie</b> immer da: <i>Trinken <b>Sie</b>!</i> Und <i>sollen</i> ist ein Rat von einer anderen Person („o médico disse para eu …“).</div>
<div class="box"><h4>AUDIO</h4>Track 21.1 Drei Dialoge (langsam und natürlich) · Track 21.2 Der Körper · Track 21.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael geht es …", ["gut", "nicht gut"], "nicht gut"), ("Er bleibt … zu Hause.", ["zwei Tage", "eine Woche"], "zwei Tage"), ("Aylin bringt …", ["einen Tee", "eine Suppe"], "eine Suppe")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Mein Kopf tut", "weh", "."), ("Du", "sollst", " zum Arzt gehen."), ("Was tut", "Ihnen", " weh?"),
          ("", "Trinken", " Sie viel Tee."), ("", "Soll", " ich Tabletten nehmen?"), ("Ich soll im Bett", "bleiben", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Was tut weh?", "10 Min.")}
<p>Rafael ist krank. Was sagen Lena, der Arzt und Aylin?</p>
{audiocard(["21.1 · SLOW", "21.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "21.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "21.1 · NATURAL")}
<div class="bank">bleiben · Ihnen · Soll · sollst · Trinken · weh</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>krank</i> mit Geste zeigen.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>C: Beim Arzt immer <i>Sie</i>.</li></ol>""")

    # Seite 3 (explanation first)
    im = [("Sie trinken Tee.", "<b>Trinken Sie</b> Tee!"), ("Sie bleiben zu Hause.", "<b>Bleiben Sie</b> zu Hause!"), ("Sie schlafen viel.", "<b>Schlafen Sie doch</b> viel!")]
    ti = "".join(f"<tr><td>{p}</td><td>{d}</td></tr>" for p, d in im)
    so = "".join(f"<tr><td>{p}</td><td><b>{f}</b></td></tr>" for p, f in [("ich", "soll"), ("du", "sollst"), ("er / sie", "soll"), ("Sie", "sollen")])
    chk = [("Ich", ["soll", "sollst"], "soll", "viel trinken."), ("Du", ["soll", "sollst"], "sollst", "schlafen."), ("Mein Bauch", ["tut", "tun"], "tut", "weh."),
           ("Meine Augen", ["tut", "tun"], "tun", "weh."), ("Herr Costa,", ["bleiben Sie", "Sie bleiben"], "bleiben Sie", "im Bett!")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Trinken Sie! · sollen", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th>Satz</th><th>Ratschlag (Imperativ)</th></tr>{ti}</table>
<table style="margin-top:2mm"><tr><th></th><th>sollen</th></tr>{so}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>Imperativ mit Sie</b>: Verb <b>zuerst</b>, dann <b>Sie</b>.<br><br><b>doch</b> = freundlicher.<br><br><b>sollen</b> + Verb am <b>Ende</b>: <i>Ich soll Tee trinken.</i><br><br>Eins: <b>tut</b> weh · zwei oder mehr: <b>tun</b> weh.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Gib einen Rat.", "3 Min.")}
<div class="two"><div class="wline">Trinken Sie {R("viel Wasser / Tee …")}</div><div class="wline">Gehen Sie doch {R("zum Arzt / spazieren …")}</div></div>""",
    32, """<ol><li>A: Die Wörter mit Kärtchen legen: <i>Sie · trinken</i> → <i>Trinken · Sie</i>.</li>
<li>B: Zuerst fragen: <i>Wer? Ein Körperteil oder zwei?</i></li>
<li>C: <i>spazieren</i> nur wenn gefragt.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Mein Kopf ist weh.</td><td><b>Mein Kopf tut weh.</b></td></tr>
<tr><td>Sie trinken Tee! (Rat)</td><td><b>Trinken Sie Tee!</b></td></tr>
<tr><td>Ich soll trinken Tee.</td><td><b>Ich soll Tee trinken.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["21.2", "21.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "21.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S212)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "21.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S213)}</div>
<div class="box"><h4>LAUTE</h4><b>h</b> am Anfang hört man: <i><b>H</b>als, <b>H</b>and, <b>H</b>ause</i> &nbsp;·&nbsp; <b>ü</b>: <i>R<b>ü</b>cken, F<b>ü</b>ße</i> &nbsp;·&nbsp; <b>au</b>: <i>B<b>au</b>ch, <b>Au</b>ge</i></div>""",
    36, """<ol><li><i>h</i>: ein Blatt Papier vor den Mund halten; es bewegt sich.</li>
<li>Ein <i>h</i> nach dem Vokal hört man nicht: <i>Ohr</i>, <i>weh</i>.</li></ol>""")

    # Seite 5
    gs = [("Mein Hals", "tut", " weh."), ("Meine Füße", "tun", " weh."), ("Was tut", "Ihnen", " weh?"),
          ("Ich", "soll", " im Bett bleiben."), ("Du", "sollst", " nicht arbeiten."), ("Trinken", "Sie", " viel Wasser!")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gs)]
    od = [("Sie / zu Hause / bleiben / !", "Bleiben Sie zu Hause!"), ("soll / ich / Tee / trinken", "Ich soll Tee trinken."), ("weh / mein / tut / Rücken", "Mein Rücken tut weh.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Ich bin müde.", ["Schlafen Sie viel!", "Arbeiten Sie viel!"], "Schlafen Sie viel!"), ("Mein Hals tut weh.", ["Trinken Sie Tee!", "Spielen Sie Fußball!"], "Trinken Sie Tee!"),
          ("Meine Augen tun weh.", ["Lesen Sie lange!", "Lesen Sie nicht so lange!"], "Lesen Sie nicht so lange!")]
    cpl = "".join(f'<li>{a} → {ch(o, x)}</li>' for a, o, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">Ihnen · Sie · soll · sollst · tun · tut</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Welcher Rat ist gut?", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: Satz 1 und 2 vergleichen: <i>ein Hals, zwei Füße</i>.</li>
<li>C: Der Lernende liest Problem und Rat laut.</li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:48%'>{x}</td><td>{y}</td></tr>" for x, y in PRO)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Problem und Rat. Die Lehrkraft sagt das Problem, du gibst den Rat.", "4 Min.")}
<table style="margin:0"><tr><th>Problem</th><th>Rat</th></tr>{pr}</table>
{sub("B", "Beim Arzt. Spiel mit der Lehrkraft.", "5 Min.")}
<div class="two"><div class="msg"><b>Arzt:</b> Was tut Ihnen weh?<br><b>Patient:</b> Mein Bauch tut weh.<br><b>Arzt:</b> Essen Sie eine Suppe und trinken Sie Tee.<br><b>Patient:</b> Danke!</div>
<div class="msg"><b>A:</b> Was sagt der Arzt?<br><b>B:</b> Ich soll im Bett bleiben.<br><b>A:</b> Gute Besserung!<br><b>B:</b> Danke, das ist nett.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Gehst du oft zum Arzt?</li><li>Was trinkst du, wenn du krank bist?</li><li>Was soll ein Freund bei Kopfschmerzen machen?</li></ol>""",
    28, """<ol><li>A: Spalte „Rat“ beim zweiten Mal zudecken.</li>
<li>B: Dann Rollen tauschen und ein anderes Problem wählen.</li>
<li>C: <i>wenn du krank bist</i> und <i>Kopfschmerzen</i> (= der Kopf tut weh) nur erklären, nicht üben.</li></ol>""")

    # Seite 7
    pc = [("Einheit 19", "Ich kann sagen, wann und wie lange."), ("Einheit 20", "Ich kann sagen, was ich machen will."),
          ("Einheit 21", "Ich kann sagen, was weh tut."), ("Einheit 21", "Ich kann einen Rat geben."), ("Einheit 21", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Drei Ratschläge</b> für Rafael. Schreib mit <i>Sie</i>.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Nachricht an Lena.</b> Du bist krank. Was tut weh? Was sollst du machen?</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Einheit 22 <i>Früher und heute</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("21.1", "Was tut weh? (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("21.2", "Der Körper")}
<p>{" · ".join(S212)}</p>
{sub("21.3", "Sätze")}
<p>{" · ".join(S213)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 21 - Beim Arzt")
