# Speak! Essenziell A1 - Einheit 34 "Woher? Wo? Wohin?" (alles auf Deutsch, für absolute Anfänger; Block 4, Alltag) - shared engine + German layer
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_de import *
setup(band="A1 · EINHEIT 34", audio_json=os.path.join(HERE, "audio_de-a1-einheit-34.json"), img_dir=os.path.join(HERE, "img"), lang="de-DE")

# Einstieg: bank in alphabetical order (without article), photos shuffled
PHOTOS = [('A', 'der Bahnhof', 'der bahnhof'), ('B', 'der Park', 'der park'), ('C', 'die Apotheke', 'die apotheke'), ('D', 'das Café', 'das café'), ('E', 'der Supermarkt', 'der supermarkt'), ('F', 'die Bäckerei', 'die bäckerei'), ('G', 'das Büro', 'das büro'), ('H', 'der Arzt', 'der arzt')]
BANK = ['die Apotheke', 'der Arzt', 'die Bäckerei', 'der Bahnhof', 'das Büro', 'das Café', 'der Park', 'der Supermarkt']

SCRIPT = [('Erzählerin', 'Dialog eins. Am Samstag auf der Straße.'), ('Rafael', 'Hallo Lena! Hallo Katrin! Woher kommt ihr?'), ('Lena', 'Wir kommen vom Bahnhof.'), ('Katrin', 'Ich komme aus Berlin.'), ('Rafael', 'Und wohin geht ihr jetzt?'), ('Lena', 'Wir gehen zu Aylin ins Café.'), ('Rafael', 'Habt ihr Hunger?'), ('Katrin', 'Ja, wir haben Hunger!'), ('Erzählerin', 'Dialog zwei. Am Abend am Telefon.'), ('Jonas', 'Hallo Rafael! Wo seid ihr?'), ('Rafael', 'Wir sind bei Lena.'), ('Jonas', 'Ich komme vom Supermarkt. Ich habe Pizza.'), ('Rafael', 'Super! Dann komm zu Lena!'), ('Jonas', 'Ist Katrin auch da?'), ('Rafael', 'Ja. Aber morgen fährt sie nach Berlin.')]
S3 = ['Woher kommt ihr?', 'Wir kommen vom Bahnhof.', 'Ich komme aus Berlin.', 'Wo seid ihr?', 'Wir sind bei Lena.', 'Wohin geht ihr?', 'Wir gehen zu Aylin.', 'Habt ihr Hunger?']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Seite 1
    cover = cover_html(T, "NIVEAU A1 · EINHEIT 34", "Woher? Wo? Wohin?", "Menschen und Orte · Wo seid ihr?",
                       [("DU KANNST", "sagen, woher du kommst, wo du bist und wohin du gehst"),
                        ("SPRACHE", "ihr seid, ihr habt · aus, bei, von, zu, nach, in"),
                        ("AUSSPRACHE", "ei wie in seid · z wie in zu")])
    mt = "".join(f'<td style="width:25%;text-align:center"><b>{w}</b><br><span class="small">☐ heute ☐ nicht heute</span></td>' for w in ["zum Bäcker", "zum Arzt", "zum Supermarkt", "nach Hause"])
    b.page(f"""{sec(1, "Einstieg: Orte in der Stadt", "8 Min.")}
{sub("A", "Hör zu und sprich nach. Schreib.", "5 Min.", "34.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Wohin gehst du heute? Kreuz an und sprich.", "3 Min.")}
<table class="ck"><tr>{mt}</tr></table>""",
    30, """<ol><li>A: Track 34.2 (Seite 4).</li>
<li>B: <i>Ich gehe heute zum Bäcker.</i> Die Wörter <i>zum, nach Hause</i> erst als ganze Chunks.</li></ol>""", cover=cover)

    b.extra("Stundenüberblick · 55 Min.", """
<table><tr><th>Phase</th><th>Zeit</th><th>Ziel</th><th>Seite</th></tr>
<tr><td>1 Einstieg</td><td>8 Min.</td><td>8 Wörter: Orte</td><td>1</td></tr>
<tr><td>2 Hören</td><td>10 Min.</td><td>woher, wo, wohin</td><td>2</td></tr>
<tr><td>3 Grammatik</td><td>10 Min.</td><td><i>ihr seid, ihr habt · Präpositionen</i></td><td>3–4</td></tr>
<tr><td>4 Aussprache-Labor</td><td>5 Min.</td><td>ei, z</td><td>4</td></tr>
<tr><td>5 Üben</td><td>8 Min.</td><td>ihr-Formen, Woher/Wo/Wohin</td><td>5</td></tr>
<tr><td>6 Sprechen</td><td>12 Min.</td><td>Wer ist wo? · Rollenspiel</td><td>6</td></tr>
<tr><td>7 Abschluss</td><td>2 Min.</td><td>Selbstevaluation und Hausaufgaben</td><td>7</td></tr></table>
<div class="box"><h4>SO FUNKTIONIERT DIESES HANDBUCH</h4>Jede Seite entspricht der Seite im Kursbuch mit derselben Nummer. Deine Notizen stehen im <b>gelben Kasten</b>.
<span class="red">Die Lösungen in Rot</span> stehen nicht im Kursbuch. Die Etiketten <span class="time">5 Min.</span> zeigen die Zeit für jede Aktivität. Die Hörtexte stehen auf der letzten Seite.</div>
<div class="box"><h4>BLOCK 4: A1 IM ALLTAG</h4>Neu ist nur <b>ihr</b> (<i>seid, habt</i>). Die Präpositionen sind bekannt und kommen jetzt zusammen: erst <b>Woher</b>, dann <b>Wo</b>, dann <b>Wohin</b>.</div>
<div class="box sand"><h4>DIE GESCHICHTE</h4>Katrin, Lenas Schwester, kommt aus Berlin. Sie gehen zu Aylin. Am Abend kommt Jonas mit Pizza zu Lena.</div>
<div class="box"><h4>DAS PROBLEM FÜR BRASILIANER</h4>Portugiesisch hat oft nur <i>para / a</i>. Deutsch: <b>nach</b> Berlin, <b>zum</b> Arzt, <b>zu</b> Lena. <i>ihr</i> entspricht <i>vocês</i> unter Freunden.</div>
<div class="box"><h4>AUDIO</h4>Track 34.1 Wo seid ihr? (langsam und natürlich) · Track 34.2 Wörter · Track 34.3 Sätze</div>""")

    # Seite 2
    gr = [("Katrin kommt aus …", ["Wien", "Berlin"], "Berlin"), ("Sie gehen zu …", ["Aylin", "Jonas"], "Aylin"), ("Am Abend sind sie bei …", ["Lena", "Rafael"], "Lena")]
    wr = "".join(f'<td style="width:33%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in gr)
    gp = [("Wir kommen", "vom", " Bahnhof."), ("Ich komme", "aus", " Berlin."), ("Wir gehen", "zu", " Aylin."),
          ("Wo", "seid", " ihr?"), ("Wir sind", "bei", " Lena."), ("Morgen fährt sie", "nach", " Berlin.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Hören: Wo seid ihr?", "10 Min.")}
<p>Am Samstag trifft Rafael Lena und Katrin. Woher kommen sie? Wohin gehen sie?</p>
{audiocard(["34.1 · SLOW", "34.1 · NATURAL"])}
{sub("A", "Hör zu. Wähle.", "3 Min.", "34.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Hör noch einmal zu. Ergänze.", "5 Min.", "34.1 · NATURAL")}
<div class="bank">aus · bei · nach · seid · vom · zu</div>
{twocol(gl, 4)}
{sub("C", "Lies die Gespräche mit der Lehrkraft.", "2 Min.")}""",
    30, """<ol><li>A: <b>langsame</b> Version, zweimal hören.</li>
<li>B: <b>natürliche</b> Version, nach jedem Gespräch stoppen.</li>
<li>C: Der Lernende liest Rafael.</li></ol>""")

    # Seite 3
    vt = "".join(f"<tr><td><b>{p}</b></td><td>{s}</td><td>{h}</td></tr>" for p, s, h in [("wir", "sind", "haben"), ("ihr", "<b>seid</b>", "<b>habt</b>"), ("sie", "sind", "haben")])
    pt = "".join(f"<tr><td>{a}</td><td>{b_}</td><td>{c}</td></tr>" for a, b_, c in [
        ("<b>aus</b> Brasilien", "<b>in</b> Hamburg", "<b>nach</b> Berlin"),
        ("<b>von</b> Lena", "<b>bei</b> Lena", "<b>zu</b> Lena"),
        ("<b>vom</b> Arzt", "<b>beim</b> Arzt", "<b>zum</b> Arzt"),
        ("—", "<b>zu</b> Hause", "<b>nach</b> Hause")])
    chk = [("Ihr", ["seid", "sind"], "seid", "in Hamburg."), ("", ["Habt", "Haben"], "Habt", "ihr Zeit?"), ("Ich komme", ["aus", "nach"], "aus", "Brasilien."),
           ("Ich fahre", ["nach", "zu"], "nach", "Wien."), ("Ich bin", ["bei", "zu"], "bei", "Jonas."), ("Ich gehe", ["zum", "beim"], "zum", "Bäcker.")]
    cl = "".join(f'<li>{s} {ch(o, a)} {c}</li>' for s, o, a, c in chk)
    b.page(f"""{sec(3, "Grammatik: ihr · Woher? Wo? Wohin?", "10 Min.")}
{sub("A", "Lies die Erklärung.", "4 Min.")}
<table style="margin:0"><tr><th style="width:30%">Person</th><th>sein</th><th>haben</th></tr>{vt}</table>
<table style="margin:2mm 0 0"><tr><th style="width:33%">Woher?</th><th style="width:33%">Wo?</th><th>Wohin?</th></tr>{pt}</table>
<div class="box" style="margin-top:2mm"><h4>REGELN</h4><b>aus · in · nach</b>: Stadt und Land. <b>von · bei · zu</b>: Person. <b>vom · beim · zum</b>: Ort mit <i>der</i> oder <i>das</i>.</div>
{sub("B", "Wähle.", "3 Min.")}
<ol>{cl}</ol>
{sub("C", "Und du? Schreib.", "3 Min.")}
<div class="two"><div class="wline">Ich komme aus {R("Brasilien.")}</div><div class="wline">Heute gehe ich {R("zum Supermarkt.")}</div></div>""",
    24, """<ol><li>A: <i>Er ist in der Bank / in die Bank</i> heute nicht erklären. Nur die Muster der Tabelle.</li></ol>""")

    # Seite 4
    b.page(f"""{sub("D", "Typische Fehler", "2 Min.")}
<div class="box sand"><h4>ACHTUNG: TYPISCHE FEHLER</h4>
<table style="margin:0"><tr><th>Nicht sagen</th><th>Sag</th></tr>
<tr><td>Ihr sind hier.</td><td><b>Ihr seid hier.</b></td></tr>
<tr><td>Ich fahre zu Berlin.</td><td><b>Ich fahre nach Berlin.</b></td></tr>
<tr><td>Ich gehe nach der Arzt.</td><td><b>Ich gehe zum Arzt.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Aussprache-Labor", "5 Min.")}
{audiocard(["34.2", "34.3"])}
{sub("A", "Hör zu und sprich nach.", "2 Min.", "34.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{sub("B", "Hör zu und sprich nach.", "3 Min.", "34.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>LAUTE</h4><b>ei</b> wie in <i>s<b>ei</b>d, b<b>ei</b></i> &nbsp;·&nbsp; <b>z</b> = ts: <i><b>z</b>u, <b>z</b>um</i> &nbsp;·&nbsp; <b>au</b>: <i><b>au</b>s, H<b>au</b>se</i></div>""",
    36, """<ol><li><i>seid</i> klingt wie <i>seit</i>: am Ende <i>t</i>.</li></ol>""")

    # Seite 5
    ih = [("ihr komm", "", "t", ""), ("ihr wohn", "", "t", ""), ("ihr arbeit", "", "et", ""), ("Wo ", "", "seid", " ihr? (sein)"), ("", "", "Habt", " ihr Zeit? (haben)"), ("Wir ", "", "sind", " bei Aylin. (sein)")]
    il = [f'<li value="{i+1}">{a}{A(x, "min-width:14mm")}{c}</li>' for i, (a, _, x, c) in enumerate(ih)]
    so = [("aus Rom", "Woher?"), ("bei Jonas", "Wo?"), ("nach Wien", "Wohin?"), ("vom Supermarkt", "Woher?"), ("zum Bäcker", "Wohin?"), ("in Altona", "Wo?")]
    st = "".join(f'<tr><td style="width:50%">{a}</td><td>{A(x, "min-width:22mm")}</td></tr>' for a, x in so)
    od = [("ihr / wo / seid", "Wo seid ihr?"), ("gehen / wir / zu / Lena", "Wir gehen zu Lena."), ("ihr / Hunger / habt", "Habt ihr Hunger?")]
    ol5 = "".join(f'<li>{s}<div class="wline">{R(a)}</div></li>' for s, a in od)
    b.page(f"""{sec(5, "Üben", "8 Min.")}
{sub("A", "Ergänze.", "3 Min.")}
{twocol(il, 4)}
{sub("B", "Woher? Wo? Wohin? Schreib.", "3 Min.")}
<table style="margin:0">{st}</table>
{sub("C", "Ordne die Wörter.", "2 Min.")}
<ol>{ol5}</ol>""",
    22, """<ol><li>A: Nummer 3: <i>ihr arbeit<b>e</b>t</i>.</li></ol>""")

    # Seite 6
    who = "".join(f"<tr><td><b>{a}</b></td><td>{b_}</td><td>{c}</td><td>{d}</td></tr>" for a, b_, c, d in [
        ("Lena", "vom Büro", "bei Aylin", "nach Hause"), ("Jonas", "vom Supermarkt", "in Altona", "zu Lena"), ("Katrin", "aus Berlin", "bei Lena", "nach Berlin")])
    b.page(f"""{sec(6, "Sprechen", "12 Min.")}
{sub("A", "Wer ist wo? Frag und antworte.", "4 Min.")}
<table style="margin:0"><tr><th style="width:19%">Person</th><th>Woher?</th><th>Wo?</th><th>Wohin?</th></tr>{who}</table>
<div class="bank" style="margin-top:2mm">Woher kommt Lena? · Wo ist Jonas? · Wohin fährt Katrin?</div>
{sub("B", "Am Telefon. Spiel mit der Lehrkraft.", "5 Min.")}
<div class="two"><div class="msg"><b>Anrufer oder Anruferin</b><br>Wo seid ihr?<br>Habt ihr Hunger?<br>Wohin geht ihr?</div>
<div class="msg"><b>Du (mit Freunden)</b><br>Wir sind bei …<br>Ja, wir haben …<br>Wir gehen zu …</div></div>
{sub("C", "Und du? Antworte der Lehrkraft.", "3 Min.")}
<ol style="line-height:1.8"><li>Woher kommst du?</li><li>Wo wohnst du?</li><li>Wohin fährst du im Urlaub?</li></ol>""",
    22, """<ol><li>B: Danach Rollen tauschen. Der Lernende fragt <i>ihr</i>.</li></ol>""")

    # Seite 7
    pc = [("Einheit 32", "Ich kann höflich bestellen."), ("Einheit 33", "Ich kann meinen Tag erzählen."),
          ("Einheit 34", "Ich kann fragen: Wo seid ihr?"), ("Einheit 34", "Ich kann sagen, woher ich komme."), ("Einheit 34", "Ich kann sagen, wohin ich gehe.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Abschluss und Hausaufgaben", "2 Min.")}
{sub("A", "Selbstevaluation", "1 Min.")}
<table class="ck"><tr><th style="width:19mm"></th><th>Auf Deutsch …</th><th style="width:18mm">Leicht!</th><th style="width:18mm">Manchmal</th><th style="width:18mm">Noch nicht</th></tr>{pcr}</table>
{sub("B", "Hausaufgaben", "1 Min.")}
<p><b>1. Mein Samstag.</b> Woher kommst du? Wo bist du? Wohin gehst du? (3–4 Sätze)</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>2. Eine Nachricht an zwei Freunde.</b> Schreib mit <i>ihr</i>: Wo … ? Habt … ?</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Beispiel: <i>Hallo! Wo seid ihr? Habt ihr Zeit? Ich gehe ins Café.</i><br>Nächste Stunde: Bist du fit für A1?</p>""")

    b.extra("Hörtexte", f"""
{sub("34.1", "Wo seid ihr? (langsam und natürlich)")}
<p style="line-height:1.5">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("34.2", "Wörter")}
<p>{" · ".join(BANK)}</p>
{sub("34.3", "Sätze")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essenziell 34 - Woher Wo Wohin")
