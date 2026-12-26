# Speak! Progresso B1 - Unità 48 "La Befana" - formato ridotto (italiano/lean_b1.py, level B1)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Progresso"
setup(band="B1 · UNITÀ 48", audio_json=os.path.join(HERE, "audio_it-b1-unita-48.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b1-unita-48", "48.1 La Befana", "48.2 Ripeti")

C = dict(
    nn="48", title="La Befana", subtitle="Una vecchia calza · <b>raccontare tradizioni e ricordi d'infanzia</b>",
    cover=[("SAI FARE", "raccontare com'erano le feste da piccolo/a"),
           ("LINGUA", "avevo cinque anni · lasciavo · ho scoperto"),
           ("PRONUNCIA", "le vocali chiare: nonna, noci")],
    t1="i ricordi d'infanzia",
    start=["Guarda la foto. Chi è, secondo te?", "Qual era la tua festa preferita da piccolo/a?",
           "Quale oggetto della tua infanzia conservi ancora?"],
    kw=[("la si appende e si riempie di dolci", "la calza"), ("nero, si mette nella calza ai bambini cattivi", "il carbone"),
        ("la scena della nascita di Gesù fatta con statuine", "il presepe"), ("un frutto piccolo e arancione d'inverno", "il mandarino"),
        ("un momento del passato che si tiene nella memoria", "il ricordo"), ("quello che provi quando la realtà è peggio di ciò che speravi", "la delusione")],
    use_words=["Qual è il tuo ricordo più antico?", "Nella tua famiglia si fa il presepe?"],
    n1=["A: <i>il presepe</i> = o presépio · <i>il carbone</i> = o carvão · <i>il ricordo</i> = a lembrança.", "Ripresa B1 47: il maglione. Che cosa aveva di sbagliato?"],
    aims=["La signora Rossi ricorda la Befana · Parliamone", "imperfetto per le abitudini, passato prossimo per i fatti",
          "Lingua dei ricordi · ripeti (48.2) · l'intervista", "Un ricordo d'infanzia · scrittura (100–150 parole)"],
    story="Venerdì 4 febbraio 2028, a casa della SIGNORA ROSSI. JÚLIA vede una vecchia calza. La signora racconta la Befana di quando era bambina: mandarini, noci, carbone del forno di sua madre, il vino sul tavolo (lo beveva il padre). Júlia ricorda il 6 gennaio a Belo Horizonte, con il presepe e il caldo.",
    prob="<i>Eu costumava deixar</i> = <b>lasciavo</b> (non serve un verbo speciale). <i>Quando eu tinha cinco anos</i> = <b>quando avevo cinque anni</b>. <b>Ci credo</b> = <i>acredito nisso</i>; <b>credo alla Befana</b>.",
    real="Il 6 gennaio è l'<b>Epifania</b>, festa nazionale. La Befana arriva di notte sulla scopa: ai bambini porta dolci o <b>carbone</b> (oggi quello di zucchero). In molte piazze, come in <b>piazza Navona</b> a Roma, c'è il mercatino.",
    tr=("La Befana", "Ripeti: i ricordi"),
    gist=("Ascolta. Di che cosa parlano?",
          ["dei ricordi delle feste d'infanzia", "di un regalo per un bambino", "di un viaggio in Brasile"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("La calza l'ha fatta la madre della signora.", "V"), ("Nella calza c'erano solo dolci.", "F"),
             ("La signora lasciava del latte sul tavolo.", "F"), ("Il vino lo beveva suo padre.", "V"),
             ("Júlia da piccola aspettava la Befana.", "F"), ("In Brasile a gennaio faceva molto caldo.", "V")]),
    talk2=["La signora ha fatto bene a non dire niente per due anni?", "È giusto far credere ai bambini alla Befana?",
           "Quale tradizione del tuo paese vorresti far conoscere?"],
    n2=["B: 2 anche carbone · 3 un bicchiere di vino · 5 non avevano la Befana.", "Poi: dividere i verbi del dialogo in abitudini e fatti."],
    gref="imperfetto_passato_prossimo",
    t4="abitudini e fatti",
    pA=("Completa con l'imperfetto o il passato prossimo.",
        [("Da piccola ___ alla Befana. (credere, io)", "credevo"), ("Ogni sera mia nonna ci ___ una storia. (raccontare)", "raccontava"),
         ("A nove anni ___ la verità. (scoprire, io)", "ho scoperto"), ("Quando ero bambino, d'estate ___ al mare. (andare, noi)", "andavamo"),
         ("Una volta mio fratello ___ tutti i dolci. (mangiare)", "ha mangiato")]),
    pAw="30mm",
    pB=[("Da bambino ", ["giocavo", "ho giocato"], "giocavo", " ogni giorno in cortile."),
        ("Quel Natale ", ["ho ricevuto", "ricevevo"], "ho ricevuto", " una bicicletta."),
        ("La Befana? Non ", ["ci", "ne"], "ci", " credo più."),
        ("Mia madre ", ["faceva", "ha fatto"], "faceva", " sempre la torta la domenica.")],
    rule="<b>Imperfetto</b>: abitudini, descrizioni, età (<i>lasciavo, avevo cinque anni</i>). <b>Passato prossimo</b>: un fatto una volta (<i>l'ho scoperto a nove anni</i>). Parole utili: <i>da piccolo, di solito, ogni anno / una volta, quel giorno</i>.",
    use=["Com'era la tua casa quando eri piccolo/a?", "Che cosa facevi di solito la domenica?",
         "C'è un giorno d'infanzia che non hai mai dimenticato? Che cosa è successo?", "Credevi a qualche personaggio magico? Quando hai scoperto la verità?", "Che cosa ti cucinavano da bambino/a?"],
    n4="A: credevo, raccontava, ho scoperto, andavamo, ha mangiato. B: giocavo · ho ricevuto · ci · faceva.",
    t5="l'intervista sui ricordi",
    fl=(["cominciare un ricordo", "dire le abitudini", "raccontare un fatto", "reagire"],
        ["Quando ero piccolo/a… · Da bambino/a…", "Ogni anno… · Di solito… · La sera…",
         "Una volta… · Quel giorno… · A un certo punto…", "Davvero? · Che bello! · Che delusione!"]),
    pron=("Le vocali italiane restano chiare, anche se non sono accentate: <i>nonna</i> (non «nonnâ»), <i>noci, carbone</i>.",
          "Ascolta e ripeti: «Quando avevo cinque anni.» · «Da piccola aiutavo mia nonna.»"),
    task=("Lo studente intervista l'insegnante sulla sua infanzia, poi i ruoli si invertono. Scegliete tre temi.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>le feste</li><li>la scuola</li><li>i giochi</li><li>il cibo</li><li>le vacanze</li><li>i nonni</li></ul>",
          "Quando eri piccolo/a…? · Di solito… · Una volta… · Davvero?"),
    talk5=["Era meglio essere bambini allora o oggi?", "Che cosa vorresti che i bambini di oggi conoscessero?"],
    n5=["curare le vocali finali.", "Almeno quattro verbi all'imperfetto e due al passato prossimo. Prendere nota di un ricordo per la prossima lezione."],
    hA=("Il messaggio di Júlia a Davide. Scegli la forma giusta.",
        "<i>Davide, la signora Rossi mi {0} vedere la sua calza. Da bambina la {1} ogni anno. Suo padre {2} il vino della Befana! Lei l'{3} a nove anni. E tu, da piccolo, che cosa {4} nella calza?</i>",
        [(["ha fatto", "faceva"], "ha fatto"), (["appendeva", "ha appeso"], "appendeva"), (["beveva", "berrà"], "beveva"),
         (["ha scoperto", "scopriva"], "ha scoperto"), (["trovavi", "troverai"], "trovavi")]),
    hB=("Rispondi con una frase completa.",
        [("Che cosa facevi a Natale da piccolo/a?", "… (risposta libera: imperfetto)"), ("Qual è il regalo che hai ricevuto e non dimentichi?", "… (risposta libera: passato prossimo)"),
         ("Quanti anni avevi quando hai cominciato la scuola?", "… (Avevo … anni.)")]),
    watch=[("Quando avevo stato piccolo.", "Quando <b>ero</b> piccolo.", "descrizione: imperfetto di <i>essere</i>."),
           ("Ho avuto cinque anni e lasciavo il vino.", "<b>Avevo</b> cinque anni.", "l'età: imperfetto."),
           ("Io credevo a la Befana.", "Io credevo <b>alla</b> Befana.", "<i>a</i> + <i>la</i> = <i>alla</i>.")],
    write=("Racconta un ricordo di festa della tua infanzia: com'era, che cosa facevate di solito e che cosa è successo una volta.",
           "Quando ero piccolo/a, la festa che aspettavo di più era…", ["abitudini all'imperfetto", "un fatto al passato prossimo", "che cosa pensi oggi"]),
    cando="So raccontare tradizioni e ricordi d'infanzia.",
    nH="Prossima unità: <i>Ho perso il portafoglio</i> (B1 49).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B1 Progresso 48 - La Befana")
