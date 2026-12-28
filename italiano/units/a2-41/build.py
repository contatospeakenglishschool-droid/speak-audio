# Speak! Ponte A2 - Unità 41 "Mi sono dovuta alzare" (tutto in italiano) - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from engine_it import *
import speak_engine as _se
import grammar_ref_it
_se.SERIES = "Ponte"
setup(band="A2 · UNITÀ 41", audio_json=os.path.join(HERE, "audio_it-a2-unita-41.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [('A', 'la torta', 'torta'), ('B', 'la sveglia', 'sveglia'), ('C', 'lo specchio', 'specchio'), ('D', "l'asciugamano", 'asciugamano'),
          ('E', 'la camicia', 'camicia'), ('F', 'lo spazzolino', 'spazzolino'), ('G', 'la doccia', 'doccia'), ('H', 'le chiavi', 'chiavi')]
# word bank: alphabetical, ignoring the article
BANK = ["l'asciugamano", 'la camicia', 'le chiavi', 'la doccia', 'lo spazzolino', 'lo specchio', 'la sveglia', 'la torta']

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-unita-41"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["41.1 Dialoghi"].split("\n")]
SCRIPT = [("Narratore" if n == "Narrator" else n, t.replace("...", "…")) for n, t in SCRIPT]
S402 = [x.split(": ", 1)[1] for x in _r["41.2 Ripeti"].split("\n")]
S403 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["41.3 Quale ausiliare"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "LIVELLO A2 · UNITÀ 41", "Mi sono dovuta alzare", "Una mattina di corsa · <b>mi sono dovuta alzare · ho dovuto alzarmi · è cominciata</b>",
                       [("SAI FARE", "raccontare una mattina di corsa, dire che cosa hai dovuto o potuto fare, giustificare un ritardo"),
                        ("LINGUA", "Mi sono dovuta alzare presto. · Ho cominciato a cucinare. · La festa è cominciata."),
                        ("PRONUNCIA", "i suoni <i>gli</i> (sveglia) e <i>sci</i> (asciugamano)")])
    b.page(f"""{sec(1, "Riscaldamento: la mattina", "8 min")}
{sub("A", "Guarda, ascolta e ripeti. Poi scrivi la parola sotto la foto.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Parla con l'insegnante.", "4 min")}
<ol><li>A che ora ti svegli di solito?</li><li>Che cosa fai prima di uscire di casa?</li><li>La mattina sei calmo/a o sempre di corsa?</li></ol>""",
    28, \"\"\"<ol><li>A: <i>la sveglia</i> = o despertador; <i>lo spazzolino</i> = a escova de dentes; <i>le chiavi</i> = as chaves; <i>la camicia</i> = a camisa.</li>
<li>B: annotare i verbi riflessivi che lo studente usa già.</li></ol>\"\"\", cover=cover)

    b.extra("Panoramica della lezione · 55 min", \"\"\"
<table><tr><th>Fase</th><th>Tempo</th><th>Obiettivo</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento</td><td>8 min</td><td>8 foto: la mattina</td><td>1</td></tr>
<tr><td>2 Ascolto</td><td>10 min</td><td>La torta per Franco · È tardi!</td><td>2</td></tr>
<tr><td>3 Grammatica</td><td>10 min</td><td>Riflessivi + modali al passato · cominciare, finire</td><td>3</td></tr>
<tr><td>+ Riferimento grammaticale</td><td>–</td><td>Due forme, l'accordo, essere o avere</td><td>4</td></tr>
<tr><td>4 Laboratorio di pronuncia</td><td>4 min</td><td>gli, sci · quale ausiliare?</td><td>5</td></tr>
<tr><td>5 Pratica</td><td>9 min</td><td>Trasformare · essere o avere · dal verbo al nome</td><td>6</td></tr>
<tr><td>6 Parlare</td><td>12 min</td><td>Sei in ritardo! · la tua settimana</td><td>7</td></tr>
<tr><td>7 Conclusione</td><td>2 min</td><td>Autovalutazione e compiti</td><td>8</td></tr></table>
<div class="box sand"><h4>LA STORIA CONTINUA</h4>Domenica 27 dicembre 2026. È il compleanno di Franco, il fratello della signora Rossi, che prepara una festa a sorpresa. Júlia si alza alle sette per fare una torta di carote con il cioccolato (un dolce brasiliano); Bruno compra le candeline. Franco arriva alle dodici e mezza. Gli auguri e i regali sono nell'unità 42.</div>
<div class="box"><h4>IL PROBLEMA PER I BRASILIANI</h4>Il portoghese usa <i>ter</i> con tutti: <i>tive que levantar</i>. In italiano: <b>mi sono dovuto alzare</b> (essere) o <b>ho dovuto alzarmi</b> (avere), mai <i>ho dovuto mi alzare</i>. <i>A aula começou</i> = <b>La lezione è cominciata</b>.</div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>Alla festa di compleanno si cantano gli auguri (<i>Tanti auguri a te</i>) davanti alla torta con le candeline. Spesso è il festeggiato che offre.</div>
<div class="box"><h4>AUDIO</h4>Traccia 41.1 I due dialoghi (lento e naturale) · Traccia 41.2 Ascolta e ripeti · Traccia 41.3 Quale ausiliare?</div>\"\"\")

    p1 = [("Júlia si è dovuta alzare alle", "sette"), ("Vuole fare una torta di", "carote"), ("Bruno è andato a comprare le", "candeline"),
          ("Franco arriva alle", "dodici e mezza"), ("La festa comincia", "all'una")]
    p1l = "".join(f"<tr><td>{a}</td><td>{A(x, 'min-width:44mm')}</td></tr>" for a, x in p1)
    vf = [("Júlia si è già fatta la doccia.", "F"), ("Júlia ha dovuto pulire la cucina.", "V"), ("Bruno si è già vestito.", "V"),
          ("L'asciugamano è in camera.", "F"), ("Bruno sa quante candeline servono.", "F")]
    vfr = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:16mm;text-align:center'>{ch(['V', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(vf))
    b.page(f\"\"\"{sec(2, "Ascolto: una torta per Franco", "10 min")}
{audiocard(["41.1 · SLOW", "41.1 · NATURAL"])}
{sub("A", "Prima parte. Alla porta. Completa.", "4 min", "41.1 · SLOW")}
<table style="margin:0;width:94%">{p1l}</table>
{sub("B", "Seconda parte. Mezzogiorno. Vero (V) o falso (F)?", "4 min", "41.1 · NATURAL")}
<table style="margin:0">{vfr}</table>
{sub("C", "Secondo te, Júlia è pronta in cinque minuti? Perché?", "2 min")}
<div class="wline">{R("Risposta libera: Secondo me no, perché deve fare la doccia, vestirsi e pettinarsi.")}</div>\"\"\",
    22, \"\"\"<ol><li>A: prima versione <b>lenta</b>. Chiedere: perché Franco non sa niente? (è una sorpresa).</li>
<li>B: frase 5: Bruno non ha voluto chiedere quanti anni ha Franco.</li></ol>\"\"\")

    rules = [("<i><b>Mi</b> sono dovuta alzare</i>: con il pronome prima, l'ausiliare è", ["essere", "avere"], "essere"),
             ("<i>Ho dovuto alzar<b>mi</b></i>: con il pronome dopo l'infinito, l'ausiliare è", ["essere", "avere"], "avere"),
             ("Con <i>essere</i> il participio", ["si accorda con il soggetto", "non cambia"], "si accorda con il soggetto"),
             ("<i>Ho cominciato <b>a</b> cucinare · Ho finito <b>la torta</b></i>: qualcuno fa l'azione →", ["essere", "avere"], "avere"),
             ("<i>La festa <b>è</b> cominciata</i>: non c'è un oggetto →", ["essere", "avere"], "essere")]
    rl = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rules)
    cc = [("Júlia: «Mi sono", ["dovuta", "dovuto"], "dovuta", "alzare»."), ("Júlia: «Ho", ["dovuto", "dovuta"], "dovuto", "alzarmi»."),
          ("Il film", ["è", "ha"], "è", "finito alle undici."), ("", ["Ho", "Sono"], "Ho", "finito di mangiare.")]
    ccl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in cc)
    b.page(f\"\"\"{sec(3, "Grammatica: mi sono dovuta alzare", "10 min")}
{sub("A", "Studia le frasi dei dialoghi.", "2 min")}
<div class="box" style="margin-top:1mm;font-size:9pt;line-height:1.6">1. <b>Mi sono dovuta alzare</b> alle sette. · Non <b>mi sono potuta lavare</b>.<br>
2. Bruno <b>ha dovuto alzarsi</b> anche lui.<br>
3. <b>Ho cominciato</b> a cucinare, ma non <b>ho</b> ancora <b>finito</b>.<br>
4. La festa <b>comincia</b> all'una. → La festa <b>è cominciata</b> all'una.</div>
{sub("B", "Scegli l'opzione corretta per completare le regole.", "5 min")}
<ol style="line-height:1.6">{rl}</ol>
{sub("C", "Scegli l'opzione corretta.", "3 min")}
<ol style="line-height:1.6">{ccl}</ol>
<div class="box sand"><h4>REGOLA</h4><b>Mi sono</b> dovuto/a alzare = <b>Ho</b> dovuto alzar<b>mi</b>. · <i>Cominciare, iniziare, finire</i>: <b>avere</b> se qualcuno fa qualcosa; <b>essere</b> se la cosa comincia o finisce. Tutto: pagina 4.</div>\"\"\",
    22, \"\"\"<ol><li>A: frase 2: chiedere l'altra forma (<i>si è dovuto alzare</i>).</li>
<li>C: frase 2: con <i>avere</i> il participio resta <i>dovuto</i>, anche per una donna.</li></ol>\"\"\")

    grammar_ref_it.riflessivi_modali(b)

    q = ["avere", "essere", "avere", "essere", "essere", "avere"]
    ql = [f'<li value="{i+1}">{ch(["essere", "avere"], a)}</li>' for i, a in enumerate(q)]
    b.page(f\"\"\"{sub("D", "Errori comuni dei brasiliani", "2 min")}
<div class="box sand"><h4>ATTENZIONE: ERRORI COMUNI</h4>
<table style="margin:0"><tr><th>Non dire</th><th>Di'</th><th>Perché?</th></tr>
<tr><td>Ho dovuto mi alzare.</td><td><b>Ho dovuto alzarmi.</b></td><td>Il pronome si attacca.</td></tr>
<tr><td>Mi sono dovuto alzarmi.</td><td><b>Mi sono dovuto alzare.</b></td><td>Un pronome solo.</td></tr>
<tr><td>Ho dovuta alzarmi.</td><td><b>Ho dovuto alzarmi.</b></td><td>Con <i>avere</i> non cambia.</td></tr>
<tr><td>Sono cominciato a studiare.</td><td><b>Ho cominciato a…</b></td><td>Faccio un'azione.</td></tr>
<tr><td>La lezione ha cominciato.</td><td><b>…è cominciata.</b></td><td>Non c'è un oggetto.</td></tr></table></div>
<div style="height:1mm"></div>
{sec(4, "Laboratorio di pronuncia", "4 min")}
{audiocard(["41.2", "41.3"])}
{sub("A", "Ascolta e ripeti. Attenzione a gli (sveglia) e sci (asciugamano).", "2 min", "41.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S402)}</div>
{sub("B", "Quale ausiliare senti? Ascolta e scegli.", "2 min", "41.3")}
{twocol(ql, 4)}\"\"\",
    28, \"\"\"<ol><li>4A: <i>gli</i> ≈ <i>lh</i> di <i>filha</i>; <i>sci</i> ≈ <i>x</i> di <i>xícara</i>.</li>
<li>4B: 1 avere · 2 essere · 3 avere · 4 essere · 5 essere · 6 avere.</li></ol>\"\"\")

    tr = [("Mi sono dovuto alzare presto.", "Ho dovuto alzarmi presto."), ("Ho voluto riposarmi.", "Mi sono voluto/a riposare."),
          ("Ci siamo potuti sedere.", "Abbiamo potuto sederci."), ("Hanno dovuto vestirsi in fretta.", "Si sono dovuti vestire in fretta."),
          ("Carla si è voluta truccare.", "Carla ha voluto truccarsi.")]
    trl = "".join(f"<li>{a} → {A(r, 'min-width:68mm')}</li>" for a, r in tr)
    ea = [("La festa", "è", "cominciata all'una."), ("Júlia", "ha", "cominciato a cucinare alle otto."), ("Quando", "è", "finito il concerto?"),
          ("", "Hai", "finito i compiti?"), ("Le vacanze", "sono", "finite.")]
    eal = "".join(f"<li>{a} {A(x, 'min-width:22mm')} {z}</li>" for a, x, z in ea)
    wb = [("svegliarsi", "la sveglia"), ("vestirsi", "il vestito"), ("pettinarsi", "il pettine"), ("preparare", "la preparazione")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:30mm")}</li>' for i, (v, n) in enumerate(wb)]
    b.page(f\"\"\"{sec(5, "Pratica", "9 min")}
{sub("A", "Scrivi la frase nell'altra forma.", "4 min")}
<ol style="line-height:1.7">{trl}</ol>
{sub("B", "Completa con essere o avere.", "3 min")}
<ol style="line-height:1.7">{eal}</ol>
{sub("C", "Costruisci le parole. Dal verbo al nome.", "2 min")}
{twocol(wbl, 3)}\"\"\",
    22, \"\"\"<ol><li>A: frase 2: l'accordo dipende da chi parla. C: accettare anche <i>i preparativi</i>.</li></ol>\"\"\")

    b.page(f\"\"\"{sec(6, "Parlare", "12 min")}
{sub("A", "Sei in ritardo! L'insegnante telefona: Dove sei? Spiega la tua mattina con almeno tre problemi. Poi cambiate ruolo.", "6 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>I PROBLEMI</h4>la sveglia non ha suonato · non c'era acqua calda · le chiavi erano sparite · l'autobus non è passato · dovevi stirare la camicia · il telefono era scarico</div>
<div class="box" style="font-size:9pt"><h4>TI SERVONO</h4>Mi sono dovuto/a… · Non mi sono potuto/a… · Ho dovuto… · Ho cominciato a… · Quando ho finito di…</div>
{sub("B", "Parla con l'insegnante.", "6 min")}
<ol style="line-height:1.55"><li>Che cosa ti sei dovuto/a ricordare questa settimana?</li><li>Che cosa non hai potuto fare ieri? Perché?</li><li>A che ora è cominciata la tua giornata? E a che ora è finita?</li><li>Racconta l'ultima volta che hai preparato una festa.</li></ol>
<div class="wline"></div><div class="wline"></div>\"\"\",
    22, \"\"\"<ol><li>A: l'insegnante reagisce (<i>Ancora? Davvero?</i>) e chiede: <i>E poi?</i></li></ol>\"\"\")

    pc = [("A2 · 40", "So dire come si fa una cosa."), ("A2 · 41", "So usare i riflessivi con i modali al passato."), ("A2 · 41", "So scegliere essere o avere con cominciare e finire."),
          ("A2 · 41", "So raccontare una mattina di corsa."), ("A2 · 41", "So giustificare un ritardo.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Ho dovuto mi svegliare alle sei.", "Ho dovuto svegliarmi…"), ("Ci siamo voluti fermare.", "✓"), ("Il corso ha finito ieri.", "…è finito…"),
          ("Sono cominciato a lavorare.", "Ho cominciato…"), ("Non ho potuto riposarmi.", "✓"), ("Marta si è dovuto cambiare.", "…dovuta…")]
    hwl = "".join(f"<li>{a} {A(c, 'min-width:42mm')}</li>" for a, c in hw)
    b.page(f\"\"\"{sec(7, "Conclusione e compiti", "2 min")}
{sub("A", "Autovalutazione", "1 min")}
<table class="ck"><tr><th style="width:20mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{pcr}</table>
{sub("B", "Compiti", "1 min")}
<p><b>1. Correggi gli errori. Due frasi sono corrette.</b></p>
<ol style="line-height:1.6">{hwl}</ol>
<p style="margin-top:2mm"><b>2. Una mattina di corsa (50–75 parole).</b> Racconta una mattina in cui era tutto in ritardo. Che cosa hai dovuto fare? Che cosa non hai potuto fare? Come è finita?</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>\"\"\",
    22, \"\"\"<p>Prossima lezione: unità 42, <i>Tanti auguri!</i> (la festa di Franco: auguri e regali).</p>\"\"\")

    b.extra("Trascrizioni audio", f\"\"\"
{sub("41.1", "I due dialoghi (lento e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("41.2", "Ascolta e ripeti")}
<p>{" · ".join(S402)}</p>
{sub("41.3", "Quale ausiliare?")}
<p>{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S403))}</p>\"\"\")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 41 - Mi sono dovuta alzare")
