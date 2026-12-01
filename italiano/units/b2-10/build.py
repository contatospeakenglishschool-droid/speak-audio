# Speak! Indipendenza B2 - Ripasso 1 (Unità 01-09), tutto in italiano - shared engine + Italian layer (model: b1-40)
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
_se.SERIES = "Indipendenza"
setup(band="B2 · RIPASSO 1", audio_json=os.path.join(HERE, "audio_it-b2-ripasso-1.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

# photo memory: unit order (Ripasso exception to the warm-up shuffle rule); bank alphabetical
PHOTOS = [("A", "il pane", "Unità 02"), ("B", "la stretta di mano", "Unità 03"), ("C", "il giornale", "Unità 04"), ("D", "il salvadanaio", "Unità 05"),
          ("E", "l'orecchio", "Unità 06"), ("F", "le lasagne", "Unità 07"), ("G", "la terrazza", "Unità 08"), ("H", "le chiavi", "Unità 09")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-b2-ripasso-1"]
NAMES = {"Narrator": "Narratore"}
def lines(k):
    return [(NAMES.get(n, n), t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R1.1 Conversazione"), lines("R1.3 Dialoghi")
DETT = [x.split(": ", 1)[1] for x in _r["R1.2 Dettato"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def fill(s, ans, w="14mm"):
        parts = s.split("___")
        return "".join(p + (A(ans[i], f"min-width:{w}") if i < len(ans) else "") for i, p in enumerate(parts))
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Pagina 1
    cover = cover_html(T, "LIVELLO B2 · RIPASSO 1", "Ripasso 1", "Unità 01–09 · il primo blocco del B2",
                       [("SAI FARE", "controllare che cosa hai imparato nelle unità 01–09"),
                        ("LINGUA", "ausiliari · lo compro io · condizionale · alterati · pur sapendo"),
                        ("PRONUNCIA", "dettato di frasi · allo studio e al bar")])
    b.page(f"""{sec(1, "Riscaldamento: memoria fotografica", "5 min")}
{sub("A", "Una foto per ogni unità. Scrivi la parola. Poi di' una frase con la grammatica di quell'unità.", "5 min")}
<div class="bank">le chiavi · il giornale · le lasagne · l'orecchio · il pane · il salvadanaio · la stretta di mano · la terrazza</div>
{photo_grid(T, PHOTOS)}""",
    30, """<p>Le foto A–H vengono dalle unità 02–09, in ordine (l'unità 01 torna nell'ascolto e nella grammatica). Esempi: <i>Il pane lo compro io (02). Davide è riuscito a convincere l'ingegnera (03). Secondo il giornale, l'albergo avrebbe una piscina (04). Risparmio più di quanto pensassi (05). Che io sappia, è solo una voce (06). Il mangiare insieme è sacro (07). Questa sì che è una terrazza, altro che terrazzino! (08). Pur di avere le chiavi, aspetto (09).</i></p>""", cover=cover)

    b.extra("Panoramica del ripasso · 60 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Unità</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento: memoria fotografica</td><td>5 min</td><td>02–09</td><td>1</td></tr>
<tr><td>2 Ascolto: l'aperitivo</td><td>12 min</td><td>01–09</td><td>2</td></tr>
<tr><td>3 Grammatica: ausiliari, dislocazione e frase scissa, verbi + preposizione, condizionale giornalistico</td><td>10 min</td><td>01–04</td><td>3</td></tr>
<tr><td>4 Grammatica: comparativi con frase, congiuntivo indipendente, infinito come nome, alterati, gerundio</td><td>12 min</td><td>05–09</td><td>4</td></tr>
<tr><td>5 Lessico</td><td>7 min</td><td>01–09</td><td>5</td></tr>
<tr><td>6 Dettato e italiano sociale</td><td>9 min</td><td>01–09</td><td>6</td></tr>
<tr><td>7 Riflessione e compiti</td><td>5 min</td><td>01–09</td><td>7</td></tr></table>
<div class="box"><h4>COME FUNZIONA QUESTA GUIDA</h4>Ogni pagina è uguale alla pagina del Libro dello studente con lo stesso numero. Le tue note sono nel <b>riquadro giallo</b>.
<span class="red">Le soluzioni in rosso</span> non sono nel libro dello studente. È un ripasso: non spiegare tutto di nuovo. Lo studente lavora da solo; tu correggi gli errori che tornano, anche quelli dei compiti delle unità 01–09. Il ripasso non ha la pagina di riferimento grammaticale: se serve, tornare al riferimento dell'unità.</div>
<div class="box sand"><h4>LA STORIA FINORA</h4>Febbraio 2028: comincia il cantiere di Galli (01); i turni delle pulizie in via Zamboni e la notizia: Júlia pensa di comprare casa (02). Marzo: il colloquio di Davide (03); l'articolo pieno di indiscrezioni sull'albergo (04); il budget di Júlia al Bar Giulia (05). Aprile: le voci allo studio e Galli che vuole la piscina (06); Pasqua dalla signora Rossi (07); le visite agli appartamenti, il terrazzino e il casone (08); i conti con Marco (09). Oggi, domenica 30 aprile: aperitivo al Bar Giulia. Davide ha il lavoro con l'ingegnera Rinaldi; Giulia ha scoperto che Júlia cerca casa.</div>
<div class="box"><h4>I 6 ERRORI DA CONTROLLARE</h4>1. <i>I prezzi hanno aumentato</i> → <b>sono aumentati</b> 2. <i>Il pane compro io</i> → <b>Il pane lo compro io</b> 3. <i>Pare che è arrabbiato</i> → <b>sia</b> 4. <i>più caro che pensassi</i> → <b>di quanto</b> 5. <i>Al tirare la sfoglia</i> → <b>Nel tirare</b> 6. <i>la portona</i> → <b>il portone</b></div>
<div class="box"><h4>AUDIO</h4>Traccia R1.1 Conversazione (naturale e lenta) · Traccia R1.2 Dettato di frasi · Traccia R1.3 Due dialoghi</div>""")

    # Pagina 2
    topics = [("il cantiere di Galli", True), ("l'articolo sull'albergo", True), ("il lavoro nuovo di Davide", True), ("il pranzo di Davide", True),
              ("gli appartamenti di Júlia", True), ("la banca", True), ("la signora Rossi", True), ("la tesi di Bruno", False)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Il primo giro lo offre Giulia.", "V"), ("Al palazzo di Galli il terzo piano è finito.", "V"),
          ("Secondo Marco, l'albergo apre a novembre.", "F: che lui sappia, apre sempre a settembre."), ("Davide si alza alle sette.", "F: alle sei."),
          ("L'ingegnera Rinaldi è meno esigente di quanto pensasse Davide.", "F: è più esigente."), ("È stato Bruno a insegnare a Davide a fare i panini.", "F: è stata Giulia."),
          ("Júlia chiama la banca martedì, perché lunedì è il primo maggio.", "V"), ("La signora Rossi sa già tutto.", "F: per ora non deve saperlo.")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Ascolto: l'aperitivo", "12 min")}
<p>Domenica 30 aprile, sera. Júlia, Bruno, Davide e Marco fanno l'aperitivo al Bar Giulia.</p>
{audiocard(["R1.1 · NATURAL", "R1.1 · SLOW"])}
{sub("A", "Ascolta la versione naturale. Di che cosa parlano? Segna (✓) sette argomenti. Un argomento è in più.", "3 min", "R1.1 · NATURAL")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.", "5 min")}
<ol>{tfl}</ol>
{sub("C", "Trova nella conversazione un esempio di…", "4 min")}
<table style="table-layout:fixed"><tr><td>ausiliare essere / avere (01)</td><td>{R("i prezzi sono saliti · Galli è corso in studio · il cantiere ci ha mangiato il tempo")}</td></tr>
<tr><td>dislocazione e frase scissa (02)</td><td>{R("Il primo giro lo offro io. · La piscina, la Soprintendenza non la permetterà. · È stata Giulia a insegnarmi…")}</td></tr>
<tr><td>verbi + preposizione (03)</td><td>{R("mi sono abituato ad alzarmi · ti dimentichi di pranzare")}</td></tr>
<tr><td>condizionale giornalistico, pare che (04)</td><td>{R("ci sarebbe una piscina · sarebbe slittata · Pare che tu stia cercando casa")}</td></tr>
<tr><td>comparativi con frase (05)</td><td>{R("più esigente di quanto pensassi · più in un mese che in un anno")}</td></tr>
<tr><td>congiuntivo indipendente (06)</td><td>{R("Magari succedesse più spesso! · Che io sappia…")}</td></tr>
<tr><td>infinito come nome · alterati · gerundio (07–09)</td><td>{R("il mangiare, lo stare a tavola · terrazzino, balconcino, casone, casetta · trattando, pur sapendo, pur di avere")}</td></tr></table>""",
    24, """<p>A: argomento in più = <span class="red">la tesi di Bruno</span> (oggi non se ne parla). B: lo studente corregge a voce. C: accettare anche altri esempi giusti; chiedere sempre di che unità si tratta.</p>""")

    # Pagina 3
    au = [("Il cantiere ", ["è", "ha"], "è", " cominciato a febbraio."), ("Gli operai ", ["hanno", "sono"], "hanno", " cominciato alle sette."),
          ("Marco ", ["è dovuto", "ha dovuto"], "è dovuto", " passare in Comune.")]
    aul = "".join(f"<li>{a}{ch(o, r)}{z}</li>" for a, o, r, z in au)
    dl = [("Il pane ___ compro io.", ["lo"]), ("Le chiavi ___ hai prese tu?", ["le"]), ("È stato Bruno ___ proporre i turni.", ["a"])]
    dll = "".join(f"<li>{fill(s, a, '12mm')}</li>" for s, a in dl)
    vp = [("Davide è riuscito ___ finire la tesi.", ["a"]), ("Ha deciso ___ accettare il lavoro.", ["di"]), ("Si è abituato ___ alzarsi presto.", ["ad"])]
    vpl = "".join(f"<li>{fill(s, a, '12mm')}</li>" for s, a in vp)
    cg = [("Secondo il giornale, l'albergo (avere) ___ venti camere.", ["avrebbe"]), ("Galli (spendere) ___ dieci milioni, secondo alcuni.", ["avrebbe speso"]),
          ("Pare che l'apertura (essere) ___ a novembre.", ["sia"])]
    cgl = "".join(f"<li>{fill(s, a, '22mm')}</li>" for s, a in cg)
    b.page(f"""{sec(3, "Grammatica: unità 01–04", "10 min")}
<div class="two"><div>{sub("A", "Unità 01. Essere o avere? Scegli.", "2 min")}<ol>{aul}</ol></div>
<div>{sub("B", "Unità 02. Il pronome o la preposizione.", "2 min")}<ol>{dll}</ol></div></div>
<div class="two"><div>{sub("C", "Unità 03. Verbi + preposizione.", "3 min")}<ol>{vpl}</ol></div>
<div>{sub("D", "Unità 04. Il condizionale delle notizie e pare che.", "3 min")}<ol>{cgl}</ol></div></div>""",
    26, """<p>A: <i>cominciare</i> con essere se non c'è l'oggetto (<i>il cantiere è cominciato</i>), con avere se c'è o se il soggetto è chi agisce; con i modali l'ausiliare dell'infinito (<i>è dovuto passare</i>). B: dislocazione a sinistra con il pronome; participio accordato (<i>le hai prese</i>); frase scissa <i>è stato… a</i> + infinito. C: <i>riuscire a, decidere di, abituarsi a</i>. D: condizionale presente o passato per le notizie non confermate; <i>pare che</i> + congiuntivo.</p>""")

    # Pagina 4
    cp = [("Bologna è più cara di quanto (io, pensare) ___.", ["pensassi"]), ("La vita costa sempre ___ cara.", ["più"]), ("Più aspetto, ___ spendo.", ["più"])]
    cpl = "".join(f"<li>{fill(s, a, '16mm')}</li>" for s, a in cp)
    ci = [("", ["Che io sappia", "Che io so"], "Che io sappia", ", lo studio non è in vendita."), ("", ["Magari fosse", "Magari è"], "Magari fosse", " vero! (desiderio)"),
          ("", ["Vada", "Va"], "Vada", " come vada!")]
    cil = "".join(f"<li>{a}{ch(o, r)}{z}</li>" for a, o, r, z in ci)
    inf = [("___ stare insieme è importante.", ["Lo"]), ("___ tirare la sfoglia ci vuole pazienza.", ["Nel"]), ("Col passare ___ anni è diventato facile.", ["degli"])]
    infl = "".join(f"<li>{fill(s, a, '12mm')}</li>" for s, a in inf)
    ag = [("Una casa piccola e carina: una ___.", ["casetta"]), ("La porta grande del palazzo: il ___.", ["portone"]),
          ("___ (sapere) che è caro, lo compro.", ["Pur sapendo"]), ("___ avere la terrazza, rinuncio al secondo bagno.", ["Pur di"])]
    agl = "".join(f"<li>{fill(s, a, '20mm')}</li>" for s, a in ag)
    mk = [("I prezzi hanno aumentato.", "I prezzi sono aumentati."), ("Il pane compro io.", "Il pane lo compro io."),
          ("Pare che Galli è arrabbiato.", "Pare che Galli sia arrabbiato."), ("È più caro che pensassi.", "È più caro di quanto pensassi."),
          ("Al tirare la sfoglia, ci vuole pazienza.", "Nel tirare la sfoglia ci vuole pazienza."), ("La portona del palazzo è chiusa.", "Il portone del palazzo è chiuso.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammatica: unità 05–09", "12 min")}
<div class="two"><div>{sub("A", "Unità 05. Comparativi con frase.", "2 min")}<ol>{cpl}</ol>{sub("B", "Unità 06. Scegli.", "1 min")}<ol>{cil}</ol></div>
<div>{sub("C", "Unità 07. L'infinito come nome.", "2 min")}<ol>{infl}</ol>{sub("D", "Unità 08 e 09. Alterati e gerundio.", "3 min")}<ol>{agl}</ol></div></div>
{sub("E", "Unità 01–09. Correggi gli errori.", "3 min")}
<ol style="column-count:2">{mkl}</ol>""",
    26, """<p>A: <i>più di quanto</i> + congiuntivo; <i>sempre più</i>; <i>più…, più…</i>. B: <i>che io sappia</i>; <i>magari</i> + congiuntivo imperfetto = desiderio; <i>vada come vada</i>. C: <i>lo</i> davanti a <i>st-</i>; <i>nel</i> + infinito; <i>col passare di</i>. D: <i>casetta</i>; <i>il portone</i> (maschile); <i>pur</i> + gerundio; <i>pur di</i> + infinito. E: unità 01, 02, 04, 05, 07, 08.</p>""")

    # Pagina 5
    cats = [("Lavoro e cantiere", "l'impalcatura · il permesso · il colloquio · il curriculum"), ("Notizie e voci", "l'indiscrezione · la rettifica · la smentita · il pettegolezzo"),
            ("Cibo e feste", "la sfoglia · la colomba · il mattarello · Pasquetta"), ("Casa e soldi", "l'anticipo · il mutuo · la rata · la tredicesima")]
    cth = "".join(f"<th>{c}</th>" for c, _ in cats)
    ctd = "".join(f"<td style='height:15mm;vertical-align:top'>{R(w) if T else ''}</td>" for _, w in cats)
    wb = [("costruire", "la costruzione"), ("vendere", "la vendita"), ("decidere", "la decisione"), ("aumentare", "l'aumento"),
          ("trattare", "la trattativa"), ("risparmiare", "il risparmio")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:26mm")}</li>' for i, (v, n) in enumerate(wb)]
    md = [("Speri una cosa quasi impossibile:", "Magari!"), ("Non sei sicuro, ma credi di no:", "Che io sappia, no."),
          ("Accetti il rischio, succeda quello che succeda:", "Vada come vada!"), ("Proponi una possibilità:", "Volendo, si può.")]
    mdl = "".join(f"<li>{a} {A(x, 'min-width:30mm')}</li>" for a, x in md)
    od = [("l'anticipo · il mutuo · la rata · la sfoglia", "la sfoglia (non è una parola dei soldi)"), ("terrazzino · casetta · rubinetto · balconcino", "rubinetto (falso alterato)"),
          ("pur sapendo · volendo · avendo messo · andato", "andato (non è un gerundio)")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Lessico", "7 min")}
{sub("A", "Unità 01–09. Metti le parole nella colonna giusta.", "2 min")}
<div class="bank" style="background:#fff">l'anticipo · la colomba · il colloquio · il curriculum · l'impalcatura · l'indiscrezione · il mattarello · il mutuo · Pasquetta · il permesso · il pettegolezzo · la rata · la rettifica · la sfoglia · la smentita · la tredicesima</div>
<table style="table-layout:fixed;margin:0"><tr>{cth}</tr><tr>{ctd}</tr></table>
{sub("B", "Costruisci le parole. Dal verbo al nome.", "2 min")}
{twocol(wbl, 3)}
<div class="two"><div>{sub("C", "Unità 06 e 09. Che cosa dici?", "1 min")}<ol>{mdl}</ol></div>
<div>{sub("D", "Qual è la parola diversa?", "2 min")}<ol>{odl}</ol></div></div>""",
    20, """<p>A: parole dalle unità 01–09 (<i>smentita</i> e <i>pettegolezzo</i> sono nuove ma trasparenti: farle indovinare dal contesto). B: la nominalizzazione dell'unità 07. C: espressioni delle unità 06 e 09. D: chiedere sempre perché.</p>""")

    # Pagina 6
    dal = "".join(f'<li>{R(x.split(". ", 1)[1])}</li>' if T else '<li><div class="wline"></div></li>' for x in DETT)
    d1 = [("Marco", "Júlia, il preventivo per Galli hai mandato?", "l'hai mandato"), ("Júlia", "Sì, l'ho mandato stamattina. Il cantiere ha cominciato in ritardo, e lui vuole sapere perché.", "è cominciato"),
          ("Marco", "Pare che è di nuovo arrabbiato per l'articolo.", "sia"), ("Júlia", "Che io sappia, l'articolo non l'abbiamo scritto noi!", "")]
    d2 = [("Giulia", "Davide, ti sei abituato di alzarti presto?", "ad alzarti"), ("Davide", "Sì, ormai mi alzo alle sei. Il lavoro però è più faticoso che pensassi.", "di quanto"),
          ("Giulia", "Se vuoi, ogni mattina ti preparo un caffè da portare via.", ""), ("Davide", "Grazie! Pur di non arrivo tardi, lo bevo anche per strada.", "arrivare")]
    def dlg(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Dettato e italiano sociale", "9 min")}
{audiocard(["R1.2", "R1.3"])}
{sub("A", "Unità 01–09. Dettato. Ascolta e scrivi le frasi.", "4 min", "R1.2")}
<ol style="line-height:1.25;column-count:1">{dal}</ol>
{sub("B", "Ogni dialogo ha tre errori. Correggi. Poi ascolta e controlla.", "3 min", "R1.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogo 1: allo studio</b>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogo 2: al bar</b>{dlg(d2)}</div></div>
{sub("C", "Fai i dialoghi con l'insegnante. Poi cambia i dettagli: un altro cliente, un'altra notizia.", "2 min")}""",
    28, """<ol><li>A: c'è una pausa dopo ogni frase; ogni frase ripassa un'unità, dalla 01 alla 09, in ordine.</li>
<li>B: dialogo 1: dislocazione con il pronome (02), <i>il cantiere è cominciato</i> (01), <i>pare che</i> + congiuntivo (04). Dialogo 2: <i>abituarsi a</i> (03), <i>più… di quanto</i> (05), <i>pur di</i> + infinito (09). L'audio ha le versioni corrette.</li></ol>""")

    # Pagina 7
    cd = [("01", "So raccontare l'inizio di un lavoro scegliendo l'ausiliare giusto."), ("02", "So mettere in evidenza chi fa che cosa (il pane lo compro io, è stato… a)."),
          ("03", "So presentarmi a un colloquio con i verbi e le preposizioni giuste."), ("04", "So capire e riferire notizie non confermate (avrebbe, pare che)."),
          ("05", "So confrontare costi e aspettative (più di quanto pensassi)."), ("06", "So parlare di voci e desideri (che io sappia, magari)."),
          ("07", "So parlare del cibo e della mia identità (il mangiare, lo stare insieme)."), ("08", "So descrivere una casa con gli alterati."),
          ("09", "So valutare una scelta importante (volendo, pur sapendo, pur di).")]
    cdr = "".join(f"<tr><td><b>Unità {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Riflessione e compiti", "5 min")}
{sub("A", "Come va? Segna una casella per ogni riga.", "2 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:17mm"></th><th>In italiano…</th><th style="width:16mm">Facile!</th><th style="width:16mm">A volte</th><th style="width:16mm">Non ancora</th></tr>{cdr}</table>
{sub("B", "I miei obiettivi. Rileggi le correzioni dei tuoi compiti: quali errori fai ancora? Scrivi due cose da migliorare.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Compiti: scrittura (150–200 parole)", "1 min")}
<p><b>Le mie novità.</b> Scrivi una mail a un amico italiano che non senti da qualche mese e raccontagli le novità:</p>
<ol style="line-height:1.4"><li>una voce o una notizia che hai sentito (<i>pare che, secondo…, avrebbe</i>);</li><li>una cosa che è costata più (o meno) di quanto pensassi;</li><li>un'abitudine che hai preso o perso (<i>il mangiare, lo stare…</i>; <i>mi sono abituato a…</i>);</li><li>un progetto o un sogno: <i>pur sapendo che…, pur di…, volendo…</i></li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Guardare con lo studente le righe «Non ancora» e decidere che cosa ripassare (il riferimento grammaticale dell'unità corrispondente). Prossima lezione: unità 11, <i>Il mutuo</i> (Júlia in banca; periodo ipotetico misto, qualora, nel caso che).</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("R1.1", "L'aperitivo (naturale e lenta)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("R1.2", "Dettato (con una pausa dopo ogni frase)")}
<p>{" ".join(DETT)}</p>
{sub("R1.3", "Due dialoghi (versioni corrette)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 10 - Ripasso 1")
