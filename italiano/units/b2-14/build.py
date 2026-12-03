# Speak! Indipendenza B2 - Unità 14 "Dal notaio" - formato ridotto (italiano/lean_b1.py, level="B2"), pagina 2 = LETTURA
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Indipendenza"
setup(band="B2 · UNITÀ 14", audio_json=os.path.join(HERE, "audio_it-b2-unita-14.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b2-unita-14", "14.1 Il giorno del rogito", "14.2 Ripeti")

TEXT = """<p style="margin:0 0 1mm">Gentile cliente, il giorno della firma dell'atto di compravendita <b>ci si deve presentare</b> allo studio con un documento d'identità valido e il codice fiscale. <b>Si è pregati</b> di arrivare con dieci minuti di anticipo: se una delle parti è in ritardo, l'appuntamento può slittare. Chi è sposato deve indicare il regime patrimoniale.</p>
<p style="margin:0 0 1mm">Il notaio legge l'atto ad alta voce, dall'inizio alla fine: è un obbligo di legge. <b>Si può</b> interrompere la lettura in qualsiasi momento per fare domande, e <b>non si è tenuti</b> a firmare finché tutto non è chiaro. Se una delle parti non conosce abbastanza bene l'italiano, <b>si deve</b> nominare un interprete.</p>
<p style="margin:0 0 1mm">Il prezzo <b>si paga</b> al momento della firma, con assegni circolari o con bonifico. Se <b>ci si è rivolti</b> a una banca per il mutuo, di solito il funzionario della banca firma l'atto di mutuo lo stesso giorno. Le imposte <b>si versano</b> tramite il notaio, che si occupa anche della registrazione e della trascrizione dell'atto.</p>
<p style="margin:0">Una volta firmato l'atto, <b>si è proprietari</b> a tutti gli effetti e, di solito, <b>si ricevono</b> le chiavi. Chi chiede le agevolazioni prima casa si impegna a trasferire la residenza nel comune entro diciotto mesi. Per qualsiasi dubbio, <b>ci si può rivolgere</b> alla segreteria dello studio.</p>"""

C = dict(
    level="B2", words="150–200",
    reading=dict(kicker="STUDIO NOTARILE · PROMEMORIA PER IL GIORNO DELL'ATTO", head="Il rogito: che cosa si deve sapere", body=TEXT),
    nn="14", title="Dal notaio", subtitle="Il giorno del rogito · <b>il si impersonale avanzato</b>",
    cover=[("SAI FARE", "capire un testo burocratico, spiegare una procedura"),
           ("LINGUA", "ci si deve presentare · si è proprietari · ci si è trovati bene"),
           ("PRONUNCIA", "<i>ci si</i> legato e le doppie: <i>interrompere</i>")],
    t1="dal notaio",
    start=["Guarda la foto. Che documento sta firmando, secondo te?", "Hai mai firmato un contratto importante? Com'è andata?",
           "Nel tuo paese chi si occupa dei documenti quando si compra una casa?"],
    kw=[("il pubblico ufficiale che dà valore legale a un contratto", "il notaio"), ("l'atto di compravendita firmato davanti al notaio", "il rogito"),
        ("chi compra una casa o un altro bene", "l'acquirente"), ("un assegno emesso dalla banca, con i soldi già garantiti", "l'assegno circolare"),
        ("firmare, nel linguaggio dei documenti", "sottoscrivere"), ("gli sconti sulle imposte previsti dalla legge", "le agevolazioni")],
    use_words=["Nel tuo paese ci sono agevolazioni per chi compra la prima casa?", "Hai mai pagato con un assegno? Si usa ancora?"],
    n1=["A: <i>il rogito</i> = escritura definitiva · <i>l'acquirente</i> = comprador · <i>sottoscrivere</i> = assinar (formal).", "Ripresa: il mutuo (B2 11) e il compromesso (B2 13)."],
    aims=["Il giorno del rogito: lettura e audio · Parliamone", "il si impersonale avanzato: ci si, si è + plurale, modali, tempi composti",
          "Lo sportello · ripeti (14.2) · ci si legato e le doppie", "La mail di Júlia ai genitori · trasforma · scrittura (150–200 parole)"],
    story="Giovedì 22 giugno 2028, studio notarile in centro. Prima del rogito Júlia riceve dallo studio un promemoria (il testo della lettura). Al rogito ci sono il proprietario, l'agente e il funzionario della banca per il mutuo. Il notaio legge tutto l'atto ad alta voce; Júlia lo interrompe due volte per chiedere chiarimenti. Si pagano prezzo e imposte e Júlia riceve le chiavi della casa con la terrazza. La Signora Rossi non sa ancora niente (B2 16).",
    prob="O português tem <i>a gente</i> e o <i>se</i> (<i>vende-se</i>), mas não tem o <i>ci si</i>: o aluno diz <s>si si presenta</s> → <b>ci si presenta</b>. Outros erros: 1) <i>a gente está cansada</i> leva ao singular: <s>si è stanco</s> → <b>si è stanchi</b>; 2) auxiliar <i>avere</i>: <s>si ha firmato</s> → <b>si è firmato</b>; 3) <s>si deve presentarsi</s> → <b>ci si deve presentare</b>.",
    real="Il <b>rogito</b> è un atto pubblico: per legge il notaio deve <b>leggerlo</b> alle parti prima della firma; se una parte non conosce l'italiano, serve un <b>interprete</b>. Per la <b>prima casa</b> comprata da un privato l'imposta di registro è del 2% e bisogna portare la residenza nel comune entro 18 mesi.",
    tr=("Il giorno del rogito", "Ripeti: il si impersonale"),
    gist=("Leggi velocemente. Questo testo è…",
          ["un promemoria con le istruzioni per il giorno della firma", "un articolo sul mercato delle case", "una lettera della banca a Júlia"]),
    detail=("vf", "Leggi di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Bisogna portare un documento d'identità e il codice fiscale.", "V"), ("Se una parte arriva in ritardo, l'appuntamento è annullato.", "F"),
             ("Il notaio legge solo le parti più importanti dell'atto.", "F"), ("Durante la lettura si possono fare domande.", "V"),
             ("Il prezzo si paga una settimana dopo la firma.", "F"), ("Con le agevolazioni prima casa bisogna trasferire la residenza.", "V")]),
    talk2=["Quali regole ti sembrano utili? Quali ti sorprendono?", "Come funziona nel tuo paese quando si compra una casa?",
           "Come si sentirà Júlia il giorno del rogito?"],
    n2=["B: 2 l'appuntamento «può slittare» · 3 legge tutto, dall'inizio alla fine · 5 al momento della firma.", "Talk2: Júlia interrompe il notaio due volte; alla fine riceve le chiavi."],
    gref="impersonale_avanzato_b2",
    t4="ci si, si è stanchi, si è firmato",
    pA=("Completa con il si impersonale (presente o passato prossimo).",
        [("Dal notaio ___ (presentarsi) con un documento.", "ci si presenta"), ("Dopo tre ore di lettura ___ (essere) stanchi.", "si è"),
         ("Ieri dal notaio ___ (trovarsi) bene.", "ci si è trovati"), ("Durante la lettura ___ (potere) fare domande.", "si può"),
         ("Ieri ___ (pagare) anche le imposte.", "si sono pagate")]),
    pAw="34mm",
    pB=[("Prima del rogito ", ["ci si deve", "si deve"], "ci si deve", " informare bene."),
        ("Dopo la firma si è ", ["proprietari", "proprietario"], "proprietari", " a tutti gli effetti."),
        ("Ieri si ", ["è parlato", "ha parlato"], "è parlato", " a lungo del prezzo.")],
    rule="Con i verbi riflessivi: <b>ci si</b> (<i>ci si presenta</i>). Con <i>essere</i> + aggettivo: <b>plurale</b> (<i>si è stanchi</i>). Con i modali: <i>si può firmare, ci si deve presentare</i>. Tempi composti sempre con <b>essere</b>: <i>si è lavorato</i> (verbi con <i>avere</i>, -o), <i>si è arrivati, ci si è trovati</i> (verbi con <i>essere</i>, -i), <i>si sono pagate le imposte</i> (accordo con l'oggetto).",
    use=["Nel tuo paese, come ci si comporta in un ufficio pubblico?", "Che cosa si deve fare nel tuo paese per comprare una casa?",
         "Quando si è più stanchi: dopo un trasloco o dopo un esame?", "Racconta un ufficio dove ci si è trovati bene (o male).",
         "Che cosa non si può fare nel tuo posto di lavoro?"],
    n4="A: 3 <i>trovati</i> al plurale · 5 accordo con <i>le imposte</i>. B: 2 plurale · 3 sempre <i>essere</i>.",
    t5="lo sportello",
    fl=(["chiedere chiarimenti", "spiegare una procedura", "controllare di aver capito", "esprimere un dubbio"],
        ["Scusi, che cosa si intende per…? · Mi può spiegare…?", "Ci si deve… · Si è tenuti a… · Si è pregati di…",
         "Se ho capito bene, … · Quindi si deve…?", "Non mi è chiaro se… · E nel caso in cui…?"]),
    pron=("In <i>ci si</i> i due suoni sono diversi: <i>ci</i> come in <i>cena</i>, <i>si</i> con la <i>s</i> sorda. Dillo legato, senza pausa: <i>ci-si-de-ve, ci-si-è-ri-vol-ti</i>. Attenzione anche alle doppie: <i>interrompere, arrivare</i>.",
          "Ascolta e ripeti. Poi leggi: «Si può interrompere la lettura in qualsiasi momento.»"),
    task=("Lo sportello: l'insegnante è un impiegato (studio notarile, banca, comune) e spiega una procedura con il si impersonale; lo studente chiede chiarimenti e riassume. Poi si scambiano i ruoli: lo studente spiega una procedura del suo paese.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>Che cosa si deve portare?</li><li>Quanto si paga?</li><li>Si può pagare con…?</li><li>Entro quando…?</li><li>Ci si deve prenotare?</li><li>E se si arriva in ritardo?</li></ul>",
          "Impiegato: Ci si deve presentare con… · Si è tenuti a… Studente: Scusi, si può…? · Quindi, se ho capito bene, si deve… Correggere <i>si si</i> e <i>si ha</i>."),
    talk5=["La burocrazia italiana ha fama di essere complicata. E quella del tuo paese?", "È giusto che il notaio legga tutto l'atto, anche se ci vuole un'ora?"],
    n5=["Correggere <i>si si</i> subito, anche nelle domande.", "Pretendere almeno due <i>ci si</i>, un modale impersonale e un tempo composto nel riassunto."],
    hA=("La mail di Júlia ai genitori, la sera del rogito. Scegli la forma giusta.",
        "<i>Cari mamma e papà, da oggi sono proprietaria! Dal notaio {0} alle dieci in punto. Il notaio ha letto tutto l'atto: dopo un'ora {1} stanchi, ma {2} interrompere quando non si capiva qualcosa. Poi {3} le imposte e alla fine ho ricevuto le chiavi. Insomma, {4} bene. Adesso devo solo dirlo alla Signora Rossi… Baci, Júlia</i>",
        [(["ci si è presentati", "si è presentato"], "ci si è presentati"), (["si era", "si erano"], "si era"), (["si poteva", "si potevano"], "si poteva"),
         (["si sono pagate", "si è pagato"], "si sono pagate"), (["ci si è trovati", "si è trovato"], "ci si è trovati")]),
    hB=("Riscrivi le frasi con il si impersonale.",
        [("Tutti devono portare il codice fiscale.", "Si deve portare il codice fiscale."),
         ("Tutti si alzano presto il giorno del rogito.", "Ci si alza presto il giorno del rogito."),
         ("Abbiamo firmato l'atto alle undici.", "Si è firmato l'atto alle undici.")]),
    watch=[("Si si presenta con un documento.", "<b>Ci si</b> presenta con un documento.", "verbo riflessivo: <i>ci si</i>."),
           ("Dopo la firma si è proprietario.", "Dopo la firma si è <b>proprietari</b>.", "<i>si è</i> + plurale."),
           ("Si ha firmato l'atto.", "Si <b>è</b> firmato l'atto.", "tempi composti: sempre <i>essere</i>.")],
    write=("Scrivi un promemoria per uno straniero che deve fare una pratica nel tuo paese (aprire un conto, rinnovare un documento, affittare una casa): che cosa si deve portare, come si fa, che cosa si può fare in caso di problemi.",
           "Gentile utente, per… ci si deve…", ["almeno due forme con <i>ci si</i>", "almeno due modali impersonali (<i>si può, si deve</i>)",
                                              "una frase con <i>si è</i> + aggettivo plurale e una al passato (<i>si è…</i>)"]),
    cando="So capire un testo burocratico e spiegare una procedura con il si impersonale.",
    nH="Prossima unità: <i>Una tesi su…</i> (B2 15).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B2 Indipendenza 14 - Dal notaio")
