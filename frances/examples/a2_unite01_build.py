# Speak! Passerelle A2 - Unité 01 "Quoi de neuf ?" (tout en français)
# Retrouvailles; présent et passé composé (révision); participes irréguliers. Modèle pour le format A2 (8 pages).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
import speak_engine as _se
import grammar_ref_fr
_se.SERIES = "Passerelle"
setup(band="A2 · UNITÉ 01", audio_json=os.path.join(HERE, "audio_fr-a2-unite-01.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled.
PHOTOS = [('A', 'le livre', 'livre'), ('B', 'le café', 'café'), ('C', 'le train', 'train'), ('D', 'les amis', 'amis'),
          ('E', 'la mer', 'mer'), ('F', 'le carnet', 'carnet'), ('G', 'le bureau', 'bureau'), ('H', 'la famille', 'famille')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a2-unite-01"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["01.1 Dialogue"].split("\n")]
S12 = [l.split(": ", 1)[1] for l in RD["01.2 Les participes"].split("\n")]
S13 = [l.split(": ", 1)[1] for l in RD["01.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def lines(n):
        return '<div class="wline"></div>' * n

    cover = cover_html(T, "NIVEAU A2 · UNITÉ 01", "Quoi de neuf ?", "Se retrouver après les vacances et donner des nouvelles",
                       [("VOUS POUVEZ", "demander et donner des nouvelles"),
                        ("LANGUE", "présent et passé composé · eu, été, pris, vu …"),
                        ("PRONONCIATION", "[y] : eu, vu, bu · j'ai / je")])
    b.page(f"""{sec(1, "Échauffement : votre été", "8 min")}
{sub("A", "Écrivez le mot sous chaque photo.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Choisissez trois photos. Qu'est-ce que vous avez fait pendant vos dernières vacances ?", "4 min")}
<p>J'ai {A("vu la mer", "min-width:140mm")}</p><p>J'ai {A("pris le train", "min-width:140mm")}</p><p>Je suis {A("resté(e) en famille", "min-width:132mm")}</p>""",
    22, """<ol><li>A : l'élève écrit, puis lit les mots à voix haute.</li>
<li>B : acceptez les phrases avec de petites erreurs ; notez-les et revenez-y à la page 3.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots avec photos, les vacances</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Trois rencontres à la rentrée</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Présent et passé composé</td><td>3</td></tr>
<tr><td>+ Référence grammaticale</td><td>(à consulter)</td><td>Formes et participes</td><td>4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les participes · les phrases</td><td>5</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Participes et atelier des mots</td><td>6</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Des nouvelles</td><td>7</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>8</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>PREMIER COURS DE A2</h4>L'élève change de niveau : commencez par le féliciter. C'est une <b>révision</b> du présent et du passé composé ; laissez-le parler avant de corriger.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>C'est septembre : Camila commence sa deuxième année à Lyon. Ses parents sont venus en juin. Elle retrouve Thomas, Nadia et Hugo, et elle a un nouveau projet au travail : une affiche pour un musée.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« eu fui » → <b>je suis allé</b> (pas <i>j'ai allé</i>). &nbsp;·&nbsp; « eu peguei » → <b>j'ai pris</b>. &nbsp;·&nbsp; « um bom verão » → <b>un bon été</b> (<i>été</i> est masculin). &nbsp;·&nbsp; <i>eu</i> se prononce [y].</div>
<div class="box"><h4>AUDIO</h4>Piste 01.1 Trois dialogues (lent et naturel) · Piste 01.2 Les participes · Piste 01.3 Les phrases</div>""")

    mt = [("1. Avec Thomas", "b"), ("2. Avec Nadia", "c"), ("3. Avec Hugo", "a")]
    opts = ["a) le sport", "b) les vacances", "c) un nouveau projet"]
    mr = "".join(f'<tr><td>{l} &nbsp;{A(k, "min-width:9mm")}</td><td>{opts[i]}</td></tr>' for i, (l, k) in enumerate(mt))
    tf = [("Les parents de Camila sont venus en juillet.", "F : en juin."), ("Camila a vu la mer à Marseille.", "V"), ("En août, elle a travaillé.", "V"),
          ("Thomas a eu du soleil en Bretagne.", "F : de la pluie."), ("Camila a bu un café avec Hugo.", "V"), ("Le nouveau projet est un film.", "F : une affiche."),
          ("Camila a mis ses idées dans un carnet.", "V"), ("Hugo veut faire du sport.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Écoute : c'est la rentrée", "10 min")}
<p>En septembre, on parle des vacances et des nouveaux projets. (<i>la rentrée</i> = le retour après les vacances)</p>
{audiocard(["01.1 · SLOW", "01.1 · NATURAL"])}
{sub("A", "Écoutez. De quoi parlent-ils ? Reliez.", "2 min", "01.1 · NATURAL")}
<table style="margin:0">{mr}</table>
{sub("B", "Écoutez encore. Vrai (V) ou faux (F) ? Corrigez les phrases fausses.", "5 min", "01.1 · SLOW")}
<ol>{tfl}</ol>
{sub("C", "Trouvez dans les dialogues.", "3 min")}
<table style="table-layout:fixed"><tr><td>Pour demander des nouvelles : {A("Quoi de neuf ?", "min-width:40mm")}</td><td>{A("Et au travail ? · Alors, la rentrée ?", "min-width:65mm")}</td></tr></table>""",
    18, """<ol><li>A : écoutez une fois sans s'arrêter.</li>
<li>B : version lente ; arrêtez après chaque dialogue.</li>
<li>C : faites répéter les trois questions avec une belle intonation.</li></ol>""")

    ob = [("J'", "ai passé", "un très bel été."), ("Nous", "avons pris", "le train."), ("En août, j'", "ai travaillé", "."), ("Je", "travaille", "beaucoup."), ("Cette année, je", "fais", "du sport !")]
    obl = "".join(f"<li>{a} {A(x, 'min-width:30mm')} {c}</li>" for a, x, c in ob)
    pp = [("avoir", "eu"), ("être", "été"), ("prendre", "pris"), ("voir", "vu"), ("boire", "bu"), ("mettre", "mis"), ("dire", "dit"), ("faire", "fait")]
    r1 = "".join(f"<td><b>{v}</b></td>" for v, _ in pp)
    r2 = "".join(f"<td>{A(x, 'min-width:12mm')}</td>" for _, x in pp)
    ck = [("Le lundi, je", ["travaille", "ai travaillé"], "travaille", "à l'agence."), ("Hier, Camila", ["boit", "a bu"], "a bu", "un café."),
          ("En juin, ils", ["viennent", "sont venus"], "sont venus", "à Lyon."), ("Maintenant, Hugo", ["fait", "a fait"], "fait", "du sport.")]
    ct = "".join(f"<li>{s} {ch(o, a)} {e}</li>" for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : présent et passé composé", "10 min")}
{sub("A", "Observez dans l'écoute. Complétez les verbes.", "3 min")}
<ol>{obl}</ol>
{sub("B", "Classez : quelles phrases parlent de maintenant ? Lesquelles parlent d'une action finie ?", "1 min")}
<p>Maintenant : {A("4, 5", "min-width:30mm")} &nbsp; Action finie : {A("1, 2, 3", "min-width:30mm")}</p>
{sub("C", "Les participes irréguliers. Complétez (page 4).", "3 min")}
<table class="ck"><tr>{r1}</tr><tr>{r2}</tr></table>
{sub("D", "Choisissez.", "3 min")}
<ol>{ct}</ol>""",
    18, """<ol><li>A : laissez l'élève chercher dans sa mémoire, puis réécoutez.</li>
<li>D : demandez le mot qui aide à choisir : <i>le lundi, hier, en juin, maintenant</i>.</li></ol>""")

    grammar_ref_fr.present_passe_compose(b)

    b.page(f"""<div class="box sand" style="margin-top:0"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th><th>Pourquoi ?</th></tr>
<tr><td>J'ai allé en Bretagne.</td><td><b>Je suis allé en Bretagne.</b></td><td><i>aller</i> + être</td></tr>
<tr><td>J'ai prendu le train.</td><td><b>J'ai pris le train.</b></td><td>participe irrégulier</td></tr>
<tr><td>Je n'ai vu pas Hugo.</td><td><b>Je n'ai pas vu Hugo.</b></td><td><i>ne … pas</i> autour de <i>ai</i></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["01.2", "01.3"])}
{sub("A", "Écoutez et répétez. Les participes.", "2 min", "01.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S12)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "01.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S13)}</div>
<div class="box"><h4>LES SONS</h4><i>eu, vu, bu</i> : le son [y] (dites « i » avec la bouche de « ou »). &nbsp;·&nbsp; <i>j'ai</i> [ʒe] (passé) · <i>je</i> [ʒə] (présent) : <i>je fais</i> / <i>j'ai fait</i>.</div>""",
    26, """<ol><li>Erreurs : l'élève cache la colonne « Dites » et corrige.</li>
<li>4A : piste 01.2. 4B : piste 01.3.</li></ol>""")

    gp = [("Hier, j'", "ai vu", "un bon film. (voir)"), ("Ce matin, nous", "avons bu", "un thé. (boire)"), ("Elle", "a mis", "son manteau. (mettre)"),
          ("Vous", "avez été", "malade ? (être)"), ("Ils", "ont dit", "bonjour. (dire)"), ("Tu", "es venu(e)", "en métro ? (venir)")]
    gl = "".join(f'<li value="{i+1}">{a} {A(x, "min-width:28mm")} {c}</li>' for i, (a, x, c) in enumerate(gp))
    od = [("eu / J'ai / de / la / chance", "J'ai eu de la chance."), ("n'ai / Je / pas / le / pris / bus", "Je n'ai pas pris le bus.")]
    ol = "".join(f"<li><i>{a}</i><div class='wline'>{R(x)}</div></li>" for a, x in od)
    wb = [("un voyage", "voyager"), ("le travail", "travailler"), ("une visite", "visiter"), ("une décision", "décider"), ("un retour", "retourner")]
    w1 = "".join(f"<td><b>{n}</b></td>" for n, _ in wb)
    w2 = "".join(f"<td>{A(v, 'min-width:24mm')}</td>" for _, v in wb)
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Mettez au passé composé.", "3 min")}
<ol style="line-height:1.8">{gl}</ol>
{sub("B", "Mettez dans l'ordre.", "2 min")}
<ol>{ol}</ol>
{sub("C", "Atelier des mots. Trouvez le verbe.", "3 min")}
<table class="ck"><tr>{w1}</tr><tr>{w2}</tr></table>""",
    22, """<ol><li>A : <i>venir</i> se conjugue avec <i>être</i>.</li>
<li>C : puis une phrase avec deux verbes au passé composé.</li></ol>""")

    qs = [("Quoi de neuf ?", ""), ("Qu'est-ce que tu as fait cet été ?", ""), ("Tu as vu un bon film ?", ""), ("Tu as pris des vacances ?", ""), ("Et maintenant, qu'est-ce que tu fais le week-end ?", "")]
    qr = "".join(f"<tr><td style='width:85mm'><b>{q}</b></td><td></td></tr>" for q, _ in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Vous retrouvez un ami après les vacances. Posez les questions à votre enseignant. Notez les réponses.", "5 min")}
<table style="margin:0">{qr}</table>
<div class="bank">Ah bon ? · Super ! · C'est vrai ? · Oh, dommage ! · Et après ? · Et toi ?</div>
{sub("B", "Changez de rôle. Racontez votre été et votre vie maintenant. Ajoutez des détails : où ? avec qui ? c'était comment ?", "4 min")}
{sub("C", "Jeu : deux vraies, une fausse. Dites trois phrases au passé composé. Votre enseignant trouve la phrase fausse.", "3 min")}
<p class="small"><b>Exemple :</b> <i>J'ai pris l'avion. J'ai bu dix cafés hier. J'ai vu la tour Eiffel.</i></p>""",
    30, """<ol><li>A : jouez un ami (vacances à Nice, ou à la maison) ; l'élève réagit avec les expressions.</li>
<li>B : ne coupez pas ; corrigez trois erreurs à la fin.</li>
<li>C : posez des questions avant de deviner.</li></ol>""")

    pc = [("Je peux demander des nouvelles."), ("Je peux raconter mes vacances."), ("Je connais les participes : eu, été, pris, vu …"), ("Je distingue le présent et le passé composé.")]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>Un message à Julien (50 à 75 mots) : « Quoi de neuf ? »</b></p>
<ol><li>Saluez Julien et posez une question.</li><li>Racontez deux ou trois choses de vos vacances (passé composé).</li>
<li>Dites ce que vous faites maintenant (présent).</li><li>Terminez : <i>À bientôt ! / Bises.</i></li></ol>
{lines(8)}""",
    34, """<p>Modèle possible : <i>Salut Julien ! Quoi de neuf ? Moi, j'ai passé un bon été. J'ai été à la mer avec ma famille et j'ai pris des photos. Maintenant, je travaille beaucoup et je fais du sport le samedi. Et toi, tu as pris des vacances ? À bientôt !</i><br>Prochaine unité : <i>Ça fait longtemps !</i></p>""")

    b.extra("Transcriptions", f"""
{sub("01.1", "Trois dialogues (lent et naturel)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("01.2", "Les participes")}
<p>{" · ".join(S12)}</p>
{sub("01.3", "Les phrases")}
<p>{" · ".join(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Passerelle 01 - Quoi de neuf")
