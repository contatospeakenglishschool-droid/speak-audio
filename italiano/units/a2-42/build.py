# Speak! Ponte A2 - Unità 42 "Tanti auguri!" (tutto in italiano) - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from engine_it import *
import speak_engine as _se
import grammar_ref_it
_se.SERIES = "Ponte"
setup(band="A2 · UNITÀ 42", audio_json=os.path.join(HERE, "audio_it-a2-unita-42.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [('A', 'il portafoglio', 'portafoglio'), ('B', 'i cioccolatini', 'cioccolatini'), ('C', "l'ombrello", 'ombrello'), ('D', "il biglietto d'auguri", 'biglietto'),
          ('E', "l'orologio", 'orologio'), ('F', 'il mazzo di fiori', 'fiori'), ('G', 'la cravatta', 'cravatta'), ('H', 'lo spumante', 'spumante')]
# word bank: alphabetical, ignoring the article
BANK = ["il biglietto d'auguri", 'i cioccolatini', 'la cravatta', 'il mazzo di fiori', "l'ombrello", "l'orologio", 'il portafoglio', 'lo spumante']

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-unita-42"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["42.1 Dialoghi"].split("\n")]
SCRIPT = [("Narratore" if n == "Narrator" else n, t.replace("...", "…")) for n, t in SCRIPT]
S402 = [x.split(": ", 1)[1] for x in _r["42.2 Ripeti"].split("\n")]
S403 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["42.3 Quale preposizione"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "LIVELLO A2 · UNITÀ 42", "Tanti auguri!", "La festa a sorpresa · <b>nel, sul, dalla, agli · non solo… ma anche</b>",
                       [("SAI FARE", "fare gli auguri, dare e ricevere un regalo, brindare"),
                        ("LINGUA", "La torta è sul tavolo. · Questo è da parte mia. · Non solo una festa, ma anche lo spumante!"),
                        ("PRONUNCIA", "le doppie: della, nella, sulla")])
    b.page(f"""{sec(1, "Riscaldamento: i regali", "8 min")}
{sub("A", "Guarda, ascolta e ripeti. Poi scrivi la parola sotto la foto.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Parla con l'insegnante.", "4 min")}
<ol><li>Quando è il tuo compleanno? Come lo festeggi?</li><li>Qual è il regalo più bello che hai ricevuto?</li><li>Ti piacciono le feste a sorpresa? Perché?</li></ol>""",
    28, """<ol><li>A: <i>il portafoglio</i> = a carteira; <i>l'orologio</i> = o relógio; <i>lo spumante</i> = o espumante.</li>
<li>B: rispondere con frasi intere; riprendere le preposizioni (<i>a maggio, in famiglia</i>).</li></ol>""", cover=cover)

    b.extra("Panoramica della lezione · 55 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Obiettivo</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento</td><td>8 min</td><td>8 foto: i regali</td><td>1</td></tr>
<tr><td>2 Ascolto</td><td>10 min</td><td>Sorpresa! · I regali</td><td>2</td></tr>
<tr><td>3 Grammatica</td><td>10 min</td><td>Preposizioni articolate · non solo… ma anche</td><td>3</td></tr>
<tr><td>+ Riferimento grammaticale</td><td>–</td><td>La tabella completa · gli auguri</td><td>4</td></tr>
<tr><td>4 Laboratorio di pronuncia</td><td>4 min</td><td>Le doppie · quale preposizione?</td><td>5</td></tr>
<tr><td>5 Pratica</td><td>9 min</td><td>Preposizioni · non solo… ma anche · dal verbo al nome</td><td>6</td></tr>
<tr><td>6 Parlare</td><td>12 min</td><td>Il regalo giusto · la festa</td><td>7</td></tr>
<tr><td>7 Conclusione</td><td>2 min</td><td>Autovalutazione e compiti</td><td>8</td></tr></table>
<div class="box sand"><h4>LA STORIA CONTINUA</h4>Domenica 27 dicembre 2026, l'una. Festa a sorpresa per Franco a casa della signora Rossi: torta di carote con il cioccolato (ricetta di nonna Teresa), brindisi, regali. La signora Rossi regala una cravatta, Bruno un libro di fotografia, Júlia la foto della neve in una cornice. Franco la mette sul comodino.</div>
<div class="box"><h4>IL PROBLEMA PER I BRASILIANI</h4>Il portoghese unisce <i>no, na, do, da</i>; l'italiano unisce anche <b>a, da, su</b>: <b>al, dal, sul</b>. Attenzione: <i>no</i> = <b>nel</b> (in italiano <i>no</i> è "não"). <i>Parabéns</i> = <b>Auguri!</b> per il compleanno; <b>Complimenti!</b> per un successo.</div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>Si brinda con <i>Cin cin!</i> o <i>Alla salute!</i> guardandosi negli occhi. <i>Cento di questi giorni!</i> è l'augurio classico di compleanno. Il regalo di solito si apre subito.</div>
<div class="box"><h4>AUDIO</h4>Traccia 42.1 I due dialoghi (lento e naturale) · Traccia 42.2 Ascolta e ripeti · Traccia 42.3 Quale preposizione?</div>""")

    p1 = [("Franco si siede vicino", "alla finestra"), ("La torta è di", "carote"), ("La ricetta è della", "nonna (di Júlia)"),
          ("Lo spumante è", "nel frigorifero"), ("Bruno brinda", "alla salute di Franco")]
    p1l = "".join(f"<tr><td>{a}</td><td>{A(x, 'min-width:50mm')}</td></tr>" for a, x in p1)
    vf = [("La signora Rossi regala una cravatta.", "V"), ("Il libro di Bruno parla di cucina.", "F"), ("Júlia regala una foto della neve.", "V"),
          ("Nella foto c'è anche Franco.", "F"), ("Franco mette la foto sul tavolo.", "F")]
    vfr = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:16mm;text-align:center'>{ch(['V', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(vf))
    b.page(f"""{sec(2, "Ascolto: sorpresa!", "10 min")}
{audiocard(["42.1 · SLOW", "42.1 · NATURAL"])}
{sub("A", "Prima parte. La sorpresa. Completa.", "4 min", "42.1 · SLOW")}
<table style="margin:0;width:94%">{p1l}</table>
{sub("B", "Seconda parte. I regali. Vero (V) o falso (F)?", "4 min", "42.1 · NATURAL")}
<table style="margin:0">{vfr}</table>
{sub("C", "Quale regalo è il più bello per Franco? Perché?", "2 min")}
<div class="wline">{R("Risposta libera: La foto, perché è un ricordo di una giornata speciale.")}</div>""",
    22, """<ol><li>A: prima versione <b>lenta</b>. Chiedere: perché le luci sono spente? (è una sorpresa).</li>
<li>B: frase 4: Júlia dice che Franco era dietro il telefono; frase 5: sul <b>comodino</b>.</li></ol>""")

    rules = [("<i>a + il</i> →", ["al", "allo"], "al"), ("<i>in + il</i> →", ["nel", "inel"], "nel"), ("<i>su + la</i> →", ["sulla", "sula"], "sulla"),
             ("<i>da + la</i> →", ["della", "dalla"], "dalla"), ("Davanti a <i>s</i> + consonante (<i>scaffale</i>) si usa", ["nello", "nel"], "nello"),
             ("<i>Non solo una festa, <b>ma anche</b> lo spumante</i>: si aggiunge", ["una cosa in più", "un contrasto"], "una cosa in più")]
    rl = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rules)
    cc = [("La torta è", ["sul", "nel"], "sul", "tavolo."), ("Questo regalo è", ["dalla", "della"], "dalla", "parte di Marta."),
          ("Brindiamo", ["alla", "nella"], "alla", "salute!"), ("Franco è il fratello", ["della", "alla"], "della", "signora Rossi.")]
    cc[1] = ("Il regalo arriva", ["dalla", "della"], "dalla", "zia.")
    ccl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in cc)
    b.page(f"""{sec(3, "Grammatica: nel, sul, dalla", "10 min")}
{sub("A", "Studia le frasi dei dialoghi.", "2 min")}
<div class="box" style="margin-top:1mm;font-size:9pt;line-height:1.6">1. Siediti vicino <b>alla</b> finestra. · E quella torta <b>sul</b> tavolo?<br>
2. Lo spumante è <b>nel</b> frigorifero. · È la ricetta <b>della</b> nonna.<br>
3. <b>Alla</b> salute <b>di</b> Franco! · La metto <b>sul</b> comodino, accanto <b>al</b> letto.<br>
4. <b>Non solo</b> una festa, <b>ma anche</b> lo spumante!</div>
{sub("B", "Scegli l'opzione corretta per completare le regole.", "5 min")}
<ol style="line-height:1.55">{rl}</ol>
{sub("C", "Scegli l'opzione corretta.", "3 min")}
<ol style="line-height:1.6">{ccl}</ol>
<div class="box sand"><h4>REGOLA</h4><b>di, a, da, in, su</b> + articolo = una parola sola: <i>del, al, dal, nel, sul</i>. <b>Non solo</b> A, <b>ma anche</b> B. Tutto: pagina 4.</div>""",
    22, """<ol><li>A: chiedere di scomporre ogni preposizione (<i>sul = su + il</i>).</li></ol>""")

    grammar_ref_it.preposizioni_auguri(b)

    q = [(["sul", "sulla"], 0), (["nel", "del"], 0), (["della", "dalla"], 1), (["sugli", "sulle"], 1), (["al", "all'"], 1), (["nei", "dei"], 1)]
    ql = [f'<li value="{i+1}">{ch(o, o[a])}</li>' for i, (o, a) in enumerate(q)]
    b.page(f"""{sub("D", "Errori comuni dei brasiliani", "2 min")}
<div class="box sand"><h4>ATTENZIONE: ERRORI COMUNI</h4>
<table style="margin:0"><tr><th>Non dire</th><th>Di'</th><th>Perché?</th></tr>
<tr><td>La torta è no tavolo.</td><td><b>…sul tavolo.</b></td><td><i>no</i> = não.</td></tr>
<tr><td>Vado in il centro.</td><td><b>Vado in centro.</b></td><td>Espressione fissa.</td></tr>
<tr><td>Nel frigorifero di il bar.</td><td><b>…del bar.</b></td><td><i>di + il</i>.</td></tr>
<tr><td>Parabéns! Tanti parabeni!</td><td><b>Tanti auguri!</b></td><td>Falso amico.</td></tr>
<tr><td>Non solo bello, ma pure anche…</td><td><b>…ma anche utile.</b></td><td>Basta <i>anche</i>.</td></tr></table></div>
<div style="height:1mm"></div>
{sec(4, "Laboratorio di pronuncia", "4 min")}
{audiocard(["42.2", "42.3"])}
{sub("A", "Ascolta e ripeti. Fa' sentire le doppie: del-la, nel-la, sul-la.", "2 min", "42.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S402)}</div>
{sub("B", "Quale preposizione senti? Ascolta e scegli.", "2 min", "42.3")}
{twocol(ql, 4)}""",
    28, """<ol><li>4A: allungare la <i>l</i>: <i>alla ≠ ala</i>.</li>
<li>4B: 1 sul · 2 nel · 3 dalla · 4 sulle · 5 all' · 6 dei.</li></ol>""")

    cz = [("Il libro è", "dello", "(di + lo) studente."), ("Andiamo", "al", "(a + il) ristorante."), ("Torno", "dal", "(da + il) dentista."),
          ("Le chiavi sono", "nella", "(in + la) borsa."), ("La foto è", "sull'", "(su + l') armadio."), ("Scrivo un biglietto", "agli", "(a + gli) amici.")]
    czl = "".join(f"<li>{a} {A(x, 'min-width:18mm')} {z}</li>" for a, x, z in cz)
    tm = [("La festa è bella. È divertente.", "La festa è non solo bella, ma anche divertente."),
          ("Franco riceve un libro. Riceve una cravatta.", "Franco riceve non solo un libro, ma anche una cravatta."),
          ("Júlia cucina. Fa foto.", "Júlia non solo cucina, ma fa anche foto."),
          ("Invito i colleghi. Invito i vicini.", "Invito non solo i colleghi, ma anche i vicini.")]
    tml = "".join(f"<li>{a} → {A(r, 'min-width:90mm')}</li>" for a, r in tm)
    wb = [("regalare", "il regalo"), ("brindare", "il brindisi"), ("festeggiare", "la festa"), ("augurare", "l'augurio")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:30mm")}</li>' for i, (v, n) in enumerate(wb)]
    b.page(f"""{sec(5, "Pratica", "9 min")}
{sub("A", "Completa con la preposizione articolata.", "3 min")}
<ol style="line-height:1.6">{czl}</ol>
{sub("B", "Unisci con non solo… ma anche.", "4 min")}
<ol style="line-height:1.6">{tml}</ol>
{sub("C", "Costruisci le parole. Dal verbo al nome.", "2 min")}
{twocol(wbl, 3)}""",
    22, """<ol><li>B: accettare ordini diversi se <i>non solo</i> sta prima della prima informazione.</li></ol>""")

    b.page(f"""{sec(6, "Parlare", "12 min")}
{sub("A", "Il regalo giusto. Scegli un regalo per ogni persona e spiega perché con non solo… ma anche.", "5 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>LE PERSONE</h4>una nonna di 82 anni · un collega che va sempre in bicicletta · un'amica che studia a Venezia · il vicino che ti ha aiutato con il trasloco</div>
{sub("B", "La festa. L'insegnante compie gli anni: fai gli auguri, brinda e dai il tuo regalo. Poi cambiate ruolo.", "7 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>TI SERVONO</h4>Tanti auguri! · Buon compleanno! · Cento di questi giorni! · Alla salute! · Questo è da parte mia. · Che bello! Non dovevi! · Grazie di cuore!</div>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<ol><li>A: chiedere: <i>Dove lo metti? A chi lo dai?</i> per far usare le preposizioni.</li></ol>""")

    pc = [("A2 · 41", "So raccontare una mattina di corsa."), ("A2 · 42", "So usare le preposizioni articolate."), ("A2 · 42", "So collegare due idee con non solo… ma anche."),
          ("A2 · 42", "So fare gli auguri e brindare."), ("A2 · 42", "So dare e ricevere un regalo.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("I fiori sono in il vaso.", "…nel vaso."), ("Questo è il regalo della mia sorella.", "…di mia sorella."), ("Vado al cinema.", "✓"),
          ("Il gatto dorme su il letto.", "…sul letto."), ("Studio non solo l'italiano, ma anche il francese.", "✓"), ("Parabéns, Franco!", "Auguri…")]
    hwl = "".join(f"<li>{a} {A(c, 'min-width:42mm')}</li>" for a, c in hw)
    b.page(f"""{sec(7, "Conclusione e compiti", "2 min")}
{sub("A", "Autovalutazione", "1 min")}
<table class="ck"><tr><th style="width:20mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{pcr}</table>
{sub("B", "Compiti", "1 min")}
<p><b>1. Correggi gli errori. Due frasi sono corrette.</b></p>
<ol style="line-height:1.6">{hwl}</ol>
<p style="margin-top:2mm"><b>2. Un biglietto d'auguri (50–75 parole).</b> Scrivi un biglietto a una persona che compie gli anni: fai gli auguri, ricorda un momento insieme e presenta il tuo regalo.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Prossima lezione: Ripasso 5 (unità 37–42).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("42.1", "I due dialoghi (lento e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("42.2", "Ascolta e ripeti")}
<p>{" · ".join(S402)}</p>
{sub("42.3", "Quale preposizione?")}
<p>{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S403))}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 42 - Tanti auguri")
