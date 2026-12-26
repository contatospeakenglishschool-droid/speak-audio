# Speak! Progresso B1 - Unità 46 "La neve" - formato ridotto (italiano/lean_b1.py, level B1)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Progresso"
setup(band="B1 · UNITÀ 46", audio_json=os.path.join(HERE, "audio_it-b1-unita-46.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b1-unita-46", "46.1 La neve", "46.2 Ripeti")

C = dict(
    nn="46", title="La neve", subtitle="Una giornata di imprevisti · <b>raccontare che cosa è successo</b>",
    cover=[("SAI FARE", "raccontare un imprevisto e reagire"),
           ("LINGUA", "aveva già nevicato · mentre tornavo, ho visto"),
           ("PRONUNCIA", "le esclamazioni: Mamma mia!")],
    t1="il maltempo",
    start=["Guarda la foto. Ti piace la neve? Perché?", "Che cosa succede nella tua città quando il tempo è brutto?",
           "Hai mai perso un appuntamento a causa del tempo?"],
    kw=[("una cosa che succede e non era prevista", "l'imprevisto"), ("il posto dove si aspetta il treno", "il binario"),
        ("perdere l'equilibrio sul ghiaccio", "scivolare"), ("un uomo fatto di neve", "il pupazzo di neve"),
        ("un momento in cui ci si vergogna un po'", "la brutta figura"), ("tolto dal programma, non si fa più", "cancellato")],
    use_words=["Qual è stato il tuo ultimo imprevisto?", "Hai mai fatto una brutta figura per strada?"],
    n1=["A: <i>scivolare</i> = escorregar · <i>la brutta figura</i> = o mico · <i>il binario</i> = a plataforma.", "Ripresa B1 45: i propositi. Che cosa hanno scritto?"],
    aims=["Júlia racconta la sua giornata · Parliamone", "passato prossimo, imperfetto e trapassato prossimo nel racconto",
          "Lingua per raccontare · ripeti (46.2) · l'imprevisto", "Il racconto di una giornata · scrittura (100–150 parole)"],
    story="Mercoledì 2 febbraio 2028, a Bologna nevica. JÚLIA doveva andare a Modena da un fornitore: niente autobus, una caduta davanti alla stazione, treno cancellato e il fornitore a casa. Tornando, fa un pupazzo di neve in piazza Maggiore e gli dà la sua sciarpa. GIULIA le prepara una cioccolata.",
    prob="<b>Aveva nevicato</b> = <i>tinha nevado</i>: in italiano l'ausiliare del trapassato è <b>avere o essere</b>, mai <i>tenere</i>. <b>Sono caduta</b> (non <s>ho caduto</s>). <b>Mi sono fatta male</b> = <i>me machuquei</i>.",
    real="A Bologna si può camminare a lungo al coperto: i <b>portici</b> misurano circa <b>62 chilometri</b> e dal 2021 sono patrimonio UNESCO. Con la neve o il ghiaccio, controlla i treni prima di uscire.",
    tr=("La neve", "Ripeti: raccontare"),
    gist=("Ascolta. Com'è andata la giornata di Júlia?",
          ["non è riuscita ad andare a Modena", "è arrivata a Modena in ritardo", "è rimasta a casa tutto il giorno"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("La neve ha cominciato a cadere a mezzogiorno.", "F"), ("Júlia è andata alla stazione a piedi.", "V"),
             ("Nella caduta si è fatta molto male.", "F"), ("Il treno è partito in ritardo.", "F"),
             ("Anche il fornitore era rimasto a casa.", "V"), ("Júlia ha dato la sciarpa a un ragazzo.", "F")]),
    talk2=["Júlia ha fatto bene a uscire? Perché?", "La giornata è stata tutta negativa?",
           "Che cosa avresti fatto tu in piazza Maggiore?"],
    n2=["B: 1 di notte · 3 solo una brutta figura · 4 cancellato · 6 al pupazzo.", "Poi: lo studente racconta di nuovo la giornata di Júlia in ordine."],
    gref="trapassato_prossimo",
    t4="i tempi del racconto",
    pA=("Completa con il trapassato prossimo.",
        [("Quando mi sono svegliata, ___ tutta la notte. (nevicare)", "aveva nevicato"), ("Quando siamo arrivati, il treno ___ . (partire)", "era partito"),
         ("Non avevo fame perché ___ tardi. (mangiare, io)", "avevo mangiato"), ("Giulia non lo sapeva: nessuno glielo ___ . (dire)", "aveva detto"),
         ("Júlia non ___ mai un pupazzo di neve. (fare)", "aveva fatto")]),
    pAw="34mm",
    pB=[("Mentre ", ["tornavo", "sono tornata"], "tornavo", ", ho visto i ragazzi."),
        ("Davanti alla stazione ", ["sono scivolata", "scivolavo"], "sono scivolata", "."),
        ("Ieri ", ["ho caduto", "sono caduta"], "sono caduta", " sul ghiaccio."),
        ("Fuori ", ["faceva", "ha fatto"], "faceva", " freddo quando sono uscita.")],
    rule="<b>Imperfetto</b>: la situazione (<i>nevicava</i>). <b>Passato prossimo</b>: i fatti (<i>sono caduta</i>). <b>Trapassato prossimo</b>: un fatto <b>prima</b> di un altro fatto passato (<i>aveva già nevicato</i>).",
    use=["Che tempo faceva ieri quando sei uscito/a?", "Che cosa avevi già fatto oggi prima della lezione?",
         "Mentre venivi a casa, che cosa hai visto?", "C'è una cosa che non avevi mai fatto prima dei vent'anni?", "Hai mai perso un treno o un aereo? Che cosa era successo?"],
    n4="A: aveva nevicato, era partito, avevo mangiato, aveva detto, aveva fatto. B: tornavo · sono scivolata · sono caduta · faceva.",
    t5="raccontare un imprevisto",
    fl=(["cominciare", "andare avanti", "reagire", "chiudere"],
        ["Non sai che cosa mi è successo! · Una giornata incredibile.", "Prima… · Poi… · A un certo punto… · Nel frattempo…",
         "Mamma mia! · Davvero? · E poi? · Ti sei fatto/a male?", "Alla fine… · Per fortuna… · Tutto per niente!"]),
    pron=("Le esclamazioni salgono e poi scendono: <i>Mamma mia! Davvero? Che figura!</i>",
          "Ascolta e ripeti: «Mamma mia! Ti sei fatta male?» · «Per niente!»"),
    task=("Lo studente racconta un imprevisto (vero o inventato); l'insegnante reagisce e fa domande. Scegliete una situazione.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>un treno cancellato</li><li>le chiavi perse</li><li>un temporale</li><li>il telefono scarico</li><li>l'autobus sbagliato</li><li>una caduta</li></ul>",
          "A un certo punto… · Non avevo mai… · Per fortuna… · Alla fine…"),
    talk5=["Qual è la cosa più strana che ti è successa per strada?", "Ridi adesso di quell'episodio?"],
    n5=["curare l'intonazione delle reazioni.", "Lo studente usa i tre tempi del passato. Poi invertire i ruoli."],
    hA=("Il messaggio di Júlia a Marco. Scegli la forma giusta.",
        "<i>Marco, oggi non sono andata a Modena. {0} in stazione a piedi, ma il treno {1} appena stato cancellato. {2} molto e i binari {3} bianchi. Il fornitore {4} rimasto a casa: ci sentiamo con lui lunedì.</i>",
        [(["Sono arrivata", "Arrivavo"], "Sono arrivata"), (["era", "aveva"], "era"), (["Nevicava", "Nevicherà"], "Nevicava"),
         (["erano", "sono stati"], "erano"), (["era", "aveva"], "era")]),
    hB=("Unisci le due frasi con il trapassato prossimo.",
        [("Il treno è partito. Poi sono arrivata.", "Quando sono arrivata, il treno era già partito."),
         ("Ho chiuso la porta. Poi ho cercato le chiavi.", "Ho cercato le chiavi, ma avevo già chiuso la porta."),
         ("Ha nevicato. Poi siamo usciti.", "Quando siamo usciti, aveva già nevicato.")]),
    watch=[("Ho caduto per strada.", "<b>Sono caduta</b> per strada.", "<i>cadere</i> vuole <i>essere</i>."),
           ("Ho fatto male cadendo.", "<b>Mi sono fatta male</b> cadendo.", "<i>farsi male</i> = ferirsi."),
           ("Ha nevicato prima che sono uscita.", "<b>Aveva nevicato</b> prima che uscissi.", "prima di un altro passato: trapassato.")],
    write=("Racconta una giornata piena di imprevisti: che tempo faceva, che cosa è successo, che cosa era successo prima e come è finita.",
           "Non dimenticherò mai quel giorno. Quando mi sono svegliato/a…", ["imperfetto e passato prossimo", "due trapassati", "un'esclamazione"]),
    cando="So raccontare un imprevisto con i tempi del passato e reagire al racconto di un'altra persona.",
    nH="Prossima unità: <i>I saldi</i> (B1 47).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B1 Progresso 46 - La neve")
