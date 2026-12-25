# Speak! Progresso B1 - Unità 41 "Che regalo faccio?" - formato ridotto (italiano/lean_b1.py, level B1)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_it import *
import speak_engine as _se
import lean_b1
_se.SERIES = "Progresso"
setup(band="B1 · UNITÀ 41", audio_json=os.path.join(HERE, "audio_it-b1-unita-41.json"), img_dir=os.path.join(HERE, "img"), lang="it-IT")
SCRIPT, S2 = lean_b1.load_script(HERE, "it-b1-unita-41", "41.1 Che regalo faccio?", "41.2 Ripeti")

C = dict(
    nn="41", title="Che regalo faccio?", subtitle="La Befana di Júlia · <b>i pronomi combinati in azione</b>",
    cover=[("SAI FARE", "chiedere consiglio e scegliere un regalo"),
           ("LINGUA", "gliel'ho dato · me le chiede · te la preparo"),
           ("PRONUNCIA", "gli e gliel'")],
    t1="i regali",
    start=["Guarda la foto. Ti piace fare regali?", "Qual è l'ultimo regalo che hai fatto? A chi?",
           "Che cosa regali quando non hai idee?"],
    kw=[("il contorno di legno o metallo di una foto", "la cornice"), ("si porta al collo quando fa freddo", "la sciarpa"),
        ("la vecchietta che porta dolci il 6 gennaio", "la Befana"), ("si appende e si riempie di dolci", "la calza"),
        ("una cosa che arriva senza che uno se l'aspetti", "la sorpresa"), ("un'idea che si dà a chi chiede aiuto", "il consiglio")],
    use_words=["Hai mai ricevuto una bella sorpresa?", "A chi chiedi un consiglio per i regali?"],
    n1=["A: <i>la cornice</i> = a moldura · <i>la sciarpa</i> = o cachecol · <i>la calza</i> = a meia.", "Ripresa B1 40: il ritorno dal Brasile."],
    aims=["Júlia e Giulia scelgono i regali · Parliamone", "i pronomi combinati: me lo, te la, glielo, gliene, e l'accordo al passato",
          "Lingua per i regali · ripeti (41.2) · al negozio", "Un messaggio su un regalo · scrittura (100–150 parole)"],
    story="Mercoledì 5 gennaio 2028, al Bar Giulia. JÚLIA non ha il regalo per la SIGNORA ROSSI (il caffè del Brasile gliel'ha già dato lunedì). GIULIA suggerisce una foto della famiglia in una cornice e prepara la calza della Befana per BRUNO. È una sorpresa.",
    prob="I pronomi doppi non esistono quasi più nel parlato brasiliano: \"eu dei pra ela\" → <b>gliel'ho dato</b>. <b>Gli</b> e <b>le</b> diventano <b>glie-</b>: <s>le lo do</s> → <b>glielo do</b>. Il participio si accorda: <b>me le ha fatte</b> vedere.",
    real="Il 6 gennaio è la <b>Befana</b>: i bambini trovano la <b>calza</b> con i dolci (e, per scherzo, il carbone di zucchero). Con la Befana finiscono le feste: <i>l'Epifania tutte le feste porta via</i>.",
    tr=("Che regalo faccio?", "Ripeti: i pronomi"),
    gist=("Domani è la Befana. Ascolta. Che cosa decide di regalare Júlia alla signora Rossi?",
          ["una foto in una cornice", "una sciarpa", "un libro di ricette"]),
    detail=("vf", "Ascolta di nuovo. Vero (V) o falso (F)? Correggi le frasi false.",
            [("Júlia ha già dato il caffè alla signora.", "V"), ("La signora non ha libri di ricette.", "F"),
             ("La signora ha poche sciarpe.", "F"), ("La signora chiede spesso le foto della famiglia.", "V"),
             ("Giulia prepara la calza per Bruno.", "V"), ("Júlia deve pagare la calza subito.", "F")]),
    talk2=["Il consiglio di Giulia è buono? Perché?", "Meglio un regalo utile o un regalo del cuore?",
           "Da te si fanno regali a gennaio?"],
    n2=["B: 2 ce l'ha già · 3 ne ha almeno dieci · 6 pagherà con i cannoli.", "Poi cercare tutti i pronomi doppi: a chi e a che cosa si riferiscono?"],
    gref="pronomi_combinati_b1",
    t4="i pronomi combinati",
    pA=("Completa con i pronomi doppi.",
        [("Hai dato il caffè alla signora? Sì, ___ ho dato lunedì.", "gliel'"), ("Mi presti la sciarpa? Sì, ___ presto subito.", "te la"),
         ("Chi ti regala i cannoli? ___ regala Giulia.", "Me li"), ("Quante foto le porti? ___ porto una.", "Gliene"),
         ("Quando ci mandate le foto? ___ mandiamo stasera.", "Ve le")]),
    pAw="28mm",
    pB=[("Il libro? ", ["Glielo", "Lo gli"], "Glielo", " ha regalato Davide."),
        ("Le sciarpe? Me le ha ", ["fatte", "fatto"], "fatte", " vedere."),
        ("È una sorpresa: non ", ["dirglielo", "dirlogli"], "dirglielo", "."),
        ("La calza? ", ["Te la", "Ti la"], "Te la", " preparo io.")],
    rule="<b>mi, ti, ci, vi</b> diventano <b>me, te, ce, ve</b> davanti a lo, la, li, le, ne. <b>gli / le</b> diventano <b>glie-</b>: glielo, gliela, gliene. Al passato il participio si accorda: <b>gliel'ho data</b>.",
    use=["Hai un libro preferito? Chi te l'ha regalato?", "Presti la tua macchina? A chi la presteresti?",
         "Mandi spesso foto ai tuoi? Quando gliele mandi?", "Chi ti ha insegnato a cucinare? Che cosa ti ha insegnato?", "Se ti chiedo un consiglio, me lo dai?"],
    n4="A: attenzione a gliel' davanti a ho. B: Glielo · fatte · dirglielo · Te la.",
    t5="al negozio di regali",
    fl=(["chiedere consiglio", "consigliare", "decidere", "pagare e ringraziare"],
        ["Mi serve un'idea per… · Che cosa mi consiglia?", "Perché non gli regala…? · Gliela consiglio.",
         "Ce l'ha già. · Va bene, lo prendo.", "Me lo può incartare? · Quanto le devo?"]),
    pron=("<i>Gli</i> si dice con la lingua contro il palato, come in <i>figlia</i> ma più forte: <i>glielo, gliela, gliene</i>. In <i>gliel'ho</i> non c'è pausa.",
          "Ascolta e ripeti: «Gliel'ho già dato.» · «Non glielo dico.»"),
    task=("Role-play: lo studente entra in un negozio e cerca un regalo; l'insegnante è il commesso e propone tre cose. Lo studente risponde con un pronome doppio.",
          "<ul style='line-height:1.45;font-size:8.9pt;margin:0;columns:2'><li>per la nonna</li><li>per un collega</li><li>per un bambino</li><li>per il capo</li><li>per un amico</li><li>per i vicini</li></ul>",
          "Gliela consiglio. · Ce l'ha già. · Me lo incarta? · Glielo do domani."),
    talk5=["Qual è il regalo più strano che hai ricevuto?", "Lo hai tenuto o l'hai regalato a un altro?"],
    n5=["curare il suono gli.", "Lo studente deve usare almeno quattro pronomi doppi. Ripresa B1 40: raccontare le feste con il passato."],
    hA=("Il messaggio di Júlia alla mamma. Scegli la forma giusta.",
        "<i>Mamma, la foto di Natale è bellissima! {0} mandi ancora una volta? {1} stampo e {2} regalo alla signora Rossi. E la ricetta del pudim? {3} ha chiesta ieri: {4} ho promessa.</i>",
        [(["Me la", "Mi la"], "Me la"), (["La", "Gli"], "La"), (["gliela", "la gli"], "gliela"),
         (["Me l'", "Mi l'"], "Me l'"), (["gliel'", "le l'"], "gliel'")]),
    hB=("Rispondi con un pronome doppio.",
        [("Hai portato il caffè alla signora?", "Sì, gliel'ho portato."), ("Mi dai il tuo numero?", "Sì, te lo do."),
         ("Quante foto mandi ai tuoi?", "Gliene mando due.")]),
    watch=[("Le lo do domani.", "<b>Glielo</b> do domani.", "<i>le + lo</i> diventa <i>glielo</i>."),
           ("Faccio un regalo per Bruno.", "Faccio un regalo <b>a</b> Bruno.", "<i>fare un regalo a</i>."),
           ("La foto è in un quadro di legno.", "La foto è in una <b>cornice</b> di legno.", "<i>il quadro</i> è il dipinto.")],
    write=("Scrivi a un amico: quale regalo hai scelto, per chi, perché, e come glielo darai.",
           "Ciao! Finalmente ho trovato il regalo per…", ["tre pronomi doppi", "un passato prossimo", "una domanda finale"]),
    cando="So chiedere consiglio su un regalo e usare i pronomi combinati parlando.",
    nH="Prossima unità: <i>Il pacco non è arrivato</i> (B1 42).",
)

if __name__ == "__main__":
    render(lean_b1.make_build(C, SCRIPT, S2), sys.argv[1] if len(sys.argv) > 1 else "B1 Progresso 41 - Che regalo faccio")
