# Speak! Indipendenza B2 - Ripasso 4 (Unità 31-39), tutto in italiano - shared engine + Italian layer (model: b2-20)
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
_se.SERIES = "Indipendenza"
setup(band="B2 · RIPASSO 4", audio_json=os.path.join(HERE, "audio_it-b2-ripasso-4.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

# photo memory: unit order (Ripasso exception to the warm-up shuffle rule); bank alphabetical
PHOTOS = [("A", "le torri", "Unità 32"), ("B", "la bilancia", "Unità 33"), ("C", "il microfono", "Unità 34"), ("D", "il dizionario", "Unità 35"),
          ("E", "la lettera", "Unità 36"), ("F", "il regalo", "Unità 37"), ("G", "il brindisi", "Unità 38"), ("H", "il diario", "Unità 39")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-b2-ripasso-4"]
NAMES = {"Narrator": "Narratore"}
def lines(k):
    return [(NAMES.get(n, n), t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R4.1 Conversazione"), lines("R4.3 Dialoghi")
DETT = [x.split(": ", 1)[1] for x in _r["R4.2 Dettato"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def fill(s, ans, w="14mm"):
        parts = s.split("___")
        return "".join(p + (A(ans[i], f"min-width:{w}") if i < len(ans) else "") for i, p in enumerate(parts))
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Pagina 1
    cover = cover_html(T, "LIVELLO B2 · RIPASSO 4", "Ripasso 4", "Unità 31–39 · l'ultimo blocco del B2",
                       [("SAI FARE", "controllare che cosa hai imparato nelle unità 31–39"),
                        ("LINGUA", "ce la faccio · e se… · per quanto · ha detto che · che sia"),
                        ("PRONUNCIA", "dettato di frasi · allo studio e a casa")])
    b.page(f"""{sec(1, "Riscaldamento: memoria fotografica", "5 min")}
{sub("A", "Una foto per ogni unità. Scrivi la parola. Poi di' una frase con la grammatica di quell'unità.", "5 min")}
<div class="bank">la bilancia · il brindisi · il diario · il dizionario · la lettera · il microfono · il regalo · le torri</div>
{photo_grid(T, PHOTOS)}""",
    30, """<p>Le foto A–H vengono dalle unità 32–39, in ordine (l'unità 31 torna nell'ascolto e nella grammatica). Esempi: <i>E se salissimo sulle torri? (32). Per quanto la bilancia sia in equilibrio, decido (33). Vorrei soffermarmi su un punto (34). In realtà il dizionario non basta (35). Ha scritto che sarebbe venuta (36). Che lo apra pure (37). Vi invito a brindare (38). Se non avessi tenuto un diario, avrei dimenticato tutto (39).</i></p>""", cover=cover)

    b.extra("Panoramica del ripasso · 60 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Unità</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento: memoria fotografica</td><td>5 min</td><td>32–39</td><td>1</td></tr>
<tr><td>2 Ascolto: sulla terrazza</td><td>12 min</td><td>31–39</td><td>2</td></tr>
<tr><td>3 Grammatica: verbi pronominali, proposte, concessive, registro formale, collocazioni</td><td>12 min</td><td>31–35</td><td>3</td></tr>
<tr><td>4 Grammatica: discorso indiretto, esortativo, connettivi, ipotesi</td><td>10 min</td><td>36–39</td><td>4</td></tr>
<tr><td>5 Lessico</td><td>7 min</td><td>31–39</td><td>5</td></tr>
<tr><td>6 Dettato e italiano sociale</td><td>9 min</td><td>31–39</td><td>6</td></tr>
<tr><td>7 Riflessione e compiti</td><td>5 min</td><td>31–39</td><td>7</td></tr></table>
<div class="box"><h4>COME FUNZIONA QUESTA GUIDA</h4>Ogni pagina è uguale alla pagina del Libro dello studente con lo stesso numero. Le tue note sono nel <b>riquadro giallo</b>.
<span class="red">Le soluzioni in rosso</span> non sono nel libro dello studente. È l'ultimo ripasso del B2: lo studente lavora da solo; tu correggi gli errori che tornano. Se serve, tornare al riferimento grammaticale dell'unità.</div>
<div class="box sand"><h4>LA STORIA FINORA</h4>Novembre 2028: Marco vuole uno studio suo (31) e propone la società (32); Júlia valuta e accetta (33). Dicembre: il convegno (34), il quaderno di Davide (35), la lettera di Lúcia (36), il pranzo dalla signora Rossi (37). Aprile 2029: si inaugura lo Studio Ponte (38). Dicembre 2029: Júlia decide di restare (39). Oggi, sabato 11 maggio 2030: <b>i genitori sono a Bologna</b>, sulla terrazza.</div>
<div class="box"><h4>I 6 ERRORI DA CONTROLLARE</h4>1. <i>non posso più</i> (= sfinimento) → <b>non ce la faccio più</b> 2. <i>per quanto è caro</i> → <b>per quanto sia caro</b> 3. <i>ha parlato che</i> → <b>ha detto che</b> 4. <i>disse che verrebbe</i> → <b>sarebbe venuto</b> 5. <i>che entra</i> → <b>che entri</b> 6. <i>se andrei</i> → <b>se andassi</b></div>
<div class="box"><h4>LA REALTÀ ITALIANA</h4>In <b>maggio</b> a Bologna si sta bene all'aperto: terrazze e cortili si riempiono. Con i genitori degli amici si comincia spesso con il <b>Lei</b>, finché non propongono il <b>tu</b>.</div>
<div class="box"><h4>AUDIO</h4>Traccia R4.1 Conversazione (naturale e lenta) · Traccia R4.2 Dettato di frasi · Traccia R4.3 Due dialoghi</div>""")

    # Pagina 2
    topics = [("le lasagne", True), ("le scale", True), ("il lavoro dello studio", True), ("una sede in Brasile", True),
              ("il portoghese di Marco", True), ("il brindisi di Roberto", True), ("la sfoglia", True), ("il matrimonio di Marco", False)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("La signora Rossi ha portato un dolce.", "F: le lasagne."), ("Roberto è salito senza nessuna fatica.", "F: a malapena."),
          ("Lo studio ora ha quattro clienti.", "V"), ("Il primo anno è stato facile.", "F: non è stato facile."),
          ("Bruno propone una sede a Belo Horizonte.", "V"), ("Marco non vuole imparare il portoghese.", "F: lo vuole imparare."),
          ("Roberto fa un piccolo discorso.", "V"), ("Júlia è commossa.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Ascolto: sulla terrazza", "12 min")}
<p>Sabato 11 maggio 2030. Sulla terrazza di Júlia, con Lúcia, Roberto, Bruno, Marco e la signora Rossi.</p>
{audiocard(["R4.1 · NATURAL", "R4.1 · SLOW"])}
{sub("A", "Ascolta la versione naturale. Di che cosa parlano? Segna (✓) sette argomenti. Un argomento è in più.", "3 min", "R4.1 · NATURAL")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.", "5 min")}
<ol>{tfl}</ol>
{sub("C", "Trova nella conversazione un esempio di…", "4 min")}
<table style="table-layout:fixed"><tr><td>verbi pronominali, proposte (31–32)</td><td>{R("ce l'avete fatta · e se aprissimo…?")}</td></tr>
<tr><td>concessive (33)</td><td>{R("per quanto mi dispiaccia")}</td></tr>
<tr><td>registro formale, collocazioni (34–35)</td><td>{R("vorrei soltanto · dare del tu · attualmente")}</td></tr>
<tr><td>discorso indiretto (36)</td><td>{R("ci ha scritto che non avrebbe mai imparato")}</td></tr>
<tr><td>esortativo, proverbi (37)</td><td>{R("si accomodino · che si siedano · chi la fa l'aspetti")}</td></tr>
<tr><td>connettivi (38)</td><td>{R("innanzitutto · tuttavia")}</td></tr>
<tr><td>ipotesi al passato (39)</td><td>{R("se non ti avessimo lasciata partire…")}</td></tr></table>""",
    24, """<p>A: argomento in più = <span class="red">il matrimonio di Marco</span>. B: lo studente corregge a voce. C: accettare anche altri esempi giusti; chiedere sempre di che unità si tratta.</p>""")

    # Pagina 3
    def ol(rows, w): return "".join(f"<li>{fill(s, a, w)}</li>" for s, a in rows)
    def cl(rows): return "".join(f"<li>{a}{ch(o, r)}{z}</li>" for a, o, r, z in rows)
    ge = ol([("Che fatica! Non ___ (farcela, io) più.", ["ce la faccio"]), ("In cucina ___ (cavarsela, io) bene.", ["me la cavo"]), ("___ (sentirsela, tu) di parlare in pubblico?", ["Te la senti"])], "22mm")
    pl = ol([("E se ___ (partire, noi) a giugno?", ["partissimo"]), ("Che ne diresti ___ cenare fuori?", ["di"]), ("Per quanto ___ (essere) tardi, resto.", ["sia"])], "22mm")
    cn = ol([("___ (volere, io) soffermarmi su un punto.", ["Vorrei"]), ("Malgrado ___ (avere, io) paura, ci sto.", ["abbia"]), ("Pur ___ (essere) stanco, continua.", ["essendo"])], "20mm")
    ec = cl([("Posso ", ["fare", "chiedere"], "fare", " una domanda?"), ("Ho ", ["preso", "fatto"], "preso", " una decisione."),
             ("Non è vero: ", ["in realtà", "attualmente"], "in realtà", ", è il contrario."), ("Domani ", ["do", "faccio"], "do", " un esame.")])
    b.page(f"""{sec(3, "Grammatica: unità 31–35", "12 min")}
<div class="two"><div>{sub("A", "Unità 31. Verbi pronominali.", "3 min")}<ol>{ge}</ol></div>
<div>{sub("B", "Unità 32 e 33. Completa.", "3 min")}<ol>{pl}</ol></div></div>
<div class="two"><div>{sub("C", "Unità 33 e 34. Completa.", "3 min")}<ol>{cn}</ol></div>
<div>{sub("D", "Unità 35. Scegli.", "3 min")}<ol>{ec}</ol></div></div>""",
    26, """<p>A: il participio e la persona cambiano il pronome (<i>me la, te la</i>). B: <i>e se</i> + congiuntivo imperfetto; <i>per quanto</i> + congiuntivo. C: condizionale di attenuazione; <i>malgrado</i> + congiuntivo; <i>pur</i> + gerundio. D: collocazioni con <i>fare, prendere, dare</i>.</p>""")

    # Pagina 4
    pa = ol([("«Verrò domani.» → Ha detto che ___ il giorno dopo.", ["sarebbe venuto"]), ("«Chiamami!» → Mi ha detto ___.", ["di chiamarlo"]),
             ("«Hai fame?» → Ha chiesto se ___ fame.", ["avessi"])], "28mm")
    pr = ol([("Signora, si ___ (accomodare).", ["accomodi"]), ("Che ___ (essere) una bella serata!", ["sia"]),
             ("A caval donato non si ___ in bocca.", ["guarda"])], "26mm")
    co = cl([("È costato molto; ", ["tuttavia", "infatti"], "tuttavia", ", ne è valsa la pena."), ("I colleghi senza ", ["i quali", "che"], "i quali", " non sarei qui."),
             ("", ["Innanzitutto", "Infine"], "Innanzitutto", ", buonasera a tutti.")])
    nm = ol([("Se me ne ___ (andare), mi mancherebbe tutto.", ["andassi"]), ("Se non fossi venuta, non ti ___ (conoscere).", ["avrei conosciuto"]),
             ("Abito qui ___ cinque anni.", ["da"])], "26mm")
    mk = [("Non posso più!", "Non ce la faccio più!"), ("Per quanto è caro, lo compro.", "Per quanto sia caro, lo compro."),
          ("Ha parlato che era stanco.", "Ha detto che era stanco."), ("Disse che verrebbe.", "Disse che sarebbe venuto."),
          ("Che entra pure!", "Che entri pure!"), ("Se andrei via…", "Se andassi via…")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammatica: unità 36–39", "10 min")}
<div class="two"><div>{sub("A", "Unità 36. Il discorso indiretto.", "2 min")}<ol>{pa}</ol>{sub("B", "Unità 38. Scegli.", "1 min")}<ol>{co}</ol></div>
<div>{sub("C", "Unità 37. Inviti, auguri, proverbi.", "2 min")}<ol>{pr}</ol>{sub("D", "Unità 39. Ipotesi e tempo.", "2 min")}<ol>{nm}</ol></div></div>
{sub("E", "Unità 31–39. Correggi gli errori.", "3 min")}
<ol style="column-count:2">{mkl}</ol>""",
    26, """<p>A: futuro → condizionale passato; imperativo → <i>di</i> + infinito; domanda → <i>se</i> + congiuntivo. B: <i>tuttavia</i> oppone. C: con il <i>Lei</i> il pronome va prima del verbo. D: <i>se</i> + congiuntivo, mai il condizionale. E: unità 31, 33, 36, 36, 37, 39.</p>""")

    # Pagina 5
    cats = [("Lavoro", "lo studio · il cliente · il modulo · la sede"), ("Occasioni", "il brindisi · l'inaugurazione · il pensiero · gli ospiti"),
            ("Parole", "il dizionario · la figuraccia · la pretesa · il proverbio"), ("Famiglia", "la distanza · la lettera · la valigia · il diario")]
    cth = "".join(f"<th>{c}</th>" for c, _ in cats)
    ctd = "".join(f"<td style='height:15mm;vertical-align:top'>{R(w) if T else ''}</td>" for _, w in cats)
    wb = [("inaugurare", "l'inaugurazione"), ("proporre", "la proposta"), ("decidere", "la decisione"), ("partire", "la partenza"),
          ("preoccuparsi", "la preoccupazione"), ("brindare", "il brindisi")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:26mm")}</li>' for i, (v, n) in enumerate(wb)]
    md = [("Arrivano degli ospiti:", "Si accomodino!"), ("Ti portano un regalo:", "Non doveva disturbarsi!"),
          ("Prima di bere insieme:", "Alla salute!"), ("Hai fatto un errore buffo:", "Che figuraccia!")]
    mdl = "".join(f"<li>{a} {A(x, 'min-width:30mm')}</li>" for a, x in md)
    od = [("innanzitutto · inoltre · infine · panettone", "panettone (non è un connettivo)"), ("malgrado · nonostante · per quanto · infatti", "infatti (spiega, non concede)"),
          ("fare una foto · fare una domanda · fare colazione · fare una decisione", "fare una decisione (si dice «prendere»)")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Lessico", "7 min")}
{sub("A", "Unità 31–39. Metti le parole nella colonna giusta.", "2 min")}
<div class="bank" style="background:#fff">il brindisi · il cliente · il diario · la distanza · il dizionario · la figuraccia · l'inaugurazione · la lettera · il modulo · gli ospiti · il pensiero · la pretesa · il proverbio · la sede · lo studio · la valigia</div>
<table style="table-layout:fixed;margin:0"><tr>{cth}</tr><tr>{ctd}</tr></table>
{sub("B", "Dal verbo al nome.", "2 min")}
{twocol(wbl, 3)}
<div class="two"><div>{sub("C", "Che cosa dici?", "1 min")}<ol>{mdl}</ol></div>
<div>{sub("D", "Qual è l'intruso?", "2 min")}<ol>{odl}</ol></div></div>""",
    20, """<p>A: parole dalle unità 31–39. B: nomi d'azione. C: accettare anche <i>Cin cin!</i> e <i>Che gentile pensiero!</i> D: chiedere sempre perché.</p>""")

    # Pagina 6
    dal = "".join(f'<li>{R(x.split(". ", 1)[1])}</li>' if T else '<li><div class="wline"></div></li>' for x in DETT)
    d1 = [("Marco", "Il nuovo cliente vorrebbe vederci lunedì. Ce la fa tu?", "Ce la fai"), ("Júlia", "Credo di sì. E se prepariamo due proposte?", "preparassimo"),
          ("Marco", "Buona idea. Per quanto è tardi, comincio subito.", "sia"), ("Júlia", "Poi ti do una mano.", "")]
    d2 = [("Bruno", "La mamma ha parlato che sarebbe passata domani.", "ha detto"), ("Signora Rossi", "Che passa pure, la porta è aperta.", "passi"),
          ("Bruno", "Mi ha chiesto se facesse ancora freddo.", ""), ("Signora Rossi", "Dille per portare una giacca.", "di portare")]
    def dlg(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Dettato e italiano sociale", "9 min")}
{audiocard(["R4.2", "R4.3"])}
{sub("A", "Unità 31–39. Dettato. Ascolta e scrivi le frasi.", "4 min", "R4.2")}
<ol style="line-height:1.25;column-count:1">{dal}</ol>
{sub("B", "Ogni dialogo ha tre errori. Correggi. Poi ascolta e controlla.", "3 min", "R4.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogo 1: allo studio</b>{dlg(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogo 2: dalla signora Rossi</b>{dlg(d2)}</div></div>
{sub("C", "Fai i dialoghi con l'insegnante. Poi cambia i dettagli: un altro cliente, un altro ospite.", "2 min")}""",
    28, """<ol><li>A: c'è una pausa dopo ogni frase; ogni frase ripassa un'unità, dalla 31 alla 39, in ordine.</li>
<li>B: dialogo 1: <i>ce la fai</i> (31), <i>e se</i> + congiuntivo (32), <i>per quanto</i> + congiuntivo (33). Dialogo 2: <i>ha detto che</i> (36), esortativo (37), <i>di</i> + infinito (36). L'audio ha le versioni corrette.</li></ol>""")

    # Pagina 7
    cd = [("31", "So dire che ce la faccio o me la cavo."), ("32", "So proporre e controproporre (e se…, che ne diresti di…)."),
          ("33", "So concedere un'obiezione (per quanto, malgrado, pur)."), ("34", "So presentare un tema in modo formale."),
          ("35", "So evitare i falsi amici."), ("36", "So riferire le parole di un altro."),
          ("37", "So invitare e fare auguri."), ("38", "So fare un breve discorso."), ("39", "So raccontare e difendere una scelta.")]
    cdr = "".join(f"<tr><td><b>Unità {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Riflessione e compiti", "5 min")}
{sub("A", "Come va? Segna una casella per ogni riga.", "2 min")}
<table class="ck" style="font-size:8.4pt"><tr><th style="width:17mm"></th><th>In italiano…</th><th style="width:16mm">Facile!</th><th style="width:16mm">A volte</th><th style="width:16mm">Non ancora</th></tr>{cdr}</table>
{sub("B", "I miei obiettivi. Rileggi le correzioni dei tuoi compiti: quali errori fai ancora? Scrivi due cose da migliorare.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Compiti: scrittura (150–200 parole)", "1 min")}
<p><b>Il mio percorso in italiano.</b> Scrivi a Júlia e racconta il tuo B2:</p>
<ol style="line-height:1.4"><li>da quanto tempo studi e perché (<i>studio da…</i>);</li><li>una difficoltà che hai superato (<i>per quanto fosse difficile, ce l'ho fatta</i>);</li><li>un consiglio che ti hanno dato (<i>mi hanno detto di…</i>);</li><li>un augurio per il futuro (<i>che sia…</i>).</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Guardare con lo studente le righe «Non ancora» e decidere che cosa ripassare (il riferimento grammaticale dell'unità corrispondente). È la fine del B2 Indipendenza: festeggiare i risultati e parlare degli obiettivi per il C1.</p>""")

    b.extra("Trascrizioni audio", f"""
{sub("R4.1", "Sulla terrazza (naturale e lenta)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("R4.2", "Dettato (con una pausa dopo ogni frase)")}
<p>{" ".join(DETT)}</p>
{sub("R4.3", "Due dialoghi (versioni corrette)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 40 - Ripasso 4")
