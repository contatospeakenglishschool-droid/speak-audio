# Speak! Ponte A2 - Unità 40 "Piano piano" (tutto in italiano) - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from engine_it import *
import speak_engine as _se
import grammar_ref_it
_se.SERIES = "Ponte"
setup(band="A2 · UNITÀ 40", audio_json=os.path.join(HERE, "audio_it-a2-unita-40.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [('A', "la nevicata", 'nevicata'), ('B', 'il pupazzo di neve', 'pupazzo'), ('C', 'i guanti', 'guanti'), ('D', 'la sciarpa', 'sciarpa'),
          ('E', 'il berretto', 'berretto'), ('F', 'gli stivali', 'stivali'), ('G', "il ghiaccio", 'ghiaccio'), ('H', "il camino", 'camino')]
# word bank: alphabetical, ignoring the article (warm-up rule 2026-11-23)
BANK = ['il berretto', 'il camino', 'il ghiaccio', 'i guanti', 'la nevicata', 'il pupazzo di neve', 'la sciarpa', 'gli stivali']

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-unita-40"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["40.1 Dialoghi"].split("\n")]
SCRIPT = [("Narratore" if n == "Narrator" else n, t.replace("...", "…")) for n, t in SCRIPT]
S402 = [x.split(": ", 1)[1] for x in _r["40.2 Ripeti"].split("\n")]
S403 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["40.3 Come"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "LIVELLO A2 · UNITÀ 40", "Piano piano", "Un giorno di neve · <b>lentamente · facilmente · bene · già, mai</b>",
                       [("SAI FARE", "raccontare come si fa una cosa, descrivere una giornata di neve, dare consigli di prudenza"),
                        ("LINGUA", "Cammina lentamente. · Si scivola facilmente. · Non ho mai visto la neve."),
                        ("PRONUNCIA", "l'accento degli avverbi: lenta-MEN-te")])
    b.page(f"""{sec(1, "Riscaldamento: la neve", "8 min")}
{sub("A", "Guarda, ascolta e ripeti. Poi scrivi la parola sotto la foto.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Parla con l'insegnante.", "4 min")}
<ol><li>Hai mai visto la neve? Dove?</li><li>Che cosa metti quando fa freddo?</li><li>Preferisci una giornata di neve o una di sole? Perché?</li></ol>""",
    28, """<ol><li>A: <i>il berretto</i> = o gorro; <i>il camino</i> = a lareira (non <i>o caminho</i> = il cammino); <i>il ghiaccio</i>.</li>
<li>B: annotare gli avverbi che lo studente usa già.</li></ol>""", cover=cover)

    b.extra("Panoramica della lezione · 55 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Obiettivo</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento</td><td>8 min</td><td>8 foto: la neve</td><td>1</td></tr>
<tr><td>2 Ascolto</td><td>10 min</td><td>Nevica! · verso Piazza Maggiore</td><td>2</td></tr>
<tr><td>3 Grammatica</td><td>10 min</td><td>Gli avverbi in -mente e la posizione</td><td>3</td></tr>
<tr><td>+ Riferimento grammaticale</td><td>–</td><td>Forma, posizione, aggettivo o avverbio</td><td>4</td></tr>
<tr><td>4 Laboratorio di pronuncia</td><td>4 min</td><td>L'accento in -mente · come?</td><td>5</td></tr>
<tr><td>5 Pratica</td><td>9 min</td><td>Formare avverbi · ordine · dal nome al verbo</td><td>6</td></tr>
<tr><td>6 Parlare</td><td>12 min</td><td>Mima e indovina · come lo fai?</td><td>7</td></tr>
<tr><td>7 Conclusione</td><td>2 min</td><td>Autovalutazione e compiti</td><td>8</td></tr></table>
<div class="box sand"><h4>LA STORIA CONTINUA</h4>Venerdì 25 dicembre 2026, pomeriggio. A Bologna comincia a nevicare. La signora Rossi porta la sciarpa che Júlia le ha regalato e presta i suoi guanti a Júlia. Júlia, Bruno, Franco e Briciola vanno verso Piazza Maggiore, piano piano. Fanno un pupazzo di neve; Franco scatta una foto. La sera Camila, a Recife, riceverà da Pietro una foto della piazza sotto la neve (lo racconta nel B1).</div>
<div class="box"><h4>IL PROBLEMA PER I BRASILIANI</h4>Da <i>-le / -re</i> cade la <i>e</i>: <b>facilmente</b>, <b>regolarmente</b>. <i>Bem</i> = <b>bene</b> (avverbio), <i>bom</i> = <b>buono</b> (aggettivo). <i>Nunca vi</i> = <b>Non ho mai visto</b> (doppia negazione).</div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>A Bologna nevica, ma non tutti gli inverni allo stesso modo. I portici proteggono dalla neve: si può attraversare gran parte del centro al coperto.</div>
<div class="box"><h4>AUDIO</h4>Traccia 40.1 I due dialoghi (lento e naturale) · Traccia 40.2 Ascolta e ripeti · Traccia 40.3 Come?</div>""")

    p1 = [("La neve scende", "piano piano"), ("Probabilmente nevica", "tutta la notte"), ("Júlia deve camminare", "lentamente"),
          ("La sciarpa è un regalo di", "Júlia"), ("La signora Rossi le dà anche", "i guanti")]
    p1l = "".join(f"<tr><td>{a}</td><td>{A(x, 'min-width:44mm')}</td></tr>" for a, x in p1)
    vf = [("Júlia ha già visto la neve a Bologna.", "F"), ("La città è tutta bianca.", "V"), ("Oggi ci sono molti autobus.", "F"),
          ("Bruno ha le mani fredde.", "V"), ("Franco resta fino a sera.", "F")]
    vfr = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:16mm;text-align:center'>{ch(['V', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(vf))
    b.page(f"""{sec(2, "Ascolto: nevica!", "10 min")}
{audiocard(["40.1 · SLOW", "40.1 · NATURAL"])}
{sub("A", "Prima parte. Alla finestra. Completa.", "4 min", "40.1 · SLOW")}
<table style="margin:0;width:94%">{p1l}</table>
{sub("B", "Seconda parte. In strada. Vero (V) o falso (F)?", "4 min", "40.1 · NATURAL")}
<table style="margin:0">{vfr}</table>
{sub("C", "E tu, che cosa faresti in una giornata di neve?", "2 min")}
<div class="wline">{R("Risposta libera: Farei un pupazzo di neve / resterei a casa…")}</div>""",
    22, """<ol><li>A: prima versione <b>lenta</b>. Chiedere: di chi sono i guanti? (della signora Rossi).</li>
<li>B: frase 1: non l'ha <b>mai</b> vista a Bologna; frase 5: torna a casa.</li></ol>""")

    rules = [("<i>lento → lent<b>a</b>mente</i>: si parte dall'aggettivo", ["femminile", "maschile"], "femminile"),
             ("<i>facile → facil<b>mente</b></i>: la <i>e</i>", ["cade", "resta"], "cade"),
             ("Con un verbo, l'avverbio va di solito", ["dopo", "prima"], "dopo"),
             ("<i>Ho <b>già</b> le mani gelate · Non ho <b>mai</b> visto</i>: <i>già, mai</i> vanno", ["subito dopo il primo verbo", "alla fine"], "subito dopo il primo verbo"),
             ("L'avverbio cambia con il genere e il numero?", ["No", "Sì"], "No")]
    rl = "".join(f"<li>{s}{'' if s.endswith('?') else ''} {ch(o, a)}{'.' if not s.endswith('?') else ''}</li>" for s, o, a in rules)
    cc = [("Cammina", ["lentamente", "lenta"], "lentamente", "."), ("Parli italiano molto", ["buono", "bene"], "bene", "."),
          ("La neve è", ["bella", "bellamente"], "bella", "."), ("Si scivola", ["facilemente", "facilmente"], "facilmente", ".")]
    ccl = "".join(f"<li>{a} {ch(o, r)}{z}</li>" for a, o, r, z in cc)
    b.page(f"""{sec(3, "Grammatica: piano, lentamente", "10 min")}
{sub("A", "Studia le frasi dei dialoghi.", "2 min")}
<div class="box" style="margin-top:1mm;font-size:9pt;line-height:1.6">1. <b>Come?</b> Cammina <b>lentamente</b>. · Si scivola <b>facilmente</b>. · Briciola corre <b>felicemente</b>.<br>
2. <b>Senza -mente:</b> Scende <b>piano piano</b>. · Copritevi <b>bene</b>!<br>
3. <b>Quando e quanto:</b> Ho <b>già</b> le mani gelate. · Non ho <b>mai</b> visto la neve. · È <b>molto</b> calda.<br>
4. <b>Su tutta la frase:</b> <b>Probabilmente</b> nevica tutta la notte. · <b>Finalmente</b>!</div>
{sub("B", "Scegli l'opzione corretta per completare le regole.", "5 min")}
<ol style="line-height:1.6">{rl}</ol>
{sub("C", "Scegli l'opzione corretta.", "3 min")}
<ol style="line-height:1.6">{ccl}</ol>
<div class="box sand"><h4>REGOLA</h4>Aggettivo al femminile + <b>-mente</b>: <i>lenta → lentamente</i>. <i>-le, -re</i>: <i>facilmente</i>. Di solito <b>dopo il verbo</b>, <b>prima dell'aggettivo</b>. Tutto: pagina 4.</div>""",
    22, """<ol><li>A: chiedere da quale aggettivo viene ogni avverbio.</li>
<li>C: frase 3: descrive la neve: serve l'aggettivo.</li></ol>""")

    grammar_ref_it.avverbi_mente(b)

    q = [(["regolarmente", "raramente"], 0), (["lentamente", "chiaramente"], 0), (["lentamente", "velocemente"], 1),
         (["prudentemente", "pazientemente"], 0), (["perfettamente", "probabilmente"], 0), (["tranquillamente", "pazientemente"], 1)]
    ql = [f'<li value="{i+1}">{ch(o, o[a])}</li>' for i, (o, a) in enumerate(q)]
    b.page(f"""{sub("D", "Errori comuni dei brasiliani", "2 min")}
<div class="box sand"><h4>ATTENZIONE: ERRORI COMUNI</h4>
<table style="margin:0"><tr><th>Non dire</th><th>Di'</th><th>Perché?</th></tr>
<tr><td>Si scivola facilemente.</td><td><b>…facilmente.</b></td><td>Cade la <i>e</i>.</td></tr>
<tr><td>Parla molto buono.</td><td><b>Parla molto bene.</b></td><td>Avverbio.</td></tr>
<tr><td>Ho visto mai la neve.</td><td><b>Non ho mai visto…</b></td><td><i>non … mai</i>.</td></tr>
<tr><td>Le strade sono moltamente bianche.</td><td><b>…molto bianche.</b></td><td><i>molto</i>: invariabile.</td></tr>
<tr><td>Lentamente lentamente.</td><td><b>Piano piano.</b></td><td>Espressione fissa.</td></tr></table></div>
<div style="height:1mm"></div>
{sec(4, "Laboratorio di pronuncia", "4 min")}
{audiocard(["40.2", "40.3"])}
{sub("A", "Ascolta e ripeti. L'accento è su MEN: lenta-MEN-te.", "2 min", "40.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S402)}</div>
{sub("B", "Come? Ascolta e scegli l'avverbio che senti.", "2 min", "40.3")}
{twocol(ql, 4)}""",
    28, """<ol><li>4A: un solo accento forte, su <i>-men-</i>.</li>
<li>4B: 1 regolarmente · 2 lentamente · 3 velocemente · 4 prudentemente · 5 perfettamente · 6 pazientemente.</li></ol>""")

    cz = [("tranquillo →", "tranquillamente"), ("elegante →", "elegantemente"), ("normale →", "normalmente"), ("particolare →", "particolarmente"), ("raro →", "raramente")]
    czl = "".join(f"<li>{a} {A(r, 'min-width:34mm')}</li>" for a, r in cz)
    tm = [("mai / ho / non / nevicare / visto", "Non ho mai visto nevicare."), ("lentamente / in strada / camminiamo", "Camminiamo lentamente in strada."),
          ("già / Bruno / le mani / ha / gelate", "Bruno ha già le mani gelate."), ("è / bella / veramente / la piazza", "La piazza è veramente bella."),
          ("bene / copriti", "Copriti bene!")]
    tml = "".join(f"<li>{a} → {A(r, 'min-width:70mm')}</li>" for a, r in tm)
    wb = [("la neve", "nevicare"), ("la pioggia", "piovere"), ("il gelo", "gelare"), ("il sorriso", "sorridere")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:28mm")}</li>' for i, (v, n) in enumerate(wb)]
    b.page(f"""{sec(5, "Pratica", "9 min")}
{sub("A", "Forma l'avverbio.", "3 min")}
<ol style="line-height:1.7">{czl}</ol>
{sub("B", "Metti le parole in ordine.", "4 min")}
<ol style="line-height:1.7">{tml}</ol>
{sub("C", "Costruisci le parole. Dal nome al verbo.", "2 min")}
{twocol(wbl, 3)}""",
    22, """<ol><li>B: accettare anche <i>In strada camminiamo lentamente.</i></li></ol>""")

    b.page(f"""{sec(6, "Parlare", "12 min")}
{sub("A", "Mima e indovina. Scegli un'azione e un avverbio, e mima. L'insegnante indovina: Stai camminando lentamente! Poi cambiate ruolo.", "6 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>AZIONI E AVVERBI</h4>camminare · mangiare · parlare · scrivere · aprire un regalo &nbsp;|&nbsp; lentamente · velocemente · nervosamente · felicemente · silenziosamente · elegantemente</div>
{sub("B", "Come lo fai? Parla con l'insegnante.", "6 min")}
<ol style="line-height:1.55"><li>Che cosa fai volentieri il fine settimana?</li><li>Che cosa fai raramente? Perché?</li><li>Che cosa non hai mai fatto, ma vorresti fare?</li><li>Dai tre consigli a chi va in montagna d'inverno.</li></ol>
<div class="wline"></div><div class="wline"></div>""",
    22, """<ol><li>A: l'insegnante risponde sempre con la frase intera, per far sentire la posizione.</li></ol>""")

    pc = [("A2 · 39", "So vietare qualcosa."), ("A2 · 40", "So formare gli avverbi in -mente."), ("A2 · 40", "So dire come si fa una cosa."),
          ("A2 · 40", "So mettere già e mai al posto giusto."), ("A2 · 40", "So descrivere una giornata di neve.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Parla italiano molto buono.", "…molto bene."), ("La neve scende lentamente.", "✓"), ("Ho mai mangiato il panettone.", "Non ho mai…"),
          ("Si impara facilemente.", "…facilmente."), ("È veramente freddo oggi.", "✓"), ("Loro camminano lentamenti.", "…lentamente.")]
    hwl = "".join(f"<li>{a} {A(c, 'min-width:38mm')}</li>" for a, c in hw)
    b.page(f"""{sec(7, "Conclusione e compiti", "2 min")}
{sub("A", "Autovalutazione", "1 min")}
<table class="ck"><tr><th style="width:20mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{pcr}</table>
{sub("B", "Compiti", "1 min")}
<p><b>1. Correggi gli errori. Due frasi sono corrette.</b></p>
<ol style="line-height:1.6">{hwl}</ol>
<p style="margin-top:2mm"><b>2. Una giornata speciale (50–75 parole).</b> Racconta una giornata con un tempo particolare (pioggia forte, molto caldo, neve). Che cosa hai fatto e come? Usa almeno quattro avverbi.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Prossima lezione: unità 41, <i>Mi sono dovuta alzare</i> (riflessivi con i modali al passato).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("40.1", "I due dialoghi (lento e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("40.2", "Ascolta e ripeti")}
<p>{" · ".join(S402)}</p>
{sub("40.3", "Come?")}
<p>{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S403))}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 40 - Piano piano")
