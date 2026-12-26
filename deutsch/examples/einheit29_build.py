# Speak! Essenziell A1 - Einheit 29 "Formulare und Schilder" (alles auf Deutsch, für absolute Anfänger; Block 4, Alltag) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 29", audio_json=os.path.join(HERE, "audio_de-a1-einheit-29.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [('A', 'der Pass', 'der pass'), ('B', 'das Schild', 'das schild'), ('C', 'die Unterschrift', 'die unterschrift'), ('D', 'das Formular', 'das formular'), ('E', 'die Bibliothek', 'die bibliothek'), ('F', 'der Stempel', 'der stempel'), ('G', 'das Foto', 'das foto'), ('H', 'der Kugelschreiber', 'der kugelschreiber')]
BANK = ['die Bibliothek', 'das Formular', 'das Foto', 'der Kugelschreiber', 'der Pass', 'das Schild', 'der Stempel', 'die Unterschrift']

SCRIPT = [('Erzählerin', 'Dialog eins. In der Bibliothek.'), ('Bibliothekar', 'Guten Tag. Was kann ich für Sie tun?'), ('Rafael', 'Guten Tag. Ich möchte einen Ausweis für die Bibliothek.'), ('Bibliothekar', 'Gern. Sie müssen das Formular ausfüllen. Wie ist Ihr Familienname?'), ('Rafael', 'Costa.'), ('Bibliothekar', 'Wann sind Sie geboren?'), ('Rafael', 'Am dritten Mai neunzehnhundertvierundneunzig.'), ('Bibliothekar', 'Wo wohnen Sie?'), ('Rafael', 'In Hamburg, Lange Straße zwölf.'), ('Bibliothekar', 'Gut. Bitte unterschreiben Sie hier.'), ('Erzählerin', 'Dialog zwei. Die Schilder.'), ('Rafael', 'Lena, darf man hier essen?'), ('Lena', 'Nein, hier darf man nicht essen. Da ist ein Schild.'), ('Rafael', 'Und darf man hier telefonieren?'), ('Lena', 'Nein. Du musst das Handy ausschalten.'), ('Rafael', 'Muss ich leise sein?'), ('Lena', 'Ja! Psst!')]
S3 = ['Wie ist Ihr Familienname?', 'Wann sind Sie geboren?', 'Am dritten Mai.', 'Wo wohnen Sie?', 'Bitte unterschreiben Sie hier.', 'Sie müssen das Formular ausfüllen.', 'Darf man hier essen?', 'Hier darf man nicht rauchen.']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 29", "Formulare und Schilder", "Name, Adresse, Geburtsdatum · Darf man hier essen?",
                       [("DU KANNST", "ein Formular ausfüllen und einfache Schilder lesen"),
                        ("SPRACHE", "Ich muss … · Hier darf man nicht … · Ich bin am … geboren."),
                        ("AUSSPRACHE", "sch, st und sp")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ oft ☐ nie</span></td>' for w in ["im Internet", "auf Papier", "auf der Arbeit", "auf Reisen"])
    b.page(f"""{sec(1, "Einstieg: In der Bibliothek", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "29.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Wo füllst du Formulare aus? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 29.2 (Seite 4).</li>
<li>B: <i>Ich fülle oft Formulare im Internet aus.</i> (Satz vorsprechen.)</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Formulare</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>Ausweis, Schilder</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>müssen, dürfen</i> · persönliche Daten</td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>sch, st, sp</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>Formular, Schilder</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Daten erfragen · Anmeldung</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>BLOCK 4: A1 IM ALLTAG</h4>Keine neue große Grammatik: <i>müssen</i> und <i>dürfen</i> kommen wieder. <i>ausfüllen, unterschreiben, Was kann ich für Sie tun?</i> als ganze Sätze lernen.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Rafael braucht einen Bibliotheksausweis und füllt ein Formular aus. Dann liest er mit Lena die Schilder: nicht essen, nicht telefonieren, leise sein.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4><b>Du musst nicht</b> heißt: es ist nicht nötig. <b>Du darfst nicht</b> heißt: es ist verboten. Bitte mit Beispielen zeigen. In Deutschland ist der <b>Familienname</b> wichtig: Man sagt <i>Herr Costa</i>, nicht <i>Herr Rafael</i>.</div>
<div class="box"><h4>AUDIO</h4>Track 29.1 In der Bibliothek (langsam und natürlich) · Track 29.2 Wörter · Track 29.3 Sätze</div>""")

    # Seite 2
    gr = [("Rafael möchte …", ["ein Buch", "einen Ausweis"], "einen Ausweis"), ("Rafael wohnt in der …", ["Lange Straße", "Kurze Straße"], "Lange Straße"), ("Hier darf man … essen.", ["nicht", "gern"], "nicht")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    fo = [("Familienname", "Costa"), ("Vorname", "Rafael"), ("Geburtsdatum", "3. Mai 1994"), ("Straße, Nummer", "Lange Straße 12"), ("Wohnort", "Hamburg")]
    ft = "".join(f"<tr><td style='width:42%'><b>{k}</b></td><td>{v if k == 'Vorname' else A(v, 'min-width:55mm')}</td></tr>" for k, v in fo)
    b.page(f"""{sec(2, "Hören: Ein Ausweis für die Bibliothek", "10 Min.")}
<p>Rafael ist in der Bibliothek. Was muss er machen?</p>
{audiocard(["29.1 · SLOW", "29.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "29.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze das Formular.", "5 Min.", "29.1 · NATURAL")}
<div class="box" style="margin:0"><h4>ANMELDUNG · STADTBIBLIOTHEK</h4><table style="margin:0">{ft}</table></div>
{sub("C", "Lies die Gespräche mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jeder Antwort stoppen.</li>
<li>C: Mit dem Hörtext auf der letzten Seite; der Lernende liest Rafael.</li></ol>""")

    # Seite 3
    md = "".join(f"<tr><td>{p}</td><td><b>{k}</b></td><td><b>{m}</b></td></tr>" for p, k, m in [("ich", "muss", "darf"), ("du", "musst", "darfst"), ("er / sie / man", "muss", "darf"), ("Sie", "müssen", "dürfen")])
    fr = [("Sie", "müssen", "hier", "unterschreiben."), ("Du", "musst", "das Handy", "ausschalten."), ("Hier", "darf", "man nicht", "essen.")]
    tf = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td><td>{m}</td><td><b>{e}</b></td></tr>" for a, v, m, e in fr)
    chk = [("Hier ist ein Verbot: Man", ["muss nicht", "darf nicht"], "darf nicht", "rauchen."), ("Für den Ausweis", ["muss", "musst"], "muss", "ich ein Formular ausfüllen."),
           ("Du", ["darf", "darfst"], "darfst", "hier nicht telefonieren."), ("Es ist Sonntag. Ich", ["muss nicht", "darf nicht"], "muss nicht", "arbeiten."),
           ("Sie müssen hier", ["unterschreiben", "unterschreibt"], "unterschreiben", ".")]
    cl = "".join(f'<li>{s} {ch(o, a)}{"" if c == "." else " "}{c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: müssen · dürfen", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<table style="margin:0"><tr><th>Platz 1</th><th>Verb (Platz 2)</th><th></th><th>Ende</th></tr>{tf}</table>
<div class="two" style="margin-top:2mm"><div><table style="margin:0"><tr><th></th><th>müssen</th><th>dürfen</th></tr>{md}</table></div>
<div class="box" style="margin:0"><h4>REGELN</h4><b>Ich muss …</b> = Es ist nötig.<br><b>Ich darf …</b> = Es ist erlaubt.<br><b>Ich darf nicht …</b> = Es ist verboten.<br><b>Ich muss nicht …</b> = Es ist nicht nötig.</div></div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Was musst du heute machen? Was darfst du zu Hause nicht?", "3 Min.")}
<div class="two"><div class="wline">Ich muss {R("heute arbeiten.")}</div><div class="wline">Ich darf nicht {R("rauchen.")}</div></div>""",
    30, """<ol><li>A: Laut lesen und auf das Verb am Ende zeigen.</li>
<li>Gesten helfen: <i>verboten</i> = Hände kreuzen.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ich muss unterschreiben hier.</td><td><b>Ich muss hier unterschreiben.</b></td></tr>
<tr><td>Ich bin geboren in 1994.</td><td><b>Ich bin 1994 geboren.</b></td></tr>
<tr><td>am drei Mai</td><td><b>am dritten Mai</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["29.2", "29.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "29.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "29.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>LAUTE</h4><b>sch</b>: <i><b>Sch</b>ild, unter<b>sch</b>reiben</i> &nbsp;·&nbsp; <b>st</b> = scht: <i><b>St</b>empel, <b>St</b>raße</i> &nbsp;·&nbsp; <b>sp</b> = schp: <i><b>Sp</b>ort, <b>sp</b>rechen</i></div>""",
    36, """<ol><li><i>st, sp</i> am Anfang: wie <i>sch</i>. In der Mitte nicht: <i>Post, erst</i>. Ohne <i>e</i> davor sprechen (nicht <i>esport</i>).</li></ol>""")

    # Seite 5
    daten = [("Vorname", "Julia"), ("Familienname", "Weber"), ("Geburtsdatum", "7. Juni 1990"), ("Geburtsort", "Bremen"), ("Wohnort", "Hamburg")]
    ft5 = "".join(f"<tr><td style='width:42%'><b>{k}</b></td><td>{A(v, 'min-width:55mm')}</td></tr>" for k, v in daten)
    signs = [("a", "RAUCHEN VERBOTEN"), ("b", "BITTE HANDYS AUSSCHALTEN"), ("c", "MONTAGS GESCHLOSSEN"), ("d", "BITTE HIER WARTEN")]
    sg = "".join(f'<td style="width:25%;text-align:center;border:2px solid #176074;font-weight:700">{k}) {t}</td>' for k, t in signs)
    sn = [("Du musst hier warten.", "d"), ("Hier darf man nicht rauchen.", "a"), ("Am Montag kannst du nicht kommen.", "c"), ("Du darfst hier nicht telefonieren.", "b")]
    snl = "".join(f'<li>{s} {A(x, "min-width:10mm")}</li>' for s, x in sn)
    od = [("muss / ich / unterschreiben / hier / ?", "Muss ich hier unterschreiben?"), ("man / darf / hier / parken / ?", "Darf man hier parken?")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Lies und ergänze das Formular.", "3 Min.")}
<div class="msg">Ich heiße Julia Weber. Ich bin am 7. Juni 1990 in Bremen geboren. Jetzt wohne ich in Hamburg.</div>
<table style="margin:2mm 0 0">{ft5}</table>
{sub("B", "Welches Schild? Schreib a–d.", "3 Min.")}
<table class="ck" style="margin:0"><tr>{sg}</tr></table>
<ol>{snl}</ol>
{sub("C", "Ordne die Wörter.", "2 Min.")}
<ol>{ol5}</ol>""",
    22, """<ol><li>B: Danach fragen: <i>Wo siehst du dieses Schild?</i></li></ol>""")

    # Seite 6
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Frag die Lehrkraft und schreib. Echte Daten oder Fantasie.", "4 Min.")}
<table style="margin:0"><tr><th style="width:34%">Formular</th><th>Frage</th><th style="width:34%">Antwort</th></tr>
<tr><td><b>Familienname</b></td><td>Wie ist Ihr Familienname?</td><td>{A("", "min-width:40mm")}</td></tr>
<tr><td><b>Vorname</b></td><td>Wie ist Ihr Vorname?</td><td>{A("", "min-width:40mm")}</td></tr>
<tr><td><b>Geburtsdatum</b></td><td>Wann sind Sie geboren?</td><td>{A("", "min-width:40mm")}</td></tr>
<tr><td><b>Wohnort</b></td><td>Wo wohnen Sie?</td><td>{A("", "min-width:40mm")}</td></tr></table>
{sub("B", "Rollenspiel: Anmeldung im Sportstudio.", "5 Min.")}
<div class="two"><div class="msg"><b>Du bist neu</b><br>Sag: Ich möchte Sport machen.<br>Antworte auf die Fragen.<br>Frag: Muss ich ein Foto bringen?</div>
<div class="msg"><b>Im Studio</b><br>Guten Tag. Was kann ich für Sie tun?<br>Bitte füllen Sie das Formular aus.<br>Unterschreiben Sie hier.</div></div>
{sub("C", "Und bei dir? Was darf man auf der Arbeit nicht machen?", "3 Min.")}
<div class="bank">Auf der Arbeit darf man nicht … · Ich muss immer … · Ich muss nicht …</div>""",
    26, """<ol><li>B: Erst spielst du das Studio. Du brauchst ein Foto: <i>Ja, Sie müssen ein Foto bringen.</i> Dann Rollen tauschen.</li>
<li>Niemand muss echte Daten sagen.</li></ol>""")

    # Seite 7
    pc = [("Einheit 26", "Ich kann gratulieren."), ("Einheit 28", "Ich kann am Telefon nach einer Person fragen."),
          ("Einheit 29", "Ich kann ein Formular ausfüllen."), ("Einheit 29", "Ich kann nach persönlichen Daten fragen."), ("Einheit 29", "Ich kann Schilder verstehen.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Über mich.</b> Schreib 3–4 Sätze: Name, Geburtsdatum, Wohnort. (Fantasie ist okay.)</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Drei Regeln.</b> Schreib drei Regeln für dein Büro oder dein Haus. <i>Hier darf man nicht …</i></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Beispiel: <i>Ich heiße Ana Lima. Ich bin am ersten Juli geboren. Ich wohne in Recife.</i><br>Nächste Stunde: Bei der Post und der Bank.</p>""")

    b.extra("Hörtexte", f"""
{sub("29.1", "In der Bibliothek (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("29.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("29.3", "Sätze")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 29 - Formulare und Schilder")
