# Speak! Indipendenza B2 - Ripasso 2 (Unità 11-19), tutto in italiano - shared engine + Italian layer (model: b2-10)
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
_se.SERIES = "Indipendenza"
setup(band="B2 · RIPASSO 2", audio_json=os.path.join(HERE, "audio_it-b2-ripasso-2.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

# photo memory: unit order (Ripasso exception to the warm-up shuffle rule); bank alphabetical
PHOTOS = [("A", "i tetti", "Unità 12"), ("B", "il casco", "Unità 13"), ("C", "il timbro", "Unità 14"), ("D", "le lettere", "Unità 15"),
          ("E", "lo scatolone", "Unità 16"), ("F", "il proiettore", "Unità 17"), ("G", "i turisti", "Unità 18"), ("H", "il cellulare", "Unità 19")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-b2-ripasso-2"]
NAMES = {"Narrator": "Narratore"}
def lines(k):
    return [(NAMES.get(n, n), t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R2.1 Conversazione"), lines("R2.3 Dialoghi")
DETT = [x.split(": ", 1)[1] for x in _r["R2.2 Dettato"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def fill(s, ans, w="14mm"):
        parts = s.split("___")
        return "".join(p + (A(ans[i], f"min-width:{w}") if i < len(ans) else "") for i, p in enumerate(parts))
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Pagina 1
    cover = cover_html(T, "LIVELLO B2 · RIPASSO 2", "Ripasso 2", "Unità 11–19 · il secondo blocco del B2",
                       [("SAI FARE", "controllare che cosa hai imparato nelle unità 11–19"),
                        ("LINGUA", "se avessi… avrei · come se · ci si · lasciami fare · pertanto"),
                        ("PRONUNCIA", "dettato di frasi · allo studio e in via Zamboni")])
    b.page(f"""{sec(1, "Riscaldamento: memoria fotografica", "5 min")}
{sub("A", "Una foto per ogni unità. Scrivi la parola. Poi di' una frase con la grammatica di quell'unità.", "5 min")}
<div class="bank">il casco · il cellulare · le lettere · il proiettore · lo scatolone · i tetti · il timbro · i turisti</div>
{photo_grid(T, PHOTOS)}""",
    30, """<p>Le foto A–H vengono dalle unità 12–19, in ordine (l'unità 11 torna nell'ascolto e nella grammatica). Esempi: <i>Guardo i tetti come se fossi nata qui (12). Pensavo che il cantiere fosse finito (13). Dopo il timbro si è proprietari (14). Le lettere degli emigranti sono un tema fattibile (15). Lascia portare lo scatolone a Davide (16). Un vecchio proiettore, un gran film (17). Dal momento che arrivano i turisti, il centro si svuota (18). Mi sa che è al cellulare, tipo, da un'ora (19).</i></p>""", cover=cover)

    b.extra("Panoramica del ripasso · 60 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Unità</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento: memoria fotografica</td><td>5 min</td><td>12–19</td><td>1</td></tr>
<tr><td>2 Ascolto: la sfoglia</td><td>12 min</td><td>11–19</td><td>2</td></tr>
<tr><td>3 Grammatica: periodo ipotetico misto, come se, concordanza dei tempi, si impersonale</td><td>10 min</td><td>11–14</td><td>3</td></tr>
<tr><td>4 Grammatica: formazione delle parole, lasciare / vedere + infinito, posizione dell'aggettivo, connettivi, segnali discorsivi</td><td>12 min</td><td>15–19</td><td>4</td></tr>
<tr><td>5 Lessico</td><td>7 min</td><td>11–19</td><td>5</td></tr>
<tr><td>6 Dettato e italiano sociale</td><td>9 min</td><td>11–19</td><td>6</td></tr>
<tr><td>7 Riflessione e compiti</td><td>5 min</td><td>11–19</td><td>7</td></tr></table>
<div class="box"><h4>COME FUNZIONA QUESTA GUIDA</h4>Ogni pagina è uguale alla pagina del Libro dello studente con lo stesso numero. Le tue note sono nel <b>riquadro giallo</b>.
<span class="red">Le soluzioni in rosso</span> non sono nel libro dello studente. È un ripasso: non spiegare tutto di nuovo. Lo studente lavora da solo; tu correggi gli errori che tornano, anche quelli dei compiti delle unità 11–19. Il ripasso non ha la pagina di riferimento grammaticale: se serve, tornare al riferimento dell'unità.</div>
<div class="box sand"><h4>LA STORIA FINORA</h4>Maggio 2028: Júlia in banca per il mutuo (11); la seconda visita al casone con la terrazza e la proposta (12); i ritardi degli infissi al cantiere di Galli e la proposta accettata (13). Giugno: il rogito, giovedì 22 (14); Bruno sceglie la tesi sulle lettere degli emigranti (15). Luglio: il trasloco e la Signora Rossi che scopre tutto (16); il cinema in Piazza Maggiore (17); la lettera dei residenti al giornale, firmata anche dalla Rossi (18); la cena in terrazza (19). Oggi, domenica 23 luglio: la Rossi insegna la sfoglia nella cucina nuova di Júlia e annuncia la nuova inquilina, una studentessa di Medicina.</div>
<div class="box"><h4>I 6 ERRORI DA CONTROLLARE</h4>1. <i>Se avrei risparmiato</i> → <b>avessi risparmiato</b> 2. <i>Pensavo che era</i> → <b>fosse</b> 3. <i>Si si presenta</i> → <b>Ci si</b> 4. <i>Lascia io fare</i> → <b>Lasciami fare</b> 5. <i>un bello film</i> → <b>un bel film</b> 6. <i>Nonostante è caro</i> → <b>sia</b></div>
<div class="box"><h4>AUDIO</h4>Traccia R2.1 Conversazione (naturale e lenta) · Traccia R2.2 Dettato di frasi · Traccia R2.3 Due dialoghi</div>""")

    # Pagina 2
    topics = [("la sfoglia", True), ("la cucina nuova di Júlia", True), ("la nuova inquilina", True), ("la lettera al giornale", True),
              ("la tesi di Bruno", True), ("gli infissi di Galli", True), ("la festa di settembre", True), ("il viaggio dell'estate", False)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("La Signora Rossi rompe le uova.", "V"), ("Júlia fa la prima sfoglia.", "F: la prima la fa la Signora Rossi."),
          ("Marco non ha mai tirato la sfoglia.", "V"), ("La nuova inquilina è una turista.", "F: è una studentessa di Medicina."),
          ("Bruno ha già consegnato la tesi.", "F: ha quasi finito l'indice."), ("Gli infissi nuovi sono arrivati.", "V"),
          ("Galli è ancora preoccupato.", "F: adesso è tranquillo."), ("A settembre vogliono fare una festa sulla terrazza.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Ascolto: la sfoglia", "12 min")}
<p>Domenica 23 luglio, mattina. Nella cucina nuova di Júlia, la Signora Rossi insegna a fare la sfoglia a Júlia, Marco, Bruno e Davide.</p>
{audiocard(["R2.1 · NATURAL", "R2.1 · SLOW"])}
{sub("A", "Ascolta la versione naturale. Di che cosa parlano? Segna (✓) sette argomenti. Un argomento è in più.", "3 min", "R2.1 · NATURAL")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.", "5 min")}
<ol>{tfl}</ol>
{sub("C", "Trova nella conversazione un esempio di…", "4 min")}
<table style="table-layout:fixed"><tr><td>periodo ipotetico misto, qualora (11)</td><td>{R("se non mi avessi invitata, adesso sarei… · Qualora finissimo i lavori…")}</td></tr>
<tr><td>come se (12)</td><td>{R("come se ci fosse sempre stata")}</td></tr>
<tr><td>concordanza dei tempi (13)</td><td>{R("pensavo che fosse più facile · aveva detto che sarebbe stato tranquillo")}</td></tr>
<tr><td>si impersonale (14)</td><td>{R("ci si trova bene · ci si deve vedere attraverso · non si fa chiacchierando")}</td></tr>
<tr><td>formazione delle parole (15)</td><td>{R("fattibile · rileggere · inquilina")}</td></tr>
<tr><td>lasciare / vedere + infinito (16)</td><td>{R("lasciami fare · ho visto mia nonna tirare la sfoglia")}</td></tr>
<tr><td>aggettivo · connettivi · segnali (17–19)</td><td>{R("una gran festa, un grande uomo · dal momento che, ciononostante, pertanto · cioè, tipo, insomma")}</td></tr></table>""",
    24, """<p>A: argomento in più = <span class="red">il viaggio dell'estate</span> (arriva nell'unità 21). B: lo studente corregge a voce. C: accettare anche altri esempi giusti; chiedere sempre di che unità si tratta.</p>""")

    # Pagina 3
    pi = [("Se (tu, risparmiare) ___ di più, adesso avresti la terrazza.", ["avessi risparmiato"]), ("Se Júlia non avesse firmato, adesso (abitare) ___ ancora dalla Rossi.", ["abiterebbe"]),
          ("Qualora i tassi (salire) ___, la rata non cambierebbe.", ["salissero"])]
    pil = "".join(f"<li>{fill(s, a, '24mm')}</li>" for s, a in pi)
    cs = [("Cammina come se ", ["fosse", "è"], "fosse", " casa sua."), ("Parla come se ", ["avesse già firmato", "ha già firmato"], "avesse già firmato", "."),
          ("Fai ", ["come", "come se"], "come", " vuoi.")]
    csl = "".join(f"<li>{a}{ch(o, r)}{z}</li>" for a, o, r, z in cs)
    ct = [("Pensavo che il piano (essere) ___ finito.", ["fosse"]), ("Aveva detto che gli infissi (arrivare) ___ ad aprile.", ["sarebbero arrivati"]),
          ("Credevo che (loro, leggere) ___ male una misura.", ["avessero letto"])]
    ctl = "".join(f"<li>{fill(s, a, '24mm')}</li>" for s, a in ct)
    si = [("Dal notaio ___ (presentarsi) con un documento.", ["ci si presenta"]), ("Dopo tre ore ___ (essere) stanchi.", ["si è"]),
          ("Ieri ___ (firmare) l'atto.", ["si è firmato"])]
    sil = "".join(f"<li>{fill(s, a, '22mm')}</li>" for s, a in si)
    b.page(f"""{sec(3, "Grammatica: unità 11–14", "10 min")}
<div class="two"><div>{sub("A", "Unità 11. Periodo ipotetico misto e qualora.", "3 min")}<ol>{pil}</ol></div>
<div>{sub("B", "Unità 12. Come se o come? Scegli.", "2 min")}<ol>{csl}</ol></div></div>
<div class="two"><div>{sub("C", "Unità 13. La concordanza dei tempi.", "3 min")}<ol>{ctl}</ol></div>
<div>{sub("D", "Unità 14. Il si impersonale.", "2 min")}<ol>{sil}</ol></div></div>""",
    26, """<p>A: misto = <i>se</i> + congiuntivo trapassato (passato) → condizionale presente (adesso); <i>qualora</i> + congiuntivo. B: <i>come se</i> + congiuntivo imperfetto o trapassato; <i>come</i> + indicativo per un paragone reale. C: principale al passato → congiuntivo imperfetto (stesso momento), trapassato (prima), condizionale passato (dopo). D: <i>ci si</i> con i riflessivi; <i>si è</i> + plurale; tempi composti con <i>essere</i>.</p>""")

    # Pagina 4
    fp = [("Non realizzabile: ___", ["irrealizzabile"]), ("Leggere di nuovo: ___", ["rileggere"]), ("possibile → la ___", ["possibilità"])]
    fpl = "".join(f"<li>{fill(s, a, '24mm')}</li>" for s, a in fp)
    lv = [("", ["Lasciami", "Lascia io"], "Lasciami", " fare!"), ("La Signora? ", ["L'ho vista", "Ho visto lei"], "L'ho vista", " uscire."),
          ("La scatola? ", ["La lascio portare", "Lascio portarla"], "La lascio portare", " a Davide.")]
    lvl = "".join(f"<li>{a}{ch(o, r)}{z}</li>" for a, o, r, z in lv)
    ag = [("Eccezionale: un ___ (uomo, grande).", ["grande uomo"]), ("Senza soldi: un ___ (ragazzo, povero).", ["ragazzo povero"]),
          ("Che serata! Un ___ (film, bello).", ["bel film"])]
    agl = "".join(f"<li>{fill(s, a, '22mm')}</li>" for s, a in ag)
    cn = [("___ i prezzi salgono, le famiglie se ne vanno. (causa)", ["Dal momento che"]), ("Scriviamo ___ il Comune intervenga.", ["affinché"]),
          ("___ (credo che) è stanco.", ["Mi sa che"]), ("A un cliente che ti ringrazia: «Si ___!»", ["figuri"])]
    cnl = "".join(f"<li>{fill(s, a, '22mm')}</li>" for s, a in cn)
    mk = [("Se avrei risparmiato, adesso avrei la casa.", "Se avessi risparmiato, adesso avrei la casa."), ("Pensavo che era finito.", "Pensavo che fosse finito."),
          ("Si si presenta alle dieci.", "Ci si presenta alle dieci."), ("Lascia io fare!", "Lasciami fare!"),
          ("È un bello film.", "È un bel film."), ("Nonostante è caro, lo compro.", "Nonostante sia caro, lo compro.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammatica: unità 15–19", "12 min")}
<div class="two"><div>{sub("A", "Unità 15. Forma la parola.", "2 min")}<ol>{fpl}</ol>{sub("B", "Unità 16. Scegli.", "1 min")}<ol>{lvl}</ol></div>
<div>{sub("C", "Unità 17. Prima o dopo il nome?", "2 min")}<ol>{agl}</ol>{sub("D", "Unità 18 e 19. Connettivi e segnali discorsivi.", "3 min")}<ol>{cnl}</ol></div></div>
{sub("E", "Unità 11–19. Correggi gli errori.", "3 min")}
<ol style="column-count:2">{mkl}</ol>""",
    26, """<p>A: prefissi <i>ir-, ri-</i>; suffisso <i>-ità</i>. B: pronome attaccato all'imperativo o prima del verbo; accordo <i>l'ho vista</i>. C: <i>grande</i> prima = eccezionale; <i>povero</i> dopo = senza soldi; forma breve <i>bel</i>. D: <i>dal momento che</i> + indicativo; <i>affinché</i> + congiuntivo; <i>mi sa che</i> + indicativo; <i>si figuri</i> con il Lei. E: unità 11, 13, 14, 16, 17, 18.</p>""")

    # Pagina 5
    cats = [("Casa e banca", "il mutuo · la rata · il rogito · la caparra"), ("Cantiere", "gli infissi · il fornitore · il capocantiere · il margine"),
            ("Università e cinema", "il relatore · la bibliografia · il regista · la trama"), ("Città e trasloco", "lo scatolone · il furgone · l'affitto breve · la bottega")]
    cth = "".join(f"<th>{c}</th>" for c, _ in cats)
    ctd = "".join(f"<td style='height:15mm;vertical-align:top'>{R(w) if T else ''}</td>" for _, w in cats)
    wb = [("cambiare", "il cambiamento"), ("trasferire", "il trasferimento"), ("emigrare", "l'emigrazione"), ("iscriversi", "l'iscrizione"),
          ("possibile", "la possibilità"), ("leggere (che si può…)", "leggibile")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:26mm")}</li>' for i, (v, n) in enumerate(wb)]
    md = [("Rifiuti l'aiuto di un amico:", "Lascia stare, faccio io!"), ("Non lo sai (con un amico):", "Boh!"),
          ("Un cliente ti ringrazia:", "Si figuri!"), ("Vuoi spiegare meglio quello che hai detto:", "Cioè…")]
    mdl = "".join(f"<li>{a} {A(x, 'min-width:30mm')}</li>" for a, x in md)
    od = [("il rogito · il notaio · l'acquirente · la trama", "la trama (non è una parola del notaio)"), ("pertanto · ciononostante · inoltre · tipo", "tipo (non è un connettivo formale)"),
          ("irrealizzabile · rileggere · scontento · cantiere", "cantiere (non ha un prefisso)")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Lessico", "7 min")}
{sub("A", "Unità 11–19. Metti le parole nella colonna giusta.", "2 min")}
<div class="bank" style="background:#fff">l'affitto breve · la bibliografia · la bottega · il capocantiere · la caparra · il fornitore · il furgone · gli infissi · il margine · il mutuo · la rata · il regista · il relatore · il rogito · lo scatolone · la trama</div>
<table style="table-layout:fixed;margin:0"><tr>{cth}</tr><tr>{ctd}</tr></table>
{sub("B", "Costruisci le parole.", "2 min")}
{twocol(wbl, 3)}
<div class="two"><div>{sub("C", "Unità 16 e 19. Che cosa dici?", "1 min")}<ol>{mdl}</ol></div>
<div>{sub("D", "Qual è la parola diversa?", "2 min")}<ol>{odl}</ol></div></div>""",
    20, """<p>A: parole dalle unità 11–19. B: i suffissi dell'unità 15 (<i>-mento, -zione, -ità, -bile</i>). C: espressioni delle unità 16 e 19; accettare anche <i>Figurati</i> per un amico e <i>Non lo so</i> per il capo. D: chiedere sempre perché.</p>""")

    # Pagina 6
    dal = "".join(f'<li>{R(x.split(". ", 1)[1])}</li>' if T else '<li><div class="wline"></div></li>' for x in DETT)
    d1 = [("Marco", "Júlia, se avessi saputo dei ritardi, avrei ordinato gli infissi prima.", ""), ("Júlia", "Pensavo che il fornitore aveva ricevuto i disegni.", "avesse ricevuto"),
          ("Marco", "Anch'io. E Galli mi guardava come se è colpa mia.", "fosse"), ("Júlia", "Vabbè. Dal notaio si ha firmato in un'ora, qui ci vogliono mesi!", "si è firmato")]
    d2 = [("Chiara", "Allora, l'indice? La professoressa è stata disponibile?", ""), ("Bruno", "Sì, ma dice che il titolo era inpossibile da capire.", "impossibile"),
          ("Chiara", "Lascia io leggere!", "Lasciami leggere"), ("Bruno", "Ecco. Nonostante è lungo, a me piace.", "sia")]
    def dlg(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Dettato e italiano sociale", "9 min")}
{audiocard(["R2.2", "R2.3"])}
{sub("A", "Unità 11–19. Dettato. Ascolta e scrivi le frasi.", "4 min", "R2.2")}
<ol style="line-height:1.25;column-count:1">{dal}</ol>
{sub("B", "Ogni dialogo ha tre errori. Correggi. Poi ascolta e controlla.", "3 min", "R2.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogo 1: allo studio</b>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogo 2: in via Zamboni</b>{dlg(d2)}</div></div>
{sub("C", "Fai i dialoghi con l'insegnante. Poi cambia i dettagli: un altro ritardo, un'altra tesi.", "2 min")}""",
    28, """<ol><li>A: c'è una pausa dopo ogni frase; ogni frase ripassa un'unità, dalla 11 alla 19, in ordine.</li>
<li>B: dialogo 1: concordanza (13), <i>come se</i> + congiuntivo (12), <i>si è firmato</i> (14). Dialogo 2: <i>impossibile</i> (15), <i>lasciami</i> (16), <i>nonostante</i> + congiuntivo (18). L'audio ha le versioni corrette.</li></ol>""")

    # Pagina 7
    cd = [("11", "So parlare di un mutuo e di scelte passate con il periodo ipotetico misto."), ("12", "So descrivere impressioni con come se."),
          ("13", "So parlare di ritardi e aspettative con la concordanza dei tempi."), ("14", "So capire un testo burocratico con il si impersonale."),
          ("15", "So proporre un progetto e formare parole nuove."), ("16", "So offrire e rifiutare aiuto (lasciami fare, l'ho vista entrare)."),
          ("17", "So parlare di un film con la posizione giusta dell'aggettivo."), ("18", "So scrivere una lettera formale con i connettivi."),
          ("19", "So capire il parlato informale e cambiare registro.")]
    cdr = "".join(f"<tr><td><b>Unità {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Riflessione e compiti", "5 min")}
{sub("A", "Come va? Segna una casella per ogni riga.", "2 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:17mm"></th><th>In italiano…</th><th style="width:16mm">Facile!</th><th style="width:16mm">A volte</th><th style="width:16mm">Non ancora</th></tr>{cdr}</table>
{sub("B", "I miei obiettivi. Rileggi le correzioni dei tuoi compiti: quali errori fai ancora? Scrivi due cose da migliorare.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Compiti: scrittura (150–200 parole)", "1 min")}
<p><b>Un cambiamento importante.</b> Scrivi una mail formale a un ex professore o a un ex collega e raccontagli un cambiamento della tua vita (casa, lavoro, studi, città):</p>
<ol style="line-height:1.4"><li>che cosa pensavi prima e che cosa è successo davvero (<i>pensavo che fosse…, mi avevano detto che sarebbe…</i>);</li><li>una scelta del passato e le sue conseguenze oggi (<i>se non avessi…, adesso…</i>);</li><li>una procedura che hai dovuto seguire (<i>ci si deve…, si è…</i>);</li><li>almeno quattro connettivi formali (<i>inoltre, ciononostante, pertanto, affinché…</i>).</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Guardare con lo studente le righe «Non ancora» e decidere che cosa ripassare (il riferimento grammaticale dell'unità corrispondente). Prossima lezione: unità 21, <i>Lo Stivale</i> (il viaggio d'estate; articoli con i nomi geografici, in / a / da con i luoghi).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("R2.1", "La sfoglia (naturale e lenta)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("R2.2", "Dettato (con una pausa dopo ogni frase)")}
<p>{" ".join(DETT)}</p>
{sub("R2.3", "Due dialoghi (versioni corrette)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 20 - Ripasso 2")
