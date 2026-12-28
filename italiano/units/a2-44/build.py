# Speak! Ponte A2 - Unità 44 "Che programmi hai?" (tutto in italiano) - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from engine_it import *
import speak_engine as _se
import grammar_ref_it
_se.SERIES = "Ponte"
setup(band="A2 · UNITÀ 44", audio_json=os.path.join(HERE, "audio_it-a2-unita-44.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [('A', 'le lenticchie', 'lenticchie'), ('B', 'il calendario', 'calendario'), ('C', "i fuochi d'artificio", 'fuochi'), ('D', 'il cappotto', 'cappotto'),
          ('E', 'i coriandoli', 'coriandoli'), ('F', 'la piazza', 'piazza'), ('G', "l'agenda", 'agenda'), ('H', 'il cenone', 'cenone')]
# word bank: alphabetical, ignoring the article
BANK = ["l'agenda", 'il calendario', 'il cappotto', 'il cenone', 'i coriandoli', "i fuochi d'artificio", 'le lenticchie', 'la piazza']

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-unita-44"]
SCRIPT = [tuple(x.split(": ", 1)) for x in _r["44.1 Dialoghi"].split("\n")]
SCRIPT = [("Narratore" if n == "Narrator" else n, t.replace("...", "…")) for n, t in SCRIPT]
S402 = [x.split(": ", 1)[1] for x in _r["44.2 Ripeti"].split("\n")]
S403 = [x.split(": ", 1)[1].split(". ", 1)[1] for x in _r["44.3 Quale forma"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "LIVELLO A2 · UNITÀ 44", "Che programmi hai?", "L'ultima notte dell'anno · <b>ceniamo · sarà · stiamo per uscire</b>",
                       [("SAI FARE", "chiedere e dire i programmi, invitare, raccontare che cosa sta per succedere"),
                        ("LINGUA", "Stasera ceniamo da Giulia. · Farà freddo. · Stiamo per andare in piazza."),
                        ("PRONUNCIA", "l'accento del futuro: sarò, farà, verrò")])
    b.page(f"""{sec(1, "Riscaldamento: la notte di Capodanno", "8 min")}
{sub("A", "Guarda, ascolta e ripeti. Poi scrivi la parola sotto la foto.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(x.replace(" ", "&nbsp;") for x in BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Parla con l'insegnante.", "4 min")}
<ol><li>Come passi di solito l'ultima notte dell'anno?</li><li>Che cosa si mangia a casa tua?</li><li>Ti piacciono i fuochi d'artificio? Perché?</li></ol>""",
    28, """<ol><li>A: <i>il cappotto</i> = o casaco pesado; <i>il cenone</i> = a ceia; <i>i coriandoli</i> = o confete (non <i>o coentro</i> = il coriandolo).</li>
<li>B: annotare i tempi che lo studente usa già per parlare del futuro.</li></ol>""", cover=cover)

    b.extra("Panoramica della lezione · 55 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Obiettivo</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento</td><td>8 min</td><td>8 foto: Capodanno</td><td>1</td></tr>
<tr><td>2 Ascolto</td><td>10 min</td><td>I programmi al bar · Sulle scale</td><td>2</td></tr>
<tr><td>3 Grammatica</td><td>10 min</td><td>Presente, futuro, stare per</td><td>3</td></tr>
<tr><td>+ Riferimento grammaticale</td><td>–</td><td>Tre modi per parlare del futuro</td><td>4</td></tr>
<tr><td>4 Laboratorio di pronuncia</td><td>4 min</td><td>L'accento del futuro · quale forma?</td><td>5</td></tr>
<tr><td>5 Pratica</td><td>9 min</td><td>Il futuro · scegliere la forma · dal verbo al nome</td><td>6</td></tr>
<tr><td>6 Parlare</td><td>12 min</td><td>L'agenda · il Capodanno ideale</td><td>7</td></tr>
<tr><td>7 Conclusione</td><td>2 min</td><td>Autovalutazione e compiti</td><td>8</td></tr></table>
<div class="box sand"><h4>LA STORIA CONTINUA</h4>Giovedì 31 dicembre 2026. Al bar, Giulia organizza il cenone con lenticchie e cotechino. Dopo, Júlia, Bruno e Davide vanno in Piazza Maggiore a vedere il rogo del Vecchione. La signora Rossi resta a casa con Briciola, che ha paura dei botti; Franco mette la cravatta nuova ed esce con i ragazzi. In primavera arriveranno i genitori di Júlia.</div>
<div class="box"><h4>IL PROBLEMA PER I BRASILIANI</h4><i>Vou jantar</i> non è <i>vado a cenare</i> (= vado in un posto per cenare). Per il futuro: <b>ceno</b> / <b>cenerò</b>. <i>Estou para sair</i> = <b>Sto per uscire</b>.</div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>A Capodanno si mangiano lenticchie (portano soldi) e cotechino o zampone. A Bologna, a mezzanotte, in Piazza Maggiore si brucia il Vecchione, un grande fantoccio che rappresenta l'anno vecchio.</div>
<div class="box"><h4>AUDIO</h4>Traccia 44.1 I due dialoghi (lento e naturale) · Traccia 44.2 Ascolta e ripeti · Traccia 44.3 Quale forma?</div>""")

    p1 = [("Giulia cucina", "lenticchie e cotechino"), ("Júlia e Bruno arrivano alle", "nove"), ("Davide prima va a", "correre"),
          ("A mezzanotte vanno in", "Piazza Maggiore"), ("Il Vecchione rappresenta", "l'anno vecchio")]
    p1l = "".join(f"<tr><td>{a}</td><td>{A(x, 'min-width:50mm')}</td></tr>" for a, x in p1)
    vf = [("La signora Rossi va in piazza.", "F"), ("Briciola ha paura dei botti.", "V"), ("Franco ha messo la cravatta nuova.", "V"),
          ("I genitori di Júlia arriveranno in estate.", "F"), ("Bruno farà da guida.", "V")]
    vfr = "".join(f"<tr><td>{i+1}. {s}</td><td style='width:16mm;text-align:center'>{ch(['V', 'F'], a)}</td></tr>" for i, (s, a) in enumerate(vf))
    b.page(f"""{sec(2, "Ascolto: che programmi avete?", "10 min")}
{audiocard(["44.1 · SLOW", "44.1 · NATURAL"])}
{sub("A", "Prima parte. Al bar. Completa.", "4 min", "44.1 · SLOW")}
<table style="margin:0;width:94%">{p1l}</table>
{sub("B", "Seconda parte. Sulle scale. Vero (V) o falso (F)?", "4 min", "44.1 · NATURAL")}
<table style="margin:0">{vfr}</table>
{sub("C", "Ti piacerebbe vedere il Vecchione? Perché?", "2 min")}
<div class="wline">{R("Risposta libera: Sì, perché mi piacciono le tradizioni. / No, perché farà troppo freddo.")}</div>""",
    22, """<ol><li>A: prima versione <b>lenta</b>. Chiedere: perché si mangiano le lenticchie? (portano fortuna).</li>
<li>B: frase 4: in <b>primavera</b>.</li></ol>""")

    rules = [("Un programma già deciso: <i>Stasera ceniamo da Giulia.</i>", ["presente", "passato"], "presente"),
             ("Una previsione o un progetto: <i>Farà freddo. Lavorerò con Marco.</i>", ["futuro", "condizionale"], "futuro"),
             ("Una cosa che succede tra pochissimo: <i>Sta per cominciare.</i>", ["stare per", "stare + gerundio"], "stare per"),
             ("<i>Stare per</i> + verbo", ["all'infinito", "al gerundio"], "all'infinito"),
             ("<i>fare → farò, andare → andrò, venire</i>", ["verrò", "venirò"], "verrò")]
    rl = "".join(f"<li>{s} → {ch(o, a)}.</li>" for s, o, a in rules)
    cc = [("Attenta, il treno sta per", ["partire", "partendo"], "partire", "!"), ("L'anno prossimo", ["viaggerò", "ho viaggiato"], "viaggerò", "di più."),
          ("Domani", ["dormo", "dormivo"], "dormo", "fino a tardi."), ("Guarda il cielo: sta", ["per nevicare", "a nevicare"], "per nevicare", ".")]
    ccl = "".join(f"<li>{a} {ch(o, r)}{'' if z in '.!' else ' '}{z}</li>" for a, o, r, z in cc)
    b.page(f"""{sec(3, "Grammatica: parlare del futuro", "10 min")}
{sub("A", "Studia le frasi dei dialoghi.", "2 min")}
<div class="box" style="margin-top:1mm;font-size:9pt;line-height:1.6">1. Noi <b>veniamo</b> al cenone. · Prima <b>vado</b> a correre.<br>
2. <b>Sarà</b> l'ultima corsa dell'anno. · <b>Farà</b> freddissimo. · <b>Vedrai</b>, ti <b>piacerà</b>!<br>
3. <b>State per</b> uscire? · <b>Sta per</b> cominciare!</div>
{sub("B", "Scegli l'opzione corretta per completare le regole.", "5 min")}
<ol style="line-height:1.55">{rl}</ol>
{sub("C", "Scegli l'opzione corretta.", "3 min")}
<ol style="line-height:1.6">{ccl}</ol>
<div class="box sand"><h4>REGOLA</h4>Programma deciso → <b>presente</b>. Previsione, progetto → <b>futuro</b>. Tra un momento → <b>stare per</b> + infinito. Tutto: pagina 4.</div>""",
    22, """<ol><li>A: chiedere quali frasi si possono dire anche al presente (<i>Stasera vado…</i>).</li></ol>""")

    grammar_ref_it.programmi_futuro(b)

    q = ["presente", "futuro", "stare per", "futuro", "presente", "stare per"]
    ql = [f'<li value="{i+1}">{ch(["presente", "futuro", "stare per"], a)}</li>' for i, a in enumerate(q)]
    b.page(f"""{sub("D", "Errori comuni dei brasiliani", "2 min")}
<div class="box sand"><h4>ATTENZIONE: ERRORI COMUNI</h4>
<table style="margin:0"><tr><th>Non dire</th><th>Di'</th><th>Perché?</th></tr>
<tr><td>Vado a studiare domani.</td><td><b>Domani studio / studierò.</b></td><td><i>andare a</i> = movimento.</td></tr>
<tr><td>Sto per di uscire.</td><td><b>Sto per uscire.</b></td><td>Solo <i>per</i>.</td></tr>
<tr><td>Sto per uscendo.</td><td><b>Sto per uscire.</b></td><td>Infinito.</td></tr>
<tr><td>Vederò il Vecchione.</td><td><b>Vedrò…</b></td><td>Futuro irregolare.</td></tr>
<tr><td>Felice anno nuovo a voi!</td><td><b>Buon anno!</b></td><td>Formula fissa.</td></tr></table></div>
<div style="height:1mm"></div>
{sec(4, "Laboratorio di pronuncia", "4 min")}
{audiocard(["44.2", "44.3"])}
{sub("A", "Ascolta e ripeti. L'accento del futuro è alla fine: sa-RÒ, fa-RÀ.", "2 min", "44.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S402)}</div>
{sub("B", "Quale forma senti? Ascolta e scegli.", "2 min", "44.3")}
{twocol(ql, 4)}""",
    28, """<ol><li>4A: <i>faremo</i> ha l'accento su <i>-re-</i>; <i>farò</i> sull'ultima sillaba.</li>
<li>4B: 1 presente · 2 futuro · 3 stare per · 4 futuro · 5 presente · 6 stare per.</li></ol>""")

    cz = [("Stasera (noi, mangiare)", "mangeremo", "le lenticchie."), ("Domani (fare)", "farà", "freddo."), ("L'anno prossimo (io, andare)", "andrò", "in Sicilia."),
          ("I miei genitori (venire)", "verranno", "in primavera."), ("Tu (avere)", "avrai", "tempo sabato?"), ("Voi (essere)", "sarete", "in piazza?")]
    czl = "".join(f"<li>{a} {A(x, 'min-width:26mm')} {z}</li>" for a, x, z in cz)
    tm = [("Sono le 23:59. Il nuovo anno ___ cominciare.", "sta per"), ("Ho il biglietto: sabato (io, partire) ___ alle nove.", "parto"),
          ("Secondo me, nel 2027 (io, parlare) ___ meglio l'italiano.", "parlerò"), ("Ho il cappotto in mano: (io) ___ uscire.", "sto per"),
          ("Stasera (noi, cenare) ___ da Giulia: è tutto prenotato.", "ceniamo")]
    tml = "".join(f"<li>{a.replace('___', A(r, 'min-width:26mm'))}</li>" for a, r in tm)
    wb = [("cenare", "la cena"), ("partire", "la partenza"), ("arrivare", "l'arrivo"), ("uscire", "l'uscita")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:30mm")}</li>' for i, (v, n) in enumerate(wb)]
    b.page(f"""{sec(5, "Pratica", "9 min")}
{sub("A", "Completa con il futuro.", "3 min")}
<ol style="line-height:1.6">{czl}</ol>
{sub("B", "Presente, futuro o stare per?", "4 min")}
<ol style="line-height:1.6">{tml}</ol>
{sub("C", "Costruisci le parole. Dal verbo al nome.", "2 min")}
{twocol(wbl, 3)}""",
    22, """<ol><li>B: frase 5: accettare anche <i>ceneremo</i>.</li></ol>""")

    b.page(f"""{sec(6, "Parlare", "12 min")}
{sub("A", "L'agenda. Trova con l'insegnante un momento libero per vedervi. Poi scegliete che cosa fare.", "6 min")}
<div class="box" style="font-size:9pt;margin-top:1.5mm"><h4>LA TUA AGENDA</h4>venerdì: pranzo in famiglia · sabato mattina: palestra · sabato sera: libero · domenica: parto alle 16 · lunedì: lavoro fino alle 19</div>
<div class="box" style="font-size:9pt"><h4>TI SERVONO</h4>Che programmi hai? · Sei libero/a…? · Ti va di…? · Mi dispiace, quel giorno… · Allora ci vediamo…</div>
{sub("B", "Parla con l'insegnante.", "6 min")}
<ol style="line-height:1.55"><li>Che cosa fai questo fine settimana?</li><li>Come sarà per te l'anno prossimo? Di' tre previsioni.</li><li>Descrivi il tuo Capodanno ideale.</li><li>Che cosa stai per fare dopo la lezione?</li></ol>
<div class="wline"></div><div class="wline"></div>""",
    22, """<ol><li>A: l'insegnante ha la sua agenda e rifiuta almeno una proposta.</li></ol>""")

    pc = [("A2 · 42", "So fare gli auguri e brindare."), ("A2 · 44", "So chiedere e dire i programmi."), ("A2 · 44", "So fare previsioni con il futuro."),
          ("A2 · 44", "So dire che cosa sta per succedere."), ("A2 · 44", "So invitare e accettare o rifiutare.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Domani vado a lavorare da casa: è già deciso.", "Domani lavoro…"), ("Il film sta per finire.", "✓"), ("Sabato venirò da te.", "…verrò…"),
          ("Sto per di dormire.", "Sto per dormire."), ("Nel 2027 faremo un viaggio.", "✓"), ("Stasera sta per pioveno.", "…sta per piovere.")]
    hwl = "".join(f"<li>{a} {A(c, 'min-width:42mm')}</li>" for a, c in hw)
    b.page(f"""{sec(7, "Conclusione e compiti", "2 min")}
{sub("A", "Autovalutazione", "1 min")}
<table class="ck"><tr><th style="width:20mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{pcr}</table>
{sub("B", "Compiti", "1 min")}
<p><b>1. Correggi gli errori. Due frasi sono corrette.</b></p>
<ol style="line-height:1.6">{hwl}</ol>
<p style="margin-top:2mm"><b>2. Un messaggio (50–75 parole).</b> Scrivi a un amico italiano: che programmi hai per il fine settimana e per l'anno prossimo? Invitalo a fare qualcosa con te.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Prossima lezione: unità 45, <i>Da quanto tempo?</i> (a una festa).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("44.1", "I due dialoghi (lento e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("44.2", "Ascolta e ripeti")}
<p>{" · ".join(S402)}</p>
{sub("44.3", "Quale forma?")}
<p>{" · ".join(f"{i+1}. {s}" for i, s in enumerate(S403))}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 44 - Che programmi hai")
