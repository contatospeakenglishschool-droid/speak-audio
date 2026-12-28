# Speak! Ponte A2 - Ripasso 5 (Unità 37-42), tutto in italiano - shared engine + Italian layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
_se.SERIES = "Ponte"
setup(band="A2 · RIPASSO 5", audio_json=os.path.join(HERE, "audio_it-a2-ripasso-5.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")

PHOTOS = [("A", "i tortellini", "Unità 37"), ("B", "la nonna", "Unità 38"), ("C", "il grembiule", "Unità 39"), ("D", "il pupazzo di neve", "Unità 40"),
          ("E", "la sveglia", "Unità 41"), ("F", "la torta", "Unità 41"), ("G", "il mazzo di fiori", "Unità 42"), ("H", "lo spumante", "Unità 42")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["it-a2-ripasso-5"]
NAMES = {"Narrator": "Narratore"}
def lines(k):
    return [(NAMES.get(n, n), t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S43 = lines("R5.1 Conversazione"), lines("R5.3 Dialoghi")
DETT = [x.split(": ", 1)[1] for x in _r["R5.2 Dettato"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def fill(s, ans, w="14mm"):
        parts = s.split("___")
        return "".join(p + (A(ans[i], f"min-width:{w}") if i < len(ans) else "") for i, p in enumerate(parts))
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Page 1
    cover = cover_html(T, "LIVELLO A2 · RIPASSO 5", "Ripasso 5", "Unità 37–42 · cena · famiglia · cucina · neve · mattina · auguri",
                       [("SAI FARE", "controllare che cosa hai imparato nelle unità 37–42"),
                        ("LINGUA", "ne ho due · mia zia, le mie zie · non toccare! · lentamente · mi sono dovuta alzare · nel, sul, dalla"),
                        ("PRONUNCIA", "dettato di frasi · sulle scale e al bar")])
    b.page(f"""{sec(1, "Riscaldamento: memoria fotografica", "5 min")}
{sub("A", "Scrivi la parola sotto la foto. Poi di' una frase con la parola.", "5 min")}
<div class="bank">il grembiule · il mazzo di fiori · la nonna · il pupazzo di neve · lo spumante · la sveglia · la torta · i tortellini</div>
{photo_grid(T, PHOTOS)}""",
    30, """<p>Le foto vengono dalle unità 37–42, in ordine. Chiedere una frase con la grammatica dell'unità: <i>I tortellini? Ne compriamo otto etti (37). Mia nonna ha… (38). Non sporcare il grembiule! (39). Lo facciamo velocemente (40). Mi sono dovuta svegliare presto (41). La torta è sul tavolo (41). I fiori sono nel vaso (42).</i></p>""", cover=cover)

    b.extra("Panoramica del ripasso · 55 min", """
<table><tr><th>Fase</th><th>Tempo</th><th>Unità</th><th>Pagina</th></tr>
<tr><td>1 Riscaldamento: memoria fotografica</td><td>5 min</td><td>37–42</td><td>1</td></tr>
<tr><td>2 Ascolto: la videochiamata con Camila</td><td>10 min</td><td>37–42</td><td>2</td></tr>
<tr><td>3 Grammatica: ne, possessivi, imperativo negativo</td><td>10 min</td><td>37–39</td><td>3</td></tr>
<tr><td>4 Grammatica: avverbi, riflessivi e modali, preposizioni</td><td>10 min</td><td>40–42</td><td>4</td></tr>
<tr><td>5 Lessico</td><td>7 min</td><td>37–42</td><td>5</td></tr>
<tr><td>6 Dettato e italiano sociale</td><td>8 min</td><td>37–42</td><td>6</td></tr>
<tr><td>7 Riflessione e compiti</td><td>5 min</td><td>37–42</td><td>7</td></tr></table>
<div class="box"><h4>COME FUNZIONA QUESTA GUIDA</h4>Ogni pagina è uguale alla pagina del Libro dello studente con lo stesso numero. Le tue note sono nel <b>riquadro giallo</b>.
<span class="red">Le soluzioni in rosso</span> non sono nel libro dello studente. È un ripasso: non spiegare tutto di nuovo. Il ripasso non ha la pagina di riferimento grammaticale: se serve, tornare alla pagina 4 dell'unità.</div>
<div class="box sand"><h4>LA STORIA FINORA</h4>Dicembre: Camila è a Recife. La spesa per la vigilia dalla signora Rossi (37); la videochiamata con la famiglia di Júlia (38); il pranzo di Natale e il dito bruciato (39); la neve in Piazza Maggiore (40); la mattina di corsa per il compleanno di Franco (41); la festa a sorpresa con i regali (42). Oggi, lunedì 28: Júlia e Bruno raccontano tutto a Camila.</div>
<div class="box"><h4>I 5 ERRORI DA CONTROLLARE</h4>1. <i>Ho due</i> → <b>Ne ho due</b> 2. <i>La mia zia</i> → <b>Mia zia</b> 3. <i>Non tocca!</i> → <b>Non toccare!</b> 4. <i>Ho dovuto mi alzare</i> → <b>Ho dovuto alzarmi</b> 5. <i>Su il tavolo</i> → <b>Sul tavolo</b></div>
<div class="box"><h4>AUDIO</h4>Traccia R5.1 Conversazione (lenta e naturale) · Traccia R5.2 Dettato di frasi · Traccia R5.3 Due dialoghi</div>""")

    # Page 2
    topics = [("la vigilia", True), ("il dito di Júlia", True), ("la neve", True), ("Pietro", True), ("il compleanno di Franco", True),
              ("i regali", True), ("il regalo di Camila", True), ("il lavoro di Marco", False)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Júlia e Bruno hanno ancora dei tortellini.", "V"), ("A Natale hanno pranzato al ristorante.", "F: dalla signora Rossi."),
          ("Júlia si è bruciata un dito.", "V"), ("Hanno camminato velocemente in piazza.", "F: lentamente."),
          ("Pietro ha mandato una foto a Camila.", "V"), ("Júlia si è dovuta alzare alle sette.", "V"),
          ("Franco ha mangiato una sola fetta di torta.", "F: tre fette."), ("Camila ha già dato il suo regalo.", "F: è nella valigia.")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Ascolto: la videochiamata", "10 min")}
<p>Lunedì 28 dicembre. Júlia e Bruno fanno una videochiamata a Camila, che è a Recife.</p>
{audiocard(["R5.1 · SLOW", "R5.1 · NATURAL"])}
{sub("A", "Ascolta. Di che cosa parlano? Segna (✓) sette argomenti. Un argomento è in più.", "3 min", "R5.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.", "5 min", "R5.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Trova nella conversazione un esempio di…", "2 min")}
<table style="table-layout:fixed"><tr><td>ne</td><td>{R("Ne abbiamo ancora! · Ne ha mangiate tre fette.")}</td></tr>
<tr><td>imperativo negativo</td><td>{R("Non toccare la pentola! · Non dirmi che cos'è!")}</td></tr><tr><td>avverbio</td><td>{R("lentamente · abbastanza · spesso")}</td></tr>
<tr><td>riflessivo</td><td>{R("si è bruciata · mi sono dovuta alzare")}</td></tr><tr><td>preposizione articolata</td><td>{R("dalla signora Rossi · della piazza · nella valigia")}</td></tr></table>""",
    24, """<p>A: argomento in più = <span class="red">il lavoro di Marco</span>. B: lo studente corregge a voce.</p>""")

    # Page 3
    ne = [("Quante uova compri? ___ compro sei.", ["Ne"]), ("Hai delle bottiglie? Sì, ___ ho due.", ["ne"]), ("Vorrei due etti ___ parmigiano.", ["di"]), ("Quante fette hai mangiato? Ne ho mangiat___ tre.", ["e"])]
    nel = "".join(f"<li>{fill(s, a, '12mm')}</li>" for s, a in ne)
    ps = [("", ["Mia zia", "La mia zia"], "Mia zia", " si chiama Regina."), ("", ["Le mie zie", "Mie zie"], "Le mie zie", " abitano a Belo Horizonte."),
          ("Questa è la mia sciarpa. E ", ["la tua", "tua"], "la tua", "?"), ("Thiago è ", ["mio cugino", "il mio cugino"], "mio cugino", ".")]
    psl = "".join(f"<li>{a}{ch(o, r)}{z}</li>" for a, o, r, z in ps)
    im = [("(toccare, tu) Non ___ la pentola!", ["toccare"]), ("(toccare, voi) Ragazzi, non ___ il dolce!", ["toccate"]),
          ("(preoccuparsi, tu) Non ___ preoccupare!", ["ti"]), ("(fare, tu) Non ___ così!", ["fare"])]
    iml = "".join(f"<li>{fill(s, a, '20mm')}</li>" for s, a in im)
    li = [("In cucina: scrivi due cose che non si devono fare.", "Non toccare il forno. Non lasciare il coltello sul tavolo."),
          ("Descrivi la tua famiglia con due possessivi.", "Mio padre lavora in banca. I miei nonni vivono al mare.")]
    lil = "".join(f'<li>{a}<div class="wline">{R(x)}</div><div class="wline"></div></li>' for a, x in li)
    b.page(f"""{sec(3, "Grammatica: unità 37–39", "10 min")}
<div class="two"><div>{sub("A", "Unità 37. Ne e quantità.", "3 min")}<ol>{nel}</ol></div>
<div>{sub("B", "Unità 38. Possessivi. Scegli.", "2 min")}<ol>{psl}</ol></div></div>
{sub("C", "Unità 39. L'imperativo negativo.", "2 min")}<ol>{iml}</ol>
{sub("D", "Unità 38 e 39. Scrivi.", "3 min")}<ol>{lil}</ol>""",
    26, """<ol><li>A: con <i>ne</i> il participio si accorda (<i>fette → mangiate</i>). B: parente al singolare senza articolo; al plurale con articolo.</li>
<li>C: con <i>tu</i>: <i>non</i> + infinito; con <i>voi</i>: come l'imperativo affermativo.</li></ol>""")

    # Page 4
    av = [("lento → ___", ["lentamente"]), ("facile → ___", ["facilmente"]), ("buono → Parla ___.", ["bene"]), ("Non ho ___ visto la neve. (nunca)", ["mai"])]
    avl = "".join(f"<li>{fill(s, a, '24mm')}</li>" for s, a in av)
    rf = [("Júlia ___ è dovuta alzare presto.", ["si"]), ("Bruno ha dovuto vestir___ in fretta.", ["si"]), ("La festa ___ cominciata all'una.", ["è"]), ("___ finito di cucinare. (io, avere)", ["Ho"])]
    rfl = "".join(f"<li>{fill(s, a, '12mm')}</li>" for s, a in rf)
    pr = [("La torta è ___ tavolo. (su)", ["sul"]), ("Il ghiaccio è ___ frigorifero. (in)", ["nel"]), ("Andiamo ___ signora Rossi. (da)", ["dalla"]), ("È il compleanno ___ zio di Marta. (di)", ["dello"])]
    prl = "".join(f"<li>{fill(s, a, '16mm')}</li>" for s, a in pr)
    mk = [("Ho due (bottiglie).", "Ne ho due."), ("La mia nonna si chiama Teresa.", "Mia nonna si chiama Teresa."), ("Non tocca!", "Non toccare!"),
          ("Ho dovuto mi alzare.", "Ho dovuto alzarmi."), ("La lezione ha cominciato.", "La lezione è cominciata."), ("I fiori sono in il vaso.", "I fiori sono nel vaso.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammatica: unità 40–42", "10 min")}
<div class="two"><div>{sub("A", "Unità 40. Avverbi.", "2 min")}<ol>{avl}</ol></div>
<div>{sub("B", "Unità 41. Riflessivi e ausiliari.", "2 min")}<ol>{rfl}</ol></div></div>
<div class="two"><div>{sub("C", "Unità 42. Preposizioni articolate.", "2 min")}<ol>{prl}</ol></div>
<div>{sub("D", "Unità 42. Unisci con non solo… ma anche.", "1 min")}<p>Franco riceve un libro e una foto.</p><div class="wline">{R("Franco riceve non solo un libro, ma anche una foto.")}</div></div></div>
{sub("E", "Unità 37–42. Correggi gli errori.", "3 min")}
<ol>{mkl}</ol>""",
    26, """<ol><li>A: <i>-le</i> perde la <i>e</i>. B: con il pronome prima si usa <i>essere</i>, con il pronome dopo l'infinito <i>avere</i>.</li>
<li>C: <i>di + lo = dello</i> (<i>zio</i> comincia con <i>z</i>).</li></ol>""")

    # Page 5
    cats = [("La cucina", "il brodo · il mestolo · il tagliere"), ("La famiglia", "il nonno · le sorelle · la coppia"),
            ("L'inverno", "i guanti · il ghiaccio · il camino"), ("La festa", "il brindisi · i cioccolatini · il regalo")]
    cth = "".join(f"<th>{c}</th>" for c, _ in cats)
    ctd = "".join(f"<td style='height:15mm;vertical-align:top'>{R(w) if T else ''}</td>" for _, w in cats)
    wb = [("cucinare", "la cucina"), ("nevicare", "la nevicata"), ("brindare", "il brindisi"), ("regalare", "il regalo"), ("svegliarsi", "la sveglia"), ("invitare", "l'invito")]
    wbl = [f'<li value="{i+1}">{v} → {A(n, "min-width:26mm")}</li>' for i, (v, n) in enumerate(wb)]
    df = [("Qui cuociono i tortellini:", "il brodo"), ("La sorella di mio padre:", "mia zia"), ("Si mettono sulle mani quando fa freddo:", "i guanti"),
          ("Il vino con le bollicine:", "lo spumante")]
    dfl = "".join(f"<li>{a} {A(x, 'min-width:24mm')}</li>" for a, x in df)
    od = [("mia zia · mio padre · mia nonna · le mie sorelle", "le mie sorelle (plurale: con l'articolo)"), ("lentamente · facilmente · bene · lento", "lento (aggettivo)"),
          ("del · sul · nel · con", "con (non si unisce)")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Lessico", "7 min")}
{sub("A", "Unità 37–42. Metti le parole nella colonna giusta.", "2 min")}
<div class="bank" style="background:#fff">il brindisi · il brodo · il camino · i cioccolatini · la coppia · il ghiaccio · i guanti · il mestolo · il nonno · il regalo · le sorelle · il tagliere</div>
<table style="table-layout:fixed;margin:0"><tr>{cth}</tr><tr>{ctd}</tr></table>
{sub("B", "Costruisci le parole. Dal verbo al nome.", "2 min")}
{twocol(wbl, 4)}
<div class="two"><div>{sub("C", "Che cos'è?", "1 min")}<ol>{dfl}</ol></div>
<div>{sub("D", "Qual è la parola diversa?", "2 min")}<ol>{odl}</ol></div></div>""",
    20, """<p>D: chiedere sempre perché.</p>""")

    # Page 6
    dal = "".join(f'<li>{R(x.split(". ", 1)[1])}</li>' if T else '<li><div class="wline"></div></li>' for x in DETT)
    d1 = [("Signora Rossi", "Júlia, sono rimasti dei tortellini?", ""), ("Júlia", "Sì, ho ancora due etti.", "ne ho"),
          ("Signora Rossi", "Allora li mangiamo stasera. Ti ha chiamata qualcuno dal Brasile?", ""), ("Júlia", "Sì, la mia zia Regina.", "mia zia"),
          ("Signora Rossi", "Che cara! Attenta, la pentola scotta: non tocca!", "non toccare"), ("Júlia", "Grazie! Aspetti, Le do i piatti.", "")]
    d2 = [("Marco", "Com'è andata la domenica?", ""), ("Bruno", "Di corsa. Júlia ha dovuto si alzare alle sette.", "si è dovuta alzare"),
          ("Marco", "E la festa?", ""), ("Bruno", "Benissimo. Ha cominciato all'una.", "È cominciata"),
          ("Marco", "E il vostro regalo?", ""), ("Bruno", "La foto è già su il comodino di Franco.", "sul")]
    def dl(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Dettato e italiano sociale", "8 min")}
{audiocard(["R5.2", "R5.3"])}
{sub("A", "Unità 37–42. Dettato. Ascolta e scrivi le frasi.", "3 min", "R5.2")}
<ol style="line-height:1.3">{dal}</ol>
{sub("B", "Unità 37–42. Ogni dialogo ha tre errori. Correggi. Poi ascolta e controlla.", "3 min", "R5.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.55"><b style="color:{TEAL}">Dialogo 1: sulle scale</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.55"><b style="color:{TEAL}">Dialogo 2: al bar</b>{dl(d2)}</div></div>
{sub("C", "Fai i dialoghi con l'insegnante. Poi cambia i dettagli: un altro cibo, un'altra festa.", "2 min")}""",
    28, """<ol><li>A: c'è una pausa dopo ogni frase. Ogni frase ripassa un'unità, dalla 37 alla 42.</li>
<li>B: dialogo 1: <i>ne ho</i> (37), <i>mia zia</i> (38), <i>non toccare</i> (39). Dialogo 2: <i>si è dovuta alzare, è cominciata</i> (41), <i>sul</i> (42). L'audio ha le versioni corrette.</li></ol>""")

    # Page 7
    cd = [("37", "So dire quantità con ne."), ("38", "So parlare della mia famiglia con i possessivi."),
          ("39", "So vietare qualcosa (non toccare!)."), ("40", "So dire come si fa una cosa."),
          ("41", "So raccontare una mattina di corsa."), ("42", "So fare gli auguri e usare le preposizioni articolate.")]
    cdr = "".join(f"<tr><td><b>Unità {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Riflessione e compiti", "5 min")}
{sub("A", "Come va? Segna una casella per ogni riga.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>In italiano…</th><th style="width:18mm">Facile!</th><th style="width:18mm">A volte</th><th style="width:18mm">Non ancora</th></tr>{cdr}</table>
{sub("B", "I miei obiettivi. Che cosa vuoi ripassare prima di continuare l'A2? Scrivi due cose.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Compiti", "1 min")}
<p><b>Le mie feste.</b> Scrivi una mail a Camila (50–75 parole) e raccontale:</p>
<ol><li>che cosa hai mangiato e quanto (<i>ne ho mangiati…</i>);</li><li>con chi eri (<i>mio…, i miei…</i>);</li><li>come è cominciata la giornata (<i>mi sono dovuto/a…</i>);</li><li>che regalo hai fatto (<i>non solo…, ma anche…</i>).</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Guardare le righe «Non ancora» e preparare un piano di ripasso personale. Prossima lezione: unità 44, <i>Che programmi hai?</i></p>""")

    b.extra("Trascrizioni audio", f"""
{sub("R5.1", "La videochiamata (lenta e naturale)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("R5.2", "Dettato (con una pausa dopo ogni frase)")}
<p>{" ".join(DETT)}</p>
{sub("R5.3", "Due dialoghi (versioni corrette)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S43)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Ponte 43 - Ripasso 5")
