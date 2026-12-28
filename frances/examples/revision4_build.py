# Speak! Essentiel A1 - Révision 4 (Unités 28-35, fin du A1), tout en français - built with the shared engine + French layer
# Model: italiano/examples/ripasso1_build.py. Photo memory = one photo per unit, in unit order (exception to the warm-up shuffle rule).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · RÉVISION 4", audio_json=os.path.join(HERE, "audio_fr-a1-revision-4.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

PHOTOS = [("A", "la soupe", "Unité 28"), ("B", "la boulangerie", "Unité 29"), ("C", "le métro", "Unité 30"), ("D", "le téléphone", "Unité 31"),
          ("E", "la neige", "Unité 32"), ("F", "le concert", "Unité 33"), ("G", "la clé", "Unité 34"), ("H", "le passeport", "Unité 35")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["fr-a1-revision-4"]
def lines(k):
    return [(n, t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R4.1 Dialogue"), lines("R4.3 Dialogues")
DICT = [x.split(": ", 1)[1] for x in _r["R4.2 Dictée"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def sp(a):
        return "" if a.endswith("'") else " "

    cover = cover_html(T, "NIVEAU A1 · RÉVISION 4", "Révision 4", "Unités 28–35 · le restaurant · la ville · les transports · le téléphone · la météo · les invitations · l'hôtel · les formulaires",
                       [("VOUS POUVEZ", "vérifier ce que vous savez des unités 28–35 et finir le niveau A1"),
                        ("LANGUE", "prendre · l'impératif · pouvoir / vouloir · faire · on · notre / votre / leur · nous / ils"),
                        ("PRONONCIATION", "la dictée · au restaurant et au café")])
    b.page(f"""{sec(1, "Échauffement : mémoire photo", "5 min")}
{sub("A", "Une photo pour chaque unité. Écrivez le mot. Puis dites une phrase avec le mot.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Exemple :</b> la soupe → <i>Je voudrais une soupe, s'il vous plaît.</i></p>""",
    22, """<p>Les photos A–H viennent des unités 28 à 35, dans l'ordre (c'est un jeu de mémoire). Acceptez toute phrase correcte : <i>Je voudrais une soupe. Je prends le métro. Il neige. Voici mon passeport.</i></p>""", cover=cover)

    b.extra("Vue d'ensemble de la révision · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Unités</th><th>Page</th></tr>
<tr><td>1 Échauffement : mémoire photo</td><td>5 min</td><td>28–35</td><td>1</td></tr>
<tr><td>2 Écoute : les parents arrivent</td><td>10 min</td><td>28–35</td><td>2</td></tr>
<tr><td>3 Grammaire : verbes, chemin, transports</td><td>9 min</td><td>28–31</td><td>3</td></tr>
<tr><td>4 Grammaire : faire, on, notre, nous / ils</td><td>10 min</td><td>32–35</td><td>4</td></tr>
<tr><td>5 Vocabulaire et nombres</td><td>8 min</td><td>28–35</td><td>5</td></tr>
<tr><td>6 Prononciation et français social</td><td>8 min</td><td>28–35</td><td>6</td></tr>
<tr><td>7 Bilan du niveau A1 et devoirs</td><td>5 min</td><td>28–35</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. C'est une révision : n'expliquez pas tout de nouveau. L'élève travaille seul ; vous corrigez les erreurs qui reviennent.</div>
<div class="box sand"><h4>L'HISTOIRE JUSQU'ICI</h4>C'est le mois de juin : les parents de Camila arrivent à Lyon. Hugo veut aider. C'est la fin du niveau A1 : félicitez l'élève !</div>
<div class="box"><h4>LES 5 ERREURS À VÉRIFIER</h4>1. <i>On allons</i> → <b>On va.</b> 2. <i>Nos chambre</i> → <b>Notre chambre.</b> 3. <i>Je vais de métro</i> → <b>en métro.</b> 4. <i>Il est froid</i> → <b>Il fait froid.</b> 5. <i>C'est mes parents</i> → <b>Ce sont mes parents.</b></div>
<div class="box"><h4>AUDIO</h4>Piste R4.1 Dialogue (lent et naturel) · Piste R4.2 Dictée · Piste R4.3 Deux dialogues</div>""")

    topics = [("l'arrivée des parents", True), ("l'hôtel", True), ("le coiffeur", False), ("les transports", True), ("le dimanche", True), ("la météo", True), ("le lundi soir", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Les parents de Camila arrivent vendredi.", "F : samedi."), ("Après l'avion, ils prennent le train.", "V"), ("Ils vont dormir chez Camila.", "F : à l'hôtel."),
          ("L'appartement de Camila est petit.", "V"), ("L'hôtel est à côté d'une banque.", "F : d'une boulangerie."), ("S'il fait beau, ils vont au parc.", "V"),
          ("Ils vont au musée en bus.", "F : en métro."), ("Lundi, Hugo dîne chez Nadia.", "F : il travaille.")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Écoute : les parents arrivent", "10 min")}
<p>C'est le mois de juin. Camila parle avec Hugo.</p>
{audiocard(["R4.1 · SLOW", "R4.1 · NATURAL"])}
{sub("A", "Écoutez. De quoi parlent-ils ? Cochez six thèmes. Un thème est en plus.", "3 min", "R4.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Écoutez encore. Vrai (V) ou faux (F) ? Corrigez les phrases fausses.", "5 min", "R4.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Trouvez dans le dialogue un exemple de …", "2 min")}
<table style="table-layout:fixed"><tr><td>on</td><td>{R("on va au parc · on visite")}</td></tr><tr><td>nous</td><td>{R("Nous allons · nous dînons")}</td></tr>
<tr><td>parce que</td><td>{R("parce que mon appartement est petit")}</td></tr><tr><td>leur</td><td>{R("leur hôtel")}</td></tr></table>""",
    18, """<p>A : thème en plus = <span class="red">le coiffeur</span>. B : l'élève corrige les phrases fausses à voix haute.</p>""")

    vt = [("je", "prends", "peux", "veux"), ("tu", "prends", "peux", "veux"), ("il / elle", "prend", "peut", "veut"), ("vous", "prenez", "pouvez", "voulez")]
    vtr = "".join(f"<tr><td>{p}</td>" + "".join(f"<td>{A(x, 'min-width:22mm')}</td>" for x in r) + "</tr>" for p, *r in vt)
    ch = [("La poste est en face", "du", "parc."), ("La banque est à côté", "de la", "gare."), ("", "Tournez", "à droite. (tourner)"), ("", "Allez", "tout droit. (aller)")]
    chl = "".join(f"<li>{a} {A(x, 'min-width:20mm')} {c}</li>" for a, x, c in ch)
    tr = [("Je vais au bureau", "en", "métro."), ("Hugo va au café", "à", "pied."), ("Nadia va au marché", "à", "vélo."), ("Le train part", "à", "quelle heure ?")]
    trl = "".join(f"<li>{a} {A(x, 'min-width:14mm')} {c}</li>" for a, x, c in tr)
    od = [("voudrais / un / Je / café", "Je voudrais un café."), ("ne / Je / venir / peux / pas", "Je ne peux pas venir."), ("vous / répéter / Vous / pouvez / plaît / s'il", "Vous pouvez répéter, s'il vous plaît ?")]
    od[2] = ("répéter / Vous / pouvez / ?", "Vous pouvez répéter ?")
    odl = "".join(f"<li><i>{a}</i><div class='wline'>{R(x)}</div></li>" for a, x in od)
    b.page(f"""{sec(3, "Grammaire : unités 28–31", "9 min")}
{sub("A", "Unités 28 et 31. Complétez.", "3 min")}
<table style="margin:0"><tr><th></th><th>prendre</th><th>pouvoir</th><th>vouloir</th></tr>{vtr}</table>
<div class="two"><div>{sub("B", "Unité 29. Complétez.", "2 min")}<ol>{chl}</ol></div>
<div>{sub("C", "Unité 30. Complétez : en ou à.", "2 min")}<ol>{trl}</ol></div></div>
{sub("D", "Unités 28–31. Mettez dans l'ordre.", "2 min")}
<ol>{odl}</ol>""",
    24, """<ol><li>A : <i>prends / prend</i> : même son.</li>
<li>B : <i>de + le = du</i>. Impératif : sans <i>vous</i>.</li></ol>""")

    po = [("Aujourd'hui, il", "fait", "froid."), ("Vous", "faites", "du sport ?"), ("On", "va", "au cinéma. (aller)"), ("Tu viens avec", "moi", "? (je)")]
    pol = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")} {c}</li>' for i, (a, x, c) in enumerate(po)]
    pc_ = [("Nous :", "notre", "chambre."), ("Vous :", "vos", "clés."), ("Les voisins :", "leur", "musique."), ("Pourquoi ?", "Parce", "que je travaille.")]
    pcl = "".join(f"<li>{a} {A(x, 'min-width:20mm')} {c}</li>" for a, x, c in pc_)
    mx = [("Nous", "habitons", "à Lyon. (habiter)"), ("Ils", "ont", "une maison. (avoir)"), ("Nous", "sommes", "quatre. (être)"), ("Ils", "vont", "à Lyon. (aller)")]
    mxl = "".join(f'<li>{a} {A(x, "min-width:20mm")} {c}</li>' for a, x, c in mx)
    mk = [("On allons au parc.", "On va au parc."), ("Nos chambre est petite.", "Notre chambre"), ("Il n'y a pas des serviettes.", "pas de serviettes"),
          ("C'est mes parents.", "Ce sont mes parents."), ("Le trois de mars.", "Le trois mars.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}<div class='wline'></div></li>" if not T else f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammaire : unités 32–35", "10 min")}
{sub("A", "Unités 32–33. Complétez.", "3 min")}
{twocol(pol, 4)}
<div class="two"><div>{sub("B", "Unités 33–34. Complétez.", "2 min")}<ol>{pcl}</ol></div>
<div>{sub("C", "Unité 35. Complétez.", "2 min")}<ol>{mxl}</ol></div></div>
{sub("D", "Unités 32–35. Corrigez les erreurs.", "3 min")}
<ol>{mkl}</ol>""",
    22, """<ol><li>C : <i>-ent</i> ne se prononce pas : <i>ils habitent</i>.</li>
<li>D : demandez à l'élève <i>pourquoi ?</i> pour chaque correction.</li></ol>""")

    jb = [("à gauche", "à droite"), ("Il fait chaud.", "Il fait froid."), ("l'été", "l'hiver"), ("Je peux.", "Je ne peux pas.")]
    jbl = "".join(f"<li>{m} → {A(f, 'min-width:28mm')}</li>" for m, f in jb)
    df = [("L'addition, s'il vous plaît.", "au restaurant"), ("Un billet pour Paris.", "à la gare"), ("Voici vos clés.", "à l'hôtel"), ("Une baguette, s'il vous plaît.", "à la boulangerie")]
    dfl = "".join(f'<li>{a} → {A(x, "min-width:32mm")}</li>' for a, x in df)
    it = [("la soupe · la pizza · la glace · le passeport", "le passeport"), ("la neige · le vent · la pluie · le métro", "le métro"),
          ("la chambre · le lit · la douche · le concert", "le concert"), ("le tramway · le bus · le train · l'agenda", "l'agenda")]
    itl = "".join(f"<li>{a} {R('→ ' + x)}<div class='wline'></div></li>" if not T else f"<li>{a} {R('→ ' + x)}</li>" for a, x in it)
    nb = [("cent vingt", "120"), ("deux cent quatorze", "214"), ("trois cent cinquante", "350"), ("neuf cent un", "901")]
    nbl = "".join(f"<li>{a} → {A(x, 'min-width:20mm')}</li>" for a, x in nb)
    b.page(f"""{sec(5, "Vocabulaire et nombres", "8 min")}
<div class="two"><div>{sub("A", "Unités 29–33. Écrivez le contraire.", "2 min")}<ol>{jbl}</ol></div>
<div>{sub("B", "Unités 28–34. C'est où ?", "2 min")}<ol>{dfl}</ol></div></div>
{sub("C", "Unités 28–35. Quel est l'intrus ?", "2 min")}
<ol>{itl}</ol>
{sub("D", "Unité 34. Écrivez en chiffres.", "2 min")}
{twocol([f'<li value="{i+1}">{a} → {A(x, "min-width:20mm")}</li>' for i, (a, x) in enumerate(nb)], 4)}""",
    18, """<p>D : ensuite, écrivez un nombre au tableau ; l'élève le dit.</p>""")

    da = [x.split(". ", 1)[1] for x in DICT]
    dal = [f'<li value="{i+1}">{A(x, "min-width:75mm")}</li>' for i, x in enumerate(da)]
    d1 = [("Serveur", "Bonsoir ! Qu'est-ce que vous prendez ?", "prenez"), ("Camila", "Je veux une salade et le poulet.", "Je voudrais"),
          ("Serveur", "Et comme boisson ?", ""), ("Camila", "De l'eau, s'il vous plaît.", ""),
          ("Camila", "Monsieur, le compte, s'il vous plaît !", "l'addition")]
    d2 = [("Nadia", "Qu'est-ce que vous faites dimanche ?", ""), ("Camila", "On allons au parc avec mes parents.", "On va"),
          ("Nadia", "Comment vous allez au parc ?", ""), ("Camila", "De métro. Et nous mange là-bas.", "En métro · nous mangeons"),
          ("Nadia", "Il fait beau dimanche ?", ""), ("Camila", "Oui, il est chaud !", "il fait chaud")]
    def dl(rows): return "".join(f"<div><b>{n} :</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Prononciation et français social", "8 min")}
{audiocard(["R4.2", "R4.3"])}
{sub("A", "Unités 28–35. Dictée. Écoutez et écrivez les phrases.", "3 min", "R4.2")}
<ol style="line-height:1.55;margin:0">{"".join(dal)}</ol>
{sub("B", "Unités 28–35. Chaque dialogue a des erreurs. Corrigez. Puis écoutez et vérifiez.", "3 min", "R4.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogue 1 : au restaurant</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogue 2 : au café</b>{dl(d2)}</div></div>
{sub("C", "Jouez les dialogues avec l'enseignant. Puis changez : votre menu, votre dimanche.", "2 min")}""",
    24, """<ol><li>A : il y a une pause après chaque phrase.</li>
<li>B : 3 erreurs dans le dialogue 1 et 4 dans le dialogue 2 (<i>là-bas</i> = au parc). L'audio a les versions correctes.</li></ol>""")

    cd = [("28", "Je peux commander au restaurant et demander l'addition."), ("29", "Je peux demander et indiquer le chemin."),
          ("30", "Je peux acheter un billet et parler des transports."), ("31", "Je peux téléphoner et prendre un rendez-vous."),
          ("32", "Je peux parler du temps et dire la date."), ("33", "Je peux inviter, accepter et refuser."),
          ("34", "Je peux réserver une chambre et signaler un problème."), ("35", "Je peux remplir un formulaire et donner mes coordonnées.")]
    cdr = "".join(f"<tr><td><b>Unité {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Bilan et devoirs", "5 min")}
{sub("A", "Ça va ? Cochez une case pour chaque ligne.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{cdr}</table>
{sub("B", "Mes objectifs pour le niveau A2. Écrivez deux choses.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Devoirs", "1 min")}
<p><b>Un message pour Hugo : « Un week-end dans ma ville ».</b> Écrivez 5 ou 6 phrases :</p>
<ol><li>votre ville : nous habitons … / j'habite … ;</li><li>le temps (il fait …) ;</li><li>un transport (en … / à …) ;</li><li>ce qu'on fait samedi (on …) ;</li><li>une invitation : tu viens avec … ?</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Fin du niveau A1 : félicitez l'élève ! Regardez les lignes « Pas encore » avant de commencer le niveau A2 (Passerelle). Corrigez le devoir avec attention et gardez-le comme exemple d'écriture.</p>""")

    b.extra("Transcriptions", f"""
{sub("R4.1", "Le dialogue (lent et naturel)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("R4.2", "Dictée (une pause après chaque phrase)")}
<p>{" ".join(DICT)}</p>
{sub("R4.3", "Deux dialogues (versions correctes)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 36 - Révision 4")
