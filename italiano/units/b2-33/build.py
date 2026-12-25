# Speak! Indipendenza B2 - Unità 33 "Malgrado tutto" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 33", audio_json=os.path.join(HERE, "audio_it-b2-unita-33.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-33", "33.1 I pro e i contro", "33.2 Ripeti")

C = dict(
    level="B2", words="150–200",
    nn="33", title="Malgrado tutto", subtitle="I pro e i contro di Júlia · <b>le concessive avanzate</b>",
    cover=[("SAI FARE", "pesare i pro e i contro e decidere nonostante i dubbi"),
           ("LINGUA", "per quanto mi piaccia · pur essendo · comunque vada · a costo di"),
           ("PRONUNCIA", "la pausa e l'intonazione delle concessive")],
    t1="i pro e i contro",
    start=["Guarda la foto. Che cosa mettiamo sulla bilancia prima di decidere?", "Quando devi decidere, fai una lista?",
           "Hai mai fatto qualcosa nonostante la paura?"],
    kw=[("gli aspetti positivi e negativi di una scelta", "i pro e i contro"), ("il lavoro noioso di documenti e moduli", "la burocrazia"),
        ("il gruppo di persone o soci che lavorano insieme a un'attività", "la società"), ("la stanchezza dopo un grande sforzo", "la fatica"),
        ("discutere con rabbia", "litigare"), ("decidere di non avere una cosa che si vorrebbe", "rinunciare")],
    use_words=["A che cosa non rinunceresti mai?", "Con chi litighi per i soldi, se litighi?"],
    n1=["A: <i>la fatica</i> = o cansaço, o esforço · <i>litigare</i> = brigar · <i>la società</i> qui = a sociedade (empresa).", "Ripresa B2 32: la proposta di Marco. Che cosa aveva offerto?"],
    aims=["I pro e i contro: il pranzo di Júlia e Marco · Parliamone", "malgrado, nonostante, per quanto, comunque + cong.; pur + gerundio; a costo di",
          "Pro e contro · ripeti (33.2) · l'intonazione", "Un testo argomentativo su una scelta · scrittura (150–200 parole)"],
    story="Domenica 26 novembre 2028, pranzo in una trattoria di via del Pratello. JÚLIA porta un quaderno con i pro e i contro. Contro: lo stipendio sicuro, l'affitto, MARCO odia la burocrazia, il rischio per l'amicizia. Alla fine JÚLIA ACCETTA («malgrado tutto, ci sto») con due condizioni: parlare insieme con il capo domani e partire ad APRILE. Il nome sarà Studio Ponte. A Natale Júlia va in Brasile.",
    prob="\"Por mais que eu goste\" = <b>per quanto mi piaccia</b> (congiuntivo). <b>Malgrado / nonostante</b> + nome ou + congiuntivo; <b>anche se</b> + <b>indicativo</b>: <s>anche se sia tardi</s> → <b>anche se è tardi</b>. \"Aconteça o que acontecer\" = <b>comunque vada</b>. \"Mesmo estando\" = <b>pur essendo</b>: <s>pur sono</s>.",
    real="In Italia, per aprire una società tra due persone, si scrive un <b>atto costitutivo</b> con le regole: quote, compiti, uscita di un socio. A pranzo la <b>domenica</b> le trattorie sono piene: conviene <b>prenotare</b>. Il <b>Sangiovese</b> è il vino rosso più tipico della Romagna.",
    tr=("I pro e i contro", "Ripeti: malgrado tutto"),
    gist=("In trattoria, Júlia apre il quaderno. Ascolta. Che cosa decide?",
          ["accetta, ma con due condizioni", "rifiuta perché ha troppa paura", "rimanda la decisione a Natale"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Júlia comincia dai pro.", "F"), ("Hanno già due clienti interessati.", "V"),
             ("Júlia rinuncerebbe volentieri al Brasile a Natale.", "F"), ("A Marco la burocrazia non piace.", "V"),
             ("Vogliono scrivere le regole prima di cominciare.", "V"), ("Lo studio partirà a marzo.", "F")]),
    talk2=["Quale «contro» ti sembra più serio?", "Júlia fa bene ad accettare? Perché?",
           "Lavoreresti con il tuo migliore amico?"],
    n2=["B: 1 comincia dai contro · 3 non rinuncia al Brasile · 6 partirà ad aprile.", "Poi cercare le espressioni che introducono un ostacolo."],
    gref="concessive_b2",
    t4="le concessive",
    pA=("Completa con la forma giusta.",
        [("Per quanto il lavoro mi ___ (piacere), voglio cambiare.", "piaccia"), ("Malgrado ___ (piovere), siamo usciti.", "piovesse"),
         ("Pur ___ (avere) paura, ha accettato.", "avendo"), ("Comunque ___ (andare), sono contento.", "vada"),
         ("A costo di ___ (dormire) poco, finisco oggi.", "dormire")]),
    pAw="28mm",
    pB=[("", ["Anche se", "Malgrado"], "Anche se", " è tardi, resto ancora."),
        ("", ["Nonostante", "Anche se"], "Nonostante", " la fatica, sono felice."),
        ("Pur ", ["essendo", "sono"], "essendo", " stanca, Júlia è venuta.")],
    rule="<b>anche se + indicativo</b>; <b>malgrado, nonostante, sebbene, per quanto + congiuntivo</b>; <b>malgrado / nonostante + nome</b>; <b>pur + gerundio</b> (stesso soggetto); <b>comunque + congiuntivo</b> (in qualsiasi modo); <b>a costo di + infinito</b> (anche pagando questo prezzo).",
    use=["Nonostante tutto, che cosa ti piace del tuo lavoro?", "Per quanto tu studi, che cosa resta difficile in italiano?",
         "Che cosa faresti a costo di dormire poco?", "Comunque vada questa settimana, che cosa farai domenica?", "Pur avendo poco tempo, che cosa fai sempre?"],
    n4="A: 2 passato → congiuntivo imperfetto. B: 1 indicativo · 2 nome.",
    t5="pro e contro",
    fl=(["introdurre un pro", "introdurre un contro", "concedere", "decidere"],
        ["Il vantaggio è che… · Per di più…", "Il problema è che… · D'altra parte…",
         "Per quanto… + cong. · È vero, però… · Pur + gerundio", "Malgrado tutto, … · A conti fatti, … · Ci sto."]),
    pron=("La concessiva si dice con voce <b>alta e sospesa</b>, poi una pausa; la frase principale <b>scende</b>: <i>Per quanto mi piaccia ↗ … ho paura ↘</i>. In <i>malgrado</i> l'accento è su <b>-gra-</b>.",
          "Ascolta e ripeti: «Malgrado tutto, ci sto.» · «Comunque vada, ne sarà valsa la pena.»"),
    task=("Pro e contro: lo studente sceglie una decisione e fa due colonne; poi la difende. L'insegnante fa l'avvocato del diavolo: a ogni pro risponde con un contro, e lo studente concede e rilancia.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>lavorare da casa</li><li>vivere in centro</li><li>comprare un'auto</li><li>adottare un cane</li><li>cambiare città</li><li>tornare a studiare</li></ul>",
          "Per quanto costi molto, vivere in centro mi fa risparmiare tempo. Correggere l'indicativo dopo per quanto e il congiuntivo dopo anche se."),
    talk5=["Qual è la cosa migliore che hai fatto nonostante tutti ti dicessero di no?", "Meglio pentirsi di aver provato o di non aver provato?"],
    n5=["Lo studente deve usare almeno tre concessive diverse, una con pur + gerundio.", "Ripresa B2 32: e se + congiuntivo imperfetto."],
    hA=("Il messaggio di Júlia ai genitori. Scegli la forma giusta.",
        "<i>Cari mamma e papà, apro uno studio con Marco! {0} abbia paura, sono felice. {1} è un rischio, ci ho pensato bene. {2} avendo un po' di risparmi, dovrò stare attenta. Comunque {3}, a Natale vengo, a costo di {4} il computer in vacanza. Baci, Júlia</i>",
        [(["Sebbene", "Anche se"], "Sebbene"), (["Anche se", "Malgrado"], "Anche se"), (["Pur", "Per"], "Pur"),
         (["vada", "va"], "vada"), (["portare", "porti"], "portare")]),
    hB=("Correggi l'errore.",
        [("Anche se sia tardi, esco.", "Anche se è tardi, esco."), ("Per quanto mi piace, è caro.", "Per quanto mi piaccia, è caro."),
         ("Pur sono stanco, lavoro.", "Pur essendo stanco, lavoro.")]),
    watch=[("Anche se sia difficile…", "Anche se <b>è</b> difficile…", "<i>anche se</i> + indicativo."),
           ("Malgrado che io ho poco tempo…", "Malgrado <b>abbia</b> poco tempo…", "<i>malgrado</i> + congiuntivo."),
           ("Comunque va, ci provo.", "Comunque <b>vada</b>, ci provo.", "<i>comunque</i> + congiuntivo.")],
    write=("Testo argomentativo: scegli una decisione importante (lavorare in proprio, vivere all'estero…), presenta i pro e i contro e spiega che cosa faresti.",
           "Molti si chiedono se convenga…", ["almeno tre concessive diverse", "<i>da un lato… dall'altro</i>", "una conclusione con <i>malgrado tutto</i> o <i>a conti fatti</i>"]),
    cando="So pesare i pro e i contro di una scelta e usare le concessive per rispondere alle obiezioni.",
    nH="Prossima unità: <i>Al convegno</i> (B2 34).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 33 - Malgrado tutto")
