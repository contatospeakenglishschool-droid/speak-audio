# Speak! Progresso B1 - Unità 44 "La cena del rientro" - formato ridotto (italiano/lean_b1.py, level B1)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Progresso"
setup(band="B1 · UNITÀ 44", audio_json=os.path.join(HERE, "audio_it-b1-unita-44.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b1-unita-44", "44.1 La cena del rientro", "44.2 Ripeti")

C = dict(
    nn="44", title="La cena del rientro", subtitle="Otto persone, cinque sedie · <b>organizzare una cena e parlare di quantità</b>",
    cover=[("SAI FARE", "fare la lista della spesa e organizzare una cena"),
           ("LINGUA", "ne prendo tre etti · ce ne vogliono quattro"),
           ("PRONUNCIA", "le doppie: latte, etto, burro")],
    t1="a tavola con gli amici",
    start=["Guarda la foto. Che cosa fanno queste persone?", "Ti piace invitare gli amici a cena?",
           "Che cosa cucini quando hai ospiti?"],
    kw=[("cento grammi", "un etto"), ("la salsa bianca delle lasagne", "la besciamella"),
        ("la persona invitata a casa", "l'ospite"), ("l'elenco delle cose da comprare", "la lista della spesa"),
        ("fare le cose in fretta", "sbrigarsi"), ("provare il gusto di un cibo", "assaggiare")],
    use_words=["Fai la lista della spesa o compri a caso?", "Che cosa assaggeresti volentieri in Italia?"],
    n1=["A: <i>un etto</i> = 100 gramas · <i>l'ospite</i> = o convidado (e o anfitrião!) · <i>sbrigarsi</i> = apressar-se.", "Ripresa B1 43: come sta Júlia? Che cosa le aveva detto la dottoressa?"],
    aims=["Júlia e Davide organizzano la cena · Parliamone", "ne e le quantità: ne prendo due · ce ne sono · ce ne vogliono",
          "Lingua per invitare · ripeti (44.2) · organizzare la cena", "Un invito · scrittura (100–150 parole)"],
    story="Sabato 22 gennaio 2028. JÚLIA, guarita dall'influenza, invita gli amici per la cena del rientro dal Brasile: sono in otto e le sedie sono cinque. DAVIDE aiuta con la lista della spesa: uova, latte, parmigiano per il pão de queijo, vino. GIULIA arriva alle nove.",
    prob="In Brasile si dice \"tem dois\", \"vou levar três\": in italiano <b>ne</b> è obbligatorio: <b>ce ne sono due</b>, <b>ne prendo tre</b>. <i>São necessários</i> = <b>ci vuole</b> un uovo / <b>ci vogliono</b> sei uova. Attenzione: <b>l'uovo</b> ma <b>le uova</b>.",
    real="Al banco del supermercato si compra <b>a etti</b>: <i>due etti di prosciutto</i>. A una cena si porta di solito <b>vino o un dolce</b>. I sacchetti si pagano: conviene portare una <b>borsa</b> da casa.",
    tr=("La cena del rientro", "Ripeti: le quantità"),
    gist=("Ascolta. Che cosa fanno Júlia e Davide?",
          ["preparano la lista per la cena", "cucinano le lasagne", "scelgono un ristorante"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("A cena sono in otto.", "V"), ("In frigo ci sono sei uova.", "F"),
             ("Júlia usa il formaggio brasiliano.", "F"), ("Giulia porta due bottiglie di vino.", "V"),
             ("La signora Rossi porta le sedie.", "F"), ("Gli ospiti arrivano alle otto.", "V")]),
    talk2=["Davide è un buon aiutante? Perché?", "Meglio cucinare tutto o chiedere a ogni ospite di portare qualcosa?",
           "Che piatto del tuo paese prepareresti per amici italiani?"],
    n2=["B: 2 due · 3 il parmigiano · 5 la ciambella; le sedie le porta Davide.", "Poi: trovare tutti i <i>ne</i> del dialogo e dire che cosa sostituiscono."],
    gref="ne_ci",
    t4="ne e le quantità",
    pA=("Completa con ne, ce ne o ci.",
        [("Quante sedie hai? ___ ho cinque.", "Ne"), ("Ci sono uova? Sì, ___ sono due.", "ce ne"),
         ("Quanto latte compriamo? ___ compriamo un litro.", "Ne"), ("Vai al supermercato? Sì, ___ vado subito.", "ci"),
         ("Vino? Non ___ è più.", "ce n'")]),
    pAw="24mm",
    pB=[("Per la torta ", ["ci vogliono", "ci vuole"], "ci vogliono", " tre uova."),
        ("Per la salsa ", ["ci vuole", "ci vogliono"], "ci vuole", " mezz'ora."),
        ("Prendo due ", ["etti", "etto"], "etti", " di parmigiano."),
        ("Le uova sono ", ["fresche", "freschi"], "fresche", ".")],
    rule="<b>ne</b> sostituisce la cosa di cui si dice la quantità: <i>Ne prendo due.</i> Con <i>c'è / ci sono</i>: <b>ce n'è, ce ne sono</b>. <b>Ci vuole</b> + singolare, <b>ci vogliono</b> + plurale.",
    use=["Quante sedie hai a casa? Bastano per una festa?", "Quanto caffè bevi al giorno? Ne bevi troppo?",
         "Quanti amici inviteresti per il tuo compleanno?", "Quanto tempo ci vuole per preparare il tuo piatto preferito?", "Che cosa c'è sempre nel tuo frigo? Quanto ce n'è adesso?"],
    n4="A: Ne · ce ne · Ne · ci · ce n'. B: ci vogliono · ci vuole · etti · fresche.",
    t5="organizzare una cena",
    fl=(["invitare", "proporre il menù", "dividersi i compiti", "dire le quantità"],
        ["Vieni a cena sabato? · Siete liberi?", "Per cominciare… · Poi… · Per finire…",
         "Io cucino, tu porti… · Ci penso io.", "Ne servono… · Ce ne vogliono… · Ne basta uno."]),
    pron=("Nelle <b>doppie</b> il suono è più lungo e la vocale prima è più breve: <i>latte, etto, burro, mozzarella</i>.",
          "Ascolta e ripeti: «Ce ne vogliono quattro.» · «Mezzo litro di latte e un etto di burro.»"),
    task=("Lo studente e l'insegnante organizzano una cena per otto: menù, quantità, chi porta che cosa. Scegliete un'occasione.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>un compleanno</li><li>una cena brasiliana</li><li>un pranzo di domenica</li><li>una festa di laurea</li><li>i nuovi vicini</li><li>i colleghi</li></ul>",
          "Per cominciare… · Ne servono… · Ci penso io. · Tu porti…?"),
    talk5=["Qual è stata la cena più bella che ricordi?", "Chi c'era e che cosa avete mangiato?"],
    n5=["curare la lunghezza delle doppie.", "Lo studente usa almeno quattro volte ne o ce ne. Scrivere la lista della spesa mentre si parla."],
    hA=("Il messaggio di Júlia a Chiara. Scegli la forma giusta.",
        "<i>Chiara, stasera siamo in otto e di sedie {0} ho solo cinque. {1} porta tre Davide. Per i brigadeiro {2} un'ora, mi aiuti? Il vino non manca: {3} sono tre bottiglie. Se vuoi, porta il pane: {4} basta un chilo.</i>",
        [(["ne", "le"], "ne"), (["Ne", "Ci"], "Ne"), (["ci vuole", "ci vogliono"], "ci vuole"),
         (["ce ne", "ci ne"], "ce ne"), (["ne", "ci"], "ne")]),
    hB=("Rispondi usando ne.",
        [("Quanti fratelli hai? (due)", "Ne ho due."), ("Quanto pane vuoi? (un chilo)", "Ne voglio un chilo."),
         ("Ci sono bicchieri? (dieci)", "Sì, ce ne sono dieci.")]),
    watch=[("Ho due.", "<b>Ne</b> ho due.", "con la quantità serve <i>ne</i>."),
           ("In frigo ha del vino.", "In frigo <b>c'è</b> del vino.", "<i>c'è / ci sono</i> per l'esistenza."),
           ("Ci vuole sei uova.", "<b>Ci vogliono</b> sei uova.", "plurale: <i>ci vogliono</i>.")],
    write=("Invita un amico a una cena: quando, dove, che cosa prepari, quante persone ci sono e che cosa gli chiedi di portare.",
           "Ciao! Sabato organizzo una cena a casa mia…", ["ne due volte", "ci vuole / ci vogliono", "una richiesta gentile"]),
    cando="So organizzare una cena, fare la lista della spesa e parlare di quantità.",
    nH="Prossima unità: <i>Buoni propositi</i> (B1 45).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B1 Progresso 44 - La cena del rientro")
