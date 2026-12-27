# Speak! Ponte A2 - Unità 39 "Non toccare!" (tutto in italiano) - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from engine_it import *
import speak_engine as _se
import grammar_ref_it
_se.SERIES = "Ponte"
setup(band="A2 · UNITÀ 39", audio_json=os.path.join(HERE, "audio_it-a2-unita-39.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [('A', "il forno", 'forno'), ('B', 'la pentola', 'pentola'), ('C', 'il coltello', 'coltello'), ('D', 'il tagliere', 'tagliere'),
          ('E', 'il mestolo', 'mestolo'), ('F', 'il grembiule', 'grembiule'), ('G', "la tovaglia", 'tovaglia'), ('H', "la candela", 'candela')]
# word bank: alphabetical, ignoring the article (warm-up rule 2026-11-23)
BANK = ['la candela', 'il coltello', 'il forno', 'il grembiule', 'il mestolo', 'la pentola', 'il tagliere', 'la tovaglia']

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-unita-39"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["39.1 Dialoghi"].split("\n")]
SCRIPT = [("Narratore" if n == "Narrator" else n, t.replace("...", "…")) for n, t in SCRIPT]
S392 = [x.split(": ", 1)[1] for x in _r["39.2 Ripeti"].split("\n")]
S393 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["39.3 A chi"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "LIVELLO A2 · UNITÀ 39", "Non toccare!", "In cucina a Natale · <b>non toccare · non aprirlo · non dategli niente</b>",
                       [("SAI FARE", "vietare qualcosa, avvertire di un pericolo, dare consigli in cucina, rassicurare"),
                        ("LINGUA", "Non toccare! · Non lo mangiare. · Non aprite il forno! · Non si preoccupi."),
                        ("PRONUNCIA", "l'intonazione: ordine o consiglio?")])
    b.page(f"""{sec(1, "Riscaldamento: in cucina", "8 min")}
{sub("A", "Guarda, ascolta e ripeti. Poi scrivi la parola sotto la foto.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Parla con l'insegnante.", "4 min")}
<ol><li>Ti piace cucinare? Chi cucina a casa tua nei giorni di festa?</li><li>Da bambino, che cosa non potevi toccare in cucina?</li><li>Hai un animale? Può entrare in cucina?</li></ol>""",
    28, """<ol><li>A: <i>il forno</i> = o forno; <i>la pentola</i> = a panela; <i>il coltello</i> (≠ <i>il cucchiaio</i>); <i>il grembiule</i> = o avental.</li>
<li>B: domanda 2: lasciare usare l'imperfetto.</li></ol>""", cover=cover)

    b.extra("Panoramica della lezione · 55 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Obiettivo</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento</td><td>8 min</td><td>8 foto: in cucina</td><td>1</td></tr>
<tr><td>2 Ascolto</td><td>10 min</td><td>I preparativi · il pranzo di Natale</td><td>2</td></tr>
<tr><td>3 Grammatica</td><td>10 min</td><td>L'imperativo negativo</td><td>3</td></tr>
<tr><td>+ Riferimento grammaticale</td><td>–</td><td>Forme, pronomi, verbi da ricordare</td><td>4</td></tr>
<tr><td>4 Laboratorio di pronuncia</td><td>4 min</td><td>Il tono dell'ordine · a chi parla?</td><td>5</td></tr>
<tr><td>5 Pratica</td><td>9 min</td><td>Cartelli e divieti · i pronomi · dal verbo all'oggetto</td><td>6</td></tr>
<tr><td>6 Parlare</td><td>12 min</td><td>Lo chef severo · le regole di casa</td><td>7</td></tr>
<tr><td>7 Conclusione</td><td>2 min</td><td>Autovalutazione e compiti</td><td>8</td></tr></table>
<div class="box sand"><h4>LA STORIA CONTINUA</h4>Venerdì 25 dicembre 2026, mattina. La signora Rossi prepara il pranzo di Natale con Júlia e Bruno: tortellini, arrosto, panettone. Júlia si scotta un dito. Alle dodici e mezza arriva Franco con il cane Briciola, che finisce sotto il tavolo. Júlia ha un regalo per la signora Rossi nella borsa.</div>
<div class="box"><h4>IL PROBLEMA PER I BRASILIANI</h4><i>Não toca!</i> diventa <b>Non toccare!</b> (con il <i>tu</i> negativo si usa l'infinito). Con il <i>voi</i>: <b>Non toccate!</b> Con il <i>Lei</i>: <b>Non tocchi!</b> Il pronome può stare prima o dopo: <i>Non lo toccare = Non toccarlo</i>.</div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>Il pranzo di Natale è lungo: antipasto, primo, secondo, contorno e dolce. Sulla scottatura, in Italia come ovunque: acqua fredda, niente burro.</div>
<div class="box"><h4>AUDIO</h4>Traccia 39.1 I due dialoghi (lento e naturale) · Traccia 39.2 Ascolta e ripeti · Traccia 39.3 A chi parla?</div>""")

    p1 = [("Bruno non deve toccare", "i tortellini"), ("Júlia non deve aprire", "il forno"), ("Il coltello è", "troppo grande"),
          ("La pentola è", "calda"), ("Sul dito non si mette", "il burro")]
    p1l = "".join(f"<tr><td>{a}</td><td>{A(x, 'min-width:44mm')}</td></tr>" for a, x in p1)
    vf = [("Franco arriva con il cane.", "V"), ("Briciola resta fuori dalla cucina.", "F"), ("Il cane ha lo stomaco delicato.", "V"),
          ("Hanno dimenticato il panettone.", "F"), ("Nella borsa di Júlia c'è un regalo.", "V")]
    vfr = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:16mm;text-align:center'>{ch(['V', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(vf))
    b.page(f"""{sec(2, "Ascolto: il pranzo di Natale", "10 min")}
{audiocard(["39.1 · SLOW", "39.1 · NATURAL"])}
{sub("A", "Prima parte. In cucina. Completa.", "4 min", "39.1 · SLOW")}
<table style="margin:0;width:94%">{p1l}</table>
{sub("B", "Seconda parte. Arriva Franco. Vero (V) o falso (F)?", "4 min", "39.1 · NATURAL")}
<table style="margin:0">{vfr}</table>
{sub("C", "La signora Rossi è severa? Perché?", "2 min")}
<div class="wline">{R("Risposta libera: Sì, un po': vieta molte cose, ma è gentile.")}</div>""",
    22, """<ol><li>A: prima versione <b>lenta</b>. Chiedere: che cosa deve fare Bruno? (lavare l'insalata).</li>
<li>B: frase 2: è già sotto il tavolo; frase 4: il panettone è qui.</li></ol>""")

    rules = [("<i>Non tocc<b>are</b>!</i>: parliamo a", ["una persona (tu)", "più persone (voi)"], "una persona (tu)"),
             ("<i>Non parl<b>ate</b> di lavoro!</i>: parliamo a", ["una persona (tu)", "più persone (voi)"], "più persone (voi)"),
             ("<i>Non guard<b>i</b></i>: è", ["tu", "Lei"], "Lei"),
             ("<i>Non aprirlo = Non lo aprire</i>: il significato è", ["uguale", "diverso"], "uguale"),
             ("Con il <i>Lei</i>, il pronome va", ["prima del verbo", "dopo il verbo"], "prima del verbo")]
    rl = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rules)
    cc = [("Bruno, non", ["mangia", "mangiare"], "mangiare", "il panettone!"), ("Ragazzi, non", ["correre", "correte"], "correte", "in cucina!"),
          ("Signora, non", ["si preoccupi", "ti preoccupare"], "si preoccupi", "."), ("Júlia, non", ["ti brucia", "bruciarti"], "bruciarti", "!")]
    ccl = "".join(f"<li>{a} {ch(o, r)}{'' if z in '.!' else ' '}{z}</li>" for a, o, r, z in cc)
    b.page(f"""{sec(3, "Grammatica: non toccare!", "10 min")}
{sub("A", "Studia le frasi dei dialoghi.", "2 min")}
<div class="box" style="margin-top:1mm;font-size:9pt;line-height:1.6">1. <b>A una persona (tu):</b> Non <b>toccare</b>! · Non <b>usare</b> quel coltello. · Non <b>essere</b> bugiardo!<br>
2. <b>A più persone (voi):</b> Non <b>date</b>gli niente! · Non <b>parlate</b> di lavoro!<br>
3. <b>Con il Lei:</b> Non <b>si preoccupi</b>. · Non <b>guardi</b> nella mia borsa.<br>
4. <b>Con i pronomi:</b> Non <b>lo</b> mangiare. · Non aprir<b>lo</b> adesso. · Non <b>ti</b> tagliare!</div>
{sub("B", "Scegli l'opzione corretta per completare le regole.", "5 min")}
<ol style="line-height:1.6">{rl}</ol>
{sub("C", "Scegli l'opzione corretta.", "3 min")}
<ol style="line-height:1.6">{ccl}</ol>
<div class="box sand"><h4>REGOLA</h4><b>tu:</b> non + infinito (<i>non toccare</i>). <b>voi:</b> non + forma voi (<i>non toccate</i>). <b>Lei:</b> non + forma Lei (<i>non tocchi</i>). Con <i>tu, noi, voi</i> il pronome va prima o dopo. Tutto: pagina 4.</div>""",
    22, """<ol><li>A: confrontare con l'affermativo dell'unità 04: <i>tocca! → non toccare!</i></li>
<li>C: frase 4: anche <i>non ti bruciare</i> è corretto.</li></ol>""")

    grammar_ref_it.imperativo_negativo(b)

    ql = [f'<li value="{i+1}">{ch(["tu", "voi", "Lei"], a)}</li>' for i, a in enumerate(["voi", "tu", "Lei", "voi", "tu", "Lei"])]
    b.page(f"""{sub("D", "Errori comuni dei brasiliani", "2 min")}
<div class="box sand"><h4>ATTENZIONE: ERRORI COMUNI</h4>
<table style="margin:0"><tr><th>Non dire</th><th>Di'</th><th>Perché?</th></tr>
<tr><td>Non tocca!</td><td><b>Non toccare!</b></td><td><i>tu</i> negativo: infinito.</td></tr>
<tr><td>Ragazzi, non correre!</td><td><b>Non correte!</b></td><td>Più persone: <i>voi</i>.</td></tr>
<tr><td>Non preoccupa, signora.</td><td><b>Non si preoccupi.</b></td><td>Lei.</td></tr>
<tr><td>Non bruciare te!</td><td><b>Non bruciarti!</b></td><td>Riflessivo.</td></tr>
<tr><td>Non sia timido, Bruno!</td><td><b>Non essere timido!</b></td><td><i>tu</i>: infinito.</td></tr></table></div>
<div style="height:1mm"></div>
{sec(4, "Laboratorio di pronuncia", "4 min")}
{audiocard(["39.2", "39.3"])}
{sub("A", "Ascolta e ripeti. Prima con tono forte (ordine), poi con tono dolce (consiglio).", "2 min", "39.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S392)}</div>
{sub("B", "A chi parla? Ascolta e scegli: tu, voi o Lei.", "2 min", "39.3")}
{twocol(ql, 4)}""",
    28, """<ol><li>4A: la voce scende alla fine nell'ordine; nel consiglio è più morbida.</li>
<li>4B: 1 voi · 2 tu · 3 Lei · 4 voi · 5 tu · 6 Lei.</li></ol>""")

    cz = [("(toccare, voi)", "Non toccate", "i regali!"), ("(aprire, tu)", "Non aprire", "la finestra, fa freddo."), ("(avere, tu)", "Non avere", "paura del cane."),
          ("(entrare, Lei)", "Non entri", ", il pavimento è bagnato."), ("(fare, noi)", "Non facciamo", "tardi!")]
    czl = "".join(f"<li>{a} {A(r, 'min-width:28mm')}{'' if z.startswith(',') else ' '}{z}</li>" for a, r, z in cz)
    tm = [("Il coltello? Non", "toccarlo", "! (toccare, tu)"), ("La torta? Non", "la mangiate", "adesso! (mangiare, voi)"), ("Le candele? Non", "accenderle", "! (accendere, tu)"),
          ("Il cane ha fame? Non", "dategli", "il prosciutto! (dare, voi)"), ("È tutto a posto, non", "preoccuparti", "! (preoccuparsi, tu)")]
    tml = "".join(f"<li>{a} {A(r, 'min-width:28mm')}{'' if z.startswith('!') else ' '}{z}</li>" for a, r, z in tm)
    wb = [("tagliare", "il tagliere"), ("grattugiare", "la grattugia"), ("frullare", "il frullatore"), ("scolare", "lo scolapasta")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:28mm")}</li>' for i, (v, n) in enumerate(wb)]
    b.page(f"""{sec(5, "Pratica", "9 min")}
{sub("A", "Completa con l'imperativo negativo.", "3 min")}
<ol style="line-height:1.7">{czl}</ol>
{sub("B", "Completa con il verbo e il pronome.", "4 min")}
<ol style="line-height:1.7">{tml}</ol>
{sub("C", "Costruisci le parole. Dal verbo all'oggetto.", "2 min")}
{twocol(wbl, 3)}""",
    22, """<ol><li>B: accettare tutte e due le posizioni: <i>non lo toccare / non toccarlo</i>; <i>non mangiatela</i>; <i>non le accendere</i>; <i>non gli date</i>.</li></ol>""")

    b.page(f"""{sec(6, "Parlare", "12 min")}
{sub("A", "Lo chef severo. L'insegnante cucina e fa di tutto: apre il forno, corre, assaggia... Tu sei lo chef: vieta con il tu. Poi cambiate ruolo e usate il Lei.", "6 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>PAROLE UTILI</h4>Attento / Attenta! · Stai attento! · Non… · È caldo. · Ti bruci! · Non ti preoccupare. · Faccio io. · Scusa, chef!</div>
{sub("B", "Le regole di casa. Parla con l'insegnante.", "6 min")}
<ol style="line-height:1.55"><li>Un amico resta a casa tua per un fine settimana. Digli tre cose da non fare.</li><li>Vengono due bambini a pranzo. Che cosa dici a tutti e due?</li><li>Un collega va per la prima volta in Brasile. Che consigli gli dai?</li><li>E per la prima volta in Italia, in un bar o a tavola?</li></ol>
<div class="wline"></div><div class="wline"></div>""",
    22, """<ol><li>A: mimare le azioni; ripetere finché lo studente usa <i>non + infinito</i>.</li>
<li>B: 4: <i>Non ordinare il cappuccino dopo pranzo!</i></li></ol>""")

    pc = [("A2 · 38", "So usare i possessivi con la famiglia."), ("A2 · 39", "So vietare qualcosa a una persona e a più persone."),
          ("A2 · 39", "So dare un divieto gentile con il Lei."), ("A2 · 39", "So usare i pronomi con l'imperativo negativo."),
          ("A2 · 39", "So avvertire di un pericolo.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Non parla con la bocca piena! (tu)", "Non parlare…"), ("Non toccarlo!", "✓"), ("Bambini, non gridare!", "Non gridate!"),
          ("Non ti preoccupare.", "✓"), ("Signora, non ti alzare.", "…non si alzi."), ("Non bevi troppo caffè!", "Non bere…")]
    hwl = "".join(f"<li>{a} {A(c, 'min-width:38mm')}</li>" for a, c in hw)
    b.page(f"""{sec(7, "Conclusione e compiti", "2 min")}
{sub("A", "Autovalutazione", "1 min")}
<table class="ck"><tr><th style="width:20mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{pcr}</table>
{sub("B", "Compiti", "1 min")}
<p><b>1. Correggi gli errori. Due frasi sono corrette.</b></p>
<ol style="line-height:1.6">{hwl}</ol>
<p style="margin-top:2mm"><b>2. Un messaggio a Bruno (50–75 parole).</b> Bruno resta solo a casa di Júlia e innaffia le piante. Sei Júlia: scrivi che cosa deve fare e che cosa non deve fare (almeno quattro divieti).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Prossima lezione: unità 40, <i>Piano piano</i> (un giorno di neve; avverbi in -mente e ordine della frase).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("39.1", "I due dialoghi (lento e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("39.2", "Ascolta e ripeti")}
<p>{" · ".join(S392)}</p>
{sub("39.3", "A chi parla?")}
<p>{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S393))}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 39 - Non toccare")
