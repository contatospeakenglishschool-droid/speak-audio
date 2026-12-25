# Speak! Progresso B1 - Unità 42 "Il pacco non è arrivato" - formato ridotto (italiano/lean_b1.py, level B1)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Progresso"
setup(band="B1 · UNITÀ 42", audio_json=os.path.join(HERE, "audio_it-b1-unita-42.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b1-unita-42", "42.1 Il pacco non è arrivato", "42.2 Ripeti")

C = dict(
    nn="42", title="Il pacco non è arrivato", subtitle="Una telefonata al servizio clienti · <b>chiedere, spiegare, insistere con cortesia</b>",
    cover=[("SAI FARE", "segnalare un problema al telefono"),
           ("LINGUA", "vorrei che controllaste · risulta consegnato"),
           ("PRONUNCIA", "l'intonazione cortese")],
    t1="pacchi e consegne",
    start=["Guarda la foto. Compri spesso online?", "Un pacco si è mai perso? Che cosa è successo?",
           "Preferisci telefonare o scrivere quando c'è un problema?"],
    kw=[("la persona o la ditta che porta i pacchi", "il corriere"), ("la richiesta di un prodotto in un negozio online", "l'ordine"),
        ("un foglietto che dice che qualcuno è passato", "l'avviso"), ("il nome scritto a mano per confermare", "la firma"),
        ("la comunicazione ufficiale di un problema", "la segnalazione"), ("si preme alla porta per farsi sentire", "il campanello")],
    use_words=["Chi ritira i tuoi pacchi quando non sei a casa?", "Suoni spesso il campanello dei vicini?"],
    n1=["A: <i>il corriere</i> = o entregador · <i>l'avviso</i> = o aviso · <i>il campanello</i> = a campainha.", "Ripresa B1 41: chiedere che cosa hanno ricevuto per la Befana."],
    aims=["Júlia telefona al servizio clienti · Parliamone", "le richieste cortesi: vorrei / vorrei che + congiuntivo imperfetto",
          "Lingua al telefono · ripeti (42.2) · la telefonata", "Un messaggio su un problema · scrittura (100–150 parole)"],
    story="Martedì 11 gennaio 2028. JÚLIA aspetta una lampada da disegno ordinata online. Il sito dice che il pacco è stato consegnato lunedì, ma lei era in studio. Telefona al servizio clienti: c'è una firma con la lettera C. È la vicina del terzo piano, CAMILA.",
    prob="Il portoghese dice \"queria que vocês verificassem\": in italiano è uguale la struttura, <b>vorrei che controllaste</b> (congiuntivo imperfetto, non condizionale). Attenzione: <i>risultar</i> → <b>risulta consegnato</b>; <i>entrega</i> = <b>consegna</b>, non <s>entrega</s>.",
    real="Se il corriere non trova nessuno, di solito lascia un <b>avviso</b>. Con la posta si ritira il pacco all'ufficio postale con un <b>documento</b>. Al telefono si fa lo spelling con le città: <i>C come Como, S come Savona</i>.",
    tr=("Il pacco non è arrivato", "Ripeti: al telefono"),
    gist=("Ascolta. Dove è probabilmente il pacco di Júlia?",
          ["da una vicina", "all'ufficio postale", "ancora dal corriere"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Júlia aspettava un computer.", "F"), ("Il pacco risulta consegnato lunedì.", "V"),
             ("Ieri alle undici Júlia era a casa.", "F"), ("Sul portone c'era un avviso.", "F"),
             ("La richiameranno entro due giorni.", "V"), ("La firma ha la lettera C.", "V")]),
    talk2=["L'operatrice è stata utile? Perché?", "Tu ti saresti arrabbiato/a? Che cosa avresti detto?",
           "È una buona idea lasciare i pacchi ai vicini?"],
    n2=["B: 1 una lampada da disegno · 3 era in studio · 4 non c'era nessun avviso.", "Poi: come fa lo spelling Júlia? Lo studente fa lo spelling del suo cognome."],
    gref="condizionale_congiuntivo",
    t4="le richieste cortesi",
    pA=("Completa con la forma giusta del verbo.",
        [("Vorrei che voi ___ con il corriere. (controllare)", "controllaste"), ("Vorrei che Lei mi ___ domani. (richiamare)", "richiamasse"),
         ("Sarebbe meglio che il corriere ___ un avviso. (lasciare)", "lasciasse"), ("Bisognerebbe che qualcuno ___ al telefono. (rispondere)", "rispondesse"),
         ("Vorrei ___ con un responsabile. (parlare)", "parlare")]),
    pAw="30mm",
    pB=[("Il pacco ", ["risulta", "risulte"], "risulta", " consegnato."),
        ("Mi ", ["può", "posso"], "può", " dire il numero dell'ordine?"),
        ("Vorrei che mi ", ["mandaste", "manderete"], "mandaste", " un'e-mail."),
        ("Se non lo trovasse, gliene ", ["spediremmo", "spediremo"], "spediremmo", " un altro.")],
    rule="Stessa persona → <b>vorrei</b> + infinito: <i>Vorrei parlare con un operatore.</i> Persone diverse → <b>vorrei che</b> + congiuntivo imperfetto: <i>Vorrei che controllaste.</i>",
    use=["Hai un problema con un ordine. Che cosa chiedi?", "Che cosa vorresti che facesse il tuo vicino?",
         "Che cosa vorresti che cambiasse nel tuo palazzo?", "Sarebbe meglio che i negozi rispondessero al telefono? Perché?", "Che cosa vorresti fare quando ti fanno aspettare?"],
    n4="A: nella 5 il soggetto è lo stesso → infinito. B: risulta · può · mandaste · spediremmo.",
    t5="una telefonata al servizio clienti",
    fl=(["presentare il problema", "dare i dati", "insistere con cortesia", "chiudere"],
        ["Chiamo per un pacco che non è arrivato.", "Il numero dell'ordine è… · C come Como.",
         "Capisco, però mi serve entro… · Vorrei che controllaste.", "La richiamo più tardi. · Grazie, buona giornata."]),
    pron=("Una richiesta cortese <b>sale</b> alla fine se è una domanda (<i>Può ripetere, per cortesia?</i>) e <b>scende</b> se è un desiderio (<i>Vorrei che controllaste.</i>).",
          "Ascolta e ripeti: «Può ripetere, per cortesia?» · «Vorrei che controllaste, per favore.»"),
    task=("Role-play al telefono (schiena contro schiena o senza video): lo studente è il cliente, l'insegnante è l'operatore e chiede numero, cognome e indirizzo. Scegliete un problema.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>il pacco non arriva</li><li>è arrivato rotto</li><li>il colore è sbagliato</li><li>manca un pezzo</li><li>hai pagato due volte</li><li>il corriere non ha suonato</li></ul>",
          "Chiamo per… · Vorrei che… · Sarebbe meglio che… · La richiamo."),
    talk5=["Quando è stata l'ultima volta che hai chiamato un servizio clienti?", "Come è finita?"],
    n5=["curare l'intonazione: cortese ma deciso.", "Lo studente fa lo spelling del cognome e usa almeno due volte vorrei che. Invertire i ruoli se c'è tempo."],
    hA=("Il messaggio di Júlia a Camila. Scegli la forma giusta.",
        "<i>Camila, {0} che il mio pacco è stato consegnato a una vicina. {1} hai preso tu? Vorrei che {2} un messaggio. Stasera passo: puoi {3} ? Se {4} tu, ti offro una pizza!</i>",
        [(["risulta", "risulte"], "risulta"), (["L'", "Gli"], "L'"), (["mi mandassi", "mi manderai"], "mi mandassi"),
         (["darmelo", "darlomi"], "darmelo"), (["fossi", "saresti"], "fossi")]),
    hB=("Rendi la richiesta più cortese con vorrei / vorrei che.",
        [("Controllate subito!", "Vorrei che controllaste, per favore."), ("Mi richiami domani.", "Vorrei che mi richiamasse domani."),
         ("Voglio un rimborso.", "Vorrei un rimborso.")]),
    watch=[("Vorrei che controllereste.", "Vorrei che <b>controllaste</b>.", "dopo <i>vorrei che</i>: congiuntivo."),
           ("Aspetto per il pacco.", "<b>Aspetto il pacco</b>.", "<i>aspettare</i> senza preposizione."),
           ("Ho ligato ieri.", "Ho <b>chiamato</b> ieri.", "<i>ligar</i> = chiamare, telefonare.")],
    write=("Scrivi un'e-mail al negozio online: che cosa hai ordinato, che cosa è successo e che cosa vorresti che facessero. Usa il Lei / Voi.",
           "Buongiorno, vi scrivo a proposito dell'ordine numero…", ["vorrei che + congiuntivo", "un passato prossimo", "un saluto formale"]),
    cando="So segnalare al telefono un problema con un pacco e chiedere una soluzione con cortesia.",
    nH="Prossima unità: <i>In farmacia e dal medico</i> (B1 43).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B1 Progresso 42 - Il pacco non è arrivato")
