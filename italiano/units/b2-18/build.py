# Speak! Indipendenza B2 - Unità 18 "Caro direttore" - formato ridotto (italiano/lean_b1.py, level="B2"), pagina 2 = LETTURA
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 18", audio_json=os.path.join(HERE, "audio_it-b2-unita-18.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-18", "18.1 Caro direttore", "18.2 Ripeti")

TEXT = """<p style="margin:0 0 1mm">Caro direttore, siamo un gruppo di residenti di un condominio del centro storico. Le scriviamo <b>dal momento che</b> la situazione nel nostro palazzo è diventata difficile: su dodici appartamenti, cinque sono ormai affittati ai turisti per pochi giorni.</p>
<p style="margin:0 0 1mm"><b>In primo luogo</b>, la vita quotidiana è cambiata: valigie sulle scale a tutte le ore, chiavi in cassette accanto al portone, vicini che cambiano ogni due giorni. <b>Inoltre</b>, <b>a fronte di</b> un aumento continuo degli affitti brevi, le famiglie e gli studenti non trovano più casa a prezzi accettabili.</p>
<p style="margin:0 0 1mm">Non siamo contro il turismo, che porta lavoro e ricchezza alla città. <b>Ciononostante</b>, crediamo che un quartiere senza residenti perda la sua anima: chiudono le botteghe, aprono negozi di souvenir. <b>D'altra parte</b>, capiamo i proprietari: un affitto turistico rende di più e dà meno pensieri.</p>
<p style="margin:0"><b>Pertanto</b> chiediamo al Comune regole chiare: un numero massimo di alloggi turistici per palazzo e più controlli. <b>Infine</b>, invitiamo i proprietari a riflettere, <b>affinché</b> il centro resti un luogo dove si vive, e non solo un posto dove si dorme. <i>Seguono le firme.</i></p>"""

C = dict(
    level="B2", words="150–200",
    reading=dict(kicker="LETTERE AL DIRETTORE · MARTEDÌ 11 LUGLIO", head="Il centro storico non è un albergo", body=TEXT),
    nn="18", title="Caro direttore", subtitle="Affitti brevi e residenti · <b>i connettivi formali</b>",
    cover=[("SAI FARE", "capire e scrivere una lettera formale con argomenti e proposte"),
           ("LINGUA", "dal momento che · ciononostante · pertanto · affinché"),
           ("PRONUNCIA", "la pausa dopo il connettivo: <i>Pertanto, … chiediamo</i>")],
    t1="il centro storico",
    start=["Guarda la foto. Chi vive, secondo te, in queste strade: residenti o turisti?", "Hai mai dormito in un appartamento per turisti? Com'era?",
           "Hai mai scritto a un giornale o a un ufficio pubblico per protestare?"],
    kw=[("affittare una casa per pochi giorni, di solito ai turisti", "l'affitto breve"), ("chi abita stabilmente in un luogo", "il residente"),
        ("un palazzo con più appartamenti e i suoi proprietari", "il condominio"), ("un piccolo negozio o laboratorio artigiano", "la bottega"),
        ("la porta principale di un palazzo", "il portone"), ("diventare vuoto, perdere le persone", "svuotarsi")],
    use_words=["Nel tuo condominio ci sono appartamenti per turisti?", "Nella tua città ci sono ancora botteghe artigiane?"],
    n1=["A: <i>la bottega</i> = lojinha, oficina artesanal · <i>il portone</i> = portão do prédio · <i>svuotarsi</i> = esvaziar-se.", "Ripresa: la lettera di Galli al giornale (B2 04) e il vecchio palazzo di Júlia (B2 16)."],
    aims=["Caro direttore: lettura e audio · Parliamone", "i connettivi formali: causa, conseguenza, contrasto, aggiunta, scopo",
          "Il dibattito · ripeti (18.2) · la pausa dopo il connettivo", "La risposta di un proprietario · unisci le frasi · scrittura (150–200 parole)"],
    story="Martedì 11 luglio 2028. La cronaca locale pubblica nella rubrica «Lettere al direttore» la lettera di un gruppo di residenti di un condominio del centro storico (il testo della lettura): cinque appartamenti su dodici sono affittati ai turisti; chiedono al Comune un limite per palazzo e più controlli. Tra le firme c'è anche quella della Signora Rossi. Júlia legge il giornale sulla sua terrazza nuova.",
    prob="O português ajuda: <i>pertanto</i> = portanto, <i>dal momento che</i> = já que, <i>affinché</i> = a fim de que. Os erros: 1) indicativo depois de <b>nonostante, sebbene, affinché</b>: <s>nonostante è caro</s> → <b>sia</b>; 2) <i>a fronte di</i> (= diante de) sempre com <b>di</b>; 3) <i>siccome</i> só no começo da frase; 4) falso amigo <b>eppure</b> = mesmo assim, não «e também».",
    real="In Italia la <b>locazione breve</b> è un affitto fino a 30 giorni. Dal 2024 ogni alloggio in affitto breve deve avere un <b>CIN</b>, il codice identificativo nazionale, da indicare negli annunci ed esporre all'esterno dell'edificio. Le <b>lettere al direttore</b> sono una rubrica tradizionale dei giornali italiani.",
    tr=("Caro direttore", "Ripeti: i connettivi"),
    gist=("Leggi velocemente. Lo scopo della lettera è…",
          ["chiedere regole sugli affitti brevi nel centro", "invitare i turisti a non venire in città", "vendere un appartamento nel centro storico"]),
    detail=("vf", "Leggi di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Nel palazzo dei residenti ci sono dodici appartamenti.", "V"), ("Metà degli appartamenti è affittata ai turisti.", "F"),
             ("I residenti sono contrari al turismo.", "F"), ("Secondo la lettera, chiudono le botteghe e aprono negozi di souvenir.", "V"),
             ("I residenti non capiscono i proprietari.", "F"), ("I residenti chiedono più controlli al Comune.", "V")]),
    talk2=["Sei d'accordo con i residenti? Perché?", "Nella tua città succede lo stesso?",
           "Che cosa risponderebbe un proprietario che affitta ai turisti?"],
    n2=["B: 2 cinque su dodici · 3 «non siamo contro il turismo» · 5 «capiamo i proprietari».", "Prima della grammatica: far sottolineare i connettivi in grassetto e dire a che cosa servono."],
    gref="connettivi_formali_b2",
    t4="dal momento che, pertanto, affinché",
    pA=("Completa con: pertanto, ciononostante, dal momento che, a fronte di, affinché.",
        [("___ i prezzi salgono, molti studenti vivono fuori città.", "Dal momento che"), ("Il turismo porta lavoro. ___, i residenti chiedono regole.", "Ciononostante"),
         ("Il palazzo è pieno di turisti; ___ i residenti hanno scritto al giornale.", "pertanto"), ("___ un aumento degli affitti brevi, le case per le famiglie diminuiscono.", "A fronte di"),
         ("Scriviamo ___ il Comune intervenga.", "affinché")]),
    pAw="32mm",
    pB=[("Nonostante il turismo ", ["porti", "porta"], "porti", " ricchezza, il quartiere si svuota."),
        ("Scriviamo affinché il centro ", ["resti", "resta"], "resti", " vivo."),
        ("Le famiglie se ne vanno ", ["dato che", "pertanto"], "dato che", " i prezzi salgono.")],
    rule="Causa: <b>dal momento che, dato che, poiché</b> + indicativo. Conseguenza: <b>pertanto, di conseguenza</b>. Contrasto: <b>ciononostante, tuttavia, d'altra parte</b>. Concessione: <b>nonostante, sebbene</b> + congiuntivo. Aggiunta e ordine: <b>inoltre, in primo luogo, infine</b>. Scopo: <b>affinché</b> + congiuntivo. Confronto: <b>a fronte di</b> + nome.",
    use=["Nella tua città quali sono i problemi del centro storico?", "Completa: «Amo la mia città; ciononostante…»",
         "Che cosa faresti affinché la tua città sia più vivibile?", "Affitteresti casa tua ai turisti? Perché sì o perché no?",
         "A fronte di quali vantaggi vivresti in una città molto turistica?"],
    n4="A: 1 causa · 2 contrasto · 3 conseguenza · 4 + nome · 5 + cong. B: 1–2 congiuntivo.",
    t5="il dibattito",
    fl=(["introdurre un argomento", "aggiungere", "ammettere e opporsi", "concludere"],
        ["In primo luogo… · Per quanto riguarda…", "Inoltre… · Per di più…",
         "È vero che…; ciononostante… · D'altra parte…", "Pertanto… · In conclusione…"]),
    pron=("Quando si legge un testo formale, dopo il connettivo c'è una piccola pausa: <i>Ciononostante, … crediamo che…</i> L'accento: <i>per-TAN-to, cio-no-no-STAN-te, af-fin-CHÉ</i>.",
          "Ascolta e ripeti. Poi leggi: «Pertanto, chiediamo al Comune regole chiare.»"),
    task=("Il dibattito: l'insegnante è un proprietario che affitta ai turisti, lo studente è un residente (poi al contrario). Ognuno presenta tre argomenti con i connettivi, risponde all'altro e alla fine fa una proposta.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>In primo luogo…</li><li>Inoltre…</li><li>Dal momento che…</li><li>Ciononostante…</li><li>D'altra parte…</li><li>Pertanto propongo…</li></ul>",
          "Pretendere almeno quattro connettivi formali e una proposta con <i>affinché</i> + congiuntivo. Correggere <i>nonostante è</i> e <i>affinché resta</i>."),
    talk5=["Il turismo fa più bene o più male a una città?", "È giusto che il Comune decida che cosa fare di una casa privata?"],
    n5=["Far riascoltare la traccia 18.1: le pause dopo i connettivi.", "Nella sintesi finale pretendere una proposta con <i>affinché</i> + congiuntivo."],
    hA=("La risposta di un proprietario al giornale. Scegli il connettivo giusto.",
        "<i>Caro direttore, ho letto la lettera dei residenti e, {0} la capisca, vorrei dire la mia. Affitto il mio bilocale ai turisti {1} con un affitto normale non riuscivo a pagare il mutuo. {2}, rispetto le regole: ho il codice CIN e i miei ospiti non fanno rumore. {3} un guadagno maggiore, ho anche più spese e più lavoro. {4}, chiedo al Comune regole sì, ma uguali per tutti. Un proprietario</i>",
        [(["sebbene", "dal momento che"], "sebbene"), (["dal momento che", "affinché"], "dal momento che"), (["Inoltre", "Ciononostante"], "Inoltre"),
         (["A fronte di", "Affinché"], "A fronte di"), (["Pertanto", "Eppure"], "Pertanto")]),
    hB=("Unisci le due frasi con il connettivo tra parentesi.",
        [("Il turismo porta lavoro. I residenti protestano. (ciononostante)", "Il turismo porta lavoro; ciononostante, i residenti protestano."),
         ("I prezzi salgono. Le famiglie se ne vanno. (dal momento che)", "Dal momento che i prezzi salgono, le famiglie se ne vanno."),
         ("Chiediamo regole. Il centro resta vivo. (affinché)", "Chiediamo regole affinché il centro resti vivo.")]),
    watch=[("Nonostante è caro, lo affittano.", "Nonostante <b>sia</b> caro, lo affittano.", "<i>nonostante</i> + congiuntivo."),
           ("Scriviamo affinché il Comune interviene.", "…affinché il Comune <b>intervenga</b>.", "<i>affinché</i> + congiuntivo."),
           ("A fronte l'aumento dei prezzi…", "<b>A fronte dell'</b>aumento dei prezzi…", "<i>a fronte di</i> + nome.")],
    write=("Scrivi una lettera al direttore di un giornale su un problema della tua città (traffico, turismo, rumore, parchi): presenta il problema, due argomenti, un'obiezione e una proposta.",
           "Caro direttore, Le scrivo…", ["almeno cinque connettivi formali (<i>in primo luogo, inoltre, ciononostante, pertanto…</i>)",
                                         "una frase con <i>nonostante</i> o <i>sebbene</i> + congiuntivo", "una proposta con <i>affinché</i> + congiuntivo"]),
    cando="So capire e scrivere un testo argomentativo formale con i connettivi.",
    nH="Prossima unità: <i>Insomma, cioè…</i> (B2 19).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 18 - Caro direttore")
