# Speak! Indipendenza B2 - Unità 35 "Falsi amici" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 35", audio_json=os.path.join(HERE, "audio_it-b2-unita-35.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-35", "35.1 Il quaderno di Davide", "35.2 Ripeti")

C = dict(
    level="B2", words="150–200",
    nn="35", title="Falsi amici", subtitle="Il quaderno di Davide · <b>gli errori che resistono</b>",
    cover=[("SAI FARE", "riconoscere e correggere gli errori tipici di chi parla portoghese"),
           ("LINGUA", "attualmente · pretendere · morbido · fare una domanda"),
           ("PRONUNCIA", "le doppie e l'accento nelle parole ingannevoli")],
    t1="parole che ingannano",
    start=["Guarda la foto. Usi ancora il dizionario? Quando?", "Quale parola italiana ti ha ingannato la prima volta?",
           "Ti piace quando qualcuno ti corregge?"],
    kw=[("il posto dove si ripara la macchina", "l'officina"), ("il nome scritto a mano in fondo a un documento", "la firma"),
        ("una richiesta esagerata", "la pretesa"), ("soffice, piacevole da toccare", "morbido"),
        ("buonissimo, molto raffinato", "squisito"), ("una brutta impressione fatta davanti agli altri", "la figuraccia")],
    use_words=["Che cosa hai mangiato di squisito questa settimana?", "Hai mai fatto una figuraccia in un'altra lingua?"],
    n1=["A: <i>l'officina</i> = a oficina mecânica · <i>la pretesa</i> = a exigência · <i>la figuraccia</i> = o mico.", "Ripresa B2 34: la relazione di Júlia. Di quali tre punti ha parlato?"],
    aims=["Júlia, Davide e Giulia: il quaderno degli errori · Parliamone", "i falsi amici avanzati e le collocazioni con fare, prendere, dare, correre",
          "Lingua per correggersi · ripeti (35.2) · il tribunale dei falsi amici", "Un racconto su un malinteso · scrittura (150–200 parole)"],
    story="Sabato 9 dicembre 2028, al Bar Giulia. DAVIDE regala a JÚLIA il quaderno dei suoi errori, raccolti in quattro anni: «pretendo andare», «attualmente» al posto di «in realtà», «fermare la porta» (ricordato da GIULIA). Al convegno ha detto «prendere una foto». Le ultime venti pagine sono quasi vuote: per Júlia è il regalo più bello.",
    prob="Gli errori che resistono: <b>attualmente</b> ≠ na verdade (= <b>in realtà</b>) · <b>pretendere</b> ≠ pretender (= <b>avere intenzione di</b>) · <b>fermare</b> ≠ fechar (= <b>chiudere</b>) · <b>prendere una foto</b> → <b>fare una foto</b> · <b>fare una pergunta</b> → <b>fare una domanda</b>.",
    real="In Italia <b>Che figuraccia!</b> si dice spesso e con ironia: ridere di un proprio errore è il modo migliore per chiudere l'episodio. Al bar chi invita di solito <b>offre</b>: <i>offro io</i>. Si dà del <b>tu</b> tra amici e coetanei; al lavoro e con gli anziani si comincia con il <b>Lei</b>.",
    tr=("Il quaderno di Davide", "Ripeti: senza tranelli"),
    gist=("Al bar Davide ha un regalo per Júlia. Ascolta. Che cos'è?",
          ["un quaderno con i suoi errori", "un dizionario nuovo", "una foto del convegno"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Con «pretendo andare» Júlia voleva esprimere un'intenzione.", "V"), ("Con «attualmente» voleva dire «oggi».", "F"),
             ("Giulia non capiva la richiesta sulla porta.", "V"), ("Per Júlia «squisito» vuol dire strano.", "F"),
             ("Al convegno Júlia ha sbagliato una collocazione.", "V"), ("Le ultime pagine del quaderno sono piene.", "F")]),
    talk2=["Il regalo di Davide è gentile o cattivo? Perché?", "Quale errore di Júlia hai fatto anche tu?",
           "Perché le ultime pagine sono così importanti?"],
    n2=["B: 2 voleva dire «in realtà» · 4 vuol dire buonissimo · 6 sono quasi vuote.", "Poi cercare le correzioni: volevo dire…, invece di…"],
    gref="falsi_amici_b2",
    t4="senza tranelli",
    pA=("Completa con la parola giusta.",
        [("Ho fatto il disegno io: ___ (na verdade), è di Marco.", "in realtà"), ("Fa freddo, puoi ___ la finestra?", "chiudere"),
         ("L'anno prossimo ho ___ di fare un corso.", "intenzione"), ("Posso ___ una domanda?", "farLe"),
         ("Manca solo la ___ sul contratto.", "firma")]),
    pAw="28mm",
    pB=[("Dobbiamo ", ["prendere", "fare"], "prendere", " una decisione."),
        ("Domani Chiara ", ["fa", "dà"], "dà", " un esame."),
        ("Questo cuscino è ", ["morbido", "morboso"], "morbido", "."),
        ("La macchina è ", ["in officina", "in ufficio"], "in officina", ": i freni non vanno.")],
    rule="<b>attualmente</b> = oggi · <b>in realtà</b> = per correggere un'idea · <b>pretendere</b> = esigere · <b>fare</b> una domanda e una foto · <b>prendere</b> una decisione · <b>dare</b> un esame.",
    use=["Che cosa hai intenzione di fare a gennaio?", "Che cosa pretende troppo il tuo lavoro da te?",
         "Qual è l'ultima decisione che hai preso?", "A chi hai dato una mano di recente?", "Quale rischio non correresti mai?"],
    n4="A: 4 anche «farti» se lo studente dà del tu. B: prendere · dà · morbido · in officina.",
    t5="il tribunale dei falsi amici",
    fl=(["correggersi", "chiarire", "controllare", "scherzare"],
        ["Scusa, volevo dire… · Anzi, …", "Cioè, in realtà… · Mi spiego meglio.",
         "Si dice così? · Che differenza c'è tra… e…?", "Che figuraccia! · Questa scrivila nel quaderno."]),
    pron=("Una doppia o un accento cambiano la parola: <i>pala / pa<b>ll</b>a, camino / ca<b>mm</b>ino</i>. In <i><b>mor</b>bido</i> l'accento è sulla prima sillaba; in <i>squi<b>si</b>to</i> sulla seconda.",
          "Ascolta e ripeti: «In realtà, non sono d'accordo.» · «Posso farti una domanda?»"),
    task=("L'insegnante dice una frase, lo studente giudica: innocente (giusta) o colpevole (sbagliata), e corregge. Poi inventa una frase giusta con la stessa parola.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>attualmente</li><li>pretendere</li><li>fermare</li><li>morbido</li><li>firmare</li><li>salire</li><li>fare una domanda</li><li>prendere una foto</li></ul>",
          "Frasi: «Attualmente vivo a Recife» (giusta) · «Fermo la finestra» (sbagliata) · «Salgo di casa alle otto» (sbagliata) · «Ho preso una foto» (sbagliata) · «Il pane è morbido» (giusta)."),
    talk5=["Quale parola entra oggi nel tuo quaderno?", "Che cosa sai dire adesso che un anno fa non sapevi dire?"],
    n5=["far ripetere due volte; curare le doppie e l'accento.", "Lo studente deve correggersi con volevo dire o anzi. Ripresa B2 34: chiedere di rifare una frase in registro formale."],
    hA=("La risposta di Júlia a Davide. Scegli la forma giusta.",
        "<i>Caro Davide, {0} non me l'aspettavo. Non {1} che tu faccia lo stesso in portoghese, ma ho {2} di insegnarti qualcosa. A gennaio ti {3} qualche domanda, e tu {4} il quaderno nuovo. Un abbraccio, Júlia</i>",
        [(["attualmente", "in realtà"], "in realtà"), (["pretendo", "intendo dire"], "pretendo"), (["intenzione", "pretesa"], "intenzione"),
         (["farò", "chiederò"], "farò"), (["cominci", "cominciare"], "cominci")]),
    hB=("Correggi l'errore.",
        [("Pretendo di viaggiare a marzo.", "Ho intenzione di viaggiare a marzo."), ("Puoi fermare la porta?", "Puoi chiudere la porta?"),
         ("Posso fare una pergunta?", "Posso fare una domanda?")]),
    watch=[("Salgo di casa alle otto.", "<b>Esco</b> di casa alle otto.", "<i>salire</i> = subir."),
           ("Ho preso una foto.", "Ho <b>fatto</b> una foto.", "collocazione con <i>fare</i>."),
           ("Attualmente, hai ragione.", "<b>In effetti</b>, hai ragione.", "<i>attualmente</i> = hoje em dia.")],
    write=("Un malinteso: racconta un equivoco nato da una parola, in italiano o in un'altra lingua.",
           "Non dimenticherò mai il giorno in cui…", ["almeno tre collocazioni", "<i>volevo dire… invece…</i>", "una conclusione ironica"]),
    cando="So riconoscere i falsi amici più insidiosi e correggermi con naturalezza.",
    nH="Prossima unità: <i>Ha scritto la mamma</i> (B2 36).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 35 - Falsi amici")
