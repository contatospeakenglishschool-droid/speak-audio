# Speak! Indipendenza B2 - Unità 34 "Al convegno" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 34", audio_json=os.path.join(HERE, "audio_it-b2-unita-34.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-34", "34.1 La relazione", "34.2 Ripeti")

C = dict(
    level="B2", words="150–200",
    nn="34", title="Al convegno", subtitle="Júlia presenta l'hotel · <b>il registro formale orale</b>",
    cover=[("SAI FARE", "presentare un progetto in pubblico e rispondere alle domande"),
           ("LINGUA", "vorrei soffermarmi su · direi che · si potrebbe · La ringrazio"),
           ("PRONUNCIA", "le pause e l'intonazione di chi parla in pubblico")],
    t1="parlare in pubblico",
    start=["Guarda la foto. Che cosa prova chi sta per parlare?", "Hai mai fatto una presentazione? A chi?",
           "Quando ascolti una relazione, che cosa ti annoia?"],
    kw=[("la donna che presenta un tema a un convegno", "la relatrice"), ("le persone sedute che ascoltano", "la platea"),
        ("ogni immagine proiettata durante una presentazione", "la diapositiva"), ("i lavori per riportare in buono stato un edificio antico", "il restauro"),
        ("una regola che limita quello che si può modificare", "il vincolo"), ("la lista ordinata dei punti di un discorso", "la scaletta")],
    use_words=["Quale edificio della tua città meriterebbe un restauro?", "Prima di una riunione, prepari una scaletta?"],
    n1=["A: <i>la relatrice</i> = a palestrante · <i>la platea</i> = a plateia · <i>la scaletta</i> = o roteiro.", "Ripresa B2 33: Júlia ha accettato la società con Marco. A quali condizioni?"],
    aims=["La relazione di Júlia al convegno · Parliamone", "il condizionale di attenuazione e le mosse di una relazione",
          "Lingua per presentare · ripeti (34.2) · mini-relazione", "Il testo di una breve relazione · scrittura (150–200 parole)"],
    story="Sabato 2 dicembre 2028, convegno sul restauro degli edifici storici in una sala del centro di Bologna. JÚLIA presenta l'hotel di Galli: il vincolo della Soprintendenza, gli infissi sbagliati di maggio (tre settimane di attesa), meno di otto mesi di lavori, la terrazza con la pergola di legno chiaro. Domanda di una signora: la piscina del giornale non è mai esistita. È la prima relazione di Júlia in italiano.",
    prob="<b>Palestra</b> = academia de ginástica; uma palestra é <b>una relazione / una conferenza</b>. \"Vou falar sobre\" → <b>Vorrei parlare di…</b> (mai <s>parlare sobre</s>). <b>Soffermarsi su</b> = deter-se em. \"Obrigado pela atenção\" → <b>Grazie per l'attenzione</b>. \"Alguma pergunta?\" → <b>Ci sono domande?</b>",
    real="In Italia un edificio antico con un <b>vincolo</b> si può modificare solo con l'autorizzazione della <b>Soprintendenza</b>. Ai convegni si usano i titoli: <b>architetto/a, ingegnere, dottore/dottoressa</b>. Spesso un <b>moderatore</b> dà la parola e controlla i tempi; le domande si fanno alla fine.",
    tr=("La relazione", "Ripeti: parlare in pubblico"),
    gist=("Al convegno Júlia presenta un progetto. Ascolta. Di quali tre punti parla?",
          ["il vincolo, gli imprevisti, la terrazza", "il prezzo, la piscina, il giornale", "il cliente, i mobili, l'inaugurazione"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("È la prima relazione di Júlia in italiano.", "V"), ("Per Júlia il vincolo è stato soltanto un ostacolo.", "F"),
             ("Metà degli infissi aveva le misure sbagliate.", "V"), ("I lavori sono durati più di un anno.", "F"),
             ("La signora chiede della piscina.", "V"), ("Júlia dice che il tetto avrebbe retto una piscina.", "F")]),
    talk2=["Qual è la frase più formale che hai sentito?", "La risposta sulla piscina è diplomatica? Perché?",
           "«Un palazzo storico non è un museo»: sei d'accordo?"],
    n2=["B: 2 è stato una guida · 4 meno di otto mesi · 6 il tetto non l'avrebbe retta.", "Poi cercare tutti i condizionali: vorrei, mi piacerebbe, direi, passerei, si potrebbe."],
    gref="attenuazione_b2",
    t4="il registro formale",
    pA=("Rendi la frase più formale: completa con il condizionale.",
        [("___ (volere, io) ringraziare gli organizzatori.", "Vorrei"), ("Mi ___ (piacere) mostrarvi una foto.", "piacerebbe"),
         ("___ (dire, io) che il risultato è buono.", "Direi"), ("Si ___ (potere) parlare di un successo.", "potrebbe"),
         ("___ (essere) opportuno fare una precisazione.", "Sarebbe")]),
    pAw="28mm",
    pB=[("Vorrei soffermarmi ", ["su", "in"], "su", " questo punto."),
        ("", ["La", "Ti"], "La", " ringrazio per la domanda, signora."),
        ("Passerei ora ", ["al", "nel"], "al", " secondo punto."),
        ("Come ", ["potete", "può"], "potete", " vedere, amici e colleghi, il tetto è nuovo.")],
    rule="In pubblico il <b>condizionale</b> attenua: <b>vorrei, mi piacerebbe, direi, si potrebbe, sarebbe opportuno</b>. Al pubblico si dice <b>voi</b>; a chi fa una domanda, <b>Lei</b>. <b>soffermarsi su</b> · <b>passare a</b> · <b>per concludere</b>.",
    use=["Che cosa vorresti dire al tuo capo, con molta cortesia?", "Su quale punto del tuo lavoro vorresti soffermarti?",
         "Come chiederesti formalmente di ripetere una domanda?", "Che cosa sarebbe opportuno cambiare nella tua città?", "Come ringrazieresti il pubblico alla fine?"],
    n4="A: sempre condizionale presente. B: su · La · al · potete.",
    t5="la mia mini-relazione",
    fl=(["aprire", "organizzare", "mostrare e passare", "rispondere e chiudere"],
        ["Buongiorno a tutti. Vorrei innanzitutto ringraziare…", "Vorrei soffermarmi su tre punti: in primo luogo…",
         "Come potete vedere… · Passerei ora a…", "La ringrazio per la domanda. Direi che… · Per concludere…"]),
    pron=("Chi parla in pubblico va <b>piano</b>, fa una pausa <b>prima</b> dei punti importanti e scende con la voce alla fine: <i>Mi piacerebbe soffermarmi su tre punti ↗ … il vincolo, gli imprevisti e la terrazza ↘</i>. Attenzione alle doppie: <i>so<b>ff</b>ermarmi, a<b>tt</b>enzione</i>.",
          "Ascolta e ripeti: «Vorrei innanzitutto ringraziare gli organizzatori.» · «Vi ringrazio per l'attenzione.»"),
    task=("Lo studente sceglie un tema, prepara una scaletta di tre punti (1 minuto) e parla per tre minuti. L'insegnante fa il moderatore e poi pone due domande.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>un progetto di lavoro</li><li>la mia città</li><li>un edificio che amo</li><li>imparare una lingua</li><li>lavorare da casa</li><li>un viaggio utile</li></ul>",
          "Vorrei soffermarmi su tre punti. Controllare: almeno quattro condizionali, voi al pubblico e Lei nelle risposte."),
    talk5=["Che cosa è andato bene nella tua relazione?", "Che cosa cambieresti, se potessi rifarla?"],
    n5=["far imitare le pause e l'intonazione; tornare sulle doppie di soffermarmi e attenzione.", "Lo studente deve aprire, passare da un punto all'altro e chiudere con una formula. Ripresa B2 33: far difendere un punto con per quanto o pur + gerundio."],
    hA=("L'e-mail di Júlia al moderatore. Scegli la forma giusta.",
        "<i>Gentile dottore, {0} ringraziarLa per l'invito. Mi {1} ricevere le foto del convegno. La signora della seconda fila {2} avere i disegni della pergola: {3} mandarli la settimana prossima. Resto a {4} disposizione. Cordiali saluti, arch. Júlia</i>",
        [(["voglio", "vorrei"], "vorrei"), (["piacerebbe", "piacerei"], "piacerebbe"), (["vorrebbe", "vorrei"], "vorrebbe"),
         (["potrei", "potrebbe"], "potrei"), (["Sua", "tua"], "Sua")]),
    hB=("Scrivi in modo formale.",
        [("Voglio parlare del tetto.", "Vorrei parlare del tetto."), ("Adesso ti faccio vedere una foto. (al pubblico)", "Ora vorrei mostrarvi una foto."),
         ("Ho finito. Domande?", "Concluderei qui. Ci sono domande?")]),
    watch=[("la mia palestra al convegno", "la mia <b>relazione</b>", "in <i>palestra</i> si fa ginnastica."),
           ("Vorrei soffermarmi in questo.", "Vorrei soffermarmi <b>su</b> questo.", "<i>soffermarsi su</i>."),
           ("Attualmente, è stato facile.", "<b>In realtà</b>, è stato facile.", "<i>attualmente</i> vuol dire adesso.")],
    write=("La tua relazione: scrivi il testo di un breve intervento su un progetto o un'esperienza, con apertura, tre punti e chiusura.",
           "Buongiorno a tutti. Vorrei innanzitutto…", ["almeno quattro condizionali", "<i>in primo luogo… infine</i>", "una formula di ringraziamento"]),
    cando="So presentare un progetto in pubblico in modo formale e rispondere con cortesia alle domande.",
    nH="Prossima unità: <i>Falsi amici</i> (B2 35).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 34 - Al convegno")
