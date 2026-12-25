# Speak! Indipendenza B2 - Unità 36 "Ha scritto la mamma" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 36", audio_json=os.path.join(HERE, "audio_it-b2-unita-36.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-36", "36.1 La lettera di Lúcia", "36.2 Ripeti")

LETTER = '<p style="margin:0">Cara Júlia,</p><p style="margin:0">lo so, potrei telefonarti, ma certe cose preferisco scriverle. Qui fa un caldo terribile e ieri ha piovuto tutto il pomeriggio. Tuo padre sta bene: questa settimana ha ridipinto la camera di Bruno, perché tuo fratello arriverà a gennaio e resterà sei mesi. Dice che lo fa per lui, ma secondo me è felice come un bambino. Io ho già comprato tutto per la cena di Natale. La zia mi ha chiesto se hai ancora i capelli lunghi e se in Italia mangi abbastanza. Le ho risposto di aspettare e di guardare con i suoi occhi. </p><p style="margin:0">Domani andrò al mercato a prendere la frutta che ti piace. Vorrei vedere le foto della terrazza: portale con te, o mandamele prima di partire. Tuo padre vorrebbe sapere come va il progetto del nuovo studio. È un po\' preoccupato, ma non dirgli che te l\'ho detto. E non portare troppi regali: porta un panettone, quello basta. Copriti bene in aeroporto e chiamami quando arrivi. Ti aspettiamo.</p><p style="margin:0">Un abbraccio forte, mamma.</p>'

C = dict(
    level="B2", words="150–200",
    nn="36", title="Ha scritto la mamma", subtitle="La lettera di Lúcia · <b>il discorso indiretto</b>",
    cover=[("SAI FARE", "riferire una lettera, un messaggio o una telefonata"),
           ("LINGUA", "ha detto che… · mi ha chiesto se… · di + infinito"),
           ("PRONUNCIA", "l'intonazione di chi riferisce le parole di un altro")],
    t1="lettere e messaggi",
    start=["Guarda la foto. Hai mai ricevuto una lettera scritta a mano?", "Chi ti scrive i messaggi più lunghi?",
           "Che cosa preferisci dire per iscritto?"],
    kw=[("il foglio di carta piegato entra qui", "la busta"), ("chi riceve una lettera", "il destinatario"),
        ("coprire i muri con nuovi colori", "ridipingere"), ("dare a qualcuno la risposta a una domanda", "rispondere"),
        ("un dolce natalizio di Milano", "il panettone"), ("essere in ansia per qualcosa", "preoccuparsi")],
    use_words=["Di che cosa si preoccupa la tua famiglia?", "A chi devi ancora rispondere?"],
    n1=["A: <i>la busta</i> = o envelope · <i>ridipingere</i> = repintar · <i>preoccuparsi</i> = preocupar-se.", "Ripresa B2 35: il quaderno di Davide. Quali errori conteneva?"],
    aims=["La lettera di Lúcia a Júlia · Parliamone", "il discorso indiretto: tempi, deittici, imperativo e domande",
          "Lingua per riferire · ripeti (36.2) · il messaggero", "Riferire una telefonata o un messaggio · scrittura (150–200 parole)"],
    story="Dicembre 2028, a Bologna. Arriva una lettera di LÚCIA da Belo Horizonte: ROBERTO ha ridipinto la camera di BRUNO (arriva a gennaio, resta sei mesi); Lúcia ha già comprato tutto per la cena di Natale; la zia chiede se Júlia mangia abbastanza; il padre è un po' preoccupato per il nuovo studio; Júlia deve portare solo un panettone e le foto della terrazza.",
    prob="Futuro nel passato = <b>condizionale passato</b>: \"disse que viria\" → <b>disse che sarebbe venuta</b> (mai <s>verrebbe</s>). \"Falou que\" → <b>ha detto che</b> (mai <s>ha parlato che</s>). \"Pediu para eu ligar\" → <b>mi ha chiesto di chiamare</b>.",
    real="Il <b>panettone</b> è il dolce di Natale nato a Milano; il <b>pandoro</b> è di Verona. In Italia la lettera formale comincia con <i>Gentile</i>, quella affettuosa con <i>Caro / Cara</i>. Si chiude con <i>un abbraccio</i> o <i>un bacio</i> tra familiari e amici.",
    reading=dict(kicker="UNA LETTERA DA BELO HORIZONTE", head="«Certe cose preferisco scriverle»", body=LETTER),
    tr=("La lettera di Lúcia", "Ripeti: riferire"),
    gist=("Lúcia scrive a Júlia prima di Natale. Leggi. Che cosa vuole soprattutto?",
          ["aspettare la figlia e avere sue notizie", "chiedere dei soldi per i lavori", "annullare la cena di Natale"]),
    detail=("vf", "Leggi di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Roberto ha ridipinto la camera di Bruno.", "V"), ("Bruno resterà in Brasile un anno.", "F"),
             ("La zia vuole sapere se Júlia mangia abbastanza.", "V"), ("Lúcia ha già comprato la frutta.", "F"),
             ("Il padre è un po' preoccupato per lo studio.", "V"), ("La mamma chiede molti regali.", "F")]),
    talk2=["Quale frase è tipica di una mamma?", "Perché Lúcia scrive invece di telefonare?",
           "La tua famiglia che cosa ti chiede quando sei lontano?"],
    n2=["B: 2 resterà sei mesi · 4 andrà il giorno dopo · 6 chiede solo un panettone.", "Poi far riferire a voce due frasi della lettera: Lúcia ha scritto che…"],
    gref="discorso_indiretto_b2",
    t4="riferire le parole",
    pA=("Lúcia ha scritto queste frasi. Riferiscile: completa.",
        [("«Qui fa caldo.» Ha scritto che lì ___ caldo.", "faceva"), ("«Ieri ha piovuto.» Ha detto che il giorno prima ___.", "aveva piovuto"),
         ("«Domani andrò al mercato.» Ha detto che il giorno dopo ___ al mercato.", "sarebbe andata"),
         ("«Chiamami!» Mi ha detto ___.", "di chiamarla"), ("«Mangi abbastanza?» La zia ha chiesto se ___ abbastanza.", "mangiassi")]),
    pAw="28mm",
    pB=[("Ha detto ", ["di", "per"], "di", " portare un panettone."),
        ("Mi ha chiesto ", ["se", "che"], "se", " avessi le foto."),
        ("Papà ha ", ["detto", "parlato"], "detto", " che era felice."),
        ("Ha scritto che mi ", ["aspettavano", "aspettiamo"], "aspettavano", ".")],
    rule="Con un verbo introduttivo al passato: <b>presente → imperfetto</b> · <b>passato prossimo → trapassato</b> · <b>futuro → condizionale passato</b> · <b>imperativo → di + infinito</b> · <b>domanda → se + congiuntivo</b> · <b>domani → il giorno dopo</b> · <b>qui → lì</b>.",
    use=["Che cosa ti ha detto ieri un collega?", "Che cosa ti ha chiesto l'ultima persona che ti ha telefonato?",
         "Che cosa ti diceva sempre tua madre?", "Che cosa hai promesso che avresti fatto?", "Che consiglio ti hanno dato di recente?"],
    n4="A: 1 e 2 tempi · 4 di + infinito · 5 congiuntivo (accettare anche «se mangiavo» nel parlato). B: di · se · detto · aspettavano.",
    t5="il messaggero",
    fl=(["introdurre", "riferire una domanda", "riferire una richiesta", "commentare"],
        ["Ha detto che… · Ha scritto che… · Ha aggiunto che…", "Voleva sapere se… · Mi ha chiesto quando…",
         "Mi ha pregato di… · Mi ha detto di non…", "Pare che… · A quanto ho capito…"]),
    pron=("Chi riferisce ha un tono <b>più piatto</b> di chi parla in prima persona: <i>«Vieni domani?» ↗</i> diventa <i>Ha chiesto se sarei venuta il giorno dopo ↘</i>.",
          "Ascolta e ripeti: «Mi ha chiesto di portare un panettone.» · «Mi ha detto di chiamarla.»"),
    task=("L'insegnante è al telefono e dice una frase alla volta; lo studente la riferisce a una terza persona, cominciando con Ha detto che… o Voleva sapere se…",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>un invito</li><li>una lamentela</li><li>una domanda</li><li>una promessa</li><li>un ordine gentile</li><li>una notizia</li></ul>",
          "Frasi: «Domani arrivo tardi.» · «Hai comprato il regalo?» · «Non dimenticare le chiavi!» · «Ieri ho perso il treno.» · «Ti chiamerò stasera.» · «Vorrei un consiglio.»"),
    talk5=["Qual è il messaggio più bello che hai ricevuto?", "Ti è mai capitato che qualcuno riferisse male le tue parole?"],
    n5=["far abbassare il tono nella frase riferita.", "Verbo introduttivo sempre al passato. Ripresa B2 35: controllare ha detto e non «ha parlato»."],
    hA=("Júlia racconta la lettera a Marco. Scegli la forma giusta.",
        "<i>Mi ha scritto la mamma. Ha detto che lì {0} un caldo terribile e che papà {1} la camera di Bruno. Voleva sapere se {2} le foto della terrazza. Mi ha chiesto {3} portare un panettone. Ha scritto che mi {4}.</i>",
        [(["faceva", "fa"], "faceva"), (["aveva ridipinto", "ha ridipinto"], "aveva ridipinto"), (["avessi", "ho"], "avessi"),
         (["di", "che"], "di"), (["aspettavano", "aspettino"], "aspettavano")]),
    hB=("Riferisci. Comincia con: Ha detto…",
        [("«Partirò domani.»", "Ha detto che sarebbe partita il giorno dopo."), ("«Portami il libro!»", "Ha detto di portarle il libro."),
         ("«Questa casa mi piace.»", "Ha detto che quella casa le piaceva.")]),
    watch=[("Ha parlato che era stanca.", "Ha <b>detto</b> che era stanca.", "<i>parlare</i> non regge <i>che</i>."),
           ("Disse che verrebbe.", "Disse che <b>sarebbe venuta</b>.", "futuro nel passato."),
           ("Ho scritto una carta.", "Ho scritto una <b>lettera</b>.", "<i>la carta</i> = papel, cartão.")],
    write=("Riferisci una telefonata o un messaggio importante che hai ricevuto: chi era, che cosa ha detto, che cosa ti ha chiesto.",
           "La settimana scorsa mi ha chiamato…", ["<i>ha detto che</i>", "una domanda con <i>se</i>", "una richiesta con <i>di</i> + infinito"]),
    cando="So riferire una lettera o una telefonata cambiando tempi, persone e indicazioni di tempo.",
    nH="Prossima unità: <i>Chi la fa l'aspetti</i> (B2 37).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 36 - Ha scritto la mamma")
