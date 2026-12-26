# Speak! Progresso B1 - Unità 45 "Buoni propositi" - formato ridotto (italiano/lean_b1.py, level B1)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Progresso"
setup(band="B1 · UNITÀ 45", audio_json=os.path.join(HERE, "audio_it-b1-unita-45.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b1-unita-45", "45.1 Buoni propositi", "45.2 Ripeti")

C = dict(
    nn="45", title="Buoni propositi", subtitle="Fine gennaio al bar · <b>parlare di progetti e di ipotesi</b>",
    cover=[("SAI FARE", "dire che cosa farai e a quali condizioni"),
           ("LINGUA", "leggerò · se avrà pazienza · se avessi tempo"),
           ("PRONUNCIA", "l'accento del futuro: farò, sarà")],
    t1="il nuovo anno",
    start=["Guarda la foto. Scrivi i tuoi obiettivi? Dove?", "Che cosa hai cominciato quest'anno?",
           "Secondo te, perché è difficile mantenere una promessa a sé stessi?"],
    kw=[("un'intenzione per il futuro", "il proposito"), ("lo scopo che vuoi raggiungere", "l'obiettivo"),
        ("la capacità di aspettare senza arrabbiarsi", "la pazienza"), ("qualcosa che fai sempre, ogni giorno", "l'abitudine"),
        ("continuare a fare ciò che si è promesso", "mantenere"), ("smettere di provare", "rinunciare")],
    use_words=["Quale abitudine vorresti avere?", "A che cosa non rinunceresti mai?"],
    n1=["A: <i>il proposito</i> = a resolução, a promessa · <i>rinunciare a</i> = abrir mão de.", "Ripresa B1 44: com'è andata la cena? Quante sedie mancavano?"],
    aims=["I propositi di Camila, Júlia e Giulia · Parliamone", "futuro e periodo ipotetico: se avrò / se avessi",
          "Lingua per i progetti · ripeti (45.2) · il patto", "Una lettera a sé stessi · scrittura (100–150 parole)"],
    story="Giovedì 27 gennaio 2028, al Bar Giulia. GIULIA chiede a CAMILA e JÚLIA come vanno i buoni propositi. Camila leggerà un libro al mese e chiamerà la madre ogni domenica; Júlia vuole salire a San Luca e imparare le tagliatelle; Giulia mangerà meno cornetti, da domani. A dicembre rileggeranno i fogli.",
    prob="In portoghese: \"se eu tiver tempo\" (futuro do subjuntivo). In italiano non esiste: <b>se avrò tempo</b> o <b>se ho tempo</b> (mai <s>se avrei</s>). <i>Se eu tivesse</i> = <b>se avessi</b> + condizionale. <i>Quando fizer calor</i> = <b>quando farà caldo</b>.",
    real="A Bologna si sale al santuario di <b>San Luca</b> sotto il portico più lungo del mondo: quasi <b>4 chilometri</b>, con 666 archi. A Capodanno molti italiani brindano con lo <b>spumante</b>.",
    tr=("Buoni propositi", "Ripeti: progetti e ipotesi"),
    gist=("Ascolta. Che cosa decidono di fare alla fine?",
          ["scrivere i propositi e rileggerli a dicembre", "smettere di fare propositi", "andare insieme a San Luca domani"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Camila ha ancora dieci propositi.", "F"), ("Camila chiamerà la madre ogni domenica.", "V"),
             ("Júlia comincerà a camminare subito.", "F"), ("La signora Rossi sa già che insegnerà a Júlia.", "F"),
             ("Giulia vorrebbe andare a letto presto.", "V"), ("Giulia smette di mangiare cornetti oggi.", "F")]),
    talk2=["Quale proposito è il più realistico? Perché?", "È meglio avere due propositi o dieci?",
           "Secondo te, chi offrirà lo spumante a dicembre?"],
    n2=["B: 1 ne ha due · 3 a marzo · 4 «se avrà pazienza» · 6 da domani.", "Poi: trovare le frasi con <i>se</i> e dire se l'ipotesi è probabile o immaginaria."],
    gref="periodo_ipotetico_2",
    t4="progetti e ipotesi",
    pA=("Completa con il futuro o il congiuntivo imperfetto.",
        [("Se domenica farà bello, ___ a San Luca. (salire, io)", "salirò"), ("Quando ___ più caldo, cominceremo. (fare)", "farà"),
         ("Se ___ più tempo, leggerei di più. (avere, io)", "avessi"), ("Se Giulia ___ presto, non ci sarebbe l'aperitivo. (chiudere)", "chiudesse"),
         ("A dicembre ___ tutti i fogli. (leggere, noi)", "leggeremo")]),
    pAw="24mm",
    pB=[("Se ", ["avrò", "avrei"], "avrò", " tempo, ti chiamo."),
        ("Se fossi in te, ", ["comincerei", "comincerò"], "comincerei", " subito."),
        ("Domani ", ["sarò", "sarei"], "sarò", " in ufficio alle nove."),
        ("Se ", ["vivessi", "vivrei"], "vivessi", " in montagna, camminerei ogni giorno.")],
    rule="Probabile: <b>se</b> + presente o futuro → presente o futuro (<i>Se avrò tempo, verrò</i>). Immaginario: <b>se</b> + congiuntivo imperfetto → condizionale (<i>Se avessi tempo, verrei</i>). Mai il condizionale dopo <i>se</i>.",
    use=["Che cosa farai se questo fine settimana pioverà?", "Che cosa faresti se avessi un'ora in più al giorno?",
         "Dove sarai tra un anno?", "Se potessi cambiare un'abitudine, quale sarebbe?", "Che cosa farai quando parlerai benissimo italiano?"],
    n4="A: salirò, farà, avessi, chiudesse, leggeremo. B: avrò · comincerei · sarò · vivessi.",
    t5="il patto dei propositi",
    fl=(["dire un progetto", "mettere una condizione", "immaginare", "reagire"],
        ["Quest'anno voglio… · Comincerò a…", "Se avrò tempo… · Quando farà caldo…",
         "Se avessi più soldi, farei… · Se fossi in te…", "Che bello! · Secondo me è difficile. · Affare fatto!"]),
    pron=("Nel futuro l'accento sulla vocale finale è forte: <i>farò, sarà, leggerò</i>. <i>Sarà</i> non è <i>Sara</i>.",
          "Ascolta e ripeti: «Comincerò a marzo, quando farà più caldo.» · «Leggerò un libro al mese.»"),
    task=("Lo studente e l'insegnante scelgono tre propositi ciascuno, discutono se sono realistici e fanno un patto. Scegliete le aree.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>la salute</li><li>il lavoro</li><li>lo studio</li><li>la famiglia</li><li>i soldi</li><li>il tempo libero</li></ul>",
          "Comincerò a… · Se avrò tempo… · Se fossi in te… · Affare fatto!"),
    talk5=["Hai mai mantenuto un proposito difficile?", "Che cosa ti ha aiutato?"],
    n5=["curare l'accento finale del futuro.", "Lo studente usa almeno tre futuri e due ipotesi immaginarie. Segnare i propositi per ricordarli più avanti."],
    hA=("Il messaggio di Camila a Júlia. Scegli la forma giusta.",
        "<i>Júlia, domenica ho già chiamato mia madre! Se {0} così, a dicembre vincerò io. Il libro lo {1} lunedì. Se {2} in te, non aspetterei marzo per San Luca. Se domenica non {3}, ci andiamo insieme? Giulia {4} contenta.</i>",
        [(["continuo", "continuerei"], "continuo"), (["comincerò", "comincerei"], "comincerò"), (["fossi", "sarei"], "fossi"),
         (["pioverà", "piovesse"], "pioverà"), (["sarà", "fosse"], "sarà")]),
    hB=("Completa le frasi con idee tue.",
        [("Se avrò tempo questa settimana, …", "… (risposta libera: futuro o presente)"), ("Se avessi un anno libero, …", "… (risposta libera: condizionale)"),
         ("Quando parlerò bene italiano, …", "… (risposta libera: futuro)")]),
    watch=[("Se avrei tempo, verrei.", "<b>Se avessi</b> tempo, verrei.", "mai il condizionale dopo <i>se</i>."),
           ("Quando fare caldo, vado.", "<b>Quando farà</b> caldo, andrò.", "in italiano serve il futuro."),
           ("Domani vado a cominciare.", "Domani <b>comincerò</b>.", "<i>andare a</i> + infinito non indica il futuro.")],
    write=("Scrivi una lettera a te stesso/a da aprire a dicembre: che cosa farai, a quali condizioni e che cosa faresti se avessi più tempo.",
           "Caro me stesso, quando leggerai questa lettera…", ["tre verbi al futuro", "un'ipotesi con se avessi", "un proposito preciso"]),
    cando="So parlare dei miei progetti e fare ipotesi probabili e immaginarie.",
    nH="Prossima unità: <i>La neve</i> (B1 46).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B1 Progresso 45 - Buoni propositi")
