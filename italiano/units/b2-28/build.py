# Speak! Indipendenza B2 - Unità 28 "Sia che resti, sia che parta" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 28", audio_json=os.path.join(HERE, "audio_it-b2-unita-28.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-28", "28.1 Restare o partire?", "28.2 Ripeti")

C = dict(
    level="B2", words="150–200",
    nn="28", title="Sia che resti, sia che parta", subtitle="Bruno davanti a un bivio · <b>sia… sia, né… né, non solo… ma anche</b>",
    cover=[("SAI FARE", "valutare le alternative di una scelta difficile"),
           ("LINGUA", "sia che resti, sia che parta · né la borsa né un contratto"),
           ("PRONUNCIA", "<i>sia</i>, <i>né</i> e l'intonazione a due tempi")],
    t1="Davanti a un bivio",
    start=["Guarda la foto. Chi parte, secondo te, e perché?", "Qual è stata la scelta più difficile della tua vita?",
           "Andresti a vivere un anno in un altro Paese? Quale?"],
    kw=[("il punto in cui una strada si divide, e bisogna scegliere", "il bivio"), ("la tristezza per persone o luoghi lontani", "la nostalgia"),
        ("il luogo dove si conservano documenti antichi", "l'archivio"), ("i soldi che aiutano uno studente a studiare", "la borsa di studio"),
        ("dire di no a qualcosa a cui si ha diritto o che si desidera", "rinunciare"), ("spostare a una data più avanti", "rimandare")],
    use_words=["Di che cosa avresti più nostalgia lontano dal Brasile?", "Hai mai rinunciato a qualcosa di importante?"],
    n1=["A: <i>il bivio</i> = a encruzilhada · <i>la borsa di studio</i> = a bolsa · <i>rimandare</i> = adiar.", "Ripresa: la laurea di Bruno (B2 27); le lettere degli emigranti (B2 15); la magistrale."],
    aims=["Restare o partire? La scelta di Bruno · Parliamone", "sia… sia; non solo… ma anche; né… né; sia che… sia che + congiuntivo",
          "Il consigliere · ripeti (28.2) · l'intonazione", "L'e-mail di Bruno ai genitori · scrittura (150–200 parole)"],
    story="Sabato 28 ottobre 2028, sera, sulla terrazza di Júlia. BRUNO ha ricevuto un'e-mail: l'Arquivo Público Mineiro (Belo Horizonte) cerca un ricercatore per un anno sugli immigrati italiani. Deve rispondere entro il 15 novembre; la borsa per la magistrale esce a dicembre. CHIARA (Medicina) teme un anno lontano; JÚLIA ricorda quando è arrivata senza né la lingua né la città. Piano: chiedere alla professoressa se la magistrale si può rimandare e all'archivio se bastano sei mesi. Bruno NON ha ancora deciso.",
    prob="\"Quer você fique, quer vá embora\" = <b>sia che tu resti, sia che tu parta</b> (congiuntivo; verbos em -are → <i>-i</i>, em -ere/-ire → <i>-a</i>). Com <b>né… né</b> depois do verbo, o <i>non</i> é obrigatório: <s>voglio né restare né partire</s> → <b>non voglio</b>. Cuidado com o portunhol: <i>ma anche</i>, não <s>mas anche</s>; <i>sia</i>, não <s>seja</s>.",
    real="La <b>laurea magistrale</b> dura <b>due anni</b> (120 crediti) e viene dopo la triennale. Le <b>borse di studio</b> si chiedono con un bando, che ha requisiti e scadenze. Tra il 1875 e l'inizio del Novecento molti italiani sono emigrati in Brasile, anche in <b>Minas Gerais</b>: l'<b>Arquivo Público Mineiro</b> conserva documenti sugli immigrati.",
    tr=("Restare o partire?", "Ripeti: sia… sia, né… né"),
    gist=("Sulla terrazza, Bruno legge un'e-mail. Ascolta. Qual è il problema?",
          ["deve rispondere prima di sapere se avrà la borsa", "non ha superato l'esame della magistrale", "i genitori vogliono che torni subito"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Il lavoro in Brasile dura un anno.", "V"), ("Bruno deve rispondere entro il quindici dicembre.", "F"),
             ("Ha già una borsa di studio per la magistrale.", "F"), ("Júlia, da nuova a Bologna, non conosceva la lingua.", "V"),
             ("Chiara studia Medicina.", "V"), ("Alla fine Bruno decide di partire.", "F")]),
    talk2=["Perché Chiara dice «Meno male che ci sono anch'io nella lista»?", "Che cosa consiglieresti tu a Bruno?",
           "Hai mai dovuto rispondere prima di avere tutte le informazioni?"],
    n2=["B: 2 quindici novembre · 3 non ha né borsa né contratto · 6 non ha ancora deciso.", "Prima della grammatica: cercare nel dialogo le coppie (o… o, non solo… ma anche, sia… sia, né… né, sia che… sia che)."],
    gref="correlative_b2",
    t4="sia… sia, né… né",
    pA=("Completa con: sia… sia · non solo… ma anche · né… né · o… o · sia che (con il congiuntivo).",
        [("___ accetti, sia che rifiuti, perdo qualcosa.", "Sia che"), ("Non ho ___ il tempo né i soldi per viaggiare.", "né"),
         ("È non solo bravo, ___ generoso.", "ma anche"), ("Deciditi: ___ vieni con noi o resti a casa.", "o"),
         ("Che tu ___ (partire) o che tu resti, ti aiutiamo.", "parta")]),
    pAw="28mm",
    pB=[("Sia che ", ["piova", "piove"], "piova", ", sia che no, usciamo."),
        ("Non voglio ", ["né restare né partire", "o restare né partire"], "né restare né partire", " domani."),
        ("Sia Bruno sia Chiara ", ["studiano", "studia"], "studiano", " a Bologna.")],
    rule="<b>sia… sia</b> e <b>non solo… ma anche</b> sommano; <b>né… né</b> nega (dopo il verbo serve <i>non</i>); <b>o… o</b> fa scegliere. <b>Sia che… sia che + congiuntivo</b> (o <i>che… o</i>) = il risultato non cambia: <i>sia che tu resti, sia che tu parta, ti vogliamo bene</i>.",
    use=["Che cosa ti piace sia del Brasile sia dell'Italia?", "Una città dove non vivresti né d'estate né d'inverno?",
         "Il tuo lavoro ti dà non solo uno stipendio, ma anche…?", "Nel weekend: o esci o…?", "Che ti piaccia o no, che cosa devi fare ogni settimana?"],
    n4="A: 1 sia che + cong. · 2 né · 3 ma anche · 4 o · 5 parta. B: 1 congiuntivo · 2 non… né… né · 3 plurale.",
    t5="il consigliere",
    fl=(["pesare le alternative", "esprimere un dubbio", "consigliare", "concludere"],
        ["Da una parte…, dall'altra… · O… o…", "Non so né se né quando… · Il problema è che…",
         "Al posto tuo, io… · Perché non chiedi se…?", "Sia che resti, sia che parta, … · Che tu lo voglia o no, …"]),
    pron=("<i>Sia</i> ha due suoni uniti [sì-a]; <i>né</i> ha la <i>e</i> chiusa e tonica. La voce <b>sale</b> nella prima parte e <b>scende</b> nella seconda: <i>sia che resti ↗, sia che parta ↘</i>.",
          "Ascolta e ripeti: «O resto a Bologna o torno a casa.» · «Sia che accetti, sia che rifiuti, rischio qualcosa.»"),
    task=("Il consigliere: lo studente sceglie un bivio (vero o inventato) e presenta le due strade; l'insegnante fa domande. Poi cambiano ruolo: l'insegnante è Bruno e lo studente gli dà un consiglio.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>cambiare lavoro o restare</li><li>città o campagna</li><li>studiare all'estero</li><li>comprare o affittare</li><li>da una parte… dall'altra…</li><li>al posto tuo…</li></ul>",
          "Sia che accetti, sia che no, avrò dei dubbi: da una parte lo stipendio, dall'altra la famiglia… Correggere l'indicativo dopo sia che e il non mancante con né… né."),
    talk5=["Per un'occasione di lavoro, lasceresti la persona che ami per un anno?", "Meglio decidere con la testa o con il cuore?"],
    n5=["Lo studente deve usare almeno due volte sia che + congiuntivo e una volta né… né.", "Ripresa B2 24: a patto che, salvo che."],
    hA=("L'e-mail di Bruno ai genitori. Scegli la forma giusta.",
        "<i>Cari mamma e papà, ho una notizia: mi offrono un lavoro a Belo Horizonte. Sono contento, {0} preoccupato. Non ho ancora deciso, {1} ho parlato con la professoressa. Da una parte c'è la famiglia, {2} c'è Chiara. Sia che {3}, sia che rimanga, vi chiamo domenica. Per ora non ho {4} la borsa né il contratto. Un abbraccio, Bruno</i>",
        [(["ma anche", "né"], "ma anche"), (["né", "o"], "né"), (["dall'altra", "d'altra"], "dall'altra"),
         (["torni", "torno"], "torni"), (["né", "o"], "né")]),
    hB=("Correggi l'errore.",
        [("Sia che parte, sia che resta, va bene.", "Sia che parta, sia che resti, va bene."), ("Ho né fame né sete.", "Non ho né fame né sete."),
         ("È bello non solo, mas anche caro.", "È non solo bello, ma anche caro.")]),
    watch=[("Sia che resti, sia che parti (tu).", "Sia che tu resti, sia che tu part<b>a</b>.", "-ire → congiuntivo in <i>-a</i>."),
           ("Voglio né restare né partire.", "<b>Non</b> voglio né restare né partire.", "né dopo il verbo vuole <i>non</i>."),
           ("Non solo studio, mas anche lavoro.", "Non solo studio, <b>ma</b> anche lavoro.", "<i>ma</i>, senza <i>s</i>.")],
    write=("Scrivi a un amico di una scelta difficile (vera o inventata): presenta le due strade, i vantaggi, i dubbi e la tua decisione, o perché non hai ancora deciso.",
           "Caro amico, ho un problema e vorrei il tuo parere…", ["almeno una volta <i>sia che… sia che</i> + congiuntivo",
                                                              "<i>non solo… ma anche</i> e <i>né… né</i>", "<i>da una parte… dall'altra</i>"]),
    cando="So valutare le alternative di una scelta con sia… sia, né… né e non solo… ma anche.",
    nH="Prossima unità: <i>Riassumere</i> (B2 29).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 28 - Sia che resti, sia che parta")
