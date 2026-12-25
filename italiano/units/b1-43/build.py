# Speak! Progresso B1 - Unità 43 "In farmacia e dal medico" - formato ridotto (italiano/lean_b1.py, level B1)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Progresso"
setup(band="B1 · UNITÀ 43", audio_json=os.path.join(HERE, "audio_it-b1-unita-43.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b1-unita-43", "43.1 In farmacia e dal medico", "43.2 Ripeti")

C = dict(
    nn="43", title="In farmacia e dal medico", subtitle="Júlia ha l'influenza · <b>spiegare i sintomi e capire i consigli</b>",
    cover=[("SAI FARE", "dire come ti senti e seguire un consiglio"),
           ("LINGUA", "è meglio che stia · bisogna che beva · dovrebbe"),
           ("PRONUNCIA", "sc, sci: sciroppo")],
    t1="la salute",
    start=["Guarda la foto. Come si sente questa persona?", "Che cosa fai quando hai il raffreddore?",
           "Vai subito dal medico o aspetti? Perché?"],
    kw=[("si usa per misurare la febbre", "il termometro"), ("un liquido che si prende per la tosse", "lo sciroppo"),
        ("si sciolgono in bocca per la gola", "le pastiglie"), ("il foglio del medico per comprare certe medicine", "la ricetta"),
        ("il documento che dice al lavoro che sei malato", "il certificato"), ("una malattia d'inverno con febbre", "l'influenza")],
    use_words=["Hai un termometro a casa?", "Ti è mai servito un certificato per il lavoro?"],
    n1=["A: <i>lo sciroppo</i> = o xarope · <i>la ricetta</i> = a receita (anche di cucina) · <i>le pastiglie</i> = as pastilhas.", "Ripresa B1 42: la lampada è arrivata? Chi l'aveva?"],
    aims=["Júlia in farmacia e dal medico · Parliamone", "i consigli: è meglio che / bisogna che + congiuntivo; dovrebbe + infinito",
          "Lingua per la salute · ripeti (43.2) · dal medico", "Un messaggio al lavoro · scrittura (100–150 parole)"],
    story="Giovedì 13 gennaio 2028. JÚLIA ha mal di gola e tosse: il FARMACISTA le dà pastiglie e sciroppo. Lunedì 17 va dalla DOTTORESSA: è un'influenza, niente antibiotico, a casa fino a mercoledì con il certificato. In studio c'è una consegna.",
    prob="<b>Mi fa male</b> la testa / <b>mi fanno male</b> le gambe (non <s>ho dolore in</s>). <i>Estou gripado</i> = <b>ho l'influenza</b>. <i>Receita</i> del medico e di cucina = <b>ricetta</b>. Dopo <b>è meglio che</b> e <b>bisogna che</b> va il congiuntivo: <i>che stia, che beva</i>.",
    real="Con la <b>tessera sanitaria</b> si va dal <b>medico di base</b>. La farmacia di turno è aperta anche di notte e la domenica. L'antibiotico si compra solo con la <b>ricetta</b>. Per le emergenze si chiama il <b>112</b>.",
    tr=("In farmacia e dal medico", "Ripeti: la salute"),
    gist=("Ascolta. Che cosa ha Júlia?",
          ["un'influenza", "un'allergia", "un problema ai polmoni"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Júlia sta male da una settimana.", "F"), ("Il farmacista le dà pastiglie e sciroppo.", "V"),
             ("Júlia è allergica a una medicina.", "F"), ("Nel fine settimana ha avuto la febbre.", "V"),
             ("Deve prendere l'antibiotico.", "F"), ("Può tornare in studio martedì.", "F")]),
    talk2=["La dottoressa ha ragione? La salute viene sempre prima?", "Da te si va prima in farmacia o dal medico?",
           "Che cosa faresti al posto di Júlia con la consegna?"],
    n2=["B: 1 da ieri sera · 3 a nessuna · 5 non serve · 6 resta a casa fino a mercoledì.", "Poi: trovare i consigli nel dialogo (ne prenda, vada, è meglio che, bisogna che, dovrebbe)."],
    gref="congiuntivo_sistema",
    t4="dare consigli",
    pA=("Completa con il congiuntivo presente.",
        [("È meglio che Lei ___ a casa. (stare)", "stia"), ("Bisogna che tu ___ molta acqua. (bere)", "beva"),
         ("È importante che ___ la febbre. (misurare, tu)", "misuri"), ("Bisogna che ___ dal medico. (andare, Lei)", "vada"),
         ("È meglio che non ___ tardi. (uscire, voi)", "usciate")]),
    pAw="28mm",
    pB=[("Mi ", ["fa", "fanno"], "fanno", " male le gambe."),
        ("Dovrebbe ", ["riposarsi", "si riposi"], "riposarsi", "."),
        ("Le pastiglie? ", ["Ne", "Le"], "Ne", " prenda una ogni quattro ore."),
        ("Se la febbre non passa, ", ["vada", "va"], "vada", " dal medico.")],
    rule="Consiglio gentile: <b>dovrebbe / dovresti</b> + infinito. Con <b>è meglio che, bisogna che, è importante che</b>: congiuntivo presente. Ordine con il Lei: <b>prenda, vada, si accomodi</b>.",
    use=["Ho mal di schiena. Che cosa mi consigli?", "Che cosa bisogna che faccia una persona che dorme male?",
         "Che cosa dovresti fare per la tua salute?", "È meglio che un bambino con la febbre vada a scuola? Perché?", "Che cosa ti dice sempre il tuo medico?"],
    n4="A: stia, beva, misuri, vada, usciate. B: fanno · riposarsi · Ne · vada.",
    t5="dal medico",
    fl=(["dire i sintomi", "dire da quando", "chiedere consiglio", "capire il medico"],
        ["Ho mal di gola. · Mi fa male la testa.", "Da ieri sera. · Da tre giorni.",
         "Che cosa posso prendere? · Posso andare a lavorare?", "Apra la bocca. · Respiri. · Si riposi."]),
    pron=("<i>Sci</i> si dice come il <i>ch</i> di <i>chave</i>: <i>sciroppo, sciarpa, uscire</i>. <i>Sch</i> suona <i>sk</i>: <i>schiena</i>.",
          "Ascolta e ripeti: «È meglio che la misuri.» · «Bisogna che beva molto.»"),
    task=("Role-play: lo studente è il paziente, l'insegnante è il farmacista e poi il medico. Scegliete un problema.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>il raffreddore</li><li>il mal di stomaco</li><li>il mal di schiena</li><li>un'allergia</li><li>una caviglia gonfia</li><li>l'insonnia</li></ul>",
          "Mi fa male… · Da… · Che cosa mi consiglia? · Devo…?"),
    talk5=["Segui sempre i consigli del medico?", "Qual è il rimedio della tua famiglia contro il raffreddore?"],
    n5=["curare sci e sch.", "Nel ruolo di paziente e poi di medico: il medico dà almeno tre consigli con forme diverse."],
    hA=("Il messaggio di Júlia a Marco. Scegli la forma giusta.",
        "<i>Marco, ho l'influenza. La dottoressa dice che bisogna che {0} a casa fino a mercoledì. Mi {1} male la testa. {2} mandato il certificato. È meglio che la consegna la {3} tu; i disegni {4} mando stasera.</i>",
        [(["stia", "sto"], "stia"), (["fa", "fanno"], "fa"), (["Ti ho", "Ti sono"], "Ti ho"),
         (["faccia", "fai"], "faccia"), (["te li", "ti li"], "te li")]),
    hB=("Dai un consiglio con la forma tra parentesi.",
        [("Ho la tosse. (dovresti)", "Dovresti prendere uno sciroppo."), ("Sono stanco. (è meglio che)", "È meglio che tu dorma di più."),
         ("Ho la febbre alta. (bisogna che)", "Bisogna che tu chiami il medico.")]),
    watch=[("Ho dolore di testa forte.", "<b>Mi fa molto male</b> la testa.", "<i>mi fa male</i> / <i>ho mal di</i>."),
           ("Sono con febbre.", "<b>Ho la febbre</b>.", "<i>avere la febbre</i>."),
           ("È meglio che stai a casa.", "È meglio che <b>tu stia</b> a casa.", "congiuntivo dopo <i>è meglio che</i>.")],
    write=("Sei malato/a: scrivi al tuo capo. Spiega che cosa hai, che cosa ha detto il medico, quando torni e come organizzi il lavoro.",
           "Buongiorno, purtroppo non posso venire in ufficio perché…", ["bisogna che / è meglio che", "un passato prossimo", "un saluto"]),
    cando="So spiegare i sintomi in farmacia e dal medico e dare o capire un consiglio.",
    nH="Prossima unità: <i>La cena del rientro</i> (B1 44).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B1 Progresso 43 - In farmacia e dal medico")
