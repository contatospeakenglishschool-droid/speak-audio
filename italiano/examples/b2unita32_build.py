# Speak! Indipendenza B2 - Unità 32 "E se aprissimo…?" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 32", audio_json=os.path.join(HERE, "audio_it-b2-unita-32.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-32", "32.1 E se aprissimo uno studio?", "32.2 Ripeti")

BODY = "<p style='margin:0 0 1mm'>Cara Júlia,</p><p style='margin:0 0 1mm'>ti avevo chiesto una settimana per fare bene i conti. Eccomi. Te lo scrivo perché a voce, lo so, mi confonderei.</p><p style='margin:0 0 1mm'>E se aprissimo uno studio insieme? Io e te, soci al cinquanta per cento. Tu hai le idee e sai ascoltare i clienti; io conosco i cantieri, le imprese e gli uffici del Comune. Da soli ce la caveremmo, ma insieme potremmo fare molto di più.</p><p style='margin:0 0 1mm'>Ho già visto un locale in via del Pratello: due stanze, tanta luce e un affitto ragionevole. Che ne diresti di andare a vederlo sabato mattina?</p><p style='margin:0 0 1mm'>Per cominciare, ognuno dovrebbe mettere diecimila euro. Se per te fossero troppi, potremmo dividere la somma in due rate. Si potrebbe partire a marzo, dopo aver chiuso i lavori che abbiamo adesso. Naturalmente ne parleremmo prima con il capo: non voglio fare niente di nascosto.</p><p style='margin:0 0 1mm'>Quanto al nome, avrei pensato a «Studio Ponte». Ma se ne avessi uno migliore, sarei felice di cambiarlo.</p><p style='margin:0 0 1mm'>Non ti chiedo di rispondermi subito. Ti andrebbe di parlarne domenica a pranzo? Porta pure tutti i tuoi dubbi. E se invece preferissi di no, resteremmo amici come prima.</p><p style='margin:0'>Un abbraccio, Marco</p>"

C = dict(
    level="B2", words="150–200",
    reading=dict(kicker="NUOVA E-MAIL · LUNEDÌ 20 NOVEMBRE · DA: MARCO", head="E se aprissimo uno studio?", body=BODY),
    nn="32", title="E se aprissimo…?", subtitle="La proposta di Marco · <b>proporre e controproporre</b>",
    cover=[("SAI FARE", "fare una proposta, discuterla e rilanciare con un'altra"),
           ("LINGUA", "e se aprissimo…? · che ne diresti di…? · avrei un dubbio"),
           ("PRONUNCIA", "l'intonazione che invita: <i>E se…? ↗</i>")],
    t1="una proposta",
    start=["Guarda la foto. Di che cosa stanno parlando, secondo te?", "Qual è l'ultima proposta che hai ricevuto?",
           "Entreresti in società con un amico? Perché?"],
    kw=[("chi possiede un'azienda insieme ad altri", "il socio"), ("i soldi che si pagano ogni mese per usare un locale", "l'affitto"),
        ("una parte di una somma che si paga in più volte", "la rata"), ("un'idea diversa presentata in risposta a un'altra", "la controproposta"),
        ("una cosa di cui non si è sicuri", "il dubbio"), ("equilibrato, giusto, non esagerato", "ragionevole")],
    use_words=["Nella tua città quanto è un affitto ragionevole?", "Con chi potresti essere socio? Perché?"],
    n1=["A: <i>il socio</i> = o sócio · <i>la rata</i> = a parcela · <i>l'affitto</i> = o aluguel.", "Ripresa B2 31: che cosa ha detto Marco al Bar Giulia? (ce l'ho messa tutta, me la cavo)."],
    aims=["E se aprissimo uno studio?: l'e-mail di Marco · Parliamone", "e se + congiuntivo imperfetto; che ne diresti di…; condizionale di cortesia",
          "La trattativa · ripeti (32.2) · l'intonazione", "La risposta con una controproposta · scrittura (150–200 parole)"],
    story="Lunedì 20 novembre 2028: MARCO scrive a JÚLIA la proposta annunciata al Bar Giulia: aprire uno studio insieme, soci al 50%, locale in via del Pratello, 10.000 euro a testa (anche in due rate), partenza a marzo, nome proposto «Studio Ponte», prima parlare con il capo. Chiede di parlarne domenica a pranzo. JÚLIA non ha ancora risposto.",
    prob="\"E se a gente abrisse…?\" = <b>e se aprissimo…?</b> (congiuntivo imperfetto, nunca <s>e se aprire</s> ou <s>apriremmo</s> depois de <i>se</i>). \"Que tal…?\" = <b>che ne diresti di</b> + infinito. <i>Ti andrebbe di…?</i> = você toparia…? O condizional suaviza: <i>vorrei, avrei un dubbio, potremmo</i> em vez de <i>voglio, ho, possiamo</i>.",
    real="In Italia due professionisti possono lavorare insieme come <b>studio associato</b> o come <b>società tra professionisti</b>; prima di firmare si va dal <b>commercialista</b>. <b>Via del Pratello</b> è una strada storica di Bologna, con i portici, piena di osterie e piccole botteghe.",
    tr=("E se aprissimo uno studio?", "Ripeti: proporre"),
    gist=("Leggi velocemente. Perché Marco scrive a Júlia?",
          ["per proporle di aprire uno studio insieme", "per comunicarle che lascia Bologna", "per chiederle un prestito"]),
    detail=("vf", "Leggi di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Marco preferisce spiegare tutto a voce.", "F"), ("I due sarebbero soci in parti uguali.", "V"),
             ("Il locale ha tre stanze.", "F"), ("La somma si potrebbe pagare in due volte.", "V"),
             ("Marco non vuole dire niente al capo.", "F"), ("Il nome dello studio si può ancora cambiare.", "V")]),
    talk2=["Quali sono i punti forti della proposta? E i rischi?", "Che cosa risponderesti al posto di Júlia?",
           "Certe cose è meglio scriverle o dirle a voce?"],
    n2=["B: 1 a voce si confonderebbe · 3 due stanze · 5 vuole parlarne prima con il capo.", "Poi sottolineare tutte le proposte nel testo."],
    gref="proposte_b2",
    t4="proporre e controproporre",
    pA=("Completa con il verbo al congiuntivo imperfetto o al condizionale.",
        [("E se ___ (aprire, noi) uno studio insieme?", "aprissimo"), ("E se ___ (cominciare, tu) con un solo cliente?", "cominciassi"),
         ("Che ne ___ (dire, tu) di vedere il locale sabato?", "diresti"), ("Ti ___ (andare) di parlarne a cena?", "andrebbe"),
         ("Se diecimila euro ___ (essere) troppi, potremmo pagare a rate.", "fossero")]),
    pAw="28mm",
    pB=[("E se ", ["prendessimo", "prenderemmo"], "prendessimo", " un locale più piccolo?"),
        ("Che ne diresti ", ["di aspettare", "aspettare"], "di aspettare", " fino a marzo?"),
        ("Scusa, ", ["avrei", "avessi"], "avrei", " un dubbio sull'affitto.")],
    rule="Per proporre: <b>e se + congiuntivo imperfetto?</b> (<i>e se aprissimo…?</i>), <b>che ne diresti di + infinito?</b>, <b>ti andrebbe di…?</b>, <b>si potrebbe…</b>. Il <b>condizionale</b> rende più gentili richieste e obiezioni: <i>avrei un dubbio, preferirei, sarebbe meglio</i>.",
    use=["E se facessimo lezione all'aperto? Rispondi.", "Che cosa proporresti per il prossimo fine settimana?",
         "Ti andrebbe di vivere un anno in Italia?", "Il tuo capo chiede troppo: come rispondi con gentilezza?", "E se potessi cambiare lavoro domani?"],
    n4="A: 1 -ssimo · 2 -ssi · 5 fossero.",
    t5="la trattativa",
    fl=(["proporre", "accettare", "obiettare", "rilanciare"],
        ["E se…? · Che ne diresti di…? · Ti andrebbe di…?", "Volentieri! · Mi sembra un'ottima idea. · Ci sto.",
         "Mi piace, però avrei un dubbio… · Non so se…", "E se invece…? · Sarebbe meglio… · Io proporrei di…"]),
    pron=("<i>E se…?</i> è un invito: la voce <b>sale</b> alla fine. Nell'obiezione la voce parte piano e <b>scende</b>: <i>Mi piace ↗, però avrei un dubbio ↘</i>. In <i>aprissimo</i> l'accento è su <b>-pris-</b>.",
          "Ascolta e ripeti: «E se aprissimo uno studio insieme?» · «L'idea mi piace, ma avrei un dubbio.»"),
    task=("La trattativa: l'insegnante è Marco, lo studente è Júlia. Devono accordarsi su quattro punti. Lo studente accetta almeno un punto, obietta e fa due controproposte. Poi lo studente propone una sua idea.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>quota: 10.000 € a testa</li><li>locale in via del Pratello</li><li>partenza a marzo</li><li>nome: «Studio Ponte»</li><li>orari e ferie</li><li>quando parlare al capo</li></ul>",
          "L'idea mi piace, però avrei un dubbio sui soldi. E se pagassimo in tre rate? Correggere il condizionale dopo se."),
    talk5=["Lavoro e amicizia si possono mescolare?", "Qual è la proposta più importante che hai accettato o rifiutato?"],
    n5=["Lo studente deve usare tre modi diversi di proporre e almeno un condizionale di cortesia.", "Ripresa B2 31: me la sento, ce la faccio."],
    hA=("Il messaggio di Júlia a Chiara. Scegli la forma giusta.",
        "<i>Chiara, Marco mi ha proposto di diventare sua socia! E se {0} stasera? Ti {1} di venire da me? {2} un consiglio. Che ne diresti {3} alle otto? Se tu {4} studiare, possiamo fare domani. Júlia</i>",
        [(["ne parlassimo", "ne parleremmo"], "ne parlassimo"), (["andrebbe", "andasse"], "andrebbe"), (["Vorrei", "Volessi"], "Vorrei"),
         (["di cenare", "a cenare"], "di cenare"), (["dovessi", "dovresti"], "dovessi")]),
    hB=("Correggi l'errore.",
        [("E se apriremmo un bar?", "E se aprissimo un bar?"), ("Che ne diresti andare al cinema?", "Che ne diresti di andare al cinema?"),
         ("Se avresti tempo, ci vediamo.", "Se avessi tempo, ci vedremmo.")]),
    watch=[("E se apriremmo uno studio?", "E se <b>aprissimo</b> uno studio?", "dopo <i>se</i>, congiuntivo."),
           ("Che ne diresti andare?", "Che ne diresti <b>di</b> andare?", "<i>di</i> + infinito."),
           ("Voglio un'altra proposta.", "<b>Vorrei</b> fare un'altra proposta.", "condizionale = cortesia.")],
    write=("Sei Júlia. Rispondi all'e-mail di Marco: ringrazia, di' che cosa ti convince, esprimi un dubbio e fai almeno due controproposte.",
           "Caro Marco, grazie per la tua e-mail…", ["almeno due <i>e se</i> + congiuntivo imperfetto",
                                                   "<i>che ne diresti di…</i> o <i>ti andrebbe di…</i>", "il condizionale di cortesia"]),
    cando="So fare una proposta, discuterla con gentilezza e presentare una controproposta.",
    nH="Prossima unità: <i>Malgrado tutto</i> (B2 33).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 32 - E se aprissimo")
