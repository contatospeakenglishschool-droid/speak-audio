# Speak! Indipendenza B2 - Ripasso 3 (Unità 21-29), tutto in italiano - shared engine + Italian layer (model: b2-20)
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
_se.SERIES = "Indipendenza"
setup(band="B2 · RIPASSO 3", audio_json=os.path.join(HERE, "audio_it-b2-ripasso-3.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

# photo memory: unit order (Ripasso exception to the warm-up shuffle rule); bank alphabetical
PHOTOS = [("A", "gli scarponi", "Unità 22"), ("B", "le lasagne", "Unità 23"), ("C", "gli ombrelloni", "Unità 24"), ("D", "il campanello", "Unità 25"),
          ("E", "il nastro", "Unità 26"), ("F", "i confetti", "Unità 27"), ("G", "il bivio", "Unità 28"), ("H", "il giornale", "Unità 29")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-b2-ripasso-3"]
NAMES = {"Narrator": "Narratore"}
def lines(k):
    return [(NAMES.get(n, n), t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R3.1 Conversazione"), lines("R3.3 Dialoghi")
DETT = [x.split(": ", 1)[1] for x in _r["R3.2 Dettato"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def fill(s, ans, w="14mm"):
        parts = s.split("___")
        return "".join(p + (A(ans[i], f"min-width:{w}") if i < len(ans) else "") for i, p in enumerate(parts))
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Pagina 1
    cover = cover_html(T, "LIVELLO B2 · RIPASSO 3", "Ripasso 3", "Unità 21–29 · il terzo blocco del B2",
                       [("SAI FARE", "controllare che cosa hai imparato nelle unità 21–29"),
                        ("LINGUA", "ce n'è · tranne che · è stato inaugurato · il primo a · né… né"),
                        ("PRONUNCIA", "dettato di frasi · allo studio e alla stazione")])
    b.page(f"""{sec(1, "Riscaldamento: memoria fotografica", "5 min")}
{sub("A", "Una foto per ogni unità. Scrivi la parola. Poi di' una frase con la grammatica di quell'unità.", "5 min")}
<div class="bank">il bivio · il campanello · i confetti · il giornale · le lasagne · il nastro · gli ombrelloni · gli scarponi</div>
{photo_grid(T, PHOTOS)}""",
    30, """<p>Le foto A–H vengono dalle unità 22–29, in ordine (l'unità 21 torna nell'ascolto e nella grammatica). Esempi: <i>Con gli scarponi mi fanno male le dita (22). Di lasagne ce n'è per tutti (23). Va bene tutto, tranne gli ombrelloni colorati (24). Senza alcun dubbio suono il campanello (25). Il nastro è stato tagliato (26). Sei il primo a portare i confetti (27). Sia che vada a destra, sia che vada a sinistra… (28). Secondo il giornale, l'apertura è un successo (29).</i></p>""", cover=cover)

    b.extra("Panoramica del ripasso · 60 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Unità</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento: memoria fotografica</td><td>5 min</td><td>22–29</td><td>1</td></tr>
<tr><td>2 Ascolto: le castagne di San Martino</td><td>12 min</td><td>21–29</td><td>2</td></tr>
<tr><td>3 Grammatica: nomi geografici, plurali irregolari, ci e ne, eccettuative, indefiniti</td><td>12 min</td><td>21–25</td><td>3</td></tr>
<tr><td>4 Grammatica: passivo, il primo a, correlative, riassunto</td><td>10 min</td><td>26–29</td><td>4</td></tr>
<tr><td>5 Lessico</td><td>7 min</td><td>21–29</td><td>5</td></tr>
<tr><td>6 Dettato e italiano sociale</td><td>9 min</td><td>21–29</td><td>6</td></tr>
<tr><td>7 Riflessione e compiti</td><td>5 min</td><td>21–29</td><td>7</td></tr></table>
<div class="box"><h4>COME FUNZIONA QUESTA GUIDA</h4>Ogni pagina è uguale alla pagina del Libro dello studente con lo stesso numero. Le tue note sono nel <b>riquadro giallo</b>.
<span class="red">Le soluzioni in rosso</span> non sono nel libro dello studente. È un ripasso: non spiegare tutto di nuovo. Lo studente lavora da solo; tu correggi gli errori che tornano. Se serve, tornare al riferimento grammaticale dell'unità.</div>
<div class="box sand"><h4>LA STORIA FINORA</h4>Estate 2028: il piano del viaggio (21), la montagna in Trentino (22), il pranzo di Ferragosto (23). Settembre: i mobili per l'albergo di Galli (24) e il colloquio per la reception (25); il 30 l'inaugurazione (26). Ottobre: la laurea di Bruno (27), l'offerta dell'archivio di Belo Horizonte (28), l'articolo sull'albergo (29). Oggi, sabato 11 novembre: <b>Bruno ha deciso</b>: sei mesi in Brasile, da gennaio a giugno, e la magistrale a settembre. Chiara andrà a luglio.</div>
<div class="box"><h4>I 6 ERRORI DA CONTROLLARE</h4>1. <i>nella Toscana</i> → <b>in Toscana</b> 2. <i>i ditti</i> → <b>le dita</b> 3. <i>Ne ho comprato due</i> → <b>comprati</b> 4. <i>senza alcuni dubbi</i> → <b>senza alcun dubbio</b> 5. <i>il primo di saperlo</i> → <b>a saperlo</b> 6. <i>Voglio né… né</i> → <b>Non voglio</b></div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>L'11 novembre è <b>San Martino</b>: in molte regioni si mangiano le <b>castagne</b> e si assaggia il <b>vino novello</b>. Pochi giorni di sole in questo periodo si chiamano <b>l'estate di San Martino</b>.</div>
<div class="box"><h4>AUDIO</h4>Traccia R3.1 Conversazione (naturale e lenta) · Traccia R3.2 Dettato di frasi · Traccia R3.3 Due dialoghi</div>""")

    # Pagina 2
    topics = [("le castagne", True), ("la risposta dell'archivio", True), ("la magistrale", True), ("il Natale", True),
              ("il vino novello", True), ("il cavatappi", True), ("Chiara in Brasile", True), ("il matrimonio di Luca", False)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("In Emilia le castagne si fanno bollite.", "F: si fanno arrosto."), ("Davide ha già mangiato dieci castagne.", "V"),
          ("Bruno starà in Brasile un anno.", "F: sei mesi."), ("La professoressa è d'accordo.", "V"),
          ("Chiara all'inizio era contenta.", "F: non voleva sentirne parlare."), ("A Natale Bruno sarà a Bologna.", "V"),
          ("Davide ha dimenticato il cavatappi.", "F: stavolta ce l'ha."), ("Chiara andrà in Brasile a luglio.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Ascolto: le castagne di San Martino", "12 min")}
<p>Sabato 11 novembre, sera. In cucina da Júlia, con Bruno, Chiara, Davide e la Signora Rossi.</p>
{audiocard(["R3.1 · NATURAL", "R3.1 · SLOW"])}
{sub("A", "Ascolta la versione naturale. Di che cosa parlano? Segna (✓) sette argomenti. Un argomento è in più.", "3 min", "R3.1 · NATURAL")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.", "5 min")}
<ol>{tfl}</ol>
{sub("C", "Trova nella conversazione un esempio di…", "4 min")}
<table style="table-layout:fixed"><tr><td>nomi geografici (21)</td><td>{R("in Toscana · in Emilia · in Brasile")}</td></tr>
<tr><td>plurali irregolari (22)</td><td>{R("le dita · due paia di mani")}</td></tr>
<tr><td>ci e ne (23)</td><td>{R("ne ho già mangiate dieci · te ne servono · ci sto")}</td></tr>
<tr><td>limitazione, indefiniti (24–25)</td><td>{R("a patto che · senza alcun dubbio · qualunque cosa succeda")}</td></tr>
<tr><td>passivo (26)</td><td>{R("la mia proposta è stata accettata")}</td></tr>
<tr><td>il primo a, superlativo + che (27)</td><td>{R("sei la prima a saperlo · le migliori che io abbia mai assaggiato")}</td></tr>
<tr><td>correlative, riassunto (28–29)</td><td>{R("non solo… ma anche · né… né · sia che… sia che · in sintesi")}</td></tr></table>""",
    24, """<p>A: argomento in più = <span class="red">il matrimonio di Luca</span>. B: lo studente corregge a voce. C: accettare anche altri esempi giusti; chiedere sempre di che unità si tratta.</p>""")

    # Pagina 3
    def ol(rows, w): return "".join(f"<li>{fill(s, a, w)}</li>" for s, a in rows)
    def cl(rows): return "".join(f"<li>{a}{ch(o, r)}{z}</li>" for a, o, r, z in rows)
    ge = ol([("Quest'estate vado ___ Sicilia.", ["in"]), ("Marco ha una casa ___ Marche.", ["nelle"]), ("Passiamo una settimana ___ Capri.", ["a"])], "16mm")
    pl = ol([("Mi fanno male ___ (il ginocchio).", ["le ginocchia"]), ("Cambia ___ (il lenzuolo).", ["le lenzuola"]), ("Ci sono due ___ (capostazione).", ["capistazione"])], "24mm")
    cn = ol([("Di torta ___ (essere) per tutti.", ["ce n'è"]), ("Quante bottiglie hai? ___ ho due.", ["Ne"]), ("A Napoli? ___ vado domani.", ["Ci"])], "20mm")
    ec = cl([("Vengono tutti, ", ["tranne", "senza"], "tranne", " Luca."), ("Firmo, ", ["a patto che", "tranne che"], "a patto che", " il prezzo resti questo."),
             ("Non c'è ", ["alcun", "alcuno"], "alcun", " problema."), ("", ["Qualunque", "Qualunque che"], "Qualunque", " cosa succeda, chiamami.")])
    b.page(f"""{sec(3, "Grammatica: unità 21–25", "12 min")}
<div class="two"><div>{sub("A", "Unità 21. I nomi geografici.", "2 min")}<ol>{ge}</ol></div>
<div>{sub("B", "Unità 22. Scrivi il plurale.", "3 min")}<ol>{pl}</ol></div></div>
<div class="two"><div>{sub("C", "Unità 23. Ci e ne.", "3 min")}<ol>{cn}</ol></div>
<div>{sub("D", "Unità 24 e 25. Scegli.", "4 min")}<ol>{ec}</ol></div></div>""",
    26, """<p>A: <i>in</i> + regione o isola grande; <i>nelle</i> con il plurale; <i>a</i> + città e isola piccola. B: maschile singolare → femminile in <i>-a</i>; nel composto <i>capo-</i> cambia la prima parte. C: <i>ne</i> = quantità, <i>ci</i> = luogo. D: <i>a patto che</i> + congiuntivo; <i>alcun</i> al singolare nelle negative; <i>qualunque</i> + congiuntivo.</p>""")

    # Pagina 4
    pa = ol([("Il nastro ___ (tagliare, passato prossimo) dal sindaco.", ["è stato tagliato"]), ("Il regolamento ___ (dovere) essere rispettato.", ["deve"]),
             ("Questa legge ___ (andare) applicata.", ["va"])], "28mm")
    pr = ol([("Bruno è il primo ___ (laurearsi).", ["a laurearsi"]), ("È l'unico libro che io ___ (leggere, passato) due volte.", ["abbia letto"]),
             ("Siamo le uniche ___ (non sapere) niente.", ["a non sapere"])], "26mm")
    co = cl([("Sia che tu ", ["parta", "parti"], "parta", ", sia che resti, sono con te."), ("", ["Non voglio", "Voglio"], "Non voglio", " né vino né caffè."),
             ("Non solo lavora, ", ["ma", "mas"], "ma", " studia anche.")])
    nm = ol([("aprire → ___", ["l'apertura"]), ("restaurare → ___", ["il restauro"]), ("aumentare → ___", ["l'aumento"])], "24mm")
    mk = [("Vado nella Toscana.", "Vado in Toscana."), ("Mi fanno male i ditti.", "Mi fanno male le dita."),
          ("Di biglietti, ne ho comprato due.", "Ne ho comprati due."), ("Senza alcuni dubbi.", "Senza alcun dubbio."),
          ("Sono il primo di saperlo.", "Sono il primo a saperlo."), ("Voglio né uscire né cucinare.", "Non voglio né uscire né cucinare.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammatica: unità 26–29", "10 min")}
<div class="two"><div>{sub("A", "Unità 26. Il passivo.", "2 min")}<ol>{pa}</ol>{sub("B", "Unità 28. Scegli.", "1 min")}<ol>{co}</ol></div>
<div>{sub("C", "Unità 27. Il primo a, l'unico che.", "2 min")}<ol>{pr}</ol>{sub("D", "Unità 29. Dal verbo al nome.", "2 min")}<ol>{nm}</ol></div></div>
{sub("E", "Unità 21–29. Correggi gli errori.", "3 min")}
<ol style="column-count:2">{mkl}</ol>""",
    26, """<p>A: <i>essere</i> + participio con accordo; <i>andare</i> + participio = obbligo. B: <i>sia che</i> + congiuntivo; <i>non</i> prima di <i>né… né</i>. C: <i>a</i> + infinito; <i>che</i> + congiuntivo. D: <i>il restauro</i>, non «la restaurazione». E: unità 21, 22, 23, 25, 27, 28.</p>""")

    # Pagina 5
    cats = [("Montagna e tavola", "gli scarponi · il rifugio · le lasagne · il cavatappi"), ("Albergo e contratto", "il preventivo · la penale · la reception · il nastro"),
            ("Università e festa", "la tesi · la scadenza · la corona d'alloro · i confetti"), ("Scelte e giornali", "il bivio · la borsa di studio · il riassunto · la cronaca")]
    cth = "".join(f"<th>{c}</th>" for c, _ in cats)
    ctd = "".join(f"<td style='height:15mm;vertical-align:top'>{R(w) if T else ''}</td>" for _, w in cats)
    wb = [("inaugurare", "l'inaugurazione"), ("chiudere", "la chiusura"), ("decidere", "la decisione"), ("arrivare", "l'arrivo"),
          ("disponibile", "la disponibilità"), ("riassumere", "il riassunto")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:26mm")}</li>' for i, (v, n) in enumerate(wb)]
    md = [("Alzi il bicchiere:", "Alla salute!"), ("Un amico si laurea:", "Complimenti, dottore!"),
          ("Ti augurano buone feste:", "Grazie, altrettanto!"), ("C'è cibo in abbondanza:", "Ce n'è per tutti!")]
    mdl = "".join(f"<li>{a} {A(x, 'min-width:30mm')}</li>" for a, x in md)
    od = [("le uova · le dita · le braccia · le case", "le case (plurale regolare)"), ("tranne · salvo · eccetto · inoltre", "inoltre (aggiunge, non esclude)"),
          ("il preventivo · la penale · la firma · il confetto", "il confetto (non è una parola del contratto)")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Lessico", "7 min")}
{sub("A", "Unità 21–29. Metti le parole nella colonna giusta.", "2 min")}
<div class="bank" style="background:#fff">il bivio · la borsa di studio · il cavatappi · i confetti · la corona d'alloro · la cronaca · le lasagne · il nastro · la penale · il preventivo · la reception · il riassunto · il rifugio · la scadenza · gli scarponi · la tesi</div>
<table style="table-layout:fixed;margin:0"><tr>{cth}</tr><tr>{ctd}</tr></table>
{sub("B", "Dal verbo o dall'aggettivo al nome.", "2 min")}
{twocol(wbl, 3)}
<div class="two"><div>{sub("C", "Che cosa dici?", "1 min")}<ol>{mdl}</ol></div>
<div>{sub("D", "Qual è la parola diversa?", "2 min")}<ol>{odl}</ol></div></div>""",
    20, """<p>A: parole dalle unità 21–29. B: la nominalizzazione dell'unità 29. C: accettare anche <i>Cin cin!</i> e <i>Auguri!</i> D: chiedere sempre perché.</p>""")

    # Pagina 6
    dal = "".join(f'<li>{R(x.split(". ", 1)[1])}</li>' if T else '<li><div class="wline"></div></li>' for x in DETT)
    d1 = [("Marco", "Júlia, Galli vuole aprire un altro albergo, nella Toscana o nelle Marche.", "in Toscana"), ("Júlia", "Bello! Qualunque proposta fa, la ascoltiamo.", "faccia"),
          ("Marco", "Il preventivo deve essere firmare entro venerdì.", "firmato"), ("Júlia", "Allora ne parliamo oggi, senza alcun rinvio.", "")]
    d2 = [("Chiara", "Hai comprato i biglietti?", ""), ("Bruno", "Sì, ne ho comprato due: andata e ritorno.", "comprati"),
          ("Chiara", "E io sono sempre l'ultima di saperlo!", "a saperlo"), ("Bruno", "Voglio né litigare né vederti triste.", "Non voglio")]
    def dlg(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Dettato e italiano sociale", "9 min")}
{audiocard(["R3.2", "R3.3"])}
{sub("A", "Unità 21–29. Dettato. Ascolta e scrivi le frasi.", "4 min", "R3.2")}
<ol style="line-height:1.25;column-count:1">{dal}</ol>
{sub("B", "Ogni dialogo ha tre errori. Correggi. Poi ascolta e controlla.", "3 min", "R3.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogo 1: allo studio</b>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogo 2: davanti alla stazione</b>{dlg(d2)}</div></div>
{sub("C", "Fai i dialoghi con l'insegnante. Poi cambia i dettagli: un altro progetto, un altro viaggio.", "2 min")}""",
    28, """<ol><li>A: c'è una pausa dopo ogni frase; ogni frase ripassa un'unità, dalla 21 alla 29, in ordine.</li>
<li>B: dialogo 1: <i>in Toscana</i> (21), <i>qualunque</i> + congiuntivo (25), passivo (26). Dialogo 2: accordo con <i>ne</i> (23), <i>a</i> + infinito (27), <i>non… né… né</i> (28). L'audio ha le versioni corrette.</li></ol>""")

    # Pagina 7
    cd = [("21", "So parlare di un viaggio con regioni, isole e città."), ("22", "So usare i plurali irregolari (le dita, le uova, le paia)."),
          ("23", "So usare ci, ne e ce n'è."), ("24", "So mettere condizioni ed eccezioni (tranne che, a patto che)."),
          ("25", "So valutare una persona con alcun, qualunque, tale."), ("26", "So raccontare un evento con il passivo."),
          ("27", "So parlare di traguardi (il primo a, l'unico che)."), ("28", "So valutare una scelta (sia che, né… né)."),
          ("29", "So riassumere un articolo.")]
    cdr = "".join(f"<tr><td><b>Unità {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Riflessione e compiti", "5 min")}
{sub("A", "Come va? Segna una casella per ogni riga.", "2 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:17mm"></th><th>In italiano…</th><th style="width:16mm">Facile!</th><th style="width:16mm">A volte</th><th style="width:16mm">Non ancora</th></tr>{cdr}</table>
{sub("B", "I miei obiettivi. Rileggi le correzioni dei tuoi compiti: quali errori fai ancora? Scrivi due cose da migliorare.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Compiti: scrittura (150–200 parole)", "1 min")}
<p><b>Una serata da ricordare.</b> Scrivi a un amico lontano e racconta una cena o una festa con persone importanti per te:</p>
<ol style="line-height:1.4"><li>dove eravate e che cosa c'era da mangiare (<i>ce n'era per tutti, ne ho mangiati…</i>);</li><li>la notizia della serata (<i>è stato deciso…, sono stato il primo a…</i>);</li><li>due reazioni (<i>non solo… ma anche, né… né, sia che… sia che</i>);</li><li>una frase finale di riassunto (<i>in sintesi…</i>).</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Guardare con lo studente le righe «Non ancora» e decidere che cosa ripassare (il riferimento grammaticale dell'unità corrispondente). Prossima lezione: unità 31, <i>Mettersi in proprio</i> (B2 31).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("R3.1", "Le castagne di San Martino (naturale e lenta)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("R3.2", "Dettato (con una pausa dopo ogni frase)")}
<p>{" ".join(DETT)}</p>
{sub("R3.3", "Due dialoghi (versioni corrette)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 30 - Ripasso 3")
