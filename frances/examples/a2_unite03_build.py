# Speak! Passerelle A2 - Unité 03 "On se connaît ?" (tout en français)
# pronoms toniques; qui.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
import speak_engine as _se
import grammar_ref_fr
_se.SERIES = "Passerelle"
setup(band="A2 · UNITÉ 03", audio_json=os.path.join(HERE, "audio_fr-a2-unite-03.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled.
PHOTOS = [('A', 'le gâteau', 'gâteau'), ('B', 'les bougies', 'bougies'), ('C', 'les verres', 'verres'), ('D', "l'appareil photo", 'appareil photo'),
          ('E', 'les invités', 'invités'), ('F', 'le cadeau', 'cadeau'), ('G', 'les ballons', 'ballons'), ('H', 'la danse', 'danse')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a2-unite-03"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["03.1 Dialogue"].split("\n")]
S32 = [l.split(": ", 1)[1] for l in RD["03.2 Les pronoms"].split("\n")]
S33 = [l.split(": ", 1)[1] for l in RD["03.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def lines(n):
        return '<div class="wline"></div>' * n
    def gaps(rows, w="22mm"):
        return "".join(f'<li value="{i+1}">{a} {A(x, "min-width:" + w)} {c}</li>' for i, (a, x, c) in enumerate(rows))

    cover = cover_html(T, "NIVEAU A2 · UNITÉ 03", "On se connaît ?", "Faire connaissance dans une fête",
                       [("VOUS POUVEZ", "vous présenter et présenter des personnes"),
                        ("LANGUE", "moi, toi, lui, eux · qui"),
                        ("PRONONCIATION", "[wa] : moi, toi · [ø] : eux")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Dans une fête, j'aime …", "danser"), ("Je viens avec …", "un ami"), ("J'apporte …", "un gâteau")])
    b.page(f"""{sec(1, "Échauffement : la fête", "8 min")}
{sub("A", "Écrivez le mot sous chaque photo.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Complétez.", "4 min")}
<table class="ck"><tr>{me}</tr></table>""",
    26, """<ol><li>A : l'élève écrit, puis lit les mots.</li>
<li>B : demandez : <i>Vous aimez les fêtes ? Pourquoi ?</i></li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de la fête</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Trois moments d'une fête</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Pronoms toniques et <i>qui</i></td><td>3</td></tr>
<tr><td>+ Référence grammaticale</td><td>(à consulter)</td><td>Formes et usages</td><td>4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les pronoms · les phrases</td><td>5</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Pronoms, qui, atelier des mots</td><td>6</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>À la fête</td><td>7</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>8</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les transcriptions sont à la dernière page.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Le café de Nadia a sept ans : elle organise une fête. Camila fait la connaissance de Karim, le cousin de Nadia, photographe. Léa et Hugo sont là, et Sophie aussi.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« comigo » → <b>avec moi</b>. &nbsp;·&nbsp; « eu também » → <b>moi aussi</b> ; « eu também não » → <b>moi non plus</b>. &nbsp;·&nbsp; « que dança » → <b>qui danse</b> (sujet), pas <i>que</i>.</div>
<div class="box"><h4>AUDIO</h4>Piste 03.1 Trois dialogues (lent et naturel) · Piste 03.2 Les pronoms · Piste 03.3 Les phrases</div>""")

    who = [("Il fait des photos.", "Karim"), ("Elle joue au tennis avec Camila.", "Sophie"), ("Elle demande qui est le garçon.", "Léa"),
           ("Il adore la fête.", "Hugo"), ("Elle apporte le gâteau.", "Nadia")]
    wl = "".join(f"<li>{a} {A(x, 'min-width:30mm')}</li>" for a, x in who)
    tf = [("Camila connaît déjà Karim.", "F : ils se rencontrent."), ("Karim est le frère de Nadia.", "F : le cousin."), ("Camila prépare une affiche pour le musée.", "V"),
          ("Les personnes qui mangent sont des voisins.", "V"), ("Camila veut rentrer.", "F : elle non plus ne veut pas."), ("Le café a sept ans.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Écoute : une fête au café", "10 min")}
<p>Le café de Nadia a un anniversaire.</p>
{audiocard(["03.1 · SLOW", "03.1 · NATURAL"])}
{sub("A", "Écoutez. Qui est-ce ? Karim, Léa, Sophie, Hugo ou Nadia ?", "3 min", "03.1 · NATURAL")}
<ol style="line-height:1.7">{wl}</ol>
{sub("B", "Écoutez encore. Vrai (V) ou faux (F) ? Corrigez les phrases fausses.", "5 min", "03.1 · SLOW")}
<ol>{tfl}</ol>
{sub("C", "Trouvez dans les dialogues : deux façons de dire que vous êtes d'accord.", "2 min")}
<p>{A("Moi aussi ! · Moi non plus.", "min-width:100mm")}</p>""",
    18, """<ol><li>A : écoutez une fois sans s'arrêter.</li>
<li>B : version lente ; arrêtez après chaque dialogue.</li></ol>""")

    ob = [("Ah ! C'est", "toi", "qui fais des photos ?"), ("Oui, c'est", "moi", "."), ("", "Lui", "? C'est Karim."), ("Je joue au tennis avec", "elle", "."), ("", "Eux", "? Ce sont des voisins."), ("Venez près de", "moi", ".")]
    pr = [("je", "moi"), ("tu", "toi"), ("il", "lui"), ("elle", "elle"), ("nous", "nous"), ("vous", "vous"), ("ils", "eux"), ("elles", "elles")]
    r1 = "".join(f"<td><b>{v}</b></td>" for v, _ in pr)
    r2 = "".join(f"<td>{A(x, 'min-width:11mm')}</td>" for _, x in pr)
    jn = [("J'ai un ami. Il fait des photos.", "J'ai un ami qui fait des photos."), ("Regarde la femme. Elle danse.", "Regarde la femme qui danse."), ("C'est un café. Il a sept ans.", "C'est un café qui a sept ans.")]
    jl = "".join(f"<li><i>{a}</i><div class='wline'>{R(x)}</div></li>" for a, x in jn)
    b.page(f"""{sec(3, "Grammaire : les pronoms toniques et qui", "10 min")}
{sub("A", "Observez dans l'écoute. Complétez.", "3 min")}
<ol>{gaps(ob)}</ol>
{sub("B", "Complétez le tableau (page 4).", "2 min")}
<table class="ck"><tr>{r1}</tr><tr>{r2}</tr></table>
{sub("C", "Une seule phrase avec qui.", "5 min")}
<p class="small"><b>Exemple :</b> <i>J'ai une voisine. Elle chante. → J'ai une voisine qui chante.</i></p>
<ol>{jl}</ol>""",
    18, """<ol><li>A : demandez : <i>Après quels mots trouve-t-on ces pronoms ?</i></li>
<li>C : le deuxième sujet (<i>il, elle</i>) disparaît.</li></ol>""")

    grammar_ref_fr.pronoms_toniques_qui(b)

    b.page(f"""<div class="box sand" style="margin-top:0"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th><th>Pourquoi ?</th></tr>
<tr><td>Tu viens avec je ?</td><td><b>Tu viens avec moi ?</b></td><td>après <i>avec</i> : tonique</td></tr>
<tr><td>Je aussi.</td><td><b>Moi aussi.</b></td><td>réponse sans verbe</td></tr>
<tr><td>La femme qui elle danse.</td><td><b>La femme qui danse.</b></td><td><i>qui</i> est déjà le sujet</td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["03.2", "03.3"])}
{sub("A", "Écoutez et répétez. Les pronoms.", "2 min", "03.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S32)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "03.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S33)}</div>
<div class="box"><h4>LES SONS</h4><i>moi, toi</i> : [mwa], [twa]. &nbsp;·&nbsp; <i>eux</i> [ø] : bouche ronde ; le <i>x</i> ne se prononce pas. &nbsp;·&nbsp; <i>qui</i> [ki] : le <i>u</i> ne se prononce pas.</div>""",
    26, """<ol><li>Erreurs : l'élève cache la colonne « Dites » et corrige.</li>
<li>4A : piste 03.2. 4B : piste 03.3.</li></ol>""")

    gp = [("Karim est là ? C'est pour", "lui", "."), ("Léa et Sophie arrivent. Je danse avec", "elles", "."), ("Hugo et Karim parlent. Je suis à côté d'", "eux", "."),
          ("Tu es ici ! Ce cadeau est pour", "toi", "."), ("Nous avons une maison : venez chez", "nous", ".")]
    ck = [("– J'aime danser. – Moi", ["aussi", "non plus"], "aussi", "."), ("– Je ne fume pas. – Moi", ["aussi", "non plus"], "non plus", "."), ("– Je n'ai pas faim. – Moi", ["aussi", "non plus"], "non plus", ".")]
    cks = "".join(f"<li>{s} {ch(o, a)}{e}</li>" for s, o, a, e in ck)
    wb = [("la photo", "photographe"), ("la danse", "danseur / danseuse"), ("la musique", "musicien / musicienne"), ("la cuisine", "cuisinier / cuisinière")]
    w1 = "".join(f"<td style='width:25%'><b>{n}</b></td>" for n, _ in wb)
    w2 = "".join(f"<td>{A(v, 'min-width:34mm')}</td>" for _, v in wb)
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez avec un pronom tonique.", "3 min")}
<ol style="line-height:1.8">{gaps(gp)}</ol>
{sub("B", "Choisissez.", "2 min")}
<ol>{cks}</ol>
{sub("C", "Atelier des mots. Qui fait ça ? Trouvez le métier.", "3 min")}
<table class="ck"><tr>{w1}</tr><tr>{w2}</tr></table>""",
    22, """<ol><li>B : puis dites des phrases ; l'élève réagit avec <i>moi aussi / moi non plus</i>.</li>
<li>C : phrase modèle : <i>Karim est un photographe qui fait de belles photos.</i></li></ol>""")

    ex = "".join(f"<tr><td style='width:45mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in
                 [("Aborder", "Excusez-moi, on se connaît ? · Salut ! Tu es un ami de qui ?"), ("Se présenter", "Moi, c'est … · Je suis le cousin / la voisine de …"),
                  ("Continuer", "Et toi ? · Tu fais quoi ? · Tu habites où ?"), ("Présenter", "Lui, c'est … · Elle, c'est … qui …"), ("Partir", "Enchanté(e) ! · À bientôt !")])
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Vous êtes à la fête. Parlez avec un invité que vous ne connaissez pas.", "5 min")}
<table style="margin:0">{ex}</table>
{sub("B", "Présentez trois personnes de votre vie avec « Lui / Elle / Eux, c'est … qui … ».", "4 min")}
<p class="small"><b>Exemple :</b> <i>Elle, c'est Marta, une amie qui habite à Recife.</i></p>
{sub("C", "Jeu : devinez. « C'est une personne qui … » ou « C'est une chose qui … ». Trouvez le mot.", "3 min")}
<p class="small"><b>Exemple :</b> <i>C'est une personne qui fait des photos.</i> → un photographe.</p>""",
    30, """<ol><li>A : jouez Karim ou Sophie ; puis changez de rôle.</li>
<li>B : demandez des détails : <i>Et lui, il fait quoi ?</i></li>
<li>C : chacun propose trois devinettes.</li></ol>""")

    pc = ["Je peux aborder une personne.", "Je peux me présenter et présenter quelqu'un.", "Je connais les pronoms : moi, toi, lui, eux.", "Je peux relier deux phrases avec qui."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>Une photo de fête (50 à 75 mots).</b> Choisissez une photo et décrivez-la.</p>
<ol><li>Où est-ce ? Quand ?</li><li>Qui est sur la photo ? Utilisez <i>lui, elle, eux</i>.</li><li>Écrivez trois phrases avec <i>qui</i>.</li><li>Dites ce que vous aimez dans cette photo.</li></ol>
{lines(8)}""",
    34, """<p>Modèle possible : <i>C'est la fête de mon frère, en juin. Au centre, c'est lui : il a un gâteau qui est très grand. À droite, c'est ma mère, qui chante. Les deux personnes qui dansent, ce sont mes voisins. Moi, je suis à côté d'eux. J'aime cette photo parce que tout le monde est content.</i><br>Prochaine unité : <i>Elle est comment ?</i></p>""")

    b.extra("Transcriptions", f"""
{sub("03.1", "Trois dialogues (lent et naturel)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("03.2", "Les pronoms")}
<p>{" · ".join(S32)}</p>
{sub("03.3", "Les phrases")}
<p>{" · ".join(S33)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Passerelle 03 - On se connaît")
