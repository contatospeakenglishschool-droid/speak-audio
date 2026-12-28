# Speak! Passerelle A2 - Unité 04 "Elle est comment ?" (tout en français)
# description physique et caractère; c'est / il est.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
import speak_engine as _se
import grammar_ref_fr
_se.SERIES = "Passerelle"
setup(band="A2 · UNITÉ 04", audio_json=os.path.join(HERE, "audio_fr-a2-unite-04.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled.
PHOTOS = [('A', 'les lunettes', 'lunettes'), ('B', 'la barbe', 'barbe'), ('C', 'les cheveux bouclés', 'cheveux bouclés'), ('D', 'les cheveux roux', 'cheveux roux'),
          ('E', 'la moustache', 'moustache'), ('F', 'les yeux bleus', 'yeux bleus'), ('G', 'le sourire', 'sourire'), ('H', 'les cheveux gris', 'cheveux gris')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a2-unite-04"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["04.1 Dialogue"].split("\n")]
S32 = [l.split(": ", 1)[1] for l in RD["04.2 Les adjectifs"].split("\n")]
S33 = [l.split(": ", 1)[1] for l in RD["04.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def lines(n):
        return '<div class="wline"></div>' * n
    def gaps(rows, w="22mm"):
        return "".join(f'<li value="{i+1}">{a} {A(x, "min-width:" + w)} {c}</li>' for i, (a, x, c) in enumerate(rows))

    cover = cover_html(T, "NIVEAU A2 · UNITÉ 04", "Elle est comment ?", "Décrire une personne",
                       [("VOUS POUVEZ", "décrire le physique et le caractère d'une personne"),
                        ("LANGUE", "c'est / il est · les adjectifs"),
                        ("PRONONCIATION", "masculin / féminin : grand, grande")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Mes cheveux sont …", "bruns, courts"), ("Mes yeux sont …", "marron"), ("Je suis …", "calme, curieux")])
    b.page(f"""{sec(1, "Échauffement : un visage", "8 min")}
{sub("A", "Écrivez le mot sous chaque photo.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Complétez.", "4 min")}
<table class="ck"><tr>{me}</tr></table>""",
    26, """<ol><li>A : l'élève écrit, puis lit les mots.</li>
<li>B : <i>marron</i> ne change pas : <i>les yeux marron</i>.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots du visage</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Trois conversations sur deux personnes</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>c'est / il est</i> et le féminin</td><td>3</td></tr>
<tr><td>+ Référence grammaticale</td><td>(à consulter)</td><td>Formes et usages</td><td>4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les adjectifs · les phrases</td><td>5</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Décrire, atelier des mots</td><td>6</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Des portraits</td><td>7</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>8</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les transcriptions sont à la dernière page.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Après la fête, Léa pose des questions sur Karim. Au bureau, Camila prépare son rendez-vous avec la directrice du musée. Au café, Nadia parle de son cousin.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« Ele é um fotógrafo » → <b>C'est un photographe.</b> &nbsp;·&nbsp; « Ela tem o cabelo curto » → <b>Elle a les cheveux courts.</b> &nbsp;·&nbsp; « Como ele é? » → <b>Il est comment ?</b></div>
<div class="box"><h4>AUDIO</h4>Piste 04.1 Trois dialogues (lent et naturel) · Piste 04.2 Les adjectifs · Piste 04.3 Les phrases</div>""")

    who = [("Il porte des lunettes.", "Karim"), ("Elle a les cheveux gris.", "la directrice"), ("Il est très doué.", "Karim"),
           ("Elle est petite et mince.", "la directrice"), ("Il n'est pas très organisé.", "Karim")]
    wl = "".join(f"<li>{a} {A(x, 'min-width:32mm')}</li>" for a, x in who)
    tf = [("Léa connaît bien le caractère de Karim.", "F : elle pose des questions."), ("Karim a les cheveux longs.", "F : courts."), ("La directrice a environ cinquante ans.", "V"),
          ("La directrice est désagréable.", "F : exigeante mais gentille."), ("Camila aime les photos.", "V"), ("Camila est souvent en retard.", "F : elle est toujours à l'heure.")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Écoute : il est comment ?", "10 min")}
<p>Camila parle de deux personnes.</p>
{audiocard(["04.1 · SLOW", "04.1 · NATURAL"])}
{sub("A", "Écoutez. C'est Karim ou la directrice du musée ?", "3 min", "04.1 · NATURAL")}
<ol style="line-height:1.7">{wl}</ol>
{sub("B", "Écoutez encore. Vrai (V) ou faux (F) ? Corrigez les phrases fausses.", "5 min", "04.1 · SLOW")}
<ol>{tfl}</ol>
{sub("C", "Trouvez dans les dialogues trois adjectifs positifs.", "2 min")}
<p>{A("sympa · calme · drôle · intéressant · gentille · doué", "min-width:130mm")}</p>""",
    18, """<ol><li>A : écoutez une fois sans s'arrêter.</li>
<li>B : version lente ; arrêtez après chaque dialogue.</li></ol>""")

    ob = [("", "Il est", "grand et brun."), ("", "C'est", "un garçon intéressant."), ("", "C'est", "une femme d'environ cinquante ans."), ("", "Elle est", "petite et mince."), ("", "C'est", "un bon photographe."), ("", "Il est", "très doué.")]
    pr = [("grand", "grande"), ("petit", "petite"), ("gentil", "gentille"), ("sérieux", "sérieuse"), ("sportif", "sportive"), ("timide", "timide")]
    r1 = "".join(f"<td><b>{m}</b></td>" for m, _ in pr)
    r2 = "".join(f"<td>{A(f, 'min-width:17mm')}</td>" for _, f in pr)
    jn = [("Il est grand et sérieux.", "Elle est grande et sérieuse."), ("Il est gentil et sportif.", "Elle est gentille et sportive."), ("C'est un bon ami.", "C'est une bonne amie.")]
    jl = "".join(f"<li><i>{a}</i><div class='wline'>{R(x)}</div></li>" for a, x in jn)
    b.page(f"""{sec(3, "Grammaire : c'est / il est", "10 min")}
{sub("A", "Complétez avec c'est, il est ou elle est.", "3 min")}
<ol>{gaps(ob)}</ol>
{sub("B", "Écrivez le féminin (page 4).", "2 min")}
<table class="ck"><tr>{r1}</tr><tr>{r2}</tr></table>
{sub("C", "Écrivez au féminin.", "5 min")}
<ol>{jl}</ol>""",
    18, """<ol><li>A : demandez : <i>Qu'est-ce qu'il y a après « c'est » ? Et après « il est » ?</i></li>
<li>B : lisez chaque paire ; l'élève écoute la consonne finale.</li></ol>""")

    grammar_ref_fr.cest_il_est(b)

    b.page(f"""<div class="box sand" style="margin-top:0"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th><th>Pourquoi ?</th></tr>
<tr><td>Il est un garçon sympa.</td><td><b>C'est un garçon sympa.</b></td><td><i>un</i> + nom</td></tr>
<tr><td>Elle a le cheveu court.</td><td><b>Elle a les cheveux courts.</b></td><td>toujours au pluriel</td></tr>
<tr><td>Ma mère ? C'est gentille.</td><td><b>Elle est gentille.</b></td><td>adjectif seul</td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["04.2", "04.3"])}
{sub("A", "Écoutez et répétez. Masculin, puis féminin.", "2 min", "04.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S32)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "04.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S33)}</div>
<div class="box"><h4>LES SONS</h4>Au féminin, on entend la consonne : <i>peti(t)</i> → <i>petite</i>. &nbsp;·&nbsp; <i>sérieux</i> [ø] → <i>sérieuse</i> [øz]. &nbsp;·&nbsp; <i>gentil</i> : le <i>l</i> ne se prononce pas ; <i>gentille</i> : [ij].</div>""",
    26, """<ol><li>Erreurs : l'élève cache la colonne « Dites » et corrige.</li>
<li>4A : après la piste, dites un masculin ; l'élève dit le féminin.</li></ol>""")

    gp = [("Karim ?", "C'est", "le cousin de Nadia."), ("Nadia ?", "Elle est", "très dynamique."), ("Thomas ?", "C'est", "mon collègue."),
          ("Hugo ?", "Il est", "étudiant."), ("Léa et Sophie ?", "Ce sont", "des amies.")]
    ck = [("Elle parle beaucoup : elle est", ["bavarde", "timide"], "bavarde"), ("Il aide tout le monde : il est", ["généreux", "égoïste"], "généreux"),
          ("Elle arrive toujours à l'heure : elle est", ["ponctuelle", "paresseuse"], "ponctuelle"), ("Il reste toujours sur le canapé : il est", ["sportif", "paresseux"], "paresseux")]
    cks = "".join(f"<li>{s} {ch(o, a)}.</li>" for s, o, a in ck)
    wb = [("gentil", "la gentillesse"), ("timide", "la timidité"), ("patient", "la patience"), ("généreux", "la générosité")]
    w1 = "".join(f"<td style='width:25%'><b>{n}</b></td>" for n, _ in wb)
    w2 = "".join(f"<td>{A(v, 'min-width:34mm')}</td>" for _, v in wb)
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez : c'est, ce sont, il est ou elle est.", "3 min")}
<ol style="line-height:1.8">{gaps(gp)}</ol>
{sub("B", "Choisissez.", "2 min")}
<ol>{cks}</ol>
{sub("C", "Atelier des mots. Quel est le nom ? Choisissez : la patience, la générosité, la gentillesse, la timidité.", "3 min")}
<table class="ck"><tr>{w1}</tr><tr>{w2}</tr></table>""",
    22, """<ol><li>B : demandez le contraire et le féminin de chaque adjectif.</li>
<li>C : puis : <i>Quelle qualité est importante pour vous ?</i></li></ol>""")

    ex = "".join(f"<tr><td style='width:45mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in
                 [("Demander", "Il / Elle est comment ? · Il / Elle est sympa ?"), ("Le physique", "Il est grand. · Elle a les cheveux … · Il porte …"),
                  ("Le caractère", "Elle est très … · C'est quelqu'un de calme."), ("Nuancer", "assez · un peu · pas très …, mais …"), ("L'âge", "Il a … ans. · Elle a environ … ans.")])
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Votre professeur pense à une personne de l'histoire ou vous montre une photo. Posez des questions.", "4 min")}
<table style="margin:0">{ex}</table>
{sub("B", "Décrivez une personne de votre famille : le physique et le caractère.", "5 min")}
<p class="small"><b>Exemple :</b> <i>C'est ma sœur. Elle est assez grande, elle a les cheveux longs. Elle est drôle, mais un peu impatiente.</i></p>
{sub("C", "Jeu : qui est-ce ? Décrivez une personne célèbre. Votre professeur devine. Puis changez.", "3 min")}
<p class="small"><b>Exemple :</b> <i>C'est un homme. Il est brésilien. C'est un chanteur …</i></p>""",
    30, """<ol><li>A : choisissez Nadia, Hugo ou une photo ; l'élève pose au moins cinq questions.</li>
<li>B : relancez : <i>Et son caractère ?</i></li>
<li>C : acceptez oui / non pour aider.</li></ol>""")

    pc = ["Je peux demander comment est une personne.", "Je peux décrire le physique.", "Je peux décrire le caractère et nuancer.", "Je choisis entre c'est et il est."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>Le portrait d'un ami (50 à 75 mots).</b></p>
<ol><li>Qui est-ce ? Depuis quand le / la connaissez-vous ?</li><li>Décrivez son physique.</li><li>Décrivez son caractère : deux qualités et un défaut.</li><li>Dites pourquoi vous aimez cette personne.</li></ol>
{lines(8)}""",
    34, """<p>Modèle possible : <i>C'est mon ami Paulo. Je le connais depuis dix ans. Il est assez grand, il a les cheveux noirs et il porte des lunettes. C'est un garçon très généreux et drôle, mais il est souvent en retard. J'aime être avec lui parce qu'il est toujours de bonne humeur et il m'écoute.</i><br>Prochaine unité : <i>On s'entend bien</i></p>""")

    b.extra("Transcriptions", f"""
{sub("04.1", "Trois dialogues (lent et naturel)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("04.2", "Les adjectifs : masculin, féminin")}
<p>{" · ".join(S32)}</p>
{sub("04.3", "Les phrases")}
<p>{" · ".join(S33)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Passerelle 04 - Elle est comment")
