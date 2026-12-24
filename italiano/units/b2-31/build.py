# Speak! Indipendenza B2 - Unità 31 "Mettersi in proprio" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 31", audio_json=os.path.join(HERE, "audio_it-b2-unita-31.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-31", "31.1 Uno studio tutto mio", "31.2 Ripeti")

C = dict(
    level="B2", words="150–200",
    nn="31", title="Mettersi in proprio", subtitle="Il progetto segreto di Marco · <b>verbi pronominali idiomatici</b>",
    cover=[("SAI FARE", "parlare di un progetto di lavoro, dei rischi e dell'impegno"),
           ("LINGUA", "ce l'ho fatta · me la cavo · se l'è presa · la sa lunga"),
           ("PRONUNCIA", "i gruppi <i>ce l'ho, me la, te la</i> tutti d'un fiato")],
    t1="un lavoro tutto mio",
    start=["Guarda la foto. Che lavoro fa, secondo te? Lavora per altri o per sé?", "Ti piacerebbe lavorare in proprio? Perché?",
           "Conosci qualcuno che ha aperto un'attività?"],
    kw=[("la persona che possiede o dirige un bar, un negozio, uno studio", "il titolare"), ("il professionista che si occupa di tasse e conti", "il commercialista"),
        ("i soldi che si mettono da parte", "i risparmi"), ("il numero fiscale che serve per lavorare in proprio", "la partita IVA"),
        ("le altre aziende che offrono lo stesso servizio", "la concorrenza"), ("mettere in pericolo qualcosa per ottenere un risultato", "rischiare")],
    use_words=["Per che cosa useresti i tuoi risparmi?", "Nel tuo lavoro c'è molta concorrenza?"],
    n1=["A: <i>il titolare</i> = o dono/responsável · <i>il commercialista</i> = o contador · <i>i risparmi</i> = as economias.", "Ripresa: l'hotel di Galli (B2 26 e 29)."],
    aims=["Uno studio tutto mio: la confidenza di Marco · Parliamone", "farcela, mettercela tutta, cavarsela, prendersela, farla franca, saperla lunga",
          "Il mio progetto · ripeti (31.2) · i gruppi di pronomi", "Un'e-mail a un amico sul tuo progetto · scrittura (150–200 parole)"],
    story="Lunedì 13 novembre 2028, pausa pranzo al Bar Giulia. MARCO confida a JÚLIA che vuole aprire uno studio suo; ci pensa da un anno e ha risparmi per sei mesi. GIULIA, che ha aperto il bar senza soldi né clienti, dà consigli. Galli ha parlato di un secondo palazzo: Marco vuole avvisare il capo prima di tutto. Marco fa capire di non voler stare da solo, ma chiede una settimana: la proposta a Júlia arriva nella prossima unità.",
    prob="Nestes verbos o pronome não se traduz: <i>ce la faccio</i> = eu consigo, <i>me la cavo</i> = eu me viro. No passado, o particípio concorda com <b>la</b>: <s>ce l'ho fatto</s> → <b>ce l'ho fatta</b>. Com <i>-sela</i> o auxiliar é <b>essere</b>: <b>se l'è presa</b>. E <i>mettersi</i> in proprio é reflexivo: <s>voglio mettere in proprio</s> → <b>mettermi</b>.",
    real="Chi lavora in proprio in Italia apre la <b>partita IVA</b>; i piccoli professionisti possono scegliere il <b>regime forfettario</b>, con tasse ridotte. Gli <b>architetti</b> devono essere iscritti all'<b>Ordine</b> e hanno una cassa di previdenza propria, <b>Inarcassa</b>. Quasi tutti si affidano a un <b>commercialista</b>.",
    tr=("Uno studio tutto mio", "Ripeti: ce l'ho fatta"),
    gist=("Al Bar Giulia, Marco parla con Júlia. Ascolta. Qual è il suo segreto?",
          ["vuole aprire uno studio suo", "vuole comprare il Bar Giulia", "vuole trasferirsi in Brasile"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Marco ci pensa da un anno.", "V"), ("Giulia aveva molti soldi quando ha aperto il bar.", "F"),
             ("Marco può vivere per sei mesi senza stipendio.", "V"), ("Marco vuole portare via il cliente di nascosto.", "F"),
             ("A Marco piace la burocrazia.", "F"), ("Alla fine Marco fa la sua proposta a Júlia.", "F")]),
    talk2=["Secondo te, che cosa vuole proporre Marco a Júlia?", "Il consiglio di Giulia ti sembra buono?",
           "Diresti al tuo capo che vuoi andartene? Quando?"],
    n2=["B: 2 non aveva né soldi né clienti · 4 vuole parlare prima con il capo · 5 ne farebbe a meno · 6 chiede una settimana.", "Poi cercare nel dialogo i verbi con <i>la</i>."],
    gref="pronominali_b2",
    t4="i verbi pronominali",
    pA=("Completa con la forma giusta del verbo tra parentesi.",
        [("Ho studiato moltissimo: ___ tutta. (mettercela, io, passato)", "ce l'ho messa"), ("L'esame era difficile, ma Chiara ___ bene. (cavarsela, passato)", "se l'è cavata"),
         ("Il ladro pensava di ___, ma l'hanno preso. (farla franca)", "farla franca"), ("Mia nonna conosce tutti i trucchi: ___ lunga. (saperla)", "la sa"),
         ("Era solo uno scherzo, non ___! (prendersela, tu)", "prendertela")]),
    pAw="28mm",
    pB=[("Domenica voglio ", ["prendermela", "prendersela"], "prendermela", " comoda."),
        ("Il treno è partito: non ", ["ce l'abbiamo fatta", "ce l'abbiamo fatto"], "ce l'abbiamo fatta", "."),
        ("Giulia ", ["se l'è cavata", "l'ha cavata"], "se l'è cavata", " da sola.")],
    rule="Nei <b>verbi pronominali idiomatici</b> il pronome fa parte del verbo e cambia il significato: <i>farcela</i> (riuscire), <i>cavarsela</i> (arrangiarsi bene), <i>prendersela</i> (offendersi). Al passato prossimo il participio concorda con <b>la</b> (<i>ce l'ho fatta</i>); i verbi in <b>-sela</b> vogliono <b>essere</b> (<i>se l'è presa</i>).",
    use=["In quale lavoro ce la metti tutta?", "In cucina come te la cavi?", "Quando te la prendi comoda?",
         "C'è una cosa che non ce la fai proprio a fare?", "Te la senti di parlare italiano al telefono?"],
    n4="A: participio in <i>-a</i>; con <i>-sela</i>, essere. B: 1 mi → prendermela · 2 fatta · 3 cavarsela.",
    t5="il mio progetto",
    fl=(["presentare il progetto", "parlare dell'impegno", "parlare dei rischi", "incoraggiare"],
        ["Voglio mettermi in proprio… · Ho in mente di…", "Ce la metto tutta. · Non me la prendo comoda.",
         "Non so se ce la faccio… · E se il capo se la prende?", "Secondo me te la cavi! · Ce la puoi fare."]),
    pron=("I due pronomi si dicono <b>uniti al verbo</b>, senza pause: <i>ce l'ho fatta</i> [ce-lo-fàt-ta], <i>me la cavo</i>, <i>te la senti?</i> L'accento forte cade sul verbo.",
          "Ascolta e ripeti: «Ce l'ho messa tutta.» · «Alla fine ce l'ho fatta.» · «Non te la prendere!»"),
    task=("Il mio progetto: lo studente presenta un'attività che vorrebbe aprire (vera o inventata); l'insegnante fa il commercialista scettico e chiede di soldi, clienti, concorrenza e tempi.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>un bar o un ristorante</li><li>un negozio online</li><li>uno studio professionale</li><li>una scuola di lingue</li><li>soldi e risparmi</li><li>clienti e concorrenza</li></ul>",
          "Voglio aprire una libreria-caffè. Ho dei risparmi e per un anno me la cavo… Correggere il participio (fatta, messa) e l'ausiliare con -sela."),
    talk5=["Meglio uno stipendio sicuro o la libertà di lavorare in proprio?", "Hai mai visto qualcuno farla franca?"],
    n5=["Lo studente deve usare almeno quattro verbi pronominali diversi, uno al passato.", "Ripresa B2 28: non solo… ma anche, né… né."],
    hA=("L'e-mail di Marco a suo fratello Luca. Scegli la forma giusta.",
        "<i>Caro Luca, ho deciso: voglio {0} in proprio. All'inizio {1} tutta, perché non posso sbagliare. Con i risparmi {2} per sei mesi. Ho un po' paura che il capo {3}, ma gli parlerò con sincerità. Giulia, che {4} lunga, dice che ce la farò. Un abbraccio, Marco</i>",
        [(["mettermi", "mettersi"], "mettermi"), (["ce la metterò", "la metterò"], "ce la metterò"), (["me la caverò", "mi caverò"], "me la caverò"),
         (["se la prenda", "la prenda"], "se la prenda"), (["la sa", "se la sa"], "la sa")]),
    hB=("Correggi l'errore.",
        [("Alla fine ce l'ho fatto!", "Alla fine ce l'ho fatta!"), ("Si è preso comoda.", "Se l'è presa comoda."),
         ("Voglio mettere in proprio.", "Voglio mettermi in proprio.")]),
    watch=[("Ce l'ho fatto!", "Ce l'ho fatt<b>a</b>!", "concorda con <i>la</i>."),
           ("Marco si ha preso comoda.", "Marco <b>se l'è presa</b> comoda.", "<i>-sela</i> → essere."),
           ("Voglio mettere in proprio.", "Voglio metter<b>mi</b> in proprio.", "verbo riflessivo.")],
    write=("Scrivi a un amico: gli racconti che vuoi metterti in proprio (davvero o per finta). Spiega il progetto, i rischi, che cosa farai e chiedi un consiglio.",
           "Caro amico, ho una notizia: ho deciso di…", ["almeno quattro verbi pronominali idiomatici",
                                                      "uno al passato prossimo", "una richiesta di consiglio"]),
    cando="So parlare di un progetto di lavoro, dei rischi e dell'impegno con i verbi pronominali idiomatici.",
    nH="Prossima unità: <i>E se aprissimo…?</i> (B2 32).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 31 - Mettersi in proprio")
