# Speak! Ponte (Italian A2+): Riferimento grammaticale pages, one function per topic, page(b) style
# (modelled on engine/grammar_ref.py of the English line). Each function adds one SB/TB page to a Book.


def _h(t):
    return f'<h4 style="color:#0f4a5a;margin:1.4mm 0 .5mm">{t}</h4>'


def _tbl(head, rows, size="8.8pt", widths=None):
    w = widths or [None] * len(head)
    th = "".join(f'<th{f" style=\'width:{x}\'" if x else ""}>{h}</th>' for h, x in zip(head, w))
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table style="table-layout:fixed;margin-top:0;font-size:{size}"><tr>{th}</tr>{tr}</table>'


def _dont(items):
    return '<div class="box sand" style="margin-top:1.5mm"><h4>NON DIRE</h4>' + " · ".join(f"<s>{a}</s> → {b}" for a, b in items) + "</div>"


def pronomi_indiretti(b):
    """A2 Ponte 01: i pronomi indiretti atoni e tonici, posizione, diretto o indiretto."""
    forms = [("io", "<b>mi</b>", "<b>a me</b>", "Come <b>mi</b> sta? · <b>A me</b> piace il blu."),
             ("tu", "<b>ti</b>", "<b>a te</b>", "Il blu <b>ti</b> sta benissimo!"),
             ("lui", "<b>gli</b>", "<b>a lui</b>", "<b>Gli</b> ho comprato una camicia. (a Bruno)"),
             ("lei", "<b>le</b>", "<b>a lei</b>", "<b>Le</b> scrivo un messaggio. (a Sara)"),
             ("Lei (formale)", "<b>Le</b>", "<b>a Lei</b>", "Signora, <b>Le</b> piace questo vestito?"),
             ("noi", "<b>ci</b>", "<b>a noi</b>", "<b>Ci</b> hanno mandato l'invito."),
             ("voi", "<b>vi</b>", "<b>a voi</b>", "<b>Vi</b> telefono domani."),
             ("loro", "<b>gli</b>", "<b>a loro</b>", "<b>Gli</b> regaliamo un buono. (a Luca e Sara)")]
    dir_ind = [("Chiamo <b>Bruno</b>. → <b>Lo</b> chiamo.", "Telefono <b>a Bruno</b>. → <b>Gli</b> telefono."),
               ("Vedo <b>Giulia</b>. → <b>La</b> vedo.", "Scrivo <b>a Giulia</b>. → <b>Le</b> scrivo."),
               ("Prendo <b>il vestito</b>. → <b>Lo</b> prendo.", "Regalo il vestito <b>a Júlia</b>. → <b>Le</b> regalo il vestito.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i pronomi indiretti", "")}
<div class="box" style="margin-top:0"><h4>CHE COSA SONO?</h4>Il pronome indiretto risponde alla domanda <b>a chi?</b> e sostituisce <b>a + persona</b>: <i>Regalo una cravatta <b>a Bruno</b>.</i> → <i><b>Gli</b> regalo una cravatta.</i> Così non ripetiamo il nome della persona.</div>
{_h("1. LA FORMA: ATONO E TONICO")}
{_tbl(["persona", "atono", "tonico", "esempio"], forms, "8.6pt", ["24mm", "17mm", "19mm", None])}
<p class="small" style="margin:.6mm 0">Per <i>loro</i> nella lingua di tutti i giorni si usa <b>gli</b>; nello scritto formale anche <i>loro</i> dopo il verbo (<i>Regaliamo <b>loro</b> un buono</i>).</p>
{_h("2. I VERBI CON A + PERSONA")}
<p style="margin:0 0 .5mm;font-size:8.8pt"><b>piacere · stare bene / male · regalare · dare · dire · telefonare · scrivere · chiedere · rispondere · prestare · mandare · portare</b> (qualcosa <b>a</b> qualcuno)</p>
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. DOVE VA L'ATONO?</b><br><b>prima del verbo</b>: <i>Gli telefono.</i> · con <i>non</i>: <i>Non gli telefono.</i><br>passato prossimo: <b>prima dell'ausiliare</b>, il participio non cambia: <i>Le ho regalato un libro.</i><br>con <i>potere, dovere, volere</i>: <i>Gli puoi prestare…?</i> = <i>Puoi prestar<b>gli</b>…?</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. ATONO O TONICO?</b><br>di solito l'<b>atono</b>: <i>Mi piace.</i><br>il <b>tonico</b> per il contrasto, con <i>anche / neanche</i> e da solo:<br><i>A Bruno le cravatte non piacciono, <b>a me</b> sì!</i><br><i>Anche <b>a te</b>? — A chi piace il verde? — <b>A me!</b></i></div></div>
{_h("5. DIRETTO O INDIRETTO?")}
{_tbl(["diretto: lo, la, li, le (chi? che cosa?)", "indiretto: gli, le (a chi?)"], dir_ind, "8.6pt")}
<p class="small" style="margin:.6mm 0">Attenzione: <b>telefonare a</b> vuole l'indiretto; <b>chiamare</b> vuole il diretto: <i>Gli telefono = Lo chiamo.</i></p>
{_dont([("Lo telefono stasera.", "<b>Gli</b> telefono stasera."), ("A Giulia gli piace il blu.", "A Giulia piace il blu. / <b>Le</b> piace il blu."),
        ("Gli piace (a Sara).", "<b>Le</b> piace."), ("Ti sta bene a te.", "<b>Ti</b> sta bene. / <b>A te</b> sta bene."), ("Ho gli comprato…", "<b>Gli</b> ho comprato…")])}""",
    16, """<p>Domanda chiave: <b>a chi?</b> Persona con <i>a</i> → indiretto. <i>A me mi piace</i> si sente nel parlato, ma è da evitare. <i>Glielo, me lo</i> arrivano più avanti.</p>""")


_LINEA_IMPF = """<svg viewBox="0 0 520 64" width="100%" height="15mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<line x1="20" y1="34" x2="500" y2="34" stroke="#77acb5" stroke-width="2"/><polygon points="500,34 490,29 490,39" fill="#77acb5"/>
<text x="20" y="58" font-size="11" fill="#7d858a">PASSATO</text><text x="448" y="58" font-size="11" fill="#7d858a">OGGI</text>
<line x1="456" y1="18" x2="456" y2="50" stroke="#176074" stroke-width="2"/>
<rect x="70" y="27" width="240" height="14" rx="3" fill="#cbbca0" opacity=".75"/>
<text x="74" y="16" font-size="11" fill="#9a7b4f" font-weight="700">imperfetto: com'era? che cosa si faceva di solito?</text>
<circle cx="380" cy="34" r="7" fill="#176074"/><text x="336" y="58" font-size="11" fill="#176074" font-weight="700">passato prossimo: un fatto</text></svg>"""


def imperfetto(b):
    """A2 Ponte 02: l'imperfetto (forme, irregolari, abitudini e descrizioni, primo contrasto con il passato prossimo)."""
    forms = [("io", "parl<b>avo</b>", "prend<b>evo</b>", "dorm<b>ivo</b>", "<b>ero</b>"),
             ("tu", "parl<b>avi</b>", "prend<b>evi</b>", "dorm<b>ivi</b>", "<b>eri</b>"),
             ("lui / lei / Lei", "parl<b>ava</b>", "prend<b>eva</b>", "dorm<b>iva</b>", "<b>era</b>"),
             ("noi", "parl<b>avamo</b>", "prend<b>evamo</b>", "dorm<b>ivamo</b>", "<b>eravamo</b>"),
             ("voi", "parl<b>avate</b>", "prend<b>evate</b>", "dorm<b>ivate</b>", "<b>eravate</b>"),
             ("loro", "parl<b>avano</b>", "prend<b>evano</b>", "dorm<b>ivano</b>", "<b>erano</b>")]
    usi = [("<b>abitudini</b>: che cosa si faceva di solito", "sempre · di solito · ogni domenica · d'estate · spesso · da bambino/a",
            "<i>Ogni domenica <b>andavamo</b> dal nonno.</i>"),
           ("<b>descrizioni</b>: persone, luoghi, età, tempo", "era · aveva · c'era / c'erano",
            "<i><b>Avevo</b> sei anni. <b>Ero</b> bionda. <b>C'erano</b> poche macchine.</i>"),
           ("<b>stati d'animo e desideri</b>", "volevo · mi piaceva · sapevo · ero felice",
            "<i>Da grande <b>volevo</b> fare la cantante.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: l'imperfetto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>L'imperfetto è il tempo dei <b>ricordi</b>: racconta <b>com'era</b> una persona o un posto e <b>che cosa si faceva di solito</b> nel passato. Non dice quando l'azione è cominciata o finita: è come una foto o un film, non un fatto preciso.
{_LINEA_IMPF}</div>
{_h("1. LA FORMA: -AVO, -EVO, -IVO")}
{_tbl(["", "-are: parlare", "-ere: prendere", "-ire: dormire", "essere"], forms, "8.6pt", ["26mm", None, None, None, None])}
<p class="small" style="margin:.6mm 0"><b>avere</b> è regolare: <i>avevo, avevi, aveva…</i> · Irregolari (dal latino): <b>fare → facevo</b> · <b>bere → bevevo</b> · <b>dire → dicevo</b> · <b>tradurre → traducevo</b>. L'accento: par<u>la</u>vo, parla<u>va</u>mo, ma <u>par</u>lavano.</p>
{_h("2. QUANDO SI USA?")}
{_tbl(["uso", "parole che aiutano", "esempio"], usi, "8.6pt", ["52mm", "56mm", None])}
{_h("3. IMPERFETTO O PASSATO PROSSIMO? (PRIMO CONTATTO)")}
{_tbl(["imperfetto: abitudine, descrizione", "passato prossimo: un fatto, una volta"],
      [("D'estate <b>andavamo</b> a Rimini. (ogni anno)", "Nel 1975 <b>siamo andati</b> a Rimini. (una volta)"),
       ("Il nonno <b>faceva</b> la polenta. (sempre)", "Domenica il nonno <b>ha fatto</b> la polenta. (quella domenica)"),
       ("<b>Era</b> una bambina vivace.", "Mia madre mi <b>ha mandato</b> le foto.")], "8.6pt")}
<p class="small" style="margin:.6mm 0">Nell'unità 03 usiamo i due tempi insieme per raccontare una storia: <i>Mentre <b>giocavo</b>, <b>è arrivato</b> il nonno.</i></p>
{_dont([("Quando ero piccola, ho abitato a Belo Horizonte.", "…<b>abitavo</b> a Belo Horizonte."), ("Io facevevo…", "<b>facevo</b>"),
        ("Era sei anni.", "<b>Avevo</b> sei anni."), ("C'era tanti turisti.", "<b>C'erano</b> tanti turisti."), ("Parlávamo.", "parla<b>va</b>mo")])}""",
    16, """<p>Il portoghese ha lo stesso tempo (<i>pretérito imperfeito</i>), quindi l'uso è facile: la difficoltà è la forma. Far coniugare <i>essere</i> e <i>fare</i> a voce. L'età si dice con <b>avere</b>.</p>""")


_LINEA_STORIA = """<svg viewBox="0 0 520 64" width="100%" height="15mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<line x1="20" y1="34" x2="500" y2="34" stroke="#77acb5" stroke-width="2"/><polygon points="500,34 490,29 490,43" fill="#77acb5"/>
<rect x="60" y="27" width="330" height="14" rx="3" fill="#cbbca0" opacity=".75"/>
<text x="64" y="16" font-size="11" fill="#9a7b4f" font-weight="700">mentre attraversavo la piazza (imperfetto: lo sfondo)</text>
<line x1="250" y1="14" x2="250" y2="54" stroke="#176074" stroke-width="2.5"/><circle cx="250" cy="34" r="7" fill="#176074"/>
<text x="160" y="60" font-size="11" fill="#176074" font-weight="700">all'improvviso un cane è uscito (passato prossimo)</text></svg>"""


def imperfetto_passato_prossimo(b):
    """A2 Ponte 03: imperfetto e passato prossimo insieme per raccontare; mentre, all'improvviso, quando; ricapitolazione dei tempi del passato."""
    pat = [("<b>A. sfondo + fatto</b><br>un'azione in corso viene interrotta", "imperfetto + passato prossimo",
            "<i>Mentre <b>attraversavo</b> la piazza, un cane <b>è uscito</b>.</i>"),
           ("<b>B. due azioni in corso</b><br>nello stesso momento", "imperfetto + imperfetto",
            "<i>Io <b>guardavo</b> un film, mentre Bruno <b>studiava</b>.</i>"),
           ("<b>C. una serie di fatti</b><br>uno dopo l'altro", "passato prossimo + passato prossimo",
            "<i>Si <b>è svegliato</b>, <b>ha telefonato</b> e alla fine <b>è uscito</b>.</i>")]
    mark = [("<b>mentre</b> (+ imperfetto)", "<b>all'improvviso · a un certo punto</b> (+ passato prossimo)"),
            ("<b>sempre · di solito · ogni giorno</b>", "<b>una volta · ieri · sabato sera · alle dieci</b>"),
            ("<b>quando</b> + imperfetto = in quel periodo: <i>Quando ero piccola…</i>", "<b>quando</b> + passato prossimo = in quel momento: <i>Quando si è svegliato…</i>"),
            ("<b>sapevo</b> = conoscevo l'informazione", "<b>ho saputo</b> = ho scoperto, mi hanno detto")]
    rec = [("presente", "<i>Studio italiano da un anno.</i>", "A1"), ("passato prossimo", "<i>Ieri sono andata a Firenze.</i> · un fatto finito", "A1 · 11, 21"),
           ("imperfetto", "<i>Da bambina abitavo a Belo Horizonte.</i> · abitudini, descrizioni", "A2 · 02"),
           ("imperfetto + passato prossimo", "<i>Pioveva quando sono uscita.</i> · raccontare una storia", "A2 · 03")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: imperfetto e passato prossimo", "")}
<div class="box" style="margin-top:0"><h4>COME UN FILM</h4>Quando raccontiamo una storia, l'<b>imperfetto</b> descrive lo <b>sfondo</b> (com'era, che cosa succedeva, che tempo faceva) e il <b>passato prossimo</b> racconta i <b>fatti</b>, le azioni che fanno andare avanti la storia.
{_LINEA_STORIA}</div>
{_h("1. TRE COMBINAZIONI")}
{_tbl(["che cosa succede", "tempi", "esempio"], pat, "8.6pt", ["52mm", "44mm", None])}
{_h("2. LE PAROLE CHE AIUTANO")}
{_tbl(["di solito → imperfetto", "di solito → passato prossimo"], mark, "8.6pt")}
<p class="small" style="margin:.6mm 0">Lo sfondo di una storia usa quasi sempre l'imperfetto: <b>era</b> (lunedì, tardi, buio), <b>c'era / c'erano</b>, <b>faceva</b> freddo, <b>pioveva</b>, <b>avevo</b> fame, <b>ero</b> stanca.</p>
{_h("3. I TEMPI DEL PASSATO FINO A QUI")}
{_tbl(["tempo", "esempio e uso", "unità"], rec, "8.6pt", ["46mm", None, "24mm"])}
{_dont([("Mentre ho attraversato la piazza, un cane è uscito.", "Mentre <b>attraversavo</b>…"), ("Quando sono arrivata, la porta è stata chiusa.", "…la porta <b>era</b> chiusa."),
        ("All'improvviso il telefono suonava.", "All'improvviso il telefono <b>ha suonato</b>."), ("Quando ero arrivata, la porta era chiusa.", "Quando <b>sono arrivata</b>…")])}""",
    16, """<p>Domanda chiave: <i>Sfondo o fatto?</i> La barra = imperfetto, il punto = passato prossimo. In portoghese è uguale: il problema è la forma.</p>""")


def imperativo_informale(b):
    """A2 Ponte 04: l'imperativo informale (tu, noi, voi), affermativo e negativo, irregolari, pronomi attaccati."""
    forms = [("tu", "parl<b>a</b>!", "prend<b>i</b>!", "dorm<b>i</b>!", "fin<b>isci</b>!", "non <b>parlare</b>!"),
             ("noi", "parl<b>iamo</b>!", "prend<b>iamo</b>!", "dorm<b>iamo</b>!", "fin<b>iamo</b>!", "non <b>parliamo</b>!"),
             ("voi", "parl<b>ate</b>!", "prend<b>ete</b>!", "dorm<b>ite</b>!", "fin<b>ite</b>!", "non <b>parlate</b>!")]
    irr = [("andare", "<b>va'</b> / vai", "andate"), ("fare", "<b>fa'</b> / fai", "fate"), ("dare", "<b>da'</b> / dai", "date"),
           ("stare", "<b>sta'</b> / stai", "state"), ("dire", "<b>di'</b>", "dite"), ("essere", "<b>sii</b>", "<b>siate</b>"), ("avere", "<b>abbi</b>", "<b>abbiate</b>")]
    irl = "".join(f"<tr><td>{a}</td><td>{t}</td><td>{v}</td></tr>" for a, t, v in irr)
    b.page(f"""{b.sec("+", "Riferimento grammaticale: l'imperativo informale", "")}
<div class="box" style="margin-top:0"><h4>A CHE COSA SERVE?</h4>L'imperativo serve per dare <b>consigli</b>, <b>istruzioni</b> e <b>ordini</b>: <i>Bevi tanta acqua! Non uscire!</i> L'imperativo <b>informale</b> si usa con gli amici e la famiglia: <b>tu</b> (una persona), <b>voi</b> (più persone) e <b>noi</b> (una proposta: <i>Andiamo!</i>). L'imperativo formale (<i>Lei</i>) arriva nell'unità 08.</div>
{_h("1. LA FORMA")}
{_tbl(["", "-are: parlare", "-ere: prendere", "-ire: dormire", "-ire (-isc-): finire", "negativo"], forms, "8.6pt", ["12mm", None, None, None, "30mm", "28mm"])}
<p class="small" style="margin:.6mm 0"><b>noi</b> e <b>voi</b> sono uguali al presente. Solo <b>tu</b> dei verbi in <b>-are</b> cambia: <i>tu parli</i> (presente) → <i>parla!</i> (imperativo). Il negativo di <b>tu</b> è <b>non + infinito</b>: <i>Non prendere! Non venire!</i></p>
<div class="two"><div>{_h("2. GLI IRREGOLARI")}
<table style="margin-top:0;font-size:8.6pt"><tr><th>verbo</th><th>tu</th><th>voi</th></tr>{irl}</table>
<p class="small" style="margin:.6mm 0"><i>venire → vieni!</i> · <i>uscire → esci!</i> · <i>bere → bevi!</i> (come il presente)</p></div>
<div>{_h("3. CON I PRONOMI")}
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>affermativo</b>: il pronome va <b>dopo</b> e si attacca al verbo:<br><i>Chiama il medico → Chiama<b>lo</b>! · Scrivi<b>mi</b>! · Prende<b>teli</b>!</i><br>riflessivi: <i>riposar<b>si</b> → Riposa<b>ti</b>! · Riposate<b>vi</b>! · Metti<b>ti</b> la sciarpa!</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt;margin-top:1mm"><b>con va', fa', da', di', sta'</b> la consonante si <b>raddoppia</b>:<br><i>da' + mi → da<b>mm</b>i · di' + lo → di<b>ll</b>o · fa' + mi → fa<b>mm</b>i vedere</i><br>eccezione: <b>gli</b> → <i>dagli, digli</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt;margin-top:1mm"><b>negativo</b>: due posizioni, stesso significato:<br><i>Non prender<b>li</b>! = Non <b>li</b> prendere!</i> · <i>Non avvicinar<b>ti</b>! = Non <b>ti</b> avvicinare!</i><br>voi: <i>Non portate<b>lo</b>! = Non <b>lo</b> portate!</i></div></div></div>
<p class="small" style="margin:.8mm 0">L'accento non si sposta quando aggiungiamo il pronome: <u>ri</u>posa → <u>ri</u>posati · <u>chia</u>ma → <u>chia</u>malo · <u>scri</u>vi → <u>scri</u>vimi.</p>
{_dont([("Non prendi l'antibiotico!", "Non <b>prendere</b> l'antibiotico!"), ("Ti riposa!", "<b>Riposati</b>!"), ("Dami un abbraccio!", "<b>Dammi</b> un abbraccio!"),
        ("Lo chiama!", "<b>Chiamalo</b>!"), ("Ragazzi, non giocare!", "Ragazzi, non <b>giocate</b>!")])}""",
    16, """<p>In Brasile l'imperativo di tutti i giorni è spesso uguale al presente (<i>pega, toma</i>): per questo lo studente dice <i>non prendi!</i>. Regola d'oro: <b>tu negativo = non + infinito</b>. I pronomi doppi (<i>dammelo</i>) arrivano più avanti.</p>""")


def condizionale_presente(b):
    """A2 Ponte 05: il condizionale presente (forme regolari e irregolari; richieste gentili, desideri, consigli, proposte)."""
    forms = [("io", "parl<b>erei</b>", "prend<b>erei</b>", "dorm<b>irei</b>", "<b>sarei</b>"),
             ("tu", "parl<b>eresti</b>", "prend<b>eresti</b>", "dorm<b>iresti</b>", "<b>saresti</b>"),
             ("lui / lei / Lei", "parl<b>erebbe</b>", "prend<b>erebbe</b>", "dorm<b>irebbe</b>", "<b>sarebbe</b>"),
             ("noi", "parl<b>eremmo</b>", "prend<b>eremmo</b>", "dorm<b>iremmo</b>", "<b>saremmo</b>"),
             ("voi", "parl<b>ereste</b>", "prend<b>ereste</b>", "dorm<b>ireste</b>", "<b>sareste</b>"),
             ("loro", "parl<b>erebbero</b>", "prend<b>erebbero</b>", "dorm<b>irebbero</b>", "<b>sarebbero</b>")]
    irr = [("perdono una vocale", "andare → <b>andrei</b> · avere → <b>avrei</b> · dovere → <b>dovrei</b> · potere → <b>potrei</b> · sapere → <b>saprei</b> · vedere → <b>vedrei</b> · vivere → <b>vivrei</b>"),
           ("doppia <b>rr</b>", "volere → <b>vorrei</b> · venire → <b>verrei</b> · rimanere → <b>rimarrei</b> · bere → <b>berrei</b>"),
           ("tengono la <b>a</b>", "fare → <b>farei</b> · dare → <b>darei</b> · stare → <b>starei</b>"),
           ("-care, -gare · -ciare, -giare", "cercare → <b>cercherei</b> · pagare → <b>pagherei</b> · cominciare → <b>comincerei</b> · mangiare → <b>mangerei</b>")]
    usi = [("<b>chiedere in modo gentile</b>", "<i>Vorrei un cappuccino. · Potresti aiutarmi? · Ti dispiacerebbe…?</i>"),
           ("<b>un desiderio</b>", "<i>Mi piacerebbe sciare. · Vorrei tanto tornare in Brasile.</i>"),
           ("<b>un consiglio</b>", "<i>Dovresti riposarti. · Al tuo posto, io cercherei un volo per febbraio.</i>"),
           ("<b>una proposta</b>", "<i>Potremmo fare una cena insieme!</i>"),
           ("<b>che cosa farei</b> (un'ipotesi)", "<i>Io non lo comprerei mai! · Bruno resterebbe qui.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il condizionale presente", "")}
<div class="box" style="margin-top:0"><h4>A CHE COSA SERVE?</h4>Il condizionale è il tempo della <b>gentilezza</b> e dei <b>desideri</b>: rende le richieste più morbide (<i>voglio → <b>vorrei</b></i>), esprime un desiderio, dà un consiglio e dice che cosa faremmo in una situazione.</div>
{_h("1. LA FORMA REGOLARE")}
{_tbl(["", "-are: parlare", "-ere: prendere", "-ire: dormire", "essere"], forms, "8.6pt", ["26mm", None, None, None, None])}
<p class="small" style="margin:.6mm 0">Nei verbi in <b>-are</b> la <b>a</b> diventa <b>e</b>: <i>parlare → parl<b>e</b>rei</i>, <i>telefonare → telefon<b>e</b>rei</i>. <b>noi</b> ha sempre la doppia <b>m</b>: <i>potre<b>mm</b>o, andre<b>mm</b>o</i>.</p>
{_h("2. GLI IRREGOLARI")}
{_tbl(["gruppo", "verbi"], irr, "8.6pt", ["40mm", None])}
<p class="small" style="margin:.6mm 0"><b>piacere</b>: <i>mi piacerebbe</i> + infinito o singolare · <i>mi piacerebbero</i> + plurale. Lo stesso per <b>servire</b>: <i>mi servirebbe il computer</i>.</p>
{_h("3. QUANDO SI USA?")}
{_tbl(["uso", "esempi"], usi, "8.6pt", ["46mm", None])}
{_dont([("Voglio un caffè. (al bar)", "<b>Vorrei</b> un caffè."), ("parlarei · comprarei", "parl<b>e</b>rei · compr<b>e</b>rei"), ("poterei · volerei", "<b>potrei · vorrei</b>"),
        ("mi piacerei andare", "mi <b>piacerebbe</b> andare"), ("potremo", "potre<b>mm</b>o")])}""",
    16, """<p>In portoghese il <i>futuro do pretérito</i> funziona allo stesso modo (<i>eu gostaria, você poderia</i>), quindi l'uso è facile. Gli errori sono di forma: la <b>a</b> dei verbi in <i>-are</i>, gli irregolari e la doppia <b>m</b> di <i>noi</i>.</p>""")


def sapere_conoscere(b):
    """A2 Ponte 06: sapere e conoscere; ci vuole / ci vogliono; i verbi modali al passato prossimo."""
    sc = [("<b>sapere</b> + infinito: una capacità", "<i>So fare il cappuccino. · Sai usare questa macchina?</i>"),
          ("<b>sapere</b> + che, se, dove, quando, perché…", "<i>Non so perché è tornato. · Sai se ha esperienza?</i>"),
          ("<b>sapere</b> + un'informazione", "<i>Sai il suo numero? · Lo so!</i>"),
          ("<b>conoscere</b> + persone", "<i>Conosco un ragazzo, Matteo.</i>"),
          ("<b>conoscere</b> + luoghi, cose, lingue (bene, per esperienza)", "<i>Conosco la zona universitaria. · Questa macchina non la conosco.</i>")]
    pp = [("<b>ho conosciuto</b> = ho incontrato la prima volta", "<i>Ho conosciuto Matteo sabato.</i>"),
          ("<b>ho saputo</b> = ho scoperto, mi hanno detto", "<i>Oggi ho saputo che vuole imparare il portoghese.</i>")]
    mod = [("lavorare → <b>avere</b>", "<i>Matteo <b>ha dovuto</b> lavorare da solo.</i>"),
           ("andare, tornare → <b>essere</b>", "<i>Giulia <b>è dovuta</b> andare in banca. · Matteo <b>è dovuto</b> tornare.</i>"),
           ("solo il modale", "<i>Volevo restare, ma non <b>ho potuto</b>.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: sapere, conoscere, ci vuole", "")}
<div class="box" style="margin-top:0"><h4>DUE VERBI DIVERSI</h4><b>Sapere</b> = un'informazione o una capacità. <b>Conoscere</b> = una persona, un luogo, una cosa che hai incontrato o provato.</div>
{_h("1. SAPERE O CONOSCERE?")}
{_tbl(["uso", "esempio"], sc, "8.6pt", ["70mm", None])}
<p class="small" style="margin:.6mm 0"><b>sapere</b>: so, sai, sa, sappiamo, sapete, sanno · <b>conoscere</b>: cono<b>sc</b>o [sk], cono<b>sc</b>i [sci], conosce, conosciamo, conoscete, cono<b>sc</b>ono [sk]. Al passato prossimo il significato cambia un po':</p>
{_tbl(["passato prossimo", "esempio"], pp, "8.6pt", ["70mm", None])}
<div class="two"><div>{_h("2. CI VUOLE / CI VOGLIONO")}
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt">= è necessario (tempo, cose, qualità)<br><b>ci vuole</b> + singolare: <i>Ci vuole <b>una persona</b> in più. · Ci vuole <b>pazienza</b>.</i><br><b>ci vogliono</b> + plurale: <i>Ci vogliono <b>cinque minuti</b>. · Ci vogliono <b>settimane</b>.</i><br>con <b>per</b> + infinito: <i>Per fare un cappuccino ci vuole il latte.</i><br>passato: <i>c'è voluta un'ora · ci sono voluti due giorni</i></div></div>
<div>{_h("3. I MODALI AL PASSATO PROSSIMO")}
<p style="margin:0 0 .5mm;font-size:8.6pt"><b>dovere, potere, volere</b> prendono l'ausiliare del verbo all'infinito:</p>
{_tbl(["infinito", "esempio"], mod, "8.4pt", ["26mm", None])}
<p class="small" style="margin:.6mm 0">Nel parlato si sente anche <i>ho dovuto andare</i>. <b>volevo</b> (imperfetto) = l'intenzione; <b>ho voluto</b> = l'ho fatto.</p></div></div>
{_dont([("So Matteo.", "<b>Conosco</b> Matteo."), ("Conosco nuotare.", "<b>So</b> nuotare."), ("Conosco dove abita.", "<b>So</b> dove abita."),
        ("Ci vuole cinque minuti.", "Ci <b>vogliono</b> cinque minuti."), ("Giulia ha dovuto andata in banca.", "Giulia <b>è dovuta andare</b> in banca.")])}""",
    16, """<p>Il portoghese ha la stessa coppia <i>saber / conhecer</i>: basta la domanda chiave: <i>è una persona o un posto?</i> → <b>conoscere</b>. <i>Ci vuole</i> corrisponde a <i>leva / é preciso</i>; l'errore tipico è <i>ci vuole</i> con il plurale.</p>""")


def futuro_semplice(b):
    """A2 Ponte 07: il futuro semplice (forme, irregolari), se + presente/futuro, bisogna + infinito."""
    forms = [("io", "torn<b>erò</b>", "prend<b>erò</b>", "part<b>irò</b>", "<b>sarò</b>"),
             ("tu", "torn<b>erai</b>", "prend<b>erai</b>", "part<b>irai</b>", "<b>sarai</b>"),
             ("lui / lei / Lei", "torn<b>erà</b>", "prend<b>erà</b>", "part<b>irà</b>", "<b>sarà</b>"),
             ("noi", "torn<b>eremo</b>", "prend<b>eremo</b>", "part<b>iremo</b>", "<b>saremo</b>"),
             ("voi", "torn<b>erete</b>", "prend<b>erete</b>", "part<b>irete</b>", "<b>sarete</b>"),
             ("loro", "torn<b>eranno</b>", "prend<b>eranno</b>", "part<b>iranno</b>", "<b>saranno</b>")]
    irr = [("perdono una vocale", "andare → <b>andrò</b> · avere → <b>avrò</b> · dovere → <b>dovrò</b> · potere → <b>potrò</b> · sapere → <b>saprò</b> · vedere → <b>vedrò</b> · vivere → <b>vivrò</b>"),
           ("doppia <b>rr</b>", "volere → <b>vorrò</b> · venire → <b>verrò</b> · rimanere → <b>rimarrò</b> · bere → <b>berrò</b>"),
           ("tengono la <b>a</b>", "fare → <b>farò</b> · dare → <b>darò</b> · stare → <b>starò</b>"),
           ("-care, -gare · -ciare, -giare", "cercare → <b>cercherò</b> · pagare → <b>pagherò</b> · cominciare → <b>comincerò</b> · mangiare → <b>mangerò</b>")]
    usi = [("<b>progetti e previsioni</b>", "<i>A ottobre correrò la maratona. · Sarà un anno pieno di novità.</i>"),
           ("<b>promesse</b>", "<i>Le porterò un regalo dal Brasile.</i>"),
           ("<b>una supposizione</b> (forse è così)", "<i>Davide non risponde: dormirà ancora.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il futuro semplice", "")}
<div class="box" style="margin-top:0"><h4>A CHE COSA SERVE?</h4>Il futuro parla di <b>progetti</b>, <b>previsioni</b> e <b>promesse</b>. Nel parlato, per un futuro vicino e sicuro si usa spesso il <b>presente</b>: <i>Domani parto.</i> = <i>Domani partirò.</i> Il futuro ha la stessa radice del condizionale (unità 05): <i>vorrei → vorrò, andrei → andrò</i>.</div>
{_h("1. LA FORMA")}
{_tbl(["", "-are: tornare", "-ere: prendere", "-ire: partire", "essere"], forms, "8.6pt", ["26mm", None, None, None, None])}
<p class="small" style="margin:.6mm 0">Nei verbi in <b>-are</b> la <b>a</b> diventa <b>e</b>: <i>tornare → torn<b>e</b>rò</i>. L'accento è sull'ultima sillaba di <i>io</i> e <i>lui/lei</i>: <i>tornerò, tornerà</i> (con l'accento scritto!).</p>
{_h("2. GLI IRREGOLARI (COME IL CONDIZIONALE)")}
{_tbl(["gruppo", "verbi"], irr, "8.6pt", ["40mm", None])}
<p class="small" style="margin:.6mm 0">Il futuro di <b>ci vuole</b>: <i>ci vorrà un mese · ci vorranno otto mesi</i>.</p>
<div class="two"><div>{_h("3. QUANDO SI USA?")}
{_tbl(["uso", "esempio"], usi, "8.4pt", ["30mm", None])}</div>
<div>{_h("4. SE… E BISOGNA")}
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>se + presente</b>, poi presente, futuro o imperativo:<br><i>Se finisco tutto, <b>parto</b> / <b>partirò</b> tranquilla.</i><br><i>Se il cliente telefona, <b>chiamalo</b>!</i><br>anche <b>se + futuro, futuro</b>: <i>Se avrò tempo, verrò.</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt;margin-top:1mm"><b>bisogna + infinito</b> = è necessario (per tutti; non cambia):<br><i>Bisogna finire il progetto. · Bisogna comprare i regali.</i></div></div></div>
{_dont([("tornarò · comprarò", "torn<b>e</b>rò · compr<b>e</b>rò"), ("poterò · volerò", "<b>potrò · vorrò</b>"), ("Bisognamo partire.", "<b>Bisogna</b> partire."),
        ("Se avrò tempo, ti chiamarò.", "…ti chiam<b>e</b>rò.")])}""",
    16, """<p>In Brasile il futuro sintetico (<i>voltarei</i>) si usa poco: lo studente preferisce <i>vou voltar</i>. In italiano <i>vado a tornare</i> non esiste: si usa il futuro o il presente. Stessa radice del condizionale: ripassare le due tabelle insieme.</p>""")


def imperativo_formale(b):
    """A2 Ponte 08: l'imperativo formale (Lei), irregolari, negativo, pronomi prima del verbo; confronto con tu."""
    forms = [("-are", "girare · firmare · pagare", "gir<b>i</b>! · firm<b>i</b>! · pagh<b>i</b>!", "gira! · firma! · paga!"),
             ("-ere", "prendere · chiudere", "prend<b>a</b>! · chiud<b>a</b>!", "prendi! · chiudi!"),
             ("-ire", "sentire · finire", "sent<b>a</b>! · fin<b>isca</b>!", "senti! · finisci!")]
    irr = [("andare", "<b>vada</b>"), ("fare", "<b>faccia</b>"), ("dare", "<b>dia</b>"), ("stare", "<b>stia</b>"), ("dire", "<b>dica</b>"),
           ("venire", "<b>venga</b>"), ("uscire", "<b>esca</b>"), ("essere", "<b>sia</b>"), ("avere", "<b>abbia</b>"), ("sedersi", "<b>si sieda</b>")]
    irl = "".join(f"<tr><td>{a}</td><td>{f}</td></tr>" for a, f in irr)
    pr = [("Mi dia il passaporto.", "Dammi il passaporto."), ("Si sieda!", "Siediti!"), ("Mi racconti tutto.", "Raccontami tutto."),
          ("La controlli.", "Controllala."), ("Non si preoccupi!", "Non preoccuparti!")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: l'imperativo formale (Lei)", "")}
<div class="box" style="margin-top:0"><h4>A CHE COSA SERVE?</h4>Con le persone che non conosciamo, negli uffici, nei negozi e per strada usiamo il <b>Lei</b>. L'imperativo formale serve per dare istruzioni e consigli in modo cortese: <i>Firmi qui. · Vada dritto. · Si sieda, prego.</i> Per l'imperativo informale (<i>tu</i>) vedi l'unità 04.</div>
{_h("1. LA FORMA: LE VOCALI SI SCAMBIANO")}
{_tbl(["verbi", "infinito", "Lei", "tu (unità 04)"], forms, "8.6pt", ["14mm", "40mm", None, None])}
<p class="small" style="margin:.6mm 0">Trucco: i verbi in <b>-are</b> prendono la <b>-i</b>, i verbi in <b>-ere/-ire</b> prendono la <b>-a</b>: il contrario del <i>tu</i>. <i>pagare → paghi</i>, <i>cercare → cerchi</i> (con la <b>h</b>). Negativo: <b>non</b> + la stessa forma: <i>Non chiuda la busta!</i></p>
<div class="two"><div>{_h("2. GLI IRREGOLARI")}
<table style="margin-top:0;font-size:8.6pt"><tr><th>verbo</th><th>Lei</th></tr>{irl}</table>
<p class="small" style="margin:.6mm 0">Molti vengono dalla forma <i>io</i> del presente: <i>(io) faccio → faccia · vengo → venga · esco → esca · dico → dica</i>.</p></div>
<div>{_h("3. I PRONOMI VANNO PRIMA")}
<p style="margin:0 0 .5mm;font-size:8.6pt">Con il <b>Lei</b> i pronomi vanno <b>prima</b> del verbo e non si attaccano (con il <i>tu</i> vanno dopo):</p>
{_tbl(["Lei", "tu"], pr, "8.6pt")}
<p class="small" style="margin:.6mm 0">Espressioni fisse: <b>Mi scusi! · Senta! · Prego, si accomodi. · Si figuri! · Mi dica.</b></p></div></div>
{_dont([("Signora, firma qui.", "Signora, <b>firmi</b> qui."), ("Prendi il numero, signore.", "<b>Prenda</b> il numero."), ("Dia mi il passaporto.", "<b>Mi dia</b> il passaporto."),
        ("Non si preoccupa!", "Non si <b>preoccupi</b>!"), ("Vadi dritto.", "<b>Vada</b> dritto.")])}""",
    16, """<p>Il portoghese ha la stessa logica (<i>o senhor vire à direita, assine aqui</i>): -are → -i, -ere/-ire → -a. Errori tipici: <i>vadi</i> e <i>facci</i> per analogia, e il pronome attaccato (<i>diami</i>). Fare tante istruzioni brevi a voce.</p>""")


def congiuntivo_presente(b):
    """A2 Ponte 09: primo contatto con il congiuntivo presente dopo penso, credo, spero, mi sembra che; secondo me + indicativo; di + infinito."""
    forms = [("io / tu / lui / lei / Lei", "parl<b>i</b>", "prend<b>a</b>", "dorm<b>a</b>", "<b>sia</b>", "<b>abbia</b>"),
             ("noi", "parl<b>iamo</b>", "prend<b>iamo</b>", "dorm<b>iamo</b>", "<b>siamo</b>", "<b>abbiamo</b>"),
             ("voi", "parl<b>iate</b>", "prend<b>iate</b>", "dorm<b>iate</b>", "<b>siate</b>", "<b>abbiate</b>"),
             ("loro", "parl<b>ino</b>", "prend<b>ano</b>", "dorm<b>ano</b>", "<b>siano</b>", "<b>abbiano</b>")]
    trig = [("<b>penso che · credo che · mi sembra che</b>", "un'opinione", "<i>Penso che il nostro progetto <b>sia</b> il migliore.</i>"),
            ("<b>spero che</b>", "una speranza", "<i>Spero che il Comune <b>scelga</b> noi.</i>"),
            ("<b>non sono sicuro/a che · non so se</b>", "un dubbio", "<i>Non sono sicura che <b>venga</b>.</i>")]
    ind = [("<b>secondo me · per me</b>", "<i>Secondo me Bologna <b>è</b> troppo cara.</i>"),
           ("<b>so che · sono sicuro/a che · è vero che</b>", "<i>So che <b>viene</b>. · Sono sicura che <b>ha</b> ragione.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: primo incontro con il congiuntivo", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il <b>congiuntivo</b> è il modo delle <b>opinioni</b>, delle <b>speranze</b> e dei <b>dubbi</b>: non presenta un fatto sicuro, ma quello che pensiamo o speriamo. Buona notizia: le forme di <i>io, tu, lui, lei</i> le conosci già, sono come l'imperativo formale dell'unità 08 (<i>Vada! → Spero che vada</i>).</div>
{_h("1. LA FORMA")}
{_tbl(["", "-are: parlare", "-ere: prendere", "-ire: dormire", "essere", "avere"], forms, "8.6pt", ["34mm", None, None, None, None, None])}
<p class="small" style="margin:.6mm 0">Le tre persone singolari sono <b>uguali</b>: per questo spesso aggiungiamo il soggetto (<i>Penso che <b>tu</b> abbia ragione</i>). Irregolari come l'imperativo formale: <b>vada, faccia, dia, stia, dica, venga, esca, scelga, possa, voglia, debba, sappia</b>.</p>
{_h("2. DOPO QUALI ESPRESSIONI?")}
{_tbl(["espressione + che", "per…", "esempio"], trig, "8.6pt", ["56mm", "24mm", None])}
<div class="two"><div>{_h("3. ATTENZIONE: CON L'INDICATIVO")}
{_tbl(["espressione", "esempio"], ind, "8.4pt", ["34mm", None])}</div>
<div>{_h("4. STESSO SOGGETTO: DI + INFINITO")}
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt">Se il soggetto è lo stesso, niente <i>che</i>:<br><i>(Io) spero che <b>(io)</b> vinca</i> ✗ → <i>Spero <b>di vincere</b>.</i><br><i>Penso <b>di partire</b> a maggio.</i><br><i>Credo <b>di avere</b> ragione.</i><br>Soggetto diverso: <i>Spero che <b>tu</b> vinca.</i></div></div></div>
{_dont([("Penso che è caro.", "Penso che <b>sia</b> caro."), ("Secondo me sia caro.", "Secondo me <b>è</b> caro."), ("Spero che vadi bene.", "Spero che <b>vada</b> bene."),
        ("Spero che io vinca.", "Spero <b>di vincere</b>."), ("Penso che sì.", "Penso <b>di sì</b>.")])}""",
    16, """<p>In portoghese c'è il <i>subjuntivo</i>, ma dopo <i>acho que</i> si usa l'indicativo (<i>acho que é caro</i>): da qui l'errore <i>penso che è</i>. Basta un primo contatto con <i>sia, abbia, vada, faccia</i>; il resto al B1.</p>""")


def pronomi_diretti_passato(b):
    """A2 Ponte 11: pronomi diretti con il passato prossimo (accordo del participio); già, non… ancora, appena; il pronome che riprende il nome."""
    forms = [("il film", "<b>lo</b> vedo", "<b>l'</b>ho vist<b>o</b>", "<i>Il film? L'ho già visto.</i>"),
             ("la mostra", "<b>la</b> vedo", "<b>l'</b>ho vist<b>a</b>", "<i>La mostra? Non l'ho ancora vista.</i>"),
             ("i biglietti", "<b>li</b> compro", "<b>li</b> ho comprat<b>i</b>", "<i>I biglietti? Li ho presi ieri.</i>"),
             ("le foto", "<b>le</b> guardo", "<b>le</b> ho guardat<b>e</b>", "<i>Le foto? Alcune le ho viste.</i>")]
    adv = [("<b>già</b>", "una cosa fatta (prima del previsto)", "Ho <b>già</b> visto il film. · L'ho <b>già</b> visto."),
           ("<b>non… ancora</b>", "una cosa non fatta (ma la farò)", "<b>Non</b> ho <b>ancora</b> visto la mostra. · <b>Non</b> l'ho <b>ancora</b> vista."),
           ("<b>appena</b>", "una cosa fatta un momento fa", "Ho <b>appena</b> sentito Davide. · Siamo <b>appena</b> arrivate.")]
    cmp = [("pronome <b>diretto</b> (lo, la, li, le)", "il participio <b>cambia</b>", "<i>La mostra? L'ho vist<b>a</b>.</i>"),
           ("pronome <b>indiretto</b> (gli, le)", "il participio <b>non cambia</b>", "<i>A Giulia? Le ho telefonat<b>o</b>.</i>"),
           ("nessun pronome", "il participio <b>non cambia</b>", "<i>Ho vist<b>o</b> la mostra.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: l'ho visto, l'ho vista", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con il passato prossimo il pronome diretto va <b>prima di avere</b>: <i>lo, la</i> diventano <b>l'</b> e il participio prende il genere e il numero della cosa (<b>-o, -a, -i, -e</b>). Così, anche quando diciamo solo <i>l'ho vista</i>, chi ascolta capisce che parliamo di una cosa femminile.</div>
{_h("1. LA FORMA")}
{_tbl(["la cosa", "presente", "passato prossimo", "esempio"], forms, "8.6pt", ["24mm", "24mm", "34mm", None])}
<p class="small" style="margin:.6mm 0">Davanti a <i>ho, hai, ha, hanno</i> scriviamo <b>l'</b>: <i>l'ho, l'hai, l'ha, l'hanno</i>. <i>Li</i> e <i>le</i> non cambiano mai: <i>li ho, le ho</i>.</p>
{_h("2. GIÀ, NON… ANCORA, APPENA")}
{_tbl(["parola", "per dire…", "esempio (va tra avere e il participio)"], adv, "8.6pt", ["24mm", "46mm", None])}
<div class="two"><div>{_h("3. QUANDO CAMBIA IL PARTICIPIO?")}
{_tbl(["con…", "", "esempio"], cmp, "8.2pt", ["30mm", "24mm", None])}</div>
<div>{_h("4. PRIMA LA COSA, POI IL PRONOME")}
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt">Nel parlato mettiamo la cosa all'inizio e poi la riprendiamo con il pronome:<br><i><b>I biglietti li</b> compro io.</i><br><i><b>Il libro l'</b>ho letto tutto.</i><br><i><b>Le birre le</b> pago io!</i><br>Il pronome è obbligatorio: <s>I biglietti compro io.</s></div></div></div>
{_dont([("Ho visto lo.", "<b>L'ho visto</b>."), ("La mostra? L'ho visto.", "L'ho vist<b>a</b>."), ("I biglietti? Li ho comprato.", "Li ho comprat<b>i</b>."),
        ("Ancora non ho visto.", "<b>Non</b> l'ho <b>ancora</b> visto."), ("Ho già lo visto.", "<b>L'ho già</b> visto.")])}""",
    16, """<p>In portoghese il pronome si mette spesso dopo il verbo o si omette (<i>vi ontem</i>), e il participio non cambia. Per lo studente l'accordo <i>l'ho vista</i> non è naturale: farlo ascoltare molte volte (pagina 5B) prima di chiederlo nello scritto.</p>""")


def modali_passato_ne(b):
    """A2 Ponte 12: volevo / ho voluto, dovevo / ho dovuto, potevo / ho potuto; ne con le quantità e l'accordo del participio."""
    forms = [("volere", "volevo, volevi, voleva, volevamo, volevate, volevano", "ho voluto"),
             ("dovere", "dovevo, dovevi, doveva, dovevamo, dovevate, dovevano", "ho dovuto"),
             ("potere", "potevo, potevi, poteva, potevamo, potevate, potevano", "ho potuto")]
    uses = [("<b>imperfetto</b>: volevo, dovevo, potevo", "un'intenzione, un programma, una possibilità: <b>non sappiamo</b> se è successo (spesso + <i>ma</i>)", "<i>Volevo vedere il Palazzo Ducale, ma c'era la fila.</i><br><i>Dovevamo arrivare alle nove.</i>"),
            ("<b>passato prossimo</b>: ho voluto, ho dovuto, ho potuto", "una cosa che <b>è successa</b> davvero (o che non è successa: <i>non ho potuto</i>)", "<i>Abbiamo dovuto prendere il pullman.</i><br><i>Non ho potuto vederlo.</i> · <i>Ho voluto vedere tutto.</i>")]
    ne = [("Quanti ombrelli hai?", "<b>Ne</b> ho uno.", "ne = di ombrelli"), ("Quanti cicchetti volete?", "<b>Ne</b> prendiamo sei.", "ne = di cicchetti"),
          ("Quante foto hai fatto?", "<b>Ne</b> ho fatt<b>e</b> trecento.", "il participio si accorda: foto → -e"),
          ("Hai comprato cartoline?", "Sì, <b>ne</b> ho comprat<b>e</b> cinque. / No, non <b>ne</b> ho comprat<b>a</b> nessuna.", "")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: volevo o ho voluto? · ne", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Al passato <i>volere, dovere, potere</i> hanno due forme con un significato diverso. Con l'<b>imperfetto</b> raccontiamo i programmi e le intenzioni (spesso andati male: <i>volevo…, ma…</i>); con il <b>passato prossimo</b> diciamo che cosa è successo davvero. <b>Ne</b> sostituisce un nome quando parliamo di una <b>quantità</b>.</div>
{_h("1. LA FORMA")}
{_tbl(["", "imperfetto (regolare)", "passato prossimo"], forms, "8.6pt", ["18mm", None, "30mm"])}
<p class="small" style="margin:.6mm 0">Con un verbo che vuole <i>essere</i> si può usare <i>essere</i>: <i>Non sono potuta entrare</i> (come <i>Giulia è dovuta andare</i>, unità 06). L'accento dell'imperfetto: vol<b>é</b>vo, volev<b>à</b>mo, vol<b>é</b>vano.</p>
{_h("2. IMPERFETTO O PASSATO PROSSIMO?")}
{_tbl(["forma", "per dire…", "esempio"], uses, "8.5pt", ["40mm", "58mm", None])}
{_h("3. NE CON LE QUANTITÀ")}
{_tbl(["domanda", "risposta", ""], ne, "8.5pt", ["40mm", "64mm", None])}
<p class="small" style="margin:.6mm 0"><i>Ne</i> va prima del verbo (<i>ne prendiamo</i>) o si attacca all'infinito (<i>volevo portar<b>ne</b> uno</i>). Al passato il participio si accorda con la cosa: <i>ne ho fatt<b>e</b> trecento</i> (le foto), <i>ne ho comprat<b>i</b> due</i> (i biglietti).</p>
{_dont([("Volevo vedere il museo e l'ho visto.", "<b>Ho voluto</b> vedere il museo (e l'ho visto)."), ("Ho dovuto partire alle sette, ma il treno era cancellato.", "<b>Dovevo</b> partire…"),
        ("Quante foto? Ho fatto trecento.", "<b>Ne</b> ho fatt<b>e</b> trecento."), ("Ne ho fatto trecento (foto).", "Ne ho fatt<b>e</b>."), ("Ho uno.", "<b>Ne</b> ho uno.")])}""",
    21, """<p>In portoghese <i>eu queria / eu quis</i> funziona in modo simile: <i>queria ver, mas…</i> = <i>volevo vedere, ma…</i>. Il problema più grande è <i>ne</i>, che il portoghese non ha: lo studente dice <i>ho uno</i> o <i>ho fatto trecento</i>. Farlo ripetere in domanda e risposta veloce.</p>""")


def comparativi_superlativi(b):
    """A2 Ponte 13: comparativo di uguaglianza (così… come, tanto… quanto), superlativo relativo e assoluto (-issimo), meglio / migliore, peggio / peggiore."""
    cmp = [("<b>più</b> … <b>di</b> / <b>che</b>", "superiorità", "<i>Tommaso ha <b>più</b> esperienza <b>di</b> Elena.</i> · <i>È più facile parlare <b>che</b> scrivere.</i>"),
           ("<b>meno</b> … <b>di</b>", "inferiorità", "<i>Chiara è <b>meno</b> socievole <b>di</b> Bruno.</i>"),
           ("<b>(così)</b> … <b>come</b> · <b>(tanto)</b> … <b>quanto</b>", "uguaglianza", "<i>Elena è brava <b>quanto</b> Tommaso.</i> · <i>Non sei <b>così</b> paziente <b>come</b> pensi.</i>")]
    sup = [("relativo: <b>il / la più</b> … <b>di</b>", "il primo di un gruppo", "<i>La tua stanza è <b>la più</b> disordinata <b>del</b> palazzo.</i>"),
           ("assoluto: <b>-issimo</b>", "= molto, moltissimo", "<i>bello → bell<b>issimo</b> · gentile → gentil<b>issima</b> · simpatico → simpatic<b>issimi</b></i>")]
    irr = [("buono", "<b>migliore</b> (= più buono)", "<b>il migliore</b>", "<b>ottimo</b>", "<i>I disegni di Elena sono <b>migliori</b>.</i>"),
           ("cattivo", "<b>peggiore</b>", "<b>il peggiore</b>", "<b>pessimo</b>", "<i>La stanza di Bruno è <b>peggiore</b> della mia.</i>"),
           ("bene (avverbio)", "<b>meglio</b>", "—", "<b>benissimo</b>", "<i>Elena parla inglese <b>meglio</b> di lui.</i>"),
           ("male (avverbio)", "<b>peggio</b>", "—", "<b>malissimo</b>", "<i>Oggi sto <b>peggio</b> di ieri.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: paragoni e superlativi", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per descrivere le persone spesso le <b>paragoniamo</b>: <i>più, meno, quanto</i>. Il <b>superlativo</b> dice chi è il primo di un gruppo (<i>la più disordinata del palazzo</i>) o che una qualità è molto forte (<i>bravissima</i>). <i>Buono, cattivo, bene, male</i> hanno anche forme speciali.</div>
{_h("1. I COMPARATIVI")}
{_tbl(["forma", "per…", "esempio"], cmp, "8.6pt", ["44mm", "22mm", None])}
{_h("2. I SUPERLATIVI")}
{_tbl(["forma", "per…", "esempio"], sup, "8.6pt", ["44mm", "30mm", None])}
<p class="small" style="margin:.6mm 0"><i>-issimo</i> si accorda: <i>-issimo, -issima, -issimi, -issime</i>. Con <i>-co, -go</i> attenzione all'<i>h</i>: <i>ricco → ricc<b>h</b>issimo, lungo → lung<b>h</b>issimo</i> (ma <i>simpatico → simpaticissimo</i>).</p>
{_h("3. FORME SPECIALI")}
{_tbl(["", "comparativo", "superlativo relativo", "assoluto", "esempio"], irr, "8.4pt", ["24mm", "30mm", "26mm", "20mm", None])}
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt;margin-top:1mm"><b>meglio o migliore?</b> Se puoi dire <i>più buono / più buona</i> → <b>migliore</b> (con un nome: <i>il regalo migliore</i>). Se puoi dire <i>più bene</i> → <b>meglio</b> (con un verbo: <i>parla meglio</i>; con <i>è</i> = è una scelta migliore: <i>un libro è meglio</i>).</div>
{_dont([("È più alto que me.", "È più alto <b>di</b> me."), ("È tanto bravo come Tommaso.", "È bravo <b>quanto</b> / <b>così</b> bravo <b>come</b> Tommaso."),
        ("Parla inglese migliore.", "Parla inglese <b>meglio</b>."), ("È il più migliore.", "È <b>il migliore</b>."), ("Molto bellissimo.", "<b>Bellissimo</b>.")])}""",
    20, """<p>In portoghese <i>melhor</i> vale sia per <i>migliore</i> che per <i>meglio</i>: da qui l'errore <i>parla migliore</i>. Usare la prova "più buono / più bene". <i>Tanto… quanto</i> e <i>così… come</i>: spesso basta solo <i>quanto</i> o <i>come</i> (<i>bravo quanto lui</i>).</p>""")


def ne_ci(b):
    """A2 Ponte 14: ne partitivo (quantità, non… più, ce n'è / ce ne sono) e ci locativo (ci vado) + ci pensare / credere."""
    ne = [("un numero", "Quante uova compri? — <b>Ne</b> compro dieci dozzine."), ("un peso / una misura", "Quanto formaggio? — <b>Ne</b> prendo due etti. · <b>Ne</b> usiamo trenta litri."),
          ("una quantità vaga", "<b>Ne</b> ho ancora un po'. · <b>Ne</b> vuole un po'?"), ("zero", "Non <b>ne</b> ho più. · Non <b>ne</b> buttiamo più.")]
    ci = [("<b>ci</b> = in / a quel posto", "Vai al mercato? — Sì, <b>ci</b> vado ogni sabato. · <b>Ci</b> arrivo alle otto."),
          ("<b>ci</b> + pensare / credere", "Pensi all'ambiente? — Sì, <b>ci</b> penso. · <b>Ci</b> ho pensato a lungo."),
          ("<b>c'è / ci sono</b> + ne", "Ci sono fragole? — No, non <b>ce ne</b> sono. · C'è formaggio? — Sì, <b>ce n'è</b> ancora.")]
    cmp = [("<b>lo, la, li, le</b>", "tutta la cosa", "<i>Le uova? <b>Le</b> ho finite.</i> (tutte)"),
           ("<b>ne</b>", "una parte, una quantità", "<i>Le uova? <b>Ne</b> ho prese sei.</i> (sei di tutte)"),
           ("<b>ci</b>", "un luogo (o un'idea con <i>pensare a</i>)", "<i>Al mercato? <b>Ci</b> vado domani.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: ne e ci", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4><b>Ne</b> e <b>ci</b> sono due piccole parole che evitano di ripetere. <b>Ne</b> sostituisce un nome quando parliamo di una <b>quantità</b> (anche zero). <b>Ci</b> sostituisce un <b>luogo</b> (<i>al mercato, a Bologna, in via San Vitale</i>) e la cosa a cui pensiamo (<i>pensare a…</i>). Tutti e due vanno <b>prima del verbo</b>.</div>
{_h("1. NE: QUANTO?")}
{_tbl(["con…", "esempio"], ne, "8.6pt", ["38mm", None])}
{_h("2. CI: DOVE? A CHE COSA?")}
{_tbl(["uso", "esempio"], ci, "8.6pt", ["38mm", None])}
<p class="small" style="margin:.6mm 0">Davanti a <i>ne</i>, <i>ci</i> diventa <b>ce</b>: <i>ce n'è, ce ne sono</i>. Al passato: <i>Ci sono andata ieri. · Ne ho comprat<b>e</b> sei</i> (le uova: accordo, come nell'unità 12).</p>
{_h("3. LO, NE O CI?")}
{_tbl(["pronome", "per…", "esempio"], cmp, "8.6pt", ["24mm", "46mm", None])}
{_dont([("Quanto formaggio? Prendo due etti.", "<b>Ne</b> prendo due etti."), ("Non ho più uova. — Neanche io ho.", "Neanch'io <b>ne</b> ho."),
        ("Vai al mercato? Sì, vado lì ogni sabato.", "Sì, <b>ci</b> vado."), ("Ci ne sono?", "<b>Ce ne</b> sono?"), ("Penso a questo. → Lo penso.", "<b>Ci</b> penso.")])}""",
    20, """<p>Il portoghese non ha <i>ne</i> e usa poco <i>ci</i> (<i>vou lá</i>): lo studente tende a ometterli o a dire <i>lì</i>. Non serve vietare <i>lì</i>, ma <i>ci vado</i> è la forma naturale. Lavorare con domande veloci: <i>Quanto? → ne. Dove? → ci.</i></p>""")


def stare_gerundio(b):
    """A2 Ponte 15: stare + gerundio (azione in corso), stare per + infinito (azione imminente), gerundi irregolari, pronomi."""
    forms = [("io", "<b>sto</b>", "pul<b>endo</b>", "<b>Sto</b> pulendo la casa."), ("tu", "<b>stai</b>", "fac<b>endo</b>", "Che cosa <b>stai</b> facendo?"),
             ("lui / lei / Lei", "<b>sta</b>", "abbai<b>ando</b>", "Briciola <b>sta</b> abbaiando."), ("noi", "<b>stiamo</b>", "arriv<b>ando</b>", "<b>Stiamo</b> arrivando!"),
             ("voi", "<b>state</b>", "mangi<b>ando</b>", "Che cosa <b>state</b> mangiando?"), ("loro", "<b>stanno</b>", "suon<b>ando</b>", "<b>Stanno</b> suonando alla porta.")]
    ger = [("-are → <b>-ando</b>", "parlare → parl<b>ando</b> · passare → pass<b>ando</b> · cercare → cerc<b>ando</b>"),
           ("-ere → <b>-endo</b>", "bere → <b>bevendo</b> · leggere → legg<b>endo</b> · scrivere → scriv<b>endo</b>"),
           ("-ire → <b>-endo</b>", "dormire → dorm<b>endo</b> · aprire → apr<b>endo</b> · pulire → pul<b>endo</b>"),
           ("irregolari", "fare → <b>facendo</b> · bere → <b>bevendo</b> · dire → <b>dicendo</b>")]
    cmp = [("<b>stare + gerundio</b>", "adesso, in questo momento", "<i>Sto bevendo un caffè.</i>"),
           ("<b>stare per + infinito</b>", "tra pochissimo (non ancora)", "<i>Sto per uscire.</i> · <i>La maglietta sta per cadere!</i>"),
           ("<b>presente</b>", "anche adesso: va benissimo!", "<i>Che fai? — Bevo un caffè.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: stare + gerundio, stare per", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4><b>Stare + gerundio</b> dice che un'azione è <b>in corso</b>, proprio adesso: <i>Sto passando l'aspirapolvere.</i> <b>Stare per + infinito</b> dice che un'azione <b>comincia tra pochissimo</b>: <i>Sto per buttare la pasta.</i> Il verbo <i>stare</i> cambia con la persona; il gerundio non cambia mai.</div>
{_h("1. LA FORMA")}
{_tbl(["persona", "stare", "gerundio", "esempio"], forms, "8.6pt", ["26mm", "17mm", "22mm", None])}
{_h("2. IL GERUNDIO")}
{_tbl(["verbo", "esempi"], ger, "8.6pt", ["30mm", None])}
<p class="small" style="margin:.6mm 0">I pronomi vanno <b>prima di stare</b> o <b>attaccati al gerundio</b>: <i><b>Lo</b> sto facendo</i> = <i>Sto facendo<b>lo</b></i>. · <i><b>Mi</b> sto preparando</i> = <i>Sto preparando<b>mi</b></i>. Con <i>stare per</i>: <i><b>Ti</b> sto per chiamare</i> = <i>Sto per chiamar<b>ti</b></i>.</p>
{_h("3. ADESSO O TRA POCO?")}
{_tbl(["forma", "quando?", "esempio"], cmp, "8.6pt", ["38mm", "44mm", None])}
{_dont([("Sto abitando a Bologna.", "<b>Abito</b> a Bologna."), ("Sto avendo un problema.", "<b>Ho</b> un problema."),
        ("Sto faccendo / sto fando.", "Sto <b>facendo</b>."), ("Sto per uscendo.", "Sto per <b>uscire</b>."), ("Stanno suonandi.", "Stanno <b>suonando</b>.")])}""",
    20, """<p>In italiano <i>stare + gerundio</i> si usa meno che in portoghese: solo per un'azione proprio in corso. Per situazioni lunghe o abituali si usa il presente (<i>abito, lavoro in uno studio</i>), e con <i>avere, essere, sapere, volere</i> il gerundio progressivo non si usa. Il gerundio è invariabile (mai <i>-andi, -enda</i>).</p>""")


def che_cui(b):
    """A2 Ponte 16: pronomi relativi che (soggetto/oggetto) e cui (dopo preposizione); in cui = dove; il quale (riconoscere)."""
    che = [("soggetto", "un ufficio postale <b>che</b> apre il pomeriggio", "(l'ufficio postale apre)"),
           ("oggetto", "la città <b>che</b> vorrei · l'idea <b>che</b> mi piace", "(vorrei la città)")]
    cui = [("<b>in cui</b>", "la via <b>in cui</b> abito · una piazza <b>in cui</b> i ragazzi suonano", "abito <b>in</b> una via"),
           ("<b>con cui</b>", "la signora <b>con cui</b> parli sulle scale", "parli <b>con</b> la signora"),
           ("<b>di cui</b>", "un'idea <b>di cui</b> parla da anni", "parla <b>di</b> un'idea"),
           ("<b>su cui</b>", "panchine <b>su cui</b> riposare", "riposare <b>su</b> panchine"),
           ("<b>a cui</b>", "l'amica <b>a cui</b> scrivo", "scrivo <b>a</b> un'amica"),
           ("<b>per cui</b>", "il motivo <b>per cui</b> vado in bici", "vado in bici <b>per</b> un motivo")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: che e cui", "")}
<div class="box" style="margin-top:0"><h4>CHE COSA SONO?</h4>I pronomi relativi uniscono due frasi e evitano di ripetere un nome: <i>Vorrei una biblioteca. La biblioteca resta aperta fino alle dieci.</i> → <i>Vorrei una biblioteca <b>che</b> resta aperta fino alle dieci.</i> <b>Che</b> e <b>cui</b> non cambiano mai: maschile, femminile, singolare, plurale.</div>
{_h("1. CHE: SENZA PREPOSIZIONE")}
{_tbl(["funzione", "esempio", "perché"], che, "8.6pt", ["24mm", None, "46mm"])}
{_h("2. CUI: DOPO UNA PREPOSIZIONE")}
{_tbl(["preposizione + cui", "esempio", "il verbo vuole…"], cui, "8.6pt", ["32mm", None, "46mm"])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. IN CUI O DOVE?</b><br>Per un luogo si può dire anche <b>dove</b>: <i>la via <b>in cui</b> abito = la via <b>dove</b> abito</i>. Per il tempo: <i>il giorno <b>in cui</b> sono arrivata</i>.</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. IL QUALE (DA RICONOSCERE)</b><br>Nello scritto formale: <i>il quale, la quale, i quali, le quali</i> (<i>la signora <b>con la quale</b> parli</i> = <i>con cui</i>). Nel parlato si usa poco.</div></div>
{_dont([("La via che abito.", "La via <b>in cui</b> abito."), ("La signora che parlo sempre.", "La signora <b>con cui</b> parlo."),
        ("Un'idea che parla da anni.", "Un'idea <b>di cui</b> parla."), ("La ragazza cui esco.", "<b>con</b> cui esco"), ("Il libro cui leggo.", "Il libro <b>che</b> leggo.")])}""",
    20, """<p>In portoghese <i>que</i> va bene quasi sempre nel parlato (<i>a rua que eu moro</i>): lo studente dice <i>la via che abito</i>. Metodo: guardare il verbo della seconda frase: <i>abitare <b>in</b>, parlare <b>con / di</b></i> → la preposizione va davanti a <i>cui</i>. Senza preposizione → <i>che</i>. <i>Cui</i> si pronuncia [kùi], due vocali.</p>""")


def si_impersonale(b):
    """A2 Ponte 17: si impersonale (si + 3a sing.), si + verbo plurale con nome plurale, è vietato / è obbligatorio / bisogna + infinito."""
    si = [("<b>si</b> + verbo (3ª persona singolare)", "Qui <b>si paga</b> prima. · In Italia <b>si mangia</b> tardi. · <b>Non si fuma</b>."),
          ("<b>si</b> + verbo singolare + nome singolare", "Il cappuccino <b>si beve</b> la mattina. · Il portone <b>si chiude</b>."),
          ("<b>si</b> + verbo plurale + nome plurale", "Le bici <b>si mettono</b> in cortile. · <b>Si vendono</b> biglietti."),
          ("<b>si può / si deve</b> + infinito", "Qui <b>si può</b> pagare dopo. · <b>Si deve</b> chiudere il portone.")]
    reg = [("<b>è vietato</b> + infinito", "non si può (regola)", "<b>È vietato</b> fumare. · <b>È vietato</b> lasciare le bici nell'ingresso."),
           ("<b>è obbligatorio</b> + infinito", "si deve (regola)", "<b>È obbligatorio</b> fare la raccolta differenziata."),
           ("<b>è permesso</b> + infinito", "si può", "<b>È permesso</b> entrare con il cane."),
           ("<b>bisogna</b> + infinito", "è necessario", "<b>Bisogna</b> arrivare presto. (unità 14)")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il si impersonale, è vietato", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con il <b>si impersonale</b> parliamo di regole e abitudini <b>di tutti</b>, senza dire chi fa l'azione: <i>Qui <b>si paga</b> prima</i> (= tutti pagano prima). È come il portoghese <i>a gente</i> / <i>se</i>: <i>aqui se paga antes</i>. Per le regole scritte si usa anche <b>è vietato / è obbligatorio + infinito</b>.</div>
{_h("1. IL SI IMPERSONALE")}
{_tbl(["forma", "esempio"], si, "8.6pt", ["60mm", None])}
<p class="small" style="margin:.6mm 0">Con un nome <b>plurale</b> il verbo va al <b>plurale</b>: <i>si mettono le bici, si vendono biglietti</i>. Negazione: <b>non si</b> + verbo (<i>non si stende sul balcone</i>). Con i verbi riflessivi: <b>ci si</b> (<i>ci si siede, ci si alza presto</i>), da riconoscere.</p>
{_h("2. LE REGOLE")}
{_tbl(["espressione", "significa", "esempio"], reg, "8.6pt", ["40mm", "32mm", None])}
<p class="small" style="margin:.6mm 0">Sui cartelli spesso solo: <b>vietato fumare</b>, <b>vietato l'ingresso</b>, <b>obbligatorio il casco</b>. Il contrario di <i>vietato</i> è <i>permesso / consentito</i>.</p>
{_dont([("Qui paga prima.", "Qui <b>si</b> paga prima."), ("Si mette le bici in cortile.", "Si <b>mettono</b> le bici."), ("È vietato di fumare.", "È vietato fumare."),
        ("Si non fuma.", "<b>Non si</b> fuma."), ("È obbligatorio che chiudere.", "È obbligatorio chiudere.")])}""",
    20, """<p>Nel parlato brasiliano si dice spesso <i>aqui paga antes</i>, senza <i>se</i>: lo studente omette <i>si</i>. E dice <i>si vende case</i> (come <i>vende-se casas</i> nel parlato): in italiano <i>si vendono case</i>. Dopo <i>è vietato / obbligatorio</i> nessuna preposizione (non <i>di</i>, non <i>a</i>).</p>""")


def connettivi_email(b):
    """A2 Ponte 18: connettivi (infatti, invece, quindi, però, comunque) + la mail formale e informale."""
    con = [("<b>però</b>", "contrasto (= ma)", "Sara vuole venire, <b>però</b> sabato io lavoro. · È un divano, <b>però</b> è comodo."),
           ("<b>invece</b>", "il contrario, un confronto", "In Italia si scrive <i>cordiali saluti</i>; in Brasile, <b>invece</b>, <i>um abraço</i>. · <b>invece di</b> + infinito"),
           ("<b>infatti</b>", "conferma, spiega", "Fa caldo: <b>infatti</b> ieri c'erano 32 gradi."),
           ("<b>quindi</b>", "conseguenza (= allora)", "Le bici sono per terra, <b>quindi</b> i bambini non giocano."),
           ("<b>comunque</b>", "in ogni caso, anyway", "Sabato lavoro. <b>Comunque</b> possiamo venire domenica.")]
    mail = [("saluto", "<b>Gentile</b> signora Bianchi, · <b>Gentile</b> ragionier Ferri, · Buongiorno,", "<b>Ciao</b> Sara! · <b>Cara</b> Sara, · <b>Caro</b> Luca,"),
            ("inizio", "<b>Le scrivo per</b> chiedere / informare… · Mi chiamo…", "Come stai? · <b>Ti scrivo per</b>…"),
            ("richiesta", "<b>Potrebbe</b>…? · <b>Vorrei sapere</b> se…", "<b>Puoi</b>…? · <b>Fammi sapere!</b>"),
            ("chiusura", "<b>La ringrazio</b> e resto in attesa di una Sua risposta.", "Un bacio a tutti! · A presto!"),
            ("firma", "<b>Cordiali saluti</b>, + nome e cognome", "<b>Un abbraccio</b>, + nome")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i connettivi e la mail", "")}
<div class="box" style="margin-top:0"><h4>CHE COSA SONO?</h4>I <b>connettivi</b> sono piccole parole che uniscono le frasi e mostrano il rapporto tra le idee: contrasto, conseguenza, conferma. Rendono un testo chiaro e naturale. In una <b>mail</b> cambiano anche il saluto, il pronome (<i>Lei</i> o <i>tu</i>) e la firma.</div>
{_h("1. I CONNETTIVI")}
{_tbl(["connettivo", "per…", "esempio"], con, "8.6pt", ["22mm", "36mm", None])}
<p class="small" style="margin:.6mm 0"><b>Però</b> e <b>invece</b> possono andare anche dopo il soggetto o alla fine: <i>Io, <b>invece</b>, lavoro. · Hai ragione, <b>però</b>.</i> <b>Infatti!</b> da solo = <i>Exatamente! / Pois é!</i></p>
{_h("2. LA MAIL: FORMALE O INFORMALE?")}
{_tbl(["parte", "formale (Lei)", "informale (tu)"], mail, "8.4pt", ["20mm", None, None])}
{_dont([("Comunque = como?", "<b>comunque</b> = de qualquer forma"), ("Prezado signor Ferri,", "<b>Gentile</b> signor Ferri,"),
        ("Att., Júlia", "<b>Cordiali saluti</b>, Júlia …"), ("Invece dormire in albergo", "<b>Invece di</b> dormire"), ("Gentile Ferri, come stai?", "come <b>sta</b>?")])}""",
    20, """<p>Falsi amici: <i>comunque</i> non è <i>como</i>; <i>infatti</i> conferma (<i>de fato, realmente</i>); <i>invece</i> = <i>em vez / por outro lado</i>. Nelle mail formali gli italiani non usano <i>abbraccio</i> né <i>bacio</i>: <i>Cordiali saluti</i> (o <i>Distinti saluti</i>, più freddo). Titoli: <i>dottore / dottoressa</i> (laureati), <i>ragioniere</i>, <i>avvocato</i>, <i>ingegnere</i>.</p>""")


def verbi_preposizione(b):
    """A2 Ponte 20: verbi + a / di + infinito; verbi senza preposizione."""
    va = [("cominciare <b>a</b>", "Ho cominciato <b>a</b> studiare a maggio."), ("continuare <b>a</b>", "Ho continuato <b>a</b> parlare."),
          ("provare <b>a</b>", "Prova <b>a</b> respirare."), ("aiutare qualcuno <b>a</b>", "Chiara mi ha aiutato <b>a</b> ripassare."),
          ("imparare <b>a</b> · riuscire <b>a</b>", "Ho imparato <b>a</b> guidare. · Non riesco <b>a</b> dormire.")]
    vd = [("finire <b>di</b>", "Non ho finito <b>di</b> ripassare."), ("smettere <b>di</b>", "Smetti <b>di</b> preoccuparti!"),
          ("decidere <b>di</b>", "Ho deciso <b>di</b> non bere il caffè."), ("dimenticare <b>di</b> · ricordarsi <b>di</b>", "Ho dimenticato <b>di</b> dire una data. · Ricordati <b>di</b> portare il documento."),
          ("promettere <b>di</b> · cercare <b>di</b>", "Ha promesso <b>di</b> smettere. · Cerco <b>di</b> dormire."), ("avere paura <b>di</b> · sperare <b>di</b>", "Ho paura <b>di</b> dimenticare. · Spero <b>di</b> passare.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: verbi + a / di + infinito", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Quando un verbo è seguito da un altro verbo all'infinito, spesso in mezzo c'è una <b>preposizione</b>: <b>a</b> o <b>di</b>. Non c'è una regola sicura: bisogna <b>impararli insieme</b>, come una parola sola (<i>cominciare a, finire di</i>). Un aiuto: molti verbi di <b>inizio e movimento</b> vogliono <i>a</i>; molti verbi di <b>fine, decisione e memoria</b> vogliono <i>di</i>.</div>
{_h("1. VERBI + A + INFINITO")}
{_tbl(["verbo", "esempio"], va, "8.6pt", ["46mm", None])}
{_h("2. VERBI + DI + INFINITO")}
{_tbl(["verbo", "esempio"], vd, "8.6pt", ["46mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. SENZA PREPOSIZIONE</b><br><i>dovere, potere, volere, sapere</i> · <i>preferire, desiderare</i> · <i>piacere</i>: <i>Voglio dormire. · Preferisco restare. · Mi piace studiare.</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. ANCHE VERBI DI MOVIMENTO + A</b><br><i>andare, venire, uscire, tornare</i> + <b>a</b> + infinito: <i>Vado <b>a</b> studiare in biblioteca. · Vieni <b>a</b> mangiare da me?</i></div></div>
{_dont([("Ho cominciato studiare.", "cominciato <b>a</b> studiare"), ("Ho deciso a partire.", "deciso <b>di</b> partire"), ("Smetti preoccuparti!", "Smetti <b>di</b>…"),
        ("Voglio di dormire.", "Voglio dormire."), ("Mi ha aiutato di ripassare.", "aiutato <b>a</b> ripassare")])}""",
    20, """<p>Il portoghese ha preposizioni simili ma non uguali: <i>começar a</i> = <i>cominciare a</i> (facile), ma <i>decidir</i> + infinito senza preposizione → <i>decidere <b>di</b></i>; <i>parar de</i> → <i>smettere <b>di</b></i>; <i>tentar</i> → <i>provare <b>a</b></i> / <i>cercare <b>di</b></i>; <i>esquecer de</i> → <i>dimenticare <b>di</b></i>. Far creare una lista personale "a / di" e aggiungere i verbi nuovi delle prossime unità.</p>""")


def prima_di_dopo(b):
    """A2 Ponte 21: prima di + infinito / nome; dopo + nome; dopo aver / essere + participio (ricettivo)."""
    pr = [("prima di + <b>infinito</b>", "<b>Prima di partire</b> chiudo il gas. · Metto la sveglia <b>prima di andare</b> a letto."),
          ("prima di + verbo riflessivo", "<b>Prima di vestirmi</b> faccio la doccia. · <b>Prima di alzarti</b>, guarda l'ora!"),
          ("prima di + <b>nome</b>", "<b>Prima della</b> partenza · <b>prima di</b> cena · <b>prima delle</b> sette"),
          ("prima (avverbio)", "<b>Prima</b> faccio la valigia, <b>poi</b> chiamo un taxi.")]
    do = [("dopo + <b>nome</b>", "<b>Dopo</b> cena · <b>dopo il</b> lavoro · <b>dopo le</b> sei"),
          ("dopo <b>aver</b> + participio", "<b>Dopo aver chiuso</b> la porta, ho controllato tutto."),
          ("dopo <b>essere</b> + participio (-o/-a/-i/-e)", "<b>Dopo essere arrivata</b> alla stazione, Giulia ha visto…"),
          ("dopo (avverbio)", "Prima mangiamo, <b>dopo</b> andiamo al mare.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: prima di / dopo", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con <b>prima di</b> e <b>dopo</b> mettiamo due azioni in ordine. Quando la persona è la stessa nelle due azioni, il secondo verbo non si coniuga: <b>prima di</b> + <b>infinito</b> (<i>Prima di partire, chiudo il gas</i>). Per l'azione già finita si usa <b>dopo aver / essere</b> + <b>participio passato</b>: per ora basta riconoscerlo.</div>
{_h("1. PRIMA DI")}
{_tbl(["struttura", "esempio"], pr, "8.6pt", ["46mm", None])}
{_h("2. DOPO")}
{_tbl(["struttura", "esempio"], do, "8.6pt", ["46mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. L'ORDINE DELLA FRASE</b><br>Le due parti si possono invertire: <i>Prima di partire, chiudo il gas.</i> = <i>Chiudo il gas prima di partire.</i> L'azione con <i>prima di</i> succede <b>dopo</b>!</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. AVER O ESSERE?</b><br>Come nel passato prossimo: <i>ho chiuso</i> → <b>dopo aver chiuso</b>; <i>sono arrivato</i> → <b>dopo essere arrivato</b>. <i>Aver</i> = <i>avere</i> senza la <i>-e</i>.</div></div>
{_dont([("Prima partire, chiudo il gas.", "<b>Prima di</b> partire"), ("Prima di parto…", "Prima di <b>partire</b>"), ("Prima di mi vestire.", "Prima di <b>vestirmi</b>"),
        ("Dopo di mangiare…", "<b>Dopo aver mangiato</b>… / <b>Dopo</b> pranzo…"), ("Prima de cena.", "Prima <b>di</b> cena")])}""",
    26, """<p>Il portoghese usa <i>antes de / depois de</i> + infinito per tutte e due: lo studente dice <i>dopo di mangiare</i>. In italiano <i>dopo</i> + infinito semplice è raro: si usa <b>dopo aver mangiato</b> oppure un nome (<i>dopo pranzo</i>). A questo livello pretendere <b>prima di + infinito</b> in produzione; <b>dopo aver + participio</b> solo in comprensione (lo riprenderemo al B1). Attenzione anche a <i>de</i> → <b>di</b>.</p>""")


def futuro_supposizione(b):
    """A2 Ponte 22: futuro di supposizione; se + futuro, futuro."""
    ir = [("essere", "sarò · sarai · <b>sarà</b> · saremo · sarete · <b>saranno</b>"), ("avere", "avrò · avrai · <b>avrà</b> · avremo · avrete · <b>avranno</b>"),
          ("esserci", "<b>ci sarà</b> · <b>ci saranno</b>"), ("fare · stare", "<b>farà</b>, faranno · <b>starà</b>, staranno"),
          ("venire · andare", "<b>verrà</b>, verranno · <b>andrà</b>, andranno")]
    us = [("supposizione sul <b>presente</b>", "Dov'è Bruno? <b>Sarà</b> al cinema. (= forse è al cinema)"),
          ("ora ed età", "Che ore sono? <b>Saranno</b> le nove. · Quanti anni ha? <b>Avrà</b> settant'anni."),
          ("numeri e quantità", "<b>Ci saranno</b> trentotto gradi. · <b>Saranno</b> cento persone."),
          ("futuro vero", "Domani <b>farà</b> caldo. · Il tecnico <b>arriverà</b> oggi pomeriggio.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il futuro di supposizione · se + futuro", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il futuro semplice (unità 07) non parla solo del futuro. Quando <b>non siamo sicuri</b> di una cosa di <b>adesso</b>, usiamo il futuro: <i>Sarà in biblioteca</i> = <i>forse è in biblioteca</i>. Si usa soprattutto con <b>essere</b> e <b>avere</b>. Con <b>se</b> + futuro facciamo ipotesi sul futuro: <i>Se pioverà, dormiremo.</i></div>
{_h("1. I FUTURI PIÙ USATI")}
{_tbl(["verbo", "futuro"], ir, "8.6pt", ["32mm", None])}
{_h("2. FUTURO O SUPPOSIZIONE?")}
{_tbl(["uso", "esempio"], us, "8.6pt", ["46mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. SE + FUTURO, FUTURO</b><br><i>Se domani <b>farà</b> caldo, <b>lavorerò</b> da casa.</i> · <i>Se il tecnico non <b>verrà</b>, <b>lavoreremo</b> da casa.</i> Nel parlato si usa anche il presente: <i>Se piove, resto a casa.</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. CERTO O NON CERTO?</b><br><i>Bruno <b>è</b> al cinema.</i> → lo so. <br><i>Bruno <b>sarà</b> al cinema.</i> → penso, ma non lo so. <br>Parole utili: <i>mah…, forse, probabilmente</i>.</div></div>
{_dont([("Deve essere in biblioteca.", "<b>Sarà</b> in biblioteca."), ("Quanti gradi saranno qui?", "Quanti gradi <b>ci saranno</b> qui?"), ("Saranno le nove ore.", "<b>Saranno le nove.</b>"),
        ("Averà caldo.", "<b>Avrà</b> caldo."), ("Esserà al cinema.", "<b>Sarà</b> al cinema.")])}""",
    29, """<p>Il portoghese esprime la supposizione con <i>deve estar</i>, <i>será que…?</i> o <i>acho que</i>. Lo studente traduce <i>deve essere</i>: non è sbagliato, ma l'italiano parlato preferisce <b>sarà</b>. Far notare il contrasto <i>Bruno è / sarà al cinema</i> con la voce (certezza / dubbio). Nelle frasi con <i>se</i> accettare anche presente + presente (<i>Se piove, resto a casa</i>), molto comune nel parlato.</p>""")


def esclamazioni_bello_buono(b):
    """A2 Ponte 23: che…!, quanto…!, com'è…!; bello / buono / grande davanti al nome."""
    es = [("<b>Che</b> + nome / aggettivo", "<b>Che</b> caldo! · <b>Che</b> bella voce! · <b>Che</b> bello! · <b>Che</b> vergogna!"),
          ("<b>Quanto / quanta / quanti / quante</b> + nome", "<b>Quanta</b> gente! · <b>Quanti</b> ricordi! · <b>Quante</b> foto!"),
          ("<b>Quanto</b> + verbo + aggettivo", "<b>Quanto</b> siete abbronzati! · <b>Quanto</b> è caro!"),
          ("<b>Com'è / come sono</b> + aggettivo", "<b>Com'è</b> brava la cantante! · <b>Come sono</b> buone!")]
    be = [("bel", "bei", "<b>bel</b> mare · <b>bei</b> ricordi (come <i>il / i</i>)"),
          ("bello", "begli", "<b>bello</b> spettacolo · <b>begli</b> occhiali (come <i>lo / gli</i>)"),
          ("bell'", "begli", "<b>bell'</b>albergo · <b>begli</b> alberghi (come <i>l' / gli</i>)"),
          ("bella / bell'", "belle", "<b>bella</b> voce · <b>bell'</b>idea · <b>belle</b> canzoni (come <i>la / l' / le</i>)")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: le esclamazioni · bello, buono, grande", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per esprimere entusiasmo o sorpresa usiamo <b>che…!</b>, <b>quanto…!</b> e <b>com'è…!</b>. Gli aggettivi <b>bello</b> e <b>buono</b>, quando vanno <b>prima</b> del nome, cambiano forma come gli articoli: <i>un <b>bel</b> mare, un <b>buon</b> vino</i>. Dopo il nome o dopo <i>essere</i> non cambiano: <i>Il mare è <b>bello</b>.</i></div>
{_h("1. LE ESCLAMAZIONI")}
{_tbl(["struttura", "esempio"], es, "8.6pt", ["56mm", None])}
{_h("2. BELLO PRIMA DEL NOME")}
{_tbl(["singolare", "plurale", "esempio"], be, "8.6pt", ["24mm", "18mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. BUONO PRIMA DEL NOME</b><br>Come <i>un / uno / una / un'</i>: <b>buon</b> vino, <b>buon</b> appetito · <b>buono</b> stipendio · <b>buona</b> pizza · <b>buon'</b>idea. Plurale regolare: <b>buoni</b>, <b>buone</b>.</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. GRANDE</b><br>Prima del nome può diventare <b>gran</b>: <i>un <b>gran</b> caldo, una <b>gran</b> festa</i>. Prima del nome spesso cambia significato: <i>un <b>grande</b> uomo</i> (importante) / <i>un uomo <b>grande</b></i> (alto, grosso).</div></div>
{_dont([("Che bello mare!", "Che <b>bel</b> mare!"), ("Che belli occhiali!", "Che <b>begli</b> occhiali!"), ("Quanto gente!", "<b>Quanta</b> gente!"),
        ("Un buono vino.", "Un <b>buon</b> vino."), ("Che una bella voce!", "Che bella voce!")])}""",
    26, """<p>In portoghese <i>Que lindo!</i>, <i>Quanta gente!</i>, <i>Como é bonita!</i> funzionano come in italiano: la struttura è facile. Il problema sono le <b>forme</b> di <i>bello</i> (lo studente dice <i>bello mare, belli occhiali</i>) e l'articolo dopo <i>che</i> (<i>che una bella voce</i> → <b>che bella voce</b>). Trucco: <i>bello</i> si comporta come l'articolo determinativo, <i>buono</i> come l'indeterminativo. Ripassare gli articoli dell'A1 prima della tabella.</p>""")


def indefiniti(b):
    """A2 Ponte 24: qualche, qualcuno, qualcosa, ogni, ognuno, nessuno, niente."""
    ag = [("<b>qualche</b> + nome <b>singolare</b>", "= alcuni / alcune", "Porto <b>qualche</b> birra. · <b>Qualche</b> vicino è rimasto."),
          ("<b>ogni</b> + nome <b>singolare</b>", "= tutti / tutte", "<b>Ogni</b> negozio è chiuso. · <b>ogni</b> anno, <b>ogni</b> giorno"),
          ("<b>nessun / nessuna</b> + nome", "= zero", "Non c'è <b>nessun</b> bar aperto. · <b>nessuna</b> farmacia")]
    pr = [("<b>qualcuno</b>", "una persona (non so chi)", "C'è <b>qualcuno</b> nel palazzo. · <b>Qualcuno</b> vuole ancora lasagne?"),
          ("<b>qualcosa</b>", "una cosa (non so quale)", "<b>Ognuno</b> porta <b>qualcosa</b>. · Vuoi <b>qualcosa</b> da bere?"),
          ("<b>ognuno / ognuna</b>", "ogni persona", "<b>Ognuno</b> porta un piatto."),
          ("<b>nessuno</b>", "zero persone", "<b>Non</b> c'è <b>nessuno</b>. · <b>Nessuno</b> le fa così."),
          ("<b>niente</b> (= nulla)", "zero cose", "<b>Non</b> ho <b>niente</b> da fare. · <b>Non</b> c'è <b>niente</b> nel frigo.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: gli indefiniti", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Gli <b>indefiniti</b> indicano persone o cose senza dire esattamente quali o quante: <i>qualcuno, qualcosa, nessuno, niente, ogni, ognuno, qualche</i>. Alcuni vanno <b>con un nome</b> (aggettivi: <i>ogni negozio</i>), altri <b>da soli</b> (pronomi: <i>c'è qualcuno</i>).</div>
{_h("1. CON UN NOME")}
{_tbl(["forma", "significato", "esempio"], ag, "8.6pt", ["42mm", "28mm", None])}
{_h("2. DA SOLI")}
{_tbl(["forma", "significato", "esempio"], pr, "8.6pt", ["30mm", "40mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. LA DOPPIA NEGAZIONE</b><br>Dopo il verbo: <b>non</b> + verbo + <b>nessuno / niente</b>: <i>Non c'è nessuno. Non ho niente.</i> Prima del verbo: niente <i>non</i>: <i><b>Nessuno</b> le fa così. <b>Niente</b> è impossibile.</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. SEMPRE SINGOLARE</b><br><i>qualche</i> e <i>ogni</i> vogliono il nome e il verbo al <b>singolare</b>, anche se il significato è plurale: <i><b>Ogni</b> negozio <b>è</b> chiuso. <b>Qualche</b> vicino <b>è</b> rimasto.</i></div></div>
{_dont([("Porto qualche birre.", "qualche <b>birra</b>"), ("Ogni negozi sono chiusi.", "Ogni <b>negozio è</b> chiuso."), ("C'è nessuno.", "<b>Non</b> c'è nessuno."),
        ("Nessuno non le fa così.", "<b>Nessuno</b> le fa così."), ("Ho niente da fare.", "<b>Non</b> ho niente da fare.")])}""",
    26, """<p>In portoghese <i>não tem ninguém</i>, <i>não tenho nada</i> funzionano come in italiano (doppia negazione): è facile. Gli errori sono due: il <b>plurale</b> dopo <i>qualche</i> e <i>ogni</i> (pensano ad <i>alguns</i>, <i>todos</i>) e <i>non</i> davanti a <i>nessuno</i> quando sta all'inizio della frase. <i>Qualche</i> = <i>alguns/algumas</i> ma con il singolare; <i>ogni</i> = <i>cada</i>; <i>ognuno</i> = <i>cada um</i>.</p>""")


def pronomi_combinati(b):
    """A2 Ponte 25: pronomi combinati (ricettivo): me lo, te lo, glielo, ce lo, ve lo."""
    tb = [("mi → <b>me</b>", "<b>me lo</b>", "<b>me la</b>", "<b>me li</b>", "<b>me le</b>"),
          ("ti → <b>te</b>", "<b>te lo</b>", "<b>te la</b>", "<b>te li</b>", "<b>te le</b>"),
          ("gli / le / Le → <b>glie-</b>", "<b>glielo</b>", "<b>gliela</b>", "<b>glieli</b>", "<b>gliele</b>"),
          ("ci → <b>ce</b>", "<b>ce lo</b>", "<b>ce la</b>", "<b>ce li</b>", "<b>ce le</b>"),
          ("vi → <b>ve</b>", "<b>ve lo</b>", "<b>ve la</b>", "<b>ve li</b>", "<b>ve le</b>")]
    ex = [("Mi presti <b>la bici</b>?", "<b>Te la</b> presto."), ("Mi lasci <b>le chiavi</b>?", "<b>Te le</b> lascio."),
          ("Riporti <b>l'ombrellone</b> alla signora?", "Sì, <b>glielo</b> riporto domenica."), ("Mandi <b>la cartolina</b> a Marco?", "Sì, <b>gliela</b> mando."),
          ("Chi vi presta <b>la macchina</b>?", "<b>Ce la</b> presta la mamma di Marco.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i pronomi combinati", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Quando in una frase ci sono un pronome <b>indiretto</b> (a chi?) e un pronome <b>diretto</b> (che cosa?), si mettono insieme: prima l'indiretto, poi il diretto. L'indiretto cambia la <i>i</i> in <b>e</b>: <i>mi + lo</i> → <b>me lo</b>. Con <i>gli, le</i> e <i>Le</i> si scrive tutto attaccato: <b>glielo, gliela</b>. A questo livello basta <b>capirli</b> e usare <i>me lo / te lo</i>.</div>
{_h("1. LE FORME")}
{_tbl(["indiretto", "+ lo", "+ la", "+ li", "+ le"], tb, "8.6pt", ["44mm", None, None, None, None])}
{_h("2. DOMANDA E RISPOSTA")}
{_tbl(["domanda", "risposta"], ex, "8.6pt", ["70mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. DOVE SI METTONO?</b><br>Prima del verbo: <i><b>Te lo</b> presto.</i> Con l'infinito e l'imperativo (tu) si attaccano alla fine: <i>Puoi prestar<b>melo</b>? · Prestami la bici → Presta<b>mela</b>!</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. GLIELO = A LUI, A LEI, A LEI (formale)</b><br><i>Glielo</i> va bene per tutti e tre: <i>Lo do a Marco / a Giulia / a Lei, signora</i> → <b>Glielo</b> do. Il contesto dice chi è.</div></div>
{_dont([("Mi lo presti?", "<b>Me lo</b> presti?"), ("Ti la presto.", "<b>Te la</b> presto."), ("Lo te presto.", "<b>Te lo</b> presto."),
        ("Gli lo riporto.", "<b>Glielo</b> riporto."), ("Le la mando.", "<b>Gliela</b> mando.")])}""",
    28, """<p>In portoghese parlato i pronomi combinati quasi non si usano (<i>Empresta pra mim? — Empresto.</i>), quindi lo studente li evita. A livello A2 l'obiettivo è <b>riconoscerli</b> nell'ascolto e usare in produzione solo <i>me lo / te lo / me la / te la</i> nelle frasi di ogni giorno (<i>Me lo presti? Te lo do.</i>). <i>Glielo</i> e le forme attaccate all'infinito si riprendono al B1. Accettare risposte senza pronome combinato (<i>Sì, la presto a te</i>) se il significato è chiaro, ma riformularle.</p>""")


def nomi_alterati(b):
    """A2 Ponte 26: nomi alterati (-ino, -etto, -one, -accio) e plurali irregolari (le braccia, le dita, le uova)."""
    suf = [("<b>-ino / -ina</b>", "piccolo, carino", "il tavolo → il tavol<b>ino</b> · la cucina → il cucin<b>ino</b> · poverino!"),
           ("<b>-etto / -etta</b>", "piccolo, carino", "la casa → la cas<b>etta</b> · il giardino → il giardin<b>etto</b>"),
           ("<b>-one</b>", "grande", "il letto → il lett<b>one</b> · il bicchiere → il bicchier<b>one</b> · un abbracci<b>one</b>"),
           ("<b>-accio / -accia</b>", "brutto, cattivo", "il tempo → il temp<b>accio</b> · la parola → la parol<b>accia</b>")]
    irr = [("il braccio", "le <b>braccia</b>"), ("il dito", "le <b>dita</b>"), ("il ginocchio", "le <b>ginocchia</b>"), ("il labbro", "le <b>labbra</b>"),
           ("l'osso", "le <b>ossa</b>"), ("l'uovo", "le <b>uova</b>"), ("il paio", "le <b>paia</b>"), ("il lenzuolo", "le <b>lenzuola</b>")]
    irr2 = [("la mano", "le <b>mani</b>"), ("l'uomo", "gli <b>uomini</b>"), ("il bue", "i <b>buoi</b>"), ("la radio · la foto · il caffè", "le radio · le foto · i caffè")]
    rows = [(irr[i][0], irr[i][1], irr[i + 4][0], irr[i + 4][1]) for i in range(4)]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i nomi alterati e i plurali irregolari", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con un <b>suffisso</b> alla fine del nome si dice com'è la cosa: piccola, grande, brutta. <i>Una casa piccola e carina</i> → <b>una casetta</b>. Alcuni nomi del corpo e poche altre parole hanno un plurale in <b>-a</b>: <i>il braccio → le braccia</i>. Questi plurali sono <b>femminili</b>.</div>
{_h("1. I SUFFISSI")}
{_tbl(["suffisso", "significa", "esempi"], suf, "8.6pt", ["30mm", "30mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>ATTENZIONE: I FALSI ALTERATI</b><br>Alcune parole sembrano alterate, ma sono parole nuove: <i>il panino</i> (non è un pane piccolo), <i>il bottone</i>, <i>il limone</i>, <i>il cerotto</i>, <i>il mattone</i>. Si usano come parole normali.</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>-ONE DIVENTA MASCHILE</b><br>Spesso un nome femminile con <i>-one</i> diventa maschile: <i>la porta → il portone</i>, <i>la finestra → il finestrone</i>. Con <i>-ino</i> a volte succede lo stesso: <i>la cucina → il cucinino</i>.</div></div>
{_h("2. PLURALI IN -A (FEMMINILI)")}
{_tbl(["singolare", "plurale", "singolare", "plurale"], rows, "8.6pt", ["38mm", None, "38mm", None])}
<p style="font-size:8.6pt;margin:1mm 0">L'aggettivo è femminile plurale: <i>le braccia <b>rosse</b>, le uova <b>fresche</b>, le dita <b>gonfie</b></i>.</p>
{_h("3. ALTRI PLURALI DA RICORDARE")}
{_tbl(["singolare", "plurale"], irr2, "8.6pt", ["70mm", None])}
{_dont([("Ho i bracci rossi.", "Ho <b>le braccia rosse</b>."), ("Mi fanno male due diti.", "Mi fanno male due <b>dita</b>."),
        ("Ho comprato sei uovi.", "Ho comprato sei <b>uova</b>."), ("Le uova sono freschi.", "Le uova sono <b>fresche</b>."), ("Ho le mane fredde.", "Ho le <b>mani</b> fredde.")])}""",
    26, """<p>In portoghese <i>-inho</i> si usa moltissimo (<i>cafezinho, rapidinho</i>); in italiano gli alterati sono meno frequenti e non si possono inventare con ogni parola: insegnare quelli più comuni come vocabolario. <i>-one</i> corrisponde a <i>-ão</i> (<i>casarão</i> → <i>casone</i>). Per i plurali in <i>-a</i> il problema è l'accordo: in portoghese <i>os braços</i> è maschile, in italiano <i>le braccia</i> è femminile.</p>""")


def discorso_indiretto_tonici(b):
    """A2 Ponte 27: discorso indiretto (dice che / ha detto che) e pronomi tonici."""
    ind = [("«Vado a Milano.»", "Dice che <b>va</b> a Milano.", "Ha detto che <b>va</b> a Milano."),
           ("«Sono stanca.»", "Dice che <b>è</b> stanca.", "Ha detto che <b>è</b> stanca."),
           ("«Ho studiato.»", "Dice che <b>ha studiato</b>.", "Ha detto che <b>ha studiato</b>."),
           ("«Il mio esame è giovedì.»", "Dice che <b>il suo</b> esame è giovedì.", "Ha detto che <b>il suo</b> esame è giovedì.")]
    ton = [("io", "mi", "<b>me</b>", "per <b>me</b> · con <b>me</b>"), ("tu", "ti", "<b>te</b>", "per <b>te</b> · secondo <b>te</b>"),
           ("lui / lei / Lei", "lo, gli / la, le / La, Le", "<b>lui / lei / Lei</b>", "con <b>lui</b> · per <b>Lei</b>"),
           ("noi", "ci", "<b>noi</b>", "da <b>noi</b>"), ("voi", "vi", "<b>voi</b>", "senza <b>voi</b>"), ("loro", "li, le / gli", "<b>loro</b>", "a <b>loro</b>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il discorso indiretto e i pronomi tonici", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con il <b>discorso indiretto</b> riportiamo le parole di un'altra persona: <i>«Vado a Milano.»</i> → <i>Il signor Neri <b>dice che</b> va a Milano.</i> I <b>pronomi tonici</b> (<i>me, te, lui, lei…</i>) si usano dopo una preposizione (<i>per te, con me</i>) o quando vogliamo dare importanza alla persona.</div>
{_h("1. DICE CHE / HA DETTO CHE")}
{_tbl(["parole dirette", "dice che…", "ha detto che…"], ind, "8.6pt", ["40mm", None, None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>CHE COSA CAMBIA?</b><br>Cambia la <b>persona</b>: <i>vado → va, sono → è, ho → ha</i>. Cambiano i possessivi: <i>mio → suo</i>. Dopo <i>dice che</i> il tempo resta uguale. <i>Che</i> non si toglie mai.</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>PER INIZIARE UNA NOTIZIA</b><br><i><b>Lo sai che</b> il signor Neri va via?</i> · <i>Hai sentito che…?</i> · <i><b>Chi ti ha detto che</b>…?</i> · <i>Mi ha detto che…</i> · <i>Si dice che…</i></div></div>
{_h("2. I PRONOMI TONICI")}
{_tbl(["soggetto", "atono", "tonico", "esempi"], ton, "8.6pt", ["28mm", "40mm", "30mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. QUANDO SI USANO?</b><br>Dopo le preposizioni: <i>per me, con te, da lui, senza di loro</i>. Per dare enfasi: <i>Mi cerchi?</i> → <i>Cerchi <b>me</b>?</i> (proprio me). Per dire un'opinione: <b>secondo me</b>, <b>per me</b>.</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. ATTENZIONE</b><br>Dopo <i>anche</i> come soggetto: <i><b>Anch'io</b> vado</i> (soggetto) ma <i>Inviti <b>anche me</b>?</i> (oggetto). <i>Da me</i> = a casa mia: <i>Ceniamo <b>da me</b>?</i></div></div>
{_dont([("Vieni con io?", "Vieni con <b>me</b>?"), ("È per tu.", "È per <b>te</b>."), ("Secondo io, sì.", "Secondo <b>me</b>, sì."),
        ("Ha detto vado a Milano.", "Ha detto <b>che va</b> a Milano."), ("Lei dice che lei è stanca.", "Dice che è stanca.")])}""",
    26, """<p>In portoghese brasiliano si dice <i>com eu, pra eu, entre eu e você</i>: lo studente trasferisce l'errore (<i>con io, per tu</i>). Ricordare: dopo ogni preposizione → <b>me, te</b>. Nel discorso indiretto il brasiliano spesso omette <i>che</i> (<i>disse que</i> → ok, ma all'orale <i>ele falou: vou embora</i>): pretendere <i>ha detto che</i>. A livello A2 solo <i>dice che / ha detto che</i> con il tempo che non cambia; la concordanza dei tempi (<i>ha detto che andava</i>) è B1.</p>""")


def congiuntivo_volonta(b):
    """A2 Ponte 29: congiuntivo presente (2): volere che, è importante che, bisogna che, sono contento che, ho paura che; forme irregolari."""
    trig = [("<b>voglio che · preferisco che</b>", "volontà", "<i>Voglio che tutto <b>sia</b> perfetto.</i>"),
            ("<b>è importante che · bisogna che · è meglio che</b>", "necessità", "<i>Bisogna che il tecnico <b>venga</b> domattina.</i>"),
            ("<b>sono contento/a che · mi dispiace che</b>", "emozione", "<i>Sono contenta che <b>abbiate</b> messo tante panchine.</i>"),
            ("<b>ho paura che · spero che</b>", "paura, speranza", "<i>Ho paura che <b>piova</b>. · Spero che non <b>facciano</b> rumore.</i>")]
    irr = [("andare", "<b>vada</b>", "<b>vadano</b>"), ("fare", "<b>faccia</b>", "<b>facciano</b>"), ("venire", "<b>venga</b>", "<b>vengano</b>"),
           ("potere", "<b>possa</b>", "<b>possano</b>"), ("dovere", "<b>debba</b>", "<b>debbano</b>"), ("dire", "<b>dica</b>", "<b>dicano</b>"),
           ("stare · dare", "<b>stia · dia</b>", "<b>stiano · diano</b>"), ("sapere · uscire", "<b>sappia · esca</b>", "<b>sappiano · escano</b>")]
    rows = [(irr[i][0], irr[i][1], irr[i][2], irr[i + 4][0], irr[i + 4][1], irr[i + 4][2]) for i in range(4)]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il congiuntivo presente (2)", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Nell'unità 09 hai usato il congiuntivo dopo <i>penso che, credo che, spero che</i>. Il congiuntivo si usa anche quando <b>vogliamo</b> qualcosa da un'altra persona, quando una cosa è <b>necessaria</b> e quando parliamo di <b>emozioni</b> e <b>paure</b>: <i>Voglio che tu <b>venga</b>. · È importante che <b>sia</b> pronto. · Ho paura che <b>piova</b>.</i></div>
{_h("1. DOPO QUALI ESPRESSIONI?")}
{_tbl(["espressione + che", "per…", "esempio"], trig, "8.6pt", ["58mm", "26mm", None])}
{_h("2. LE FORME IRREGOLARI (io, tu, lui, lei, Lei · loro)")}
{_tbl(["verbo", "io / tu / lui", "loro", "verbo", "io / tu / lui", "loro"], rows, "8.6pt", ["22mm", None, None, "22mm", None, None])}
<p class="small" style="margin:.6mm 0">Regolari: <i>-are → -i</i> (<i>che parli</i>), <i>-ere / -ire → -a</i> (<i>che prenda, che dorma</i>). <i>Essere → sia, siano</i> · <i>avere → abbia, abbiano</i> · <i>noi → -iamo, voi → -iate</i> (<i>che siate, che abbiate</i>).</p>
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>3. STESSO SOGGETTO: INFINITO</b><br><i>Voglio <b>andare</b>.</i> (io voglio, io vado) · <i>Voglio che <b>tu vada</b>.</i> (io voglio, tu vai) · <i>Sono contenta <b>di essere</b> qui.</i> · <i>Ho paura <b>di sbagliare</b>.</i> · <i>È importante <b>arrivare</b> presto.</i> (per tutti)</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. FATTO SICURO: INDICATIVO</b><br><i>So che <b>viene</b>. · Sono sicuro che <b>è</b> pronto. · È vero che <b>piove</b>. · Secondo me <b>è</b> bellissimo.</i> Il congiuntivo dice un desiderio, un'opinione o un'emozione; l'indicativo dice un fatto.</div></div>
{_dont([("Voglio che vieni.", "Voglio che <b>venga</b>."), ("È importante che sei puntuale.", "È importante che tu <b>sia</b> puntuale."),
        ("Voglio che io vado.", "Voglio <b>andare</b>."), ("Sono contenta che siete qui.", "Sono contenta che <b>siate</b> qui."), ("So che venga.", "So che <b>viene</b>.")])}""",
    27, """<p>In portoghese dopo <i>quero que, é importante que, tenho medo que</i> si usa il <i>subjuntivo</i> (<i>quero que você venha</i>): qui il portoghese aiuta! Far notare il parallelo <i>venha → venga, faça → faccia, seja → sia, tenha → abbia</i>. Il vero problema è la forma: lo studente dice <i>vieni, sei</i> perché le forme del presente sono più frequenti. A livello A2 basta il congiuntivo presente; il passato (<i>che abbia fatto</i>) al B1.</p>""")


def consigli_imperativo_pronomi(b):
    """A2 Ponte 30: dare consigli (ti consiglio di, dovresti, perché non…?, è meglio) e l'imperativo con i pronomi (ripasso in uso)."""
    cs = [("<b>Ti consiglio di</b> + infinito", "<i>Ti consiglio di andarci presto.</i>"), ("<b>Dovresti</b> + infinito (condizionale)", "<i>Dovresti fare l'abbonamento.</i>"),
          ("<b>Perché non</b> + presente?", "<i>Perché non vieni con noi sabato?</i>"), ("<b>È meglio</b> + infinito", "<i>È meglio comprare una bici usata.</i>"),
          ("<b>Imperativo</b> (più diretto)", "<i>Vai all'ufficio abbonamenti!</i>")]
    dv = [("io", "dovrei"), ("tu", "<b>dovresti</b>"), ("lui / lei / Lei", "<b>dovrebbe</b>"), ("noi", "dovremmo"), ("voi", "<b>dovreste</b>"), ("loro", "dovrebbero")]
    dvr = [(dv[i][0], dv[i][1], dv[i + 3][0], dv[i + 3][1]) for i in range(3)]
    ip = [("tu: <b>attaccato</b> alla fine", "Compra<b>la</b>! · Chiedi<b>lo</b>! · Porta<b>la</b> con te! · Iscriviti!"),
          ("tu, negativo: prima o attaccato", "Non <b>la</b> comprare! = Non comprar<b>la</b>! · Non preoccupar<b>ti</b>!"),
          ("noi / voi: attaccato", "Chiamiamo<b>lo</b>! · Ditemi tutto!"),
          ("Lei: <b>prima</b> del verbo", "<b>La</b> compri! · <b>Me lo</b> dica! · Non <b>si</b> preoccupi!")]
    mono = [("di' → <b>dimmi</b>", "da' → <b>dammi</b>", "fa' → <b>fammi</b>", "va' → <b>vacci</b>", "sta' → <b>stammi</b> bene")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: dare consigli e l'imperativo con i pronomi", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per dare un consiglio in italiano ci sono molti modi, dal più gentile al più diretto: <i>ti consiglio di…, dovresti…, perché non…?, è meglio…</i> e l'imperativo. Con l'imperativo i pronomi (<i>lo, la, mi, ci, ti</i>) si <b>attaccano</b> al verbo: <i>Comprala! Dimmi!</i> (unità 04 e 08).</div>
{_h("1. I CONSIGLI")}
{_tbl(["struttura", "esempio"], cs, "8.6pt", ["62mm", None])}
<div class="two"><div>{_h("2. DOVERE AL CONDIZIONALE")}
{_tbl(["persona", "dovere", "persona", "dovere"], dvr, "8.6pt", ["24mm", None, "24mm", None])}</div>
<div>{_h("ATTENZIONE: NIENTE DI")}
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><i>Ti consiglio <b>di</b> andare.</i> (con <i>di</i>)<br><i>Dovresti andare.</i> (senza <i>di</i>)<br><i>È meglio andare.</i> (senza <i>di</i>)<br><i>Ti consiglio <b>il</b> mercatino.</i> (+ nome)</div></div></div>
{_h("3. L'IMPERATIVO CON I PRONOMI")}
{_tbl(["persona", "esempi"], ip, "8.6pt", ["52mm", None])}
{_h("4. DI', DA', FA', VA', STA' + PRONOME: LA CONSONANTE RADDOPPIA")}
{_tbl(["dire", "dare", "fare", "andare", "stare"], mono, "8.6pt")}
{_dont([("Ti consiglio andare presto.", "Ti consiglio <b>di</b> andare presto."), ("Dovresti di iscriverti.", "Dovresti iscriverti."),
        ("La compra! (a un amico)", "<b>Comprala!</b>"), ("Dami il tuo numero.", "<b>Dammi</b> il tuo numero."), ("Non ti preoccupi! (a un amico)", "Non preoccupar<b>ti</b>!")])}""",
    26, """<p>In portoghese brasiliano si dice <i>me dá, me fala, compra ela</i>: il pronome va prima o resta separato. In italiano con <i>tu</i> il pronome si <b>attacca</b> alla fine (<i>dammi, dimmi, comprala</i>) e con i monosillabi la consonante raddoppia. <i>Non ti preoccupi</i> è la forma di <i>Lei</i> sbagliata: con un amico <i>non preoccuparti</i>. <i>Dovresti</i> è il condizionale dell'unità 05: è il modo più naturale e gentile per un consiglio.</p>""")


def ordinali_secoli(b):
    """A2 Ponte 31: numeri ordinali (tutti), numeri romani, secoli (il Duecento = il XIII secolo), anni (nel 1088, negli anni Sessanta)."""
    o1 = [("1°", "primo"), ("2°", "secondo"), ("3°", "terzo"), ("4°", "quarto"), ("5°", "quinto"),
          ("6°", "sesto"), ("7°", "settimo"), ("8°", "ottavo"), ("9°", "nono"), ("10°", "decimo")]
    o1r = [(o1[i][0], o1[i][1], o1[i + 5][0], o1[i + 5][1]) for i in range(5)]
    o2 = [("11°", "undic<b>esimo</b>", "undici → undic-"), ("20°", "vent<b>esimo</b>", "venti → vent-"), ("23°", "ventitre<b>esimo</b>", "ventitré: la <i>e</i> resta"),
          ("100°", "cent<b>esimo</b>", "cento → cent-"), ("1000°", "mill<b>esimo</b>", "mille → mill-")]
    sc = [("XI secolo", "1001–1100", "il Mille / l'undicesimo secolo"), ("XII secolo", "1101–1200", "il Millecento"),
          ("XIII secolo", "1201–1300", "il <b>Duecento</b>"), ("XIV secolo", "1301–1400", "il <b>Trecento</b>"),
          ("XVI secolo", "1501–1600", "il <b>Cinquecento</b>"), ("XX secolo", "1901–2000", "il <b>Novecento</b>"), ("XXI secolo", "2001–2100", "il Duemila")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i numeri ordinali e i secoli", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Gli <b>ordinali</b> dicono la posizione (<i>il terzo capitolo, la seconda volta</i>) e sono aggettivi: si accordano con il nome. Per i <b>secoli</b> l'italiano ha due modi: <i>il XIII secolo</i> (il tredicesimo secolo) e <i>il Duecento</i> (gli anni 1200).</div>
<div class="two"><div>{_h("1. DA 1 A 10")}
{_tbl(["", "ordinale", "", "ordinale"], o1r, "8.6pt", ["12mm", None, "12mm", None])}</div>
<div>{_h("2. DA 11: NUMERO + -ESIMO")}
{_tbl(["", "ordinale", "come?"], o2, "8.6pt", ["12mm", "30mm", None])}</div></div>
<p class="small" style="margin:.6mm 0">Si accordano: <i>il prim<b>o</b> giorno, la prim<b>a</b> volta, i prim<b>i</b> giorni, le prim<b>e</b> lezioni</i>. Si scrivono anche con i numeri romani: <i>Giovanni XXIII</i> (ventitreesimo), <i>Luigi XIV</i> (quattordicesimo), <i>il XX secolo</i>.</p>
{_h("3. I SECOLI")}
{_tbl(["numero romano", "anni", "nome"], sc, "8.6pt", ["32mm", "28mm", None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>ATTENZIONE</b><br>Il <i>Duecento</i> è il <b>XIII</b> secolo, non il XII: si conta come in portoghese (<i>século XIII</i> = anos 1200). <i>Il Trecento, il Quattrocento</i> si scrivono con la maiuscola.</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>4. GLI ANNI</b><br><b>nel</b> 1088 · <b>nel</b> 2021 · <b>dal</b> 1563 <b>al</b> 1803 · <b>negli anni</b> Sessanta · <b>alla fine del</b> Novecento · <b>all'inizio del</b> secolo. Si leggono come numeri: <i>millenovecentonovanta</i>.</div></div>
{_dont([("La terzo volta.", "La <b>terza</b> volta."), ("Il secolo tredici.", "Il <b>tredicesimo</b> secolo."), ("In 1088.", "<b>Nel</b> 1088."),
        ("Il XIII secolo = il Milletrecento.", "Il XIII secolo = il <b>Duecento</b>."), ("Il undicesimo capitolo.", "L'<b>undicesimo</b> capitolo.")])}""",
    26, """<p>Il portoghese ha <i>décimo primeiro, vigésimo</i>; l'italiano è più regolare: da 11 in poi basta <i>-esimo</i>. La difficoltà vera sono i nomi dei secoli (<i>il Duecento</i> = XIII): far fare sempre la conversione con gli anni. In portoghese si dice <i>em 1088</i>, in italiano <b>nel</b> 1088 (articolo + preposizione). Accento: undic<b>è</b>simo, vent<b>è</b>simo.</p>""")


def farcela_metterci(b):
    """A2 Ponte 32: farcela (ce la faccio, ce l'ho fatta), metterci / volerci (tempo), ce n'è / ce ne sono (ripasso)."""
    fc = [("io", "ce la <b>faccio</b>", "ce l'<b>ho</b> fatta"), ("tu", "ce la <b>fai</b>", "ce l'<b>hai</b> fatta"), ("lui / lei / Lei", "ce la <b>fa</b>", "ce l'<b>ha</b> fatta"),
          ("noi", "ce la <b>facciamo</b>", "ce l'<b>abbiamo</b> fatta"), ("voi", "ce la <b>fate</b>", "ce l'<b>avete</b> fatta"), ("loro", "ce la <b>fanno</b>", "ce l'<b>hanno</b> fatta")]
    tm = [("<b>metterci</b> (soggetto = la persona)", "<i>Quanto <b>ci metti</b> a fare dieci km? — <b>Ci metto</b> cinquanta minuti.</i>", "<i>Ci <b>ho messo</b> tre ore.</i>"),
          ("<b>volerci</b> (soggetto = il tempo)", "<i><b>Ci vuole</b> un'ora. · <b>Ci vogliono</b> quattro ore.</i>", "<i><b>Ci sono volute</b> quattro ore.</i>")]
    ce = [("C'è ancora pasta?", "Sì, <b>ce n'è</b> un piatto.", "No, <b>non ce n'è</b> più."), ("Ci sono ancora panini?", "Sì, <b>ce ne sono</b> tre.", "No, <b>non ce ne sono</b> più.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: farcela, metterci e ce n'è", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Alcuni verbi molto usati hanno dentro dei pronomi fissi. <b>Farcela</b> (= riuscire, avere la forza) e <b>metterci</b> (= usare un certo tempo) sono due di questi: <i>Ce la faccio! · Ci metto un'ora.</i> Il pronome non si riferisce a niente di preciso: è parte del verbo.</div>
{_h("1. FARCELA: PRESENTE E PASSATO PROSSIMO")}
{_tbl(["persona", "presente", "passato prossimo"], fc, "8.6pt", ["34mm", None, None])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>ATTENZIONE</b><br>Nel passato prossimo: <i>ce l'ho fatt<b>a</b></i> (con la <b>a</b>, perché <i>la</i>). <b>Non ce la faccio più</b> = sono stanchissimo. <b>Ce la puoi fare!</b> = incoraggiamento. Con l'infinito: <i>Ce la fai <b>a</b> finire?</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>RIUSCIRE O FARCELA?</b><br><i>Riesco a correre 42 km</i> = <i>ce la faccio a correre 42 km</i>. <i>Farcela</i> è più colloquiale e si usa molto da solo: <i>Ce la fai? — Sì, ce la faccio!</i></div></div>
{_h("2. IL TEMPO: METTERCI E VOLERCI")}
{_tbl(["verbo", "presente", "passato"], tm, "8.6pt", ["46mm", None, "36mm"])}
{_h("3. CE N'È, CE NE SONO (UNITÀ 14)")}
{_tbl(["domanda", "sì", "no"], ce, "8.6pt", ["40mm", None, None])}
{_dont([("Ce lo faccio.", "Ce <b>la</b> faccio."), ("Ce l'ho fatto!", "Ce l'ho fatt<b>a</b>!"), ("Ho messo tre ore.", "<b>Ci</b> ho messo tre ore."),
        ("Ci vuole tre ore.", "Ci <b>vogliono</b> tre ore."), ("Ci sono ne due.", "<b>Ce ne sono</b> due.")])}""",
    26, """<p>In portoghese si dice <i>consegui! / dá pra fazer?</i> e <i>demorei três horas / leva uma hora</i>: lo studente traduce con <i>ho demorato</i> (non esiste con questo senso) o <i>prende un'ora</i>. Insegnare le frasi come blocchi fissi: <i>ce la faccio, non ce la faccio più, ce l'ho fatta, quanto ci metti?, ci vuole un'ora</i>. La differenza <i>metterci / volerci</i> è utile ma non va forzata: basta che lo studente la capisca.</p>""")


def reciproci_mentre(b):
    """A2 Ponte 33: verbi reciproci (ci siamo conosciuti, si sono sposati); mentre + imperfetto, quando + passato prossimo."""
    vr = [("conoscersi", "Ci <b>siamo conosciuti</b> a una festa."), ("vedersi · rivedersi", "Ci <b>vediamo</b> ogni giorno. · Ci <b>siamo rivisti</b>."),
          ("scriversi · telefonarsi", "Ci <b>scrivevamo</b> e ci <b>telefonavamo</b>."), ("mettersi insieme · lasciarsi", "Si <b>sono messi</b> insieme. · Si <b>sono lasciati</b>."),
          ("sposarsi · innamorarsi", "Si <b>sono sposati</b> dopo sei mesi. · Si <b>sono innamorati</b>."), ("aiutarsi · salutarsi · parlarsi", "Ci <b>aiutiamo</b>. · Vi <b>siete parlati</b>?")]
    pr = [("noi", "<b>ci</b> vediamo", "<b>ci</b> siamo visti/e"), ("voi", "<b>vi</b> vedete", "<b>vi</b> siete visti/e"), ("loro", "<b>si</b> vedono", "<b>si</b> sono visti/e")]
    mq = [("<b>mentre</b> + imperfetto", "un'azione in corso, lo sfondo", "<i>Mentre tutti <b>ballavano</b>, io <b>parlavo</b>.</i> (due azioni lunghe)"),
          ("<b>quando</b> + passato prossimo", "un'azione breve, un fatto", "<i><b>Quando</b> la musica <b>è finita</b>, lui le <b>ha chiesto</b> il numero.</i>"),
          ("<b>mentre</b> + imperfetto, passato prossimo", "un'azione interrompe l'altra", "<i>Mentre <b>aspettavo</b> l'autobus, un ragazzo mi <b>ha sorriso</b>.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i verbi reciproci e mentre / quando", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Un verbo <b>reciproco</b> dice un'azione che due o più persone fanno <b>l'una con l'altra</b>: <i>Bruno conosce Chiara + Chiara conosce Bruno</i> → <b>Si sono conosciuti</b>. Ha la stessa forma dei verbi riflessivi, ma solo al plurale (<i>ci, vi, si</i>). Per raccontare: <b>mentre</b> + imperfetto (lo sfondo) e <b>quando</b> + passato prossimo (il fatto).</div>
{_h("1. I VERBI RECIPROCI PIÙ USATI")}
{_tbl(["verbo", "esempio"], vr, "8.6pt", ["52mm", None])}
<div class="two"><div>{_h("2. LA FORMA")}
{_tbl(["persona", "presente", "passato prossimo"], pr, "8.6pt", ["18mm", None, None])}</div>
<div><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt;margin-top:4mm"><b>ATTENZIONE</b><br>Al passato prossimo: sempre <b>essere</b> e il participio si accorda: <i>ci siamo conosciut<b>i</b></i> (un ragazzo e una ragazza), <i>ci siamo conosciut<b>e</b></i> (due ragazze). <i>Sposare</i> qualcuno, ma <i>sposarsi con</i> qualcuno; <i>innamorarsi <b>di</b></i> qualcuno.</div></div></div>
{_h("3. MENTRE E QUANDO")}
{_tbl(["struttura", "per…", "esempio"], mq, "8.6pt", ["52mm", "40mm", None])}
{_dont([("Abbiamo conosciuto a una festa.", "<b>Ci siamo conosciuti</b> a una festa."), ("Si sono sposato.", "Si sono sposat<b>i</b>."),
        ("Mentre ho aspettato, un ragazzo sorrideva.", "Mentre <b>aspettavo</b>, un ragazzo <b>ha sorriso</b>."), ("Si è innamorata con lui.", "Si è innamorata <b>di</b> lui."),
        ("Ci vediamo? Sì, ci vediamo ieri.", "Sì, <b>ci siamo visti</b> ieri.")])}""",
    26, """<p>In portoghese <i>nos conhecemos, se casaram</i> funzionano come in italiano, ma lo studente usa <i>avere</i> al passato (<i>abbiamo conosciuto</i>) perché in portoghese l'ausiliare non cambia. <i>Enquanto</i> + <i>imperfeito</i> è uguale a <i>mentre</i> + imperfetto: far notare il parallelo. Errore frequente: <i>casar com</i> → <i>sposare con</i> (corretto: <i>sposare qualcuno</i> o <i>sposarsi con</i>) e <i>apaixonar-se por</i> → <i>innamorarsi di</i>.</p>""")


def opinioni_ne(b):
    """A2 Ponte 34: chiedere e dare opinioni; penso di + infinito / penso che + congiuntivo; accordo e disaccordo; ne = di questo, ci = a questo."""
    ch_ = [("<b>Che ne pensi?</b> · Che ne dici?", "(ne = di questo)"), ("<b>Secondo te?</b> · Per te?", "(informale)"), ("<b>Lei che ne pensa?</b>", "(formale)"), ("<b>Sei d'accordo?</b>", "(sì o no)")]
    op = [("<b>secondo me / per me</b> + indicativo", "<i>Secondo me <b>è</b> rischioso.</i>"),
          ("<b>penso che / credo che</b> + congiuntivo (unità 09)", "<i>Penso che <b>sia</b> un'idea fantastica.</i>"),
          ("<b>penso di</b> + infinito (stesso soggetto)", "<i>Penso <b>di avere</b> ragione.</i> (io penso, io ho ragione)"),
          ("<b>penso di</b> + infinito = intenzione", "<i>Penso <b>di fare</b> un venerdì brasiliano.</i> (= ho intenzione di)")]
    ad = [("<b>Sono d'accordo</b> (con te / con Lei) · Concordo.", "<b>Non sono d'accordo</b> (con te)."), ("<b>Hai ragione.</b> · Esatto! · Certo!", "<b>Non è vero.</b> · Io la penso diversamente."),
          ("<b>Anch'io.</b> · Neanch'io.", "<b>Mah, non sono sicuro/a.</b> · Dipende.")]
    nc = [("<b>ne</b> = di questo / di + cosa", "Che <b>ne</b> pensi? (pensare <b>di</b>) · <b>Ne</b> parliamo domani. (parlare <b>di</b>) · Non <b>ne</b> so niente. (sapere <b>di</b>)"),
          ("<b>ne</b> = una parte (unità 14)", "<b>Ne</b> prendo solo un po'."),
          ("<b>ci</b> = a questo", "<b>Ci</b> penso. (pensare <b>a</b> = riflettere) · Pensi all'esame? — Sì, <b>ci</b> penso sempre.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: le opinioni e il pronome ne", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per chiedere un'opinione l'italiano usa <b>Che ne pensi?</b>: <i>ne</i> sostituisce <i>di questo</i> (<i>pensare di</i> qualcosa). Per rispondere: <i>secondo me</i> + indicativo, <i>penso che</i> + congiuntivo, <i>penso di</i> + infinito. Poi si dice se si è d'accordo o no.</div>
<div class="two"><div>{_h("1. CHIEDERE UN'OPINIONE")}
{_tbl(["domanda", ""], ch_, "8.6pt", [None, "26mm"])}</div>
<div>{_h("3. ACCORDO E DISACCORDO")}
{_tbl(["sono d'accordo", "non sono d'accordo"], ad, "8.4pt")}</div></div>
{_h("2. DARE UN'OPINIONE")}
{_tbl(["struttura", "esempio"], op, "8.6pt", ["70mm", None])}
{_h("4. NE E CI")}
{_tbl(["pronome", "esempi"], nc, "8.6pt", ["46mm", None])}
{_dont([("Penso che è una buona idea.", "Penso che <b>sia</b> una buona idea."), ("Penso che faccio una festa.", "Penso <b>di fare</b> una festa."),
        ("Sono d'accordo a te.", "Sono d'accordo <b>con</b> te."), ("Che pensi di questo?", "Che <b>ne</b> pensi?"), ("Vieni? — Non so, ne penso.", "Non so, <b>ci</b> penso.")])}""",
    26, """<p>Il brasiliano dice <i>o que você acha disso?</i> e traduce <i>che pensi di questo?</i> (comprensibile, ma poco naturale): insegnare il blocco <i>Che ne pensi?</i>. <i>Acho que é</i> → <i>penso che è</i>: ricordare il congiuntivo (unità 09) o usare <i>secondo me</i> + indicativo. <i>Pensar em</i> = <i>pensare a</i> → <i>ci penso</i>; <i>pensar de</i> (opinione) → <i>ne</i>. <i>Concordo</i> esiste anche in italiano ed è corretto.</p>""")


def tempi_a2(b):
    """A2 Ponte 35: tutti i tempi dell'A2 insieme; da / fa / tra; da + presente."""
    tt = [("presente", "oggi, abitudini", "<i>Adesso <b>parlo</b> italiano tutti i giorni.</i>", "A1"),
          ("passato prossimo", "fatti finiti", "<i><b>Sono andata</b> a Venezia con Giulia.</i>", "A1 · A2 11"),
          ("imperfetto", "com'era, sfondo, abitudini passate", "<i>Non <b>conoscevo</b> nessuno.</i>", "A2 02–03"),
          ("futuro", "progetti, previsioni, supposizioni", "<i>La <b>proverò</b> a casa. · <b>Sarà</b> stanco.</i>", "A2 07 · 22"),
          ("condizionale", "desideri, consigli gentili", "<i><b>Vorrei</b> visitare la Sicilia. · <b>Dovremmo</b>…</i>", "A2 05 · 30"),
          ("congiuntivo", "opinioni, speranze, volontà", "<i>Spero che <b>vengano</b>. · Penso che <b>sia</b>…</i>", "A2 09 · 29"),
          ("imperativo", "istruzioni, consigli diretti", "<i><b>Parlagli</b> tu! · <b>Non preoccuparti!</b></i>", "A2 04 · 08 · 30")]
    tm = [("<b>fa</b> (passato)", "<i>Sono arrivata due anni <b>fa</b>.</i>", "(há dois anos, atrás)"),
          ("<b>da</b> + presente (ancora vero)", "<i>Abito a Bologna <b>da</b> due anni.</i>", "(moro aqui há dois anos)"),
          ("<b>tra / fra</b> (futuro)", "<i><b>Tra</b> un mese è Natale.</i>", "(daqui a um mês)"),
          ("<b>per</b> (durata finita)", "<i>Ho abitato a Recife <b>per</b> vent'anni.</i>", "(durante, e adesso no)")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: tutti i tempi dell'A2", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Alla fine dell'A2 sai raccontare il <b>passato</b> (che cosa è successo e com'era), parlare del <b>presente</b>, fare <b>progetti</b>, esprimere <b>desideri</b> e <b>speranze</b>. Questa pagina mette tutto insieme. Per ogni tempo trovi l'unità dove l'hai studiato.</div>
{_h("1. I TEMPI E I MODI DELL'A2")}
{_tbl(["tempo", "per…", "esempio", "unità"], tt, "8.4pt", ["28mm", "42mm", None, "24mm"])}
{_h("2. FA, DA, TRA, PER")}
{_tbl(["parola", "esempio", "in portoghese"], tm, "8.6pt", ["46mm", None, "40mm"])}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>ATTENZIONE: DA + PRESENTE</b><br>Se una cosa è cominciata nel passato ed è <b>ancora vera</b>, si usa il <b>presente</b>: <i>Studio italiano <b>da</b> un anno</i> (e studio ancora). <i>Ho studiato italiano <b>per</b> un anno</i> = adesso non studio più.</div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt"><b>RACCONTARE IN TRE TEMPI</b><br><b>Prima</b> (imperfetto): <i>non capivo niente.</i><br><b>Poi</b> (passato prossimo): <i>ho conosciuto Giulia, ho cominciato a…</i><br><b>Adesso</b> (presente) e <b>in futuro</b> (futuro, condizionale): <i>parlo… vorrei…</i></div></div>
{_dont([("Abito qui per due anni.", "Abito qui <b>da</b> due anni."), ("Ho abitato qui da due anni.", "<b>Abito</b> qui da due anni."), ("Sono arrivata da due anni.", "Sono arrivata due anni <b>fa</b>."),
        ("Quando sono arrivata, ha piovuto.", "Quando sono arrivata, <b>pioveva</b>."), ("Spero che vengono.", "Spero che <b>vengano</b>.")])}""",
    26, """<p>L'errore più importante di questa pagina: il portoghese <i>moro aqui há dois anos</i> diventa <i>ho abitato qui da due anni</i> o <i>abito qui per due anni</i>. In italiano: <b>da</b> + <b>presente</b>. <i>Há dois anos</i> (= tempo fa) è <i>due anni <b>fa</b></i>. Usare questa pagina come ripasso: per ogni riga della tabella 1 chiedere allo studente una frase sulla sua vita.</p>""")


def trapassato_prossimo(b):
    """B1 Progresso 01: trapassato prossimo (forma, usi con già / ancora / mai / appena, contrasto con passato prossimo e imperfetto)."""
    fm = [("parlare", "<b>avevo</b> parlato", "avevi parlato", "aveva parlato", "<b>avevamo</b> parlato", "avevate parlato", "avevano parlato"),
          ("partire", "<b>ero</b> partito/a", "eri partito/a", "era partito/a", "<b>eravamo</b> partiti/e", "eravate partiti/e", "erano partiti/e"),
          ("alzarsi", "mi <b>ero</b> alzato/a", "ti eri alzato/a", "si era alzato/a", "ci <b>eravamo</b> alzati/e", "vi eravate alzati/e", "si erano alzati/e")]
    us = [("un'azione <b>prima</b> di un'altra nel passato", "<i>Quando sono arrivata, l'autobus <b>era</b> già <b>partito</b>.</i> (prima parte l'autobus, poi arrivo io)"),
          ("il motivo di un fatto passato", "<i>Ho preso un taxi perché l'ultimo autobus <b>era partito</b>.</i>"),
          ("con <b>già, non… ancora, non… mai, appena</b>", "<i>Non mi <b>aveva</b> ancora <b>scritto</b>. · Non <b>aveva</b> mai <b>passato</b> il Natale da solo.</i>"),
          ("nel discorso riportato al passato", "<i>Mi ha raccontato che i suoi genitori <b>erano andati</b> in montagna.</i>")]
    cf = [("Quando sono arrivata, l'autobus <b>è partito</b>.", "arrivo io → <b>poi</b> parte l'autobus (l'ho visto partire)"),
          ("Quando sono arrivata, l'autobus <b>era partito</b>.", "parte l'autobus → <b>poi</b> arrivo io (non c'era più)"),
          ("Quando sono arrivata, l'autobus <b>partiva</b>.", "le due cose <b>insieme</b> (stava partendo)")]
    rc = [("passato prossimo", "un fatto finito", "<i>Sono tornata ieri.</i>"), ("imperfetto", "sfondo, situazione, abitudine", "<i>Nevicava. Non vedevo la mia famiglia da tre mesi.</i>"),
          ("trapassato prossimo", "un fatto <b>ancora più</b> passato", "<i>Mia madre aveva preparato una festa.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il trapassato prossimo", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il <b>trapassato prossimo</b> è il «passato del passato»: racconta un'azione finita <b>prima</b> di un altro momento passato. Serve a mettere in ordine i fatti in un racconto, come il <i>tinha feito</i> del portoghese.</div>
{_h("1. LA FORMA: IMPERFETTO DI AVERE / ESSERE + PARTICIPIO PASSATO")}
{_tbl(["verbo", "io", "tu", "lui / lei / Lei", "noi", "voi", "loro"], fm, "7.9pt", ["15mm", None, None, None, None, None, None])}
<p class="small" style="margin:.5mm 0">Ausiliare e accordo come nel passato prossimo: <i>Camila <b>era</b> partit<b>a</b></i> · <i>i genitori <b>erano</b> andat<b>i</b></i> · <i>la festa che mia madre <b>aveva</b> preparato</i>.</p>
{_h("2. QUANDO SI USA")}
{_tbl(["uso", "esempio"], us, "8.4pt", ["58mm", None])}
<div class="two"><div>{_h("3. ATTENZIONE ALL'ORDINE DEI FATTI")}
{_tbl(["frase", "che cosa succede"], cf, "8pt", ["44mm", None])}</div>
<div>{_h("4. I TEMPI DEL PASSATO")}
{_tbl(["tempo", "uso", "esempio"], rc, "8pt", ["24mm", "26mm", None])}</div></div>
<p class="small" style="margin:.5mm 0">Posizione: <b>già, ancora, mai, appena</b> vanno tra l'ausiliare e il participio: <i>avevo <b>già</b> mangiato · non era <b>ancora</b> arrivato</i>.</p>
{_dont([("Quando sono arrivata, l'autobus ha già partito.", "…l'autobus <b>era già partito</b>."), ("Mia madre era preparato una festa.", "Mia madre <b>aveva</b> preparato…"),
        ("Non mi aveva scritto ancora.", "Non mi aveva <b>ancora</b> scritto."), ("I suoi genitori avevano andato in montagna.", "…<b>erano andati</b> in montagna.")])}""",
    24, """<p>Il portoghese brasiliano parlato usa poco il <i>tinha feito</i> e lo sostituisce con il pretérito perfeito (<i>quando cheguei, o ônibus já saiu</i>): lo studente fa lo stesso in italiano. Insistere sulla linea del tempo: <b>prima</b> → trapassato. Ricordare che l'ausiliare è lo stesso del passato prossimo (<i>sono andato → ero andato</i>).</p>""")


def pronomi_combinati_b1(b):
    """B1 Progresso 02: pronomi combinati in produzione (con ne), posizione con infinito e imperativo, accordo al passato prossimo."""
    fm = [("mi → <b>me</b>", "me lo", "me la", "me li", "me le", "me ne"),
          ("ti → <b>te</b>", "te lo", "te la", "te li", "te le", "te ne"),
          ("gli / le / Le → <b>glie-</b>", "<b>glielo</b>", "<b>gliela</b>", "<b>glieli</b>", "<b>gliele</b>", "<b>gliene</b>"),
          ("ci → <b>ce</b>", "ce lo", "ce la", "ce li", "ce le", "ce ne"),
          ("vi → <b>ve</b>", "ve lo", "ve la", "ve li", "ve le", "ve ne"),
          ("gli (a loro) → <b>glie-</b>", "glielo", "gliela", "glieli", "gliele", "gliene")]
    ps = [("<b>prima</b> del verbo coniugato", "<i><b>Te le</b> do subito. · <b>Me lo</b> tieni tu?</i>"),
          ("<b>dopo e attaccati</b>: infinito (senza -e)", "<i>Puoi portar<b>glielo</b>? = <b>Glielo</b> puoi portare?</i>"),
          ("<b>dopo e attaccati</b>: imperativo tu / noi / voi", "<i>Porta<b>glielo</b>! · Tratta<b>mela</b> bene! · Date<b>cene</b> due!</i>"),
          ("<b>da', di', fa', sta', va'</b>: consonante doppia", "<i>da<b>mm</b>elo · di<b>mm</b>elo · fa<b>mm</b>elo vedere</i> (ma: <i>da<b>gl</b>ielo</i>)"),
          ("negativo (tu): due posizioni · <b>Lei</b>: sempre prima", "<i>Non dar<b>melo</b>! = Non <b>me lo</b> dare! · <b>Me lo</b> dia, per favore.</i>")]
    pp = [("la bici", "<i>Me <b>l'</b>ha riportat<b>a</b>.</i>"), ("le chiavi", "<i><b>Gliele</b> ho dat<b>e</b>.</i>"),
          ("tre pacchetti (ne)", "<i>Me <b>ne</b> ha portat<b>i</b> tre.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i pronomi combinati", "")}
<div class="box" style="margin-top:0"><h4>CHE COSA SONO?</h4>Un pronome <b>indiretto</b> (a chi?) + un pronome <b>diretto</b> (che cosa?) o <b>ne</b> (quanto? di che cosa?): <i>Presto <b>la bici a Bruno</b> → <b>Gliela</b> presto.</i> L'indiretto va sempre <b>prima</b> e cambia la <i>i</i> in <b>e</b>. All'A2 li abbiamo riconosciuti; al B1 li usiamo quando parliamo.</div>
{_h("1. LE FORME")}
{_tbl(["indiretto", "+ lo", "+ la", "+ li", "+ le", "+ ne"], fm, "8pt", ["40mm", None, None, None, None, None])}
<p class="small" style="margin:.5mm 0">Con <i>gli, le, Le</i> e <i>gli</i> (= a loro) la forma è la stessa e si scrive <b>tutta attaccata</b>: <i>glielo</i> può voler dire <i>a lui, a lei, a Lei, a loro</i>.</p>
{_h("2. DOVE VANNO")}
{_tbl(["posizione", "esempio"], ps, "8.2pt", ["62mm", None])}
<div class="two"><div>{_h("3. AL PASSATO PROSSIMO")}
<p class="small" style="margin:.3mm 0 .8mm"><i>lo / la</i> → <b>l'</b> davanti ad <i>avere</i>; il participio si accorda con il <b>diretto</b> (o con <i>ne</i>), mai con l'indiretto.</p>
{_tbl(["che cosa?", "frase"], pp, "8pt", ["26mm", None])}</div>
<div>{_h("4. CON NE: QUANTO? DI CHE COSA?")}
<p class="small" style="margin:.3mm 0;line-height:1.55"><i>Ce <b>ne</b> dai un po'? · Ve <b>ne</b> do un pacchetto. · Glie<b>ne</b> ho dati due. · Dam<b>mene</b> uno! · Non me <b>ne</b> parlare!</i><br>Con <i>ne</i> si dice spesso la quantità: <i>un po', uno, due, tre…</i></p></div></div>
{_dont([("Gli lo porto domani.", "<b>Glielo</b> porto domani."), ("Mi lo presti?", "<b>Me lo</b> presti?"), ("Gliel'ho dato le chiavi.", "<b>Gliele</b> ho dat<b>e</b>."),
        ("Dami lo!", "<b>Dammelo!</b>")])}""",
    24, """<p>In Brasile si dice <i>Me empresta? — Empresto.</i> senza oggetto: in italiano il diretto non si può omettere (<i>Me <b>la</b> presti? — Te <b>la</b> presto.</i>). Far costruire la tabella a voce: <i>mi + lo?</i> → <i>me lo</i>. <i>Glielo</i> per tutti (lui, lei, Lei, loro) semplifica la vita: dirlo allo studente. </p>""")


def condizionale_passato(b):
    """B1 Progresso 03: il condizionale passato (rimpianti, desideri non realizzati, critiche, futuro nel passato)."""
    fm = [("dovere", "<b>avrei</b> dovuto", "avresti dovuto", "avrebbe dovuto", "<b>avremmo</b> dovuto", "avreste dovuto", "avrebbero dovuto"),
          ("arrivare", "<b>sarei</b> arrivato/a", "saresti arrivato/a", "sarebbe arrivato/a", "<b>saremmo</b> arrivati/e", "sareste arrivati/e", "sarebbero arrivati/e"),
          ("arrabbiarsi", "mi <b>sarei</b> arrabbiato/a", "ti saresti…", "si sarebbe…", "ci <b>saremmo</b>…", "vi sareste…", "si sarebbero…")]
    us = [("un <b>rimpianto</b>: non l'ho fatto e mi dispiace", "<i><b>Avrei dovuto</b> prenotare prima. · <b>Avrei dovuto</b> mettere la sveglia.</i>"),
          ("un <b>desiderio</b> non realizzato", "<i><b>Avrei voluto</b> vedere il Cenacolo.</i>"),
          ("una <b>critica</b> o un rimprovero", "<i><b>Avresti potuto</b> dirmelo subito!</i>"),
          ("<b>al posto tuo</b>: che cosa avrei fatto io", "<i>Al posto tuo <b>mi sarei arrabbiata</b>.</i>"),
          ("il <b>futuro nel passato</b>", "<i>Pietro aveva detto che <b>avrebbe pagato</b> lui.</i>")]
    cf = [("Vorrei vedere il Cenacolo.", "adesso o in futuro: è ancora possibile"),
          ("<b>Avrei voluto</b> vedere il Cenacolo.", "nel passato: non è più possibile"),
          ("Dovresti prenotare.", "un consiglio per il futuro"),
          ("<b>Avresti dovuto</b> prenotare.", "una critica: è troppo tardi")]
    fp = [("Dice che <b>verrà</b>.", "presente → futuro"), ("Ha detto che <b>sarebbe venuto</b>.", "passato → condizionale passato")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il condizionale passato", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il <b>condizionale passato</b> parla di cose che <b>non sono successe</b>: rimpianti, desideri e critiche (<i>avrei dovuto, avrei voluto, avresti potuto</i>). Serve anche a raccontare un futuro visto dal passato: <i>ha detto che <b>sarebbe venuto</b></i>.</div>
{_h("1. LA FORMA: CONDIZIONALE DI AVERE / ESSERE + PARTICIPIO PASSATO")}
{_tbl(["verbo", "io", "tu", "lui / lei / Lei", "noi", "voi", "loro"], fm, "7.9pt", ["16mm", None, None, None, None, None, None])}
<p class="small" style="margin:.5mm 0">Ausiliare e accordo come nel passato prossimo: <i>Camila <b>sarebbe</b> tornat<b>a</b></i>. Con i pronomi: <i>avresti potuto dir<b>melo</b> = <b>me l'</b>avresti potuto dire</i>.</p>
{_h("2. QUANDO SI USA")}
{_tbl(["uso", "esempio"], us, "8.2pt", ["60mm", None])}
<div class="two"><div>{_h("3. PRESENTE O PASSATO?")}
{_tbl(["frase", "significato"], cf, "8pt", ["38mm", None])}</div>
<div>{_h("4. IL FUTURO NEL PASSATO")}
{_tbl(["frase", "tempo"], fp, "8pt", ["38mm", None])}
<p class="small" style="margin:.5mm 0">In italiano il futuro nel passato è <b>sempre</b> condizionale passato, anche se il fatto poi è successo: <i>Ha detto che sarebbe arrivato alle otto, ed è arrivato alle otto.</i></p></div></div>
{_dont([("Ha detto che verrebbe.", "Ha detto che <b>sarebbe venuto</b>."), ("Dovrei prenotare prima. (ieri)", "<b>Avrei dovuto</b> prenotare prima."),
        ("Mi avrei arrabbiata.", "Mi <b>sarei</b> arrabbiata.")])}""",
    24, """<p>In portoghese <i>disse que viria</i> usa il condizionale semplice: per questo lo studente dice <i>ha detto che verrebbe</i>. In italiano il futuro nel passato vuole il condizionale <b>passato</b>. Anche <i>eu devia ter feito</i> → <i>avrei dovuto fare</i> (non <i>dovevo avere fatto</i>).</p>""")


def verbi_pronominali(b):
    """B1 Progresso 04: i verbi pronominali (andarsene, prendersela, cavarsela, avercela con, farcela)."""
    vb = [("andarsene", "andare via da un posto", "me <b>ne</b> vado", "me ne sono andato/a"),
          ("prendersela", "offendersi, arrabbiarsi", "me <b>la</b> prendo", "me la sono pres<b>a</b>"),
          ("cavarsela", "riuscire in una situazione difficile", "me <b>la</b> cavo", "me la sono cavat<b>a</b>"),
          ("avercela con", "essere arrabbiato con qualcuno", "<b>ce l'</b>ho con te", "ce l'avevo con te"),
          ("farcela", "riuscire a fare qualcosa", "<b>ce la</b> faccio", "ce l'ho fatt<b>a</b>")]
    cj = [("io", "me ne vado", "me la prendo"), ("tu", "te ne vai", "te la prendi"), ("lui / lei / Lei", "se ne va", "se la prende"),
          ("noi", "ce ne andiamo", "ce la prendiamo"), ("voi", "ve ne andate", "ve la prendete"), ("loro", "se ne vanno", "se la prendono")]
    im = [("imperativo", "<b>Vattene!</b> · <b>Andatevene!</b>"), ("imperativo negativo", "Non te la prendere! = Non prender<b>tela</b>!"),
          ("con dovere / potere", "Devo andar<b>mene</b>. = <b>Me ne</b> devo andare.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i verbi pronominali", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Un <b>verbo pronominale</b> ha uno o due pronomi «fissi» (<i>-sene, -sela, -cela</i>) che cambiano il significato del verbo: <i>andare</i> → <i>andar<b>sene</b></i> (andare via), <i>prendere</i> → <i>prender<b>sela</b></i> (offendersi). Sono molto frequenti nella lingua parlata.</div>
{_h("1. I VERBI DELL'UNITÀ")}
{_tbl(["verbo", "significato", "presente", "passato"], vb, "8.2pt", ["24mm", "52mm", "30mm", None])}
<div class="two"><div>{_h("2. IL PRESENTE")}
{_tbl(["", "andarsene", "prendersela"], cj, "8pt", ["22mm", None, None])}</div>
<div>{_h("3. IL PASSATO PROSSIMO")}
<p class="small" style="margin:.5mm 0"><i>Andarsene, prendersela, cavarsela</i> → ausiliare <b>essere</b>: <i>me ne sono andat<b>a</b></i> (accordo con il soggetto), <i>me la sono pres<b>a</b></i> (sempre <b>-a</b>, come <i>la</i>).<br><i>Farcela</i> → ausiliare <b>avere</b>: <i>ce l'ho fatt<b>a</b></i>. Per <i>avercela</i> nel passato si usa l'imperfetto: <i>ce l'avevo con lui</i>.</p></div></div>
{_h("4. IMPERATIVO E VERBI MODALI")}
{_tbl(["forma", "esempio"], im, "8pt", ["38mm", None])}
{_dont([("Mi ne vado.", "<b>Me</b> ne vado."), ("Me la ho presa.", "Me la <b>sono</b> presa."), ("Ce la ho con lui.", "<b>Ce l'ho</b> con lui.")])}""",
    24, """<p>Il portoghese non ha questi verbi: lo studente dice <i>vado via</i> (corretto) ma non capisce <i>me ne vado</i>, oppure dice <i>mi arrabbio con te</i> invece di <i>ce l'ho con te</i>. Davanti a <i>ne</i> e <i>la</i>: <i>mi → me, ti → te, si → se, ci → ce</i>, come nei pronomi combinati.</p>""")


def congiuntivo_sistema(b):
    """B1 Progresso 05: il congiuntivo presente in modo sistematico (tutte le persone, irregolari, quando si usa)."""
    fm = [("parlare", "parl<b>i</b>", "parl<b>i</b>", "parl<b>i</b>", "parl<b>iamo</b>", "parl<b>iate</b>", "parl<b>ino</b>"),
          ("leggere", "legg<b>a</b>", "legg<b>a</b>", "legg<b>a</b>", "legg<b>iamo</b>", "legg<b>iate</b>", "legg<b>ano</b>"),
          ("partire", "part<b>a</b>", "part<b>a</b>", "part<b>a</b>", "part<b>iamo</b>", "part<b>iate</b>", "part<b>ano</b>"),
          ("finire", "fin<b>isca</b>", "fin<b>isca</b>", "fin<b>isca</b>", "fin<b>iamo</b>", "fin<b>iate</b>", "fin<b>iscano</b>")]
    ir = [("essere", "sia · siamo · siate · siano"), ("avere", "abbia · abbiamo · abbiate · abbiano"), ("fare", "faccia · facciamo · facciate · facciano"),
          ("andare", "vada · andiamo · andiate · vadano"), ("venire", "venga · veniamo · veniate · vengano"), ("dare", "dia · diamo · diate · diano"),
          ("sapere", "sappia · sappiamo · sappiate · sappiano"), ("potere", "possa · possiamo · possiate · possano"),
          ("dire", "dica · diciamo · diciate · dicano"), ("piacere", "piaccia · piacciano")]
    us = [("<b>opinione</b>: penso, credo, mi sembra che", "<i>Penso che <b>sia</b> più vecchio di mio nipote.</i>"),
          ("<b>volontà</b>: voglio, preferisco che", "<i>Vogliamo che il mondo <b>conosca</b> il prodotto vero.</i>"),
          ("<b>emozione</b>: spero, ho paura, peccato che", "<i>Ho paura che la bottiglia <b>si rompa</b>.</i>"),
          ("<b>necessità</b>: è importante, bisogna, basta che", "<i>Basta che ci <b>diate</b> l'indirizzo.</i>"),
          ("<b>giudizio</b>: è giusto, è normale, è strano che", "<i>È giusto che i miei amici <b>conoscano</b> il Made in Italy.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il congiuntivo presente", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>All'A2 hai usato il congiuntivo con <i>io, tu, lui</i>. Ora lo completi: tutte le persone, i verbi irregolari e una regola sola: il congiuntivo si usa dopo un verbo o un'espressione che presenta il fatto come <b>opinione, desiderio, emozione o necessità</b>, non come un fatto sicuro.</div>
{_h("1. I VERBI REGOLARI")}
{_tbl(["verbo", "io", "tu", "lui / lei / Lei", "noi", "voi", "loro"], fm, "8pt", ["16mm", None, None, None, None, None, None])}
<p class="small" style="margin:.5mm 0"><i>Io, tu, lui</i> hanno la stessa forma: per chiarezza si aggiunge il soggetto (<i>voglio che <b>tu</b> venga</i>). <i>Noi</i> = presente indicativo. Verbi in <i>-care / -gare</i>: <i>cer<b>chi</b>, pa<b>ghi</b></i>.</p>
<div class="two"><div>{_h("2. GLI IRREGOLARI (io · noi · voi · loro)")}
{_tbl(["verbo", "forme"], ir, "7.8pt", ["15mm", None])}</div>
<div>{_h("3. QUANDO SI USA")}
{_tbl(["dopo…", "esempio"], us, "7.8pt", ["34mm", None])}</div></div>
<p class="small" style="margin:.8mm 0"><b>4. INDICATIVO</b> per i fatti sicuri: <i>So che <b>viene</b>. · È vero che <b>costa</b> tanto. · Secondo me <b>è</b> buonissimo.</i></p>
{_dont([("Spero che ti piace.", "Spero che ti <b>piaccia</b>."), ("Voglio che vieni.", "Voglio che tu <b>venga</b>."), ("È importante che lo sapete.", "È importante che lo <b>sappiate</b>.")])}""",
    24, """<p>Il portoghese aiuta: <i>espero que você goste → spero che ti piaccia</i>. Ma il brasiliano parlato usa spesso l'indicativo (<i>acho que é</i>), e lo trasferisce: <i>penso che è</i>. Far notare i paralleli <i>seja → sia, tenha → abbia, faça → faccia, saiba → sappia, venha → venga</i>.</p>""")


def congiuntivo_passato(b):
    """B1 Progresso 06: il congiuntivo passato; ipotesi (può darsi che); di + infinito / che + congiuntivo."""
    fm = [("perdere", "abbia perso", "abbia perso", "abbia perso", "abbiamo perso", "abbiate perso", "abbiano perso"),
          ("andare", "sia andato/a", "sia andato/a", "sia andato/a", "siamo andati/e", "siate andati/e", "siano andati/e")]
    tm = [("Penso che Bruno <b>studi</b>.", "adesso (contemporaneità)", "congiuntivo presente"),
          ("Penso che Bruno <b>abbia studiato</b>.", "prima (anteriorità)", "congiuntivo passato")]
    ip = [("<b>può darsi che</b> + congiuntivo", "<i>Può darsi che <b>abbia perso</b> il telefono.</i>"),
          ("<b>è possibile che</b> + congiuntivo", "<i>È possibile che <b>si sia innamorato</b>.</i>"),
          ("<b>forse</b> + indicativo", "<i>Forse <b>ha perso</b> il telefono.</i>"),
          ("<b>non è che…?</b> + indicativo", "<i>Non è che <b>ha</b> gli esami?</i>")]
    ds = [("soggetti <b>diversi</b> → <b>che</b> + congiuntivo", "<i>(Io) spero che (lui) non <b>abbia</b> problemi.</i>"),
          ("<b>stesso</b> soggetto → <b>di</b> + infinito", "<i>(Io) spero <b>di</b> non <b>avere</b> problemi.</i>"),
          ("stesso soggetto, prima → <b>di</b> + infinito passato", "<i>Penso <b>di averlo visto</b>. · Credo <b>di essere arrivata</b> tardi.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il congiuntivo passato", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il <b>congiuntivo passato</b> si usa dopo le stesse espressioni del congiuntivo presente (opinione, emozione, dubbio…), ma per un fatto <b>già successo</b>: <i>Spero che non gli <b>sia successo</b> niente.</i> Quando il soggetto è lo stesso, al posto di <i>che</i> + congiuntivo si usa <i>di</i> + infinito.</div>
{_h("1. LA FORMA: CONGIUNTIVO DI AVERE / ESSERE + PARTICIPIO")}
{_tbl(["verbo", "io", "tu", "lui / lei / Lei", "noi", "voi", "loro"], fm, "7.9pt", ["15mm", None, None, None, None, None, None])}
{_h("2. PRESENTE O PASSATO?")}
{_tbl(["frase", "quando?", "tempo"], tm, "8pt", ["58mm", None, "40mm"])}
<div class="two"><div>{_h("3. FARE IPOTESI")}
{_tbl(["espressione", "esempio"], ip, "7.8pt", ["30mm", None])}</div>
<div>{_h("4. CHE + CONGIUNTIVO O DI + INFINITO?")}
{_tbl(["regola", "esempio"], ds, "7.8pt", ["30mm", None])}</div></div>
{_dont([("Penso che ho visto Bruno.", "Penso <b>di aver visto</b> Bruno."), ("Spero che non è successo niente.", "Spero che non <b>sia successo</b> niente."), ("Può darsi che ha perso il telefono.", "Può darsi che <b>abbia perso</b> il telefono.")])}""",
    24, """<p>Il portoghese usa <i>que</i> anche con lo stesso soggetto (<i>acho que vi o Bruno</i>): lo studente dice <i>penso che ho visto</i>. In italiano: <i>penso di aver visto</i>. <i>Pode ser que tenha perdido</i> → <i>può darsi che abbia perso</i>: qui il parallelo aiuta.</p>""")


def congiuntivo_relative(b):
    """B1 Progresso 07: il congiuntivo nelle frasi relative (cerco qualcuno che…); il linguaggio degli annunci."""
    ic = [("una persona <b>reale</b>, che conosco", "indicativo", "<i>Conosco una ragazza che <b>cerca</b> lavoro.</i>"),
          ("una persona <b>ideale</b>, che cerco", "congiuntivo", "<i>Cerco qualcuno che <b>abbia</b> esperienza.</i>"),
          ("una persona che <b>non esiste</b>", "congiuntivo", "<i>Non c'è nessuno che <b>lavi</b> i piatti volentieri.</i>"),
          ("una <b>domanda</b>: esiste?", "congiuntivo", "<i>Conosci qualcuno che <b>parli</b> inglese?</i>")]
    intro = [("cerco / cerchiamo", "qualcuno che…"), ("ho bisogno di / mi serve", "una persona che…"), ("vorrei / voglio", "una casa che…"),
             ("non c'è nessuno / niente", "che…"), ("c'è qualcuno…?", "che…")]
    an = [("<b>Cercasi</b> barista. · <b>Affittasi</b> stanza. · <b>Vendesi</b> bici.", "verbo + <i>si</i>: tipico dei cartelli"),
          ("<b>Si richiede</b> / È richiesta esperienza.", "è obbligatorio"),
          ("<b>È gradita</b> la conoscenza dell'inglese.", "è un vantaggio"),
          ("<b>Astenersi</b> perditempo.", "non scrivete se non siete interessati")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il congiuntivo nelle frasi relative", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Dopo <i>che</i> relativo si usa di solito l'indicativo. Ma quando parliamo di una persona o di una cosa <b>ideale</b>, che cerchiamo e che forse non esiste, si usa il <b>congiuntivo</b>: <i>Cerco qualcuno che <b>sappia</b> fare il cappuccino.</i> È tipico degli annunci di lavoro, di case e di servizi.</div>
{_h("1. INDICATIVO O CONGIUNTIVO?")}
{_tbl(["di chi parlo?", "modo", "esempio"], ic, "8pt", ["46mm", "22mm", None])}
<div class="two"><div>{_h("2. LE ESPRESSIONI CHE LO INTRODUCONO")}
{_tbl(["prima parte", "+ relativa"], intro, "8pt", ["38mm", None])}</div>
<div>{_h("3. LA LINGUA DEGLI ANNUNCI")}
{_tbl(["espressione", "significato"], an, "7.6pt", ["44mm", None])}</div></div>
<p class="small" style="margin:.8mm 0"><b>Uno che / una che</b> = qualcuno che (informale): <i>Non voglio uno che <b>stia</b> sempre al telefono.</i> La stessa regola vale per le cose: <i>Cerco una stanza che <b>sia</b> vicina all'università.</i></p>
{_dont([("Cerco qualcuno che ha esperienza.", "Cerco qualcuno che <b>abbia</b> esperienza."), ("Conosco una ragazza che cerchi lavoro.", "Conosco una ragazza che <b>cerca</b> lavoro."), ("Non c'è nessuno che lava i piatti.", "Non c'è nessuno che <b>lavi</b> i piatti.")])}""",
    24, """<p>Il portoghese funziona allo stesso modo (<i>procuro alguém que tenha experiência</i>), ma nel parlato brasiliano spesso si usa l'indicativo (<i>que tem</i>): ricordare il parallelo <i>tenha → abbia, saiba → sappia, fale → parli</i>. L'errore opposto: dopo <i>conosco</i> lo studente mette il congiuntivo per ipercorrezione.</p>""")


def negazione_rinforzata(b):
    """B1 Progresso 08: la negazione rafforzata dell'italiano parlato: mica, affatto / per niente, neanche / nemmeno / neppure."""
    mc = [("non + verbo + <b>mica</b>", "rinforza il no (informale)", "<i>Non è <b>mica</b> piccola.</i>"),
          ("<b>mica</b> + verbo (senza <i>non</i>)", "all'inizio della frase", "<i><b>Mica</b> è un problema!</i>"),
          ("<b>Mica</b> + futuro / presente…?", "domanda preoccupata o ironica", "<i><b>Mica</b> vorrai fargli vedere la cucina così?</i>"),
          ("<b>Mica male!</b> · <b>Mica tanto!</b>", "= abbastanza bene · = non molto", "<i>Mica male! Sembra un'altra casa.</i>")]
    af = [("non + verbo + <b>affatto</b>", "<i>Non è <b>affatto</b> il mio stile.</i>"), ("non + verbo + <b>per niente</b>", "<i>Non è <b>per niente</b> rumoroso.</i>"),
          ("risposta breve", "<i>Fanno rumore? — <b>Per niente!</b></i>")]
    nn = [("non + verbo + <b>neanche</b>", "<i>Non sente <b>nemmeno</b> il campanello.</i>"),
          ("<b>neanche</b> + verbo (senza <i>non</i>)", "<i><b>Neanche</b> tu sorridevi!</i>"),
          ("non … <b>neanche un / una</b>", "<i>Non c'è <b>neanche un</b> piatto.</i>"),
          ("<b>anch'io</b> ↔ <b>neanch'io</b>", "<i>Fumo. — Anch'io. · Non fumo. — <b>Neanch'io</b>.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: la negazione rafforzata", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Nell'italiano parlato il semplice <i>non</i> spesso non basta: si aggiungono parole che <b>rinforzano</b> la negazione. <i>Mica</i> è informale; <i>affatto</i> e <i>per niente</i> = «assolutamente no»; <i>neanche, nemmeno, neppure</i> (stesso significato) = «anche… no», «nemmeno uno».</div>
{_h("1. MICA")}
{_tbl(["struttura", "uso", "esempio"], mc, "8pt", ["44mm", "44mm", None])}
<div class="two"><div>{_h("2. AFFATTO / PER NIENTE")}
{_tbl(["struttura", "esempio"], af, "7.9pt", ["34mm", None])}
<p class="small" style="margin:.5mm 0">Attenzione: <i>affatto</i> da solo, come risposta, è ambiguo: meglio <i>per niente</i> o <i>niente affatto</i>.</p></div>
<div>{_h("3. NEANCHE / NEMMENO / NEPPURE")}
{_tbl(["struttura", "esempio"], nn, "7.9pt", ["34mm", None])}</div></div>
<p class="small" style="margin:.8mm 0"><b>Regola d'oro</b>: <i>mica, neanche, nemmeno, neppure</i> <b>prima</b> del verbo → niente <i>non</i>; <b>dopo</b> il verbo → con <i>non</i>. <i>Neppure</i> è un po' più formale; <i>neanche</i> è il più frequente nel parlato.</p>
{_dont([("Anche io no.", "<b>Neanch'io.</b>"), ("Anch'io non fumo.", "<b>Neanch'io</b> fumo."), ("Non mica è piccola.", "Non è <b>mica</b> piccola."), ("Non neanche tu sorridevi.", "<b>Neanche</b> tu sorridevi.")])}""",
    24, """<p>Il portoghese brasiliano ha strutture simili (<i>não é pequeno não</i>, <i>nem eu</i>, <i>de jeito nenhum</i>): far notare <i>nem eu → neanch'io</i>. Il falso amico più forte: <i>affatto</i> ≠ <i>de fato</i> (= <i>infatti</i>). Lo studente dice <i>anche io no</i> per calco di <i>eu também não</i>.</p>""")


def da_infinito(b):
    """B1 Progresso 09: da + infinito (qualcosa da bere, una città da vedere, è da provare); da + nome (fame da lupi)."""
    us = [("<b>qualcosa / niente / molto / poco</b> + da + infinito", "<i>Vuoi qualcosa <b>da bere</b>? · Non c'è niente <b>da fare</b>. · Ho tanto <b>da studiare</b>.</i>"),
          ("<b>nome</b> + da + infinito (= che si deve / si può…)", "<i>una città <b>da vedere</b> · un film <b>da non perdere</b> · i piatti <b>da lavare</b></i>"),
          ("<b>essere</b> + da + infinito (= si devono…)", "<i>Le sfrappole <b>sono da provare</b>. · Questo libro <b>è da leggere</b>.</i>"),
          ("<b>avere</b> + nome + da + infinito", "<i>Ho un biglietto <b>da usare</b>. · Hai qualcosa <b>da dirmi</b>?</i>")]
    dp = [("una cosa <b>da</b> mangiare", "una cosa che si mangia, che si può mangiare"), ("sono venuto <b>per</b> mangiare", "lo scopo della mia azione")]
    dn = [("<b>da</b> + nome: uso, caratteristica", "<i>una maschera <b>da</b> gatto · una fame <b>da</b> lupi · occhiali <b>da</b> sole</i>"),
          ("<b>di</b> + nome: materiale, contenuto", "<i>una maschera <b>di</b> carta · un bicchiere <b>di</b> vino</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: da + infinito", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>La preposizione <b>da</b> + infinito dice che una cosa <b>si deve</b> o <b>si può</b> fare: <i>una città da vedere</i> = una città che si deve vedere. È frequentissima nel parlato (<i>qualcosa da bere, niente da fare</i>) e in molti modi di dire.</div>
{_h("1. QUANDO SI USA")}
{_tbl(["struttura", "esempi"], us, "8pt", ["62mm", None])}
<div class="two"><div>{_h("2. DA O PER + INFINITO?")}
{_tbl(["frase", "significato"], dp, "8pt", ["34mm", None])}
<p class="small" style="margin:.5mm 0"><b>Da</b> descrive la cosa (che cosa si fa con lei); <b>per</b> dice lo scopo di chi fa l'azione.</p></div>
<div>{_h("3. DA O DI + NOME?")}
{_tbl(["regola", "esempi"], dn, "8pt", ["34mm", None])}</div></div>
<p class="small" style="margin:.8mm 0"><b>Ricorda</b>: con <i>da</i> + infinito l'oggetto «subisce» l'azione: <i>i piatti da lavare</i> (qualcuno li deve lavare). Nella negazione: <i>un film da <b>non</b> perdere</i>.</p>
{_dont([("Vuoi qualcosa per bere?", "Vuoi qualcosa <b>da</b> bere?"), ("Non c'è niente a fare.", "Non c'è niente <b>da</b> fare."), ("Una città per vedere.", "Una città <b>da</b> vedere."), ("Una maschera di gatto.", "Una maschera <b>da</b> gatto.")])}""",
    24, """<p>Il portoghese dice <i>algo para beber, nada para fazer / nada a fazer</i>: lo studente traduce con <i>per</i> o <i>a</i>. In italiano serve <i>da</i>. Esercizio veloce: l'insegnante dice un nome (<i>un libro, un film, una città, un piatto</i>) e lo studente aggiunge <i>da</i> + infinito (<i>da leggere, da vedere…</i>).</p>""")


def congiuntivo_imperfetto(b):
    """B1 Progresso 11: il congiuntivo imperfetto (forme); come se; primo contatto con pensavo che / chiedeva se."""
    fm = [("parlare", "parl<b>assi</b>", "parl<b>assi</b>", "parl<b>asse</b>", "parl<b>assimo</b>", "parl<b>aste</b>", "parl<b>assero</b>"),
          ("avere", "av<b>essi</b>", "av<b>essi</b>", "av<b>esse</b>", "av<b>essimo</b>", "av<b>este</b>", "av<b>essero</b>"),
          ("sentire", "sent<b>issi</b>", "sent<b>issi</b>", "sent<b>isse</b>", "sent<b>issimo</b>", "sent<b>iste</b>", "sent<b>issero</b>"),
          ("essere", "<b>fossi</b>", "<b>fossi</b>", "<b>fosse</b>", "<b>fossimo</b>", "<b>foste</b>", "<b>fossero</b>")]
    ir = [("fare", "facessi"), ("dire", "dicessi"), ("bere", "bevessi"), ("dare", "dessi"), ("stare", "stessi"), ("tradurre", "traducessi")]
    us = [("<b>come se</b> + cong. imperfetto", "paragone irreale", "<i>Parlava <b>come se fossimo</b> sulla luna.</i>"),
          ("verbo al <b>passato</b> + che", "opinione nel passato (unità 12)", "<i>Pensavo che <b>nevicasse</b>.</i>"),
          ("<b>chiedere se</b> (scritto)", "domanda indiretta", "<i>Mi ha chiesto se <b>nevicasse</b> ancora.</i>"),
          ("<b>perché</b> = affinché", "lo scopo", "<i>Darei tutto <b>perché</b> mia madre <b>venisse</b>.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il congiuntivo imperfetto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il <b>congiuntivo imperfetto</b> è il congiuntivo «del passato» e delle situazioni <b>irreali</b>. In questa unità lo usi soprattutto dopo <b>come se</b>: <i>Mi sento come se <b>avessi</b> quindici anni.</i> Nelle unità 12–14 lo userai dopo i verbi al passato, con <i>vorrei che</i> e con <i>se</i>.</div>
{_h("1. LA FORMA: -ASSI, -ESSI, -ISSI")}
{_tbl(["verbo", "io", "tu", "lui / lei / Lei", "noi", "voi", "loro"], fm, "8pt", ["16mm", None, None, None, None, None, None])}
<div class="two"><div>{_h("2. GLI IRREGOLARI (io)")}
{_tbl(["verbo", "io"], ir, "8pt", ["24mm", None])}
<p class="small" style="margin:.5mm 0">Quasi tutti regolari! <i>Fare, dire, bere, tradurre</i> usano la radice lunga (<i>fac-, dic-, bev-, traduc-</i>); <i>dare</i> e <i>stare</i> fanno <b>-essi</b>: <i>dessi, stessi</i>.</p></div>
<div>{_h("3. COME SE")}
<p class="small" style="margin:.5mm 0"><b>come se</b> vuole <b>sempre</b> il congiuntivo (imperfetto per il presente):<br><i>Urla <b>come se</b> non la <b>sentissimo</b>.</i><br><i>Mi tratta <b>come se fossi</b> una bambina.</i><br><i>Fa <b>come se</b> niente <b>fosse</b>.</i> (= fa finta di niente)<br>Mai l'indicativo: <s>come se è</s>, <s>come se avevo</s>.</p></div></div>
{_h("4. QUANDO SI USA")}
{_tbl(["struttura", "uso", "esempio"], us, "7.8pt", ["42mm", "44mm", None])}
{_dont([("Parla come se è stanca.", "Parla come se <b>fosse</b> stanca."), ("Come se avevo quindici anni.", "Come se <b>avessi</b> quindici anni."), ("Se stassi meglio…", "Se <b>stessi</b> meglio…")])}""",
    24, """<p>Il portoghese ha lo stesso tempo e la stessa regola: <i>como se fosse, como se tivesse</i> → <i>come se fosse, come se avesse</i>. Il problema è la forma: <i>fosse</i> (doppia <i>s</i>), <i>avesse</i> (non <i>tivesse</i>), <i>stessi / dessi</i> (non <i>stassi</i>). Nel parlato italiano molti usano l'indicativo dopo <i>pensavo che</i>, ma dopo <i>come se</i> il congiuntivo è obbligatorio.</p>""")


def concordanza_tempi(b):
    """B1 Progresso 12: la concordanza dei tempi del congiuntivo (penso che sia / pensavo che fosse); credevo di + infinito."""
    ct = [("<b>presente</b>: Penso che…", "Marco <b>sia</b> timido.", "Marco <b>sia stato</b> timido.", "Marco <b>sarà</b> timido."),
          ("<b>passato</b>: Pensavo che…", "Marco <b>fosse</b> timido.", "Marco <b>fosse stato</b> timido.", "Marco <b>sarebbe stato</b> timido.")]
    vb = [("opinione", "pensavo, credevo, mi sembrava, immaginavo"), ("emozione", "avevo paura, ero contento/a, mi dispiaceva"),
          ("volontà", "volevo, preferivo, speravo"), ("dubbio", "non ero sicuro/a, dubitavo")]
    tr = [("avere", "avessi fatto, avesse capito…"), ("essere", "fossi stato/a, fosse arrivato/a…")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: la concordanza dei tempi", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il tempo del congiuntivo dipende dal verbo principale. Se il verbo principale è al <b>presente</b>, usi il congiuntivo presente (<i>penso che <b>sia</b></i>); se è al <b>passato</b> (imperfetto, passato prossimo, condizionale), usi il congiuntivo imperfetto (<i>pensavo che <b>fosse</b></i>). È la regola per parlare di <b>prime impressioni</b> e <b>stereotipi</b>.</div>
{_h("1. LA TABELLA DELLA CONCORDANZA")}
{_tbl(["verbo principale", "contemporaneità", "anteriorità (prima)", "posteriorità (dopo)"], ct, "8pt", ["38mm", None, None, None])}
<div class="two"><div>{_h("2. I VERBI CHE LO VOGLIONO")}
{_tbl(["tipo", "verbi al passato"], vb, "7.9pt", ["20mm", None])}</div>
<div>{_h("3. IL CONGIUNTIVO TRAPASSATO")}
<p class="small" style="margin:.5mm 0">Per un'azione <b>precedente</b> nel passato: congiuntivo imperfetto di <i>avere / essere</i> + participio.</p>
{_tbl(["ausiliare", "esempi"], tr, "7.9pt", ["18mm", None])}
<p class="small" style="margin:.5mm 0"><i>Pensavo che Júlia <b>avesse</b> già <b>mangiato</b>.</i> (lo vedrai meglio nelle prossime unità)</p></div></div>
{_h("4. STESSO SOGGETTO: DI + INFINITO")}
<p class="small" style="margin:.5mm 0"><i>(Io) credevo che (io) fossi…</i> ✗ → <i>Credevo <b>di essere</b> timida.</i> · <i>Pensavo <b>di aver capito</b>.</i> — Ma: <i>Credevo che <b>tu</b> fossi timido</i> (soggetti diversi).</p>
<p class="small" style="margin:.5mm 0"><b>Nel parlato</b> molti italiani dicono <i>pensavo che era</i>: lo sentirai, ma nello scritto e nel registro curato usa <i>pensavo che fosse</i>.</p>
{_dont([("Pensavo che sia timida.", "Pensavo che <b>fosse</b> timida."), ("Credevo che io fossi in ritardo.", "Credevo <b>di essere</b> in ritardo."), ("Non immaginavo che si mangia così tanto.", "Non immaginavo che si <b>mangiasse</b> così tanto.")])}""",
    24, """<p>Il portoghese ha la stessa concordanza (<i>achava que fosse</i>), ma il brasiliano parlato usa spesso l'indicativo: <i>achava que era</i> → lo studente dice <i>pensavo che era</i>. Accettarlo nel parlato veloce, correggerlo nello scritto. Errore tipico: mischiare i tempi (<i>pensavo che sia</i>).</p>""")


def desideri_magari(b):
    """B1 Progresso 13: vorrei che + congiuntivo imperfetto; magari (+ congiuntivo imperfetto / = forse / Magari!)."""
    vc = [("<b>voglio che</b> + congiuntivo presente", "un desiderio forte, realizzabile", "<i>Voglio che tu <b>venga</b>.</i>"),
          ("<b>vorrei che</b> + congiuntivo imperfetto", "un desiderio gentile o difficile", "<i>Vorrei che la casa <b>fosse</b> più grande.</i>"),
          ("<b>vorrei</b> + infinito", "stesso soggetto", "<i>Vorrei <b>avere</b> più ferie.</i>"),
          ("<b>spero che</b> + congiuntivo presente", "una cosa possibile", "<i>Spero che <b>venga</b> l'anno prossimo.</i>")]
    mg = [("<b>Magari!</b> (da solo)", "= Lo vorrei tanto! / Sì, grazie!", "<i>Ti porto in giro io. — <b>Magari!</b></i>"),
          ("<b>Magari</b> + congiuntivo imperfetto", "un desiderio difficile o impossibile", "<i><b>Magari venisse</b> anche mia madre!</i>"),
          ("<b>magari</b> + indicativo", "= forse, chissà", "<i><b>Magari</b> viene l'anno prossimo.</i>")]
    pr = [("io", "vorrei che", "tu venissi"), ("lui / lei", "vorrebbe che", "io tornassi"), ("noi", "vorremmo che", "voi restaste"), ("loro", "vorrebbero che", "noi lavorassimo meno")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: desideri con vorrei che e magari", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per esprimere un <b>desiderio</b> che riguarda un'altra persona o una situazione difficile si usa <b>vorrei che</b> + <b>congiuntivo imperfetto</b>: il condizionale <i>vorrei</i> «trascina» il congiuntivo al passato. <b>Magari</b> ha tre usi: da solo è un desiderio forte, con il congiuntivo imperfetto vuol dire «se solo…», con l'indicativo vuol dire «forse».</div>
{_h("1. VOGLIO CHE, VORREI CHE, SPERO CHE")}
{_tbl(["struttura", "uso", "esempio"], vc, "8pt", ["50mm", "44mm", None])}
<div class="two"><div>{_h("2. VORREI CHE CON TUTTE LE PERSONE")}
{_tbl(["soggetto", "condizionale", "+ congiuntivo imperfetto"], pr, "7.9pt", ["18mm", "24mm", None])}</div>
<div>{_h("3. ATTENZIONE AL SOGGETTO")}
<p class="small" style="margin:.5mm 0">Soggetti <b>diversi</b> → <i>vorrei che</i>: <i>Vorrei che <b>tu</b> avessi più tempo.</i><br>Stesso soggetto → <i>vorrei</i> + infinito: <i>Vorrei <b>avere</b> più tempo.</i> (mai <s>vorrei che io avessi</s>)</p></div></div>
{_h("4. I TRE USI DI MAGARI")}
{_tbl(["uso", "significato", "esempio"], mg, "8pt", ["46mm", "46mm", None])}
{_dont([("Vorrei che tu vieni.", "Vorrei che tu <b>venissi</b>."), ("Vorrei che io avessi più ferie.", "Vorrei <b>avere</b> più ferie."), ("Magari viene! (= se solo venisse)", "Magari <b>venisse</b>!")])}""",
    24, """<p>Il portoghese ha la stessa struttura (<i>queria que você viesse, tomara que</i>). <i>Magari</i> non esiste in portoghese: corrisponde a <i>tomara!, quem dera!</i> (con il congiuntivo) o a <i>talvez</i> (con l'indicativo). L'intonazione aiuta a distinguere: <i>Magari!</i> esclamativo, <i>magari…</i> piatto.</p>""")


def periodo_ipotetico_2(b):
    """B1 Progresso 14: periodo ipotetico della possibilità (se + congiuntivo imperfetto, condizionale presente); se fossi in te."""
    ti = [("<b>1. realtà</b> (probabile)", "se + <b>presente</b>", "<b>presente / futuro</b>", "<i>Se <b>vinco</b>, ti <b>offro</b> la cena.</i>"),
          ("<b>2. possibilità</b> (poco probabile)", "se + <b>congiuntivo imperfetto</b>", "<b>condizionale presente</b>", "<i>Se <b>vincessi</b>, <b>comprerei</b> una casa.</i>"),
          ("<b>2. irrealtà</b> (impossibile oggi)", "se + <b>congiuntivo imperfetto</b>", "<b>condizionale presente</b>", "<i>Se <b>fossi</b> ricca, non <b>lavorerei</b>.</i>")]
    fo = [("essere", "se fossi", "sarei"), ("avere", "se avessi", "avrei"), ("vincere", "se vincessi", "vincerei"), ("potere", "se potessi", "potrei"), ("fare", "se facessi", "farei")]
    us = [("consiglio", "<i>Se fossi in te, non giocherei.</i>"), ("sogno", "<i>Se avessi tempo, imparerei a suonare.</i>"), ("domanda", "<i>Che cosa faresti se vincessi?</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il periodo ipotetico (se vincessi…)", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il periodo ipotetico ha due parti: la <b>condizione</b> (con <i>se</i>) e la <b>conseguenza</b>. Quando la condizione è <b>poco probabile</b> o <b>impossibile nel presente</b> (sogni, desideri, consigli) usi <b>se + congiuntivo imperfetto</b> e il <b>condizionale presente</b>. L'ordine delle due parti è libero: <i>Comprerei una casa se vincessi.</i></div>
{_h("1. REALTÀ O POSSIBILITÀ?")}
{_tbl(["tipo", "condizione", "conseguenza", "esempio"], ti, "7.9pt", ["38mm", "40mm", "32mm", None])}
<div class="two"><div>{_h("2. LE FORME")}
{_tbl(["verbo", "condizione", "conseguenza"], fo, "7.9pt", ["18mm", None, None])}</div>
<div>{_h("3. TRE USI FREQUENTI")}
{_tbl(["uso", "esempio"], us, "7.9pt", ["20mm", None])}
<p class="small" style="margin:.5mm 0"><b>Se fossi in te…</b> = <i>se eu fosse você…</i>: il modo più comune per dare un consiglio.</p></div></div>
{_h("4. MAI IL CONDIZIONALE DOPO SE")}
<p class="small" style="margin:.5mm 0">Dopo <i>se</i> (condizione) non usare il condizionale: <s>se vincerei</s> → <i>se <b>vincessi</b></i>. Nel parlato veloce senti anche <i>se vincevo, compravo</i>: è colloquiale, non usarlo nello scritto.</p>
{_dont([("Se vincerei, comprerei una casa.", "Se <b>vincessi</b>, comprerei una casa."), ("Se avrei tempo, viaggerei.", "Se <b>avessi</b> tempo, viaggerei."), ("Se sarei te, non giocherei.", "Se <b>fossi</b> in te, non giocherei.")])}""",
    24, """<p>La struttura è uguale al portoghese (<i>se eu ganhasse, compraria</i>), quindi è facile da capire. Errori tipici: il condizionale dopo <i>se</i> (<i>se avrei</i>), il calco <i>se io sarei te</i> invece di <i>se fossi in te</i>, e confondere il tipo 1 (probabile) con il tipo 2 (poco probabile).</p>""")


def gerundio_b1(b):
    """B1 Progresso 15: il gerundio da solo (tempo, modo, causa, mezzo), gerundio passato, pronomi, stesso soggetto."""
    us = [("<b>tempo</b> (= quando, mentre)", "<i><b>Arrivando</b> a Lisbona, abbiamo corso.</i>", "= Quando siamo arrivati…"),
          ("<b>modo</b> (= come?)", "<i>La mamma è uscita <b>correndo</b>.</i>", "= di corsa"),
          ("<b>causa</b> (= perché, siccome)", "<i><b>Studiando</b> tanto, non ho tempo di cucinare.</i>", "= Siccome studio tanto…"),
          ("<b>mezzo</b> (= con, facendo)", "<i><b>Sbagliando</b> s'impara.</i>", "= Si impara con gli errori.")]
    fo = [("-are", "guard<b>ando</b>, arriv<b>ando</b>"), ("-ere / -ire", "corr<b>endo</b>, pul<b>endo</b>"), ("irregolari", "fare → <b>facendo</b>, dire → <b>dicendo</b>, bere → <b>bevendo</b>, tradurre → <b>traducendo</b>")]
    pa = [("avendo + participio", "<i><b>Avendo dormito</b> poco, sono stanchissimo.</i>"), ("essendo + participio (accordo!)", "<i><b>Essendo arrivati</b> tardi, abbiamo preso un taxi.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il gerundio", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>All'A2 hai visto <i>stare + gerundio</i> (<i>sto imparando</i>). Il gerundio si usa anche <b>da solo</b>, per collegare due azioni con lo <b>stesso soggetto</b> in una frase più breve ed elegante: dice <b>quando</b>, <b>come</b>, <b>perché</b> o <b>con che mezzo</b> succede qualcosa. Non cambia mai (niente maschile/femminile, singolare/plurale).</div>
{_h("1. QUATTRO SIGNIFICATI")}
{_tbl(["significato", "esempio", "vuol dire"], us, "8pt", ["46mm", None, "46mm"])}
<div class="two"><div>{_h("2. LE FORME")}
{_tbl(["verbo", "gerundio"], fo, "7.9pt", ["20mm", None])}</div>
<div>{_h("3. IL GERUNDIO PASSATO")}
<p class="small" style="margin:.5mm 0">Per un'azione che viene <b>prima</b>:</p>
{_tbl(["forma", "esempio"], pa, "7.9pt", ["30mm", None])}</div></div>
{_h("4. PRONOMI E SOGGETTO")}
<p class="small" style="margin:.5mm 0">I pronomi si attaccano <b>dopo</b> il gerundio: <i><b>Vedendoli</b>, li ho abbracciati. · <b>Parlandone</b> con Davide…</i> Il soggetto deve essere <b>lo stesso</b> nelle due parti; se è diverso, usa <i>quando, mentre, siccome</i>.</p>
{_dont([("Arrivando a casa, il telefono ha suonato.", "<b>Quando sono arrivata</b> a casa, il telefono ha suonato."), ("Li vedendo, ho pianto.", "<b>Vedendoli</b>, ho pianto."), ("Sto avendo un problema.", "<b>Ho</b> un problema.")])}""",
    24, """<p>Il portoghese usa il gerundio molto più dell'italiano (<i>estou tendo, vou estar enviando</i>). Errori tipici: <i>sto avendo</i>, <i>lo vedendo</i>, soggetti diversi. Nel parlato gli italiani dicono spesso <i>quando…, siccome…</i>: accettarlo.</p>""")


def passivo_b1(b):
    """B1 Progresso 16: la forma passiva con essere e venire; il si passivante; il complemento d'agente (da)."""
    es = [("presente", "La biblioteca <b>è rinnovata</b>.", "<b>viene rinnovata</b>"),
          ("passato prossimo", "La biblioteca <b>è stata rinnovata</b>.", "— (non si usa)"),
          ("imperfetto", "La biblioteca <b>era chiusa</b>.", "<b>veniva usata</b> poco"),
          ("futuro", "La biblioteca <b>sarà inaugurata</b> sabato.", "<b>verrà inaugurata</b>")]
    sp = [("singolare", "Il giornale <b>si compra</b> in edicola.", "si + verbo alla 3ª singolare"),
          ("plurale", "Qui <b>si vendono</b> tutti i giornali.", "si + verbo alla 3ª plurale")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: la forma passiva e il si passivante", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Nella forma <b>passiva</b> il soggetto <b>riceve</b> l'azione: <i>Lo studio <b>ha rinnovato</b> la biblioteca</i> → <i>La biblioteca <b>è stata rinnovata</b> dallo studio</i>. È tipica dei <b>giornali</b>, delle notizie e dei testi formali: mette al centro la cosa, non chi fa l'azione. Il participio <b>concorda</b> con il soggetto.</div>
{_h("1. ESSERE O VENIRE + PARTICIPIO")}
{_tbl(["tempo", "con essere", "con venire"], es, "8pt", ["32mm", None, "52mm"])}
<p class="small" style="margin:.5mm 0"><b>Venire</b> si usa solo nei <b>tempi semplici</b> e indica un'azione (<i>viene aperta alle nove</i>); <b>essere</b> può indicare anche uno stato (<i>è aperta fino alle sette</i>).</p>
<div class="two"><div>{_h("2. CHI FA L'AZIONE? DA")}
<p class="small" style="margin:.5mm 0">L'agente si introduce con <b>da</b> (+ articolo): <i>Il progetto è stato seguito <b>da</b> Júlia. · È stato scritto <b>dalla</b> signora Rossi.</i> Spesso l'agente non si dice: non è importante o non si sa.</p></div>
<div>{_h("3. IL SI PASSIVANTE")}
{_tbl(["numero", "esempio", "regola"], sp, "7.9pt", ["16mm", None, "28mm"])}</div></div>
{_h("4. QUALE SCEGLIERE?")}
<p class="small" style="margin:.5mm 0">Notizie, cronaca → <i>è stato rinnovato, verrà inaugurato</i>. Regole, abitudini, istruzioni → <i>si compra, si legge, si fa così</i>. Nel parlato si preferisce spesso la forma attiva.</p>
{_dont([("La biblioteca è venuta rinnovata.", "La biblioteca <b>è stata</b> rinnovata."), ("Qui si vende i giornali.", "Qui si <b>vendono</b> i giornali."), ("Il libro è stato scritto per Calvino.", "Il libro è stato scritto <b>da</b> Calvino.")])}""",
    24, """<p>Il portoghese ha <i>ser + particípio</i> e <i>vende-se / vendem-se</i>, quindi la struttura è nota. Errori tipici: <i>venire</i> nei tempi composti (<i>è venuta rinnovata</i>), il verbo al singolare con il si (<i>si vende i giornali</i>, come <i>vende-se casas</i> nel parlato) e <i>per</i> invece di <i>da</i> (<i>por</i>).</p>""")


def concessive_b1(b):
    """B1 Progresso 17: benché, sebbene, nonostante (che) + congiuntivo; anche se + indicativo; nonostante + nome."""
    cg = [("<b>benché</b>", "+ congiuntivo", "<i>Benché <b>sia</b> piccola, la cucina va bene.</i>"),
          ("<b>sebbene</b>", "+ congiuntivo", "<i>Sebbene <b>viva</b> da sola, non mi sento sola.</i>"),
          ("<b>nonostante (che)</b>", "+ congiuntivo", "<i>Nonostante <b>abbia</b> una fidanzata, non dice niente.</i>"),
          ("<b>anche se</b>", "+ <b>indicativo</b>", "<i>Anche se non <b>sei</b> sposata, sei felice.</i>"),
          ("<b>nonostante</b> + nome", "senza verbo", "<i>Nonostante <b>la pioggia</b>, sono venuti tutti.</i>")]
    tm = [("presente", "Benché <b>lavori</b> tanto, è serena.", "Anche se <b>lavora</b> tanto…"),
          ("passato", "Benché <b>lavorasse</b> tanto, era serena.", "Anche se <b>lavorava</b> tanto…"),
          ("azione finita", "Benché <b>abbia lavorato</b> tutto il giorno…", "Anche se <b>ha lavorato</b>…")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: benché, sebbene, nonostante, anche se", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Le frasi <b>concessive</b> presentano un fatto che sembra un ostacolo, ma che <b>non cambia</b> il risultato: <i>Benché Júlia abbia trentadue anni, non è sposata.</i> Con <b>benché, sebbene, nonostante</b> si usa il <b>congiuntivo</b>; con <b>anche se</b> l'<b>indicativo</b>. Sono tipiche di quando discutiamo, diamo opinioni o difendiamo una scelta.</div>
{_h("1. LE CONGIUNZIONI")}
{_tbl(["congiunzione", "modo", "esempio"], cg, "8pt", ["34mm", "28mm", None])}
{_h("2. QUALE TEMPO?")}
{_tbl(["situazione", "benché / sebbene / nonostante", "anche se"], tm, "7.9pt", ["28mm", None, "50mm"])}
<div class="two"><div>{_h("3. LA POSIZIONE")}
<p class="small" style="margin:.5mm 0">La concessiva può stare prima o dopo: <i>Non è sposata, <b>benché</b> abbia 32 anni.</i> Nella frase principale si può aggiungere <i>comunque, lo stesso</i>: <i>Piove, ma esco <b>lo stesso</b>.</i></p></div>
<div>{_h("4. REGISTRO")}
<p class="small" style="margin:.5mm 0"><i>Anche se</i> è il più comune nel parlato. <i>Benché, sebbene, nonostante</i> sono più formali e frequenti nello scritto. <i>Malgrado</i> = <i>nonostante</i>.</p></div></div>
{_dont([("Benché è tardi, restiamo.", "Benché <b>sia</b> tardi, restiamo."), ("Anche se sia stanca, esco.", "Anche se <b>sono</b> stanca, esco."), ("Nonostante di lavorare tanto…", "Nonostante <b>lavori</b> tanto…")])}""",
    24, """<p>Il portoghese funziona allo stesso modo (<i>embora seja</i>, <i>mesmo que</i> + subjuntivo, <i>apesar de</i> + infinito). Errori tipici: l'indicativo dopo <i>benché</i> (<i>benché è</i>), il congiuntivo dopo <i>anche se</i> (calco di <i>mesmo que seja</i>) e il calco <i>nonostante di</i> + infinito (<i>apesar de</i>).</p>""")


def interrogative_indirette(b):
    """B1 Progresso 18: interrogative indirette (mi chiedo se, non so dove…), modo, trasformazione, domande gentili."""
    vb = [("mi chiedo / mi domando", "<i>Mi chiedo <b>se</b> piacerò ai tuoi genitori.</i>"), ("non so / non ho idea", "<i>Non so <b>che cosa</b> dire.</i>"),
          ("vorrei sapere / sai…?", "<i>Vorrei sapere <b>quando</b> arrivano.</i>"), ("chiedere / domandare (a qualcuno)", "<i>Ti chiederà <b>quanti anni</b> hai.</i>")]
    mo = [("<b>indicativo</b>", "parlato, normale", "<i>Non so se tua madre <b>capisce</b>.</i>"),
          ("<b>congiuntivo</b>", "scritto, registro curato", "<i>Non so se tua madre <b>capisca</b>.</i>"),
          ("<b>condizionale</b>", "possibilità, futuro nel passato", "<i>Mi chiedevo quando ti <b>avremmo conosciuta</b>.</i>")]
    tr = [("«Che cosa studi?»", "Mi chiede che cosa <b>studio</b>."), ("«Dove abitano i tuoi?»", "Vuole sapere dove abitano i <b>miei</b>."),
          ("«Parli italiano?»", "Mi ha chiesto <b>se</b> parlavo italiano.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: le interrogative indirette", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Un'<b>interrogativa indiretta</b> è una domanda «dentro» un'altra frase: <i>Mi chiedo <b>se</b> piacerò.</i> · <i>Non so <b>che cosa</b> dire.</i> Non ha il punto interrogativo (se la frase principale non è una domanda) e serve per esprimere <b>dubbi</b>, riferire domande e fare <b>domande gentili</b>: <i>Potrebbe dirmi dove si trova la stazione?</i></div>
<div class="two"><div>{_h("1. I VERBI CHE LA INTRODUCONO")}
{_tbl(["verbo", "esempio"], vb, "7.9pt", ["34mm", None])}</div>
<div>{_h("2. LE PAROLE INTERROGATIVE")}
<p class="small" style="margin:.5mm 0"><b>se</b> (domanda sì/no) · <b>chi</b> · <b>che cosa / cosa</b> · <b>come</b> · <b>dove</b> · <b>quando</b> · <b>perché</b> · <b>quanto/a/i/e</b> · <b>quale/i</b> · <b>da quanto tempo</b><br>L'ordine delle parole <b>non cambia</b>: <i>Non so dove <b>abita</b> Chiara.</i></p></div></div>
{_h("3. INDICATIVO, CONGIUNTIVO O CONDIZIONALE?")}
{_tbl(["modo", "quando", "esempio"], mo, "8pt", ["28mm", "46mm", None])}
{_h("4. DALLA DOMANDA DIRETTA ALL'INDIRETTA")}
{_tbl(["domanda diretta", "domanda indiretta"], tr, "7.9pt", ["50mm", None])}
<p class="small" style="margin:.5mm 0">Cambiano le persone (<i>tu → io</i>, <i>tuoi → miei</i>); se il verbo principale è al passato, il tempo va indietro (<i>parli → parlavo</i>). Domande gentili: <i><b>Sa</b> dirmi… ? · <b>Potrebbe</b> dirmi… ? · <b>Vorrei sapere</b>…</i></p>
{_dont([("Non so cosa che dire.", "Non so <b>che cosa</b> dire."), ("Mi chiedo quando che arrivano.", "Mi chiedo <b>quando</b> arrivano."), ("Mi ha chiesto se io parlo italiano.", "Mi ha chiesto se <b>parlavo</b> italiano.")])}""",
    24, """<p>La struttura è identica al portoghese (<i>me pergunto se</i>, <i>não sei o que</i>). Errori tipici: il calco <i>cosa che</i> (<i>o que</i>), <i>quando che</i> / <i>dove che</i> del parlato brasiliano (<i>quando que</i>) e il tempo che non va indietro dopo un verbo al passato. Il congiuntivo è facoltativo: non pretenderlo nel parlato.</p>""")


def discorso_indiretto_passato(b):
    """B1 Progresso 19: il discorso indiretto con il verbo introduttivo al passato (cambi di tempo, imperativo → di + infinito, tempo e luogo)."""
    tm = [("presente", "«Sono stanca.»", "Ha detto che <b>era</b> stanca."),
          ("passato prossimo", "«Ho trovato un lavoro.»", "Ha detto che <b>aveva trovato</b> un lavoro."),
          ("futuro", "«Tornerò.»", "Ha detto che <b>sarebbe tornato</b>."),
          ("imperativo", "«Torna a Natale!»", "Mi ha chiesto <b>di tornare</b> a Natale."),
          ("congiuntivo presente", "«Spero che tu stia bene.»", "Ha detto che sperava che <b>stessi</b> bene.")]
    tl = [("oggi", "quel giorno"), ("domani", "il giorno dopo"), ("ieri", "il giorno prima"), ("la settimana prossima", "la settimana dopo"), ("qui / questo", "lì / quello")]
    vb = [("dire / raccontare / spiegare", "che + indicativo"), ("rispondere / scrivere", "che + indicativo"), ("chiedere / dire / pregare", "di + infinito (ordini)"), ("promettere", "di + infinito / che + cond. passato")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il discorso indiretto al passato", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>All'A2 hai riferito parole con il verbo al presente (<i>dice che è stanca</i>). Quando il verbo che introduce è al <b>passato</b> (<i>ha detto, diceva, disse</i>), i tempi <b>vanno indietro</b>: <i>«Tornerò»</i> → <i>Ha detto che <b>sarebbe tornato</b></i>. Cambiano anche le <b>persone</b> e le parole di <b>tempo</b> e <b>luogo</b>.</div>
{_h("1. COME CAMBIANO I TEMPI")}
{_tbl(["discorso diretto", "esempio", "discorso indiretto"], tm, "8pt", ["38mm", "48mm", None])}
<div class="two"><div>{_h("2. TEMPO E LUOGO")}
{_tbl(["diretto", "indiretto"], tl, "7.9pt", ["34mm", None])}</div>
<div>{_h("3. I VERBI CHE INTRODUCONO")}
{_tbl(["verbo", "costruzione"], vb, "7.9pt", ["36mm", None])}</div></div>
{_h("4. IL FUTURO NEL PASSATO")}
<p class="small" style="margin:.5mm 0">Per un'azione futura vista dal passato l'italiano usa il <b>condizionale passato</b>, anche se l'azione è ancora possibile: <i>Ha detto che <b>sarebbe venuto</b> domani.</i> Nel parlato si sente anche <i>ha detto che viene / che veniva</i>, ma non il condizionale presente (<s>ha detto che verrebbe</s>). Imperfetto, trapassato e condizionale passato <b>non cambiano</b>.</p>
{_dont([("Ha detto che verrebbe a giugno.", "Ha detto che <b>sarebbe venuto</b> a giugno."), ("Mi ha chiesto che torno a Natale.", "Mi ha chiesto <b>di tornare</b> a Natale."), ("Ha detto che ha trovato un lavoro ieri.", "Ha detto che <b>aveva trovato</b> un lavoro <b>il giorno prima</b>.")])}""",
    24, """<p>In portoghese il futuro nel passato si fa con il condizionale semplice (<i>disse que viria</i>): lo studente traduce <i>ha detto che verrebbe</i>. In italiano serve il condizionale passato (<i>sarebbe venuto</i>). Altri errori: <i>chiedere che</i> + presente invece di <i>chiedere di</i> + infinito, e le parole di tempo che non cambiano.</p>""")


def relativi_b1(b):
    """B1 Progresso 21: pronomi relativi il quale, il cui, chi, quello che / ciò che; in cui, da cui."""
    tb = [("<b>che</b>", "soggetto / oggetto", "<i>La collega <b>che</b> arriva da Torino.</i>"),
          ("<b>cui</b> (con preposizione)", "dopo <i>a, di, da, in, con, per…</i>", "<i>Il posto <b>in cui</b> dormo. · La finestra <b>da cui</b> si vedono i colli.</i>"),
          ("<b>il quale, la quale, i quali, le quali</b>", "= che / cui, più formale; chiarisce il genere", "<i>Una collega, <b>la quale</b> arriva lunedì. · Il capo, <b>con il quale</b> ho parlato.</i>"),
          ("<b>il cui, la cui, i cui, le cui</b>", "possesso (= di cui)", "<i>I clienti, <b>i cui</b> progetti cominciano a luglio.</i>"),
          ("<b>chi</b>", "= la persona che / le persone che", "<i><b>Chi</b> vuole potrà lavorare da casa.</i>"),
          ("<b>quello che / ciò che</b>", "= la cosa che", "<i>Era <b>quello che</b> chiedevamo.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i pronomi relativi", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>I pronomi relativi collegano due frasi e permettono di non ripetere un nome: <i>Arriva una collega. La collega viene da Torino.</i> → <i>Arriva una collega <b>che</b> viene da Torino.</i> All'A2 hai visto <b>che</b> e <b>cui</b>. Al B1 si aggiungono <b>il quale</b>, <b>il cui</b>, <b>chi</b> e <b>quello che</b>, molto usati nelle mail di lavoro e nei testi formali.</div>
{_h("1. LA TABELLA DEI RELATIVI")}
{_tbl(["relativo", "uso", "esempio"], tb, "7.9pt", ["46mm", "44mm", None])}
<div class="two"><div>{_h("2. IL CUI: ATTENZIONE ALL'ARTICOLO")}
<p class="small" style="margin:.5mm 0">L'articolo concorda con la cosa posseduta, non con il possessore: <i>il cliente, <b>la cui</b> casa…</i> · <i>la collega, <b>il cui</b> ufficio…</i> · <i>i clienti, <b>i cui</b> progetti…</i></p></div>
<div>{_h("3. CHI: SEMPRE SINGOLARE")}
<p class="small" style="margin:.5mm 0"><i>Chi</i> vuole il verbo al <b>singolare</b>, anche se pensi a molte persone: <i>Chi <b>lavora</b> da casa ha bisogno di una pausa.</i> Si usa nei proverbi: <i>Chi dorme non piglia pesci.</i></p></div></div>
{_h("4. QUELLO CHE / TUTTO QUELLO CHE")}
<p class="small" style="margin:.5mm 0"><i><b>Quello che</b> non capisco è dove la mettiamo.</i> · <i>Fai <b>tutto quello che</b> vuoi.</i> <b>Ciò che</b> è uguale, ma più formale. Non dire <i>la cosa che</i> quando puoi dire <i>quello che</i>.</p>
{_dont([("La collega che ho parlato.", "La collega <b>con cui / con la quale</b> ho parlato."), ("Il cliente che il progetto è pronto.", "Il cliente <b>il cui</b> progetto è pronto."), ("Chi vogliono, possono restare.", "Chi <b>vuole</b>, <b>può</b> restare.")])}""",
    24, """<p>Il portoghese ha gli stessi pronomi (<i>o qual, cujo, quem, o que</i>), ma il brasiliano parlato usa quasi sempre <i>que</i>: lo studente dice <i>la collega che ho parlato</i> (<i>a colega que eu falei</i>) e evita <i>il cui</i>. Attenzione: <i>cujo</i> non ha articolo, <i>il cui</i> sì. <i>Chi</i> = <i>quem</i> generico, con il verbo al singolare.</p>""")


def lettera_formale(b):
    """B1 Progresso 22: la lettera formale e il reclamo (Spettabile/Gentile, Lei e Voi, condizionale di cortesia)."""
    tb = [("<b>oggetto</b>", "una riga, chiara", "<i>Oggetto: reclamo ordine n. 4521</i>"),
          ("<b>apertura</b>", "azienda / persona", "<i><b>Spettabile</b> servizio clienti, · <b>Gentile</b> signora Bianchi, · <b>Egregio</b> dottor Neri,</i>"),
          ("<b>inizio</b>", "perché scrivi", "<i>Vi scrivo <b>in merito a</b>… · Le scrivo <b>per</b> segnalare…</i>"),
          ("<b>problema</b>", "fatti, date, numeri", "<i>La scrivania è arrivata danneggiata l'8 giugno.</i>"),
          ("<b>richiesta</b>", "condizionale di cortesia", "<i>Vi sarei grata se poteste… · Potrebbe…? · Vorrei chiedere…</i>"),
          ("<b>chiusura</b>", "formula fissa", "<i>In attesa di un Vostro cortese riscontro, porgo distinti saluti. · Cordiali saluti</i>")]
    inf = [("Ciao!", "Gentile signora… / Spettabile…"), ("Mi mandi…?", "Potrebbe inviarmi…?"),
           ("Grazie mille!", "La ringrazio in anticipo."), ("Rispondimi presto.", "Resto in attesa di un Suo riscontro."),
           ("Un abbraccio", "Cordiali saluti")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: la lettera formale", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>In italiano le mail e le lettere formali (a un'azienda, a un ufficio, a una persona che non conosci) seguono uno schema fisso, con formule che non cambiano. Usarle bene è importante: un reclamo scritto con cortesia e precisione ottiene una risposta molto più spesso di un messaggio arrabbiato.</div>
{_h("1. LO SCHEMA DELLA LETTERA")}
{_tbl(["parte", "che cosa", "formula"], tb, "7.9pt", ["24mm", "36mm", None])}
<div class="two"><div>{_h("2. LEI O VOI?")}
<p class="small" style="margin:.5mm 0">A <b>una persona</b>: <b>Lei</b> (<i>Le scrivo, La ringrazio, la Sua risposta</i>). A <b>un'azienda</b> o un ufficio: <b>Voi</b> (<i>Vi scrivo, Vi ringrazio, il Vostro riscontro</i>). Nelle lettere molti scrivono la maiuscola di cortesia: <i>Lei, Suo, Vostro</i>. Non mescolare mai <i>tu</i> e <i>Lei</i>.</p></div>
<div>{_h("3. DA INFORMALE A FORMALE")}
{_tbl(["informale", "formale"], inf, "7.6pt", ["24mm", None])}</div></div>
{_dont([("Assunto: ordine 4521", "<b>Oggetto</b>: ordine 4521 (<i>assunto</i> = preso a lavorare)"), ("Spettabile signora Bianchi,", "<b>Gentile</b> signora Bianchi (<i>Spettabile</i> solo per aziende)"), ("Aspetto il Vostro ritorno.", "Attendo un Vostro cortese <b>riscontro</b>.")])}""",
    24, """<p>Il brasiliano trasporta le formule del portoghese: <i>Prezado</i> → <i>Gentile</i>, <i>Assunto</i> → <i>Oggetto</i>, <i>Atenciosamente</i> → <i>Cordiali / Distinti saluti</i>, <i>aguardo retorno</i> → <i>attendo riscontro</i>. Insistere sul condizionale: <i>Voglio una scrivania nuova</i> suona aggressivo.</p>""")


def periodo_ipotetico_3(b):
    """B1 Progresso 23: periodo ipotetico dell'irrealtà nel passato (se + congiuntivo trapassato, condizionale passato); misto."""
    fo = [("verbi con <b>avere</b>", "se <b>avessi</b> saputo", "<b>avrei</b> portato"),
          ("verbi con <b>essere</b>", "se <b>fossi</b> andata", "<b>sarei</b> rimasta"),
          ("tutte le persone", "avessi, avessi, avesse, avessimo, aveste, avessero", "avrei, avresti, avrebbe, avremmo, avreste, avrebbero")]
    ti = [("<b>1. realtà</b>", "se + presente", "presente / futuro", "<i>Se <b>vieni</b>, ti <b>porto</b> in montagna.</i>"),
          ("<b>2. possibilità</b>", "se + cong. imperfetto", "condizionale presente", "<i>Se <b>venissi</b>, ti <b>porterei</b> in montagna.</i>"),
          ("<b>3. irrealtà nel passato</b>", "se + <b>cong. trapassato</b>", "<b>condizionale passato</b>", "<i>Se <b>fossi venuta</b>, ti <b>avrei portato</b> in montagna.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il periodo ipotetico (se l'avessi saputo…)", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il terzo tipo di periodo ipotetico parla del <b>passato che non si può più cambiare</b>: rimpianti, errori, occasioni perse. La condizione non si è realizzata, quindi anche la conseguenza non c'è stata: <i>Se l'avessi saputo, avrei portato una torta</i> (ma non lo sapevo e non l'ho portata).</div>
{_h("1. LE FORME")}
{_tbl(["", "condizione: se + congiuntivo trapassato", "conseguenza: condizionale passato"], fo, "7.9pt", ["30mm", None, None])}
<p class="small" style="margin:.5mm 0">Il <b>congiuntivo trapassato</b> = congiuntivo imperfetto di <i>avere / essere</i> + participio. Con <i>essere</i> il participio concorda: <i>se Camila fosse <b>andata</b>, se fossimo <b>arrivati</b></i>.</p>
{_h("2. I TRE TIPI A CONFRONTO")}
{_tbl(["tipo", "condizione", "conseguenza", "esempio"], ti, "7.8pt", ["34mm", "34mm", "32mm", None])}
<div class="two"><div>{_h("3. IL PERIODO MISTO")}
<p class="small" style="margin:.5mm 0">Condizione nel passato, conseguenza <b>oggi</b>: se + cong. trapassato → <b>condizionale presente</b>. <i>Se avessi messo le scarpe giuste, adesso non <b>avrei</b> male ai piedi.</i></p></div>
<div>{_h("4. NEL PARLATO")}
<p class="small" style="margin:.5mm 0">Gli italiani dicono spesso <i>Se lo <b>sapevo</b>, <b>portavo</b> una torta</i> (due imperfetti). È colloquiale: capiscilo, ma nello scritto usa la forma completa.</p></div></div>
{_dont([("Se l'avrei saputo, avrei portato una torta.", "Se l'<b>avessi saputo</b>, avrei portato una torta."), ("Se avessi saputo, porterei una torta.", "Se avessi saputo, <b>avrei portato</b> una torta."), ("Se fossi andato (Camila)…", "Se <b>fossi andata</b>… (con <i>essere</i> concorda)")])}""",
    24, """<p>La struttura è uguale al portoghese (<i>se eu tivesse sabido, teria levado</i>): <i>avessi saputo</i> = <i>tivesse sabido</i>. Errori tipici: il condizionale dopo <i>se</i> (<i>se avrei saputo</i>), la conseguenza al condizionale presente e l'accordo con <i>essere</i>. Pronuncia: <i>avremmo</i> (condizionale) ≠ <i>avremo</i> (futuro).</p>""")


def infinito_passato(b):
    """B1 Progresso 24: infinito passato (aver / essere + participio); dopo, prima di, senza; credo di aver…; dopo che."""
    fo = [("con <b>avere</b>", "<b>aver(e)</b> + participio", "<i>dopo <b>aver studiato</b>, dopo <b>averlo accettato</b></i>"),
          ("con <b>essere</b>", "<b>essere</b> + participio (accordo!)", "<i>dopo <b>essere arrivato</b> · Chiara, dopo <b>essere uscita</b>…</i>"),
          ("riflessivi", "<b>essersi</b> + participio", "<i>dopo <b>esserti liberato</b>, dopo <b>essermi svegliata</b></i>")]
    us = [("<b>dopo</b> + infinito <b>passato</b>", "un'azione finita prima", "<i><b>Dopo aver studiato</b> tre settimane, ho preso 24.</i>"),
          ("<b>prima di</b> + infinito <b>presente</b>", "un'azione che viene dopo", "<i><b>Prima di decidere</b>, ci pensi bene.</i>"),
          ("<b>senza</b> + infinito", "= e non…", "<i>È uscito <b>senza salutare</b>. · <b>Senza aver visto</b> la Sicilia…</i>"),
          ("<b>credo / penso / mi sembra di</b> + inf. passato", "stesso soggetto, passato", "<i><b>Credo di aver capito</b> una cosa.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: l'infinito passato (dopo aver studiato)", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>L'<b>infinito passato</b> (<i>aver studiato, essere arrivato</i>) indica un'azione <b>già finita</b>. Si usa soprattutto dopo <b>dopo</b>, <b>senza</b> e i verbi di opinione (<i>credo di…</i>), quando il <b>soggetto è lo stesso</b> nelle due parti della frase. Rende il racconto più breve e più elegante.</div>
{_h("1. LE FORME")}
{_tbl(["", "forma", "esempio"], fo, "7.9pt", ["22mm", "52mm", None])}
<p class="small" style="margin:.5mm 0">Nel parlato <i>avere</i> perde la <i>-e</i>: <i>aver studiato</i>. I pronomi si attaccano all'ausiliare: <i>aver<b>lo</b> fatto, esser<b>ci</b> andati</i>.</p>
{_h("2. QUATTRO USI")}
{_tbl(["costruzione", "significato", "esempio"], us, "7.9pt", ["50mm", "38mm", None])}
<div class="two"><div>{_h("3. ATTENZIONE: DOPO ≠ PRIMA DI")}
<p class="small" style="margin:.5mm 0"><b>dopo</b> + infinito <b>passato</b> (<i>dopo aver mangiato</i>) ma <b>prima di</b> + infinito <b>presente</b> (<i>prima di mangiare</i>). Mai <s>dopo mangiare</s>.</p></div>
<div>{_h("4. SOGGETTI DIVERSI: DOPO CHE")}
<p class="small" style="margin:.5mm 0">Se i soggetti sono diversi usa <b>dopo che</b> + indicativo: <i><b>Dopo che</b> il professore <b>ha parlato</b>, Bruno ha deciso.</i></p></div></div>
{_dont([("Dopo studiare, sono uscito.", "<b>Dopo aver studiato</b>, sono uscito."), ("Dopo aver arrivato, ho chiamato.", "Dopo <b>essere arrivato</b>, ho chiamato."), ("Prima di che decidi, pensaci.", "<b>Prima di decidere</b>, pensaci.")])}""",
    24, """<p>Il portoghese dice <i>depois de estudar</i> (infinito semplice): lo studente dice <i>dopo studiare</i>, l'errore più frequente di questa unità. Altri errori: l'ausiliare sbagliato (<i>dopo aver arrivato</i>), l'accordo con <i>essere</i>, e <i>prima di che</i> (calco di <i>antes que</i>).</p>""")


def futuro_anteriore(b):
    """B1 Progresso 25: futuro anteriore (avrò / sarò + participio); quando, appena, dopo che, entro; supposizione nel passato."""
    fo = [("io", "avrò finito", "sarò tornato/a"), ("tu", "avrai finito", "sarai tornato/a"), ("lui / lei", "avrà finito", "sarà tornato/a"),
          ("noi", "avremo finito", "saremo tornati/e"), ("voi", "avrete finito", "sarete tornati/e"), ("loro", "avranno finito", "saranno tornati/e")]
    us = [("<b>prima</b> di un'altra azione futura", "quando / appena / dopo che + <b>fut. anteriore</b> → futuro", "<i><b>Quando avrà imparato</b> i conti, <b>potrò</b> andare in ferie.</i>"),
          ("<b>entro</b> una data", "entro / per + tempo", "<i><b>Entro</b> fine luglio <b>avrò finito</b> tutti gli esami.</i>"),
          ("<b>supposizione</b> sul passato", "= probabilmente + passato prossimo", "<i>L'esame <b>sarà durato</b> di più. (= Probabilmente è durato…)</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il futuro anteriore (avrà già finito?)", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il <b>futuro anteriore</b> (<i>avrò finito, sarà tornata</i>) è il «passato del futuro»: un'azione che sarà <b>già finita</b> in un momento futuro. Gli italiani lo usano molto anche per fare <b>ipotesi sul passato</b>: <i>Non risponde… si <b>sarà scaricato</b> il telefono.</i></div>
<div class="two"><div>{_h("1. LE FORME")}
{_tbl(["", "con avere", "con essere"], fo, "7.9pt", ["16mm", None, None])}
<p class="small" style="margin:.5mm 0">= futuro di <i>avere / essere</i> + participio. Con <i>essere</i> il participio concorda.</p></div>
<div>{_h("2. IPOTESI: OGGI O PRIMA?")}
<p class="small" style="margin:.5mm 0"><b>presente</b> → futuro semplice: <i>Sarà stanco. Saranno le sette.</i><br><b>passato</b> → futuro anteriore: <i>Sarà stato stanco. Avrà perso l'autobus.</i></p>
<p class="small" style="margin:.5mm 0">Anche nelle domande: <i>Dove <b>sarà andato</b>? Che cosa <b>avrà detto</b>?</i></p></div></div>
{_h("3. TRE USI")}
{_tbl(["uso", "struttura", "esempio"], us, "7.9pt", ["40mm", "50mm", None])}
{_h("4. NEL PARLATO")}
<p class="small" style="margin:.5mm 0">Con <i>quando</i> e <i>appena</i> molti italiani usano anche il presente: <i>Quando <b>finisco</b> gli esami, <b>compro</b> la moto.</i> È corretto e informale. Ma non mescolare: <s>quando ho finito…, comprerò</s>.</p>
{_dont([("Quando ho finito gli esami, comprerò la moto.", "Quando <b>avrò finito</b> gli esami, comprerò la moto."), ("Quando avessi finito, ti chiamo.", "Quando <b>avrò finito</b>, ti chiamo."), ("Giulia sarà arrivato tardi.", "Giulia sarà <b>arrivata</b> tardi.")])}""",
    24, """<p>Il futuro anteriore corrisponde al portoghese <i>quando eu tiver terminado</i> (futuro do subjuntivo composto): lo studente prova <i>quando avessi finito</i> o <i>quando ho finito</i>. Per le ipotesi il brasiliano usa <i>deve ter + particípio</i> o <i>será que…?</i>: in italiano basta <i>avrà perso, sarà andato</i>.</p>""")


def passato_remoto(b):
    """B1 Progresso 26: passato remoto (regolari, irregolari frequenti, schema 1-3-3), usi; contrasto con il passato prossimo."""
    re_ = [("io", "creai", "credetti / credei", "partii"), ("tu", "creasti", "credesti", "partisti"), ("lui / lei", "<b>creò</b>", "<b>credette / credé</b>", "<b>partì</b>"),
           ("noi", "creammo", "credemmo", "partimmo"), ("voi", "creaste", "credeste", "partiste"), ("loro", "<b>crearono</b>", "<b>credettero</b>", "<b>partirono</b>")]
    ir = [("essere", "fui, fosti, <b>fu</b>, fummo, foste, <b>furono</b>"), ("avere", "ebbi, avesti, <b>ebbe</b>, avemmo, aveste, <b>ebbero</b>"),
          ("fare", "feci, facesti, <b>fece</b>… <b>fecero</b>"), ("dire", "dissi, dicesti, <b>disse</b>… <b>dissero</b>"),
          ("nascere · vivere · volere", "<b>nacque</b> · <b>visse</b> · <b>volle</b>"), ("venire · crescere · prendere", "<b>venne</b> · <b>crebbe</b> · <b>prese</b>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il passato remoto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il <b>passato remoto</b> racconta fatti <b>lontani e chiusi</b>, senza legame con il presente: la storia, le biografie, i romanzi, le favole. Al B1 è importante soprattutto <b>riconoscerlo</b> quando leggi o ascolti; nel parlato del Nord e del Centro si usa poco, ma in Sicilia e in parte del Sud si usa ogni giorno.</div>
{_h("1. I VERBI REGOLARI")}
{_tbl(["", "-are (creare)", "-ere (credere)", "-ire (partire)"], re_, "7.9pt", ["18mm", None, None, None])}
<div class="two"><div>{_h("2. GLI IRREGOLARI PIÙ FREQUENTI")}
{_tbl(["verbo", "forme"], ir, "7.6pt", ["28mm", None])}
<p class="small" style="margin:.5mm 0"><b>Schema 1-3-3</b>: di solito sono irregolari solo <i>io</i>, <i>lui/lei</i> e <i>loro</i> (<i>feci, fece, fecero</i>); le altre persone sono regolari.</p></div>
<div>{_h("3. REMOTO O PROSSIMO?")}
<p class="small" style="margin:.5mm 0"><b>passato prossimo</b>: un fatto legato al presente o recente: <i>Stamattina <b>ho mangiato</b> un'arancina.</i><br><b>passato remoto</b>: un fatto storico o lontano: <i>Ruggero II <b>fu</b> incoronato nel 1130.</i></p>
<p class="small" style="margin:.5mm 0">Nella stessa storia si usano spesso <b>passato remoto</b> (azioni) e <b>imperfetto</b> (descrizioni): <i>Federico <b>era</b> un bambino quando <b>arrivò</b> a Palermo.</i></p></div></div>
{_dont([("Ieri Ruggero è stato incoronato… (storia antica)", "Nel 1130 Ruggero <b>fu</b> incoronato."), ("Lui parlo con la guida.", "Lui <b>parlò</b> con la guida (accento!)."), ("Federico nascé a Jesi.", "Federico <b>nacque</b> a Jesi.")])}""",
    24, """<p>Il pretérito perfeito portoghese copre sia il passato prossimo sia il remoto: lo studente non sente la differenza. Al B1 basta riconoscere il remoto e usare la 3ª persona nelle biografie. Attenzione all'accento: <i>parlo</i> (presente) ≠ <i>parlò</i> (remoto). Gli irregolari si imparano con lo schema 1-3-3.</p>""")


def indefiniti_congiuntivo(b):
    """B1 Progresso 27: qualsiasi / qualunque, chiunque, dovunque / ovunque, comunque + congiuntivo; usi senza congiuntivo."""
    tb = [("<b>qualsiasi / qualunque</b> + nome", "una cosa, non importa quale", "<i><b>Qualsiasi</b> lavoro tu <b>trovi</b>, sarai brava.</i>"),
          ("<b>qualsiasi cosa / qualunque cosa</b>", "tutto, non importa che cosa", "<i><b>Qualunque cosa</b> <b>succeda</b>, festeggiamo.</i>"),
          ("<b>chiunque</b>", "una persona, non importa chi", "<i><b>Chiunque abbia lavorato</b> con te lo sa.</i>"),
          ("<b>dovunque / ovunque</b>", "un luogo, non importa dove", "<i><b>Dovunque</b> mi <b>offrano</b> un lavoro, ci vado.</i>"),
          ("<b>comunque</b>", "un modo, non importa come", "<i><b>Comunque vada</b>, hai imparato tantissimo.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: qualsiasi, chiunque, dovunque + congiuntivo", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Questi indefiniti dicono che <b>non importa</b> quale cosa, quale persona, quale luogo o quale modo: il risultato è lo stesso. Quando introducono una frase con un verbo, il verbo va al <b>congiuntivo</b>, perché parliamo di qualcosa di incerto o possibile: <i>Qualsiasi cosa mi <b>dica</b>…</i></div>
{_h("1. LA TABELLA")}
{_tbl(["indefinito", "significato", "esempio"], tb, "7.9pt", ["50mm", "44mm", None])}
<div class="two"><div>{_h("2. INVARIABILI E SINGOLARI")}
<p class="small" style="margin:.5mm 0"><i>Qualsiasi</i> e <i>qualunque</i> non cambiano e vogliono il nome al <b>singolare</b>: <i>qualsiasi <b>lavoro</b>, qualunque <b>città</b></i>. Mai <s>qualsiasi cose</s>. Il tempo del congiuntivo segue le regole che conosci: <i>chiunque <b>abbia</b> lavorato</i> (passato).</p></div>
<div>{_h("3. SENZA CONGIUNTIVO")}
<p class="small" style="margin:.5mm 0"><b>Chiunque</b> da solo = tutti: <i>Chiunque può farlo.</i><br><b>Comunque</b> da solo = <i>in ogni caso</i>: <i>Comunque, domani festeggiamo.</i><br><b>Un … qualsiasi</b> (dopo il nome) = normale, senza importanza: <i>Non è un lavoro qualsiasi.</i></p></div></div>
{_dont([("Qualunque cosa succede, festeggiamo.", "Qualunque cosa <b>succeda</b>, festeggiamo."), ("Chiunque vengono, sono benvenuti.", "Chiunque <b>venga</b>, è benvenuto."), ("Qualsiasi cose ti servono…", "Qualsiasi <b>cosa</b> ti <b>serva</b>…")])}""",
    24, """<p>Il portoghese ha le stesse strutture con il subjuntivo (<i>qualquer coisa que aconteça, quem quer que seja, onde quer que vá</i>): l'idea è facile. Errori tipici: il plurale (<i>quaisquer</i> → lo studente dice <i>qualsiasi cose</i>), l'indicativo dopo <i>qualunque cosa</i>, il verbo plurale dopo <i>chiunque</i> e <i>comunque</i> usato come <i>como</i>.</p>""")


def condizionale_congiuntivo(b):
    """B1 Progresso 28: condizionale + che + congiuntivo imperfetto (vorrei che, bisognerebbe che, sarebbe meglio che…); infinito vs che."""
    tb = [("<b>vorrei che</b>", "desiderio", "<i>Vorrei che il cortile <b>diventasse</b> un giardino.</i>"),
          ("<b>preferirei che</b>", "preferenza", "<i>Preferirei che me lo <b>diceste</b> direttamente.</i>"),
          ("<b>bisognerebbe che</b>", "necessità (gentile)", "<i>Bisognerebbe che ogni famiglia <b>pagasse</b> una quota.</i>"),
          ("<b>sarebbe meglio / bello che</b>", "consiglio, opinione", "<i>Sarebbe meglio che ne <b>parlassimo</b> a settembre.</i>"),
          ("<b>mi piacerebbe che</b>", "desiderio", "<i>Mi piacerebbe che i bambini <b>avessero</b> un posto per giocare.</i>"),
          ("<b>sarebbe ora che</b>", "impazienza", "<i>Sarebbe ora che la <b>mettesse</b>!</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: vorrei che… + congiuntivo imperfetto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per fare <b>proposte</b>, dare <b>consigli</b> e esprimere <b>desideri</b> in modo gentile usi un verbo al <b>condizionale</b> + <i>che</i> + <b>congiuntivo imperfetto</b>. È la regola della concordanza: dopo il condizionale presente il congiuntivo va all'<b>imperfetto</b>, anche se parli di oggi o del futuro.</div>
{_h("1. LE ESPRESSIONI PIÙ USATE")}
{_tbl(["espressione", "funzione", "esempio"], tb, "7.9pt", ["44mm", "34mm", None])}
<div class="two"><div>{_h("2. INFINITO O CHE?")}
<p class="small" style="margin:.5mm 0"><b>Stesso soggetto</b> → infinito: <i>(Io) vorrei <b>fare</b> il progetto.</i><br><b>Soggetti diversi</b> → che + congiuntivo: <i>(Io) vorrei che <b>tu facessi</b> il progetto.</i><br>Con le forme impersonali (<i>bisognerebbe, sarebbe meglio</i>) l'infinito vale per tutti: <i>Bisognerebbe <b>votare</b>.</i></p></div>
<div>{_h("3. IL QUADRO DELLA CONCORDANZA")}
<p class="small" style="margin:.5mm 0"><i>Voglio</i> che tu <b>venga</b> (presente → cong. presente).<br><i>Vorrei</i> che tu <b>venissi</b> (condizionale → cong. imperfetto).<br><i>Volevo</i> che tu <b>venissi</b> (passato → cong. imperfetto).<br><i>Bastava</i> che qualcuno lo <b>chiedesse</b>.</p></div></div>
{_dont([("Vorrei che tu vieni.", "Vorrei che tu <b>venissi</b>."), ("Vorrei che tu venga domani.", "Vorrei che tu <b>venissi</b> domani (con il condizionale)."), ("Vorrei che io andassi al mare.", "<b>Vorrei andare</b> al mare (stesso soggetto).")])}""",
    24, """<p>In portoghese si dice <i>eu queria que você viesse</i>: la struttura è uguale, ma lo studente spesso mette l'indicativo (<i>vorrei che vieni</i>) o il congiuntivo presente (<i>vorrei che venga</i>, frequente anche tra gli italiani nel parlato: correggerlo con calma). Ricordare l'infinito quando il soggetto è lo stesso.</p>""")


def fare_causativo(b):
    """B1 Progresso 29: fare + infinito (causativo), farsi fare, pronomi e accordo, agente con a/da."""
    tb = [("<b>fare</b> + infinito + oggetto", "un'altra persona fa l'azione", "<i>Faccio <b>riparare</b> la moto.</i>"),
          ("+ <b>a / da</b> + persona", "chi fa l'azione", "<i>Faccio controllare la moto <b>al / dal</b> meccanico.</i>"),
          ("<b>pronome</b> + fare + infinito", "il pronome va prima di <i>fare</i>", "<i><b>La</b> faccio riparare. <b>Me lo</b> faccio fare.</i>"),
          ("<b>avere</b> + fatto + infinito", "passato prossimo", "<i>L'amministratore <b>ha fatto mettere</b> la rastrelliera.</i>"),
          ("<b>farsi</b> + infinito", "per sé stessi: <b>essere</b> al passato", "<i>Mi <b>sono fatta</b> tagliare i capelli.</i>"),
          ("fare + infinito (senza oggetto)", "causa una reazione", "<i>Mi fa <b>ridere</b>. Mi hai fatto <b>aspettare</b>!</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: fare + infinito e farsi fare", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con <b>fare + infinito</b> dici che <b>non fai tu</b> l'azione: la fai fare a un'altra persona (il meccanico, il parrucchiere, l'amministratore). Con <b>farsi fare</b> la persona fa qualcosa <b>per te</b> o <b>su di te</b>: <i>mi faccio tagliare i capelli</i>. Attenzione: <i>ho tagliato i capelli</i> vuol dire che li hai tagliati <b>da solo</b>!</div>
{_h("1. LE FORME")}
{_tbl(["struttura", "uso", "esempio"], tb, "7.9pt", ["44mm", "40mm", None])}
<div class="two"><div>{_h("2. DOVE VANNO I PRONOMI?")}
<p class="small" style="margin:.5mm 0">Prima di <i>fare</i> coniugato: <i><b>La</b> faccio controllare. <b>Glielo</b> faccio sapere.</i><br>Attaccati a <i>fare</i> all'infinito, all'imperativo (tu) e al gerundio: <i>Devo <b>farla</b> controllare. <b>Fattela</b> controllare! <b>Facendola</b> riparare…</i><br>Mai attaccati all'infinito che segue: <s>faccio ripararla</s>.</p></div>
<div>{_h("3. IL PASSATO E L'ACCORDO")}
<p class="small" style="margin:.5mm 0"><i>Ho fatto riparare la moto.</i> → <i>L'ho fatt<b>a</b> riparare.</i> (accordo con <i>lo, la, li, le</i>)<br><i>Júlia si è fatt<b>a</b> tagliare i capelli.</i> (con <i>farsi</i>: essere)<br><i>Me li sono fatti tagliare.</i><br>Anche: <i>lasciare</i> + infinito: <i>Lasciami parlare!</i></p></div></div>
{_dont([("Ho tagliato i capelli (dal parrucchiere).", "Mi sono fatta / fatto <b>tagliare</b> i capelli."), ("Faccio ripararla domani.", "<b>La faccio riparare</b> domani."), ("Ho fatto la moto controllare.", "Ho fatto <b>controllare la moto</b> (l'infinito subito dopo <i>fare</i>).")])}""",
    24, """<p>L'errore tipico è <i>ho tagliato i capelli / ho lavato la macchina</i> per dire che l'ha fatto qualcun altro (il portoghese <i>cortei o cabelo</i>). Insistere su <i>farsi</i> + essere al passato e sull'ordine fisso <i>fare + infinito + oggetto</i>. L'agente si introduce con <i>a</i> o <i>da</i>: <i>da</i> evita ambiguità quando c'è già un complemento con <i>a</i>.</p>""")


def connettivi_b1(b):
    """B1 Progresso 31: connettivi per argomentare: tuttavia, eppure, dunque, piuttosto (che/di)."""
    tb = [("<b>contrasto</b>", "però, ma · <b>tuttavia</b> (più formale) · invece", "<i>Il bar è pieno; <b>tuttavia</b> Giulia non si lamenta.</i>"),
          ("<b>contrasto inaspettato</b>", "<b>eppure</b> (= e nonostante questo)", "<i>Abito qui da tre anni, <b>eppure</b> mi perdo ancora.</i>"),
          ("<b>conseguenza</b>", "quindi, perciò · <b>dunque</b>", "<i>Non trova una stanza, <b>dunque</b> fa il pendolare.</i>"),
          ("<b>alternativa, preferenza</b>", "<b>piuttosto che / piuttosto di</b> + infinito, anziché", "<i><b>Piuttosto che</b> vietare, costruiamo case.</i>"),
          ("<b>aggiunta</b>", "inoltre, per di più, e poi", "<i><b>Inoltre</b> i prezzi salgono.</i>"),
          ("<b>conclusione</b>", "insomma, in conclusione, alla fine", "<i><b>Insomma</b>, turisti sì, ma non troppi.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i connettivi per argomentare", "")}
<div class="box" style="margin-top:0"><h4>CHE COSA SONO?</h4>In un dibattito non basta dire <i>secondo me</i>: bisogna <b>collegare</b> gli argomenti. I <b>connettivi</b> mostrano se un'idea si oppone a un'altra (<i>tuttavia, eppure</i>), ne è la conseguenza (<i>dunque</i>) o propone un'alternativa (<i>piuttosto che</i>). A livello B1 sostituiscono il solito <i>ma… quindi… ma…</i> e rendono il discorso più maturo.</div>
{_h("1. I CONNETTIVI PRINCIPALI")}
{_tbl(["funzione", "connettivi", "esempio"], tb, "7.9pt", ["34mm", "52mm", None])}
<div class="two"><div>{_h("2. DOVE SI METTONO?")}
<p class="small" style="margin:.5mm 0"><b>Tuttavia</b>: all'inizio della frase, dopo il punto o il punto e virgola, oppure dopo il verbo tra virgole: <i>Il centro, tuttavia, è bellissimo.</i><br><b>Eppure</b>: sempre all'inizio della frase che contrasta.<br><b>Dunque</b>: tra le due frasi; all'inizio di un discorso vuol dire anche «allora»: <i>Dunque, dove eravamo?</i></p></div>
<div>{_h("3. I TRE USI DI PIUTTOSTO")}
<p class="small" style="margin:.5mm 0"><b>piuttosto</b> + aggettivo = abbastanza: <i>È <b>piuttosto</b> caro.</i><br><b>piuttosto che / di</b> + infinito = invece di: <i><b>Piuttosto che</b> lamentarti, proponi qualcosa!</i><br><b>piuttosto</b> (da solo) = cambio di argomento: <i><b>Piuttosto</b>, è vero che parti?</i><br>Nel confronto: <i>Preferisco il treno <b>piuttosto che</b> la macchina.</i></p></div></div>
{_dont([("Mi piace Bologna, eppure mi piace Firenze.", "Mi piace Bologna e <b>anche</b> Firenze. (<i>eppure</i> = contrasto)"), ("È caro. Intanto lo compro.", "È caro. <b>Tuttavia</b> lo compro. (<i>intanto</i> = nel frattempo)"), ("Preferisco il mare piuttosto la montagna.", "Preferisco il mare <b>piuttosto che</b> la montagna.")])}""",
    24, """<p>Il brasiliano usa <i>entretanto</i> per «però» e lo traduce con <i>intanto</i>, che in italiano vuol dire «nel frattempo». <i>Eppure</i> suona come «e anche»: chiarire che esprime sempre un contrasto sorprendente. Far notare le doppie (<i>e<b>pp</b>ure, piu<b>tt</b>osto, tu<b>tt</b>avia</i>) e il registro: <i>tuttavia</i> e <i>dunque</i> sono più formali di <i>però</i> e <i>quindi</i>, ma si usano anche parlando.</p>""")


def congiunzioni_congiuntivo_b1(b):
    """B1 Progresso 32: affinché/perché, prima che, senza che, purché, a meno che (non), in modo che + congiuntivo; stesso soggetto → infinito."""
    tb = [("<b>affinché / perché</b>", "lo scopo", "<i>Chiamo domani <b>affinché</b> ci <b>diano</b> un appuntamento.</i>"),
          ("<b>in modo che</b>", "lo scopo, il risultato", "<i>Organizziamo il cantiere <b>in modo che</b> nessuno <b>senta</b> niente.</i>"),
          ("<b>prima che</b>", "il tempo (prima)", "<i>Lavoriamo la mattina, <b>prima che</b> il ristorante <b>apra</b>.</i>"),
          ("<b>senza che</b>", "la mancanza", "<i>Non cambiate niente <b>senza che</b> io lo <b>sappia</b>.</i>"),
          ("<b>purché / a patto che</b>", "la condizione (= solo se)", "<i>Ce la facciamo, <b>purché</b> il Comune <b>risponda</b> entro novembre.</i>"),
          ("<b>a meno che (non)</b>", "l'eccezione (= tranne se)", "<i>Si può fare, <b>a meno che</b> la Soprintendenza non <b>dica</b> di no.</i>")]
    inf = [("<b>affinché / perché</b>", "<b>per</b> + infinito", "<i>Ti chiamo <b>per</b> dirti una cosa.</i>"),
           ("<b>prima che</b>", "<b>prima di</b> + infinito", "<i><b>Prima di</b> partire, Giulia ha lasciato le chiavi.</i>"),
           ("<b>senza che</b>", "<b>senza</b> + infinito", "<i>È partita <b>senza</b> salutare.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: affinché, prima che, senza che, purché, a meno che", "")}
<div class="box" style="margin-top:0"><h4>CHE COSA SONO?</h4>Quando organizziamo un progetto parliamo di <b>scopi</b> (<i>affinché</i>), di <b>tempi</b> (<i>prima che</i>) e di <b>condizioni</b> (<i>purché, a meno che</i>). Queste congiunzioni vogliono <b>sempre il congiuntivo</b>, perché presentano un fatto non ancora reale: una cosa che vogliamo, che aspettiamo o che forse non succede.</div>
{_h("1. LE CONGIUNZIONI + CONGIUNTIVO")}
{_tbl(["congiunzione", "che cosa esprime", "esempio"], tb, "7.9pt", ["34mm", "34mm", None])}
{_h("2. STESSO SOGGETTO? ALLORA INFINITO")}
{_tbl(["soggetti diversi", "stesso soggetto", "esempio"], inf, "7.9pt", ["34mm", "34mm", None])}
<div class="two"><div>{_h("3. IL «NON» DI A MENO CHE")}
<p class="small" style="margin:.5mm 0">Dopo <i>a meno che</i> si mette spesso <b>non</b>, ma la frase <b>non è negativa</b>: <i>Usciamo, a meno che non <b>piova</b></i> = usciamo, tranne se piove. Anche <i>prima che</i> può avere questo <i>non</i>: <i>prima che (non) sia tardi</i>.</p></div>
<div>{_h("4. NEL PASSATO")}
<p class="small" style="margin:.5mm 0">Se il verbo principale è al passato, si usa il <b>congiuntivo imperfetto</b>: <i>Ho chiamato <b>affinché</b> ci <b>dessero</b> un appuntamento. Siamo usciti <b>prima che</b> <b>piovesse</b>.</i></p></div></div>
{_dont([("Ti chiamo affinché tu sai tutto.", "Ti chiamo affinché tu <b>sappia</b> tutto."), ("Prima che cominciare, parliamo.", "<b>Prima di</b> cominciare, parliamo."), ("Non vengo purché sono stanco.", "Non vengo <b>perché</b> sono stanco. (<i>purché</i> = solo se)")])}""",
    28, """<p>Il portoghese ha le stesse strutture (<i>para que, antes que, sem que, desde que, a menos que</i> + subjuntivo): il modo non è il problema. Attenzione al falso amico <i>purché</i>, che sembra «porque» ma corrisponde a «desde que / contanto que», e all'infinito personale (<i>para eles fazerem</i>), che in italiano non esiste: <i>perché facciano</i>. Il <i>non</i> dopo <i>a meno che</i> non nega niente: farlo notare con un esempio concreto.</p>""")


def frasi_consecutive_b1(b):
    """B1 Progresso 33: così/talmente … che, tanto … che, un … tale che, così … da / al punto da + infinito."""
    tb = [("<b>così</b> + aggettivo / avverbio + <b>che</b>", "<i>Ho le gambe <b>così</b> stanche <b>che</b> non riesco a scendere le scale.</i>"),
          ("<b>talmente</b> + aggettivo / avverbio + <b>che</b>", "<i>Andavo <b>talmente</b> bene <b>che</b> pensavo già alla foto.</i>"),
          ("<b>tanto / tanta / tanti / tante</b> + nome + <b>che</b>", "<i>Ho <b>tanta</b> fame <b>che</b> ne mangerei tre.</i>"),
          ("verbo + <b>tanto che</b>", "<i>Abbiamo gridato <b>tanto che</b> oggi non ho più voce.</i>"),
          ("<b>un / una</b> + nome + <b>tale che</b>", "<i>Tirava <b>un vento tale che</b> sembrava di correre in salita.</i>"),
          ("<b>così … da</b> / <b>al punto da</b> + infinito", "<i>Ero stanco <b>al punto da</b> non ricordare il mio nome.</i>")]
    md = [("fatto reale", "indicativo", "<i>Faceva così caldo che <b>facevo</b> ancora il bagno.</i>"),
          ("conseguenza ipotetica", "condizionale", "<i>Ho così tanta fame che ne <b>mangerei</b> tre.</i>"),
          ("stesso soggetto", "<b>da</b> + infinito", "<i>Era così emozionata <b>da</b> sbagliare strada.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: così… che, tanto… che, tale… che", "")}
<div class="box" style="margin-top:0"><h4>CHE COSA SONO?</h4>Le frasi <b>consecutive</b> dicono la <b>conseguenza</b> di qualcosa di molto intenso: <i>Ero <b>così</b> stanco <b>che</b> non riuscivo a parlare.</i> La prima parte dice quanto (<i>così, talmente, tanto, tale</i>), la seconda, dopo <b>che</b>, il risultato. Servono per raccontare un'esperienza con forza ed emozione.</div>
{_h("1. LE STRUTTURE")}
{_tbl(["struttura", "esempio"], tb, "7.9pt", ["62mm", None])}
{_h("2. CHE MODO DOPO CHE?")}
{_tbl(["situazione", "modo", "esempio"], md, "7.9pt", ["34mm", "28mm", None])}
<div class="two"><div>{_h("3. COSÌ O TANTO?")}
<p class="small" style="margin:.5mm 0"><b>Così</b> e <b>talmente</b> non cambiano mai: <i>così stanca, così stanchi</i>. <b>Tanto</b> davanti a un nome si accorda: <i>tant<b>a</b> fame, tant<b>e</b> persone</i>. Nel parlato si dice anche <i>così tanto</i>: <i>Ho così tanta fame…</i></p></div>
<div>{_h("4. ATTENZIONE: SCOPO O CONSEGUENZA?")}
<p class="small" style="margin:.5mm 0">Consecutiva (risultato reale) → indicativo: <i>Ha parlato piano, <b>così che</b> nessuno ha capito.</i> Finale (scopo, unità 32) → congiuntivo: <i>Parla piano <b>in modo che</b> tutti capiscano.</i></p></div></div>
{_dont([("Di tanto stanco che ero, non parlavo.", "Ero <b>così</b> stanco <b>che</b> non parlavo."), ("Ho tanto fame che…", "Ho <b>tanta</b> fame che…"), ("Ero così stanco che non riuscissi a parlare.", "…che non <b>riuscivo</b> a parlare.")])}""",
    28, """<p>Il portoghese ha <i>tão… que, tanto… que, tal… que</i>: la struttura è simile. Il calco più frequente è <i>de tão cansado que estava</i>, che in italiano non esiste: <i>ero così stanco che…</i>. Controllare l'accordo di <i>tanto</i> con il nome e l'indicativo dopo <i>che</i>. Per far parlare lo studente: chiedere di esagerare (<i>Faceva così freddo che…</i>).</p>""")


def passivo_andare_modali(b):
    """B1 Progresso 34: andare + participio (= deve essere); si passivante con potere/dovere + infinito."""
    va = [("singolare maschile", "<i>Il portone <b>va restaurato</b>.</i>", "= deve essere restaurato"),
          ("singolare femminile", "<i>La terrazza <b>va tenuta</b> bassa.</i>", "= deve essere tenuta"),
          ("plurale maschile", "<i>Gli affreschi <b>vanno protetti</b>.</i>", "= devono essere protetti"),
          ("plurale femminile", "<i>Le finestre <b>vanno fatte</b> in legno.</i>", "= devono essere fatte"),
          ("negativo", "<i>Il soffitto <b>non va toccato</b>.</i>", "= non deve essere toccato")]
    sm = [("una cosa", "<i>L'alluminio non <b>si può</b> usare.</i>", "<i>Il colore <b>si deve</b> scegliere dall'elenco.</i>"),
          ("più cose", "<i>I bagni <b>si possono</b> fare.</i>", "<i>Le insegne non <b>si devono</b> mettere.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: va fatto · si può fare", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per dare <b>regole e istruzioni</b> l'italiano usa due strutture molto comuni. <b>Andare + participio passato</b> vuol dire <b>deve essere</b> + participio: <i>Il portone <b>va restaurato</b></i> = deve essere restaurato. Il <b>si passivante</b> con <b>potere</b> e <b>dovere</b> dice che cosa è permesso o obbligatorio: <i>Qui <b>si possono</b> fare i bagni.</i> In tutte e due la cosa è il <b>soggetto</b>: il verbo concorda con lei.</div>
{_h("1. ANDARE + PARTICIPIO")}
{_tbl(["soggetto", "esempio", "significato"], va, "7.9pt", ["34mm", None, "48mm"])}
{_h("2. SI + POTERE / DOVERE + INFINITO")}
{_tbl(["soggetto", "si può / si possono", "si deve / si devono"], sm, "7.9pt", ["22mm", None, None])}
<div class="two"><div>{_h("3. QUANDO SI USA ANDARE?")}
<p class="small" style="margin:.5mm 0">Solo nei <b>tempi semplici</b>: <i>va fatto, andava fatto, andrà fatto, andrebbe fatto</i>. Mai nei tempi composti (<s>è andato fatto</s>). È tipico di istruzioni, regolamenti, ricette: <i>La pasta va scolata al dente.</i></p></div>
<div>{_h("4. ALTRE FORME DELLA REGOLA")}
<p class="small" style="margin:.5mm 0"><i>Bisogna restaurare il portone · Il portone deve essere restaurato · Il portone va restaurato · Si deve restaurare il portone</i>: stesso significato. Per vietare: <i>È vietato fumare · Non si può fumare · Vietato fumare</i> (cartelli).</p></div></div>
{_dont([("Il portone va a essere restaurato.", "Il portone <b>va restaurato</b>. (= deve essere)"), ("Le finestre va fatto in legno.", "Le finestre <b>vanno fatte</b> in legno."), ("Si può usare i mattoni.", "Si <b>possono</b> usare i mattoni.")])}""",
    28, """<p>Per il brasiliano <i>va fatto</i> suona come «vai ser feito» (futuro): chiarire subito che è un obbligo, «deve ser feito». Far trasformare frasi con <i>bisogna</i> in frasi con <i>va / vanno</i>, controllando l'accordo del participio. Con il si + modale il brasiliano lascia il verbo al singolare (nel parlato si dice «pode usar os tijolos»): ricordare che il soggetto è la cosa.</p>""")


def narrazione_passato_remoto(b):
    """B1 Progresso 35: il sistema del racconto (passato remoto, imperfetto, trapassato prossimo/remoto); trapassato remoto da riconoscere."""
    sy = [("<b>passato remoto</b>", "le azioni principali, una dopo l'altra", "<i>Mio padre <b>nacque</b> nel 1924 e <b>venne</b> a Bologna.</i>"),
          ("<b>imperfetto</b>", "lo sfondo, le descrizioni, le abitudini", "<i>Mia madre <b>lavorava</b> nel forno. Non <b>c'erano</b> soldi.</i>"),
          ("<b>trapassato prossimo</b>", "un fatto ancora prima", "<i>Si <b>erano conosciuti</b> due anni prima.</i>"),
          ("<b>trapassato remoto</b>", "un fatto subito prima, dopo <i>appena, dopo che, quando</i> + passato remoto", "<i>Appena <b>fu arrivato</b>, cercò lavoro.</i>")]
    tr = [("avere", "ebbi, avesti, <b>ebbe</b>, avemmo, aveste, ebbero + participio", "<i>Quando <b>ebbe messo</b> da parte i soldi, aprì la bottega.</i>"),
          ("essere", "fui, fosti, <b>fu</b>, fummo, foste, furono + participio", "<i>Dopo che <b>furono partiti</b>, la casa restò vuota.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: raccontare il passato lontano", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Nei racconti di fatti <b>lontani</b> (storie di famiglia, fiabe, biografie, libri) l'italiano usa il <b>passato remoto</b> per le azioni e l'<b>imperfetto</b> per lo sfondo. Il <b>trapassato remoto</b> si trova quasi solo nei testi scritti, dopo <i>appena, dopo che, quando</i>: a livello B1 basta <b>riconoscerlo</b>. Le forme del passato remoto sono nel riferimento dell'unità 26.</div>
{_h("1. I TEMPI DEL RACCONTO")}
{_tbl(["tempo", "uso", "esempio"], sy, "7.9pt", ["32mm", "52mm", None])}
{_h("2. IL TRAPASSATO REMOTO: PASSATO REMOTO DI AVERE / ESSERE + PARTICIPIO")}
{_tbl(["ausiliare", "forme", "esempio"], tr, "7.9pt", ["18mm", "74mm", None])}
<div class="two"><div>{_h("3. GLI IRREGOLARI DEI RACCONTI")}
<p class="small" style="margin:.5mm 0"><i>nascere → <b>nacque</b> · venire → <b>venne</b> · essere → <b>fu</b> · avere → <b>ebbe</b> · fare → <b>fece</b> · dire → <b>disse</b> · mettere → <b>mise</b> · rompere → <b>ruppe</b> · conoscere → <b>conobbe</b> · vivere → <b>visse</b> · morire → <b>morì</b></i></p></div>
<div>{_h("4. PASSATO REMOTO O PROSSIMO?")}
<p class="small" style="margin:.5mm 0">Fatto lontano, chiuso, raccontato → <b>remoto</b>: <i>Mio nonno partì nel 1950.</i> Fatto recente o legato al presente → <b>prossimo</b>: <i>Ieri sono andata al mercato.</i> Nel parlato al Nord si usa quasi sempre il prossimo; in Toscana e al Sud il remoto è più vivo.</p></div></div>
{_dont([("Mio padre nascé nel 1924.", "Mio padre <b>nacque</b> nel 1924."), ("Appena ebbe arrivato, cercò lavoro.", "Appena <b>fu</b> arrivato, cercò lavoro."), ("Stamattina andai al bar.", "Stamattina <b>sono andata</b> al bar.")])}""",
    28, """<p>Il portoghese ha un solo tempo (<i>nasceu, foi, chegou</i>) dove l'italiano ne ha due. Il trapassato remoto somiglia al <i>mais-que-perfeito</i> dei libri (<i>chegara, fizera</i>): lo studente lo conosce passivamente, basta riconoscerlo. Far notare che l'insegnante può accettare il passato prossimo nel parlato, ma nei racconti scritti e nelle storie di famiglia il remoto suona naturale e «letterario».</p>""")


def participio_assoluto(b):
    """B1 Progresso 36: il participio passato assoluto (Finita la festa, …): forma, accordo, significato, alternative."""
    ac = [("verbo con <b>avere</b> (transitivo)", "con l'<b>oggetto</b>", "<i><b>Lavati</b> i bicchieri, puliamo i tavoli. · <b>Letta</b> la lettera, ha pianto.</i>"),
          ("verbo con <b>essere</b>", "con il <b>soggetto</b>", "<i><b>Partiti</b> gli ospiti, Giulia ha chiuso. · <b>Arrivata</b> a casa, Júlia ha dormito.</i>"),
          ("con <b>questo / ciò</b>", "maschile singolare", "<i><b>Fatto</b> questo, colazione per tutti! · <b>Detto</b> ciò, andiamo.</i>")]
    eq = [("participio assoluto", "<i><b>Finita</b> la festa, abbiamo pulito.</i>", "più compatto, scritto e parlato"),
          ("dopo che + indicativo", "<i><b>Dopo che</b> la festa è finita, abbiamo pulito.</i>", "il più comune nel parlato"),
          ("dopo + infinito passato", "<i><b>Dopo aver</b> pulito, abbiamo fatto colazione.</i>", "stesso soggetto"),
          ("una volta + participio", "<i><b>Una volta finita</b> la festa…</i>", "sottolinea «solo dopo»")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il participio passato assoluto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il <b>participio passato</b> da solo, all'inizio della frase, può sostituire <i>dopo che…</i>: <i><b>Finita</b> la festa, abbiamo pulito</i> = dopo che la festa è finita. È una frase <b>senza verbo coniugato</b>, breve ed elegante, perfetta per <b>raccontare in ordine</b> (eventi, cronaca, ricette, istruzioni). Si usa molto nello scritto, ma anche nel parlato con espressioni fisse: <i>fatto questo, detto ciò</i>.</div>
{_h("1. L'ACCORDO DEL PARTICIPIO")}
{_tbl(["tipo di verbo", "si accorda", "esempi"], ac, "7.9pt", ["40mm", "30mm", None])}
{_h("2. STESSO SIGNIFICATO, ALTRE FORME")}
{_tbl(["struttura", "esempio", "quando"], eq, "7.9pt", ["38mm", None, "44mm"])}
<div class="two"><div>{_h("3. TEMPO E CAUSA")}
<p class="small" style="margin:.5mm 0">Di solito indica il <b>tempo</b> (= dopo che). A volte anche la <b>causa</b> (= siccome): <i><b>Chiusi</b> i negozi, non abbiamo comprato niente.</i> Il nome viene di solito <b>dopo</b> il participio: <i>Partiti gli ospiti</i> (non <i>gli ospiti partiti</i>).</p></div>
<div>{_h("4. CON I PRONOMI (SCRITTO)")}
<p class="small" style="margin:.5mm 0">Nei testi scritti il pronome si attacca al participio: <i><b>Salutatili</b>, è uscito.</i> (= dopo averli salutati) · <i><b>Laureatosi</b> a Bologna, partì per Milano.</i> Basta riconoscerlo: nel parlato si preferisce <i>dopo averli salutati</i>.</p></div></div>
{_dont([("Finito la festa, abbiamo pulito.", "<b>Finita</b> la festa, abbiamo pulito."), ("Dopo finita la cena, siamo usciti.", "<b>Finita</b> la cena, siamo usciti."), ("Lavato i bicchieri, puliamo.", "<b>Lavati</b> i bicchieri, puliamo.")])}""",
    28, """<p>Il portoghese ha la stessa struttura (<i>terminada a festa, feito isso</i>): lo studente la capisce subito. Il calco <i>depois de terminada a festa</i> produce <i>dopo finita</i>: in italiano il participio basta da solo. Controllare l'accordo (soprattutto il plurale <i>-i / -e</i>) e far trasformare frasi con <i>dopo che</i> in frasi con il participio, e viceversa.</p>""")


def richieste_indirette(b):
    """B1 Progresso 37: riferire richieste, ordini e consigli (verbo + di + infinito) e domande (chiedere se / perché…)."""
    rq = [("«<b>Leggi</b> il parere!»", "Gli ho detto <b>di leggere</b> il parere.", "ordine, istruzione"),
          ("«<b>Non pensare</b> al costo!»", "Gli ho consigliato <b>di non pensare</b> al costo.", "consiglio negativo"),
          ("«<b>Mandatemi</b> le foto!»", "Ci ha chiesto <b>di mandarle</b> le foto.", "richiesta (pronome cambiato)"),
          ("«Trova una soluzione, <b>ti prego</b>!»", "Mi ha pregato <b>di trovare</b> una soluzione.", "richiesta insistente"),
          ("«<b>Si può</b> fare la terrazza?»", "Mi ha chiesto <b>se</b> si poteva fare la terrazza.", "domanda sì / no"),
          ("«<b>Perché</b> disturba?»", "Mi ha chiesto <b>perché</b> disturbava.", "domanda aperta")]
    vb = [("<b>a</b> qualcuno → <b>gli / le</b>", "dire, chiedere, consigliare, proporre, ricordare, raccomandare, permettere, vietare <b>di</b>", "<i><b>Gli</b> ho consigliato di aspettare.</i>"),
          ("qualcuno → <b>lo / la</b>", "pregare, invitare, convincere <b>a / di</b>", "<i><b>L</b>'ho pregato di venire. · <b>L</b>'ho convinta a restare.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: mi ha chiesto di… · mi ha chiesto se…", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Quando <b>riferiamo</b> a qualcuno che cosa ci hanno chiesto, ordinato o consigliato, l'imperativo diventa <b>di + infinito</b>: <i>«Leggi!»</i> → <i>Mi ha detto <b>di leggere</b>.</i> Le domande diventano <b>chiedere se</b> (sì / no) o <b>chiedere perché, dove, quando…</b> In italiano <i>chiedere</i> vuol dire sia «pedir» sia «perguntar»: decide quello che viene dopo.</div>
{_h("1. DALLE PAROLE AL RACCONTO")}
{_tbl(["frase diretta", "frase riferita", "tipo"], rq, "7.9pt", ["46mm", None, "36mm"])}
{_h("2. I VERBI E I PRONOMI")}
{_tbl(["costruzione", "verbi", "esempio"], vb, "7.9pt", ["34mm", "72mm", None])}
<div class="two"><div>{_h("3. NEL PASSATO")}
<p class="small" style="margin:.5mm 0">Se il verbo che introduce è al passato, nella domanda riferita il presente diventa <b>imperfetto</b>: <i>«Si può?» → Mi ha chiesto se si <b>poteva</b>.</i> Nello stile formale si usa anche il congiuntivo: <i>se si <b>potesse</b></i>. Cambiano anche i pronomi e le parole di tempo: <i>mi → gli, oggi → quel giorno</i>.</p></div>
<div>{_h("4. CHIEDERE O DOMANDARE?")}
<p class="small" style="margin:.5mm 0"><b>chiedere qualcosa</b> = pedir: <i>chiedere un favore</i> · <b>chiedere di</b> + infinito = pedir para · <b>chiedere / domandare se</b> = perguntar se. Mai <s>chiedere per</s> + infinito.</p></div></div>
{_dont([("Mi ha chiesto per mandare le foto.", "Mi ha chiesto <b>di</b> mandare le foto."), ("Gli ho detto che legge il parere.", "Gli ho detto <b>di leggere</b> il parere."), ("Gli ho pregato di venire.", "<b>L</b>'ho pregato di venire.")])}""",
    28, """<p>Il brasiliano traduce <i>pedir para / dizer para</i> + infinito con <i>chiedere per / dire per</i>: è l'errore più frequente. Far notare che <i>chiedere</i> copre «pedir» e «perguntar» e che la scelta tra <i>di</i> e <i>se</i> chiarisce il senso. Lavorare sui pronomi (<i>gli ho detto</i> ma <i>l'ho pregato</i>) e sull'intonazione: la domanda riferita non sale alla fine.</p>""")


def verbi_ci_ne_b1(b):
    """B1 Progresso 38: verbi con ci / ne / la fissi (valerne la pena, tenerci, entrarci, sentirsela, smetterla)."""
    vb = [("<b>valerne la pena</b>", "valer a pena", "<i><b>Ne vale</b> la pena.</i>", "<i><b>Ne è valsa</b> la pena.</i>"),
          ("<b>tenerci</b> (a)", "fazer questão, ser importante", "<i><b>Ci tengo</b> a vederla.</i>", "<i><b>Ci ho tenuto</b> a dirlo.</i>"),
          ("<b>entrarci</b>", "ter a ver", "<i>Che <b>c'entra</b>? · Io non <b>c'entro</b>.</i>", "<i>Non <b>c'entrava</b> niente.</i>"),
          ("<b>sentirsela</b> (di)", "ter coragem, estar disposto", "<i>Non <b>me la sento</b> di partire.</i>", "<i>Non <b>me la sono sentita</b>.</i>"),
          ("<b>smetterla</b> (di)", "parar (di fare qualcosa di fastidioso)", "<i><b>Smettila!</b> · <b>Smettetela</b> di litigare!</i>", "<i>L'<b>ha smessa</b> finalmente.</i>")]
    cj = [("io", "ci tengo", "me la sento"), ("tu", "ci tieni", "te la senti"), ("lui / lei / Lei", "ci tiene", "se la sente"),
          ("noi", "ci teniamo", "ce la sentiamo"), ("voi", "ci tenete", "ve la sentite"), ("loro", "ci tengono", "se la sentono")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: valerne la pena, tenerci, entrarci", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Come <i>farcela</i> e <i>andarsene</i> (unità 4), alcuni verbi molto frequenti hanno un pronome «fisso» (<b>ci, ne, la</b>) che cambia il significato: <i>tenere</i> (segurar) → <i>tener<b>ci</b></i> (fazer questão), <i>entrare</i> → <i>entrar<b>ci</b></i> (ter a ver). Il pronome non si traduce: è parte del verbo e si impara in blocco.</div>
{_h("1. I VERBI DELL'UNITÀ")}
{_tbl(["verbo", "significato", "presente", "passato"], vb, "7.9pt", ["30mm", "40mm", None, "38mm"])}
<div class="two"><div>{_h("2. IL PRESENTE")}
{_tbl(["", "tenerci", "sentirsela"], cj, "7.9pt", ["22mm", None, None])}</div>
<div>{_h("3. COSTRUZIONI E PASSATO")}
<p class="small" style="margin:.5mm 0"><b>vale la pena</b> + infinito: <i>Vale la pena partire.</i> Se la cosa è già detta → <b>ne</b>: <i>Il viaggio? Ne vale la pena.</i><br><b>tenerci a</b> + nome / infinito, <b>ci tengo che</b> + congiuntivo: <i>Ci tengo che tu venga.</i><br>Al passato: <i>valere</i> e <i>sentirsela</i> → <b>essere</b> (<i>ne è vals<b>a</b>, me la sono sentit<b>a</b></i>); <i>tenerci, smetterla</i> → <b>avere</b> (<i>l'ha smess<b>a</b></i>: accordo con <i>la</i>).</p></div></div>
{_dont([("Il volo è caro, ma vale la pena.", "Il volo è caro, ma <b>ne</b> vale la pena."), ("Ne ha valso la pena.", "Ne <b>è valsa</b> la pena."), ("Faccio questione di venire.", "<b>Ci tengo</b> a venire."), ("Non ho coraggio di dirlo.", "Non <b>me la sento</b> di dirlo.")])}""",
    28, """<p>Il portoghese ha espressioni corrispondenti (<i>vale a pena, faço questão, o que tem a ver?, não tenho coragem</i>) ma senza pronome fisso: lo studente dice <i>vale la pena</i> anche quando serve <i>ne</i>, e traduce <i>faço questão</i> alla lettera. Insegnare le frasi come blocchi: <i>ne vale la pena, ci tengo, che c'entra?, non me la sento, smettila!</i> L'accordo al passato (<i>ne è valsa, l'ha smessa</i>) va solo riconosciuto.</p>""")


def tempi_racconto_b1(b):
    """B1 Progresso 39: riepilogo dei tempi del B1 (racconto, bilancio, ipotesi, progetti)."""
    tm = [("passato prossimo", "sono arrivata · ho consegnato", "i fatti conclusi, uno dopo l'altro"),
          ("imperfetto", "pioveva · non conoscevo nessuno", "la scena, lo stato d'animo, le abitudini"),
          ("trapassato prossimo", "avevo ordinato · ero già uscita", "un fatto prima di un altro fatto passato"),
          ("passato remoto", "mio padre nacque nel 1924", "storie lontane, libri, racconti di famiglia"),
          ("condizionale passato", "avrei detto di no · avrei voluto", "quello che non è successo; il futuro nel passato"),
          ("futuro (anteriore)", "avrò il contratto · quando avrò finito", "progetti; un fatto prima di un altro futuro"),
          ("congiuntivo (pres. / imperf.)", "spero che tornino · vorrei che fosse finita", "speranze, desideri, opinioni")]
    ip = [("realtà", "se + presente", "presente / futuro", "<i>Se parti, ti accompagno.</i>"),
          ("possibilità", "se + cong. imperfetto", "condizionale presente", "<i>Se potessi, resterei.</i>"),
          ("irrealtà (passato)", "se + cong. trapassato", "condizionale passato", "<i>Se non fossi venuta, non avrei conosciuto…</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: tutti i tempi del racconto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per raccontare un periodo della vita usiamo insieme molti tempi: i <b>fatti</b>, la <b>scena</b>, quello che era successo <b>prima</b>, quello che <b>non</b> è successo e i <b>progetti</b>. È il riepilogo dei tempi che hai studiato nel B1.</div>
{_h("1. I TEMPI DEL B1")}
{_tbl(["tempo", "esempio", "quando si usa"], tm, "7.9pt", ["40mm", "58mm", None])}
{_h("2. IL PERIODO IPOTETICO")}
{_tbl(["tipo", "frase con se", "frase principale", "esempio"], ip, "7.9pt", ["28mm", "34mm", "34mm", None])}
<div class="two"><div>{_h("3. DA, FA, PER")}
<p class="small" style="margin:.5mm 0"><b>da</b> + presente = dura ancora: <i>Abito qui <b>da</b> tre anni.</i><br><b>fa</b> = quanto tempo indietro: <i>Sono arrivata tre anni <b>fa</b>.</i><br><b>per</b> + passato prossimo = durata finita: <i>Ho lavorato a Milano <b>per</b> due anni.</i></p></div>
<div>{_h("4. I CONNETTIVI DEL RACCONTO")}
<p class="small" style="margin:.5mm 0">all'inizio · il primo giorno · poi · a un certo punto · mentre · intanto · allora · però · alla fine · da allora · oggi · l'anno prossimo</p></div></div>
{_dont([("Ho abitato qui da tre anni.", "<b>Abito</b> qui da tre anni."), ("Se avrei saputo…", "Se <b>avessi saputo</b>…"), ("Quel giorno ha piovuto e non ho conosciuto nessuno.", "Quel giorno <b>pioveva</b> e non <b>conoscevo</b> nessuno.")])}""",
    28, """<p>Pagina di riepilogo prima del Ripasso 4: non spiegare tutto di nuovo, ma far trovare allo studente un esempio suo per ogni tempo. I punti deboli del brasiliano sono la scelta passato prossimo / imperfetto, il trapassato (in portoghese spesso basta il perfeito), <i>se</i> + condizionale e <i>da</i> con il passato.</p>""")


def ausiliare_b2(b):
    """B2 Indipendenza 01: la scelta dell'ausiliare (verbi con essere e avere; correre/volare; verbi modali; verbi meteorologici)."""
    dv = [("cominciare / iniziare", "<i>Il cantiere <b>è</b> cominciato.</i>", "<i>Gli operai <b>hanno</b> cominciato i lavori.</i>"),
          ("finire", "<i>L'inverno <b>è</b> finito.</i>", "<i>Ho finito il disegno.</i>"),
          ("passare", "<i>È passato un anno.</i>", "<i>Ho passato l'inverno a Bologna.</i>"),
          ("cambiare", "<i>Il tempo <b>è</b> cambiato.</i>", "<i>Galli non <b>ha</b> cambiato idea.</i>"),
          ("aumentare / diminuire", "<i>I prezzi <b>sono</b> aumentati.</i>", "<i>Abbiamo aumentato il preventivo.</i>"),
          ("salire / scendere", "<i>Siamo saliti in terrazza.</i>", "<i>Ho salito le scale di corsa.</i>"),
          ("correre / volare", "<i>Sono corso in Comune.</i> (meta)", "<i>Non ho mai corso.</i> (attività)")]
    md = [("<b>dovere, potere, volere</b> + verbo con <i>essere</i>", "<i>Sono dovuto andare. · Non è potuta venire.</i>"),
          ("<b>dovere, potere, volere</b> + verbo con <i>avere</i>", "<i>Ho dovuto aspettare. · Non ha voluto firmare.</i>"),
          ("con il pronome riflessivo", "<i><b>Mi sono</b> dovuto alzare</i> = <i><b>Ho</b> dovuto alzar<b>mi</b></i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: essere o avere?", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Molti verbi italiani hanno <b>due ausiliari</b>: <b>essere</b> quando non c'è un oggetto e il soggetto «cambia» (<i>il prezzo è aumentato</i>), <b>avere</b> quando qualcuno fa l'azione su un oggetto (<i>lo studio ha aumentato il preventivo</i>). Con <i>essere</i> il participio concorda con il soggetto.</div>
{_h("1. I VERBI CON DUE AUSILIARI")}
{_tbl(["verbo", "essere (senza oggetto)", "avere (con oggetto)"], dv, "7.9pt", ["34mm", None, None])}
<div class="two"><div>{_h("2. I VERBI MODALI")}
{_tbl(["costruzione", "esempio"], md, "7.8pt", ["40mm", None])}</div>
<div>{_h("3. ALTRI CASI")}
<p class="small" style="margin:.5mm 0"><b>Tempo atmosferico:</b> <i>è piovuto</i> e <i>ha piovuto</i> sono corretti tutti e due.<br><b>Vivere:</b> <i>è vissuto</i> / <i>ha vissuto</i> a Bologna (tutti e due); <i>ha vissuto una vita felice</i> (oggetto).<br><b>Nella lingua parlata</b> con i modali si sente spesso <i>avere</i> (<i>ho dovuto andare</i>): si capisce, ma nello scritto è meglio <i>sono dovuto andare</i>.</p></div></div>
{_dont([("Il cantiere ha cominciato.", "Il cantiere <b>è</b> cominciato."), ("I prezzi hanno aumentato.", "I prezzi <b>sono</b> aumentati."), ("Mi ho dovuto alzare.", "Mi <b>sono</b> dovuto alzare.")])}""",
    28, """<p>Il brasiliano conosce già <i>essere / avere</i> dall'A2, ma usa sempre un ausiliare per verbo. La domanda da fare è: «C'è un oggetto? Chi fa l'azione?». Partire dagli esempi del dialogo (<i>i lavori sono cominciati / gli operai hanno cominciato</i>). La regola dei modali con <i>avere</i> nel parlato è un'informazione, non un errore da correggere sempre.</p>""")


def dislocazione_scissa(b):
    """B2 Indipendenza 02: dislocazione a sinistra / a destra (lo, la, li, le, ne, ci) e frase scissa (è… che, è stato… a)."""
    ds = [("oggetto diretto", "<i>Compro io il pane.</i>", "<i>Il pane <b>lo</b> compro io.</i>"),
          ("oggetto al passato", "<i>Lui ha fatto la tabella.</i>", "<i>La tabella <b>l'</b>ha fatt<b>a</b> lui.</i>"),
          ("quantità (ne)", "<i>Ho preso due bottiglie.</i>", "<i>Di bottiglie <b>ne</b> ho prese due.</i>"),
          ("luogo (ci)", "<i>Vado io al forno.</i>", "<i>Al forno <b>ci</b> vado io.</i>"),
          ("oggetto indiretto", "<i>Ho insegnato il feijão a Tommaso.</i>", "<i>A Tommaso <b>gli</b> ho insegnato il feijão.</i> (parlato)")]
    sc = [("presente", "<b>È</b> Tommaso <b>che</b> cucina.", "<i>È lui che sa cucinare.</i>"),
          ("passato", "<b>È stato</b> Bruno <b>a</b> proporre i turni.", "anche: <i>È stato Bruno che ha proposto</i> (meno elegante)"),
          ("domanda", "<b>Chi è che</b> paga? · <b>Cos'è che</b> non va?", "molto frequente nel parlato"),
          ("altre parti", "<b>È per questo che</b> sono venuta. · <b>È</b> lì <b>che</b> abito.", "causa, luogo, tempo")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il pane lo compro io · è stato lui a…", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Nella lingua parlata l'italiano sposta le parole per <b>mettere in evidenza</b> qualcosa. Con la <b>dislocazione</b> l'argomento (<i>il pane</i>) va all'inizio e si riprende con un pronome; con la <b>frase scissa</b> si mette in evidenza <b>chi</b> fa l'azione (<i>è stato Bruno a…</i>).</div>
{_h("1. LA DISLOCAZIONE A SINISTRA")}
{_tbl(["che cosa sposto", "frase normale", "frase dislocata"], ds, "7.9pt", ["32mm", "52mm", None])}
<div class="two"><div>{_h("2. LA DISLOCAZIONE A DESTRA")}
<p class="small" style="margin:.5mm 0">Il pronome viene prima, la cosa dopo, come un chiarimento: <i><b>Lo</b> compri tu, <b>il pane</b>? · <b>Ne</b> vuoi ancora, <b>di</b> arrosto? · <b>L'</b>hai vista, <b>la tabella</b>?</i> È tipica del parlato informale.</p></div>
<div>{_h("3. LA FRASE SCISSA")}
{_tbl(["tipo", "esempio", "nota"], sc, "7.6pt", ["16mm", None, "28mm"])}</div></div>
{_dont([("Il pane compro io.", "Il pane <b>lo</b> compro io."), ("La tabella l'ha fatto lui.", "La tabella l'ha fatt<b>a</b> lui."), ("È stato Bruno di proporre.", "È stato Bruno <b>a</b> proporre.")])}""",
    28, """<p>Il portoghese brasiliano mette spesso l'argomento all'inizio (<i>o pão, eu compro</i>) ma senza riprenderlo: in italiano il pronome è obbligatorio, e lo studente lo dimentica. Insistere sull'accordo del participio dopo <i>lo / la / li / le / ne</i>. La frase scissa è vicina al portoghese (<i>foi ele que…</i>): basta insegnare <i>è stato… a</i> + infinito.</p>""")


def verbi_preposizione_b2(b):
    """B2 Indipendenza 03: verbi + preposizione con nomi (a, di, da, su, in), cambio di significato, sostituzione con ci / ne."""
    vp = [("<b>a</b>", "pensare a, rinunciare a, partecipare a, abituarsi a, tenere a, rispondere a", "<i>Ho rinunciato <b>alla</b> moto.</i>", "<b>ci</b>: <i>ci ho rinunciato</i>"),
          ("<b>di</b>", "occuparsi di, interessarsi di, fidarsi di, parlare di, trattarsi di, accorgersi di", "<i>Mi occupo <b>di</b> calcoli.</i>", "<b>ne</b>: <i>me ne occupo</i>"),
          ("<b>da</b>", "dipendere da, venire da, (s)fuggire da", "<i>Dipende <b>dai</b> soldi.</i>", "<b>ne</b>: <i>ne dipende</i>"),
          ("<b>su</b>", "contare su, insistere su, riflettere su", "<i>Conto <b>su</b> di te.</i>", "<b>ci</b>: <i>ci conto</i>"),
          ("<b>in</b>", "credere in, sperare in, specializzarsi in", "<i>Credo <b>in</b> questo lavoro.</i>", "<b>ci</b>: <i>ci credo</i>")]
    cs = [("pensare <b>a</b> qualcosa", "pensar em", "<i>Penso al colloquio.</i>"), ("pensare <b>di</b> + infinito", "pretender, achar que vou", "<i>Pensiamo di decidere venerdì.</i>"),
          ("credere <b>a</b> qualcuno / qualcosa", "acreditar no que diz", "<i>Non credo alle sue scuse.</i>"), ("credere <b>in</b> qualcuno / qualcosa", "ter fé, confiar", "<i>Credo in questo progetto.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: verbi con preposizione · ci e ne", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Molti verbi italiani vogliono una <b>preposizione fissa</b> davanti al nome: <i>occuparsi <b>di</b></i>, <i>contare <b>su</b></i>, <i>dipendere <b>da</b></i>. Spesso è diversa dal portoghese. Quando il complemento è già noto, si sostituisce con <b>ci</b> o <b>ne</b>.</div>
{_h("1. I VERBI PER PREPOSIZIONE")}
{_tbl(["prep.", "verbi", "esempio", "ci / ne"], vp, "7.8pt", ["12mm", "74mm", None, "30mm"])}
<div class="two"><div>{_h("2. CAMBIA LA PREPOSIZIONE, CAMBIA IL SENSO")}
{_tbl(["verbo", "in portoghese", "esempio"], cs, "7.6pt", ["32mm", "28mm", None])}</div>
<div>{_h("3. CI, NE E I PRONOMI TONICI")}
<p class="small" style="margin:.5mm 0"><b>ci</b> sostituisce cose e idee dopo <i>a, su, in</i>: <i>Al lavoro? Ci penso sempre.</i><br><b>ne</b> sostituisce cose dopo <i>di, da</i>: <i>Della tesi? Ne parliamo domani.</i><br>Con le <b>persone</b> si usano i pronomi tonici: <i>penso <b>a lei</b>, conto <b>su di te</b>, mi fido <b>di lui</b></i>.<br>Con <i>su, sotto, dopo, senza</i> + pronome: <i>su <b>di</b> me, senza <b>di</b> te</i>.</p></div></div>
{_dont([("Penso in te.", "Penso <b>a</b> te."), ("Dipende di te.", "Dipende <b>da</b> te."), ("Conto con te.", "Conto <b>su di</b> te."), ("Mi fido in lui.", "Mi fido <b>di</b> lui.")])}""",
    28, """<p>Il verbo con preposizione si impara in blocco, come una parola sola: <i>contare su, dipendere da</i>. Gli errori nascono dal calco del portoghese (<i>pensar em, depender de, contar com, confiar em</i>). Con <i>ci</i> e <i>ne</i> distinguere cose (<i>ci penso</i>) e persone (<i>penso a lei</i>).</p>""")


def condizionale_giornalistico_b2(b):
    """B2 Indipendenza 04: condizionale giornalistico (presente e passato); pare che / si dice che + congiuntivo; a quanto pare + indicativo."""
    fm = [("essere", "<i>sarebbe, sarebbero</i>", "<i>sarebbe stato/a, sarebbero stati/e</i>"),
          ("avere", "<i>avrebbe, avrebbero</i>", "<i>avrebbe avuto</i>"),
          ("spendere", "<i>spenderebbe</i>", "<i>avrebbe speso</i>"),
          ("cominciare", "<i>comincerebbe</i>", "<i>sarebbero cominciati</i> (i lavori) · <i>avrebbe cominciato</i> (l'impresa)"),
          ("venire", "<i>verrebbe</i>", "<i>sarebbe venuto/a</i>"),
          ("partecipare", "<i>parteciperebbe</i>", "<i>avrebbe partecipato</i>")]
    pc = [("<b>pare che, sembra che</b>", "congiuntivo", "<i>Pare che le camere <b>siano</b> una ventina.</i>"),
          ("<b>si dice che, gira voce che</b>", "congiuntivo", "<i>Si dice che <b>abbia speso</b> dieci milioni.</i>"),
          ("<b>a quanto pare</b> (senza <i>che</i>)", "indicativo", "<i>A quanto pare, il cantiere <b>va</b> avanti.</i>"),
          ("<b>secondo</b> + fonte, <b>stando a</b>", "condizionale", "<i>Secondo una fonte, <b>parteciperebbe</b> un attore.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il condizionale giornalistico · pare che", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Nei giornali il <b>condizionale</b> serve a dare una notizia <b>non confermata</b>: il giornalista riferisce, ma non garantisce. <i>I lavori <b>sarebbero</b> in ritardo</i> = qualcuno lo dice, il giornale non ne è sicuro. Lo stesso valore hanno <b>pare che / si dice che</b> + congiuntivo. I fatti sicuri vanno all'<b>indicativo</b>.</div>
{_h("1. LE FORME (TERZA PERSONA, LA PIÙ USATA)")}
{_tbl(["verbo", "condizionale presente", "condizionale passato"], fm, "7.8pt", ["24mm", "46mm", None])}
<div class="two"><div>{_h("2. PRESENTE O PASSATO?")}
<p class="small" style="margin:.5mm 0"><b>Presente</b>: notizia di oggi o del futuro.<br><i>L'albergo <b>aprirebbe</b> a settembre. Una notte <b>costerebbe</b> mille euro.</i><br><b>Passato</b>: fatto già successo.<br><i>Il proprietario <b>avrebbe speso</b> dieci milioni. I lavori <b>sarebbero cominciati</b> in ritardo.</i><br>Altri usi già noti: cortesia (<i>vorrei</i>), ipotesi (<i>se potessi, <b>comprerei</b></i>), futuro nel passato (<i>ha detto che <b>sarebbe venuto</b></i>).</p></div>
<div>{_h("3. LE ESPRESSIONI DELLA VOCE")}
{_tbl(["espressione", "+", "esempio"], pc, "7.4pt", ["30mm", "17mm", None])}</div></div>
{_dont([("Pare che è vero.", "Pare che <b>sia</b> vero."), ("Avrebbe stato a Roma.", "<b>Sarebbe</b> stato a Roma."), ("A quanto pare che arriva.", "A quanto pare arriva."), ("Sarebe in ritardo.", "Sare<b>bb</b>e in ritardo.")])}""",
    28, """<p>In portoghese il futuro do pretérito ha lo stesso uso (<i>teria gastado</i>): partire da qui. Lavorare su tre punti: l'ausiliare del passato (<i>sarebbe stato</i>), il congiuntivo dopo <i>pare che / si dice che</i>, e l'indicativo dopo <i>a quanto pare</i>. Chiedere sempre: è un fatto o una voce?</p>""")


def comparativi_frase_b2(b):
    """B2 Indipendenza 05: comparativi con frase (più di quanto + cong., di quello che + ind., meglio di come), sempre più, più… più…"""
    st = [("<b>più / meno di quanto</b>", "congiuntivo (anche condizionale)", "<i>Bologna è più cara <b>di quanto immaginassi</b>.</i>"),
          ("<b>più / meno di quello che</b>", "indicativo", "<i>La spesa costa meno <b>di quello che pensavo</b>.</i>"),
          ("<b>meglio / peggio di come</b>", "indicativo (o congiuntivo)", "<i>Guadagno meglio <b>di come guadagnavo</b> prima.</i>"),
          ("<b>(tanto) quanto</b>", "indicativo", "<i>Lavoro <b>quanto lavoravo</b> in Brasile.</i>")]
    tp = [("oggi", "<i>Costa più di quanto <b>pensi</b>.</i>"), ("prima (imperfetto, passato prossimo)", "<i>Costava più di quanto <b>pensassi</b>.</i>"),
          ("un passato prima di un altro", "<i>È costato più di quanto <b>avessi immaginato</b>.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: più di quanto · sempre più", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il secondo termine del paragone può essere una <b>frase intera</b>: <i>è più cara <b>di quanto immaginassi</b></i>. La forma più elegante è <b>di quanto</b> + congiuntivo; nel parlato si usa anche <b>di quello che</b> + indicativo. Con <i>meglio / peggio</i> si usa spesso <b>di come</b>.</div>
{_h("1. LE STRUTTURE")}
{_tbl(["struttura", "modo", "esempio"], st, "7.8pt", ["40mm", "38mm", None])}
<div class="two"><div>{_h("2. CHE TEMPO DOPO DI QUANTO?")}
{_tbl(["quando", "esempio"], tp, "7.6pt", ["32mm", None])}</div>
<div>{_h("3. SEMPRE PIÙ · PIÙ…, PIÙ…")}
<p class="small" style="margin:.5mm 0"><b>sempre più / sempre meno</b> + aggettivo: <i>le case sono <b>sempre più</b> care</i>.<br><b>sempre di più / di meno</b> con il verbo: <i>tutto costa <b>sempre di più</b></i>.<br><b>più…, più…</b> (senza <i>quanto</i>): <i><b>Più</b> aspetto, <b>più</b> spendo. <b>Meno</b> esco, <b>più</b> risparmio.</i><br><b>più che</b> tra due aggettivi o verbi: <i>è più stanca <b>che</b> triste</i>.</p></div></div>
{_dont([("È più caro che pensavo.", "È più caro <b>di quanto</b> pensassi."), ("Ogni volta più caro.", "<b>Sempre più</b> caro."), ("Quanto più aspetto, più spendo.", "<b>Più</b> aspetto, più spendo."), ("È più meglio di prima.", "È <b>meglio</b> di prima.")])}""",
    28, """<p>Partire dal portoghese <i>mais do que eu pensava</i>: in italiano serve <i>di</i> (non <i>che</i>) e, nella forma curata, il congiuntivo. Accettare <i>di quello che pensavo</i> nel parlato, ma chiedere <i>di quanto pensassi</i> nello scritto. <i>Cada vez mais</i> = <i>sempre più</i>; <i>quanto mais…, mais…</i> = <i>più…, più…</i>.</p>""")


def congiuntivo_indipendente_b2(b):
    """B2 Indipendenza 06: congiuntivo nelle frasi principali e nelle formule fisse (che io sappia, magari, che sia…?, non che, vada come vada)."""
    fx = [("<b>che io sappia</b>, che io ricordi, per quanto ne sappia", "limita quello che dici", "<i>Che io sappia, il capo non vende.</i>"),
          ("<b>magari</b> + cong. imperfetto", "desiderio (oggi)", "<i>Magari fosse uno scherzo!</i>"),
          ("<b>magari</b> + cong. trapassato", "rimpianto (passato)", "<i>Magari l'avesse detto prima!</i>"),
          ("<b>che</b> + congiuntivo?", "dubbio, ipotesi", "<i>Che sia per questo che è nervoso?</i>"),
          ("<b>non che</b> + congiuntivo, ma…", "nega una spiegazione", "<i>Non che sia difficile, ma è lungo.</i>"),
          ("<b>che</b> + congiuntivo!", "augurio, invito", "<i>Che rimanga tra noi!</i>")]
    ff = [("vada come vada", "qualunque cosa succeda"), ("sia come sia", "in ogni caso"), ("costi quel che costi", "a qualunque prezzo"),
          ("succeda quel che succeda", "qualunque cosa accada")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il congiuntivo da solo · magari", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Di solito il congiuntivo dipende da un altro verbo (<i>penso che <b>sia</b></i>). Ma in alcune frasi e formule fisse sta <b>da solo</b>: per limitare quello che sai (<i>che io sappia</i>), per un desiderio (<i>magari <b>fosse</b> vero!</i>), per un dubbio (<i>che <b>sia</b> malato?</i>) o per accettare il futuro (<i>vada come vada</i>).</div>
{_h("1. IL CONGIUNTIVO NELLA FRASE PRINCIPALE")}
{_tbl(["forma", "a che cosa serve", "esempio"], fx, "7.7pt", ["58mm", "34mm", None])}
<div class="two"><div>{_h("2. MAGARI: DUE SIGNIFICATI")}
<p class="small" style="margin:.5mm 0"><b>magari</b> + <b>congiuntivo</b> = desiderio:<br><i>Magari <b>avessi</b> una terrazza! Magari <b>fosse</b> vero!</i><br><b>magari</b> + <b>indicativo</b> = forse:<br><i>Magari sabato <b>vengo</b> anch'io. Magari <b>ha</b> ragione lui.</i><br><b>Magari!</b> da solo = «lo vorrei tanto!»: <i>— Hai vinto? — Magari!</i></p></div>
<div>{_h("3. FORMULE FISSE")}
{_tbl(["formula", "significa"], ff, "7.6pt", ["38mm", None])}</div></div>
{_dont([("Che io so, no.", "Che io <b>sappia</b>, no."), ("Magari viene! (desiderio)", "Magari <b>venisse</b>!"), ("Sia come è…", "<b>Sia come sia</b>…"), ("Non che è difficile.", "Non che <b>sia</b> difficile.")])}""",
    28, """<p>Il portoghese aiuta (<i>que eu saiba, seja como for, custe o que custar</i>). Il punto critico è <i>magari</i>: con l'indicativo vuol dire «forse», con il congiuntivo imperfetto o trapassato esprime un desiderio. <i>Tomara que venha</i> si traduce meglio con <i>speriamo che venga</i>; <i>magari venisse</i> è un desiderio meno probabile.</p>""")


def infinito_sostantivato_b2(b):
    """B2 Indipendenza 07: infinito sostantivato (il mangiare, lo stare, nel + inf., col passare di), infiniti diventati nomi, prima nominalizzazione."""
    fm = [("articolo + infinito", "<i><b>Il</b> mangiare insieme è sacro. Mi sembrava strano <b>lo</b> stare a tavola due ore.</i>"),
          ("+ aggettivo o possessivo", "<i><b>Il Suo</b> cucinare è un pericolo. <b>Il suo continuo</b> lamentarsi mi stanca.</i>"),
          ("+ complemento", "<i>Il bere il caffè al banco · il fare la spesa al mercato</i>"),
          ("<b>nel</b> + infinito (= mentre)", "<i><b>Nel</b> tirare la sfoglia ci vuole pazienza.</i>"),
          ("<b>col</b> / <b>con il</b> + infinito + <b>di</b>", "<i><b>Col</b> passare <b>degli</b> anni diventa facile.</i>")]
    lx = [("il dovere → i doveri", "il piacere → i piaceri"), ("il parere → i pareri", "il potere → i poteri"), ("il sapere", "l'essere → gli esseri")]
    nm = [("arrivare", "l'arrivo"), ("partire", "la partenza"), ("cambiare", "il cambiamento"), ("preparare", "la preparazione"), ("spendere", "la spesa"), ("assaggiare", "l'assaggio")]
    lxr = [(a, c) for a, c in lx]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: l'infinito come nome", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>L'infinito può diventare un <b>nome maschile</b>: <i>il mangiare, il bere, lo stare insieme</i>. Indica l'azione in generale, come attività o abitudine. Prende l'articolo (<b>il</b>, <b>lo</b>, <b>l'</b>), può avere un aggettivo o un possessivo, e conserva il suo complemento.</div>
{_h("1. LE FORME")}
{_tbl(["struttura", "esempio"], fm, "7.8pt", ["50mm", None])}
<div class="two"><div>{_h("2. INFINITI DIVENTATI NOMI (CON IL PLURALE)")}
{_tbl(["", ""], lxr, "7.6pt", ["40mm", None])}
<p class="small" style="margin:.5mm 0">Questi sono nomi veri: hanno il plurale e l'aggettivo normale: <i>i pareri della Soprintendenza, i piccoli piaceri</i>.</p></div>
<div>{_h("3. DAL VERBO AL NOME")}
{_tbl(["verbo", "nome"], nm, "7.6pt", ["28mm", None])}
<p class="small" style="margin:.5mm 0">Nello scritto il nome rende la frase più compatta: <i>Quando Júlia è arrivata… → <b>All'arrivo</b> di Júlia…</i></p></div></div>
{_dont([("Al tirare la sfoglia…", "<b>Nel</b> tirare la sfoglia…"), ("Con il passare il tempo.", "Col passare <b>del</b> tempo."), ("Il fatto di loro arrivare tardi.", "Il fatto <b>che arrivino</b> tardi."), ("Mi piace il stare insieme.", "Mi piace <b>lo</b> stare insieme.")])}""",
    28, """<p>Il portoghese conosce la forma (<i>o comer e o beber</i>), ma non c'è l'<b>infinito personale</b>: <i>o fato de eles chegarem</i> → <i>il fatto che arrivino</i> / <i>il loro arrivare</i>. <i>Ao + infinito</i> → <i>nel</i> (o <i>al</i> solo in poche formule: <i>al calar del sole</i>). Ricordare l'articolo <i>lo</i> davanti a <i>s</i> + consonante.</p>""")


def alterati_b2(b):
    """B2 Indipendenza 08: gli alterati (-ino/-etto/-ello, -one, -accio, -uccio), cambi di genere e ortografia, falsi alterati e alterati lessicalizzati."""
    fm = [("diminutivo (piccolo)", "<b>-ino, -etto, -ello</b>", "<i>terrazz<b>ino</b>, cas<b>etta</b>, alber<b>ello</b></i>"),
          ("accrescitivo (grande)", "<b>-one, -ona</b>", "<i>cas<b>one</b>, palazz<b>one</b>, ragazz<b>ona</b></i>"),
          ("peggiorativo (brutto, cattivo)", "<b>-accio, -accia</b>", "<i>tempo → temp<b>accio</b>, parola → parol<b>accia</b></i>"),
          ("vezzeggiativo (piccolo e caro)", "<b>-uccio, -uccia</b>", "<i>casa → cas<b>uccia</b>, caldo → cald<b>uccio</b></i>")]
    rg = [("l'-o/-a finale cade", "<i>stanza → stanz<b>etta</b>, balcone → balcon<b>cino</b></i>"),
          ("<b>c / g</b> + h davanti a <b>e, i</b>", "<i>lago → la<b>gh</b>etto, barca → bar<b>ch</b>etta</i>"),
          ("-one spesso al maschile", "<i>la porta → <b>il</b> portone, la casa → <b>il</b> casone</i>"),
          ("anche aggettivi e avverbi", "<i>bello → bell<b>ino</b>, bene → ben<b>ino</b>, poco → poch<b>ino</b></i>")]
    fa = [("il portone", "la porta grande del palazzo"), ("il mattone", "il blocco per costruire"), ("il rubinetto", "da dove esce l'acqua"),
          ("il bottone", "sulla camicia"), ("il limone", "il frutto giallo")]
    lx = [("il panino", "il libretto"), ("il telefonino", "il fazzoletto"), ("lo spazzolino", "la cucina → il cucinotto")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: gli alterati", "")}
<div class="box" style="margin-top:0"><h4>CHE COSA SONO?</h4>Con un suffisso il nome (o l'aggettivo) cambia sfumatura: più <b>piccolo</b>, più <b>grande</b>, più <b>brutto</b> o più <b>caro</b>. Non è una parola nuova: è la stessa cosa vista con un giudizio. Negli annunci, nelle conversazioni e nella pubblicità gli alterati sono ovunque, perché danno un tono affettuoso o ironico.</div>
{_h("1. I SUFFISSI")}
{_tbl(["valore", "suffisso", "esempio"], fm, "7.8pt", ["44mm", "30mm", None])}
<div class="two"><div>{_h("2. REGOLE DI FORMA")}
{_tbl(["", ""], rg, "7.4pt", ["34mm", None])}
<p class="small" style="margin:.5mm 0">Non tutti i nomi accettano tutti i suffissi: <i>casetta</i> sì, <s>casina</s> ha un altro senso (piccola casa di campagna). Nel dubbio, si usa <i>piccolo / grande</i>.</p></div>
<div>{_h("3. FALSI ALTERATI")}
{_tbl(["parola", "significa"], fa, "7.4pt", ["24mm", None])}
<p class="small" style="margin:.5mm 0">Sembrano alterati ma sono parole autonome. Alcuni alterati sono diventati <b>nomi a sé</b>: <i>{', '.join(a + ', ' + c for a, c in lx)}</i>.</p></div></div>
{_dont([("Il terrazzino è grandissimo!", "Il terrazzino è <b>piccolo</b> (o: la terrazza è grandissima)."), ("La portona del palazzo.", "<b>Il portone</b> del palazzo."), ("Un lagoetto.", "Un <b>laghetto</b>."), ("Che tempoaccio!", "Che <b>tempaccio</b>!")])}""",
    28, """<p>Il portoghese usa molto <i>-inho</i> e <i>-ão</i>, ma in italiano ogni nome sceglie il suo suffisso: <i>casinha</i> → <i>casetta</i> (non <i>casina</i>), <i>portão</i> → <i>cancello</i> (il <i>portone</i> è la porta del palazzo). Attenzione ai falsi alterati (<i>mattone, rubinetto, bottone</i>) e al cambio di genere con <i>-one</i>.</p>""")


def gerundio_ipotetico_b2(b):
    """B2 Indipendenza 09: gerundio ipotetico, concessivo (pur + gerundio), causale (gerundio composto), pur di + infinito."""
    fm = [("ipotetico (= se)", "<i><b>Volendo</b>, la terza stanza potrei affittarla.</i>", "Se vuoi / se volessi…"),
          ("concessivo: <b>pur</b> + gerundio (= anche se)", "<i><b>Pur sapendo</b> che è grande, non dimentico la terrazza.</i>", "Anche se so…"),
          ("causale (= siccome)", "<i><b>Avendo messo</b> da parte la tredicesima, ho l'anticipo.</i>", "Siccome ho messo…"),
          ("modale / mezzo (= in questo modo)", "<i><b>Trattando</b>, si può scendere un po'.</i>", "Se si tratta…")]
    fo = [("semplice", "volendo, sapendo, essendo", "contemporaneo"), ("composto", "avendo risparmiato, essendo arrivata", "prima della principale")]
    pd = [("<b>pur di</b> + infinito", "<i>Pur di avere una terrazza, prendo anche il casone.</i>"),
          ("= a qualsiasi costo, per", "<i>Pur di non vederla triste, aspetto.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: volendo · pur sapendo · pur di", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il gerundio sostituisce una frase intera e rende il discorso più compatto: può esprimere un'<b>ipotesi</b> (<i>volendo</i>), una <b>concessione</b> (<i>pur sapendo</i>), una <b>causa</b> (<i>avendo risparmiato</i>) o un <b>modo</b> (<i>trattando</i>). Il soggetto del gerundio è normalmente lo <b>stesso</b> della frase principale.</div>
{_h("1. I VALORI DEL GERUNDIO")}
{_tbl(["valore", "esempio", "in altre parole"], fm, "7.6pt", ["46mm", None, "34mm"])}
<div class="two"><div>{_h("2. SEMPLICE O COMPOSTO")}
{_tbl(["forma", "esempi", "tempo"], fo, "7.4pt", ["18mm", None, "26mm"])}
<p class="small" style="margin:.5mm 0">I pronomi si attaccano al gerundio: <i>volend<b>ole</b> bene, mettend<b>olo</b> da parte, avend<b>ne</b> parlato</i>.</p></div>
<div>{_h("3. PUR DI + INFINITO")}
{_tbl(["struttura", "esempio"], pd, "7.4pt", ["28mm", None])}
<p class="small" style="margin:.5mm 0">Non confondere: <b>pur</b> + gerundio = <i>anche se</i>; <b>pur di</b> + infinito = <i>a qualsiasi costo</i>.</p></div></div>
{_dont([("Pur di sapendo che è caro…", "<b>Pur sapendo</b> che è caro…"), ("Pur avere la terrazza…", "<b>Pur di</b> avere la terrazza…"), ("Volendo le bene…", "<b>Volendole</b> bene…"), ("Uscendo dalla banca, il telefono ha squillato.", "<b>Mentre uscivo</b> dalla banca, il telefono ha squillato.")])}""",
    28, """<p>In portoghese il gerundio ipotetico esiste (<i>querendo, dá</i>), ma lo studente non usa <i>pur</i>: <i>mesmo sabendo</i> → <i>pur sapendo</i>. <i>Nem que seja / custe o que custar</i> → <i>pur di</i> + infinito. Ricordare: soggetto del gerundio = soggetto della principale; pronomi attaccati.</p>""")


def periodo_ipotetico_misto_b2(b):
    """B2 Indipendenza 11: periodo ipotetico misto; qualora, nel caso che, ammesso che + congiuntivo."""
    tp = [("reale", "se + indicativo → indicativo", "<i>Se porta la busta paga, facciamo la simulazione.</i>"),
          ("possibile", "se + cong. imperfetto → condizionale presente", "<i>Se i tassi salissero, la rata resterebbe uguale.</i>"),
          ("irreale (passato)", "se + cong. trapassato → condizionale passato", "<i>Se avessi saputo, le avrei portate.</i>")]
    mx = [("passato → presente", "se + <b>cong. trapassato</b> → <b>condizionale presente</b>", "<i>Se avessi risparmiato prima, <b>adesso avrei</b> un anticipo più alto.</i>"),
          ("presente → passato", "se + <b>cong. imperfetto</b> → <b>condizionale passato</b>", "<i>Se fossi più organizzata, <b>avrei portato</b> tutte le buste paga.</i>")]
    cg = [("<b>qualora</b>", "formale, = se per caso", "<i>Qualora i tassi salissero…</i>"),
          ("<b>nel caso che / in caso</b>", "= se succede che", "<i>Nel caso che lei voglia restituire prima…</i>"),
          ("<b>ammesso che</b>", "= se è vero che (con un dubbio)", "<i>Ammesso che la perizia confermi il prezzo…</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il periodo ipotetico misto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Nel periodo ipotetico <b>misto</b> la condizione e la conseguenza sono in due tempi diversi: un fatto del <b>passato</b> che ha effetti <b>oggi</b>, oppure una situazione di <b>sempre</b> che ha avuto effetti <b>ieri</b>. Con <b>qualora</b>, <b>nel caso che</b> e <b>ammesso che</b> si usa sempre il <b>congiuntivo</b>.</div>
{_h("1. RIPASSO: I TRE TIPI")}
{_tbl(["tipo", "forma", "esempio"], tp, "7.4pt", ["26mm", "62mm", None])}
{_h("2. IL PERIODO IPOTETICO MISTO")}
{_tbl(["tempo", "forma", "esempio"], mx, "7.4pt", ["26mm", "62mm", None])}
<p class="small" style="margin:.5mm 0">Parole spia: <i>adesso, oggi, ora</i> nella conseguenza → condizionale presente; <i>ieri, quella volta</i> → condizionale passato.</p>
{_h("3. ALTRE CONGIUNZIONI IPOTETICHE + CONGIUNTIVO")}
{_tbl(["congiunzione", "significato", "esempio"], cg, "7.4pt", ["36mm", "44mm", None])}
<p class="small" style="margin:.5mm 0">Presente o imperfetto? <i>Nel caso che lei <b>voglia</b></i> (ipotesi probabile) · <i>qualora i tassi <b>salissero</b></i> (ipotesi meno probabile). La principale segue: indicativo/imperativo o condizionale.</p>
{_dont([("Se avrei risparmiato…", "Se <b>avessi risparmiato</b>…"), ("Se avessi risparmiato, adesso avessi…", "…adesso <b>avrei</b>…"), ("Qualora i tassi salgono…", "Qualora i tassi <b>salgano / salissero</b>…"), ("Se qualora…", "<b>Qualora</b>… (senza se)")])}""",
    28, """<p>Em português o misto é natural (<i>se eu tivesse economizado, agora teria</i>), então o problema é a forma: nunca condicional depois de <i>se</i>; <i>caso</i> + subjuntivo vira <i>qualora / nel caso che</i>, não <i>caso</i>. Insistir nas duplas: <i>avessi, fossi, sarebbe</i>.</p>""")


def come_se_b2(b):
    """B2 Indipendenza 12: come se + congiuntivo imperfetto / trapassato; come se niente fosse, quasi, come."""
    fm = [("contemporaneo (adesso / allora)", "come se + <b>congiuntivo imperfetto</b>", "<i>Cammini come se <b>fosse</b> già casa tua.</i>"),
          ("anteriore (prima)", "come se + <b>congiuntivo trapassato</b>", "<i>Parli come se <b>avessi</b> già <b>firmato</b>.</i>")]
    pr = [("presente", "<i>Mi guarda come se <b>sapesse</b> tutto.</i>"), ("passato prossimo", "<i>Mi ha guardata come se <b>sapesse</b> tutto.</i>"),
          ("imperfetto", "<i>Mi guardava come se <b>sapesse</b> tutto.</i>"), ("futuro / imperativo", "<i>Fate come se <b>foste</b> a casa vostra.</i>")]
    ex = [("<b>come se niente fosse</b>", "con calma, senza mostrare niente", "<i>Ho fatto come se niente fosse.</i>"),
          ("<b>come se non bastasse</b>", "in più (di negativo)", "<i>E, come se non bastasse, il rubinetto perde.</i>"),
          ("<b>è come se…</b>", "per descrivere una sensazione", "<i>È come se l'avessi sempre conosciuta.</i>"),
          ("<b>quasi</b> + congiuntivo", "registro più formale", "<i>Ne parla quasi fossero piccoli lavori.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: come se", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4><b>Come se</b> introduce un paragone con una situazione <b>non reale</b> o solo immaginata. Vuole sempre il <b>congiuntivo imperfetto</b> o <b>trapassato</b>, qualunque sia il tempo della frase principale. Si usa per descrivere impressioni, per ironizzare e per parlare di sensazioni.</div>
{_h("1. LE DUE FORME")}
{_tbl(["rapporto di tempo", "forma", "esempio"], fm, "7.4pt", ["40mm", "50mm", None])}
<div class="two"><div>{_h("2. LA PRINCIPALE NON CAMBIA NIENTE")}
{_tbl(["principale", "esempio"], pr, "7.4pt", ["28mm", None])}
<p class="small" style="margin:.5mm 0">Diverso dalla concordanza normale: dopo <i>come se</i> mai il presente o il passato del congiuntivo.</p></div>
<div>{_h("3. COME O COME SE?")}
<p class="small" style="margin:.5mm 0"><b>come</b> + indicativo = paragone reale o modo: <i>Fai <b>come</b> vuoi. Ha fatto <b>come</b> le avevo detto.</i></p>
<p class="small" style="margin:.5mm 0"><b>come se</b> + congiuntivo = paragone irreale: <i>Fai <b>come se</b> fossi a casa tua</i> (ma non lo sei).</p></div></div>
{_h("4. ESPRESSIONI UTILI")}
{_tbl(["espressione", "significato", "esempio"], ex, "7.4pt", ["36mm", "44mm", None])}
{_dont([("Come se è casa mia.", "Come se <b>fosse</b> casa mia."), ("Come se sarebbe facile.", "Come se <b>fosse</b> facile."), ("Parli come se hai già firmato.", "…come se <b>avessi</b> già <b>firmato</b>."), ("Mi guarda come se sappia tutto.", "…come se <b>sapesse</b> tutto.")])}""",
    28, """<p>Em português é igual (<i>como se fosse</i>), então o aluno acerta o conceito; os erros são <i>come se è / sarebbe</i> e o congiuntivo presente (<i>come se sappia</i>) depois de um verbo no presente. Treinar também <i>come se niente fosse</i> (= como se nada fosse).</p>""")


def concordanza_tempi_b2(b):
    """B2 Indipendenza 13: concordanza dei tempi completa (indicativo e congiuntivo; anteriore, contemporaneo, posteriore)."""
    cg = [("<b>presente</b><br><i>Penso che…</i>", "<i>abbia letto male</i><br>cong. passato", "<i>sia finito / arrivino</i><br>cong. presente", "<i>arriveranno</i><br>futuro (o cong. presente)"),
          ("<b>passato</b><br><i>Pensavo / Ho pensato che…</i>", "<i>avesse ricevuto</i><br>cong. trapassato", "<i>fosse finito / volesse</i><br>cong. imperfetto", "<i>sarebbe successo</i><br>condizionale passato")]
    ind = [("<b>presente</b><br><i>Dice che…</i>", "<i>sono arrivati</i><br>passato prossimo", "<i>arrivano</i><br>presente", "<i>li rifaranno</i><br>futuro"),
           ("<b>passato</b><br><i>Diceva / Aveva detto che…</i>", "<i>erano arrivati</i><br>trapassato", "<i>arrivavano</i><br>imperfetto", "<i>sarebbero arrivati</i><br>condizionale passato")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: la concordanza dei tempi", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il tempo della frase dipendente dipende da due cose: il <b>tempo della principale</b> (presente o passato) e il <b>rapporto</b> tra le due azioni: <b>prima</b> (anteriore), <b>nello stesso momento</b> (contemporaneo) o <b>dopo</b> (posteriore). Con i verbi di opinione, speranza e dubbio si usa il congiuntivo; con i verbi di dire e sapere l'indicativo.</div>
{_h("1. CON IL CONGIUNTIVO (penso, credo, spero, pare, non vorrei…)")}
{_tbl(["principale", "prima", "nello stesso momento", "dopo"], cg, "7.4pt", ["40mm", None, None, None])}
{_h("2. CON L'INDICATIVO (dico, so, ha detto, sapevo…)")}
{_tbl(["principale", "prima", "nello stesso momento", "dopo"], ind, "7.4pt", ["40mm", None, None, None])}
<div class="two"><div>{_h("3. IL FUTURO NEL PASSATO")}
<p class="small" style="margin:.5mm 0">Dopo una principale al passato, un'azione <b>successiva</b> va al <b>condizionale passato</b>, anche se è già avvenuta o avverrà ancora: <i>Ci aveva detto che <b>sarebbero arrivati</b> ad aprile.</i></p></div>
<div>{_h("4. ATTENZIONE")}
<p class="small" style="margin:.5mm 0">Il condizionale <b>presente</b> o il <b>futuro</b> dopo una principale al passato sono errori: non <i>diceva che arriverebbero</i>, ma <i>diceva che <b>sarebbero arrivati</b></i>.</p></div></div>
{_dont([("Pensavo che sia finito.", "Pensavo che <b>fosse</b> finito."), ("Aveva detto che arriverebbero.", "…che <b>sarebbero arrivati</b>."), ("Credevo che il fornitore ha ricevuto…", "…che <b>avesse ricevuto</b>…"), ("Speravo che cominciamo a giugno.", "Speravo che <b>cominciassimo</b>…")])}""",
    28, """<p>Em português a concordância é parecida (<i>achava que estivesse / que tivesse recebido</i>), mas no falado o brasileiro usa indicativo (<i>achava que estava</i>), e o aluno leva isso para o italiano. Atenção ao futuro do pretérito: <i>disse que chegariam</i> → <i>ha detto che <b>sarebbero arrivati</b></i>, nunca <i>arriverebbero</i>.</p>""")


def impersonale_avanzato_b2(b):
    """B2 Indipendenza 14: si impersonale avanzato (ci si, si è + aggettivo plurale, tempi composti, si + modale, lo si / se ne)."""
    fm = [("verbo riflessivo", "<b>ci si</b> + verbo (mai <i>si si</i>)", "<i><b>Ci si</b> presenta con un documento.</i>"),
          ("<i>essere, diventare, sembrare</i> + aggettivo", "aggettivo / nome al <b>maschile plurale</b>", "<i>Dopo la firma <b>si è proprietari</b>. Alla fine <b>si è stanchi</b>.</i>"),
          ("verbo modale", "<b>si</b> + modale + infinito", "<i><b>Si può</b> interrompere la lettura.</i>"),
          ("modale + riflessivo", "<b>ci si</b> + modale + infinito", "<i><b>Ci si deve</b> presentare puntuali.</i>"),
          ("con un pronome", "<b>lo / la / li si</b> · <b>se ne</b>", "<i>L'atto <b>lo si</b> legge tutto. <b>Se ne</b> parla molto.</i>")]
    tc = [("verbo con <i>avere</i>", "<b>si è</b> + participio in <b>-o</b>", "<i>Si è lavorato molto. Si è parlato del prezzo.</i>"),
          ("verbo con <i>essere</i>", "<b>si è</b> + participio in <b>-i</b>", "<i>Si è arrivati presto. Si è partiti tardi.</i>"),
          ("verbo riflessivo", "<b>ci si è</b> + participio in <b>-i</b>", "<i>Ci si è trovati bene. Ci si è rivolti alla banca.</i>"),
          ("con un oggetto (si passivante)", "accordo con l'<b>oggetto</b>", "<i>Si è firmato l'atto. Si sono pagate le imposte.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il si impersonale avanzato", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con il <b>si impersonale</b> parliamo di regole e procedure che valgono per <b>tutti</b>, senza dire chi fa l'azione (A2: <i>qui si paga prima</i>). Al livello B2 lo usiamo anche con i verbi riflessivi, con <i>essere</i> + aggettivo, con i modali e nei tempi composti. È molto frequente nei testi burocratici, nei regolamenti e nelle istruzioni.</div>
{_h("1. LE FORME")}
{_tbl(["con…", "forma", "esempio"], fm, "7.4pt", ["40mm", "50mm", None])}
{_h("2. I TEMPI COMPOSTI: SEMPRE ESSERE")}
{_tbl(["tipo di verbo", "forma", "esempio"], tc, "7.4pt", ["40mm", "50mm", None])}
<div class="two"><div>{_h("3. ATTENZIONE AL PLURALE")}
<p class="small" style="margin:.5mm 0">Il verbo resta al singolare (<i>si è</i>), ma aggettivi e participi dei verbi con <i>essere</i> vanno al <b>plurale</b>: <i>si è <b>stanchi</b>, si è <b>arrivati</b></i>. Al femminile, se si parla solo di donne: <i>si è <b>stanche</b></i>.</p></div>
<div>{_h("4. NEL REGISTRO FORMALE")}
<p class="small" style="margin:.5mm 0">Nei documenti si trovano anche <b>si è pregati di</b> + infinito, <b>si è tenuti a</b> + infinito (= è obbligatorio), <b>si rende noto che</b> (= si informa che).</p></div></div>
{_dont([("Si si presenta alle dieci.", "<b>Ci si</b> presenta alle dieci."), ("Si è stanco dopo il rogito.", "Si è <b>stanchi</b> dopo il rogito."), ("Si ha firmato l'atto.", "Si <b>è</b> firmato l'atto."), ("Si deve presentarsi puntuali.", "<b>Ci si deve</b> presentare puntuali.")])}""",
    28, """<p>O português usa <i>a gente</i> ou o <i>se</i> só com verbos não reflexivos, então o aluno não tem modelo para <i>ci si</i> (<i>a gente se apresenta</i> → <b>ci si presenta</b>) e diz <i>si si</i>. Outros pontos: o adjetivo no plural (<i>si è stanchi</i>, pois <i>a gente está cansada</i> induz ao singular), o auxiliar sempre <i>essere</i> nos tempos compostos (<i>si è firmato</i>, nunca <i>si ha</i>) e a posição do <i>ci si</i> antes do modal.</p>""")


def formazione_parole_b2(b):
    """B2 Indipendenza 15: formazione delle parole (prefissi in-, dis-, s-, ri-; suffissi -mento, -zione, -ità, -bile) e participio presente."""
    pre = [("<b>in-</b> (<b>im-</b> prima di <i>p, b, m</i>; <b>il-, ir-</b> prima di <i>l, r</i>)", "il contrario", "<i>utile → <b>in</b>utile · possibile → <b>im</b>possibile · realizzabile → <b>ir</b>realizzabile</i>"),
           ("<b>dis-</b>", "il contrario, separare", "<i>onesto → <b>dis</b>onesto · fare → <b>dis</b>fare · occupato → <b>dis</b>occupato</i>"),
           ("<b>s-</b>", "il contrario, togliere", "<i>contento → <b>s</b>contento · coprire → <b>s</b>coprire · fortuna → <b>s</b>fortuna</i>"),
           ("<b>ri-</b>", "di nuovo", "<i>leggere → <b>ri</b>leggere · cominciare → <b>ri</b>cominciare · fare → <b>ri</b>fare</i>")]
    suf = [("verbo → nome", "<b>-mento</b> (maschile)", "<i>cambiare → il cambia<b>mento</b> · trasferire → il trasferi<b>mento</b></i>"),
           ("verbo → nome", "<b>-zione</b> (femminile)", "<i>emigrare → l'emigra<b>zione</b> · iscrivere → l'iscri<b>zione</b></i>"),
           ("aggettivo → nome", "<b>-ità / -tà</b> (femminile)", "<i>possibile → la possibil<b>ità</b> · curioso → la curios<b>ità</b></i>"),
           ("verbo → aggettivo", "<b>-bile</b> (= che si può…)", "<i>leggere → leggi<b>bile</b> · fare → fatti<b>bile</b> · disporre → disponi<b>bile</b></i>")]
    pp = [("<b>-are → -ante</b>", "<i>emigrare → emigr<b>ante</b> · insegnare → insegn<b>ante</b> · interessare → interess<b>ante</b></i>"),
          ("<b>-ere / -ire → -ente</b>", "<i>dipendere → dipend<b>ente</b> · partire → part<b>ente</b> · seguire → segu<b>ente</b></i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: la formazione delle parole", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con i <b>prefissi</b> (prima della parola) e i <b>suffissi</b> (dopo la radice) l'italiano crea parole nuove da parole che conosci già. Se conosci il meccanismo, capisci molte parole senza dizionario: <i>realizzare → realizzabile → irrealizzabile</i>.</div>
{_h("1. I PREFISSI")}
{_tbl(["prefisso", "significato", "esempi"], pre, "7.4pt", ["46mm", "30mm", None])}
{_h("2. I SUFFISSI")}
{_tbl(["da… a…", "suffisso", "esempi"], suf, "7.4pt", ["30mm", "40mm", None])}
<div class="two"><div>{_h("3. IL PARTICIPIO PRESENTE")}
{_tbl(["forma", "esempi"], pp, "7.4pt", ["30mm", None])}
<p class="small" style="margin:.5mm 0">Si usa soprattutto come <b>nome</b> (<i>un emigrante, l'insegnante</i>) o come <b>aggettivo</b> (<i>un tema interessante</i>). Nei testi formali ha valore di verbo: <i>volumi <b>riguardanti</b> l'emigrazione</i> = che riguardano.</p></div>
<div>{_h("4. ATTENZIONE")}
<p class="small" style="margin:.5mm 0">Alcune forme sono irregolari: <i>difficile → la difficoltà, facile → la facilità, fare → fattibile</i>. Non tutti i verbi hanno un participio presente usato: in caso di dubbio, usa <i>che</i> + verbo.</p></div></div>
{_dont([("È inpossibile.", "È <b>impossibile</b>."), ("La difficilità è grande.", "La <b>difficoltà</b> è grande."), ("Devo refare l'indice.", "Devo <b>rifare</b> l'indice."), ("La cambiazione è difficile.", "Il <b>cambiamento</b> è difficile.")])}""",
    28, """<p>O português ajuda muito (<i>-mento, -ção, -dade, -vel, in-, des-</i>), e o aluno pode deduzir: <i>-ção → -zione, -dade → -tà, -vel → -bile</i>. Os erros vêm da transferência literal: <i>des-</i> vira <i>s-</i> ou <i>dis-</i> (<i>descontente → scontento</i>), <i>re-</i> vira <i>ri-</i> (<i>refazer → rifare</i>), e as formas irregulares (<i>dificuldade → difficoltà</i>). Lembrar também o <i>im-</i> antes de <i>p/b</i> e as consoantes dobradas (<i>possibilità, leggibile</i>).</p>""")


def lasciare_vedere_sentire_b2(b):
    """B2 Indipendenza 16: lasciare + infinito; vedere / sentire + infinito; pronomi, agente con a, accordo del participio."""
    fm = [("<b>lasciare</b> + infinito", "permettere", "<i><b>Lasciami fare.</b> Non <b>lasciarla cadere</b>!</i>"),
          ("<b>vedere</b> + infinito", "percepire con gli occhi", "<i>Ho <b>visto partire</b> un furgone.</i>"),
          ("<b>sentire</b> + infinito", "percepire con le orecchie", "<i>Ho <b>sentito</b> qualcuno <b>trascinare</b> scatoloni.</i>")]
    pr = [("verbo coniugato", "pronome <b>prima</b> del verbo", "<i><b>La</b> lascio portare. <b>L'</b>ho sentito arrivare.</i>"),
          ("imperativo (tu, noi, voi)", "pronome <b>attaccato</b>", "<i>Lascia<b>mi</b> fare! Lasciate<b>mi</b> cucinare.</i>"),
          ("imperativo negativo / infinito", "attaccato o prima", "<i>Non lasciar<b>la</b> cadere = Non <b>la</b> lasciare cadere.</i>"),
          ("con un oggetto dell'infinito", "chi fa l'azione con <b>a</b>", "<i>Lascia portare la scatola <b>a Davide</b>. → <b>Gliela</b> lascio portare.</i>")]
    ex = [("<b>lascia stare</b>", "non toccare, non preoccuparti", "<i>Lascia stare, faccio io.</i>"),
          ("<b>lascia perdere</b>", "non insistere, rinuncia", "<i>Lascia perdere, non ne vale la pena.</i>"),
          ("<b>lasciarsi andare</b>", "rilassarsi, non controllarsi", "<i>Ogni tanto bisogna lasciarsi andare.</i>"),
          ("<b>far vedere / far sapere</b>", "mostrare / informare (B1)", "<i>Fammi vedere. Ti faccio sapere.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: lasciare, vedere, sentire + infinito", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Come <i>fare</i> + infinito (B1), anche <b>lasciare</b>, <b>vedere</b> e <b>sentire</b> reggono direttamente un infinito, senza preposizione. Con <i>vedere</i> e <i>sentire</i> l'infinito descrive un'azione <b>completa</b> che percepiamo; con <i>vedere / sentire</i> + <b>che</b> + imperfetto l'azione è <b>in corso</b>: <i>ho visto Davide <b>che portava</b> una scatola</i>.</div>
{_h("1. LE FORME")}
{_tbl(["verbo", "significato", "esempio"], fm, "7.4pt", ["40mm", "36mm", None])}
{_h("2. DOVE VA IL PRONOME?")}
{_tbl(["con…", "regola", "esempio"], pr, "7.4pt", ["40mm", "40mm", None])}
<div class="two"><div>{_h("3. L'ACCORDO DEL PARTICIPIO")}
<p class="small" style="margin:.5mm 0">Con <b>lo, la, li, le</b> prima di <i>avere</i> il participio si accorda: <i>la signora? <b>L'ho vista</b> uscire · i vicini? <b>Li ho sentiti</b> salire</i>. Con <i>mi, ti, ci, vi</i> l'accordo è facoltativo: <i>ti ho visto / vista</i>.</p></div>
<div>{_h("4. ESPRESSIONI UTILI")}
{_tbl(["espressione", "significato", "esempio"], ex, "7pt", ["24mm", "26mm", None])}</div></div>
{_dont([("Lascia io fare.", "<b>Lasciami</b> fare."), ("Lascio portarla a Davide.", "<b>La</b> lascio portare a Davide."), ("Ho sentito lui arrivare.", "<b>L'ho sentito</b> arrivare."), ("Le ho visto partire.", "Le ho <b>viste</b> partire.")])}""",
    28, """<p>O brasileiro fala <i>deixa eu fazer, deixa eu ver</i> e traduz <i>lascia io fare</i>: em italiano é sempre o pronome átono, <b>lasciami fare / fammi vedere</b>. Também <i>vi ele sair</i> vira <i>ho visto lui uscire</i>: o natural é <b>l'ho visto uscire</b>, com o pronome antes do auxiliar e a concordância do particípio (<i>l'ho vista, li ho sentiti</i>). Atenção à posição: <i>la lascio portare</i>, nunca <i>lascio portarla</i>.</p>""")


def posizione_aggettivo_b2(b):
    """B2 Indipendenza 17: posizione dell'aggettivo; cambio di significato (grande, povero, vecchio, diverso, unico, certo, nuovo, caro, semplice); forme brevi bel/buon/gran."""
    cs = [("<b>grande</b>", "un <b>grande</b> uomo = eccezionale", "un uomo <b>grande</b> = alto, grosso"),
          ("<b>povero</b>", "un <b>povero</b> ragazzo = sfortunato", "un ragazzo <b>povero</b> = senza soldi"),
          ("<b>vecchio</b>", "un <b>vecchio</b> amico = da tanti anni", "un amico <b>vecchio</b> = anziano"),
          ("<b>diverso</b>", "<b>diversi</b> film = parecchi, vari", "persone <b>diverse</b> = differenti"),
          ("<b>unico</b>", "l'<b>unico</b> film = il solo", "un film <b>unico</b> = speciale, irripetibile"),
          ("<b>certo</b>", "un <b>certo</b> violino = un tale, non precisato", "una notizia <b>certa</b> = sicura"),
          ("<b>nuovo</b>", "la mia <b>nuova</b> terrazza = un'altra, diversa da prima", "una terrazza <b>nuova</b> = appena costruita"),
          ("<b>caro</b>", "un <b>caro</b> amico = a cui vuoi bene", "un ristorante <b>caro</b> = costoso"),
          ("<b>semplice</b>", "un <b>semplice</b> impiegato = solo, niente di più", "un impiegato <b>semplice</b> = modesto, non complicato")]
    fb = [("<b>bello</b>", "come l'articolo: <i>bel</i> film, <i>bell'</i>attore, <i>bello</i> spettacolo, <i>bei</i> film, <i>begli</i> attori"),
          ("<b>buono</b>", "come <i>uno</i>: <i>buon</i> film, <i>buon'</i>idea, <i>buono</i> stipendio"),
          ("<b>grande</b>", "<i>gran</i> davanti a consonante: un <i>gran</i> film, una <i>gran</i> serata")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: la posizione dell'aggettivo", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Di solito l'aggettivo va <b>dopo</b> il nome e lo <b>distingue</b> da altri (<i>un film italiano, una giacca rossa</i>). <b>Prima</b> del nome descrive in modo più soggettivo o affettivo (<i>una bella serata, un lungo viaggio</i>). Con alcuni aggettivi la posizione <b>cambia il significato</b>.</div>
{_h("1. LO STESSO AGGETTIVO, DUE SIGNIFICATI")}
{_tbl(["aggettivo", "prima del nome", "dopo il nome"], cs, "7.2pt", ["22mm", None, None])}
<div class="two"><div>{_h("2. SEMPRE DOPO IL NOME")}
<p class="small" style="margin:.5mm 0">colori, nazionalità, forma, materiale, participi e aggettivi con un complemento o un avverbio: <i>un film <b>americano</b>, un tavolo <b>rotondo</b>, una sedia <b>rotta</b>, un film <b>lungo tre ore</b>, una serata <b>molto bella</b></i>.</p></div>
<div>{_h("3. DUE AGGETTIVI")}
<p class="small" style="margin:.5mm 0">Uno prima e uno dopo, oppure tutti e due dopo con <i>e</i>: <i>un <b>bel</b> film <b>italiano</b> · un film <b>lungo e lento</b></i>.</p></div></div>
{_h("4. LE FORME BREVI (DAVANTI AL NOME)")}
{_tbl(["aggettivo", "forme"], fb, "7.2pt", ["22mm", None])}
{_dont([("È un bello film.", "È un <b>bel</b> film."), ("Ho visto un italiano film.", "Ho visto un film <b>italiano</b>."), ("Una molto bella serata.", "Una serata <b>molto bella</b>."), ("Il regista è un uomo grande (= eccezionale).", "…è un <b>grande uomo</b>.")])}""",
    28, """<p>Aqui o português ajuda muito: <i>grande homem / homem grande, pobre rapaz / rapaz pobre, velho amigo, diversas pessoas / pessoas diversas, certa coisa / coisa certa</i> funcionam igual. Os erros são as formas curtas (<i>un bello film</i> → <b>un bel film</b>, <i>un buono film</i> → <b>un buon film</b>), a nacionalidade antes do nome e <i>molto</i> + adjetivo antes do nome.</p>""")


def connettivi_formali_b2(b):
    """B2 Indipendenza 18: connettivi del testo argomentativo formale (causa, conseguenza, contrasto, aggiunta, ordine, scopo, confronto)."""
    cn = [("<b>ordine</b>", "in primo luogo, in secondo luogo, infine", "<i><b>In primo luogo</b>, la vita quotidiana è cambiata.</i>"),
          ("<b>aggiunta</b>", "inoltre, per di più, oltretutto", "<i><b>Inoltre</b>, le famiglie non trovano casa.</i>"),
          ("<b>causa</b>", "dal momento che, dato che, poiché, in quanto (+ ind.)", "<i>Le scriviamo <b>dal momento che</b> la situazione è difficile.</i>"),
          ("<b>conseguenza</b>", "pertanto, di conseguenza, per cui", "<i><b>Pertanto</b> chiediamo regole chiare.</i>"),
          ("<b>contrasto</b>", "ciononostante, tuttavia, eppure, d'altra parte", "<i><b>Ciononostante</b>, crediamo che il quartiere perda la sua anima.</i>"),
          ("<b>concessione</b>", "nonostante, sebbene, benché (+ cong.)", "<i><b>Sebbene</b> il turismo porti lavoro, il centro si svuota.</i>"),
          ("<b>scopo</b>", "affinché (+ cong.), al fine di (+ inf.)", "<i>Scriviamo <b>affinché</b> il centro resti vivo.</i>"),
          ("<b>confronto</b>", "a fronte di (+ nome), rispetto a", "<i><b>A fronte di</b> un aumento degli affitti brevi…</i>")]
    rg = [("quindi, perciò", "pertanto, di conseguenza"), ("però lo stesso", "ciononostante, tuttavia"), ("siccome, visto che", "dal momento che, poiché"),
          ("anche", "inoltre, per di più"), ("perché (scopo)", "affinché, al fine di")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i connettivi formali", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>I <b>connettivi</b> collegano le frasi e mostrano il ragionamento: perché, quindi, nonostante che cosa, con quale scopo. In un <b>testo argomentativo</b> (lettera al giornale, mail formale, relazione) servono a presentare il problema, aggiungere argomenti, ammettere un'obiezione e arrivare a una proposta.</div>
{_h("1. I CONNETTIVI PER FUNZIONE")}
{_tbl(["funzione", "connettivi", "esempio"], cn, "7.2pt", ["22mm", "58mm", None])}
<div class="two"><div>{_h("2. QUOTIDIANO → FORMALE")}
{_tbl(["nella conversazione", "nello scritto formale"], rg, "7.2pt", ["36mm", None])}</div>
<div>{_h("3. ATTENZIONE")}
<p class="small" style="margin:.5mm 0"><b>Congiuntivo</b> dopo <i>nonostante, sebbene, benché, affinché</i>: <i>affinché il centro <b>resti</b></i>. <b>Siccome</b> va solo all'inizio della frase. <b>Pertanto, ciononostante, inoltre</b> all'inizio vogliono la virgola. <b>A fronte di</b> + nome (<i>a fronte dell'aumento</i>).</p></div></div>
{_dont([("Nonostante è caro, lo affittano.", "Nonostante <b>sia</b> caro…"), ("Scriviamo affinché il Comune interviene.", "…affinché il Comune <b>intervenga</b>."), ("A fronte l'aumento dei prezzi…", "<b>A fronte dell'</b>aumento…"), ("Le famiglie se ne vanno, siccome i prezzi salgono.", "<b>Siccome</b> i prezzi salgono, le famiglie se ne vanno.")])}""",
    28, """<p>O português ajuda: <i>pertanto</i> = portanto, <i>dal momento che</i> = já que, <i>affinché</i> = a fim de que, <i>a fronte di</i> = diante de. Os erros são o indicativo depois de <i>nonostante, sebbene, affinché</i> (no português falado também se usa indicativo), <i>siccome</i> no meio da frase e o falso amigo <i>eppure</i> (= mesmo assim, não «e também»). Pedir ao aluno que sublinhe os conectores da carta antes da tabela.</p>""")


def segnali_discorsivi_b2(b):
    """B2 Indipendenza 19: segnali discorsivi e registro colloquiale (cioè, tipo, praticamente, insomma, comunque, mi sa che, boh, dai, figurati, magari, vabbè)."""
    sd = [("<b>cioè</b>", "riformulare, spiegare meglio", "<i>Una giornata lunga, <b>cioè</b>, lunghissima.</i>", "in altre parole, ossia"),
          ("<b>tipo</b>", "fare un esempio; circa", "<i>Sono arrivata <b>tipo</b> alle sette.</i>", "per esempio, circa"),
          ("<b>praticamente</b>", "riassumere; quasi", "<i><b>Praticamente</b> non mi sono mai seduta.</i>", "in pratica, quasi"),
          ("<b>insomma</b>", "concludere; esitare", "<i><b>Insomma</b>, sei una di noi.</i>", "in conclusione"),
          ("<b>comunque</b>", "tornare al punto, cambiare argomento", "<i><b>Comunque</b>, il medico mi ha detto «brava».</i>", "in ogni caso"),
          ("<b>mi sa che</b> + ind.", "fare un'ipotesi", "<i><b>Mi sa che</b> gli sono simpatica.</i>", "credo che + cong."),
          ("<b>boh</b>", "non sapere, indifferenza", "<i><b>Boh</b>, non lo so.</i>", "non lo so"),
          ("<b>dai</b>", "incoraggiare; non credere", "<i><b>Dai</b>, racconta! · <b>Dai</b>, non ci credo!</i>", "su, forza · davvero?"),
          ("<b>figurati</b>", "minimizzare, rispondere a un grazie", "<i>«Grazie!» «<b>Figurati</b>!»</i>", "si figuri, prego"),
          ("<b>magari</b>", "forse; speranza", "<i><b>Magari</b> qualche volta. · «Vieni?» «<b>Magari</b>!»</i>", "forse · lo spero"),
          ("<b>vabbè</b>", "accettare, rassegnarsi", "<i><b>Vabbè</b>, avete ragione.</i>", "va bene, d'accordo")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i segnali discorsivi", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>I <b>segnali discorsivi</b> sono parole piccole che non cambiano il contenuto ma organizzano il parlato: servono a prendere tempo, riformulare, fare esempi, reagire, chiudere un discorso. Sono tipici del <b>parlato informale</b>, soprattutto dei giovani. Nello scritto formale si usano gli equivalenti dell'ultima colonna.</div>
{_h("1. I SEGNALI PIÙ FREQUENTI")}
{_tbl(["segnale", "a che cosa serve", "esempio", "nel registro formale"], sd, "7pt", ["24mm", "34mm", None, "30mm"])}
<div class="two"><div>{_h("2. L'INTONAZIONE CAMBIA IL SENSO")}
<p class="small" style="margin:.5mm 0"><i>Cioè?</i> (sale) = che cosa vuoi dire? · <i>Cioè…</i> (piatta) = voglio dire. <i>Dai!</i> (forte) = forza! · <i>Dai…</i> (lunga) = ma no, non ci credo.</p></div>
<div>{_h("3. ATTENZIONE AL REGISTRO")}
<p class="small" style="margin:.5mm 0">Con chi dai del <b>Lei</b>: <i>si figuri</i>, non <i>figurati</i>; <i>non lo so</i>, non <i>boh</i>. <b>Mi sa che</b> vuole l'indicativo (<i>mi sa che <b>è</b></i>); <b>credo che</b> il congiuntivo (<i>credo che <b>sia</b></i>).</p></div></div>
{_dont([("Mi sa che sia stanco.", "Mi sa che <b>è</b> stanco."), ("Al capo: «Boh».", "Al capo: «<b>Non lo so</b>»."), ("A un cliente: «Figurati!»", "A un cliente: «<b>Si figuri!</b>»"), ("In una mail formale: «Cioè, tipo…»", "«<b>In altre parole</b>, <b>per esempio</b>…»")])}""",
    28, """<p>O português falado tem marcadores parecidos (<i>tipo, praticamente, enfim, aí, né</i>), então o aluno entende rápido. Atenção aos falsos amigos: <i>magari</i> (= talvez / quem dera, não existe em português), <i>dai</i> (≠ <i>daí</i> = então), <i>comunque</i> (= de qualquer forma). O objetivo é reconhecer e usar com moderação, e saber trocar de registro: <i>mi sa che è</i> no WhatsApp, <i>credo che sia</i> na mail.</p>""")


def articoli_geografici_b2(b):
    """B2 Indipendenza 21: articoli con i nomi geografici; in / a / da / di con i luoghi."""
    art = [("continenti, stati", "<b>l'</b>Italia, <b>il</b> Brasile, <b>gli</b> Stati Uniti", "Città: <b>senza</b> articolo (Roma, Bologna)"),
           ("regioni", "<b>la</b> Toscana, <b>il</b> Lazio, <b>le</b> Marche", "Eccezioni: <b>La</b> Spezia, <b>L'</b>Aquila, <b>Il</b> Cairo"),
           ("isole grandi", "<b>la</b> Sicilia, <b>la</b> Sardegna", "Isole piccole: <b>senza</b> articolo (Capri, Ischia)"),
           ("fiumi, laghi, monti, mari", "<b>il</b> Po, <b>il</b> Garda, <b>le</b> Alpi, <b>il</b> Tirreno", "Arcipelaghi: <b>le</b> Eolie, <b>le</b> Egadi")]
    prep = [("<b>in</b> (senza articolo)", "stati, regioni e isole grandi femminili singolari", "<i>in Italia, in Puglia, in Sicilia, in Brasile</i>"),
            ("<b>nel / nella / negli / nelle</b>", "nomi plurali, molte regioni maschili, nome + specificazione", "<i>negli Stati Uniti, nelle Marche, nel Lazio, nell'Italia del Sud</i>"),
            ("<b>a</b>", "città e isole piccole", "<i>a Bologna, a Capri, a Ischia</i>"),
            ("<b>al / alla / all' / alle</b>", "isole piccole con articolo, arcipelaghi, città con articolo", "<i>all'Elba, alle Eolie, alla Spezia, all'Aquila</i>"),
            ("<b>da</b> (+ art.)", "provenienza; casa di una persona", "<i>torno da Roma, dal Brasile, dalla Sicilia · vado da mio fratello</i>"),
            ("<b>di</b>", "origine con <i>essere</i> (città)", "<i>sono di Belo Horizonte · sono brasiliana</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: articoli e preposizioni con i luoghi", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>In italiano i nomi di <b>stati, regioni, isole grandi, fiumi e monti</b> hanno l'articolo (<i>l'Italia è bella</i>), le <b>città</b> no (<i>Roma è bella</i>). Con le preposizioni la regola cambia: <i>vado <b>in</b> Italia</i> (senza articolo), ma <i>vado <b>negli</b> Stati Uniti</i>. È un punto che anche gli studenti avanzati sbagliano.</div>
{_h("1. L'ARTICOLO")}
{_tbl(["tipo di luogo", "con l'articolo", "senza articolo / eccezioni"], art, "7.4pt", ["30mm", None, None])}
{_h("2. LE PREPOSIZIONI: DOVE SEI, DOVE VAI, DA DOVE VIENI")}
{_tbl(["preposizione", "con…", "esempi"], prep, "7.4pt", ["34mm", "56mm", None])}
<div class="two"><div>{_h("3. L'ARTICOLO TORNA CON LA SPECIFICAZIONE")}
<p class="small" style="margin:.5mm 0"><i>in Italia</i> → <i><b>nell'</b>Italia del Sud</i> · <i>in Puglia</i> → <i><b>nella</b> Puglia di Federico II</i> · <i>in Brasile</i> → <i><b>nel</b> Brasile degli anni Cinquanta</i>.</p></div>
<div>{_h("4. REGIONI MASCHILI")}
<p class="small" style="margin:.5mm 0"><i><b>nel</b> Lazio, <b>nel</b> Molise</i>; con altre si sentono le due forme: <i>in Piemonte / nel Piemonte, in Veneto / nel Veneto</i>. Al plurale sempre l'articolo: <i><b>nelle</b> Marche, <b>negli</b> Abruzzi</i> (oggi più spesso <i>in Abruzzo</i>).</p></div></div>
{_dont([("Vado a Sicilia.", "Vado <b>in</b> Sicilia."), ("Sono stata in Capri.", "Sono stata <b>a</b> Capri."), ("Vivo in Stati Uniti.", "Vivo <b>negli</b> Stati Uniti."), ("Vengo di Brasile.", "Vengo <b>dal</b> Brasile. · Sono <b>di</b> Belo Horizonte.")])}""",
    28, """<p>O português usa <i>em</i> + artigo para quase tudo (<i>na Itália, no Brasil, em Roma</i>), então o aluno erra nos dois sentidos: põe artigo onde o italiano não quer (<s>nella Italia</s>) e esquece onde ele é obrigatório (<s>in Stati Uniti</s>). Regra prática: país / região / ilha grande feminina no singular = <b>in</b> sem artigo; cidade e ilha pequena = <b>a</b>; plural ou especificação = preposição articulada. E <b>di</b> só para a origem com <i>essere</i> (<i>sono di Bologna</i>); com <i>venire</i>, <i>da</i> (<i>vengo da Bologna</i>).</p>""")


def plurali_irregolari_b2(b):
    """B2 Indipendenza 22: plurali irregolari, doppi plurali, nomi invariabili, nomi composti."""
    fa = [("il dito → <b>le dita</b>", "l'uovo → <b>le uova</b>", "il braccio → <b>le braccia</b>"),
          ("il ginocchio → <b>le ginocchia</b>", "il labbro → <b>le labbra</b>", "il lenzuolo → <b>le lenzuola</b>"),
          ("il paio → <b>le paia</b>", "il centinaio → <b>le centinaia</b>", "il migliaio → <b>le migliaia</b>")]
    dp = [("il muro", "<b>i muri</b> (di una casa)", "<b>le mura</b> (di una città, di un castello)"),
          ("il fondamento", "<b>i fondamenti</b> (le basi di una teoria)", "<b>le fondamenta</b> (di un edificio)"),
          ("il braccio", "<b>i bracci</b> (di una lampada, di una gru)", "<b>le braccia</b> (del corpo)"),
          ("l'osso", "<b>gli ossi</b> (per il cane)", "<b>le ossa</b> (del corpo)"),
          ("il filo", "<b>i fili</b> (della luce)", "<b>le fila</b> (di un discorso)")]
    cp = [("verbo + nome", "il cavatappi, l'apriscatole, il portaombrelli", "<b>invariabile</b>: i cavatappi"),
          ("verbo + nome maschile singolare", "il grattacielo, il passaporto", "cambia la fine: i grattacieli"),
          ("capo + nome (chi comanda)", "il capostazione, il capocantiere", "cambia <b>capo</b>: i capistazione, i capicantiere"),
          ("capo + nome (il primo, il migliore)", "il capolavoro, il capoluogo", "cambia la fine: i capolavori, i capoluoghi"),
          ("nome + aggettivo", "la cassaforte", "cambiano tutti e due: le casseforti"),
          ("nome + nome, aggettivo + nome", "l'arcobaleno, il francobollo", "cambia la fine: gli arcobaleni, i francobolli")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: plurali irregolari e nomi composti", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Quasi tutti i nomi italiani fanno il plurale in <b>-i</b> o <b>-e</b>. Alcuni nomi molto frequenti, soprattutto le <b>parti del corpo</b>, sono irregolari, e alcuni hanno <b>due plurali con due significati</b>. Anche i <b>nomi composti</b> (<i>cavatappi, capostazione</i>) seguono regole proprie.</div>
{_h("1. MASCHILE AL SINGOLARE, FEMMINILE IN -A AL PLURALE")}
{_tbl(["", "", ""], fa, "7.6pt", [None, None, None])}
<p class="small" style="margin:.5mm 0">Altri irregolari: <i>l'uomo → <b>gli uomini</b>, la mano → <b>le mani</b>, il bue → <b>i buoi</b>, il dio → <b>gli dei</b></i>.</p>
{_h("2. DUE PLURALI, DUE SIGNIFICATI")}
{_tbl(["singolare", "plurale in -i", "plurale in -a"], dp, "7.4pt", ["24mm", None, None])}
{_h("3. NOMI INVARIABILI")}
<p class="small" style="margin:.5mm 0">Finiscono con l'accento (<i>la città → le città</i>), sono abbreviati (<i>la foto, la bici, il cinema</i>), stranieri (<i>lo sport, il bar</i>), in <b>-i</b> (<i>la crisi</i>) o in <b>-ie</b> (<i>la serie</i>), monosillabi (<i>il re</i>).</p>
{_h("4. I NOMI COMPOSTI")}
{_tbl(["tipo", "esempi", "plurale"], cp, "7pt", ["52mm", "62mm", None])}
{_dont([("Ho mangiato due ovi.", "Ho mangiato due <b>uova</b>."), ("Mi fanno male i ginocchi.", "Mi fanno male <b>le ginocchia</b>."), ("I capostazioni", "I <b>capistazione</b>"), ("Le fote delle vacanze", "Le <b>foto</b> delle vacanze")])}""",
    28, """<p>Em português <i>ovos, dedos, braços, joelhos</i> são masculinos plurais regulares, então o aluno faz <s>gli uovi, i diti</s>. Ensinar como vocabulário, em pares: <i>l'uovo / le uova</i>, e lembrar que o adjetivo fica feminino (<i>le uova fresche, le dita gelate</i>). <i>Le mura / i muri</i> e <i>le fondamenta</i> interessam a Júlia, que é arquiteta. Nos compostos com verbo o português também é invariável (<i>o saca-rolhas, os saca-rolhas</i>), o que ajuda; <i>capo-</i> é a parte nova.</p>""")


def ci_ne_b2(b):
    """B2 Indipendenza 23: ci e ne, tutti i valori; ce n'è / ce ne; verbi idiomatici con ci e ne."""
    ci = [("luogo (a / in / da lì)", "<i>A Napoli <b>ci</b> sono stata.</i>", "in quel posto"),
          ("a ciò (pensare a, credere a, abituarsi a)", "<i><b>Ci</b> penso io. · Non <b>ci</b> credo. · <b>Ci</b> sono abituata.</i>", "a questa cosa"),
          ("su ciò / su qualcuno (contare su)", "<i>Mi aiuti? <b>Ci</b> conto!</i>", "su di te"),
          ("con ciò / con qualcuno", "<i>Con questo coltello non <b>ci</b> tagli niente. · <b>Ci</b> parlo io, con lui.</i>", "con questo, con lui")]
    ne = [("quantità (partitivo)", "<i>Quante lasagne? <b>Ne</b> ho fatte due teglie.</i>", "di queste cose"),
          ("di ciò (parlare di, pensare di)", "<i>Che <b>ne</b> pensi? · Non <b>ne</b> parliamo più.</i>", "di questa cosa"),
          ("da lì / da ciò (luogo di partenza)", "<i>Dalla montagna? <b>Ne</b> sono tornata il dieci.</i>", "da quel posto"),
          ("con <i>andarsene, uscirne</i>", "<i><b>Me ne</b> vado. · Come <b>ne</b> usciamo?</i>", "da qui, da questa situazione")]
    idi = [("metterci", "impiegare tempo (soggetto: persona)", "<i>Ci metto quattro ore.</i>"),
           ("volerci", "essere necessario (soggetto: tempo, cosa)", "<i>Ci vogliono quattro ore.</i>"),
           ("farcela", "riuscire", "<i>Non ce la faccio più!</i>"),
           ("entrarci", "avere a che fare", "<i>Che c'entra il gelato?</i>"),
           ("starci", "essere d'accordo", "<i>Una pizza stasera? Ci sto!</i>"),
           ("andarsene", "andare via", "<i>Ce ne andiamo alle sei.</i>"),
           ("non poterne più", "essere stanco, stufo", "<i>Non ne posso più del caldo.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: ci e ne", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4><b>Ci</b> e <b>ne</b> sono piccoli pronomi che sostituiscono un luogo o un'espressione con una preposizione, così non ripetiamo le parole. In genere <b>ci</b> sostituisce <b>a / in / su / con</b> + qualcosa, <b>ne</b> sostituisce <b>di / da</b> + qualcosa e le <b>quantità</b>.</div>
<div class="two"><div>{_h("1. CI")}
{_tbl(["valore", "esempio", "= "], ci, "7pt", ["26mm", None, "17mm"])}</div>
<div>{_h("2. NE")}
{_tbl(["valore", "esempio", "= "], ne, "7pt", ["26mm", None, "17mm"])}</div></div>
<div class="two"><div>{_h("3. CI + NE = CE NE")}
<p class="small" style="margin:.5mm 0"><i><b>Ce n'è</b> per tutti</i> (= c'è abbastanza di questa cosa) · <i><b>Ce ne</b> sono tre</i> · <i><b>Ce ne</b> andiamo</i>. Davanti a <b>ne</b>: <i>mi, ti, ci, vi, si → me, te, ce, ve, se</i>.</p>
{_h("4. NE E IL PARTICIPIO")}
<p class="small" style="margin:.5mm 0">Con <b>ne</b> partitivo il participio si accorda con la cosa: <i>Le bottiglie? <b>Ne</b> ho pres<b>e</b> tre. · Di gelato <b>ne</b> ho mangiat<b>o</b> tanto.</i></p></div>
<div>{_h("5. VERBI CON CI E NE")}
{_tbl(["verbo", "significato", "esempio"], idi, "6.8pt", ["17mm", None, "30mm"])}</div></div>
{_dont([("Quante bottiglie? Ho tre.", "<b>Ne</b> ho tre."), ("A Napoli? Sono stata due volte.", "<b>Ci</b> sono stata due volte."), ("Che pensi di questo?", "Che <b>ne</b> pensi?"), ("Ci vuole quattro ore.", "Ci <b>vogliono</b> quattro ore.")])}""",
    28, """<p>O português não tem <i>ci</i> e <i>ne</i>: o aluno simplesmente omite (<s>Ho tre</s>, <s>Sono stata</s>) ou repete o nome. Em italiano a frase sem o pronome soa incompleta. Ensinar como blocos fixos: <i>ce n'è / ce ne sono</i> (tem), <i>ci penso io</i> (deixa comigo), <i>che ne pensi?</i> (o que você acha?), <i>non ce la faccio</i> (não aguento), <i>ci vogliono</i> (leva, precisa — concorda com o tempo: <i>ci vuole un'ora, ci vogliono due ore</i>). Lembrar a concordância do particípio com <i>ne</i>: <i>ne ho prese tre</i>.</p>""")


def eccettuative_limitative_b2(b):
    """B2 Indipendenza 24: frasi eccettuative (tranne, salvo, eccetto + nome / che + congiuntivo), limitative (per quanto riguarda, per quanto ne so), concessive con per quanto + congiuntivo, a patto che."""
    ecc = [("tranne / eccetto / salvo + nome", "<i>Il prezzo comprende tutto, <b>tranne</b> il montaggio.</i>"),
           ("tranne che / eccetto che + complemento", "<i>Tutte in legno chiaro, <b>tranne che</b> al bar.</i>"),
           ("tranne che + infinito", "<i>Faccio tutto, <b>tranne che</b> firmare senza leggere.</i>"),
           ("salvo che / tranne che + congiuntivo<br>(= a meno che)", "<i>Consegniamo il 15, <b>salvo che</b> ci <b>sia</b> uno sciopero.</i>"),
           ("a parte + nome (più colloquiale)", "<i><b>A parte</b> il caldo, tutto perfetto.</i>")]
    lim = [("per quanto riguarda + nome", "<i><b>Per quanto riguarda</b> il pagamento…</i>"),
           ("quanto a + nome", "<i><b>Quanto alle</b> sedie, sono pronte.</i>"),
           ("per quanto ne so + indicativo", "<i><b>Per quanto ne so</b>, il trasporto è incluso.</i>"),
           ("per quanto mi risulta + indicativo", "<i><b>Per quanto mi risulta</b>, si parlava solo del trasporto.</i>")]
    cmp = [("per quanto + <b>congiuntivo</b>", "= anche se, benché", "<i>Per quanto io <b>apprezzi</b> i vostri tavoli, non pago di più.</i>"),
           ("per quanto ne so + <b>indicativo</b>", "= secondo le mie informazioni", "<i>Per quanto ne <b>so</b>, il montaggio è a parte.</i>"),
           ("a patto che / purché + <b>congiuntivo</b>", "= solo se, a condizione che", "<i>Il montaggio è gratuito, a patto che <b>firmiate</b> oggi.</i>"),
           ("salvo diverso accordo", "formula fissa dei contratti", "<i>Il resto alla consegna, salvo diverso accordo.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: tranne che, salvo che, per quanto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Le frasi <b>eccettuative</b> indicano un'eccezione (<i>tutto, tranne il montaggio</i>); le frasi <b>limitative</b> dicono entro quali limiti vale quello che diciamo (<i>per quanto ne so</i>). Sono il linguaggio dei <b>contratti</b>, delle riunioni e delle trattative: servono per essere precisi e per non promettere troppo.</div>
{_h("1. L'ECCEZIONE: TRANNE, SALVO, ECCETTO")}
{_tbl(["forma", "esempio"], ecc, "7.2pt", ["62mm", None])}
{_h("2. IL LIMITE: PER QUANTO RIGUARDA, PER QUANTO NE SO")}
{_tbl(["forma", "esempio"], lim, "7.2pt", ["62mm", None])}
{_h("3. ATTENZIONE: INDICATIVO O CONGIUNTIVO?")}
{_tbl(["forma", "significato", "esempio"], cmp, "7pt", ["46mm", "40mm", None])}
<p class="small" style="margin:.8mm 0"><b>Registro:</b> <i>salvo, eccetto, fuorché, qualora</i> sono formali (contratti, mail); <i>tranne</i> e <i>a parte</i> vanno bene in ogni situazione.</p>
{_dont([("Salvo che c'è uno sciopero.", "Salvo che ci <b>sia</b> uno sciopero."), ("Per quanto io apprezzo…", "Per quanto io <b>apprezzi</b>…"), ("Riguardo il pagamento…", "Riguardo <b>al</b> pagamento… / <b>Per quanto riguarda</b> il pagamento…"), ("Tutto, meno il montaggio.", "Tutto, <b>tranne</b> il montaggio.")])}""",
    28, """<p>Português → italiano: "tudo menos" = <i>tutto tranne</i>; "a não ser que" = <i>salvo che / tranne che + congiuntivo</i>; "no que diz respeito a" = <i>per quanto riguarda</i>; "por mais que" = <i>per quanto + congiuntivo</i>. Erro típico: indicativo depois de <i>salvo che</i> e de <i>per quanto</i> concessivo. Mas <i>per quanto ne so</i> (= que eu saiba) leva indicativo.</p>""")


def indefiniti_b2(b):
    """B2 Indipendenza 25: alcuno (non… alcun, senza alcun), qualunque / qualsiasi (+ cong.), tale (un tale, tale… che, in tal caso, tale e quale), altrettanto."""
    alc = [("alcuni / alcune + plurale", "= qualche, un certo numero", "<i><b>Alcuni</b> candidati erano bravissimi.</i>"),
           ("non… alcun / alcuno / alcuna", "= nessuno (solo singolare)", "<i>Non ho <b>alcuna</b> esperienza.</i>"),
           ("senza alcun / alcuna", "= senza nessun", "<i><b>Senza alcun</b> dubbio, la migliore.</i>")]
    qua = [("qualunque / qualsiasi + nome singolare", "<i>a <b>qualunque</b> ora · <b>qualsiasi</b> turno</i>"),
           ("nome + qualunque / qualsiasi", "<i>un albergo <b>qualunque</b></i> (= normale, senza importanza)"),
           ("qualunque + <b>congiuntivo</b>", "<i><b>Qualunque</b> sia il problema, prima ascolto.</i>"),
           ("chiunque, ovunque, comunque + cong.", "<i><b>Chiunque</b> arrivi, va accolto con un sorriso.</i>")]
    tal = [("un tale", "una persona che non conosco", "<i>Ieri <b>un tale</b> mi ha chiesto…</i>"),
           ("tale… che", "così grande che", "<i>Il lavoro era <b>tale che</b> non respiravo.</i>"),
           ("in tal caso / in tali casi", "in questa situazione", "<i><b>In tal caso</b>, chiamo il responsabile.</i>"),
           ("tale e quale", "identico", "<i>È <b>tale e quale</b> a sua sorella.</i>")]
    alt = [("avverbio (invariabile)", "nello stesso modo, nella stessa misura", "<i>Lo spagnolo lo parlo <b>altrettanto</b> bene.</i>"),
           ("aggettivo (concorda)", "la stessa quantità", "<i>Venti camere e <b>altrettanti</b> bagni.</i>"),
           ("risposta a un augurio", "anche a te / a Lei", "<i>Buona giornata! – <b>Altrettanto!</b></i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: alcuno, qualunque, tale, altrettanto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Sono <b>indefiniti</b>: parlano di persone, cose e quantità senza precisarle. Al livello B2 servono per essere più precisi e più formali: <i>senza alcun dubbio</i> è più forte di <i>senza dubbio</i>, <i>qualunque sia il problema</i> è più elegante di <i>se c'è un problema</i>.</div>
<div class="two"><div>{_h("1. ALCUNO")}
{_tbl(["forma", "significato", "esempio"], alc, "6.8pt", ["24mm", "19mm", None])}
<p class="small" style="margin:.5mm 0">Al singolare si comporta come l'articolo: <i>alcun dubbio, alcuno sbaglio, alcuna paura, alcun'idea</i>.</p></div>
<div>{_h("2. QUALUNQUE, QUALSIASI")}
{_tbl(["forma", "esempio"], qua, "6.8pt", ["30mm", None])}
<p class="small" style="margin:.5mm 0">Sono invariabili e vogliono il nome al <b>singolare</b>: <i>qualunque cosa</i>, mai <s>qualunque cose</s>.</p></div></div>
{_h("3. TALE")}
{_tbl(["forma", "significato", "esempio"], tal, "7pt", ["40mm", "45mm", None])}
{_h("4. ALTRETTANTO")}
{_tbl(["uso", "significato", "esempio"], alt, "7pt", ["40mm", "45mm", None])}
{_dont([("Non ho alcuni problemi.", "Non ho <b>alcun problema</b>."), ("Qualunque cose.", "Qualunque <b>cosa</b>."), ("Qualunque è il problema…", "Qualunque <b>sia</b> il problema…"), ("Buon lavoro! – Ugualmente!", "Buon lavoro! – <b>Altrettanto!</b>")])}""",
    28, """<p>Em português "algum" negativo = "nenhum" (<i>sem dúvida alguma</i>); em italiano <i>non… alcun / senza alcun</i>, sempre no singular. <i>Alcuni</i> no plural = "alguns". <i>Qualunque / qualsiasi</i> = "qualquer", invariáveis e com substantivo no singular; seguidos de verbo pedem congiuntivo (<i>qualunque sia</i> = seja qual for). "Igualmente!" como resposta a um desejo é <i>Altrettanto!</i>, nunca <s>Ugualmente!</s>.</p>""")


def passivo_b2(b):
    """B2 Indipendenza 26: il passivo in tutti i tempi (essere / venire), andare + participio, rimanere + participio, passivo con i modali e all'infinito, si passivante."""
    tempi = [("presente", "<i>è aperto</i>", "<i><b>viene</b> aperto</i>"),
             ("imperfetto", "<i>era servito</i>", "<i><b>veniva</b> servito</i>"),
             ("futuro", "<i>sarà ricordata</i>", "<i><b>verrà</b> ricordata</i>"),
             ("condizionale", "<i>sarebbe costruita</i>", "<i><b>verrebbe</b> costruita</i>"),
             ("passato prossimo", "<i>è stato restaurato</i>", "—"),
             ("trapassato", "<i>era stato scritto</i>", "—"),
             ("passato remoto", "<i>fu inaugurato</i>", "<i><b>venne</b> inaugurato</i>"),
             ("congiuntivo", "<i>sia / fosse finito</i>", "<i><b>venga / venisse</b> finito</i>")]
    aus = [("andare + participio", "= deve essere (obbligo)", "<i>Quell'articolo <b>va corretto</b>. · Le prenotazioni <b>vanno fatte</b> prima.</i>"),
           ("andare + perso / distrutto…", "= perdita, senza obbligo", "<i>Le chiavi <b>sono andate perse</b>.</i>"),
           ("rimanere + participio", "= stato, emozione, risultato", "<i><b>Sono rimasta</b> senza parole. · <b>È rimasto</b> chiuso per anni.</i>"),
           ("modale + essere + participio", "passivo con i modali", "<i>La terrazza <b>deve essere finita</b> entro sabato.</i>"),
           ("infinito passato passivo", "essere stato + participio", "<i>Sono felice di <b>essere stata scelta</b>.</i>"),
           ("si passivante", "soggetto generico", "<i>Qui <b>si servono</b> colazioni fino alle dieci e mezza.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il passivo in tutti i tempi", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Nel <b>passivo</b> il soggetto è la cosa che subisce l'azione: <i>Lo studio ha progettato l'albergo</i> → <i>L'albergo <b>è stato progettato</b> dallo studio</i>. Chi fa l'azione si introduce con <b>da</b>, ma spesso non si dice. È tipico di discorsi ufficiali, giornali, regolamenti e cerimonie.</div>
<div class="two"><div>{_h("1. ESSERE O VENIRE + PARTICIPIO")}
{_tbl(["tempo", "essere", "venire"], tempi, "6.9pt", ["24mm", None, None])}
<p class="small" style="margin:.5mm 0"><b>Venire</b> solo nei tempi <b>semplici</b> e sottolinea l'azione: <i>il caffè <b>viene servito</b> fino a mezzanotte</i>. Il participio concorda sempre con il soggetto.</p></div>
<div>{_h("2. ESSERE O VENIRE?")}
<p class="small" style="margin:.5mm 0"><i>La porta <b>è chiusa</b></i> = uno stato (adesso è chiusa).<br><i>La porta <b>viene chiusa</b> alle undici</i> = un'azione (qualcuno la chiude).<br>Con <b>venire</b> non c'è ambiguità tra stato e azione.</p>
{_h("3. CON DA, SENZA DA")}
<p class="small" style="margin:.5mm 0"><i>La pergola è stata disegnata <b>dall'</b>architetta.</i> (chi è importante)<br><i>I lavori sono stati finiti ieri sera.</i> (chi non è importante)</p></div></div>
{_h("4. ANDARE, RIMANERE E ALTRE FORME")}
{_tbl(["forma", "significato", "esempio"], aus, "7pt", ["42mm", "38mm", None])}
{_dont([("È venuto costruito nel 2028.", "<b>È stato</b> costruito nel 2028."), ("La terrazza è stata disegnato da Júlia.", "La terrazza è stata disegnat<b>a</b> da Júlia."), ("Il progetto fu fatto per Marco.", "Il progetto fu fatto <b>da</b> Marco."), ("L'articolo deve essere corretto da noi.", "L'articolo <b>va corretto</b>.")])}""",
    28, """<p>Em português usamos "foi construído" (ser) e muito a voz passiva com "se" (<i>vendem-se casas</i>). Em italiano há também <i>venire</i>, só nos tempos simples (<s>è venuto costruito</s> é errado). O agente vem com <i>da</i>, não <s>per</s> (português "por"). <i>Andare</i> + particípio = obrigação (<i>va corretto</i> = deve ser corrigido), exceto com <i>perso, distrutto, sprecato</i>. <i>Rimanere</i> + particípio = estado ou emoção (<i>sono rimasta colpita</i>).</p>""")


def primo_unico_b2(b):
    """B2 Indipendenza 27: il primo / l'ultimo / l'unico / il solo a + infinito; superlativo relativo + che + congiuntivo; contrasto a + infinito / che + congiuntivo."""
    inf = [("il primo / la prima a + infinito", "<i>Bruno è <b>il primo</b> della famiglia <b>a laurearsi</b> in Italia.</i>"),
           ("l'ultimo / l'ultima a + infinito", "<i>Sono <b>l'ultimo a consegnare</b> la tesi.</i>"),
           ("l'unico / il solo a + infinito", "<i>Sei <b>l'unico a non sapere</b> della festa.</i>"),
           ("plurale: i primi / le uniche a", "<i>Siamo stati <b>i primi a svegliarci</b>.</i>"),
           ("+ infinito passato (azione prima)", "<i>È stata <b>la prima ad aver finito</b> l'esame.</i>")]
    cong = [("l'unico / il solo + che + cong.", "<i>È <b>l'unica tesi che</b> io <b>abbia letto</b> due volte.</i>"),
            ("il primo / l'ultimo + che + cong.", "<i>È <b>il primo</b> studente <b>che</b> mi <b>porti</b> lettere così.</i>"),
            ("il più / il meno… + che + cong.", "<i>È <b>il giorno più bello che</b> io <b>abbia</b> mai <b>vissuto</b>.</i>"),
            ("nessuno / niente + che + cong.", "<i>Non c'è <b>nessuno che</b> lo <b>conosca</b> meglio.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il primo a…, l'unico che…", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con <b>il primo, l'ultimo, l'unico, il solo</b> e con i superlativi diciamo che qualcuno o qualcosa è speciale, fuori dal gruppo. Ci sono due costruzioni: <b>a + infinito</b> quando parliamo di chi fa l'azione, <b>che + congiuntivo</b> nella frase relativa, soprattutto nello scritto e nel registro formale.</div>
{_h("1. IL PRIMO / L'UNICO + A + INFINITO")}
{_tbl(["forma", "esempio"], inf, "7.2pt", ["58mm", None])}
<p class="small" style="margin:.8mm 0">L'aggettivo concorda con la persona (<i>la prima, gli unici</i>) e il pronome riflessivo con il soggetto: <i>sono il primo a <b>laurearmi</b>, sei il primo a <b>laurearti</b>, è il primo a <b>laurearsi</b></i>.</p>
{_h("2. SUPERLATIVO + CHE + CONGIUNTIVO")}
{_tbl(["forma", "esempio"], cong, "7.2pt", ["58mm", None])}
<p class="small" style="margin:.8mm 0">Nel parlato informale si sente anche l'indicativo (<i>l'unica tesi che ho letto</i>), ma in una mail, in un discorso o all'esame scegli il <b>congiuntivo</b>.</p>
<div class="two"><div>{_h("3. A + INFINITO O CHE + CONGIUNTIVO?")}
<p class="small" style="margin:.5mm 0"><i>È <b>l'unico a</b> leggere le lettere.</i> (lui legge)<br><i>È <b>l'unica tesi che</b> io abbia letto.</i> (io leggo la tesi: il soggetto cambia)</p></div>
<div>{_h("4. ESPRESSIONI FREQUENTI")}
<p class="small" style="margin:.5mm 0"><i>essere l'ultimo a saperlo · il primo arrivato · il primo della classe · il primo della famiglia · non è il solo</i></p></div></div>
{_dont([("Sono il primo di laurearmi.", "Sono il primo <b>a</b> laurearmi."), ("Sei il primo a laurearsi.", "Sei il primo a laurear<b>ti</b>."), ("Lei è il primo a finire.", "Lei è <b>la prima</b> a finire."), ("L'unico libro che ho letto due volte… (in un tema)", "L'unico libro che io <b>abbia letto</b>…")])}""",
    28, """<p>Em português dizemos "o primeiro a se formar" e "a única tese que eu li": a primeira estrutura é igual, a segunda em italiano formal pede congiuntivo (<i>che io abbia letto</i>). Erros típicos: preposição <s>di</s> em vez de <i>a</i>; o pronome reflexivo que não acompanha o sujeito (<s>sei il primo a laurearsi</s> → <i>a laurearti</i>); esquecer o feminino (<i>la prima, l'unica</i>). Antes de vogal <i>a</i> pode virar <i>ad</i>: <i>la prima ad arrivare</i>.</p>""")


def correlative_b2(b):
    """B2 Indipendenza 28: correlative e disgiuntive (sia… sia, sia che… sia che + cong., non solo… ma anche, né… né, o… o)."""
    corr = [("sia… sia / sia… che", "due elementi, tutti e due veri", "<i>Mi mancano <b>sia</b> i genitori <b>sia</b> gli amici.</i>"),
            ("non solo… ma anche", "il secondo aggiunge e rinforza", "<i>È <b>non solo</b> un lavoro, <b>ma anche</b> un onore.</i>"),
            ("né… né", "due no", "<i>Non ho <b>né</b> una casa <b>né</b> uno stipendio là.</i>"),
            ("o… o / o… oppure", "solo una delle due", "<i><b>O</b> resto <b>o</b> parto: non posso fare tutto.</i>"),
            ("da una parte… dall'altra", "vantaggi e svantaggi", "<i><b>Da una parte</b> ho Chiara, <b>dall'altra</b> la famiglia.</i>")]
    cong = [("sia che… sia che + cong.", "<i><b>Sia che</b> tu <b>resti</b>, <b>sia che</b> tu <b>parta</b>, ti vogliamo bene.</i>"),
            ("che… o + cong.", "<i><b>Che</b> ti <b>piaccia</b> <b>o</b> no, devi decidere.</i>"),
            ("che… o che + cong.", "<i><b>Che</b> <b>piova</b> <b>o che</b> ci <b>sia</b> il sole, vado a piedi.</i>"),
            ("sia… o no", "<i><b>Sia che</b> lui <b>accetti</b> <b>o no</b>, la borsa va avanti.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: sia… sia, né… né, non solo… ma anche", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Le <b>correlative</b> sono parole in coppia che collegano due elementi: li sommano (<i>sia… sia, non solo… ma anche</i>), li negano (<i>né… né</i>) o ci fanno scegliere (<i>o… o</i>). Con <b>sia che… sia che</b> diciamo che il risultato non cambia: in questo caso ci vuole il <b>congiuntivo</b>.</div>
{_h("1. COLLEGARE DUE ELEMENTI")}
{_tbl(["coppia", "significato", "esempio"], corr, "7.2pt", ["40mm", "42mm", None])}
{_h("2. SIA CHE… SIA CHE + CONGIUNTIVO")}
{_tbl(["forma", "esempio"], cong, "7.2pt", ["52mm", None])}
<p class="small" style="margin:.8mm 0">Congiuntivo presente: <i>resti, parta, accetti, sia, abbia, vada, faccia</i>. Al passato: <i>sia che tu <b>abbia deciso</b>, sia che no…</i> Con <i>io, tu, lui</i> è bene dire il pronome.</p>
<div class="two"><div>{_h("3. NÉ… NÉ E IL VERBO")}
<p class="small" style="margin:.5mm 0">Dopo il verbo serve <b>non</b>: <i><b>Non</b> voglio né restare né partire.</i><br>Prima del verbo, niente <i>non</i>: <i><b>Né</b> Chiara <b>né</b> Júlia <b>possono</b> decidere.</i></p></div>
<div>{_h("4. ATTENZIONE ALL'ACCORDO")}
<p class="small" style="margin:.5mm 0"><i>Sia Bruno sia Chiara <b>studiano</b>.</i> (plurale)<br><i>Non solo Bruno, ma anche Chiara <b>studia</b>.</i> (concorda con l'ultimo)</p></div></div>
{_dont([("Sia che resti o sia che parti (tu), va bene.", "<b>Sia che</b> tu resti, <b>sia che</b> tu parta, va bene."), ("Voglio né restare né partire.", "<b>Non</b> voglio né restare né partire."), ("Non solo studio, mas anche lavoro.", "Non solo studio, <b>ma</b> anche lavoro."), ("Seja che piova, seja che no.", "<b>Sia</b> che piova, <b>sia</b> che no.")])}""",
    28, """<p>Em português dizemos "quer você fique, quer vá embora": em italiano é <i>sia che tu resti, sia che tu parta</i>, com congiuntivo. "Tanto… quanto" = <i>sia… sia</i>. Erros típicos: esquecer o <i>non</i> quando <i>né… né</i> vem depois do verbo; misturar <i>ma</i> e <i>mas</i>; o congiuntivo dos verbos em -are termina em <b>-i</b> (<i>resti</i>) e o dos verbos em -ere/-ire em <b>-a</b> (<i>parta</i>).</p>""")


def riassumere_b2(b):
    """B2 Indipendenza 29: riassumere (nominalizzazione, verbi per riferire, connettivi del riassunto)."""
    nom = [("aprire → l'apertura", "<i><b>L'apertura</b> dell'hotel risale a settembre.</i>"),
           ("chiudere → la chiusura", "<i><b>La chiusura</b> della musica è alle 23.</i>"),
           ("restaurare → il restauro", "<i><b>Il restauro</b> è durato meno di otto mesi.</i>"),
           ("arrivare → l'arrivo · aumentare → l'aumento", "<i><b>L'aumento</b> dei turisti si vede già.</i>"),
           ("decidere → la decisione · proteggere → la protezione", "<i><b>La decisione</b> è stata del proprietario.</i>"),
           ("bello → la bellezza · disponibile → la disponibilità", "<i>Si loda <b>la disponibilità</b> del personale.</i>")]
    rif = [("presentare il tema", "L'articolo parla di… / tratta di… / descrive…"),
           ("riferire un'opinione", "Secondo l'autore… · Il giornalista sostiene che… · Il proprietario spiega che…"),
           ("ordinare", "Innanzitutto… · Inoltre… · In particolare…"),
           ("contrastare", "Tuttavia… · D'altra parte…"),
           ("chiudere", "Infine… · In sintesi… · Insomma… (parlato)")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: riassumere un testo", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Un <b>riassunto</b> dice con parole tue le idee principali di un testo: è <b>più breve</b>, in <b>terza persona</b>, di solito al <b>presente</b>, senza citazioni tra virgolette e senza la tua opinione.</div>
{_h("1. LA NOMINALIZZAZIONE: DAL VERBO AL NOME")}
{_tbl(["parola → nome", "esempio"], nom, "7.2pt", ["68mm", None])}
{_h("2. LE ESPRESSIONI DEL RIASSUNTO")}
{_tbl(["per…", "si dice"], rif, "7.2pt", ["38mm", None])}
<div class="two"><div>{_h("3. DAL DISCORSO DIRETTO AL RIASSUNTO")}
<p class="small" style="margin:.5mm 0"><i>«Apriamo il bar a tutti», dice il proprietario.</i><br>→ <i>Il proprietario spiega che il bar <b>è</b> aperto a tutti.</i></p></div>
<div>{_h("4. CHIEDERE E ORDINARE")}
<p class="small" style="margin:.5mm 0"><i>«Venite a settembre!» → Il proprietario invita <b>a venire</b>.</i><br><i>«C'è una piscina?» → Il giornalista chiede <b>se</b> ci sia / c'è una piscina.</i></p></div></div>
{_dont([("L'articolo parla sobre l'hotel.", "L'articolo parla <b>dell'</b>hotel."), ("Segundo il giornalista…", "<b>Secondo</b> il giornalista…"), ("Secondo l'autore che il bar è bello.", "Secondo l'autore, il bar è bello."), ("La apertura.", "<b>L'</b>apertura.")])}""",
    28, """<p>Resumir em italiano: verbo → substantivo (<i>aprire → l'apertura</i>), 3ª pessoa, presente, sem opinião pessoal. Erros típicos: <s>parla sobre</s> → <i>parla di</i>; <i>secondo</i> já introduz a opinião, sem <i>che</i>; <i>il restauro</i> (e não "a restauração"; <i>la ristorazione</i> é o setor de restaurantes).</p>""")


def pronominali_b2(b):
    """B2 Indipendenza 31: verbi pronominali idiomatici (farcela, mettercela, cavarsela, prendersela, farla franca, saperla lunga...)."""
    verbi = [("farcela", "riuscire", "<i><b>Ce l'ho fatta</b>! · Non <b>ce la faccio</b> più.</i>"),
             ("mettercela tutta", "impegnarsi al massimo", "<i>Giulia <b>ce l'ha messa tutta</b>.</i>"),
             ("cavarsela", "arrangiarsi, riuscire abbastanza bene", "<i>In cucina <b>me la cavo</b>.</i>"),
             ("prendersela (con)", "offendersi, arrabbiarsi", "<i>Il capo <b>se la prenderà</b> con me.</i>"),
             ("prendersela comoda", "fare con calma", "<i>Finora <b>me la sono presa comoda</b>.</i>"),
             ("sentirsela (di)", "avere il coraggio, la voglia", "<i><b>Te la senti</b> di stare da solo?</i>"),
             ("farla franca", "non essere scoperto o punito", "<i>Pensava di <b>farla franca</b>.</i>"),
             ("saperla lunga", "avere molta esperienza, essere furbo", "<i>Giulia <b>la sa lunga</b>.</i>"),
             ("smetterla (di)", "finire di fare una cosa fastidiosa", "<i><b>Smettila</b> di lamentarti!</i>"),
             ("farne a meno", "vivere senza", "<i><b>Ne farei</b> volentieri <b>a meno</b>.</i>")]
    forme = [("presente", "<i>ce la faccio, ce la fai, ce la fa…</i>", "<i>me la cavo, te la cavi, se la cava…</i>"),
             ("passato prossimo", "<i>ce l'<b>ho</b> fatt<b>a</b></i> (avere)", "<i>me la <b>sono</b> cavat<b>a</b></i> (essere)"),
             ("con modale", "<i>ce la posso fare / posso farcela</i>", "<i>me la devo cavare / devo cavarmela</i>"),
             ("imperativo", "<i>mettiamocela tutta!</i>", "<i>non te la prendere / non prendertela</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i verbi pronominali idiomatici", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Sono verbi che si usano sempre con uno o due pronomi (<i>-la, -cela, -sela, -ne</i>). Il pronome non indica una cosa precisa, ma <b>cambia il significato</b> del verbo: <i>fare</i> ≠ <i>farcela</i>. Si usano molto nella lingua parlata.</div>
{_h("1. I PIÙ COMUNI")}
{_tbl(["verbo", "significato", "esempio"], verbi, "7.2pt", ["36mm", "54mm", None])}
{_h("2. LE FORME")}
{_tbl(["tempo", "farcela", "cavarsela"], forme, "7.2pt", ["32mm", "64mm", None])}
<p class="small" style="margin:.8mm 0">Il participio concorda con <b>la</b> (femminile singolare), anche se chi parla è un uomo: <i>Marco ce l'ha fatt<b>a</b></i>. Senza pronome riflessivo si usa <b>avere</b> (<i>l'ha fatta franca</i>).</p>
{_dont([("Ce l'ho fatto!", "Ce l'ho fatt<b>a</b>!"), ("Si ha preso comoda.", "<b>Se l'è presa</b> comoda."), ("Me cavo bene.", "<b>Me la</b> cavo bene."), ("Non te la prendi!", "Non <b>te la prendere</b>!")])}""",
    31, """<p>Traduções úteis: <i>farcela</i> = conseguir, dar conta; <i>cavarsela</i> = se virar; <i>prendersela</i> = ficar chateado; <i>farla franca</i> = sair impune; <i>saperla lunga</i> = ser vivido, esperto. O erro mais comum é esquecer o <b>-a</b> no particípio e um dos pronomes.</p>""")


def proposte_b2(b):
    """B2 Indipendenza 32: proporre e controproporre (e se + congiuntivo imperfetto, che ne diresti di, condizionale di cortesia)."""
    prop = [("E se + cong. imperfetto?", "idea da valutare", "<i><b>E se aprissimo</b> uno studio?</i>"),
            ("Che ne diresti di + inf.?", "chiedere un parere", "<i><b>Che ne diresti di</b> vederlo sabato?</i>"),
            ("Ti andrebbe di + inf.?", "invitare", "<i><b>Ti andrebbe di</b> parlarne a pranzo?</i>"),
            ("Si potrebbe + inf.", "proposta prudente", "<i><b>Si potrebbe</b> partire a marzo.</i>"),
            ("Perché non + presente?", "suggerimento diretto", "<i><b>Perché non</b> chiediamo a un esperto?</i>"),
            ("Io proporrei di + inf.", "controproposta formale", "<i><b>Io proporrei di</b> aspettare.</i>")]
    cong = [("io / tu", "apr<b>issi</b> · parl<b>assi</b> · prend<b>essi</b>", "fossi · stessi · dessi"),
            ("lui / lei", "apr<b>isse</b> · parl<b>asse</b> · prend<b>esse</b>", "fosse · stesse · desse"),
            ("noi", "apr<b>issimo</b> · parl<b>assimo</b>", "fossimo · stessimo · dessimo"),
            ("voi / loro", "apr<b>iste</b> / apr<b>issero</b>", "foste / fossero · faceste / facessero")]
    cort = [("Voglio un'altra soluzione.", "<b>Vorrei</b> un'altra soluzione."), ("Ho un dubbio.", "<b>Avrei</b> un dubbio."),
            ("Devi pensarci.", "<b>Dovresti</b> pensarci."), ("È meglio aspettare.", "<b>Sarebbe</b> meglio aspettare.")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: proporre e controproporre", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per proporre senza imporre l'italiano usa il <b>congiuntivo imperfetto</b> dopo <i>e se</i> e il <b>condizionale</b>. L'idea diventa un'ipotesi: l'altro può accettare, rifiutare o rilanciare.</div>
{_h("1. LE FORMULE PER PROPORRE")}
{_tbl(["formula", "uso", "esempio"], prop, "7.2pt", ["46mm", "38mm", None])}
{_h("2. IL CONGIUNTIVO IMPERFETTO")}
{_tbl(["persona", "regolari", "irregolari"], cong, "7.2pt", ["26mm", "66mm", None])}
{_h("3. IL CONDIZIONALE DI CORTESIA")}
{_tbl(["diretto", "gentile"], cort, "7.2pt", ["70mm", None])}
<p class="small" style="margin:.8mm 0">Periodo ipotetico: <i><b>Se</b> per te <b>fossero</b> troppi, <b>potremmo</b> pagare a rate.</i> Mai il condizionale subito dopo <i>se</i>.</p>
{_dont([("E se apriremmo un bar?", "E se <b>aprissimo</b> un bar?"), ("Che ne diresti andare?", "Che ne diresti <b>di</b> andare?"), ("Se avresti tempo…", "Se <b>avessi</b> tempo…"), ("E se noi abrissimo?", "E se <b>aprissimo</b>?")])}""",
    32, """<p>Em português: "E se a gente abrisse…?" = <i>E se aprissimo…?</i>; "Que tal…?" = <i>Che ne diresti di…?</i>; "Topa…?" = <i>Ti va / Ti andrebbe di…?</i> O erro mais comum é pôr o condicional depois de <i>se</i>.</p>""")


def concessive_b2(b):
    """B2 Indipendenza 33: concessive avanzate (anche se, malgrado, nonostante, per quanto, comunque, pur + gerundio, a costo di)."""
    conn = [("anche se", "indicativo", "<i><b>Anche se</b> i primi mesi <b>saranno</b> duri, proviamo.</i>"),
            ("sebbene, benché, malgrado, nonostante", "congiuntivo", "<i><b>Sebbene</b> <b>abbia</b> paura, accetto.</i>"),
            ("per quanto", "congiuntivo", "<i><b>Per quanto</b> l'idea mi <b>piaccia</b>, è rischiosa.</i>"),
            ("comunque", "congiuntivo", "<i><b>Comunque</b> <b>vada</b>, restiamo amici.</i>"),
            ("pur", "gerundio", "<i><b>Pur essendo</b> bravo, Marco odia i moduli.</i>"),
            ("malgrado / nonostante", "nome", "<i><b>Malgrado</b> la fatica, sono felice.</i>"),
            ("a costo di", "infinito", "<i>Finisco, <b>a costo di</b> <b>dormire</b> poco.</i>")]
    tempi = [("contemporaneo", "<i>Benché <b>piova</b>, esco.</i>", "<i>Benché <b>piovesse</b>, sono uscito.</i>"),
             ("anteriore", "<i>Benché <b>abbia piovuto</b>, fa caldo.</i>", "<i>Benché <b>avesse piovuto</b>, faceva caldo.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: le concessive", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Una <b>concessiva</b> presenta un ostacolo che <b>non impedisce</b> il risultato: <i>ho paura, ma ci sto</i> → <i><b>Sebbene</b> abbia paura, ci sto.</i> Cambia il modo del verbo secondo la parola che la introduce.</div>
{_h("1. PAROLA + MODO")}
{_tbl(["parola", "vuole", "esempio"], conn, "7.2pt", ["56mm", "24mm", None])}
{_h("2. QUALE TEMPO DEL CONGIUNTIVO?")}
{_tbl(["azione", "principale al presente", "principale al passato"], tempi, "7.2pt", ["30mm", "66mm", None])}
<p class="small" style="margin:.8mm 0"><b>Pur</b> + gerundio si usa solo se il soggetto è <b>lo stesso</b>. Al passato: <i>pur <b>avendo studiato</b></i>. Espressioni fisse: <i>comunque sia, costi quel che costi, malgrado tutto</i>.</p>
{_dont([("Anche se sia tardi…", "Anche se <b>è</b> tardi…"), ("Per quanto mi piace…", "Per quanto mi <b>piaccia</b>…"), ("Pur sono stanco…", "Pur <b>essendo</b> stanco…"), ("Apesar de / a pesar di…", "<b>Malgrado / Nonostante</b>…")])}""",
    33, """<p>Em português: "embora" = <i>sebbene, benché</i>; "apesar de" = <i>nonostante, malgrado</i>; "por mais que" = <i>per quanto</i> + congiuntivo; "nem que seja" = <i>a costo di</i>. O erro típico é usar congiuntivo com <i>anche se</i> (como em "mesmo que seja").</p>""")


def attenuazione_b2(b):
    """B2 Indipendenza 34: registro formale orale e condizionale di attenuazione."""
    forme = [("volere", "vorrei", "<i><b>Vorrei</b> ringraziare gli organizzatori.</i>"),
             ("piacere", "mi piacerebbe", "<i><b>Mi piacerebbe</b> mostrarvi due foto.</i>"),
             ("potere", "potrei · si potrebbe", "<i><b>Si potrebbe</b> dire che il palazzo è rinato.</i>"),
             ("dire", "direi", "<i><b>Direi</b> che il problema principale è stato il tempo.</i>"),
             ("dovere", "dovrei · si dovrebbe", "<i>Qui <b>dovrei</b> fare una precisazione.</i>"),
             ("essere", "sarebbe", "<i><b>Sarebbe</b> opportuno distinguere due fasi.</i>")]
    mosse = [("aprire", "<i>Buongiorno a tutti. <b>Vorrei</b> innanzitutto ringraziare…</i>"),
             ("annunciare", "<i><b>Vorrei soffermarmi su</b> tre punti.</i>"),
             ("passare avanti", "<i><b>Passerei</b> ora <b>al</b> secondo punto.</i>"),
             ("mostrare", "<i><b>Come potete vedere</b> in questa diapositiva…</i>"),
             ("rispondere", "<i>La ringrazio per la domanda. <b>Direi</b> che…</i>"),
             ("chiudere", "<i><b>Per concludere</b>, vorrei ricordare che…</i>")]
    reg = [("Voglio parlare del tetto.", "Vorrei soffermarmi sul tetto."),
           ("Adesso vi faccio vedere…", "Ora mi piacerebbe mostrarvi…"),
           ("Secondo me è così.", "Direi che le cose stanno così."),
           ("Ho finito. Domande?", "Concluderei qui. Ci sono domande?")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il registro formale", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>In pubblico il <b>condizionale</b> rende la frase più <b>cortese e prudente</b>: <i>voglio dire una cosa</i> → <i><b>Vorrei</b> fare un'osservazione.</i> Non esprime un'ipotesi: è un modo di <b>attenuare</b>.</div>
{_h("1. LE FORME DI ATTENUAZIONE")}
{_tbl(["verbo", "forma", "esempio"], forme, "7.2pt", ["22mm", "36mm", None])}
{_h("2. LE MOSSE DI UNA RELAZIONE")}
{_tbl(["per…", "si dice"], mosse, "7.2pt", ["34mm", None])}
{_h("3. DAL PARLATO AL FORMALE")}
{_tbl(["tra amici", "al convegno"], reg, "7.2pt", ["58mm", None])}
<p class="small" style="margin:.8mm 0">Con il pubblico: <b>voi</b> (<i>come potete vedere</i>). Con una sola persona che fa una domanda: <b>Lei</b> (<i>La ringrazio</i>). Per un rimpianto cortese: <i><b>avrei voluto</b> mostrarvi di più</i>.</p>
{_dont([("Voglio falar… / Vou parlare…", "<b>Vorrei</b> parlare…"), ("Soffermarmi in questo punto", "Soffermarmi <b>su</b> questo punto"), ("La mia palestra di oggi", "La mia <b>relazione</b> di oggi"), ("Grazie per la sua attenzione a voi", "Grazie per <b>l'attenzione</b>")])}""",
    33, """<p>Em português também se atenua com "gostaria", "diria". Cuidado: <i>palestra</i> = academia; a palestra é <i>la relazione, la conferenza, l'intervento</i>. "Parterre/plateia" = <i>il pubblico, la platea</i>.</p>""")


def falsi_amici_b2(b):
    """B2 Indipendenza 35: falsi amici avanzati e collocazioni."""
    amici = [("attualmente", "adesso, oggi", "in realtà, in effetti"),
             ("pretendere", "esigere", "avere intenzione di"),
             ("morbido", "soffice, non duro", "morboso"),
             ("fermare", "bloccare un movimento", "chiudere"),
             ("firmare", "scrivere il proprio nome", "chiudere con fermezza"),
             ("squisito", "buonissimo", "strano"),
             ("l'officina", "dove si riparano le auto", "il laboratorio artigianale: la bottega"),
             ("salire", "andare su", "uscire")]
    coll = [("fare", "<i>una domanda · una foto · colazione · una figuraccia</i>"),
            ("prendere", "<i>una decisione · un caffè · in giro (qualcuno)</i>"),
            ("dare", "<i>un esame · una mano · fastidio · del tu</i>"),
            ("correre", "<i>un rischio · il pericolo</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: falsi amici e collocazioni", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Un <b>falso amico</b> somiglia a una parola portoghese ma vuol dire un'altra cosa. Una <b>collocazione</b> è una coppia di parole che va insieme per abitudine: <i><b>fare</b> una domanda</i>.</div>
{_h("1. PAROLE CHE INGANNANO")}
{_tbl(["parola", "in italiano vuol dire", "non vuol dire"], amici, "7.4pt", ["30mm", "58mm", None])}
{_h("2. VERBI CHE VANNO INSIEME")}
{_tbl(["verbo", "con che cosa"], coll, "7.4pt", ["30mm", None])}
<p class="small" style="margin:.8mm 0">Per dire un'intenzione: <i><b>ho intenzione di</b> partire · <b>conto di</b> partire · <b>vorrei</b> partire</i>. Per correggere un'idea: <i><b>in realtà</b>…</i></p>
{_dont([("Attualmente, non è così.", "<b>In realtà</b>, non è così."), ("Pretendo di studiare.", "<b>Ho intenzione di</b> studiare."), ("Fermo la porta.", "<b>Chiudo</b> la porta."), ("Prendere una foto", "<b>Fare</b> una foto")])}""",
    33, """<p>Em português: <i>attualmente</i> = atualmente (nunca "na verdade"); <i>pretendere</i> = exigir; <i>morbido</i> = macio; <i>fermare</i> = parar; <i>firmare</i> = assinar; <i>squisito</i> = delicioso; <i>officina</i> = oficina mecânica; <i>salire</i> = subir.</p>""")


def discorso_indiretto_b2(b):
    """B2 Indipendenza 36: discorso indiretto completo (tempi, deittici, imperativo, domande)."""
    tempi = [("presente", "imperfetto", "<i>«Sto bene» → disse che <b>stava</b> bene.</i>"),
             ("passato prossimo", "trapassato prossimo", "<i>«Ho cucinato» → che <b>aveva cucinato</b>.</i>"),
             ("futuro", "condizionale passato", "<i>«Verrò» → che <b>sarebbe venuta</b>.</i>"),
             ("condizionale presente", "condizionale passato", "<i>«Vorrei foto» → che <b>avrebbe voluto</b> foto.</i>"),
             ("imperativo", "di + infinito", "<i>«Copriti!» → <b>di coprirmi</b>.</i>"),
             ("domanda", "se / che cosa + congiuntivo", "<i>«Mangi?» → se <b>mangiassi</b>.</i>")]
    deit = [("oggi", "quel giorno"), ("ieri", "il giorno prima"), ("domani", "il giorno dopo"),
            ("la prossima settimana", "la settimana dopo"), ("qui / qua", "lì / là"), ("questo", "quello"),
            ("venire (da chi parla)", "andare")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il discorso indiretto", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Si <b>riferiscono</b> le parole di un altro. Se il verbo che introduce è al passato (<i>ha detto, scriveva, chiese</i>), cambiano <b>tempi, persone, tempo e luogo</b>. Se è al presente (<i>dice che…</i>), i tempi restano.</div>
{_h("1. TEMPI E MODI (verbo introduttivo al passato)")}
{_tbl(["diretto", "indiretto", "esempio"], tempi, "7.3pt", ["38mm", "44mm", None])}
{_h("2. TEMPO, LUOGO, DIMOSTRATIVI")}
{_tbl(["diretto", "indiretto"], deit, "7.3pt", ["58mm", None])}
<p class="small" style="margin:.8mm 0">L'imperfetto e il trapassato <b>non cambiano</b>. Cambiano anche persone e possessivi: <i>«il <b>tuo</b> letto» → il <b>mio</b> letto</i>.</p>
{_dont([("Ha detto che verrà (un anno fa).", "Ha detto che <b>sarebbe venuta</b>."), ("Mi ha chiesto di che mangio.", "Mi ha chiesto <b>se mangiassi</b>."), ("Ha detto per coprirmi.", "Ha detto <b>di</b> coprirmi."), ("Ha parlato che…", "Ha <b>detto</b> che…")])}""",
    33, """<p>Em português o mecanismo é parecido, com duas armadilhas: futuro no passado = <i>condizionale <b>passato</b></i> (disse que viria = <i>sarebbe venuta</i>), e "falou que" = <i>ha <b>detto</b> che</i>. Com o verbo no presente, nada muda.</p>""")


def esortativo_b2(b):
    """B2 Indipendenza 37: congiuntivo esortativo e proverbi."""
    forme = [("tu (imperativo)", "entra!", "accomodati!", "non ti disturbare"),
             ("Lei", "entri!", "si accomodi!", "non si disturbi"),
             ("lui / lei / loro", "che entri pure", "che si accomodino", "che nessuno tocchi"),
             ("noi", "entriamo!", "accomodiamoci!", "non disturbiamo")]
    fisse = [("augurio", "<i><b>Che sia</b> un anno felice! · <b>Che Dio</b> ve <b>la mandi</b> buona!</i>"),
             ("sollievo", "<i><b>Sia</b> lodato il cielo!</i>"),
             ("concessione", "<i><b>Che</b> ridano pure. · <b>Faccia</b> come crede.</i>"),
             ("ordine a terzi", "<i><b>Che aspetti</b> il suo turno!</i>")]
    prov = [("Chi la fa l'aspetti.", "chi fa uno scherzo ne riceverà uno"),
            ("Natale con i tuoi, Pasqua con chi vuoi.", "a Natale si sta in famiglia"),
            ("A caval donato non si guarda in bocca.", "un regalo non si critica"),
            ("L'appetito vien mangiando.", "più si ha, più si vuole")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: il congiuntivo esortativo", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Un <b>congiuntivo</b> da solo che <b>invita, augura o permette</b>: <i><b>Che entri</b> pure!</i> Si usa con il <b>Lei</b> e per parlare a una <b>terza persona</b> che non ascolta direttamente.</div>
{_h("1. LE FORME")}
{_tbl(["a chi", "entrare", "accomodarsi", "negativo"], forme, "7.4pt", ["38mm", "40mm", "44mm", None])}
{_h("2. FORMULE")}
{_tbl(["funzione", "esempio"], fisse, "7.4pt", ["34mm", None])}
{_h("3. PROVERBI")}
{_tbl(["proverbio", "vuol dire"], prov, "7.4pt", ["78mm", None])}
<p class="small" style="margin:.8mm 0">Con il congiuntivo i pronomi vanno <b>prima</b> del verbo (<i>si accomodi</i>); con l'imperativo di <i>tu / noi / voi</i> vanno <b>dopo</b> (<i>accomodati</i>).</p>
{_dont([("Che entra pure!", "Che <b>entri</b> pure!"), ("Accomodi-se!", "<b>Si accomodi</b>!"), ("Che è un anno felice!", "<b>Che sia</b> un anno felice!"), ("Chi fa, aspetta.", "<b>Chi la fa l'aspetti</b>.")])}""",
    33, """<p>Em português: <i>que entre!</i>, <i>que seja feliz!</i>, funciona igual. "Aqui se faz, aqui se paga" = <i>chi la fa l'aspetti</i>. "Cavalo dado não se olha os dentes" = <i>a caval donato non si guarda in bocca</i>.</p>""")


def connettivi_discorso_b2(b):
    """B2 Indipendenza 38: scrivere e pronunciare un breve discorso formale; connettivi testuali."""
    conn = [("aprire", "innanzitutto, prima di tutto", "<i><b>Innanzitutto</b>, grazie di essere qui.</i>"),
            ("aggiungere", "inoltre, in secondo luogo", "<i><b>Inoltre</b>, vorrei ringraziare le famiglie.</i>"),
            ("opporre", "tuttavia, eppure", "<i>È stato difficile; <b>tuttavia</b>, ce l'abbiamo fatta.</i>"),
            ("spiegare", "infatti, cioè", "<i>Il nome non è casuale: <b>infatti</b> un ponte unisce.</i>"),
            ("concludere", "infine, insomma, per questo", "<i><b>Infine</b>, alziamo i bicchieri.</i>")]
    parti = [("1. il saluto", "<i>Cari amici, gentili ospiti, buonasera a tutti.</i>"),
             ("2. l'occasione", "<i>Siamo qui per festeggiare…</i>"),
             ("3. i ringraziamenti", "<i>Desidero ringraziare… senza i quali…</i>"),
             ("4. il futuro", "<i>Ci auguriamo che questo sia l'inizio di…</i>"),
             ("5. il brindisi", "<i>Vi invito a brindare a…</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i connettivi del discorso", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Un <b>connettivo</b> collega le frasi e guida chi ascolta: dice se arriva un'aggiunta, un contrasto, una spiegazione o la fine.</div>
{_h("1. I CONNETTIVI")}
{_tbl(["per…", "connettivi", "esempio"], conn, "7.3pt", ["24mm", "52mm", None])}
{_h("2. LE PARTI DI UN BREVE DISCORSO")}
{_tbl(["parte", "si dice"], parti, "7.3pt", ["40mm", None])}
<p class="small" style="margin:.8mm 0"><b>Il quale / la quale</b> è più formale di <i>che</i> e si usa con le preposizioni: <i>i colleghi <b>senza i quali</b>…, la persona <b>alla quale</b> devo tutto</i>. <b>Ci auguriamo che</b> + congiuntivo.</p>
{_dont([("Primeiramente…", "<b>Innanzitutto</b>…"), ("Enfim, è stato difficile ma…", "È stato difficile; <b>tuttavia</b>…"), ("Vi convido a fare un brinde.", "Vi <b>invito a brindare</b>."), ("I colleghi senza che…", "I colleghi <b>senza i quali</b>…")])}""",
    33, """<p>Em português: "primeiramente" = <i>innanzitutto</i>; "no entanto" = <i>tuttavia</i>; "de fato" = <i>infatti</i> (não é "in fatto"). <i>Infine</i> fecha uma lista; "enfim" como "bom, resumindo" = <i>insomma</i>.</p>""")


def raccontare_argomentare_b2(b):
    """B2 Indipendenza 39: riepilogo, raccontare e argomentare."""
    racc = [("fatto concluso", "passato prossimo", "<i>Nel 2025 <b>sono arrivata</b> a Bologna.</i>"),
            ("situazione, abitudine", "imperfetto", "<i>Non <b>conoscevo</b> nessuno.</i>"),
            ("prima di un altro passato", "trapassato prossimo", "<i>Non <b>avevo</b> mai <b>vissuto</b> all'estero.</i>"),
            ("futuro nel passato", "condizionale passato", "<i>Pensavo che <b>sarei rimasta</b> un anno.</i>")]
    arg = [("tesi", "<i><b>A mio parere</b>… · <b>Sono convinta che</b> + congiuntivo</i>"),
           ("motivo", "<i><b>Infatti</b>… · <b>dato che</b>… · <b>per questo</b></i>"),
           ("obiezione", "<i><b>È vero che</b>…, <b>però</b>… · <b>Per quanto</b> + congiuntivo</i>"),
           ("ipotesi", "<i><b>Se</b> me ne <b>andassi</b>, mi <b>mancherebbe</b> tutto.</i>"),
           ("conclusione", "<i><b>Tutto sommato</b>… · <b>Ecco perché</b>…</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: raccontare e argomentare", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Un testo <b>narrativo</b> racconta che cosa è successo; un testo <b>argomentativo</b> difende un'idea. Una buona lettera fa <b>tutte e due</b> le cose: prima racconta, poi spiega una scelta.</div>
{_h("1. PER RACCONTARE: I TEMPI DEL PASSATO")}
{_tbl(["per…", "tempo", "esempio"], racc, "7.3pt", ["42mm", "38mm", None])}
{_h("2. PER ARGOMENTARE: LE MOSSE")}
{_tbl(["mossa", "si dice"], arg, "7.3pt", ["30mm", None])}
<p class="small" style="margin:.8mm 0"><b>Se</b> + congiuntivo imperfetto → condizionale presente; <b>se</b> + congiuntivo trapassato → condizionale passato: <i>se non <b>fossi venuta</b>, non <b>avrei conosciuto</b> Marco</i>.</p>
{_dont([("Se me andaria, sentirei falta.", "Se me ne <b>andassi</b>, ne <b>sentirei</b> la mancanza."), ("Sono convinta che ha ragione.", "Sono convinta che <b>abbia</b> ragione."), ("Pensavo che resterei.", "Pensavo che <b>sarei rimasta</b>."), ("Faz quatro anos que sono qui.", "<b>Sono</b> qui <b>da</b> quattro anni.")])}""",
    33, """<p>Em português: "faz quatro anos que moro" = <i>abito qui <b>da</b> quattro anni</i>; "sinto falta de Bologna" = <i>mi manca Bologna</i>. No período hipotético, nunca condicional depois de <i>se</i>.</p>""")


def quantita_ne(b):
    """A2 Ponte 37: quantità + di, ne partitivo, accordo al passato, troppo/abbastanza, lo/la vs ne."""
    q = [("peso", "un chilo · mezzo chilo · un etto (100 g) <b>di</b>", "due etti <b>di</b> parmigiano"),
         ("liquidi", "un litro · mezzo litro · una bottiglia <b>di</b>", "due bottiglie <b>di</b> vino"),
         ("contenitori", "un pacco · un barattolo · una scatola <b>di</b>", "un pacco <b>di</b> caffè"),
         ("numero", "una dozzina · un paio <b>di</b>", "una dozzina <b>di</b> uova")]
    ne = [("un numero", "Quante uova vuole? — <b>Ne</b> prendo sei."), ("una quantità", "Quanti tortellini? — <b>Ne</b> prendiamo otto etti."),
          ("molto / poco / troppo", "<b>Ne</b> mangio tanti. · <b>Ne</b> è rimasto pochissimo."), ("zero", "Il caffè? Non <b>ne</b> ho più.")]
    pp = [("ne ho comprat<b>o</b> un etto", "ne ho comprat<b>i</b> due barattoli"), ("ne ho comprat<b>a</b> una bottiglia", "ne ho comprat<b>e</b> sei (uova)")]
    cmp = [("<b>lo, la, li, le</b>", "tutta la cosa", "<i>Il vino <b>lo</b> porto io.</i>"), ("<b>ne</b>", "una parte, una quantità", "<i><b>Ne</b> compro una bottiglia.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: le quantità e il ne", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per dire <b>quanto</b>, usiamo una misura + <b>di</b> + nome. Per non ripetere il nome, usiamo <b>ne</b> prima del verbo.</div>
{_h("1. LE QUANTITÀ")}
{_tbl(["per…", "misura", "esempio"], q, "8.6pt", ["26mm", "76mm", None])}
{_h("2. NE: QUANDO?")}
{_tbl(["con…", "esempio"], ne, "8.6pt", ["44mm", None])}
{_h("3. AL PASSATO: L'ACCORDO")}
{_tbl(["singolare", "plurale"], pp, "8.6pt", ["75mm", None])}
<p class="small" style="margin:.6mm 0"><i>Molto, poco, tanto, troppo</i> davanti a un nome si accordano (<i>troppi dolci, poca farina</i>). Da soli dopo il verbo non cambiano (<i>mangio troppo</i>).</p>
{_h("4. LO O NE?")}
{_tbl(["pronome", "per…", "esempio"], cmp, "8.6pt", ["24mm", "46mm", None])}
{_dont([("Porto due.", "<b>Ne</b> porto due."), ("Un etto del formaggio.", "Un etto <b>di</b> formaggio."), ("Compro ne due.", "<b>Ne</b> compro due."),
        ("Le uova? Ne ho comprato sei.", "<b>Ne</b> ho comprat<b>e</b> sei.")])}""",
    20, """<p>Ripasso delle unità 12 e 14. Lavorare con domande veloci: <i>Quanto? Quanti? → Ne…</i></p>""")


def possessivi_famiglia(b):
    """A2 Ponte 38: possessivi con i nomi di parentela, pronomi possessivi, di chi è."""
    forms = [("io", "mio", "mia", "miei", "mie"), ("tu", "tuo", "tua", "tuoi", "tue"), ("lui / lei / Lei", "suo", "sua", "suoi", "sue"),
             ("noi", "nostro", "nostra", "nostri", "nostre"), ("voi", "vostro", "vostra", "vostri", "vostre"), ("loro", "loro", "loro", "loro", "loro")]
    fam = [("singolare, senza aggettivo", "<b>senza</b> articolo", "<i>mia madre · tuo padre · sua figlia</i>"),
           ("plurale", "<b>con</b> l'articolo", "<i><b>le</b> mie zie · <b>i</b> miei genitori</i>"),
           ("con <b>loro</b>", "<b>con</b> l'articolo", "<i><b>il</b> loro figlio</i>"),
           ("con aggettivo o diminutivo", "<b>con</b> l'articolo", "<i><b>la</b> mia zia preferita · <b>la</b> mia sorellina</i>"),
           ("mamma, papà", "tutti e due", "<i>mia mamma</i> · <i>la mia mamma</i>")]
    pro = [("La tua famiglia è grande. <b>La mia</b> è piccola.", "= la mia famiglia"), ("È il mio bicchiere o <b>il tuo</b>?", "= il tuo bicchiere"),
           ("<b>I miei</b> vengono in primavera.", "= i miei genitori"), ("Di chi è? — È <b>mio</b>. / È <b>il mio</b>.", "a chi appartiene / quale")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: i possessivi e la famiglia", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Il possessivo si accorda con <b>la cosa</b>, non con la persona: <i>suo padre</i> (di lui o di lei), <i>sua madre</i>. Da solo, con l'articolo, sostituisce il nome: <i>il mio, la tua</i>.</div>
{_h("1. LE FORME")}
{_tbl(["persona", "m. sing.", "f. sing.", "m. plur.", "f. plur."], forms, "8.4pt", ["30mm", None, None, None, None])}
{_h("2. CON LA FAMIGLIA: ARTICOLO SÌ O NO?")}
{_tbl(["quando", "articolo", "esempio"], fam, "8.4pt", ["48mm", "32mm", None])}
{_h("3. SENZA IL NOME: I PRONOMI")}
{_tbl(["esempio", "significa"], pro, "8.4pt", ["110mm", None])}
{_dont([("La mia madre è qui.", "<b>Mia</b> madre è qui."), ("Mie zie sono brasiliane.", "<b>Le</b> mie zie."), ("Loro figlio.", "<b>Il</b> loro figlio."),
        ("Sua famiglia è grande, Júlia.", "<b>La tua</b> famiglia è grande.")])}""",
    20, """<p>Il brasiliano dice <i>sua mãe</i> parlando con <i>você</i>: in italiano, con il <i>tu</i>, è <b>tua</b> madre; <i>sua</i> è di lui, di lei o (con la maiuscola) del <i>Lei</i>.</p>""")


def imperativo_negativo(b):
    """A2 Ponte 39: imperativo negativo (tu, noi, voi, Lei) e posizione dei pronomi (ripasso di 04 e 08)."""
    forms = [("tu", "<b>non + infinito</b>", "Non <b>toccare</b>! Non <b>correre</b>! Non <b>uscire</b>!"),
             ("noi", "non + forma in -iamo", "Non <b>litighiamo</b>!"),
             ("voi", "non + imperativo voi", "Non <b>aprite</b> il forno!"),
             ("Lei", "non + imperativo Lei", "Non <b>si preoccupi</b>! Non <b>tocchi</b>!")]
    pro = [("tu", "Non <b>lo</b> toccare!", "Non toccar<b>lo</b>!"), ("noi", "Non <b>lo</b> facciamo!", "Non facciamo<b>lo</b>!"),
           ("voi", "Non <b>vi</b> muovete!", "Non muovete<b>vi</b>!"), ("Lei", "Non <b>si</b> preoccupi!", "(solo prima)")]
    fix = [("essere", "Non <b>essere</b> timido!", "Non <b>siate</b> timidi!"), ("avere", "Non <b>avere</b> paura!", "Non <b>abbiate</b> paura!"),
           ("andare · fare", "Non andare! Non fare così!", "Non andate! Non fate così!"), ("stare", "Non stare lì!", "Non state lì!")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: l'imperativo negativo", "")}
<div class="box" style="margin-top:0"><h4>A CHE COSA SERVE?</h4>Per <b>proibire</b> e per dare un consiglio su che cosa <b>non</b> fare: <i>Non toccare! Non ti preoccupare!</i></div>
{_h("1. LE FORME")}
{_tbl(["persona", "come si forma", "esempio"], forms, "8.6pt", ["18mm", "55mm", None])}
{_h("2. I PRONOMI: DUE POSIZIONI, STESSO SIGNIFICATO")}
{_tbl(["persona", "prima", "dopo (attaccato)"], pro, "8.6pt", ["18mm", "75mm", None])}
<p class="small" style="margin:.6mm 0">Con l'infinito attaccato cade la <b>e</b>: <i>toccare + lo → toccarlo · preoccupare + ti → preoccuparti</i>.</p>
{_h("3. I VERBI DA RICORDARE")}
{_tbl(["verbo", "tu", "voi"], fix, "8.6pt", ["28mm", None, None])}
<p class="small" style="margin:.6mm 0">Sui cartelli si usa spesso l'infinito per tutti: <i>Non fumare. Non parlare al conducente.</i></p>
{_dont([("Non tocca!", "Non <b>toccare</b>!"), ("Non faz così!", "Non <b>fare</b> così!"), ("Non preoccupa!", "Non <b>ti preoccupare</b>!"),
        ("Ragazzi, non toccare!", "Ragazzi, non <b>toccate</b>!")])}""",
    20, """<p>Ripasso delle unità 04 e 08. In portoghese <i>não toca, não mexe</i>: per questo lo studente dice <i>non tocca!</i></p>""")


def avverbi_mente(b):
    """A2 Ponte 40: avverbi in -mente, avverbi irregolari, posizione nella frase."""
    forms = [("aggettivo in -o", "lent<b>o</b> → lent<b>a</b> + mente", "lentamente · veramente · sicuramente"),
             ("aggettivo in -e", "veloce + mente", "velocemente · semplicemente"),
             ("in -le, -re", "cade la <b>e</b>", "facile → <b>facilmente</b> · regolare → <b>regolarmente</b>"),
             ("senza -mente", "forma propria", "buono → <b>bene</b> · cattivo → <b>male</b> · <b>piano</b>, <b>forte</b>, <b>presto</b>, <b>tardi</b>")]
    pos = [("con un verbo", "<b>dopo</b> il verbo", "<i>Camminiamo <b>lentamente</b>.</i>"),
           ("con un aggettivo o un avverbio", "<b>prima</b>", "<i>È <b>veramente</b> bello. · <b>molto</b> piano</i>"),
           ("già, mai, sempre, ancora, appena", "tra ausiliare e participio", "<i>Ha <b>già</b> smesso. · Non ho <b>mai</b> visto la neve.</i>"),
           ("su tutta la frase", "spesso all'<b>inizio</b>", "<i><b>Probabilmente</b> nevica tutta la notte.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: gli avverbi e l'ordine della frase", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>L'avverbio dice <b>come</b>, <b>quando</b> o <b>quanto</b>. Non cambia mai: <i>lui cammina lentamente, loro camminano lentamente</i>.</div>
{_h("1. LA FORMA")}
{_tbl(["partenza", "regola", "esempi"], forms, "8.6pt", ["34mm", "52mm", None])}
{_h("2. LA POSIZIONE")}
{_tbl(["quando", "dove va", "esempio"], pos, "8.6pt", ["52mm", "40mm", None])}
<p class="small" style="margin:.6mm 0">Ripetere rende più forte: <i><b>piano piano</b></i> (a poco a poco, con calma) · <i><b>quasi quasi</b></i> (forse lo faccio).</p>
{_h("3. AGGETTIVO O AVVERBIO?")}
{_tbl(["aggettivo (cambia)", "avverbio (non cambia)"], [("Una neve <b>lenta</b>.", "La neve scende <b>lentamente</b>."), ("È un <b>buon</b> caffè.", "Il caffè è fatto <b>bene</b>."), ("Ho <b>molti</b> guanti.", "Sono <b>molto</b> caldi.")], "8.6pt", ["80mm", None])}
{_dont([("Cammina lentomente.", "Cammina <b>lentamente</b>."), ("Facilemente.", "<b>Facilmente</b>."), ("Parli molto buono.", "Parli molto <b>bene</b>."),
        ("Ho visto mai la neve.", "Non ho <b>mai</b> visto la neve.")])}""",
    20, """<p>In portoghese <i>lentamente</i> e <i>rapidamente</i> sono uguali: il rischio sta in <i>-le / -re</i> (<i>facilmente</i>, non <i>facilemente</i>).</p>""")


def riflessivi_modali(b):
    """A2 Ponte 41: riflessivi con i modali al passato prossimo; essere o avere con cominciare, iniziare, finire."""
    forms = [("io", "<b>mi sono</b> dovuto/a alzare", "<b>ho</b> dovuto alzar<b>mi</b>"),
             ("tu", "<b>ti sei</b> dovuto/a alzare", "<b>hai</b> dovuto alzar<b>ti</b>"),
             ("lui / lei / Lei", "<b>si è</b> dovuto/a alzare", "<b>ha</b> dovuto alzar<b>si</b>"),
             ("noi", "<b>ci siamo</b> dovuti/e alzare", "<b>abbiamo</b> dovuto alzar<b>ci</b>"),
             ("voi", "<b>vi siete</b> dovuti/e alzare", "<b>avete</b> dovuto alzar<b>vi</b>"),
             ("loro", "<b>si sono</b> dovuti/e alzare", "<b>hanno</b> dovuto alzar<b>si</b>")]
    cf = [("<b>avere</b>", "qualcuno fa l'azione: + oggetto, o + <i>a / di</i> + infinito", "<i><b>Ho</b> cominciato la lezione. · <b>Ho</b> iniziato <b>a</b> cucinare. · <b>Ho</b> finito <b>di</b> lavorare.</i>"),
          ("<b>essere</b>", "la cosa comincia o finisce: non c'è un oggetto; il participio si accorda", "<i>La festa <b>è</b> cominciata. · Il film <b>è</b> iniziato tardi. · Le vacanze <b>sono</b> finite.</i>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: riflessivi e modali al passato", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Con <i>dovere, potere, volere</i> + un verbo riflessivo ci sono <b>due forme</b> con lo <b>stesso significato</b>. Cambia il posto del pronome e, con il posto, l'ausiliare.</div>
{_h("1. LE DUE FORME")}
{_tbl(["", "pronome prima → essere", "pronome dopo → avere"], forms, "8.6pt", ["30mm", None, "68mm"])}
<p class="small" style="margin:.6mm 0">Lo stesso con <i>potere</i> e <i>volere</i>: <i>Non mi sono potuta lavare = Non ho potuto lavarmi.</i> · <i>Si è voluto riposare = Ha voluto riposarsi.</i></p>
{_h("2. COMINCIARE, INIZIARE, FINIRE")}
{_tbl(["ausiliare", "quando", "esempi"], cf, "8.6pt", ["22mm", "56mm", None])}
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.6pt;margin-top:1mm"><b>La prova:</b> <i>Che cosa?</i> Se c'è una risposta (<i>ho finito la torta</i>) → <b>avere</b>. Se è la cosa stessa che finisce (<i>la torta è finita</i>: non ce n'è più) → <b>essere</b>.</div>
{_dont([("Ho dovuto mi vestire.", "Ho dovuto vestir<b>mi</b>."), ("Mi ho dovuto vestire.", "Mi <b>sono</b> dovuto vestire."),
        ("Ci siamo dovuto alzare.", "Ci siamo dovut<b>i</b> alzare."), ("Il film ha finito.", "Il film <b>è</b> finito.")])}""",
    20, """<p>In portoghese <i>tive que me levantar</i> usa sempre <i>ter</i>: far ripetere le due forme in coppia (<i>mi sono dovuto / ho dovuto -mi</i>) finché diventano automatiche.</p>""")


def preposizioni_auguri(b):
    """A2 Ponte 42: preposizioni articolate (sintesi), non solo... ma anche, formule di auguri."""
    tab = [("<b>di</b>", "del", "dello", "della", "dell'", "dei", "degli", "delle"),
           ("<b>a</b>", "al", "allo", "alla", "all'", "ai", "agli", "alle"),
           ("<b>da</b>", "dal", "dallo", "dalla", "dall'", "dai", "dagli", "dalle"),
           ("<b>in</b>", "nel", "nello", "nella", "nell'", "nei", "negli", "nelle"),
           ("<b>su</b>", "sul", "sullo", "sulla", "sull'", "sui", "sugli", "sulle")]
    uso = [("<b>di</b>: di chi, di che cosa", "<i>la ricetta <b>della</b> nonna · la foto <b>del</b> parco</i>"),
           ("<b>a</b>: dove, a chi, a che ora", "<i><b>al</b> mare · un regalo <b>agli</b> amici · <b>all'</b>una</i>"),
           ("<b>da</b>: da dove, da chi, dalla persona", "<i>torno <b>dal</b> lavoro · vado <b>dal</b> medico</i>"),
           ("<b>in</b>: dentro", "<i><b>nel</b> frigorifero · <b>nella</b> borsa</i> (ma: <i>in cucina, in centro, in ufficio</i>)"),
           ("<b>su</b>: sopra, su un argomento", "<i><b>sul</b> tavolo · un libro <b>sulla</b> fotografia</i>")]
    aug = [("compleanno", "Tanti auguri! · Buon compleanno! · Cento di questi giorni!"), ("feste", "Buon Natale! · Buone feste! · Buon anno!"),
           ("brindisi", "Cin cin! · Alla salute!"), ("un successo", "Complimenti! · Congratulazioni!")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: le preposizioni articolate", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Le preposizioni <i>di, a, da, in, su</i> si uniscono all'articolo determinativo. <i>Con, per, tra</i> restano separate: <i>con il nonno, per la festa</i>.</div>
{_h("1. LA TABELLA")}
{_tbl(["", "il", "lo", "la", "l'", "i", "gli", "le"], tab, "8.6pt", ["14mm"] + [None] * 7)}
{_h("2. QUANDO SI USANO")}
{_tbl(["preposizione", "esempi"], uso, "8.6pt", ["62mm", None])}
<p class="small" style="margin:.6mm 0">Con i parenti al singolare niente articolo: <i>il regalo <b>di</b> mia sorella</i> (ma <i><b>delle</b> mie sorelle</i>).</p>
{_h("3. NON SOLO… MA ANCHE")}
<p class="small" style="margin:.6mm 0"><i>È <b>non solo</b> bello, <b>ma anche</b> utile. · <b>Non solo</b> cucina, <b>ma</b> fa <b>anche</b> foto.</i></p>
{_h("4. GLI AUGURI")}
{_tbl(["occasione", "che cosa dire"], aug, "8.6pt", ["32mm", None])}
{_dont([("Vado in il parco.", "Vado <b>al</b> / <b>nel</b> parco."), ("La festa di il nonno.", "La festa <b>del</b> nonno."), ("Vado al medico.", "Vado <b>dal</b> medico.")])}""",
    20, """<p>Il portoghese ha già le contrazioni (<i>do, no, ao</i>): usare il confronto, ma insistere su <i>dal</i> (= <i>no médico</i>) e <i>sul</i>.</p>""")


def programmi_futuro(b):
    """A2 Ponte 44: presente per il futuro, futuro semplice, stare per (sintesi)."""
    tre = [("<b>presente</b>", "un programma deciso, con un orario o un giorno", "<i>Sabato <b>parto</b> alle nove. · Stasera <b>ceniamo</b> fuori.</i>"),
           ("<b>futuro</b>", "previsioni, progetti, promesse, supposizioni", "<i><b>Farà</b> freddo. · <b>Studierò</b> di più. · <b>Saranno</b> le dieci.</i>"),
           ("<b>stare per</b> + infinito", "tra pochissimo, subito", "<i>Il film <b>sta per</b> cominciare. · <b>Sto per</b> uscire.</i>")]
    reg = [("parl<b>are</b>", "parlerò, parlerai, parlerà, parleremo, parlerete, parleranno"), ("prend<b>ere</b>", "prenderò, prenderai, prenderà…"),
           ("part<b>ire</b>", "partirò, partirai, partirà…")]
    irr = [("essere → <b>sarò</b>", "avere → <b>avrò</b>", "fare → <b>farò</b>", "andare → <b>andrò</b>"),
           ("venire → <b>verrò</b>", "vedere → <b>vedrò</b>", "volere → <b>vorrò</b>", "dovere → <b>dovrò</b>"),
           ("potere → <b>potrò</b>", "stare → <b>starò</b>", "dare → <b>darò</b>", "sapere → <b>saprò</b>")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: tre modi per parlare del futuro", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>In italiano il futuro non si dice solo con il futuro. Si sceglie secondo <b>quanto è deciso</b> e <b>quanto è vicino</b>.</div>
{_h("1. QUALE FORMA?")}
{_tbl(["forma", "quando", "esempi"], tre, "8.6pt", ["34mm", "52mm", None])}
{_h("2. IL FUTURO REGOLARE")}
{_tbl(["infinito", "forme"], reg, "8.6pt", ["28mm", None])}
<p class="small" style="margin:.6mm 0">I verbi in <i>-are</i> cambiano la <i>a</i> in <i>e</i>. <i>-care, -gare</i>: <i>giocherò, pagherò</i>. <i>-ciare, -giare</i>: <i>comincerò, mangerò</i>.</p>
{_h("3. I VERBI IRREGOLARI")}
{_tbl(["", "", "", ""], irr, "8.6pt", [None] * 4)}
<p class="small" style="margin:.6mm 0">Le parole del tempo: <i>stasera · domani · dopodomani · sabato prossimo · tra due giorni · l'anno prossimo</i>.</p>
{_dont([("Vado a comprare un'auto l'anno prossimo.", "<b>Comprerò</b> un'auto."), ("Sto a uscire.", "Sto <b>per</b> uscire."), ("Mangiarò.", "<b>Mangerò</b>."), ("In due giorni parto.", "<b>Tra</b> due giorni parto.")])}""",
    20, """<p>Ripasso delle unità 07 e 15. In portoghese <i>vou fazer</i> è la forma più usata: è la fonte principale dell'errore <i>vado a fare</i>.</p>""")


def durata_da_fa(b):
    """A2 Ponte 45: da quanto tempo, da quando, da, fa."""
    uso = [("<b>da</b> + periodo / data", "un'azione cominciata prima e che <b>continua</b>", "<i>Abito qui <b>da</b> due anni. · Studio <b>da</b> ottobre.</i>"),
           ("<b>da quando</b> + frase", "il momento in cui è cominciata", "<i>Lavoro lì <b>da quando</b> ho finito l'università.</i>"),
           ("periodo + <b>fa</b>", "un fatto <b>concluso</b> nel passato", "<i>Sono arrivata due anni <b>fa</b>.</i>")]
    dom = [("<b>Da quanto tempo</b> studi?", "Da sei mesi."), ("<b>Da quando</b> studi?", "Da giugno. · Da quando sono in Italia."),
           ("<b>Quanto tempo fa</b> sei arrivato? · <b>Quando</b> sei arrivato?", "Un mese fa.")]
    prep = [("<b>da</b>", "da lunedì · da maggio · da ieri · da un'ora · da tanto tempo"),
            ("<b>dal / dalla / dall'</b>", "dal 2025 · dal 2 gennaio · dalla settimana scorsa · dall'anno scorso")]
    b.page(f"""{b.sec("+", "Riferimento grammaticale: da, da quando, fa", "")}
<div class="box" style="margin-top:0"><h4>CHE COS'È?</h4>Per parlare del tempo si guarda se l'azione <b>continua ancora</b> (presente + <i>da</i>) o è <b>finita</b> (passato prossimo + <i>fa</i>).</div>
{_h("1. QUALE ESPRESSIONE?")}
{_tbl(["forma", "che cosa indica", "esempi"], uso, "8.6pt", ["40mm", "50mm", None])}
{_h("2. LE DOMANDE E LE RISPOSTE")}
{_tbl(["domanda", "risposta"], dom, "8.6pt", ["92mm", None])}
{_h("3. DA O DAL?")}
{_tbl(["", "esempi"], prep, "8.6pt", ["34mm", None])}
<p class="small" style="margin:.8mm 0">Con la negazione: <i>Non gioco <b>da</b> tre anni.</i> (= l'ultima volta è stata tre anni <b>fa</b>: <i>Ho smesso tre anni fa.</i>)<br>Il saluto <i><b>Da quanto tempo!</b></i> si usa quando si rivede qualcuno dopo molto.</p>
{_dont([("Studio italiano fa un anno.", "Studio italiano <b>da</b> un anno."), ("Ho abitato qui da due anni. (e abito ancora)", "<b>Abito</b> qui da due anni."), ("Sono arrivato da un mese fa.", "Sono arrivato un mese <b>fa</b>."), ("Desde che sono qui…", "<b>Da quando</b> sono qui…")])}""",
    20, """<p>In portoghese <i>há</i> e <i>faz</i> servono per tutti e due i casi: in italiano <b>da</b> (continua) e <b>fa</b> (finito) non si scambiano.</p>""")
