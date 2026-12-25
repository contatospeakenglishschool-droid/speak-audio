# Speak! Indipendenza B2 - Unità 39 "Quattro anni dopo" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 39", audio_json=os.path.join(HERE, "audio_it-b2-unita-39.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-39", "39.1 Cari mamma e papà", "39.2 Ripeti")

LETTER = '<p style="margin:0">Bologna, dicembre 2029.</p><p style="margin:0">Cari mamma e papà, ieri ho ritrovato il diario del mio primo Natale qui. Quattro anni fa scrivevo che non capivo quasi niente e che la sera telefonavo a voi per non sentirmi sola. Ero arrivata con due valigie e pensavo che sarei rimasta un anno. Poi sono successe tante cose: la stanza dalla signora Rossi, il lavoro, il palazzo di Galli, la casa con la terrazza, lo Studio Ponte.</p><p style="margin:0">Ho deciso di restare. Non per un altro anno: per sempre, o almeno senza una data. So che cosa state pensando, e avete ragione: la distanza pesa. È vero che qui guadagno bene, però non è per i soldi. A mio parere una casa non è il posto dove si nasce, ma quello in cui si ha qualcuno che ti aspetta e qualcosa da costruire. Qui ho Marco e lo studio, la signora Rossi e gli amici. Se me ne andassi, mi mancherebbe tutto questo.</p><p style="margin:0">Per quanto Bologna mi piaccia, il Brasile resta mio: voi, il caldo, la frutta, il modo di abbracciarsi. Se non mi aveste lasciata partire, non sarei diventata la persona che sono. Ecco perché vi chiedo una cosa: venite a maggio. Voglio che vediate la terrazza.</p><p style="margin:0">Vi abbraccio forte, Júlia.</p>'

C = dict(
    level="B2", words="150–200",
    nn="39", title="Quattro anni dopo", subtitle="La decisione di Júlia · <b>raccontare e argomentare</b>",
    cover=[("SAI FARE", "raccontare un percorso e difendere una scelta"),
           ("LINGUA", "i tempi del passato · a mio parere · se me ne andassi"),
           ("PRONUNCIA", "l'intonazione di una decisione")],
    t1="guardarsi indietro",
    start=["Guarda la foto. Hai mai tenuto un diario?", "Dov'eri quattro anni fa? Che cosa facevi?",
           "Quale decisione ti ha cambiato la vita?"],
    kw=[("il quaderno in cui si scrivono le proprie giornate", "il diario"), ("lo spazio che separa due luoghi", "la distanza"),
        ("il bagaglio con cui si parte", "la valigia"), ("tirare su una casa o un progetto, pezzo per pezzo", "costruire"),
        ("stringere qualcuno tra le braccia", "abbracciare"), ("la strada fatta nel tempo da una persona", "il percorso")],
    use_words=["Che cosa metti sempre in valigia?", "Che cosa stai costruendo in questo periodo?"],
    n1=["A: <i>la valigia</i> = a mala · <i>costruire</i> = construir · <i>il percorso</i> = a trajetória.", "Ripresa B2 38: il discorso di Júlia. Chi ha ringraziato?"],
    aims=["La lettera di Júlia ai genitori · Parliamone", "i tempi del passato e le mosse dell'argomentazione",
          "Lingua per decidere · ripeti (39.2) · difendi la tua scelta", "Una lettera su una decisione · scrittura (150–200 parole)"],
    story="Bologna, dicembre 2029. JÚLIA ritrova il diario del primo Natale e scrive ai genitori: era arrivata con due valigie pensando di restare un anno; ora ha DECISO DI RESTARE, senza una data. La distanza pesa e il Brasile resta suo, ma a Bologna ha lo studio, Marco, la signora Rossi e gli amici. Invita LÚCIA e ROBERTO a maggio. È la fine della storia del B2 (manca il Ripasso).",
    prob="\"Faz quatro anos que moro aqui\" → <b>abito qui da quattro anni</b>. \"Sinto falta de tudo\" → <b>mi manca tutto</b>. \"Se eu fosse embora\" → <b>se me ne andassi</b> (mai <s>se andrei</s>). \"Para sempre\" → <b>per sempre</b>.",
    real="Molti stranieri che restano a lungo in Italia parlano di <b>due case</b>. Una lettera ai genitori si chiude spesso con <i>vi abbraccio forte</i>. <b>Tutto sommato</b> è un modo comune per tirare le conclusioni.",
    reading=dict(kicker="LA LETTERA DI JÚLIA", head="«Ho deciso di restare»", body=LETTER),
    tr=("Cari mamma e papà", "Ripeti: la decisione"),
    gist=("Júlia scrive ai genitori. Leggi. Qual è la notizia?",
          ["resta a Bologna senza una data di ritorno", "torna in Brasile per sempre", "resta a Bologna ancora un anno"]),
    detail=("vf", "Leggi di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("All'inizio Júlia pensava di restare un anno.", "V"), ("Il primo Natale capiva quasi tutto.", "F"),
             ("Resta soprattutto per i soldi.", "F"), ("Se partisse, le mancherebbero gli amici.", "V"),
             ("Ha dimenticato il Brasile.", "F"), ("Invita i genitori a maggio.", "V")]),
    talk2=["Sei d'accordo con la sua idea di casa?", "Quale sarà la reazione dei genitori?",
           "Tu che cosa non riusciresti a lasciare?"],
    n2=["B: 2 non capiva quasi niente · 3 non è per i soldi · 5 il Brasile resta suo.", "Poi far distinguere le frasi che raccontano da quelle che argomentano."],
    gref="raccontare_argomentare_b2",
    t4="passato e opinioni",
    pA=("Completa con il verbo nella forma giusta.",
        [("Quando sono arrivata, non ___ (conoscere) nessuno.", "conoscevo"), ("Prima di allora non ___ (vivere) mai all'estero.", "avevo vissuto"),
         ("Pensavo che ___ (restare) un anno.", "sarei rimasta"), ("Se me ne ___ (andare), mi mancherebbe tutto.", "andassi"),
         ("Voglio che voi ___ (vedere) la terrazza.", "vediate")]),
    pAw="28mm",
    pB=[("Abito qui ", ["da", "fa"], "da", " quattro anni."),
        ("Sono convinta che ", ["sia", "è"], "sia", " la scelta giusta."),
        ("Se non fossi venuta, non ", ["avrei", "avessi"], "avrei", " conosciuto Marco."),
        ("", ["Per quanto", "Anche se"], "Per quanto", " mi piaccia, il Brasile mi manca.")],
    rule="Si racconta con <b>passato prossimo, imperfetto, trapassato</b> e <b>condizionale passato</b>. Si argomenta con <b>a mio parere, infatti, è vero che… però, per quanto</b> + congiuntivo e <b>tutto sommato</b>.",
    use=["Che cosa non avevi mai fatto prima di quest'anno?", "Che cosa pensavi che avresti fatto a quest'età?",
         "Di che cosa sei convinto o convinta?", "Se cambiassi città, che cosa ti mancherebbe?", "Che cosa è cambiato, tutto sommato, in quattro anni?"],
    n4="A: 2 trapassato · 3 condizionale passato. B: da · sia · avrei · Per quanto.",
    t5="difendi la tua scelta",
    fl=(["raccontare", "dire la tesi", "rispondere a un'obiezione", "concludere"],
        ["Quattro anni fa… · Non avevo mai…", "A mio parere… · Ho deciso di… perché…",
         "È vero che…, però… · Per quanto…", "Tutto sommato… · Ecco perché…"]),
    pron=("Una decisione si dice con voce ferma, che <b>scende</b>: <i>Ho deciso di restare ↘</i>. L'obiezione concessa sale e aspetta: <i>È vero che la distanza pesa ↗ … però ↘</i>.",
          "Ascolta e ripeti: «Ho deciso di restare.» · «Tutto sommato, è stata la scelta giusta.»"),
    task=("Lo studente sceglie una decisione vera o inventata, racconta come ci è arrivato e la difende. L'insegnante è un familiare preoccupato che fa obiezioni.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>cambiare lavoro</li><li>vivere all'estero</li><li>tornare a studiare</li><li>comprare casa</li><li>aprire un'attività</li><li>lasciare la città</li></ul>",
          "Controllare: i tempi del passato nel racconto e almeno una concessiva e un'ipotesi nella difesa."),
    talk5=["Quale obiezione è stata la più difficile?", "Che cosa sai fare adesso in italiano che prima non sapevi fare?"],
    n5=["far sentire la differenza tra la voce che scende e quella che sale.", "Lo studente parla almeno due minuti senza interruzioni, poi le obiezioni. Ripresa B2 38: iniziare con innanzitutto."],
    hA=("La risposta di Lúcia. Scegli la forma giusta.",
        "<i>Cara Júlia, quando ho letto la tua lettera ho pianto un po'. Immaginavo che {0} così. Tuo padre è convinto che tu {1} fatto bene. Se tu {2}, lo capiremmo comunque. Abbiamo già deciso: {3} a maggio, a meno che non {4} scioperi. Mamma.</i>",
        [(["sarebbe finita", "finirà"], "sarebbe finita"), (["abbia", "hai"], "abbia"), (["tornassi", "torneresti"], "tornassi"),
         (["veniamo", "venissimo"], "veniamo"), (["ci siano", "ci sono"], "ci siano")]),
    hB=("Correggi l'errore.",
        [("Sono qui fa quattro anni.", "Sono qui da quattro anni."), ("Se andrei via, mi mancherebbe tutto.", "Se andassi via, mi mancherebbe tutto."),
         ("Sento mancanza di voi.", "Mi mancate.")]),
    watch=[("Ho fatto la mia decisione.", "Ho <b>preso</b> la mia decisione.", "<i>prendere una decisione</i>."),
           ("Io manco i miei genitori.", "<b>Mi mancano</b> i miei genitori.", "il soggetto è chi manca."),
           ("Resto qui per la sempre.", "Resto qui <b>per sempre</b>.", "senza articolo.")],
    write=("La tua lettera: racconta un percorso e spiega una decisione importante a una persona cara.",
           "Quattro anni fa non avrei mai pensato che…", ["tre tempi del passato", "una concessiva", "<i>tutto sommato</i> o <i>ecco perché</i>"]),
    cando="So raccontare un percorso e difendere una scelta con argomenti, obiezioni e conclusione.",
    nH="Prossima: <i>Ripasso 4</i> (B2 40).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 39 - Quattro anni dopo")
