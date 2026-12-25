# Speak! Essenziell A1 - Einheit 23 "Regeln" (alles auf Deutsch, für absolute Anfänger; Menschen A1, L20-21) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 23", audio_json=os.path.join(HERE, "audio_de-a1-einheit-23.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled (rule 2026-11-23)
PHOTOS = [("A", "der Müll", "der müll"), ("B", "die Ampel", "die ampel"), ("C", "die Wäsche", "die wäsche"), ("D", "der Helm", "der helm"),
          ("E", "das Fenster", "das fenster"), ("F", "der Staubsauger", "der staubsauger"), ("G", "der Parkplatz", "der parkplatz"), ("H", "das Geschirr", "das geschirr")]
BANK = ["die Ampel", "das Fenster", "das Geschirr", "der Helm", "der Müll", "der Parkplatz", "der Staubsauger", "die Wäsche"]

SCRIPT = [("Erzählerin", "Dialog eins. Bei Jonas."), ("Jonas", "Rafael, hilf mir bitte!"), ("Rafael", "Klar. Was muss ich machen?"),
          ("Jonas", "Räum die Küche auf und bring den Müll raus!"), ("Rafael", "Darf ich zuerst einen Kaffee trinken?"), ("Jonas", "Ja, aber schnell!"),
          ("Erzählerin", "Dialog zwei. Auf der Straße."), ("Lena", "Halt, Rafael! Die Ampel ist rot. Du musst warten."), ("Rafael", "Oh, danke!"),
          ("Lena", "Und fahr nicht ohne Helm!"), ("Rafael", "Rufst du mich heute Abend an?"), ("Lena", "Ja, ich rufe dich an."),
          ("Erzählerin", "Dialog drei. Im Treppenhaus."), ("Aylin", "Jonas, Rafael! Macht bitte das Fenster zu! Die Musik ist sehr laut."),
          ("Jonas", "Entschuldigung, Aylin!"), ("Aylin", "Ihr dürft Musik hören, aber nicht so laut.")]
S232 = BANK
S233 = ["Räum die Küche auf!", "Bring den Müll raus!", "Ich muss arbeiten.", "Darf ich?", "Du darfst hier nicht parken.", "Macht das Fenster zu!", "Ruf mich an!", "Ich rufe dich an."]
PLAN = [("Im Büro", "Du musst pünktlich sein.", "Du darfst hier nicht schlafen."), ("Auf der Straße", "Du musst an der Ampel warten.", "Du darfst hier nicht parken."),
        ("Im Haus", "Du musst den Müll rausbringen.", "Du darfst nicht laut Musik hören."), ("Im Kurs", "Du musst Deutsch sprechen.", "Du darfst nicht telefonieren.")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 23", "Regeln", "Haushalt und Straße · Räum auf! · müssen und dürfen",
                       [("DU KANNST", "um Hilfe bitten und über Regeln sprechen"),
                        ("SPRACHE", "Mach …! · Macht …! · ich muss · ich darf nicht · mich, dich"),
                        ("AUSSPRACHE", "ü wie in Müll · äu wie „oi“ in Räum · ä in Wäsche")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ gern ☐ nicht gern</span></td>' for w in ["Geschirr", "Wäsche", "Müll", "Staubsauger"])
    b.page(f"""{sec(1, "Einstieg: Zu Hause und auf der Straße", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "23.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Und du? Was machst du gern? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 23.2 (Seite 4).</li>
<li>B: <i>Die Wäsche? Nicht gern!</i></li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Haushalt und Straße</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>WG, Straße, Treppenhaus</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td>Imperativ <i>du / ihr</i> · <i>müssen, dürfen</i> · <i>mich, dich</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>Wörter und Sätze · ü · äu</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Imperativ, muss / darf, mich / dich</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Regeln · um Hilfe bitten</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>IMMER NOCH LANGSAM</h4>Zuerst der <b>du</b>-Imperativ (aktiv). Der <b>ihr</b>-Imperativ und <i>ihr dürft</i> werden nur erkannt. <i>müssen, dürfen</i> nur mit <i>ich</i> und <i>du</i>. <i>Klar, zuerst, Halt!, so laut</i> als Chunks.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael hilft Jonas in der Wohnung. Auf der Straße stoppt Lena ihn an der roten Ampel. Am Abend ist die Musik zu laut, und Aylin klingelt.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4><b>Du darfst nicht</b> parken = é proibido. <b>Du musst nicht</b> kommen = não precisa. Und beim du-Imperativ gibt es kein <i>du</i>: <i>Mach das!</i> (nicht <i>Du mach das!</i>).</div>
<div class="box"><h4>AUDIO</h4>Track 23.1 Drei Dialoge (langsam und natürlich) · Track 23.2 Haushalt und Straße · Track 23.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael hilft …", ["Jonas", "Aylin"], "Jonas"), ("Die Ampel ist …", ["grün", "rot"], "rot"), ("Die Musik ist …", ["zu laut", "schön"], "zu laut")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Was", "muss", " ich machen?"), ("Räum die Küche", "auf", "!"), ("", "Darf", " ich zuerst einen Kaffee trinken?"),
          ("Du", "musst", " warten."), ("Ja, ich rufe", "dich", " an."), ("Macht bitte das Fenster", "zu", "!")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Was muss ich machen?", "10 Min.")}
<p>Rafael hört heute viele Regeln. Wer sagt was?</p>
{audiocard(["23.1 · SLOW", "23.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "23.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "23.1 · NATURAL")}
<div class="bank">auf · Darf · dich · muss · musst · zu</div>
{twocol(gl, 4)}
{sub("C", "Lies die Dialoge mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören. <i>Halt!</i> mit der Hand zeigen.</li>
<li>B: <b>natürliche</b> Version, nach jedem Dialog stoppen.</li>
<li>Beim ersten Hören nur die Befehle klopfen: <i>Räum! Bring! Fahr!</i></li></ol>""")

    # Seite 3 (explanation first)
    im = [("du machst", "<b>Mach</b>!"), ("du bringst … raus", "<b>Bring</b> … <b>raus</b>!"), ("du räumst … auf", "<b>Räum</b> … <b>auf</b>!"), ("ihr macht", "<b>Macht</b>!")]
    ti = "".join(f"<tr><td>{p}</td><td>{d}</td></tr>" for p, d in im)
    md = "".join(f"<tr><td>{p}</td><td><b>{x}</b></td><td><b>{y}</b></td></tr>" for p, x, y in [("ich", "muss", "darf"), ("du", "musst", "darfst")])
    chk = [("", ["Mach", "Du mach"], "Mach", "das Fenster zu!"), ("", ["Hilfst", "Hilf"], "Hilf", "mir bitte!"), ("Ich", ["muss", "musst"], "muss", "die Wäsche machen."),
           ("Hier", ["darfst", "darf"], "darfst", "du nicht parken."), ("Rufst du", ["mich", "ich"], "mich", "an?")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: Mach! · müssen · dürfen", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<div class="two"><div><table style="margin:0"><tr><th>Satz</th><th>Imperativ</th></tr>{ti}</table>
<table style="margin-top:2mm"><tr><th></th><th>müssen</th><th>dürfen</th></tr>{md}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>du</b>: ohne <i>du</i>, ohne <i>-st</i>.<br><b>ihr</b>: ohne <i>ihr</i>.<br><br><b>müssen, dürfen</b> + Verb am <b>Ende</b>.<br><br>ich → <b>mich</b> · du → <b>dich</b><br><i>Ruf mich an! Ich rufe dich an.</i></div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Heute muss ich {R("arbeiten / Deutsch lernen …")}</div><div class="wline">Im Büro darf ich nicht {R("schlafen / laut telefonieren …")}</div></div>""",
    32, """<ol><li>A: <i>du machst</i> → <i>du</i> und <i>-st</i> mit dem Finger zudecken. <i>helfen → hilf</i> als Ausnahme zeigen.</li>
<li>B: Zuerst fragen: <i>Befehl, muss oder darf?</i></li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Du mach das!</td><td><b>Mach das!</b></td></tr>
<tr><td>Ich muss räume auf.</td><td><b>Ich muss aufräumen.</b></td></tr>
<tr><td>Du musst hier nicht parken. (Verbot)</td><td><b>Du darfst hier nicht parken.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["23.2", "23.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "23.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S232)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "23.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S233)}</div>
<div class="box"><h4>LAUTE</h4><b>ü</b>: <i>M<b>ü</b>ll, d<b>ü</b>rfen</i> &nbsp;·&nbsp; <b>äu</b> = „oi“: <i>R<b>äu</b>m auf</i> &nbsp;·&nbsp; <b>ä</b>: <i>W<b>ä</b>sche</i> &nbsp;·&nbsp; Akzent: <i><b>AUF</b>räumen, <b>RAUS</b>bringen</i></div>""",
    36, """<ol><li>Fehler 3 langsam erklären: Verbot = <i>darfst nicht</i>.</li>
<li><i>äu</i> klingt wie <i>eu</i> in <i>Euro</i>.</li></ol>""")

    # Seite 5
    gs = [("Ich", "muss", " heute arbeiten."), ("Du", "musst", " an der Ampel warten."), ("", "Darf", " ich das Fenster aufmachen?"),
          ("Hier", "darfst", " du nicht rauchen."), ("Ich rufe", "dich", " morgen an."), ("Jonas, ruf", "mich", " an!")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gs)]
    od = [("die Küche / auf / räum / !", "Räum die Küche auf!"), ("den Müll / raus / bring / !", "Bring den Müll raus!"), ("ich / muss / die Wäsche / machen", "Ich muss die Wäsche machen.")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    cp = [("Du machst das Fenster zu.", "Mach das Fenster zu!"), ("Du kommst bitte.", "Komm bitte!"), ("Du lernst Deutsch.", "Lern Deutsch!")]
    cpl = "".join(f'<li>{a} → {A(x, "min-width:42mm")}</li>' for a, x in cp)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
<div class="bank">Darf · darfst · dich · mich · muss · musst</div>
{twocol(gl5, 4)}
{sub("B", "Ordne.", "3 Min.")}
<ol>{ol5}</ol>
{sub("C", "Schreib den Imperativ.", "2 Min.")}
<ol>{cpl}</ol>""",
    24, """<ol><li>A: <i>rauchen</i> mit Geste zeigen.</li>
<li>C: Danach sagt die Lehrkraft Befehle, der Lernende spielt sie.</li></ol>""")

    # Seite 6
    pr = "".join(f"<tr><td style='width:22%'><b>{u}</b></td><td>{w}</td><td>{d}</td></tr>" for u, w, d in PLAN)
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Regeln. Lies und sprich. Ist das in Brasilien auch so?", "4 Min.")}
<table style="margin:0"><tr><th>Wo?</th><th>Du musst …</th><th>Du darfst nicht …</th></tr>{pr}</table>
{sub("B", "Bitte um Hilfe. Spiel mit der Lehrkraft.", "4 Min.")}
<div class="two"><div class="msg"><b>A:</b> Hilf mir bitte!<br><b>B:</b> Klar. Was muss ich machen?<br><b>A:</b> Bring den Müll raus!<br><b>B:</b> Okay, mach ich.</div>
<div class="msg"><b>A:</b> Darf ich hier parken?<br><b>B:</b> Nein, hier dürfen Sie nicht parken.<br><b>A:</b> Und da?<br><b>B:</b> Ja, da ist ein Parkplatz.</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "4 Min.")}
<ol style="line-height:1.8"><li>Was musst du heute machen?</li><li>Was darfst du zu Hause nicht machen?</li><li>Wer ruft dich oft an?</li></ol>""",
    28, """<ol><li>A: <i>Ja, in Brasilien auch. / Nein, nicht so.</i> genügt.</li>
<li>B: Dann Rollen tauschen. <i>Sie dürfen</i> als Chunk.</li>
<li>C: <i>Meine Mutter ruft mich oft an.</i></li></ol>""")

    # Seite 7
    pc = [("Einheit 21", "Ich kann sagen, was weh tut."), ("Einheit 22", "Ich kann sagen, wie ich früher war."),
          ("Einheit 23", "Ich kann um Hilfe bitten."), ("Einheit 23", "Ich kann sagen, was ich muss und nicht darf."), ("Einheit 23", "Ich kann 8 Wörter mit Artikel nennen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Meine Regeln zu Hause.</b> Schreib 4 Sätze mit <i>Ich muss …</i> und <i>Ich darf nicht …</i></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Ein Zettel für Jonas.</b> Schreib drei Bitten mit dem Imperativ.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Nächste Stunde: Einheit 24 <i>Kleidung</i>.</p>""")

    b.extra("Hörtexte", f"""
{sub("23.1", "Was muss ich machen? (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("23.2", "Haushalt und Straße")}
<p>{" · ".join(S232)}</p>
{sub("23.3", "Sätze")}
<p>{" · ".join(S233)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 23 - Regeln")
