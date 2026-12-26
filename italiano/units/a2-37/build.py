# Speak! Ponte A2 - Unità 37 "Che cosa porto?" (tutto in italiano) - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from engine_it import *
import speak_engine as _se
import grammar_ref_it
_se.SERIES = "Ponte"
setup(band="A2 · UNITÀ 37", audio_json=os.path.join(HERE, "audio_it-a2-unita-37.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [('A', "i tortellini", 'tortellini'), ('B', 'la bottiglia', 'bottiglia'), ('C', 'la lista della spesa', 'lista'), ('D', 'il panettone', 'panettone'),
          ('E', 'le uova', 'uova'), ('F', 'il brodo', 'brodo'), ('G', 'il barattolo', 'barattolo'), ('H', "il parmigiano", 'parmigiano')]
# word bank: alphabetical, ignoring the article (warm-up rule 2026-11-23)
BANK = ['il barattolo', 'la bottiglia', 'il brodo', 'la lista della spesa', 'il panettone', 'il parmigiano', 'i tortellini', 'le uova']

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-unita-37"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["37.1 Dialoghi"].split("\n")]
SCRIPT = [("Narratore" if n == "Narrator" else n, t.replace("...", "…")) for n, t in SCRIPT]
S372 = [x.split(": ", 1)[1] for x in _r["37.2 Ripeti"].split("\n")]
S373 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["37.3 Quanto"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "LIVELLO A2 · UNITÀ 37", "Che cosa porto?", "La cena di Natale · <b>quanto? · un etto di · ne porto due · ne ho comprati · è troppo</b>",
                       [("SAI FARE", "offrire di portare qualcosa, organizzare una cena, chiedere e dire le quantità, fare la spesa"),
                        ("LINGUA", "Che cosa porto? · Ne porto due pacchi. · Un chilo è troppo. · Ne ho comprati due."),
                        ("PRONUNCIA", "le consonanti doppie: etto, pacco, bottiglia")])
    b.page(f"""{sec(1, "Riscaldamento: la tavola di Natale", "8 min")}
{sub("A", "Guarda, ascolta e ripeti. Poi scrivi la parola sotto la foto.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Parla con l'insegnante.", "4 min")}
<ol><li>Che cosa si mangia a casa tua a Natale?</li><li>Quando vai a cena da amici, che cosa porti?</li><li>Chi fa la spesa a casa tua? Con la lista o senza?</li></ol>""",
    28, """<ol><li>A: <i>il barattolo</i> = o pote, a lata; <i>la bottiglia</i>; <i>il brodo</i> = o caldo (falso amico: in italiano <i>caldo</i> = quente).</li>
<li>B: risposte brevi; segnare le quantità che lo studente già usa.</li></ol>""", cover=cover)

    b.extra("Panoramica della lezione · 55 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Obiettivo</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento</td><td>8 min</td><td>8 foto: la tavola di Natale</td><td>1</td></tr>
<tr><td>2 Ascolto</td><td>10 min</td><td>La cena della vigilia · la spesa al mercato</td><td>2</td></tr>
<tr><td>3 Grammatica</td><td>10 min</td><td>Le quantità e il ne</td><td>3</td></tr>
<tr><td>+ Riferimento grammaticale</td><td>–</td><td>Quantità, ne, accordo al passato</td><td>4</td></tr>
<tr><td>4 Laboratorio di pronuncia</td><td>4 min</td><td>Le consonanti doppie · quanto?</td><td>5</td></tr>
<tr><td>5 Pratica</td><td>9 min</td><td>La lista della spesa · ne · costruisci le parole</td><td>6</td></tr>
<tr><td>6 Parlare</td><td>12 min</td><td>In salumeria · organizziamo una cena</td><td>7</td></tr>
<tr><td>7 Conclusione</td><td>2 min</td><td>Autovalutazione e compiti</td><td>8</td></tr></table>
<div class="box sand"><h4>LA STORIA CONTINUA</h4>Lunedì 21 dicembre 2026. Camila è a Recife; Chiara è dai nonni; Júlia e Bruno restano a Bologna. La signora Rossi prepara la vigilia per quattro: lei, il fratello Franco, Júlia e Bruno (e Briciola). Júlia porta il caffè e venti brigadeiro (ne bastano dodici). Il libro di ricette brasiliane che ha promesso arriva a gennaio. Il giorno dopo, al mercato: otto etti di tortellini, due etti di parmigiano, sei uova; Bruno porta il vino.</div>
<div class="box"><h4>IL PROBLEMA PER I BRASILIANI</h4>Il portoghese risponde <i>Levo dois</i>; l'italiano ha bisogno di <b>ne</b>: <i><b>Ne</b> porto due</i>. Dopo una quantità si usa <b>di</b> senza articolo: <i>un etto <b>di</b> parmigiano</i> (non <i>del parmigiano</i>). <i>Un etto</i> = 100 grammi. <i>L'uovo</i> (maschile) → <i>le uova</i> (femminile).</div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>A Bologna i tortellini in brodo sono il piatto di Natale. Per tradizione la sera del 24 è <i>di magro</i> (senza carne, spesso pesce), ma ogni famiglia fa a modo suo. Al banco si compra <i>a etti</i>.</div>
<div class="box"><h4>AUDIO</h4>Traccia 37.1 I due dialoghi (lento e naturale) · Traccia 37.2 Ascolta e ripeti · Traccia 37.3 Quanto?</div>""")

    p1 = [("Alla vigilia sono in", "quattro"), ("Júlia porta", "due pacchi di caffè"), ("Júlia vuole fare", "venti brigadeiro"),
          ("Per la signora Rossi ne bastano", "dodici"), ("Il libro di ricette arriva", "a gennaio")]
    p1l = "".join(f"<tr><td>{a}</td><td>{A(x, 'min-width:44mm')}</td></tr>" for a, x in p1)
    vf = [("Per quattro persone, il salumiere consiglia un chilo di tortellini.", "F"), ("Júlia compra otto etti di tortellini.", "V"),
          ("Júlia prende due etti di parmigiano.", "V"), ("Júlia compra dodici uova.", "F"), ("Alla fine le bottiglie di vino sono due.", "V")]
    vfr = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:16mm;text-align:center'>{ch(['V', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(vf))
    b.page(f"""{sec(2, "Ascolto: la spesa per la vigilia", "10 min")}
{audiocard(["37.1 · SLOW", "37.1 · NATURAL"])}
{sub("A", "Prima parte. A casa della signora Rossi. Completa.", "4 min", "37.1 · SLOW")}
<table style="margin:0;width:94%">{p1l}</table>
{sub("B", "Seconda parte. Al mercato. Vero (V) o falso (F)?", "4 min", "37.1 · NATURAL")}
<table style="margin:0">{vfr}</table>
{sub("C", "E tu? Che cosa porti a una cena di Natale?", "2 min")}
<div class="wline">{R("Risposta libera: Porto un dolce / una bottiglia di… Ne porto…")}</div>""",
    22, """<ol><li>A: prima versione <b>lenta</b>. Chiedere: chi è Briciola? (il cane di Franco).</li>
<li>B: frase 1: il salumiere dice <b>sei etti</b>; frase 4: <b>sei</b> uova.</li></ol>""")

    rules = [("<i><b>Ne</b> porto due pacchi</i>: <i>ne</i> vuol dire", ["di caffè", "a casa"], "di caffè"),
             ("Con un numero o una quantità, <i>ne</i> è", ["necessario", "facoltativo"], "necessario"),
             ("<i>ne</i> va", ["prima del verbo", "dopo il verbo"], "prima del verbo"),
             ("<i>Un etto <b>di</b> parmigiano</i>: dopo la quantità", ["di senza articolo", "del"], "di senza articolo"),
             ("<i>Ne ho comprat<b>i</b> due</i>: il participio si accorda con", ["la cosa (i barattoli)", "Júlia"], "la cosa (i barattoli)")]
    rl = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rules)
    cc = [("Quante uova vuole?", ["Ne", "Le"], "Ne", "prendo sei."), ("Il vino? ", ["Lo", "Ne"], "Lo", "porto io."),
          ("Il caffè è quasi finito: ", ["ne", "lo"], "ne", "è rimasto pochissimo."), ("Quanti brigadeiro fai? Ne", ["faccio", "faccio di"], "faccio", "venti.")]
    ccl = "".join(f"<li>{a.strip()} {ch(o, r)} {z}</li>" for a, o, r, z in cc)
    b.page(f"""{sec(3, "Grammatica: quanto? Ne prendo due", "10 min")}
{sub("A", "Studia le frasi dei dialoghi.", "2 min")}
<div class="box" style="margin-top:1mm;font-size:9pt;line-height:1.6">1. <b>Quantità + di:</b> due pacchi <b>di</b> caffè · due barattoli <b>di</b> latte · un chilo è <b>troppo</b>.<br>
2. <b>Ne:</b> <b>Ne</b> porto due. · Quanti <b>ne</b> fai? · <b>Ne</b> bastano dodici. · Quante <b>ne</b> volete?<br>
3. <b>Al passato:</b> <b>Ne</b> ho comprat<b>i</b> due barattoli. · <b>Ne</b> hai comprato?</div>
{sub("B", "Scegli l'opzione corretta per completare le regole.", "5 min")}
<ol style="line-height:1.6">{rl}</ol>
{sub("C", "Scegli l'opzione corretta.", "3 min")}
<ol style="line-height:1.6">{ccl}</ol>
<div class="box sand"><h4>REGOLA</h4><b>Quantità + di + nome:</b> <i>un etto di, un chilo di, una bottiglia di</i>. Se non ripeto il nome, uso <b>ne</b> prima del verbo: <i>Ne prendo due.</i> Cosa intera: <b>lo, la, li, le</b> (<i>Il vino lo porto io</i>). Tutto: pagina 4.</div>""",
    22, """<ol><li>A: far dire ogni volta che cosa sostituisce <i>ne</i>.</li>
<li>C: frase 2: <i>lo</i> = tutto il vino della cena.</li></ol>""")

    grammar_ref_it.quantita_ne(b)

    opts3 = ["3 etti · 3 chili", "mezzo chilo · un chilo", "una dozzina · dieci", "2 litri · 2 etti", "un pacco · un pezzo", "un chilo · un chilo e mezzo"]
    ans3 = [0, 0, 0, 0, 0, 1]
    q = [f'<li value="{i+1}">{ch(o.split(" · "), o.split(" · ")[a])}</li>' for i, (o, a) in enumerate(zip(opts3, ans3))]
    b.page(f"""{sub("D", "Errori comuni dei brasiliani", "2 min")}
<div class="box sand"><h4>ATTENZIONE: ERRORI COMUNI</h4>
<table style="margin:0"><tr><th>Non dire</th><th>Di'</th><th>Perché?</th></tr>
<tr><td>Porto due.</td><td><b>Ne porto due.</b></td><td>Numero: serve <i>ne</i>.</td></tr>
<tr><td>Un etto del parmigiano.</td><td><b>Un etto di parmigiano.</b></td><td><i>Di</i> senza articolo.</td></tr>
<tr><td>Quanto uova?</td><td><b>Quante uova?</b></td><td><i>Le uova</i>: femminile.</td></tr>
<tr><td>Ne ho comprato due bottiglie.</td><td><b>Ne ho comprate due bottiglie.</b></td><td>Accordo.</td></tr>
<tr><td>È troppo dolci.</td><td><b>Sono troppi dolci.</b></td><td><i>Troppo</i> si accorda.</td></tr></table></div>
<div style="height:1mm"></div>
{sec(4, "Laboratorio di pronuncia", "4 min")}
{audiocard(["37.2", "37.3"])}
{sub("A", "Ascolta e ripeti. Le consonanti doppie sono più lunghe: et-to, pac-co, bot-ti-glia, ba-rat-to-lo.", "2 min", "37.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S372)}</div>
{sub("B", "Quanto? Ascolta e scegli.", "2 min", "37.3")}
{twocol(q, 4)}""",
    28, """<ol><li>Errori: riga 1: è l'errore principale dell'unità.</li>
<li>4A: <i>pala / palla</i>, <i>caro / carro</i>: battere le mani sulla doppia.</li>
<li>4B: 1 3 etti · 2 mezzo chilo · 3 una dozzina · 4 2 litri · 5 un pacco · 6 un chilo e mezzo.</li></ol>""")

    cz = [("un", "etto", "di parmigiano (100 grammi)"), ("una", "bottiglia", "di vino"), ("un", "barattolo", "di latte condensato"),
          ("un", "pacco", "di caffè"), ("una", "dozzina", "di uova (dodici)")]
    czl = "".join(f"<li>{a} {A(r, 'min-width:28mm')} {z}</li>" for a, r, z in cz)
    tm = [("Quanti caffè prendi? ___ prendo due.", "Ne"), ("Hai il parmigiano? Sì, ___ compro sempre.", "lo"), ("Quante uova ci sono? Ce ___ sono sei.", "ne"),
          ("Le bottiglie? ___ porta Bruno.", "Le"), ("Quanto pane vuole? ___ vorrei mezzo chilo.", "Ne")]
    tml = "".join(f"<li>{s.split('___')[0]}{A(r, 'min-width:12mm')}{s.split('___')[1]}</li>" for s, r in tm)
    wb = [("la salumeria", "il salumiere"), ("il panificio", "il panettiere"), ("la macelleria", "il macellaio"), ("la pescheria", "il pescivendolo")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:28mm")}</li>' for i, (v, n) in enumerate(wb)]
    b.page(f"""{sec(5, "Pratica", "9 min")}
{sub("A", "La lista di Júlia. Completa: etto, bottiglia, pacco, barattolo, dozzina.", "3 min")}
<ol style="line-height:1.7">{czl}</ol>
{sub("B", "Ne, lo o le?", "4 min")}
<ol style="line-height:1.7">{tml}</ol>
{sub("C", "Costruisci le parole. Dal negozio alla persona.", "2 min")}
{twocol(wbl, 3)}""",
    22, """<ol><li>B: frase 2: tutto il parmigiano in generale: <i>lo</i>. Frase 3: <i>ce ne sono</i>.</li>
<li>C: <i>Vado dal salumiere / in salumeria.</i></li></ol>""")

    b.page(f"""{sec(6, "Parlare", "12 min")}
{sub("A", "In salumeria. L'insegnante è il salumiere. Hai una cena per sei persone: compra tortellini, parmigiano, pane, uova e vino. Di' quanto ne vuoi. Poi cambiate ruolo.", "6 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>PAROLE UTILI</h4>Che cosa Le do? · Vorrei… · Mi dia… · Quanto ne vuole? · Ne vorrei due etti. · È troppo, ne prendo meno. · Basta così. · Quant'è?</div>
{sub("B", "Organizziamo una cena. L'insegnante ti invita. Parla.", "6 min")}
<ol style="line-height:1.55"><li>Chiedi: <i>Che cosa porto?</i> Quanti siete?</li><li>Che cosa porti? Quanto ne porti?</li><li>Che cosa prepari tu? Di quali ingredienti hai bisogno, e quanti?</li><li>Nel tuo frigorifero adesso ci sono uova? Quante ce ne sono?</li><li>Quanti caffè bevi al giorno? Ne bevi troppi?</li></ol>
<div class="wline"></div><div class="wline"></div>""",
    22, """<ol><li>A: annotare le volte che manca <i>ne</i> e ripetere la domanda.</li>
<li>B: domanda 5: <i>Ne bevo tre.</i></li></ol>""")

    pc = [("A2 · 36", "So fare un bilancio di quello che ho imparato."), ("A2 · 37", "So chiedere che cosa portare a una cena."),
          ("A2 · 37", "So dire le quantità: un etto di, un pacco di…"), ("A2 · 37", "So usare ne con i numeri e le quantità."),
          ("A2 · 37", "So fare la spesa al banco.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Quanti biglietti hai? Ho due.", "Ne ho due."), ("Ne prendo tre.", "✓"), ("Un chilo delle mele.", "Un chilo di mele."),
          ("Quanto uova compri?", "Quante uova compri?"), ("Il vino lo porto io.", "✓"), ("Ne ho fatto venti.", "Ne ho fatti venti.")]
    hwl = "".join(f"<li>{a} {A(c, 'min-width:38mm')}</li>" for a, c in hw)
    b.page(f"""{sec(7, "Conclusione e compiti", "2 min")}
{sub("A", "Autovalutazione", "1 min")}
<table class="ck"><tr><th style="width:20mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{pcr}</table>
{sub("B", "Compiti", "1 min")}
<p><b>1. Correggi gli errori. Due frasi sono corrette.</b></p>
<ol style="line-height:1.6">{hwl}</ol>
<p style="margin-top:2mm"><b>2. La mia cena di festa (50–75 parole).</b> Scrivi: quante persone ci sono, che cosa preparate, quanto comprate di ogni cosa e che cosa portano gli ospiti. Usa <i>ne</i> almeno tre volte.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Prossima lezione: unità 38, <i>Le mie zie, mia zia</i> (la famiglia in video e i possessivi).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("37.1", "I due dialoghi (lento e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("37.2", "Ascolta e ripeti")}
<p>{" · ".join(S372)}</p>
{sub("37.3", "Quanto?")}
<p>{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S373))}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 37 - Che cosa porto")
