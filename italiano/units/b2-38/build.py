# Speak! Indipendenza B2 - Unità 38 "Due parole" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 38", audio_json=os.path.join(HERE, "audio_it-b2-unita-38.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-38", "38.1 Due parole", "38.2 Ripeti")

C = dict(
    level="B2", words="150–200",
    nn="38", title="Due parole", subtitle="Si inaugura lo Studio Ponte · <b>il discorso formale</b>",
    cover=[("SAI FARE", "scrivere e pronunciare un breve discorso in un'occasione speciale"),
           ("LINGUA", "innanzitutto · inoltre · tuttavia · il quale · vi invito a"),
           ("PRONUNCIA", "le pause, la voce e il brindisi")],
    t1="un'occasione speciale",
    start=["Guarda la foto. Quando si fa un brindisi?", "Hai mai fatto un discorso a una festa?",
           "Meglio improvvisare o leggere un foglio?"],
    kw=[("la festa con cui si apre un negozio o un ufficio", "l'inaugurazione"), ("le persone invitate a una festa", "gli ospiti"),
        ("un foglio con domande e spazi da riempire", "il modulo"), ("chi ripara tubi e rubinetti", "l'idraulico"),
        ("ciascuno dei due lati di un fiume", "la riva"), ("dare a qualcuno un compito con fiducia", "affidare")],
    use_words=["Qual è l'ultima inaugurazione a cui sei andato?", "A chi affideresti le chiavi di casa?"],
    n1=["A: <i>gli ospiti</i> = os convidados · <i>il modulo</i> = o formulário · <i>affidare</i> = confiar.", "Ripresa B2 37: il pranzo di Natale. Chi ha lavato i piatti, e perché?"],
    aims=["Il discorso di Júlia all'inaugurazione · Parliamone", "i connettivi testuali e le cinque parti di un discorso",
          "Lingua per il discorso · ripeti (38.2) · due parole", "Un breve discorso formale · scrittura (150–200 parole)"],
    story="Sabato 7 aprile 2029, via del Pratello: si inaugura lo STUDIO PONTE. MARCO lascia il discorso a JÚLIA: ringrazia GALLI (che affida allo studio un secondo palazzo), la signora ROSSI e Marco (ventitré moduli compilati). Il nome: un ponte unisce due rive, l'Italia e il Brasile. Galli apprezza la brevità. Bruno è in Brasile.",
    prob="\"Primeiramente\" → <b>innanzitutto</b> · \"no entanto\" → <b>tuttavia</b> · \"de fato\" → <b>infatti</b> · \"convido vocês a brindar\" → <b>vi invito a brindare</b> · \"sem os quais\" → <b>senza i quali</b>.",
    real="In Italia alle inaugurazioni si dice <b>«due parole»</b> per annunciare un discorso breve. Si brinda con <b>Cin cin!</b> o <b>Salute!</b> guardandosi negli occhi. Il <b>Pratello</b> è una strada del centro di Bologna nota per osterie e vita di quartiere.",
    tr=("Due parole", "Ripeti: il discorso"),
    gist=("Allo Studio Ponte c'è una festa. Ascolta. Chi fa il discorso, e perché?",
          ["Júlia, perché Marco glielo lascia", "Marco, perché Júlia è emozionata", "Galli, perché è il cliente"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Marco aveva detto che avrebbe parlato lui.", "V"), ("Arrivata a Bologna, Júlia parlava già bene italiano.", "F"),
             ("Galli affida allo studio un altro palazzo.", "V"), ("La signora Rossi le ha insegnato a fare la sfoglia.", "V"),
             ("Marco ama compilare moduli.", "F"), ("Il nome «Ponte» è stato scelto a caso.", "F")]),
    talk2=["Qual è la frase più bella del discorso?", "Perché Galli apprezza la brevità?",
           "Qual è il tuo «ponte» tra due mondi?"],
    n2=["B: 2 sapeva dire poco più di buongiorno · 5 odia la burocrazia · 6 unisce due rive, l'Italia e il Brasile.", "Poi cercare i connettivi: innanzitutto, inoltre, tuttavia, infine, infatti."],
    gref="connettivi_discorso_b2",
    t4="i connettivi",
    pA=("Completa con: innanzitutto · inoltre · tuttavia · infatti · infine.",
        [("___, buonasera e grazie di essere venuti. (per cominciare)", "Innanzitutto"), ("Ringrazio i colleghi; ___, ringrazio le famiglie.", "inoltre"),
         ("L'inverno è stato duro; ___, eccoci qui.", "tuttavia"), ("Il nome non è casuale: un ponte, ___, unisce.", "infatti"),
         ("___, alziamo i bicchieri.", "Infine")]),
    pAw="28mm",
    pB=[("I colleghi senza ", ["i quali", "che"], "i quali", " non sarei qui."),
        ("La persona ", ["alla quale", "la quale"], "alla quale", " devo tutto."),
        ("Ci auguriamo che ", ["sia", "è"], "sia", " un anno sereno."),
        ("Vi invito ", ["a", "di"], "a", " brindare.")],
    rule="<b>innanzitutto</b> apre · <b>inoltre</b> aggiunge · <b>tuttavia</b> oppone · <b>infatti</b> spiega · <b>infine</b> chiude. Con le preposizioni: <b>il quale, la quale, i quali</b>. <b>Ci auguriamo che</b> + congiuntivo.",
    use=["Chi ringrazieresti innanzitutto in un discorso?", "Che cosa è stato difficile quest'anno? Tuttavia…",
         "Qual è la persona alla quale devi di più?", "Che cosa ti auguri che succeda l'anno prossimo?", "A che cosa vorresti brindare oggi?"],
    n4="A: seguire il senso della frase. B: i quali · alla quale · sia · a.",
    t5="due parole",
    fl=(["salutare", "ringraziare", "raccontare", "brindare"],
        ["Cari amici, gentili ospiti…", "Desidero ringraziare… senza il quale…",
         "Quando ho cominciato… Non immaginavo che avrei…", "Ci auguriamo che… · Vi invito a brindare!"]),
    pron=("In un discorso si fa una pausa dopo il saluto e prima del brindisi: <i>Vi invito ↗ … a brindare ↘</i>. In <i>tuttavia</i> l'accento è su <b>-vi-</b>; in <i>innanzitutto</i> su <b>-tut-</b>.",
          "Ascolta e ripeti: «Innanzitutto, grazie di essere qui.» · «Vi invito a brindare.»"),
    task=("Lo studente sceglie un'occasione, prepara cinque appunti (2 minuti) e fa un discorso di due minuti, in piedi, con un bicchiere d'acqua per il brindisi.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>un matrimonio</li><li>un compleanno</li><li>un pensionamento</li><li>una laurea</li><li>una nuova attività</li><li>un addio</li></ul>",
          "Controllare le cinque parti e almeno tre connettivi; il quale con una preposizione."),
    talk5=["Che cosa ti ha emozionato di più nel tuo discorso?", "Che cosa toglieresti per renderlo più breve?"],
    n5=["curare le pause prima del brindisi.", "Lo studente deve seguire le cinque parti del riferimento. Ripresa B2 37: chiudere con un augurio con che + congiuntivo."],
    hA=("L'invito di Marco. Scegli la forma giusta.",
        "<i>Gentili amici, {0}, grazie a chi ci ha aiutato. Sabato apriamo lo studio, al {1} teniamo moltissimo. I lavori sono stati lunghi; {2}, tutto è pronto. Ci auguriamo che {3} venire e vi invitiamo {4} passare dalle sei.</i>",
        [(["innanzitutto", "infine"], "innanzitutto"), (["quale", "che"], "quale"), (["tuttavia", "infatti"], "tuttavia"),
         (["possiate", "potete"], "possiate"), (["a", "di"], "a")]),
    hB=("Riscrivi in modo più formale.",
        [("Ciao a tutti!", "Cari amici, buonasera a tutti."), ("Grazie ai colleghi, senza di loro non ce la facevo.", "Ringrazio i colleghi, senza i quali non ce l'avrei fatta."),
         ("Dai, beviamo!", "Vi invito a brindare.")]),
    watch=[("Faccio un discorso di inaugurazione dello studio.", "Faccio il discorso <b>per l'inaugurazione</b>.", "<i>per</i> indica l'occasione."),
           ("Voglio ringraziare a tutti.", "Vorrei ringraziare <b>tutti</b>.", "<i>ringraziare</i> senza <i>a</i>."),
           ("Alziamo le tazze.", "Alziamo i <b>bicchieri</b>.", "si brinda con i bicchieri.")],
    write=("Scrivi il tuo discorso per un'occasione speciale, con saluto, occasione, ringraziamenti, futuro e brindisi.",
           "Cari amici, buonasera a tutti…", ["tre connettivi", "<i>il quale</i> con preposizione", "<i>ci auguriamo che</i>"]),
    cando="So scrivere e pronunciare un breve discorso formale con i connettivi giusti.",
    nH="Prossima unità: <i>Quattro anni dopo</i> (B2 39).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 38 - Due parole")
