# Speak! Progresso B1 - Unità 47 "I saldi" - formato ridotto (italiano/lean_b1.py, level B1)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Progresso"
setup(band="B1 · UNITÀ 47", audio_json=os.path.join(HERE, "audio_it-b1-unita-47.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b1-unita-47", "47.1 I saldi", "47.2 Ripeti")

C = dict(
    nn="47", title="I saldi", subtitle="Un maglione con un buco · <b>cambiare un acquisto e protestare con garbo</b>",
    cover=[("SAI FARE", "cambiare un capo e far valere le tue ragioni"),
           ("LINGUA", "il maglione che · di cui · quello che"),
           ("PRONUNCIA", "gli: maglione, taglia")],
    t1="gli acquisti",
    start=["Guarda la foto. Aspetti i saldi per comprare?", "Hai mai cambiato una cosa in un negozio?",
           "Controlli bene un vestito prima di comprarlo?"],
    kw=[("il foglietto che prova che hai pagato", "lo scontrino"), ("la misura di un vestito", "la taglia"),
        ("la parte del maglione che copre il braccio", "la manica"), ("il cartellino attaccato al vestito", "l'etichetta"),
        ("la piccola stanza dove si provano i vestiti", "il camerino"), ("un credito da spendere nello stesso negozio", "il buono")],
    use_words=["Conservi gli scontrini? Per quanto tempo?", "Ti piace provare i vestiti nel camerino?"],
    n1=["A: <i>i saldi</i> = a liquidação · <i>lo scontrino</i> = o cupom fiscal · <i>il buono</i> = o vale.", "Ripresa B1 46: la neve. Che cosa era successo a Júlia?"],
    aims=["Júlia cambia un maglione · Parliamone", "i pronomi relativi: che · di cui · quello che · il quale",
          "Lingua per cambiare un acquisto · ripeti (47.2) · al negozio", "Un reclamo · scrittura (100–150 parole)"],
    story="Giovedì 3 febbraio 2028, in un negozio di via Indipendenza. JÚLIA ha comprato un maglione con i saldi e ha trovato un buco sulla manica. La COMMESSA lo cambia; quello verde è finito, quello blu costa dieci euro in più. Júlia protesta con garbo e non paga la differenza.",
    prob="<b>Di cui, a cui, con cui</b>: la preposizione va sempre prima di <i>cui</i> (<i>il difetto <b>di cui</b> non mi ero accorta</i>). <i>Provar</i> un vestito = <b>provare</b>; <i>trocar</i> = <b>cambiare</b>. <i>Liquidação</i> = <b>i saldi</b>, al plurale.",
    real="Se cambi idea, il negozio <b>non è obbligato</b> a cambiare il capo. Se invece è <b>difettoso</b>, hai diritto alla riparazione o alla sostituzione. Conserva sempre lo <b>scontrino</b>.",
    tr=("I saldi", "Ripeti: in negozio"),
    gist=("Ascolta. Qual è il problema di Júlia?",
          ["il maglione è difettoso", "la taglia è sbagliata", "ha cambiato idea sul colore"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Júlia ha comprato il maglione sabato.", "V"), ("Ha perso lo scontrino.", "F"),
             ("C'è ancora un maglione verde in taglia M.", "F"), ("Quello blu costa dieci euro in più.", "V"),
             ("Júlia paga la differenza.", "F"), ("Il buono vale un anno.", "F")]),
    talk2=["La commessa si è comportata bene? Perché?", "Tu avresti pagato i dieci euro?",
           "Da te è facile cambiare un vestito comprato in saldo?"],
    n2=["B: 2 lo ha · 3 è finito · 5 non paga niente · 6 sei mesi.", "Poi: trovare <i>che</i>, <i>di cui</i> e <i>quello che</i> e dire a che cosa si riferiscono."],
    gref="relativi_b1",
    t4="i pronomi relativi",
    pA=("Completa con che, cui, chi o quello che.",
        [("Il maglione ___ ho comprato ha un buco.", "che"), ("Il negozio in ___ lavora è in centro.", "cui"),
         ("___ compra con i saldi deve controllare bene.", "Chi"), ("Non hanno ___ cercavo.", "quello che"),
         ("La commessa a ___ ho chiesto era gentile.", "cui")]),
    pAw="28mm",
    pB=[("Il difetto ", ["di cui", "che"], "di cui", " parlo è sulla manica."),
        ("Scusi, ", ["potrebbe", "potesse"], "potrebbe", " cambiarlo?"),
        ("Le scarpe ", ["che", "cui"], "che", " vedi sono in saldo."),
        ("Mi ", ["va", "vado"], "va", " bene la taglia M.")],
    rule="<b>che</b>: soggetto o oggetto, senza preposizione. <b>cui</b>: dopo una preposizione (<i>di cui, a cui, in cui</i>). <b>chi</b> = la persona che. <b>quello che</b> = la cosa che.",
    use=["Descrivi un vestito che ti piace molto.", "C'è un negozio in cui compri spesso? Perché?",
         "Chi compra online che cosa rischia?", "Racconta un acquisto di cui ti sei pentito/a.", "Trovi sempre quello che cerchi?"],
    n4="A: che, cui, Chi, quello che, cui. B: di cui · potrebbe · che · va.",
    t5="cambiare un acquisto",
    fl=(["spiegare il problema", "chiedere", "protestare con garbo", "accettare o rifiutare"],
        ["Vorrei cambiare… · C'è un buco… · Non funziona.", "Sarebbe possibile…? · Avete qualcosa di simile?",
         "Scusi, ma non mi sembra giusto. · Non è colpa mia.", "Va bene, la ringrazio. · Preferirei il rimborso."]),
    pron=("<i>Gli</i> si dice con la lingua contro il palato: <i>maglione, taglia, sbaglio</i>. <i>Li</i> di <i>saldi, Italia</i> è diverso.",
          "Ascolta e ripeti: «Vorrei cambiare questo maglione.» · «La taglia va benissimo.»"),
    task=("Role-play: lo studente è il cliente, l'insegnante è il commesso e all'inizio dice di no. Scegliete un caso.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>scarpe strette</li><li>una giacca macchiata</li><li>un regalo doppio</li><li>una borsa rotta</li><li>un prezzo sbagliato</li><li>una lampada che non va</li></ul>",
          "Vorrei cambiare… · Sarebbe possibile…? · Scusi, ma… · Ho lo scontrino."),
    talk5=["Sai protestare quando qualcosa non va?", "Che cosa dici per restare gentile?"],
    n5=["curare il suono gli.", "Lo studente insiste con cortesia almeno due volte e usa almeno due pronomi relativi."],
    hA=("Il messaggio di Júlia a Camila. Scegli la forma giusta.",
        "<i>Camila, il maglione {0} ho comprato sabato aveva un buco! La commessa {1} ho parlato è stata gentile. Quello verde, {2} mi piaceva tanto, era finito. Ne ho preso uno blu, {3} non ho pagato niente. È proprio {4} cercavo!</i>",
        [(["che", "cui"], "che"), (["con cui", "con che"], "con cui"), (["che", "di cui"], "che"),
         (["per cui", "per che"], "per cui"), (["quello che", "quello cui"], "quello che")]),
    hB=("Unisci le due frasi con un pronome relativo.",
        [("Ho un maglione. Il maglione è blu.", "Il maglione che ho è blu."),
         ("Conosco un negozio. Nel negozio si spende poco.", "Conosco un negozio in cui si spende poco."),
         ("Ti ho parlato di una giacca. La giacca è in saldo.", "La giacca di cui ti ho parlato è in saldo.")]),
    watch=[("Il negozio che compro.", "Il negozio <b>in cui</b> compro.", "serve la preposizione + <i>cui</i>."),
           ("Voglio trocare il maglione.", "Voglio <b>cambiare</b> il maglione.", "<i>cambiare</i>."),
           ("Posso sperimentare la giacca?", "Posso <b>provare</b> la giacca?", "<i>provare</i> un vestito.")],
    write=("Scrivi un reclamo a un negozio: che cosa hai comprato, quando, qual è il difetto e che cosa chiedi.",
           "Buongiorno, vi scrivo a proposito di un articolo che ho comprato…", ["tre pronomi relativi", "un condizionale di cortesia", "un saluto formale"]),
    cando="So cambiare un acquisto, spiegare un difetto e protestare con cortesia.",
    nH="Prossima unità: <i>La Befana</i> (B1 48).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B1 Progresso 47 - I saldi")
