# Speak! Essentiel A1 - Unité 22 "Chez le médecin" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 7): santé, conseils; il faut, tu dois, tu peux; pronoms COI lui / leur.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 22", audio_json=os.path.join(HERE, "audio_fr-a1-unite-22.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'le sirop', 'sirop'), ('B', 'les médicaments', 'médicaments'), ('C', 'le thermomètre', 'thermomètre'), ('D', "l'hôpital", 'hôpital'),
          ('E', 'le mouchoir', 'mouchoir'), ('F', 'la tisane', 'tisane'), ('G', 'le médecin', 'médecin'), ('H', 'la pharmacie', 'pharmacie')]

SCRIPT = [('Narratrice', "Dialogue un. Chez le médecin."), ('Médecin', "Bonjour, madame. Qu'est-ce qui ne va pas ?"), ('Camila', "J'ai mal à la tête et je tousse."), ('Médecin', "Vous avez de la fièvre. Vous devez rester au lit."), ('Camila', "Je peux travailler à la maison ?"), ('Médecin', "Non. Il faut vous reposer."), ('Narratrice', "Dialogue deux. Chez Camila."), ('Nadia', "Camila, voilà une soupe. Tu dois boire beaucoup d'eau."), ('Camila', "Merci, Nadia. Tu es gentille !"), ('Nadia', "Tu peux dormir un peu."), ('Narratrice', "Dialogue trois. Au téléphone."), ('Thomas', "Tu vas mieux ?"), ('Camila', "Un peu, merci."), ('Thomas', "Et tes parents ? Tu leur téléphones ?"), ('Camila', "Oui, je leur téléphone ce soir."), ('Thomas', "Et Madame Lefèvre ?"), ('Camila', "Je lui envoie un message.")]
S222 = ["l'hôpital", 'le médecin', 'les médicaments', 'le mouchoir', 'la pharmacie', 'le sirop', 'le thermomètre', 'la tisane']
S223 = ["J'ai de la fièvre.", 'Je tousse.', 'Vous devez rester au lit.', 'Tu dois boire de l\'eau.', 'Je peux travailler ?', 'Il faut vous reposer.', 'Je lui téléphone.', 'Je leur envoie un message.']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 22", "Chez le médecin", "La santé et les conseils",
                       [("VOUS POUVEZ", "parler de votre santé et donner un conseil"),
                        ("LANGUE", "tu dois · vous pouvez · il faut · je lui / je leur téléphone"),
                        ("PRONONCIATION", "je peux × je dois · lui × leur")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Quand je suis malade, je …", "dors, bois de l'eau"), ("Mon médecin, c'est …", "le docteur …"), ("La pharmacie est …", "à côté de chez moi")])
    b.page(f"""{sec(1, "Échauffement : la santé", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "22.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 22.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 21 : <i>Où avez-vous mal ?</i></li>
<li>B : acceptez des réponses très courtes.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de santé avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Camila est malade</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>devoir, pouvoir</i> · <i>lui, leur</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>La santé · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Les conseils et les pronoms</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Chez le médecin</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : demander et donner un conseil. Trois nouveautés : <i>devoir</i> et <i>pouvoir</i> (je, tu, vous) ; <i>il faut</i> (revu) ; <i>lui, leur</i>.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Camila a de la fièvre et va chez le médecin. Nadia lui apporte une soupe. Thomas téléphone : ce soir, Camila appelle ses parents et envoie un message à Madame Lefèvre.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>Je peux</i> = « posso » ; <i>je dois</i> = « devo ». &nbsp;·&nbsp; « ligar <b>para</b> ele » → <b>je lui téléphone</b> (jamais <i>je téléphone pour lui</i>). &nbsp;·&nbsp; <i>lui</i> = à un homme <b>ou</b> à une femme. &nbsp;·&nbsp; <i>Le médecin</i> : aussi pour une femme.</div>
<div class="box"><h4>AUDIO</h4>Piste 22.1 Trois dialogues (lent et naturel) · Piste 22.2 La santé · Piste 22.3 Les phrases</div>""")

    q = [("Camila a mal à la tête et elle …", "tousse"), ("Elle a de la …", "fièvre"), ("Elle doit rester …", "au lit")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Tu dois boire beaucoup d'", "eau", "."), ("Tu peux", "dormir", " un peu."), ("Tu vas", "mieux", " ?"),
          ("Et tes parents ? Tu", "leur", " téléphones ?"), ("Je leur téléphone ce", "soir", "."), ("Je", "lui", " envoie un message.")]
    gl = [f'<li value="{i+1}">{a}{"" if a.endswith(chr(39)) else " "}{A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : Camila est malade", "10 min")}
<p>Camila ne va pas bien.</p>
{audiocard(["22.1 · SLOW", "22.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "22.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "22.1 · NATURAL")}
<div class="bank">dormir · eau · leur · lui · mieux · soir</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    vt = "".join(f"<tr><td>{p}</td><td><b>{a}</b></td><td><b>{c}</b></td></tr>" for p, a, c in [("je", "dois", "peux"), ("tu", "dois", "peux"), ("il / elle", "doit", "peut"), ("vous", "devez", "pouvez")])
    lt = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td></tr>" for a, v in [("Je téléphone <u>à Thomas</u>.", "Je <u>lui</u> téléphone."), ("Je téléphone <u>à Nadia</u>.", "Je <u>lui</u> téléphone."), ("Je téléphone <u>à mes parents</u>.", "Je <u>leur</u> téléphone.")])
    ck = [("Vous", ["devez", "dois"], "devez", "dormir."), ("Tu peux", ["venir", "viens"], "venir", "?"), ("Ma mère ? Je", ["lui", "leur"], "lui", "écris."), ("Mes amis ? Je", ["lui", "leur"], "leur", "écris.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : conseils et pronoms", "10 min")}
{sub("A", "Lisez : devoir, pouvoir.", "3 min")}
<table style="margin:0"><tr><th></th><th>devoir</th><th>pouvoir</th></tr>{vt}</table>
{sub("B", "Lisez : lui, leur.", "3 min")}
<table style="margin:0">{lt}</table>
<div class="box"><h4>LA RÈGLE</h4><b>devoir / pouvoir / il faut + infinitif</b>.<br><b>lui</b> (à une personne), <b>leur</b> (à plusieurs) : <b>avant le verbe</b>, avec <i>téléphoner à, écrire à, envoyer à</i>.</div>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">Ce soir, je dois {A("travailler, faire les courses…", "min-width:75mm")} .</p>""",
    18, """<ol><li>A : <i>dois, doit</i> et <i>peux, peut</i> : même son.</li>
<li>B : <i>le / la</i> (unité 17) = sans <i>à</i> ; <i>lui / leur</i> = avec <i>à</i>.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Vous devez de dormir.</td><td><b>Vous devez dormir.</b></td></tr>
<tr><td>Je téléphone lui.</td><td><b>Je lui téléphone.</b></td></tr>
<tr><td>Mes parents ? Je les téléphone.</td><td><b>Je leur téléphone.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["22.2", "22.3"])}
{sub("A", "Écoutez et répétez. La santé.", "2 min", "22.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S222)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "22.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S223)}</div>
<div class="box"><h4>LES SONS</h4><i>je peux</i> [pø] · <i>je dois</i> [dwa]. &nbsp;·&nbsp; <i>lui</i> [lɥi] · <i>leur</i> [lœʁ]. &nbsp;·&nbsp; <i>je tousse</i> [tus].</div>""",
    36, """<ol><li>Erreurs : la troisième est très fréquente. Répétez : <i>je <b>leur</b> téléphone</i>.</li>
<li>4A : piste 22.2. 4B : piste 22.3.</li></ol>""")

    pr = [("Ton frère ? Je", "lui", "téléphone."), ("Ta mère ? Je", "lui", "envoie une photo."), ("Tes amis ? Je", "leur", "écris."), ("Vos voisins ? Je", "leur", "parle.")]
    pl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")} {e}</li>' for i, (a, x, e) in enumerate(pr)]
    vb = [("Vous", "devez", "rester au lit.", "devoir"), ("Je", "peux", "venir demain ?", "pouvoir"), ("Tu", "dois", "boire de l'eau.", "devoir"), ("Elle", "peut", "travailler.", "pouvoir")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {c} <span class="small">({n})</span></li>' for i, (a, x, c, n) in enumerate(vb)]
    od = [("dois / te / Tu / reposer", "Tu dois te reposer."), ("lui / Je / un message / envoie", "Je lui envoie un message.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:100mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez : lui ou leur.", "3 min")}
<ol style="line-height:1.8">{"".join(pl)}</ol>
{sub("B", "Complétez avec le verbe.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "2 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : demandez : <i>une personne ou plusieurs ?</i></li>
<li>C : <i>te reposer</i> : le pronom est avant l'infinitif.</li></ol>""")

    qs = [("J'ai de la fièvre.", "Vous devez rester au lit."), ("Je tousse beaucoup.", "Vous pouvez prendre un sirop."), ("J'ai mal au dos.", "Il faut vous reposer."), ("Je suis très fatigué.", "Vous devez dormir.")]
    qt = "".join(f'<tr><td style="width:36%"><b>{a}</b></td><td>{A(x, "min-width:95mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Vous êtes le médecin. Donnez un conseil.", "6 min")}
<div class="bank">rester au lit · prendre un sirop · boire une tisane · dormir · vous reposer</div>
<table class="ck">{qt}</table>
{sub("B", "Chez le médecin. Jouez avec l'enseignant.", "6 min")}
<div class="msg"><b>A :</b> Qu'est-ce qui ne va pas ?<br><b>B :</b> J'ai mal à la tête. Je peux travailler ?<br><b>A :</b> Non, vous devez vous reposer.</div>
<div class="bank">J'ai mal à … · J'ai de la fièvre · Je tousse · Je peux … ? · Vous devez … · Vous pouvez …</div>""",
    24, """<ol><li>A : plusieurs conseils sont possibles.</li>
<li>B : l'élève est le malade, puis le médecin.</li></ol>""")

    pc = [("Unité 20", "Je peux raconter un voyage."), ("Unité 21", "Je peux dire où j'ai mal."),
          ("Unité 22", "Je peux parler de ma santé."), ("Unité 22", "Je peux donner un conseil.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Vous", "devez", "boire de l'eau. (devoir)"), ("Je", "peux", "venir ? (pouvoir)"), ("Mon père ? Je", "lui", "téléphone."), ("Mes collègues ? Je", "leur", "écris.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Donnez un conseil à un ami fatigué.</b></p>
<div class="wline"></div>
<p style="margin-top:2mm"><b>3. Vous êtes malade : écrivez un message à votre professeur (quatre phrases).</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit son message (devoir 3).</p>""")

    b.extra("Transcriptions", f"""
{sub("22.1", "Camila est malade (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("22.2", "La santé")}
<p>{" · ".join(S222)}</p>
{sub("22.3", "Les phrases")}
<p>{" · ".join(S223)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 22 - Chez le médecin")
