# Speak! Essentiel A1 - Unité 15 "Félicitations !" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 6, Alter Ego 1 dossier 4): fêtes de famille, cartes; passé composé avec avoir (1); repères du passé et du futur.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 15", audio_json=os.path.join(HERE, "audio_fr-a1-unite-15.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'le gâteau', 'gâteau'), ('B', 'la carte', 'carte'), ('C', 'le mariage', 'mariage'), ('D', "l'anniversaire", 'anniversaire'),
          ('E', 'le diplôme', 'diplôme'), ('F', 'la naissance', 'naissance'), ('G', 'le cadeau', 'cadeau'), ('H', 'les fleurs', 'fleurs')]

SCRIPT = [('Narratrice', 'Dialogue un. Lundi, au bureau.'), ('Thomas', 'Camila, grande nouvelle ! Julien a un bébé !'), ('Camila', "Oh ! Félicitations ! C'est une fille ou un garçon ?"), ('Thomas', "C'est une fille. Elle s'appelle Emma."), ('Narratrice', 'Dialogue deux. Mercredi, au café de Nadia.'), ('Nadia', "Camila, qu'est-ce que tu as fait hier soir ?"), ('Camila', "Hier, j'ai fêté l'anniversaire de Hugo !"), ('Nadia', "Super ! Et qu'est-ce que vous avez préparé ?"), ('Camila', "J'ai préparé un gâteau au chocolat et j'ai acheté un cadeau."), ('Nadia', 'Et Thomas ?'), ('Camila', 'Il a chanté ! Très mal !'), ('Narratrice', "Dialogue trois. Vendredi, dans l'immeuble."), ('Hugo', "Camila, j'ai terminé mon examen !"), ('Camila', 'Bravo, Hugo ! Félicitations !'), ('Hugo', 'Merci ! La semaine prochaine, je vais fêter ça. Tu viens ?'), ('Camila', 'Avec plaisir !')]
S152 = ["l'anniversaire", 'le cadeau', 'la carte', 'le diplôme', 'les fleurs', 'le gâteau', 'le mariage', 'la naissance']
S153 = ['Joyeux anniversaire !', 'Félicitations !', "Qu'est-ce que tu as fait hier ?", "J'ai préparé un gâteau.", 'Il a chanté.', 'Vous avez dansé ?', 'hier … la semaine dernière', 'demain … la semaine prochaine']


def timeline():
    pts = [("la semaine dernière", "j'ai dansé"), ("hier", "j'ai chanté"), ("aujourd'hui", "je danse"), ("demain", "je vais chanter"), ("la semaine prochaine", "je vais danser")]
    c = "".join(f'<td style="width:20%;text-align:center;border-top:2.5px solid {"#b5793a" if i == 2 else "#176074"};padding:1.5mm 1mm" class="small"><b>{a}</b><br>{v}</td>' for i, (a, v) in enumerate(pts))
    return f'<table style="margin:2mm 0;background:#fff"><tr>{c}</tr></table>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 15", "Félicitations !", "Les fêtes et le passé",
                       [("VOUS POUVEZ", "féliciter quelqu'un et dire ce que vous avez fait"),
                        ("LANGUE", "j'ai fêté · tu as chanté · hier · la semaine dernière · la semaine prochaine"),
                        ("PRONONCIATION", "j'ai fêté [e] · je fête × j'ai fêté")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Mon anniversaire, c'est en …", "un mois"), ("Pour un anniversaire, j'achète …", "des fleurs, un cadeau"), ("J'aime les fêtes ?", "oui / non")])
    b.page(f"""{sec(1, "Échauffement : les fêtes", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "15.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 15.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 14 : <i>Présentez une personne de votre famille.</i></li>
<li>B : les mois sont nouveaux : aidez (<i>en mai, en juin</i>).</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de fête avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Un bébé, un anniversaire, un examen</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Le passé composé avec <i>avoir</i> · hier / demain</td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les fêtes · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Le passé, le temps, une carte</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Qu'est-ce que vous avez fait ?</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : dire ce qu'on a fait. Trois nouveautés : <i>avoir + participe en -é</i> (<i>fait</i> est une formule) ; <i>hier, la semaine dernière</i> ; <i>Joyeux anniversaire ! Félicitations !</i> Les autres participes et <i>être</i> viennent plus tard.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Lundi, Thomas annonce la naissance d'Emma, la fille de son frère Julien. Mercredi, Camila raconte à Nadia l'anniversaire de Hugo : un gâteau, un cadeau, et Thomas a chanté. Vendredi, Hugo a terminé son examen et invite Camila.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>En portugais : « eu cantei » (un mot). En français : <b>j'ai chanté</b> (deux mots, toujours). &nbsp;·&nbsp; <i>Je chanté</i> ✗. &nbsp;·&nbsp; <i>J'ai chanté</i> ≠ « tenho cantado » : c'est « cantei ». &nbsp;·&nbsp; Négation (réceptive) : <i>Je n'ai pas chanté</i>.</div>
<div class="box"><h4>AUDIO</h4>Piste 15.1 Trois dialogues (lent et naturel) · Piste 15.2 Les fêtes · Piste 15.3 Les phrases</div>""")

    q = [("Julien a …", "un bébé"), ("C'est …", "une fille"), ("Elle s'appelle …", "Emma")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Hier, j'ai", "fêté", " l'anniversaire de Hugo."), ("J'ai", "préparé", " un gâteau."), ("J'ai", "acheté", " un cadeau."),
          ("Thomas a", "chanté", "."), ("J'ai", "terminé", " mon examen !"), ("La semaine", "prochaine", ", je vais fêter ça.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : grandes nouvelles", "10 min")}
<p>Une semaine de fêtes pour Camila et ses amis.</p>
{audiocard(["15.1 · SLOW", "15.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "15.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "15.1 · NATURAL")}
<div class="bank">acheté · chanté · fêté · préparé · prochaine · terminé</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. Faites remarquer les deux mots : <i>j'ai + fêté</i>.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    fp = [("j'", "ai"), ("tu", "as"), ("il / elle", "a"), ("vous", "avez")]
    tf = "".join(f"<tr><td>{p}</td><td><b>{a}</b> chanté</td></tr>" for p, a in fp)
    pa = [("fêter", "fêté"), ("préparer", "préparé"), ("acheter", "acheté"), ("danser", "dansé"), ("faire", "fait (!)")]
    tp = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td></tr>" for a, v in pa)
    ck = [("J'", ["ai", "suis"], "ai", "dansé."), ("Tu", ["a", "as"], "as", "mangé."), ("Il a", ["chanter", "chanté"], "chanté", "."), ("", ["Hier", "Demain"], "Hier", ", j'ai chanté.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : le passé composé avec avoir", "10 min")}
{sub("A", "Lisez.", "4 min")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>avoir + participe</th></tr>{tf}</table></div>
<div><table style="margin:0"><tr><th>infinitif</th><th>participe</th></tr>{tp}</table></div></div>
{timeline()}
<div class="box"><h4>LA RÈGLE</h4>Pour une action finie : <b>avoir au présent + participe passé</b>. Verbes en <b>-er</b> → <b>-é</b> : chant<b>er</b> → chant<b>é</b>.<br><b>Qu'est-ce que vous avez fait hier ?</b> → J'ai travaillé.</div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Et vous ? Écrivez.", "3 min")}
<p style="line-height:2.2">Hier, j'ai {A("travaillé, mangé…", "min-width:55mm")} .<br>La semaine dernière, j'ai {A("dansé, acheté…", "min-width:55mm")} .</p>""",
    30, """<ol><li>A : lisez avec l'élève. <i>chanter, chanté</i> et <i>chantez</i> se prononcent pareil.</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : acceptez <i>j'ai fait du sport / le ménage</i>.</li></ol>""")

    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Hier, je chanté.</td><td><b>Hier, j'ai chanté.</b></td></tr>
<tr><td>Tu a dansé.</td><td><b>Tu as dansé.</b></td></tr>
<tr><td>J'ai préparer un gâteau.</td><td><b>J'ai préparé un gâteau.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["15.2", "15.3"])}
{sub("A", "Écoutez et répétez. Les fêtes.", "2 min", "15.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S152)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "15.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S153)}</div>
<div class="box"><h4>LES SONS</h4><i>je fête</i> [ʒəfɛt] ≠ <i>j'ai fêté</i> [ʒefete] : <i>je</i> = présent, <i>j'ai</i> = passé. &nbsp;·&nbsp; Liaison : <i>vous_avez</i> [vuzave].</div>""",
    36, """<ol><li>Erreurs : la première est la plus fréquente. Répétez : <i><b>j'ai</b> chanté</i>.</li>
<li>4A : piste 15.2. 4B : piste 15.3. Dites <i>je danse / j'ai dansé</i> au hasard : l'élève dit « présent » ou « passé ».</li></ol>""")

    pr = [("Je chante.", "j'ai chanté."), ("Tu danses.", "tu as dansé."), ("Elle prépare un gâteau.", "elle a préparé un gâteau."), ("Vous achetez des fleurs.", "vous avez acheté des fleurs.")]
    pl = [f'<li value="{i+1}">{a} → Hier, {A(x, "min-width:62mm")}</li>' for i, (a, x) in enumerate(pr)]
    mt = [("Mon anniversaire est aujourd'hui !", "c", "Félicitations pour le bébé !"), ("Nous avons un bébé !", "a", "Bravo pour le diplôme !"),
          ("J'ai terminé mes études !", "b", "Joyeux anniversaire !")]
    mt = [("C'est mon anniversaire !", "c", "Félicitations pour le bébé !"), ("Nous avons un bébé !", "a", "Bravo pour le diplôme !"),
          ("J'ai mon diplôme !", "b", "Joyeux anniversaire !")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Hier ! Écrivez au passé composé.", "3 min")}
<ol>{"".join(pl)}</ol>
{sub("B", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("C", "Écrivez une carte à Julien.", "3 min")}
<div class="box sand"><p style="line-height:2.2">Cher Julien,<br>{A("Félicitations pour la naissance d'Emma !", "min-width:130mm")}<br>{A("Bisous / À bientôt,", "min-width:60mm")}</p></div>""",
    24, """<ol><li>A : <i>avoir</i> change avec la personne ; le participe ne change pas.</li>
<li>C : <i>Cher</i> (un homme), <i>Chère</i> (une femme).</li></ol>""")

    mine = ["hier matin", "hier soir", "samedi dernier", "la semaine dernière"]
    mt2 = "".join(f'<tr><td style="width:34%"><b>{d}</b></td><td><div class="wline"></div></td></tr>' for d in mine)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Qu'est-ce que vous avez fait ? Écrivez. Puis racontez à l'enseignant.", "8 min")}
<div class="bank">travaillé · mangé · dansé · chanté · regardé un film · acheté · préparé · fait du sport</div>
<table class="ck">{mt2}</table>
<div class="msg"><b>A :</b> Qu'est-ce que vous avez fait hier soir ?<br><b>B :</b> J'ai préparé le dîner et j'ai regardé un film. Et vous ?<br><b>A :</b> Moi, j'ai travaillé !</div>
{sub("B", "Jouez. L'enseignant donne une nouvelle : répondez.", "4 min")}
<div class="bank">Félicitations ! · Bravo ! · Joyeux anniversaire ! · C'est super ! · Avec plaisir !</div>""",
    28, """<ol><li>A : posez les questions avec <i>Vous avez … ?</i> (<i>Vous avez travaillé ? Vous avez dansé ?</i>), puis l'élève pose les mêmes.</li>
<li>B : <i>C'est mon anniversaire ! J'ai un nouveau travail ! Nous avons un bébé ! Vous venez à la fête ?</i></li></ol>""")

    pc = [("Unité 13", "Je peux dire à quelle fréquence je fais une activité."), ("Unité 14", "Je peux présenter ma famille."),
          ("Unité 15", "Je peux féliciter quelqu'un."), ("Unité 15", "Je peux dire ce que j'ai fait (j'ai …é).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Je", "ai", "travaillé."), ("Tu", "as", "chanté."), ("Il", "a", "dansé."), ("Vous", "avez", "mangé.")]
    hl = [f'<li value="{i+1}">{"J" + chr(39) if a == "Je" else a} {A(x, "min-width:14mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez avec avoir.</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Complétez : hier ou demain ?</b><br>{A("Hier", "min-width:25mm")} , j'ai mangé un gâteau. {A("Demain", "min-width:25mm")} , je vais danser.</p>
<p style="margin-top:2mm"><b>3. Racontez votre week-end en quatre phrases au passé composé.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit son week-end (devoir 3). Dans l'unité 16 : <i>Chez moi</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("15.1", "Grandes nouvelles (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("15.2", "Les fêtes")}
<p>{" · ".join(S152)}</p>
{sub("15.3", "Les phrases")}
<p>{" · ".join(S153)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 15 - Félicitations")
