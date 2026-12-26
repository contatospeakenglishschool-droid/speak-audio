# Speak! Essentiel A1 - Révision 3 (Unités 19-26), tout en français - built with the shared engine + French layer
# Model: italiano/examples/ripasso1_build.py. Photo memory = one photo per unit, in unit order (exception to the warm-up shuffle rule).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · RÉVISION 3", audio_json=os.path.join(HERE, "audio_fr-a1-revision-3.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

PHOTOS = [("A", "la plage", "Unité 19"), ("B", "l'avion", "Unité 20"), ("C", "la tête", "Unité 21"), ("D", "le médecin", "Unité 22"),
          ("E", "l'ordinateur", "Unité 23"), ("F", "le musée", "Unité 24"), ("G", "la forêt", "Unité 25"), ("H", "le pique-nique", "Unité 26")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["fr-a1-revision-3"]
def lines(k):
    return [(n, t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R3.1 Interview"), lines("R3.3 Dialogues")
DICT = [x.split(": ", 1)[1] for x in _r["R3.2 Dictée"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def sp(a):
        return "" if a.endswith("'") else " "

    cover = cover_html(T, "NIVEAU A1 · RÉVISION 3", "Révision 3", "Unités 19–26 · les vacances · les voyages · le corps · la santé · le travail · les sorties · la nature",
                       [("VOUS POUVEZ", "vérifier ce que vous savez des unités 19–26 avant le dernier bloc du niveau A1"),
                        ("LANGUE", "plus … que · je suis allé(e) · je dois · depuis · si · qui / que · y · c'était"),
                        ("PRONONCIATION", "la dictée · à la pharmacie et au café")])
    b.page(f"""{sec(1, "Échauffement : mémoire photo", "5 min")}
{sub("A", "Une photo pour chaque unité. Écrivez le mot. Puis dites une phrase avec le mot.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Exemple :</b> la plage → <i>La plage est plus belle que la piscine.</i></p>""",
    22, """<p>Les photos A–H viennent des unités 19 à 26, dans l'ordre (c'est un jeu de mémoire). Acceptez toute phrase correcte : <i>J'ai pris l'avion. J'ai mal à la tête. Je dois voir le médecin. S'il pleut, je vais au musée.</i></p>""", cover=cover)

    b.extra("Vue d'ensemble de la révision · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Unités</th><th>Page</th></tr>
<tr><td>1 Échauffement : mémoire photo</td><td>5 min</td><td>19–26</td><td>1</td></tr>
<tr><td>2 Écoute : la dernière interview</td><td>10 min</td><td>19–26</td><td>2</td></tr>
<tr><td>3 Grammaire : comparer, passé composé, santé</td><td>8 min</td><td>19–22</td><td>3</td></tr>
<tr><td>4 Grammaire : durée, si, qui / que, y, c'était</td><td>10 min</td><td>23–26</td><td>4</td></tr>
<tr><td>5 Vocabulaire</td><td>8 min</td><td>19–26</td><td>5</td></tr>
<tr><td>6 Prononciation et français social</td><td>9 min</td><td>19–26</td><td>6</td></tr>
<tr><td>7 Bilan et devoirs</td><td>5 min</td><td>19–26</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. C'est une révision : n'expliquez pas tout de nouveau. L'élève travaille seul ; vous corrigez les erreurs qui reviennent.</div>
<div class="box sand"><h4>L'HISTOIRE JUSQU'ICI</h4>C'est l'hiver : Camila habite à Lyon depuis un an. Hugo termine son projet pour l'université avec une dernière interview. Le bloc 3 est terminé : félicitez l'élève !</div>
<div class="box"><h4>LES 5 ERREURS À VÉRIFIER</h4>1. <i>J'ai allé</i> → <b>Je suis allé(e).</b> 2. <i>à le dos</i> → <b>au dos.</b> 3. <i>Si il pleut</i> → <b>S'il pleut.</b> 4. <i>plus des arbres</i> → <b>plus d'arbres.</b> 5. <i>Je vais y</i> → <b>J'y vais.</b></div>
<div class="box"><h4>AUDIO</h4>Piste R3.1 Interview (lent et naturel) · Piste R3.2 Dictée · Piste R3.3 Deux dialogues</div>""")

    topics = [("le travail", True), ("les vacances", True), ("la santé", True), ("Lyon et Recife", True), ("la famille de Hugo", False), ("dimanche", True), ("l'année à Lyon", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Camila travaille à l'agence depuis cinq ans.", "F : depuis un an."), ("En été, elle est allée à Recife.", "V"), ("Elle est partie le deux août.", "V"),
          ("Elle a eu mal aux dents.", "F : elle a eu de la fièvre."), ("Thomas a préparé une soupe.", "F : Nadia."), ("Recife est plus calme que Lyon.", "F : Lyon est plus calme."),
          ("S'il fait beau, elle va à la campagne.", "V"), ("Elle y va en bus.", "F : à vélo.")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Écoute : la dernière interview", "10 min")}
<p>C'est l'hiver. Hugo termine son projet pour l'université.</p>
{audiocard(["R3.1 · SLOW", "R3.1 · NATURAL"])}
{sub("A", "Écoutez. De quoi parlent-ils ? Cochez six thèmes. Un thème est en plus.", "3 min", "R3.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Écoutez encore. Vrai (V) ou faux (F) ? Corrigez les phrases fausses.", "5 min", "R3.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Trouvez dans l'interview un exemple de …", "2 min")}
<table style="table-layout:fixed"><tr><td>depuis</td><td>{R("Depuis un an")}</td></tr><tr><td>je suis + participe</td><td>{R("Je suis allée · Je suis partie")}</td></tr>
<tr><td>plus … que</td><td>{R("Lyon est plus calme que Recife")}</td></tr><tr><td>y</td><td>{R("J'y vais à vélo")}</td></tr></table>""",
    18, """<p>A : thème en plus = <span class="red">la famille de Hugo</span>. B : l'élève corrige les phrases fausses à voix haute.</p>""")

    vt = [("je", "dois", "peux"), ("tu", "dois", "peux"), ("il / elle", "doit", "peut"), ("vous", "devez", "pouvez")]
    vtr = "".join(f"<tr><td>{p}</td><td>{A(a, 'min-width:20mm')}</td><td>{A(c, 'min-width:20mm')}</td></tr>" for p, a, c in vt)
    ad = [("Le train", "moins", "cher que l'avion. (−)"), ("La mer est", "plus", "belle que le lac. (+)"), ("Nadia est", "aussi", "grande que Léa. (=)"), ("Je", "choisis", "la montagne. (choisir)")]
    adl = "".join(f"<li>{a} {A(c, 'min-width:18mm')} {d}</li>" for a, c, d in ad)
    ch = [("Camila est", "allée", "à Recife. (aller)"), ("Hugo est", "parti", "en juillet. (partir)"), ("Nadia est", "arrivée", "en train. (arriver)"), ("Je me suis", "réveillé(e)", "tard. (se réveiller)")]
    chl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {c}</li>' for i, (a, x, c) in enumerate(ch)]
    od = [("mal / J'ai / au / ventre", "J'ai mal au ventre."), ("vous / boire / devez / de l'eau", "Vous devez boire de l'eau."), ("téléphone / Thomas / lui", "Thomas lui téléphone.")]
    odl = "".join(f"<li><i>{a}</i><div class='wline'>{R(x)}</div></li>" for a, x in od)
    b.page(f"""{sec(3, "Grammaire : unités 19–22", "8 min")}
<div class="two"><div>{sub("A", "Unité 22. Complétez.", "2 min")}
<table style="margin:0"><tr><th></th><th>devoir</th><th>pouvoir</th></tr>{vtr}</table></div>
<div>{sub("B", "Unité 19. Complétez.", "2 min")}<ol>{adl}</ol></div></div>
{sub("C", "Unités 20–21. Au passé composé.", "2 min")}
{twocol(chl, 2)}
{sub("D", "Unités 21–22. Mettez dans l'ordre.", "2 min")}
<ol>{odl}</ol>""",
    26, """<ol><li>B : <i>aussi … que</i> = même chose.</li>
<li>C : avec <i>être</i>, le participe s'accorde : <i>allée, arrivée</i>.</li></ol>""")

    po = [("J'habite ici", "depuis", "un an."), ("J'ai étudié", "pendant", "quatre ans."), ("Je suis arrivée", "il y a", "un an."), ("C'est", "très", "intéressant !")]
    pol = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")} {c}</li>' for i, (a, x, c) in enumerate(po)]
    pc_ = [("C'est un ami", "qui", "habite à Paris."), ("C'est un film", "que", "j'adore."), ("", "S'il", "pleut, je reste ici."), ("Si tu", "veux", ", on y va. (vouloir)")]
    pcl = "".join(f"<li>{a} {A(x, 'min-width:16mm')} {c}</li>" for a, x, c in pc_)
    mx = [("Il y a plus", "de", "fleurs ici."), ("Il y a autant", "d'", "oiseaux."), ("Le lac ? J'", "y", "vais."), ("Hier, c'", "était", "super.")]
    mxl = "".join(f'<li>{a} {A(x, "min-width:16mm")} {c}</li>' for a, x, c in mx)
    mk = [("Hier, j'ai allé au parc.", "Je suis allé(e)."), ("J'ai mal à le dos.", "J'ai mal au dos."), ("Si il fait beau, je sors.", "S'il fait beau."),
          ("Il y a plus des arbres.", "plus d'arbres"), ("C'est été super.", "C'était super.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}<div class='wline'></div></li>" if not T else f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammaire : unités 23–26", "10 min")}
{sub("A", "Unité 23. Complétez : depuis, pendant, il y a, très.", "3 min")}
{twocol(pol, 4)}
<div class="two"><div>{sub("B", "Unité 24. Complétez.", "2 min")}<ol>{pcl}</ol></div>
<div>{sub("C", "Unités 25–26. Complétez : de, d', y, était.", "2 min")}<ol>{mxl}</ol></div></div>
{sub("D", "Unités 19–26. Corrigez les erreurs.", "3 min")}
<ol>{mkl}</ol>""",
    22, """<ol><li>A : <i>depuis</i> = ça continue ; <i>pendant</i> = c'est fini.</li>
<li>D : demandez à l'élève <i>pourquoi ?</i> pour chaque correction.</li></ol>""")

    jb = [("Il fait chaud.", "Il fait froid."), ("C'est intéressant.", "C'est ennuyeux."), ("Je pars.", "J'arrive."), ("plus cher", "moins cher")]
    jbl = "".join(f"<li>{m} → {A(f, 'min-width:30mm')}</li>" for m, f in jb)
    df = [("J'ai de la fièvre.", "chez le médecin"), ("Je voudrais du sirop.", "à la pharmacie"), ("Je prends le train.", "à la gare"), ("J'ai une réunion.", "au bureau")]
    dfl = "".join(f'<li>{a} → {A(x, "min-width:34mm")}</li>' for a, x in df)
    it = [("la tête · le bras · la jambe · la valise", "la valise"), ("la pluie · le vent · la neige · le sirop", "le sirop"),
          ("la forêt · le lac · la montagne · l'agenda", "l'agenda"), ("le film · le spectacle · le match · le dos", "le dos")]
    itl = "".join(f"<li>{a} {R('→ ' + x)}<div class='wline'></div></li>" if not T else f"<li>{a} {R('→ ' + x)}</li>" for a, x in it)
    b.page(f"""{sec(5, "Vocabulaire", "8 min")}
<div class="two"><div>{sub("A", "Unités 19–26. Écrivez le contraire.", "2 min")}<ol>{jbl}</ol></div>
<div>{sub("B", "Unités 20–23. C'est où ?", "3 min")}<ol>{dfl}</ol></div></div>
{sub("C", "Unités 19–26. Quel est l'intrus ?", "3 min")}
<ol>{itl}</ol>""",
    20, """<p>C : demandez pourquoi : <i>la valise</i> n'est pas une partie du corps.</p>""")

    da = [x.split(". ", 1)[1] for x in DICT]
    dal = [f'<li value="{i+1}">{A(x, "min-width:75mm")}</li>' for i, x in enumerate(da)]
    d1 = [("Pharmacienne", "Bonjour ! Qu'est-ce qui ne va pas ?", ""), ("Camila", "J'ai mal à le dos.", "au dos"),
          ("Pharmacienne", "Vous devez restez au lit.", "rester"), ("Camila", "Et les médicaments ?", ""),
          ("Pharmacienne", "Si il y a un problème, appelez le médecin.", "S'il y a")]
    d2 = [("Nadia", "Alors, ce dimanche ?", ""), ("Camila", "J'ai allée au lac.", "Je suis allée"), ("Nadia", "C'était comment ?", ""),
          ("Camila", "C'est été super ! Il y a plus des arbres qu'en ville.", "C'était · plus d'arbres"), ("Nadia", "Tu vas revenir ?", ""),
          ("Camila", "Oui, je vais y dimanche !", "j'y vais")]
    def dl(rows): return "".join(f"<div><b>{n} :</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Prononciation et français social", "9 min")}
{audiocard(["R3.2", "R3.3"])}
{sub("A", "Unités 19–26. Dictée. Écoutez et écrivez les phrases.", "3 min", "R3.2")}
<ol style="line-height:1.55;margin:0">{"".join(dal)}</ol>
{sub("B", "Unités 19–26. Chaque dialogue a des erreurs. Corrigez. Puis écoutez et vérifiez.", "4 min", "R3.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogue 1 : à la pharmacie</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Dialogue 2 : au café</b>{dl(d2)}</div></div>
{sub("C", "Jouez les dialogues avec l'enseignant. Puis changez : votre santé, votre dimanche.", "2 min")}""",
    24, """<ol><li>A : il y a une pause après chaque phrase.</li>
<li>B : 3 erreurs dans le dialogue 1 et 4 dans le dialogue 2. L'audio a les versions correctes.</li></ol>""")

    cd = [("19", "Je peux comparer et choisir des vacances."), ("20", "Je peux raconter un voyage."),
          ("21", "Je peux dire où j'ai mal."), ("22", "Je peux parler au médecin."),
          ("23", "Je peux parler de mon travail et de mes études."), ("24", "Je peux dire ce que je fais si …"),
          ("25", "Je peux parler de la nature."), ("26", "Je peux raconter une sortie et donner mon avis.")]
    cdr = "".join(f"<tr><td><b>Unité {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Bilan et devoirs", "5 min")}
{sub("A", "Ça va ? Cochez une case pour chaque ligne.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{cdr}</table>
{sub("B", "Mes objectifs pour le bloc 4. Écrivez deux choses.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Devoirs", "1 min")}
<p><b>Un message pour Hugo : « Mon année ».</b> Écrivez 5 ou 6 phrases :</p>
<ol><li>depuis quand vous apprenez le français ;</li><li>un voyage (au passé composé) ;</li><li>une comparaison ;</li><li>s'il fait beau, ce que vous faites ;</li><li>une sortie : c'était comment ?</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Fin du bloc 3 : félicitez l'élève ! Regardez les lignes « Pas encore » avant de commencer le bloc 4 (unités 28–35). Corrigez le devoir avec attention et gardez-le comme exemple d'écriture.</p>""")

    b.extra("Transcriptions", f"""
{sub("R3.1", "L'interview (lent et naturel)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("R3.2", "Dictée (une pause après chaque phrase)")}
<p>{" ".join(DICT)}</p>
{sub("R3.3", "Deux dialogues (versions correctes)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 27 - Révision 3")
