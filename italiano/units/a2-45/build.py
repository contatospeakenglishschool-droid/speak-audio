# Speak! Ponte A2 - Unità 45 "Da quanto tempo?" (tutto in italiano) - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from engine_it import *
import speak_engine as _se
import grammar_ref_it
_se.SERIES = "Ponte"
setup(band="A2 · UNITÀ 45", audio_json=os.path.join(HERE, "audio_it-a2-unita-45.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [('A', "l'orologio", 'orologio'), ('B', 'gli stuzzichini', 'stuzzichini'), ('C', 'la pallavolo', 'pallavolo'), ('D', 'il divano', 'divano'),
          ('E', 'la stretta di mano', 'stretta'), ('F', 'il panettone', 'panettone'), ('G', 'la fisioterapista', 'fisioterapista'), ('H', 'i bicchieri', 'bicchieri')]
# word bank: alphabetical, ignoring the article
BANK = ['i bicchieri', 'il divano', 'la fisioterapista', "l'orologio", 'la pallavolo', 'il panettone', 'la stretta di mano', 'gli stuzzichini']

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-unita-45"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["45.1 Dialoghi"].split("\n")]
SCRIPT = [("Narratore" if n == "Narrator" else n, t.replace("...", "…")) for n, t in SCRIPT]
S402 = [x.split(": ", 1)[1] for x in _r["45.2 Ripeti"].split("\n")]
S403 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["45.3 Quale espressione"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "LIVELLO A2 · UNITÀ 45", "Da quanto tempo?", "Chiacchiere a una festa · <b>da due anni · da quando · due anni fa</b>",
                       [("SAI FARE", "conoscere qualcuno a una festa, chiedere e dire da quanto tempo"),
                        ("LINGUA", "Studio da un anno. · Da quando sei qui? · Sono arrivato due mesi fa."),
                        ("PRONUNCIA", "quanto, quando: il suono QU e la domanda")])
    b.page(f"""{sec(1, "Riscaldamento: una festa tra amici", "8 min")}
{sub("A", "Guarda, ascolta e ripeti. Poi scrivi la parola sotto la foto.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Parla con l'insegnante.", "4 min")}
<ol><li>Ti piacciono le feste? Grandi o piccole?</li><li>Di che cosa parli con una persona appena conosciuta?</li><li>Che cosa porti di solito a una festa?</li></ol>""",
    28, """<ol><li><i>gli stuzzichini</i> = os petiscos; <i>la stretta di mano</i> = o aperto de mão.</li>
<li>B: annotare come lo studente dice <i>há / faz tempo</i>.</li></ol>""", cover=cover)

    b.extra("Panoramica della lezione · 55 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Obiettivo</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento</td><td>8 min</td><td>8 foto: la festa</td><td>1</td></tr>
<tr><td>2 Ascolto</td><td>10 min</td><td>Ti presento Elisa · In cucina</td><td>2</td></tr>
<tr><td>3 Grammatica</td><td>10 min</td><td>da, da quando, fa</td><td>3</td></tr>
<tr><td>+ Riferimento grammaticale</td><td>–</td><td>Domande e risposte sul tempo</td><td>4</td></tr>
<tr><td>4 Laboratorio di pronuncia</td><td>4 min</td><td>QU e la domanda · quale espressione?</td><td>5</td></tr>
<tr><td>5 Pratica</td><td>9 min</td><td>Completare · trasformare · dal verbo al nome</td><td>6</td></tr>
<tr><td>6 Parlare</td><td>12 min</td><td>Alla festa · la linea del tempo</td><td>7</td></tr>
<tr><td>7 Conclusione</td><td>2 min</td><td>Autovalutazione e compiti</td><td>8</td></tr></table>
<div class="box sand"><h4>LA STORIA CONTINUA</h4>Sabato 2 gennaio 2027, festa a casa di Marco. Júlia conosce Elisa, amica d'infanzia di Marco e fisioterapista. In cucina Elisa parla con Bruno di studio, di Chiara e di sport, e Bruno la invita a giocare.</div>
<div class="box"><h4>IL PROBLEMA PER I BRASILIANI</h4><i>Faz dois anos que moro aqui</i> = <b>Abito qui da due anni</b> (presente!). <i>Cheguei há dois anos</i> = <b>Sono arrivato due anni fa</b>.</div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4><i>Da quanto tempo!</i> è il saluto per chi non si vede da molto. Alle feste si dice <i>Ti presento…</i> e si risponde <i>Piacere!</i></div>
<div class="box"><h4>AUDIO</h4>Traccia 45.1 I due dialoghi (lento e naturale) · Traccia 45.2 Ascolta e ripeti · Traccia 45.3 Quale espressione?</div>""")

    p1 = [("Marco ed Elisa sono amici da quando erano", "bambini"), ("Júlia è arrivata in Italia", "due anni fa"), ("Ha cominciato l'italiano", "in Brasile"),
          ("Elisa fa la fisioterapista da", "sei anni"), ("La clinica è vicino allo", "stadio")]
    p1l = "".join(f"<tr><td>{a}</td><td>{A(x, 'min-width:42mm')}</td></tr>" for a, x in p1)
    vf = [("Bruno è a Bologna da più di un anno.", "V"), ("Bruno sta con Chiara da due anni.", "F"), ("Bruno gioca a calcetto il martedì.", "V"),
          ("Elisa ha smesso di giocare a pallavolo un mese fa.", "F"), ("Elisa chiede il numero a Júlia.", "V")]
    vfr = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:16mm;text-align:center'>{ch(['V', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(vf))
    b.page(f"""{sec(2, "Ascolto: da quanto tempo?", "10 min")}
{audiocard(["45.1 · SLOW", "45.1 · NATURAL"])}
{sub("A", "Prima parte. In salotto. Completa.", "4 min", "45.1 · SLOW")}
<table style="margin:0;width:96%">{p1l}</table>
{sub("B", "Seconda parte. In cucina. Vero (V) o falso (F)?", "4 min", "45.1 · NATURAL")}
<table style="margin:0">{vfr}</table>
{sub("C", "E tu, da quanto tempo studi l'italiano?", "2 min")}
<div class="wline">{R("Risposta libera: Studio l'italiano da… / Da quando…")}</div>""",
    22, """<ol><li>A: prima versione <b>lenta</b>.</li>
<li>B: frase 2: da <b>un</b> anno; frase 4: <b>tre anni</b> fa.</li></ol>""")

    rules = [("L'azione continua ancora: <i>Lavoriamo insieme da due anni.</i>", ["presente + da", "passato + fa"], "presente + da"),
             ("Il fatto è finito: <i>Sono arrivata due anni fa.</i>", ["presente + da", "passato + fa"], "passato + fa"),
             ("Prima di una frase con il verbo: <i>… ho finito l'università.</i>", ["da quando", "da quanto"], "da quando"),
             ("<i>Fa</i> va", ["prima del periodo", "dopo il periodo"], "dopo il periodo"),
             ("La risposta a <i>Da quanto tempo?</i> è", ["una durata", "una data"], "una durata")]
    rl = "".join(f"<li>{s} → {ch(o, a)}.</li>" for s, o, a in rules)
    cc = [("Studio l'italiano", ["da", "fa"], "da", "un anno."), ("Ho chiamato Elisa un'ora", ["da", "fa"], "fa", "."),
          ("Abito qui", ["da quando", "da quanto"], "da quando", "sono arrivato."), ("Da due mesi", ["gioco", "ho giocato"], "gioco", "ogni martedì.")]
    ccl = "".join(f"<li>{a} {ch(o, r)} {z}</li>" for a, o, r, z in cc)
    b.page(f"""{sec(3, "Grammatica: da, da quando, fa", "10 min")}
{sub("A", "Studia le frasi dei dialoghi.", "2 min")}
<div class="box" style="margin-top:1mm;font-size:9pt;line-height:1.6">1. <b>Da quanto tempo</b> lavorate insieme? <b>Da</b> due anni.<br>
2. Siamo amici <b>da quando</b> eravamo bambini. · <b>Da quando</b> sei a Bologna?<br>
3. Sono arrivata in Italia due anni <b>fa</b>. · Ho smesso tre anni <b>fa</b>.</div>
{sub("B", "Scegli l'opzione corretta per completare le regole.", "5 min")}
<ol style="line-height:1.55">{rl}</ol>
{sub("C", "Scegli l'opzione corretta.", "3 min")}
<ol style="line-height:1.6">{ccl}</ol>
<div class="box sand"><h4>REGOLA</h4>Continua → <b>presente + da</b> / <b>da quando</b>. Finito → <b>passato prossimo + … fa</b>. Tutto: pagina 4.</div>""",
    22, """<ol><li>A: chiedere quali azioni della frase 1-3 continuano ancora.</li></ol>""")

    grammar_ref_it.durata_da_fa(b)

    q = ["da", "fa", "da quando", "da", "fa", "da quando"]
    ql = [f'<li value="{i+1}">{ch(["da", "da quando", "fa"], a)}</li>' for i, a in enumerate(q)]
    b.page(f"""{sub("D", "Errori comuni dei brasiliani", "2 min")}
<div class="box sand"><h4>ATTENZIONE: ERRORI COMUNI</h4>
<table style="margin:0"><tr><th>Non dire</th><th>Di'</th><th>Perché?</th></tr>
<tr><td>Studio italiano fa un anno.</td><td><b>…da un anno.</b></td><td>Continua.</td></tr>
<tr><td>Ho abitato qui da due anni.</td><td><b>Abito qui da due anni.</b></td><td>Abito ancora qui.</td></tr>
<tr><td>Fa un mese sono arrivato.</td><td><b>Sono arrivato un mese fa.</b></td><td><i>fa</i> va dopo.</td></tr>
<tr><td>Quanto tempo studi?</td><td><b>Da quanto tempo studi?</b></td><td>Serve <i>da</i>.</td></tr>
<tr><td>Desde che sono qui…</td><td><b>Da quando sono qui…</b></td><td><i>desde</i> = da.</td></tr></table></div>
<div style="height:1mm"></div>
{sec(4, "Laboratorio di pronuncia", "4 min")}
{audiocard(["45.2", "45.3"])}
{sub("A", "Ascolta e ripeti. QU si legge [kw]; la voce sale nella domanda.", "2 min", "45.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S402)}</div>
{sub("B", "Ascolta. Che cosa senti: da, da quando o fa?", "2 min", "45.3")}
{twocol(ql, 4)}""",
    28, """<ol><li>4A: <i>quanto</i> e <i>quando</i>: distinguere bene T e D.</li>
<li>4B: 1 da · 2 fa · 3 da quando · 4 da · 5 fa · 6 da quando.</li></ol>""")

    cz = [("Sono in Italia", "da", "tre mesi."), ("Ho visto Marco due giorni", "fa", "."), ("Non mangio carne", "da quando", "ho conosciuto Lia."),
          ("Lavoro in banca", "dal", "2024."), ("Aspetto l'autobus", "da", "venti minuti."), ("Il film è cominciato dieci minuti", "fa", ".")]
    czl = "".join(f"<li>{a} {A(x, 'min-width:26mm')} {z}</li>" for a, x, z in cz)
    tm = [("Ho cominciato a studiare italiano due anni fa. → Studio italiano ___.", "da due anni"),
          ("Sono arrivato a Roma a maggio. → Sono a Roma ___.", "da maggio"),
          ("Gioco a tennis da un anno. → Ho cominciato un anno ___.", "fa"),
          ("Ho finito di fumare cinque anni fa. → Non fumo ___.", "da cinque anni")]
    tml = "".join(f"<li>{a.replace('___', A(r, 'min-width:32mm'))}</li>" for a, r in tm)
    wb = [("cominciare", "l'inizio"), ("conoscere", "la conoscenza"), ("tornare", "il ritorno"), ("durare", "la durata")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:30mm")}</li>' for i, (v, n) in enumerate(wb)]
    b.page(f"""{sec(5, "Pratica", "9 min")}
{sub("A", "Completa con da, dal, da quando o fa.", "3 min")}
<ol style="line-height:1.6">{czl}</ol>
{sub("B", "Trasforma: le due frasi hanno lo stesso significato.", "4 min")}
<ol style="line-height:1.75">{tml}</ol>
{sub("C", "Costruisci le parole. Dal verbo al nome.", "2 min")}
{twocol(wbl, 3)}""",
    22, """<ol><li>B: chiedere ogni volta se l'azione continua.</li></ol>""")

    b.page(f"""{sec(6, "Parlare", "12 min")}
{sub("A", "Alla festa. Non conosci l'altra persona (l'insegnante). Presentati e fai almeno cinque domande.", "6 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>ARGOMENTI</h4>città · lavoro o studio · casa · sport · lingue · famiglia o coppia</div>
<div class="box" style="font-size:9pt"><h4>TI SERVONO</h4>Piacere! · Da quanto tempo…? · Da quando…? · Quanto tempo fa…? · Davvero? Anch'io! · Che bello!</div>
{sub("B", "La tua linea del tempo. Scrivi quattro date importanti e racconta.", "6 min")}
<div class="box" style="font-size:9pt;height:20mm;position:relative"><div style="border-top:1.5px solid #176074;margin-top:9mm"></div></div>
<ol style="line-height:1.55"><li>Che cosa è successo? Quanto tempo fa?</li><li>Che cosa fai ancora oggi? Da quanto tempo?</li><li>Che cosa non fai più da molto tempo?</li></ol>""",
    22, """<ol><li>A: l'insegnante inventa un personaggio e fa anche domande.</li></ol>""")

    pc = [("A2 · 44", "So dire i miei programmi."), ("A2 · 45", "So presentare e conoscere qualcuno."), ("A2 · 45", "So chiedere da quanto tempo."),
          ("A2 · 45", "So usare da e da quando."), ("A2 · 45", "So dire quanto tempo fa è successo qualcosa.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Abito a Milano fa tre anni.", "…da tre anni."), ("Sono partito un'ora fa.", "✓"), ("Da quando tempo lavori qui?", "Da quanto tempo…"),
          ("Ho conosciuto Ana da due anni fa.", "…due anni fa."), ("Non ci vediamo da Natale.", "✓"), ("Sto qui dal ieri.", "…da ieri.")]
    hwl = "".join(f"<li>{a} {A(c, 'min-width:42mm')}</li>" for a, c in hw)
    b.page(f"""{sec(7, "Conclusione e compiti", "2 min")}
{sub("A", "Autovalutazione", "1 min")}
<table class="ck"><tr><th style="width:20mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{pcr}</table>
{sub("B", "Compiti", "1 min")}
<p><b>1. Correggi gli errori. Due frasi sono corrette.</b></p>
<ol style="line-height:1.6">{hwl}</ol>
<p style="margin-top:2mm"><b>2. Presentati (50–75 parole).</b> Scrivi un messaggio a una persona conosciuta a una festa: chi sei, che cosa fai e da quanto tempo, che cosa hai fatto qualche anno fa.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Prossima lezione: unità 46, <i>Chi, che cosa, quale?</i> (un gioco di domande).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("45.1", "I due dialoghi (lento e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("45.2", "Ascolta e ripeti")}
<p>{" · ".join(S402)}</p>
{sub("45.3", "Quale espressione?")}
<p>{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S403))}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 45 - Da quanto tempo")
