# Speak! Indipendenza B2 - Unità 37 "Chi la fa l'aspetti" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 37", audio_json=os.path.join(HERE, "audio_it-b2-unita-37.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-37", "37.1 Il pranzo di Natale", "37.2 Ripeti")

C = dict(
    level="B2", words="150–200",
    nn="37", title="Chi la fa l'aspetti", subtitle="Natale dalla signora Rossi · <b>proverbi e congiuntivo esortativo</b>",
    cover=[("SAI FARE", "invitare, fare auguri e usare i proverbi giusti"),
           ("LINGUA", "che entrino pure · si accomodi · che sia · i proverbi"),
           ("PRONUNCIA", "l'intonazione di inviti e auguri")],
    t1="il Natale in tavola",
    start=["Guarda la foto. Che cosa si mangia a Natale da te?", "Con chi passi le feste di solito?",
           "Ti piacciono gli scherzi? Ne hai mai fatto uno?"],
    kw=[("un regalo piccolo, dato con affetto", "un pensiero"), ("il dolce di Natale di Verona, senza canditi", "il pandoro"),
        ("si mette davanti per non sporcarsi in cucina", "il grembiule"), ("serve per lavare i piatti", "la spugna"),
        ("alzare i bicchieri e fare un augurio", "brindare"), ("una frase antica che insegna qualcosa", "il proverbio")],
    use_words=["Qual è il pensiero più simpatico che hai ricevuto?", "Quale proverbio ripetono nella tua famiglia?"],
    n1=["A: <i>un pensiero</i> = uma lembrancinha · <i>il grembiule</i> = o avental · <i>la spugna</i> = a esponja.", "Ripresa B2 36: la lettera di Lúcia. Che cosa chiedeva?"],
    aims=["Il pranzo di Natale dalla signora Rossi · Parliamone", "il congiuntivo esortativo e quattro proverbi",
          "Lingua per le feste · ripeti (37.2) · il padrone di casa", "Gli auguri e il racconto di una festa · scrittura (150–200 parole)"],
    story="Domenica 17 dicembre 2028, pranzo di Natale anticipato dalla SIGNORA ROSSI con JÚLIA, BRUNO e DAVIDE. Il dolce di Rossi si è bruciato; DAVIDE regala a Bruno un mattone in una grande scatola; Rossi invita BRUNO anche il giorno di Natale (lui parte a gennaio); poi Davide riceve un grembiule e una spugna: deve lavare i piatti. Brindisi per Bologna e Belo Horizonte.",
    prob="\"Que entre!\" → <b>che entri pure</b> (congiuntivo, mai <s>che entra</s>). \"Sente-se\" (formale) → <b>si accomodi</b>. \"Lembrancinha\" → <b>un pensiero</b>. \"Aqui se faz, aqui se paga\" → <b>chi la fa l'aspetti</b>.",
    real="A Bologna a Natale si mangiano i <b>tortellini in brodo</b>. Il <b>pandoro</b> è di Verona, il <b>panettone</b> di Milano. Quando si è invitati si porta un dolce o una bottiglia; il padrone di casa risponde spesso <i>non dovevate disturbarvi</i>.",
    tr=("Il pranzo di Natale", "Ripeti: inviti e auguri"),
    gist=("È il pranzo di Natale dalla signora Rossi. Ascolta. Che cosa succede a Davide?",
          ["fa uno scherzo e poi ne riceve uno", "brucia il dolce", "parte per il Brasile"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Il pranzo si fa prima di Natale perché Júlia parte.", "V"), ("Il dolce della signora è riuscito benissimo.", "F"),
             ("Nella scatola di Bruno c'è un mattone.", "V"), ("Bruno parte per il Brasile con Júlia.", "F"),
             ("La signora invita Bruno il giorno di Natale.", "V"), ("Davide riceve un libro di cucina.", "F")]),
    talk2=["Lo scherzo di Davide ti fa ridere? Perché?", "La signora Rossi è severa o generosa?",
           "«Natale con i tuoi»: si dice anche da te?"],
    n2=["B: 2 si è bruciato · 4 parte a gennaio · 6 riceve un grembiule e una spugna.", "Poi cercare tutti i «che» + congiuntivo del dialogo."],
    gref="esortativo_b2",
    t4="inviti, auguri, proverbi",
    pA=("Completa con il congiuntivo.",
        [("Il signor Bianchi è arrivato? Che ___ (entrare) pure.", "entri"), ("Prego, signora, si ___ (accomodare).", "accomodi"),
         ("Che ___ (essere) un anno felice!", "sia"), ("Che nessuno ___ (toccare) il dolce!", "tocchi"),
         ("Signore, non si ___ (disturbare).", "disturbi")]),
    pAw="28mm",
    pB=[("", ["A caval donato", "L'appetito"], "A caval donato", " non si guarda in bocca."),
        ("Natale con i tuoi, ", ["Pasqua", "Capodanno"], "Pasqua", " con chi vuoi."),
        ("Hai fatto uno scherzo? Chi la fa ", ["l'aspetti", "l'aspetta"], "l'aspetti", "."),
        ("Prego, ", ["si accomodi", "accomodi-si"], "si accomodi", ", dottore.")],
    rule="Il <b>congiuntivo</b> da solo invita o augura: <b>che entri pure · si accomodi · che sia · che nessuno tocchi</b>. Con <i>Lei</i> il pronome va <b>prima</b>: <i>si accomodi</i>. I proverbi non si cambiano.",
    use=["Come accoglieresti un ospite importante?", "Che augurio faresti a un amico che cambia lavoro?",
         "Quando «l'appetito vien mangiando» per te?", "Quale regalo strano hai ricevuto senza criticarlo?", "Racconta un caso di «chi la fa l'aspetti»."],
    n4="A: 2 accomodi · 5 disturbi. B: A caval donato · Pasqua · l'aspetti · si accomodi.",
    t5="il padrone di casa",
    fl=(["accogliere", "offrire", "ringraziare", "augurare"],
        ["Che entrino pure! · Si accomodi.", "Ne prenda ancora. · Faccia come a casa sua.",
         "Non doveva disturbarsi. · Che gentile pensiero!", "Che sia un anno felice! · Tanti auguri!"]),
    pron=("Un invito o un augurio ha un'intonazione <b>calda</b>, che sale all'inizio e scende alla fine: <i>Che sia ↗ un anno felice ↘</i>. Attenzione alle doppie: <i>a<b>cc</b>omodi, a<b>pp</b>etito</i>.",
          "Ascolta e ripeti: «Si accomodi, prego.» · «Che sia un anno felice.»"),
    task=("Role-play: lo studente è il padrone di casa e usa il Lei; l'insegnante è un ospite che arriva, rifiuta il cibo, porta un regalo e se ne va. Poi si scambiano i ruoli.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>alla porta</li><li>a tavola</li><li>il bis</li><li>il regalo</li><li>il brindisi</li><li>i saluti</li></ul>",
          "Si accomodi. · Non doveva disturbarsi. · Ne prenda ancora. · Che sia un anno felice."),
    talk5=["Qual è il tuo ricordo di Natale preferito?", "Quale proverbio italiano ti porti a casa?"],
    n5=["far salire e scendere la voce negli auguri.", "Lo studente deve usare il Lei e almeno un proverbio. Ripresa B2 36: riferire che cosa ha detto l'ospite."],
    hA=("Il biglietto di Júlia alla signora Rossi. Scegli la forma giusta.",
        "<i>Cara signora, che il Suo Natale {0} sereno e che Bruno non {1} troppi tortellini! Non si {2} se non telefono subito. Quanto a Davide, che {3} pure i piatti: chi la fa {4}. Con affetto, Júlia</i>",
        [(["sia", "è"], "sia"), (["mangi", "mangia"], "mangi"), (["preoccupi", "preoccupa"], "preoccupi"),
         (["lavi", "lava"], "lavi"), (["l'aspetti", "l'aspetta"], "l'aspetti")]),
    hB=("Correggi l'errore.",
        [("Che entra pure!", "Che entri pure!"), ("Prego, signora, accomodati.", "Prego, signora, si accomodi."),
         ("Che è un anno felice!", "Che sia un anno felice!")]),
    watch=[("Ho portato una lembrancina.", "Ho portato un <b>pensiero</b>.", "<i>lembrancina</i> non esiste."),
           ("Faccio un brinde.", "Faccio un <b>brindisi</b>.", "<i>il brindisi</i>."),
           ("Passo il Natale con i miei paesi.", "Passo il Natale con i miei <b>genitori</b>.", "<i>il paese</i> è una nazione o una piccola città.")],
    write=("Una festa indimenticabile: racconta chi c'era, che cosa si è mangiato, che cosa è successo e con quale augurio è finita.",
           "A casa mia il Natale comincia…", ["un proverbio", "un augurio con <i>che</i> + congiuntivo", "una cosa riferita: <i>ha detto che</i>"]),
    cando="So accogliere gli ospiti, fare auguri e usare i proverbi al momento giusto.",
    nH="Prossima unità: <i>Due parole</i> (B2 38).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 37 - Chi la fa l'aspetti")
