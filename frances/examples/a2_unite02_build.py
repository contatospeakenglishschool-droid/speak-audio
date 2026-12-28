# Speak! Passerelle A2 - Unité 02 "Ça fait longtemps !" (tout en français)
# depuis, il y a, pendant, ça fait ... que.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
import speak_engine as _se
import grammar_ref_fr
_se.SERIES = "Passerelle"
setup(band="A2 · UNITÉ 02", audio_json=os.path.join(HERE, "audio_fr-a2-unite-02.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled.
PHOTOS = [('A', 'le musée', 'musée'), ('B', 'le bébé', 'bébé'), ('C', 'le sablier', 'sablier'), ('D', "l'affiche", 'affiche'),
          ('E', 'la raquette', 'raquette'), ('F', 'le calendrier', 'calendrier'), ('G', "l'avion", 'avion'), ('H', 'la montre', 'montre')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a2-unite-02"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["02.1 Dialogue"].split("\n")]
S22 = [l.split(": ", 1)[1] for l in RD["02.2 Les mots"].split("\n")]
S23 = [l.split(": ", 1)[1] for l in RD["02.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def lines(n):
        return '<div class="wline"></div>' * n
    def gaps(rows, w="26mm"):
        return "".join(f'<li value="{i+1}">{a} {A(x, "min-width:" + w)} {c}</li>' for i, (a, x, c) in enumerate(rows))

    cover = cover_html(T, "NIVEAU A2 · UNITÉ 02", "Ça fait longtemps !", "Revoir une amie et dire depuis combien de temps",
                       [("VOUS POUVEZ", "parler de durées et de dates"),
                        ("LANGUE", "depuis · il y a · pendant · ça fait … que"),
                        ("PRONONCIATION", "[ɑ̃] : pendant · [ɔ̃] : longtemps")])
    b.page(f"""{sec(1, "Échauffement : le temps", "8 min")}
{sub("A", "Écrivez le mot sous chaque photo.", "4 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Complétez.", "4 min")}
<p>J'habite ici depuis {A("cinq ans", "min-width:120mm")}</p><p>J'apprends le français depuis {A("un an", "min-width:100mm")}</p><p>Mon travail : depuis {A("2022", "min-width:126mm")}</p>""",
    22, """<ol><li>A : puis demandez : <i>Quels mots parlent du temps ?</i> (le sablier, le calendrier, la montre).</li>
<li>B : aidez avec les nombres et les années.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots avec photos, depuis</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Trois conversations</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Les expressions de temps</td><td>3</td></tr>
<tr><td>+ Référence grammaticale</td><td>(à consulter)</td><td>Ligne du temps et questions</td><td>4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les mots · les phrases</td><td>5</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Expressions et atelier des mots</td><td>6</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>La ligne de ma vie</td><td>7</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>8</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les transcriptions sont à la dernière page.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Au musée, Camila retrouve Sophie, sa partenaire de tennis, rentrée du Canada. Au bureau, elle avance sur l'affiche. Julien téléphone : la petite Emma marche.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« moro aqui há um ano » → <b>J'habite ici depuis un an.</b> &nbsp;·&nbsp; « faz um ano que » → <b>ça fait un an que</b> (pas <i>il fait</i>). &nbsp;·&nbsp; « há três semanas » (passé) → <b>il y a trois semaines</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 02.1 Trois dialogues (lent et naturel) · Piste 02.2 Les mots · Piste 02.3 Les phrases</div>""")

    mt = [("1. Sophie", "c"), ("2. Camila, au bureau", "a"), ("3. Julien", "b")]
    opts = ["a) travaille sur une affiche.", "b) travaille à la SNCF.", "c) est rentrée du Canada."]
    mr = "".join(f'<tr><td>{l} &nbsp;{A(k, "min-width:9mm")}</td><td>{opts[i]}</td></tr>' for i, (l, k) in enumerate(mt))
    qa = [("Camila et Sophie ont joué au tennis …", "il y a un an."), ("Camila travaille pour le musée …", "depuis deux semaines."), ("Sophie a été au Canada …", "pendant six mois."),
          ("Sophie est rentrée …", "il y a trois semaines."), ("Hier, Camila a dessiné …", "pendant cinq heures."), ("Emma marche …", "depuis un mois."),
          ("Julien travaille à la SNCF …", "depuis dix ans."), ("Camila habite à Lyon …", "depuis presque deux ans.")]
    ql = "".join(f"<li>{a} {A(x, 'min-width:55mm')}</li>" for a, x in qa)
    b.page(f"""{sec(2, "Écoute : ça fait longtemps !", "10 min")}
<p>Camila parle avec trois personnes.</p>
{audiocard(["02.1 · SLOW", "02.1 · NATURAL"])}
{sub("A", "Écoutez. Reliez.", "2 min", "02.1 · NATURAL")}
<table style="margin:0">{mr}</table>
{sub("B", "Écoutez encore. Complétez les phrases.", "6 min", "02.1 · SLOW")}
<ol style="line-height:1.75">{ql}</ol>
{sub("C", "Quand on revoit une personne, on dit :", "2 min")}
<p>{A("Ça fait longtemps ! · Ça fait un moment !", "min-width:110mm")}</p>""",
    18, """<ol><li>A : écoutez une fois sans s'arrêter.</li>
<li>B : <i>depuis un mois</i> = <i>ça fait un mois qu'elle marche</i> : acceptez les deux.</li></ol>""")

    ob = [("Je travaille pour le musée", "depuis", "deux semaines."), ("J'ai été au Canada", "pendant", "six mois."), ("Je suis rentrée", "il y a", "trois semaines."), ("", "Ça fait", "trois jours que je travaille avec le bleu.")]
    cl = [("Ça continue maintenant", "depuis · ça fait … que"), ("Un moment dans le passé", "il y a"), ("Une durée avec début et fin", "pendant")]
    ct_ = "".join(f"<tr><td style='width:70mm'>{a}</td><td>{A(x, 'min-width:65mm')}</td></tr>" for a, x in cl)
    ck = [("J'étudie le français", ["depuis", "il y a"], "depuis", "un an."), ("Elle a téléphoné", ["depuis", "il y a"], "il y a", "une heure."), ("Nous avons dormi", ["pendant", "depuis"], "pendant", "dix heures."),
          ("Ça fait deux mois", ["que", "de"], "que", "je fais du sport."), ("Il", ["habite", "a habité"], "habite", "ici depuis 2020.")]
    cks = "".join(f"<li>{s} {ch(o, a)} {e}</li>" for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : depuis, il y a, pendant", "10 min")}
{sub("A", "Observez dans l'écoute. Complétez.", "3 min")}
<ol>{gaps(ob)}</ol>
{sub("B", "Classez les expressions (page 4).", "3 min")}
<table style="margin:0">{ct_}</table>
{sub("C", "Choisissez.", "3 min")}
<ol>{cks}</ol>
{sub("D", "Trouvez la question.", "1 min")}
<p>{A("Depuis combien de temps", "min-width:55mm")} tu habites à Lyon ? – Depuis deux ans.</p>""",
    18, """<ol><li>B : faites une ligne du temps au tableau.</li>
<li>C5 : avec <i>depuis</i>, le verbe est au présent.</li></ol>""")

    grammar_ref_fr.expressions_de_temps(b)

    b.page(f"""<div class="box sand" style="margin-top:0"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th><th>Pourquoi ?</th></tr>
<tr><td>J'ai habité à Lyon depuis un an.</td><td><b>J'habite à Lyon depuis un an.</b></td><td>ça continue : présent</td></tr>
<tr><td>Je suis arrivé depuis un mois.</td><td><b>Je suis arrivé il y a un mois.</b></td><td>moment passé</td></tr>
<tr><td>Ça fait un an j'étudie ici.</td><td><b>Ça fait un an que j'étudie ici.</b></td><td>n'oubliez pas <i>que</i></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["02.2", "02.3"])}
{sub("A", "Écoutez et répétez. Les mots.", "2 min", "02.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S22)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "02.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S23)}</div>
<div class="box"><h4>LES SONS</h4><i>pendant, temps, an</i> : [ɑ̃] (bouche ouverte). &nbsp;·&nbsp; <i>longtemps</i> [lɔ̃tɑ̃] : d'abord [ɔ̃] (bouche ronde), puis [ɑ̃]. &nbsp;·&nbsp; <i>depuis</i> [dəpɥi] : le <i>s</i> ne se prononce pas.</div>""",
    26, """<ol><li>Erreurs : l'élève cache la colonne « Dites » et corrige.</li>
<li>4A : piste 02.2. 4B : piste 02.3.</li></ol>""")

    gp = [("Je connais Thomas", "depuis", "deux ans."), ("J'ai fini mon travail", "il y a", "dix minutes."), ("Ils ont voyagé", "pendant", "trois semaines."),
          ("Nadia a ce café", "depuis", "2019."), ("Hugo a commencé le sport", "il y a", "une semaine.")]
    tr = [("J'attends depuis une heure.", "Ça fait une heure que j'attends."), ("Elle travaille ici depuis un an.", "Ça fait un an qu'elle travaille ici.")]
    tl = "".join(f"<li><i>{a}</i><div class='wline'>{R(x)}</div></li>" for a, x in tr)
    wb = [("un jour", "une journée"), ("un an", "une année"), ("un soir", "une soirée"), ("un matin", "une matinée")]
    w1 = "".join(f"<td><b>{n}</b></td>" for n, _ in wb)
    w2 = "".join(f"<td>{A(v, 'min-width:28mm')}</td>" for _, v in wb)
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez : depuis, il y a, pendant.", "3 min")}
<ol style="line-height:1.8">{gaps(gp)}</ol>
{sub("B", "Dites la même chose avec « ça fait … que ».", "3 min")}
<p class="small"><b>Exemple :</b> <i>J'habite ici depuis un mois. → Ça fait un mois que j'habite ici.</i></p>
<ol>{tl}</ol>
{sub("C", "Atelier des mots. Trouvez le mot qui insiste sur la durée.", "2 min")}
<table class="ck"><tr>{w1}</tr><tr>{w2}</tr></table>""",
    22, """<ol><li>B : attention à l'élision : <i>qu'elle</i>.</li>
<li>C : <i>J'ai passé une bonne soirée. Quelle belle journée !</i></li></ol>""")

    qs = ["Depuis combien de temps tu habites dans ta ville ?", "Depuis quand tu travailles ?", "Pendant combien de temps tu as étudié ?", "Quand est-ce que tu as voyagé ?", "Ça fait longtemps que tu as un passe-temps ?"]
    qr = "".join(f"<tr><td style='width:105mm'><b>{q}</b></td><td></td></tr>" for q in qs)
    frise = "".join(f"<td style='width:25%;border-top:1.2mm solid {TEAL}'>{x}</td>" for x in ["année : ……", "année : ……", "année : ……", "maintenant"])
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Posez les questions à votre enseignant. Notez les réponses.", "4 min")}
<table style="margin:0">{qr}</table>
{sub("B", "La ligne de ma vie. Écrivez quatre moments importants, puis racontez avec depuis, il y a et pendant.", "5 min")}
<table class="ck"><tr>{frise}</tr><tr><td style="height:16mm"></td><td></td><td></td><td></td></tr></table>
{sub("C", "Vous revoyez un ami dans la rue après deux ans. Jouez la scène.", "3 min")}
<div class="bank">Ça fait longtemps ! · Qu'est-ce que tu fais ici ? · Tu travailles toujours … ? · Et la famille ? · Ça fait plaisir de te voir ! · À bientôt !</div>""",
    26, """<ol><li>A : répondez comme un personnage (Sophie, Julien).</li>
<li>B : posez des questions : <i>Il y a combien de temps ? Pendant combien de temps ?</i></li>
<li>C : commencez la scène, puis changez de rôle.</li></ol>""")

    pc = ["Je peux saluer une personne après longtemps.", "Je peux dire depuis combien de temps.", "Je peux dire quand une chose est arrivée.", "Je distingue depuis, il y a et pendant."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>Un e-mail à Sophie (50 à 75 mots) : « Des nouvelles »</b></p>
<ol><li>Saluez : <i>Ça fait longtemps !</i></li><li>Dites depuis quand vous habitez dans votre ville et depuis quand vous travaillez.</li>
<li>Racontez une chose : il y a … / pendant …</li><li>Proposez un rendez-vous et terminez.</li></ol>
{lines(8)}""",
    34, """<p>Modèle possible : <i>Salut Sophie ! Ça fait longtemps ! Moi, ça va bien. J'habite à Recife depuis dix ans et je travaille dans une banque depuis 2022. Il y a un mois, j'ai commencé la natation. Pendant les vacances, j'ai voyagé. On prend un café samedi ? Bises !</i><br>Prochaine unité : <i>On se connaît ?</i></p>""")

    b.extra("Transcriptions", f"""
{sub("02.1", "Trois dialogues (lent et naturel)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n} :</b> {t.replace('S N C F', 'SNCF')}" for n, t in SCRIPT)}</p>
{sub("02.2", "Les mots")}
<p>{" · ".join(S22)}</p>
{sub("02.3", "Les phrases")}
<p>{" · ".join(S23)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Passerelle 02 - Ça fait longtemps")
