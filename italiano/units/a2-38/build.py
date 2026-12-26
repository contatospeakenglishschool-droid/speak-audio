# Speak! Ponte A2 - Unità 38 "Le mie zie, mia zia" (tutto in italiano) - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from engine_it import *
import speak_engine as _se
import grammar_ref_it
_se.SERIES = "Ponte"
setup(band="A2 · UNITÀ 38", audio_json=os.path.join(HERE, "audio_it-a2-unita-38.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [('A', "la videochiamata", 'videochiamata'), ('B', 'la nonna', 'nonna'), ('C', 'il nonno', 'nonno'), ('D', 'la coppia', 'coppia'),
          ('E', 'le sorelle', 'sorelle'), ('F', 'il matrimonio', 'matrimonio'), ('G', "l'album di famiglia", 'album'), ('H', "il brindisi", 'brindisi')]
# word bank: alphabetical, ignoring the article (warm-up rule 2026-11-23)
BANK = ["l'album di famiglia", 'il brindisi', 'la coppia', 'il matrimonio', 'la nonna', 'il nonno', 'le sorelle', 'la videochiamata']

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-unita-38"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["38.1 Dialoghi"].split("\n")]
SCRIPT = [("Narratore" if n == "Narrator" else n, t.replace("...", "…")) for n, t in SCRIPT]
S382 = [x.split(": ", 1)[1] for x in _r["38.2 Ripeti"].split("\n")]
S383 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["38.3 Chi"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "LIVELLO A2 · UNITÀ 38", "Le mie zie, mia zia", "La famiglia in video · <b>mia madre · le mie zie · la mia, la tua</b>",
                       [("SAI FARE", "presentare la tua famiglia in una foto, fare domande sui parenti, confrontare le famiglie, dire di chi è una cosa"),
                        ("LINGUA", "È mia zia. · Sono le mie zie. · La mia famiglia è piccola: e la tua? · È il mio."),
                        ("PRONUNCIA", "zia, zio: la zeta · figlio, famiglia: gli")])
    b.page(f"""{sec(1, "Riscaldamento: la mia famiglia", "8 min")}
{sub("A", "Guarda, ascolta e ripeti. Poi scrivi la parola sotto la foto.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Parla con l'insegnante.", "4 min")}
<ol><li>Quante persone ci sono nella tua famiglia?</li><li>Abitano vicino o lontano?</li><li>Quando vi vedete? Fate videochiamate?</li></ol>""",
    28, """<ol><li>A: <i>il nonno / la nonna</i> (doppia n: <i>nono</i> = nono); <i>il brindisi</i> = o brinde.</li>
<li>B: annotare <i>la mia madre</i>: è l'errore dell'unità.</li></ol>""", cover=cover)

    b.extra("Panoramica della lezione · 55 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Obiettivo</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento</td><td>8 min</td><td>8 foto: la famiglia</td><td>1</td></tr>
<tr><td>2 Ascolto</td><td>10 min</td><td>Chi è? · due famiglie a tavola</td><td>2</td></tr>
<tr><td>3 Grammatica</td><td>10 min</td><td>I possessivi con la famiglia</td><td>3</td></tr>
<tr><td>+ Riferimento grammaticale</td><td>–</td><td>Forme, articolo, pronomi possessivi</td><td>4</td></tr>
<tr><td>4 Laboratorio di pronuncia</td><td>4 min</td><td>Zeta e gli · chi è?</td><td>5</td></tr>
<tr><td>5 Pratica</td><td>9 min</td><td>Articolo sì o no · i pronomi · parentela</td><td>6</td></tr>
<tr><td>6 Parlare</td><td>12 min</td><td>La mia foto di famiglia · la tua e la mia</td><td>7</td></tr>
<tr><td>7 Conclusione</td><td>2 min</td><td>Autovalutazione e compiti</td><td>8</td></tr></table>
<div class="box sand"><h4>LA STORIA CONTINUA</h4>Giovedì 24 dicembre 2026, a casa della signora Rossi. Júlia e Bruno fanno la videochiamata di Natale con il Brasile: i genitori Lúcia e Roberto, le zie Cláudia e Regina (sorelle del padre), il cugino Thiago (figlio di Cláudia) e la nonna Teresa, 82 anni. A tavola la signora Rossi parla della sua famiglia: il fratello Franco e la nipote, che è a Rimini. Mostra la foto di sua madre.</div>
<div class="box"><h4>IL PROBLEMA PER I BRASILIANI</h4><i>A minha mãe</i> diventa <b>mia madre</b>, senza articolo; ma <b>le</b> mie zie. <i>Sua mãe</i> (você) è <b>tua madre</b>. <i>Parentes</i> = <b>parenti</b>; <i>pais</i> = <b>genitori</b> (<i>parenti</i> non sono i genitori). <i>Nipote</i> = sobrinho e também neto.</div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>Il 24 e il 25 dicembre in Italia si passano di solito in famiglia: <i>Natale con i tuoi, Pasqua con chi vuoi</i>, dice un proverbio.</div>
<div class="box"><h4>AUDIO</h4>Traccia 38.1 I due dialoghi (lento e naturale) · Traccia 38.2 Ascolta e ripeti · Traccia 38.3 Chi è?</div>""")

    p1 = [("La signora con il vestito rosso è", "la madre di Júlia"), ("L'uomo con gli occhiali è", "il padre"), ("Cláudia e Regina sono", "le zie"),
          ("Thiago è il figlio di", "zia Cláudia"), ("Nonna Teresa ha", "ottantadue anni")]
    p1l = "".join(f"<tr><td>{a}</td><td>{A(x, 'min-width:44mm')}</td></tr>" for a, x in p1)
    vf = [("La signora Rossi ha una famiglia grande.", "F"), ("La figlia di Franco è a Rimini.", "V"), ("I genitori di Júlia vogliono venire in primavera.", "V"),
          ("La signora Rossi ha gli occhi di sua madre.", "V"), ("Il bicchiere vicino al panettone è di Júlia.", "F")]
    vfr = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:16mm;text-align:center'>{ch(['V', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(vf))
    b.page(f"""{sec(2, "Ascolto: chi è?", "10 min")}
{audiocard(["38.1 · SLOW", "38.1 · NATURAL"])}
{sub("A", "Prima parte. Le foto della videochiamata. Completa.", "4 min", "38.1 · SLOW")}
<table style="margin:0;width:94%">{p1l}</table>
{sub("B", "Seconda parte. A tavola. Vero (V) o falso (F)?", "4 min", "38.1 · NATURAL")}
<table style="margin:0">{vfr}</table>
{sub("C", "E la tua famiglia: è grande o piccola?", "2 min")}
<div class="wline">{R("Risposta libera: La mia famiglia è… I miei genitori…")}</div>""",
    22, """<ol><li>A: prima versione <b>lenta</b>. Chiedere: di chi è il dolce di cocco? (di zia Regina).</li>
<li>B: frase 1: è <b>piccola</b>; frase 5: è il bicchiere di <b>Bruno</b>.</li></ol>""")

    rules = [("<i><b>Mia</b> madre</i>, parente al singolare:", ["senza articolo", "con l'articolo"], "senza articolo"),
             ("<i><b>Le</b> mie zie</i>, parenti al plurale:", ["senza articolo", "con l'articolo"], "con l'articolo"),
             ("<i><b>La</b> mia zia preferita</i>: con un aggettivo", ["senza articolo", "con l'articolo"], "con l'articolo"),
             ("<i>Sua figlia</i> (di Franco): <i>sua</i> si accorda con", ["figlia", "Franco"], "figlia"),
             ("<i>La mia è piccola</i>: <i>la mia</i> sostituisce", ["un nome", "un verbo"], "un nome")]
    rl = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in rules)
    cc = [("", ["Mio", "Il mio"], "Mio", "padre si chiama Roberto."), ("", ["Miei", "I miei"], "I miei", "genitori sono in Brasile."),
          ("Questa è", ["mia", "la mia"], "la mia", "nonna brasiliana."), ("La tua famiglia è grande,", ["la mia", "mia"], "la mia", "no.")]
    ccl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in cc)
    b.page(f"""{sec(3, "Grammatica: mia zia, le mie zie", "10 min")}
{sub("A", "Studia le frasi dei dialoghi.", "2 min")}
<div class="box" style="margin-top:1mm;font-size:9pt;line-height:1.6">1. <b>Uno:</b> È <b>mia</b> madre. · <b>Mio</b> fratello è qui. · <b>Sua</b> figlia non viene?<br>
2. <b>Più di uno:</b> Sono <b>le mie</b> zie. · <b>I miei</b> genitori vogliono venire. · Ho <b>le loro</b> foto.<br>
3. <b>Senza il nome:</b> <b>La mia</b> è piccola. · <b>I miei</b> non ci sono più. · È <b>il mio</b>. <b>Il tuo</b> è lì.</div>
{sub("B", "Scegli l'opzione corretta per completare le regole.", "5 min")}
<ol style="line-height:1.6">{rl}</ol>
{sub("C", "Scegli l'opzione corretta.", "3 min")}
<ol style="line-height:1.6">{ccl}</ol>
<div class="box sand"><h4>REGOLA</h4>Parente al <b>singolare</b>: senza articolo (<i>mia zia</i>). Al <b>plurale</b>, con <b>loro</b>, con aggettivo o diminutivo: con l'articolo (<i>le mie zie, il loro figlio, la mia zia preferita</i>). Senza il nome: articolo + possessivo (<i>la mia, il tuo</i>). Tutto: pagina 4.</div>""",
    22, """<ol><li>A: far dire che cosa sostituisce <i>la mia</i>, <i>i miei</i>, <i>il tuo</i>.</li>
<li>C: frase 3: c'è un aggettivo (<i>brasiliana</i>): serve l'articolo.</li></ol>""")

    grammar_ref_it.possessivi_famiglia(b)

    q = [(["mio zio", "mio nonno"], 0), (["mia cugina", "mia sorella"], 0), (["mia zia", "mia nonna"], 1),
         (["mio cognato", "mio suocero"], 0), (["mio nipote", "mio cugino"], 0), (["mia madre", "mia nonna"], 0)]
    ql = [f'<li value="{i+1}">{ch(o, o[a])}</li>' for i, (o, a) in enumerate(q)]
    b.page(f"""{sub("D", "Errori comuni dei brasiliani", "2 min")}
<div class="box sand"><h4>ATTENZIONE: ERRORI COMUNI</h4>
<table style="margin:0"><tr><th>Non dire</th><th>Di'</th><th>Perché?</th></tr>
<tr><td>La mia madre è medica.</td><td><b>Mia madre è medica.</b></td><td>Singolare: niente articolo.</td></tr>
<tr><td>Miei genitori sono in Brasile.</td><td><b>I miei genitori…</b></td><td>Plurale: articolo.</td></tr>
<tr><td>Il suo figlio di loro.</td><td><b>Il loro figlio.</b></td><td><i>Loro</i> + articolo.</td></tr>
<tr><td>I miei parenti si chiamano Lúcia e Roberto.</td><td><b>I miei genitori…</b></td><td><i>Pais</i> = genitori.</td></tr>
<tr><td>La tua casa è più grande di mia.</td><td><b>…più grande della mia.</b></td><td>Pronome: articolo.</td></tr></table></div>
<div style="height:1mm"></div>
{sec(4, "Laboratorio di pronuncia", "4 min")}
{audiocard(["38.2", "38.3"])}
{sub("A", "Ascolta e ripeti. Zia, zio: la zeta. Figlio, famiglia: il suono gli.", "2 min", "38.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S382)}</div>
{sub("B", "Chi è? Ascolta e scegli.", "2 min", "38.3")}
{twocol(ql, 4)}""",
    28, """<ol><li>4A: <i>figlio</i> non è <i>filio</i>: lingua contro il palato.</li>
<li>4B: 1 mio zio · 2 mia cugina · 3 mia nonna · 4 mio cognato · 5 mio nipote · 6 mia madre.</li></ol>""")

    cz = [("(di me) Questa è", "mia", "sorella."), ("(di me) Questi sono", "i miei", "cugini."), ("(di lui) Franco e", "sua", "figlia."),
          ("(di noi)", "i nostri", "genitori vengono in primavera."), ("(di loro) Thiago è", "il loro", "figlio.")]
    czl = "".join(f"<li>{a} {A(r, 'min-width:28mm')} {z}</li>" for a, r, z in cz)
    tm = [("Mia nonna ha 82 anni. E ___? (la nonna di Lei)", "la Sua"), ("I tuoi genitori sono giovani. ___ sono in pensione. (di me)", "I miei"),
          ("Questa è la mia valigia. Dov'è ___? (di te)", "la tua"), ("La nostra famiglia è piccola. ___ è grande. (di voi)", "La vostra"),
          ("Di chi è il telefono? È ___. (di me)", "mio")]
    tml = "".join(f"<li>{s.split('___')[0]}{A(r, 'min-width:24mm')}{s.split('___')[1]}</li>" for s, r in tm)
    wb = [("il nonno", "la nonna"), ("il marito", "la moglie"), ("il fratello", "la sorella"), ("il genero", "la nuora")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:28mm")}</li>' for i, (v, n) in enumerate(wb)]
    b.page(f"""{sec(5, "Pratica", "9 min")}
{sub("A", "Completa con il possessivo, con o senza articolo.", "3 min")}
<ol style="line-height:1.7">{czl}</ol>
{sub("B", "Non ripetere il nome: usa il pronome possessivo.", "4 min")}
<ol style="line-height:1.7">{tml}</ol>
{sub("C", "Costruisci le parole. Dal maschile al femminile.", "2 min")}
{twocol(wbl, 3)}""",
    22, """<ol><li>A: frase 4: <i>genitori</i> è plurale: <i>i nostri</i>.</li>
<li>B: frase 5: anche <i>è il mio</i> è corretto.</li></ol>""")

    b.page(f"""{sec(6, "Parlare", "12 min")}
{sub("A", "La mia foto di famiglia. Apri una foto sul telefono (o ricordane una). L'insegnante chiede: Chi è? Quanti anni ha? Che cosa fa? Dove abita? Poi cambiate ruolo.", "6 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>PAROLE UTILI</h4>Chi è la persona con…? · È mio / mia… · Sono i miei / le mie… · A sinistra, a destra, in mezzo · Ha i capelli… · Assomiglia a…</div>
{sub("B", "La tua e la mia. Parla con l'insegnante e confronta.", "6 min")}
<ol style="line-height:1.55"><li>La mia famiglia è grande. E la tua?</li><li>I miei genitori abitano in città. E i tuoi?</li><li>Mia madre cucina molto bene. E la tua?</li><li>Come si chiama il tuo parente preferito? Perché è il tuo preferito?</li><li>Come festeggiate il Natale nella tua famiglia?</li></ol>
<div class="wline"></div><div class="wline"></div>""",
    22, """<ol><li>A: se lo studente preferisce non parlare della sua famiglia, usare la famiglia di Júlia.</li>
<li>B: pretendere il pronome nelle risposte: <i>La mia è piccola. I miei abitano…</i></li></ol>""")

    pc = [("A2 · 37", "So dire le quantità e usare ne."), ("A2 · 38", "So presentare la mia famiglia."),
          ("A2 · 38", "So usare il possessivo con e senza articolo."), ("A2 · 38", "So usare la mia, il tuo, i miei."),
          ("A2 · 38", "So chiedere e dire di chi è una cosa.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("La mia sorella è avvocata.", "Mia sorella è avvocata."), ("I miei zii sono simpatici.", "✓"), ("Mie nonne abitano a Recife.", "Le mie nonne…"),
          ("Loro figlia studia.", "La loro figlia studia."), ("La tua casa è come la mia.", "✓"), ("Il mio padre lavora.", "Mio padre lavora.")]
    hwl = "".join(f"<li>{a} {A(c, 'min-width:38mm')}</li>" for a, c in hw)
    b.page(f"""{sec(7, "Conclusione e compiti", "2 min")}
{sub("A", "Autovalutazione", "1 min")}
<table class="ck"><tr><th style="width:20mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{pcr}</table>
{sub("B", "Compiti", "1 min")}
<p><b>1. Correggi gli errori. Due frasi sono corrette.</b></p>
<ol style="line-height:1.6">{hwl}</ol>
<p style="margin-top:2mm"><b>2. La mia famiglia (50–75 parole).</b> Presenta tre persone: chi sono, quanti anni hanno, che cosa fanno e perché sono importanti per te. Usa <i>mio / mia</i>, <i>i miei</i> e almeno un pronome (<i>la mia, il suo</i>).</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Prossima lezione: unità 39, <i>Non toccare!</i> (preparativi in cucina e imperativo negativo).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("38.1", "I due dialoghi (lento e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("38.2", "Ascolta e ripeti")}
<p>{" · ".join(S382)}</p>
{sub("38.3", "Chi è?")}
<p>{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S383))}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 38 - Le mie zie, mia zia")
