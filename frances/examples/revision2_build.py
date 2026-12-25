# Speak! Essentiel A1 - Révision 2 (Unités 10-17), tout en français - built with the shared engine + French layer
# Model: italiano/examples/ripasso1_build.py. Photo memory = one photo per unit, in unit order (exception to the warm-up shuffle rule).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · RÉVISION 2", audio_json=os.path.join(HERE, "audio_fr-a1-revision-2.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

PHOTOS = [("A", "un pantalon", "Unité 10"), ("B", "jouer au tennis", "Unité 11"), ("C", "se lever", "Unité 12"), ("D", "faire du yoga", "Unité 13"),
          ("E", "les grands-parents", "Unité 14"), ("F", "le gâteau", "Unité 15"), ("G", "le canapé", "Unité 16"), ("H", "la vaisselle", "Unité 17")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["fr-a1-revision-2"]
def lines(k):
    return [(n, t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R2.1 Interview"), lines("R2.3 Dialogues")
DICT = [x.split(": ", 1)[1] for x in _r["R2.2 Dictée"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def sp(a):
        return "" if a.endswith("'") else " "

    cover = cover_html(T, "NIVEAU A1 · RÉVISION 2", "Révision 2", "Unités 10–17 · les vêtements · les activités · la journée · la famille · les fêtes · la maison",
                       [("VOUS POUVEZ", "vérifier ce que vous savez des unités 10–17 et choisir ce que vous voulez revoir"),
                        ("LANGUE", "je vais + infinitif · je me lève · mon / ma / mes · j'ai …é · sur / sous · le / la / les · il faut"),
                        ("PRONONCIATION", "les heures et les prix · au magasin et chez Camila")])
    b.page(f"""{sec(1, "Échauffement : mémoire photo", "5 min")}
{sub("A", "Une photo pour chaque unité. Écrivez le mot ou l'expression. Puis dites une phrase avec le mot.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Exemple :</b> le gâteau → <i>J'ai préparé un gâteau.</i></p>""",
    22, """<p>Les photos A–H viennent des unités 10 à 17, dans l'ordre (c'est un jeu de mémoire). Acceptez toute phrase correcte : <i>J'achète un pantalon noir. Je vais jouer au tennis. Je me lève à sept heures. La vaisselle, je la fais le soir.</i></p>""", cover=cover)

    b.extra("Vue d'ensemble de la révision · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Unités</th><th>Page</th></tr>
<tr><td>1 Échauffement : mémoire photo</td><td>5 min</td><td>10–17</td><td>1</td></tr>
<tr><td>2 Écoute : la deuxième interview</td><td>10 min</td><td>10–17</td><td>2</td></tr>
<tr><td>3 Grammaire : accords, futur proche, verbes pronominaux</td><td>8 min</td><td>10–13</td><td>3</td></tr>
<tr><td>4 Grammaire : possessifs, passé composé, lieux, pronoms</td><td>10 min</td><td>14–17</td><td>4</td></tr>
<tr><td>5 Vocabulaire</td><td>8 min</td><td>14–17</td><td>5</td></tr>
<tr><td>6 Prononciation et français social</td><td>9 min</td><td>10–17</td><td>6</td></tr>
<tr><td>7 Bilan et devoirs</td><td>5 min</td><td>10–17</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. C'est une révision : n'expliquez pas tout de nouveau. L'élève travaille seul ; vous corrigez les erreurs qui reviennent.</div>
<div class="box sand"><h4>L'HISTOIRE JUSQU'ICI</h4>C'est le printemps. Hugo continue son projet pour l'université et pose de nouvelles questions à Camila : sa journée, son week-end, les tâches, son appartement, sa famille, hier et cet été.</div>
<div class="box"><h4>LES 5 ERREURS À VÉRIFIER</h4>1. <i>une robe noir</i> → <b>une robe noire.</b> 2. <i>Je lève à sept heures</i> → <b>Je me lève.</b> 3. <i>ma frère</i> → <b>mon frère.</b> 4. <i>Hier, je travaillé</i> → <b>j'ai travaillé.</b> 5. <i>Je fais la</i> → <b>Je la fais.</b></div>
<div class="box"><h4>AUDIO</h4>Piste R2.1 Interview (lent et naturel) · Piste R2.2 Dictée d'heures et de prix · Piste R2.3 Deux dialogues</div>""")

    # Page 2: listening
    topics = [("la journée", True), ("le week-end", True), ("les tâches", True), ("l'appartement", True), ("le travail de Hugo", False), ("la famille", True), ("hier", True), ("cet été", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Camila se lève à six heures.", "F : à sept heures."), ("Le samedi, elle joue souvent au tennis.", "V"), ("Camila habite avec Nadia.", "F : elle habite seule."),
          ("Elle fait la vaisselle le matin.", "F : le soir."), ("Son appartement est grand.", "F : il est petit."), ("Sa mère s'appelle Ana.", "V"),
          ("Hier, elle a acheté une jupe rouge.", "V"), ("Cet été, elle va visiter Rome.", "F : elle va à Recife.")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Écoute : l'interview", "10 min")}
<p>C'est le printemps. Hugo continue son projet pour l'université.</p>
{audiocard(["R2.1 · SLOW", "R2.1 · NATURAL"])}
{sub("A", "Écoutez. De quoi parlent-ils ? Cochez sept thèmes. Un thème est en plus.", "3 min", "R2.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Écoutez encore. Vrai (V) ou faux (F) ? Corrigez les phrases fausses.", "5 min", "R2.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Trouvez dans l'interview un exemple de …", "2 min")}
<table style="table-layout:fixed"><tr><td>se lever</td><td>{R("Je me lève à sept heures")}</td></tr><tr><td>mon / ma / ton</td><td>{R("Ma mère · mon frère · ton appartement")}</td></tr>
<tr><td>j'ai + participe</td><td>{R("J'ai travaillé · j'ai acheté une jupe rouge")}</td></tr><tr><td>je vais + infinitif</td><td>{R("Je vais visiter ma famille")}</td></tr></table>""",
    18, """<p>A : thème en plus = <span class="red">le travail de Hugo</span>. B : l'élève corrige les phrases fausses à voix haute.</p>""")

    vt = [("je", "me lève", "vais"), ("tu", "te lèves", "vas"), ("il / elle", "se lève", "va"), ("vous", "vous levez", "allez")]
    vtr = "".join(f"<tr><td>{p}</td><td>{A(a, 'min-width:24mm')}</td><td>{A(c, 'min-width:14mm')}</td></tr>" for p, a, c in vt)
    ad = [("un pull noir", "une robe", "noire"), ("un sac blanc", "une chemise", "blanche"), ("un petit sac", "une", "petite jupe"), ("un pull vert", "des pulls", "verts")]
    adl = "".join(f"<li>{a} → {b_} {A(c, 'min-width:24mm')}</li>" for a, b_, c in ad)
    ch = [("Je", "vais", "jouer au tennis demain."), ("J'ai chaud : je", "viens", "de jouer."), ("Samedi, Nadia", "va", "faire les courses."), ("Hugo", "vient", "de terminer son examen.")]
    chl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")} {c}</li>' for i, (a, x, c) in enumerate(ch)]
    od = [("toujours / Je / à sept heures / me lève", "Je me lève toujours à sept heures."), ("jamais / ne / Thomas / le ménage / fait", "Thomas ne fait jamais le ménage."), ("la porte / Fermez / s'il vous plaît", "Fermez la porte, s'il vous plaît.")]
    odl = "".join(f"<li><i>{a}</i><div class='wline'>{R(x)}</div></li>" for a, x in od)
    b.page(f"""{sec(3, "Grammaire : unités 10–13", "8 min")}
<div class="two"><div>{sub("A", "Unités 11–12. Complétez.", "2 min")}
<table style="margin:0"><tr><th></th><th>se lever</th><th>aller</th></tr>{vtr}</table></div>
<div>{sub("B", "Unité 10. Accordez.", "2 min")}<ol>{adl}</ol></div></div>
{sub("C", "Unité 11. Complétez : vais, va, viens, vient.", "2 min")}
{twocol(chl, 2)}
{sub("D", "Unités 12–13. Mettez dans l'ordre.", "2 min")}
<ol>{odl}</ol>""",
    26, """<ol><li>B : <i>noire</i> = <i>noir</i> à l'oral ; <i>blanche, petite, verts</i> : faites entendre.</li>
<li>C : <i>aller + infinitif</i> = futur ; <i>venir de + infinitif</i> = passé récent.</li></ol>""")

    po = [("C'est", "mon", "frère. (je)"), ("C'est", "ma", "mère. (je)"), ("Ce sont", "mes", "grands-parents. (je)"), ("C'est", "ton", "appartement ? (tu)"), ("C'est", "son", "père. (elle)"), ("C'est", "sa", "sœur. (il)")]
    pol = [f'<li value="{i+1}">{a} {A(x, "min-width:14mm")} {c}</li>' for i, (a, x, c) in enumerate(po)]
    pc_ = [("Aujourd'hui, je chante.", "j'ai chanté."), ("Tu manges.", "tu as mangé."), ("Elle danse.", "elle a dansé."), ("Vous faites un gâteau.", "vous avez fait un gâteau.")]
    pcl = "".join(f"<li>{a} → Hier, {A(x, 'min-width:40mm')}</li>" for a, x in pc_)
    mx = [("Le chat est", "sous", "la table. (↓)"), ("Les clés sont", "dans", "le sac. (dedans)"), ("Le lit est à côté", "du", "bureau."), ("La boulangerie ? J'", "y", "vais."), ("Le linge ? Je", "le", "fais."), ("Les courses ? Je", "les", "fais.")]
    mxl = "".join(f'<li>{a} {A(x, "min-width:14mm")}{sp(a) if False else " "}{c}</li>' for a, x, c in mx)
    mk = [("J'ai une robe noir.", "J'ai une robe noire."), ("Je lève à sept heures.", "Je me lève à sept heures."), ("Ma frère est étudiant.", "Mon frère est étudiant."),
          ("Hier, je travaillé.", "Hier, j'ai travaillé."), ("Il faut ferme la porte.", "Il faut fermer la porte.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}<div class='wline'></div></li>" if not T else f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammaire : unités 14–17", "10 min")}
{sub("A", "Unité 14. Complétez : mon, ma, mes, ton, son, sa.", "3 min")}
{twocol(pol, 4)}
<div class="two"><div>{sub("B", "Unité 15. Au passé composé.", "2 min")}<ol>{pcl}</ol></div>
<div>{sub("C", "Unités 16–17. Complétez : sous, dans, du, y, le, les.", "2 min")}<ol>{mxl}</ol></div></div>
{sub("D", "Unités 10–17. Corrigez les erreurs.", "3 min")}
<ol>{mkl}</ol>""",
    22, """<ol><li>A : <i>son / sa</i> suit le nom, pas la personne : <i>son père</i> (le père d'elle ou de lui).</li>
<li>D : demandez à l'élève <i>pourquoi ?</i> pour chaque correction.</li></ol>""")

    jb = [("le père", "la mère"), ("le frère", "la sœur"), ("le grand-père", "la grand-mère"), ("le fils", "la fille")]
    jbl = "".join(f"<li>{m} → {A(f, 'min-width:30mm')}</li>" for m, f in jb)
    df = [("le lit", "la chambre"), ("le canapé", "le salon"), ("la douche", "la salle de bains"), ("la vaisselle", "la cuisine")]
    dfl = "".join(f'<li>{a} → {A(x, "min-width:34mm")}</li>' for a, x in df)
    it = [("une jupe · un pull · une robe · un canapé", "un canapé"), ("lundi · mardi · jamais · samedi", "jamais"),
          ("le gâteau · le cadeau · la poubelle · la carte", "la poubelle"), ("sur · sous · dans · hier", "hier")]
    itl = "".join(f"<li>{a} {R('→ ' + x)}<div class='wline'></div></li>" if not T else f"<li>{a} {R('→ ' + x)}</li>" for a, x in it)
    b.page(f"""{sec(5, "Vocabulaire", "8 min")}
<div class="two"><div>{sub("A", "Unité 14. La famille : écrivez le féminin.", "2 min")}<ol>{jbl}</ol></div>
<div>{sub("B", "Unités 16–17. Dans quelle pièce ?", "3 min")}<ol>{dfl}</ol></div></div>
{sub("C", "Unités 10–17. Quel est l'intrus ?", "3 min")}
<ol>{itl}</ol>""",
    20, """<p>C : demandez pourquoi : <i>jamais</i> n'est pas un jour ; <i>hier</i> n'est pas un lieu.</p>""")

    # Page 6: pronunciation + social French
    da = ["7 h 15", "mardi, 19 h", "5 h", "8 h 30", "30 €", "50 €", "11 h 45", "22 h"]
    dal = [f'<li value="{i+1}">{A(x, "min-width:34mm")}</li>' for i, x in enumerate(da)]
    d1 = [("Vendeuse", "Bonjour ! Vous cherchez quelque chose ?", ""), ("Camila", "Je cherche une robe noir.", "noire"),
          ("Vendeuse", "Et des chaussures ?", ""), ("Camila", "Oui, des chaussures blancs.", "blanches"),
          ("Vendeuse", "Voilà. La robe et les chaussures.", ""), ("Camila", "C'est joli ! Je prends les.", "Je les prends")]
    d2 = [("Léa", "Camila, tu viens au cinéma ce soir ?", ""), ("Camila", "Non, je vais à me coucher.", "je vais me coucher"),
          ("Léa", "Tu as mangé ?", ""), ("Camila", "Oui, je mangé à la maison.", "j'ai mangé"),
          ("Léa", "Et ta frère, il va bien ?", "ton frère"), ("Camila", "Très bien ! Il habite à côté de le musée.", "du musée")]
    def dl(rows): return "".join(f"<div><b>{n} :</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Prononciation et français social", "9 min")}
{audiocard(["R2.2", "R2.3"])}
{sub("A", "Unités 10–17. Dictée. Écoutez et écrivez les heures et les prix.", "3 min", "R2.2")}
{twocol(dal, 5)}
{sub("B", "Unités 10–17. Chaque dialogue a des erreurs. Corrigez. Puis écoutez et vérifiez.", "4 min", "R2.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.55"><b style="color:{TEAL}">Dialogue 1 : au magasin</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.55"><b style="color:{TEAL}">Dialogue 2 : chez Camila</b>{dl(d2)}</div></div>
{sub("C", "Jouez les dialogues avec l'enseignant. Puis changez : vos vêtements, votre soirée, votre famille.", "2 min")}""",
    28, """<ol><li>A : il y a une pause après chaque phrase. Ensuite, l'élève dicte à l'enseignant une heure et deux prix.</li>
<li>B : 3 erreurs dans le dialogue 1 et 4 dans le dialogue 2. L'audio a les versions correctes.</li></ol>""")

    # Page 7: reflect
    cd = [("10", "Je peux décrire un vêtement et sa couleur."), ("11", "Je peux dire ce que je vais faire."),
          ("12", "Je peux raconter ma journée avec les heures."), ("13", "Je peux dire à quelle fréquence je fais une activité."),
          ("14", "Je peux présenter ma famille."), ("15", "Je peux dire ce que j'ai fait."),
          ("16", "Je peux dire où sont les objets."), ("17", "Je peux dire les règles et qui fait quoi.")]
    cdr = "".join(f"<tr><td><b>Unité {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Bilan et devoirs", "5 min")}
{sub("A", "Ça va ? Cochez une case pour chaque ligne.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{cdr}</table>
{sub("B", "Mes objectifs. Qu'est-ce que vous voulez revoir ? Écrivez deux choses.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Devoirs", "1 min")}
<p><b>Un message pour Hugo : « Ma vie ».</b> Écrivez 5 ou 6 phrases :</p>
<ol><li>à quelle heure vous vous levez ;</li><li>ce que vous faites le week-end ;</li><li>votre appartement ou votre maison ;</li><li>une personne de votre famille ;</li><li>ce que vous avez fait hier.</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Regardez les lignes « Pas encore » et préparez deux petites activités de révision pour les prochains cours. Le devoir utilise toute la grammaire des unités 10 à 17 : corrigez-le avec attention et gardez-le comme exemple d'écriture. Ensuite : unité 19, <i>Bonnes vacances</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("R2.1", "L'interview (lent et naturel)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("R2.2", "Dictée (une pause après chaque phrase)")}
<p>{" ".join(DICT)}</p>
{sub("R2.3", "Deux dialogues (versions correctes)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 18 - Révision 2")
