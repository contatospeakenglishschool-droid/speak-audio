# Speak! Indipendenza B2 - Unità 29 "Riassumere" - formato ridotto (italiano/lean_b1.py, level="B2")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 29", audio_json=os.path.join(HERE, "audio_it-b2-unita-29.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-29", "29.1 Un palazzo che torna a vivere", "29.2 Ripeti")

BODY = "<p style='margin:0 0 1mm'>A un mese dall'apertura, il nuovo hotel nel centro storico è già quasi sempre pieno. Il palazzo, chiuso da anni, è stato restaurato in meno di otto mesi: i lavori sono cominciati a febbraio e sono finiti alla fine di settembre.</p><p style='margin:0 0 1mm'>Il proprietario, il dottor Galli, spiega che il progetto è dello studio di Marco e Júlia, l'architetta brasiliana che vive a Bologna dal 2025. «La parte più difficile sono state le finestre: le abbiamo rifatte due volte», racconta. Al cantiere hanno lavorato circa trenta persone.</p><p style='margin:0 0 1mm'>Il vero punto di forza è la terrazza, con una pergola di legno chiaro disegnata proprio da Júlia, i tavoli di legno e gli ombrelloni bianchi. Il bar è aperto anche a chi non dorme in hotel: il caffè si può prendere fino a mezzanotte. La musica, però, si spegne alle undici, per rispetto dei vicini.</p><p style='margin:0 0 1mm'>Non tutto è come alcuni si aspettavano. Qualcuno aveva parlato di una piscina sul tetto, ma Galli è chiaro: «Nessuna piscina verrà mai costruita qui. Il palazzo è antico e va rispettato».</p><p style='margin:0 0 1mm'>I primi ospiti lodano la disponibilità del personale e la colazione. Secondo una vicina, la signora Rossi, la strada è di nuovo viva. Resta da vedere se il successo continuerà anche d'inverno, quando la terrazza sarà meno frequentata.</p>"

C = dict(
    level="B2", words="150–200",
    reading=dict(kicker="LA CRONACA DI BOLOGNA · MARTEDÌ 31 OTTOBRE", head="Un palazzo che torna a vivere", body=BODY),
    nn="29", title="Riassumere", subtitle="L'hotel sul giornale · <b>nominalizzazione e parole del riassunto</b>",
    cover=[("SAI FARE", "riassumere un articolo a voce e per iscritto"),
           ("LINGUA", "l'apertura, il restauro · secondo l'autore, in sintesi"),
           ("PRONUNCIA", "le pause del riassunto: <i>Inoltre, … · In sintesi, …</i>")],
    t1="le notizie",
    start=["Guarda la foto. Quando leggi le notizie, e dove?", "Qual è l'ultima notizia che hai raccontato a qualcuno?",
           "Quando racconti un film, sei breve o racconti tutto?"],
    kw=[("un testo breve con le idee principali di un altro testo", "il riassunto"), ("i lavori per riportare un edificio antico in buono stato", "il restauro"),
        ("le persone che frequentano un negozio, un bar o un hotel", "la clientela"), ("l'insieme delle regole di un luogo", "il regolamento"),
        ("la qualità migliore di qualcosa", "il punto di forza"), ("affermare e difendere un'idea", "sostenere")],
    use_words=["Qual è il punto di forza della tua città?", "C'è una regola di un regolamento che ti sembra strana?"],
    n1=["A: <i>il riassunto</i> = o resumo · <i>il restauro</i> = a restauração (de prédio) · <i>sostenere</i> = afirmar, defender.", "Ripresa: l'inaugurazione dell'hotel (B2 26)."],
    aims=["Un palazzo che torna a vivere: lettura e audio · Parliamone", "la nominalizzazione; secondo…, sostiene che…; inoltre, tuttavia, in sintesi",
          "Il riassunto a voce · ripeti (29.2) · le pause", "Riassunto di un articolo · scrittura (150–200 parole)"],
    story="Martedì 31 ottobre 2028, un mese dopo l'inaugurazione: la Cronaca di Bologna pubblica un articolo sull'hotel di GALLI (il testo della lettura): quasi sempre pieno, restaurato in meno di otto mesi, progetto di Marco e Júlia, terrazza con la pergola di Júlia, bar aperto a tutti fino a mezzanotte, musica spenta alle 23, nessuna piscina; la SIGNORA ROSSI: la strada è di nuovo viva.",
    prob="Verbo → nome: <i>aprire → l'apertura, restaurare → il restauro, aumentare → l'aumento</i>. Os erros: <s>parla sobre</s> → <b>parla di</b>; <s>segundo</s> → <b>secondo</b> (sem <i>che</i> depois); artigo antes de vogal = <b>l'</b> (<i>l'apertura, l'arrivo</i>). E no resumo não entra a opinião de quem resume.",
    real="Molti quotidiani italiani hanno le <b>pagine locali</b> (la <b>cronaca</b> della città). Il <b>riassunto</b> è un esercizio classico della scuola italiana e compare spesso anche negli esami di lingua: di solito si chiede un numero preciso di parole. Gli edifici antichi di valore sono tutelati dalla <b>Soprintendenza</b>.",
    tr=("Un palazzo che torna a vivere", "Ripeti: riassumere"),
    gist=("Leggi velocemente. Qual è il riassunto migliore?",
          ["a un mese dall'apertura, l'hotel restaurato ha successo", "l'hotel costruirà presto una piscina sul tetto", "i vicini protestano contro il nuovo hotel"]),
    detail=("vf", "Leggi di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Il restauro è durato più di un anno.", "F"), ("Le finestre sono state rifatte due volte.", "V"),
             ("La pergola è stata disegnata da Júlia.", "V"), ("Il bar è solo per gli ospiti dell'hotel.", "F"),
             ("La musica si spegne alle undici.", "V"), ("Galli pensa di costruire una piscina.", "F")]),
    talk2=["Che cosa ti convince di più di questo hotel?", "Riassumi il terzo paragrafo in una sola frase.",
           "Un hotel nuovo fa bene o male a una strada?"],
    n2=["B: 1 meno di otto mesi · 4 aperto a tutti · 6 nessuna piscina.", "Poi sottolineare tre nomi che vengono da un verbo."],
    gref="riassumere_b2",
    t4="il riassunto",
    pA=("Trasforma il verbo in un nome, con l'articolo.",
        [("L'hotel ha aperto: ___ è un successo. (aprire)", "l'apertura"), ("Il palazzo è stato restaurato: ___ è durato poco. (restaurare)", "il restauro"),
         ("I turisti sono aumentati: ___ si vede. (aumentare)", "l'aumento"), ("Galli ha deciso: ___ è chiara. (decidere)", "la decisione"),
         ("Gli ospiti sono arrivati: ___ è previsto alle 14. (arrivare)", "l'arrivo")]),
    pAw="28mm",
    pB=[("L'articolo parla ", ["dell'hotel", "sobre l'hotel"], "dell'hotel", " di Galli."),
        ("", ["Secondo il giornalista", "Secondo il giornalista che"], "Secondo il giornalista", ", la terrazza è il punto di forza."),
        ("Il bar è aperto a tutti; ", ["tuttavia", "infatti"], "tuttavia", " la musica si spegne presto.")],
    rule="Il riassunto è <b>breve</b>, in <b>terza persona</b>, al <b>presente</b> e <b>senza opinioni</b>. Usa i <b>nomi</b> (<i>l'apertura, il restauro</i>), riferisce con <b>secondo… / l'autore sostiene che…</b> e collega con <b>inoltre, tuttavia, infine, in sintesi</b>.",
    use=["Che cosa succede nel tuo quartiere? Dillo in due frasi.", "Secondo te, qual è la notizia della settimana?",
         "Un film che hai visto: riassumilo in tre frasi.", "L'apertura di quale negozio ti farebbe piacere?", "In sintesi, com'è stata la tua settimana?"],
    n4="B: 1 parla di · 2 secondo senza che · 3 contrasto.",
    t5="il riassunto a voce",
    fl=(["presentare", "riferire", "collegare", "concludere"],
        ["L'articolo parla di… · Il tema è…", "Secondo l'autore… · Il proprietario spiega che…",
         "Inoltre… · In particolare… · Tuttavia…", "Infine… · In sintesi…"]),
    pron=("Dopo il connettivo si fa una <b>breve pausa</b> e la voce resta alta: <i>Inoltre ↗ … il bar è aperto a tutti ↘</i>. In <i>l'apertura, l'aumento</i> l'articolo si lega al nome.",
          "Ascolta e ripeti: «Inoltre, il bar è aperto a tutti.» · «In sintesi, l'apertura è un successo.»"),
    task=("Il riassunto a voce: lo studente sceglie una notizia, un film o una serie e lo riassume in un minuto; l'insegnante fa due domande. Poi l'insegnante racconta qualcosa e lo studente lo riassume in tre frasi.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>una notizia locale</li><li>un film o una serie</li><li>un libro</li><li>una riunione di lavoro</li><li>chi, che cosa, dove</li><li>in sintesi…</li></ul>",
          "La serie parla di una famiglia che… Inoltre… Tuttavia… In sintesi… Correggere i dettagli inutili e le opinioni nel riassunto."),
    talk5=["Leggi l'articolo intero o solo il titolo?", "Un riassunto fatto da un'intelligenza artificiale ti basta?"],
    n5=["Lo studente deve usare un'espressione di ogni colonna e almeno due nomi (nominalizzazione).", "Ripresa B2 26: il passivo (è stato restaurato)."],
    hA=("Il riassunto di Júlia per il sito dello studio. Scegli la forma giusta.",
        "<i>L'articolo parla {0} hotel che il nostro studio ha progettato. {1} il giornalista, a un mese dall'{2} l'hotel è quasi sempre pieno. {3}, si descrive la terrazza con la pergola. {4}, l'articolo presenta il restauro come un successo.</i>",
        [(["dell'", "sull'"], "dell'"), (["Secondo", "Secondo che"], "Secondo"), (["apertura", "aprire"], "apertura"),
         (["Inoltre", "Invece"], "Inoltre"), (["In sintesi", "In anticipo"], "In sintesi")]),
    hB=("Correggi l'errore.",
        [("Segundo l'autore, il bar è bello.", "Secondo l'autore, il bar è bello."), ("La apertura è stata a settembre.", "L'apertura è stata a settembre."),
         ("Secondo Galli che non ci sarà una piscina.", "Secondo Galli, non ci sarà una piscina.")]),
    watch=[("L'articolo parla sobre l'hotel.", "L'articolo parla <b>dell'</b>hotel.", "<i>parlare di</i>."),
           ("Secondo l'autore che il bar è bello.", "<b>Secondo l'autore,</b> il bar è bello.", "<i>secondo</i> senza <i>che</i>."),
           ("La restaurazione del palazzo.", "<b>Il restauro</b> del palazzo.", "edifici = <i>restauro</i>.")],
    write=("Riassumi l'articolo «Un palazzo che torna a vivere» (o un articolo che hai letto questa settimana) senza copiare le frasi e senza dare la tua opinione.",
           "L'articolo parla di…", ["almeno tre nominalizzazioni", "<i>secondo…</i> o <i>sostiene che…</i>", "<i>inoltre, tuttavia, in sintesi</i>"]),
    cando="So riassumere un articolo con parole mie, a voce e per iscritto.",
    nH="Prossima unità: <i>Ripasso 3</i> (B2 30).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 29 - Riassumere")
