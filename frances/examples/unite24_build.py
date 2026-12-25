# Speak! Essentiel A1 - Unité 24 "Et si... ?" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 7): conditions et choix; si + présent; pronoms relatifs qui / que.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 24", audio_json=os.path.join(HERE, "audio_fr-a1-unite-24.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'le parc', 'parc'), ('B', 'le concert', 'concert'), ('C', 'la piscine', 'piscine'), ('D', 'la bibliothèque', 'bibliothèque'),
          ('E', 'le marché', 'marché'), ('F', 'le restaurant', 'restaurant'), ('G', 'le cinéma', 'cinéma'), ('H', 'le musée', 'musée')]

SCRIPT = [('Narratrice', "Dialogue un. Au bureau."), ('Thomas', "Qu'est-ce que tu fais samedi ?"), ('Camila', "S'il fait beau, je vais au parc."), ('Thomas', "Et s'il pleut ?"), ('Camila', "S'il pleut, je vais au musée."), ('Narratrice', "Dialogue deux. Au café de Nadia."), ('Nadia', "Julien, c'est le frère qui habite à Paris ?"), ('Thomas', "Oui, c'est le frère qui travaille à la SNCF."), ('Nadia', "Et il arrive quand ?"), ('Thomas', "Samedi. C'est un jour que j'aime bien !"), ('Narratrice', "Dialogue trois. Samedi, à la gare."), ('Julien', "Tu es la graphiste qui vient de Recife ?"), ('Camila', "Oui ! Et toi, tu es le papa qui a un bébé !"), ('Julien', "Si tu veux, on va au restaurant."), ('Camila', "Avec plaisir ! Il y a un restaurant que j'adore.")]
S242 = ['la bibliothèque', 'le cinéma', 'le concert', 'le marché', 'le musée', 'le parc', 'la piscine', 'le restaurant']
S243 = ["S'il fait beau, je vais au parc.", "S'il pleut, je reste chez moi.", 'Si tu veux, on y va.', "C'est le frère qui habite à Paris.", "C'est le film que j'aime.", "C'est une ville qu'on adore.", 'Et si on allait au cinéma ?', 'Avec plaisir !']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 24", "Et si… ?", "Les choix et les conditions",
                       [("VOUS POUVEZ", "faire des projets et préciser de quoi vous parlez"),
                        ("LANGUE", "si + présent · s'il pleut · qui · que"),
                        ("PRONONCIATION", "qui × que · s'il")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Le samedi, j'aime aller …", "au parc, au cinéma"), ("Quand il pleut, je …", "reste chez moi"), ("Mon lieu préféré, c'est …", "la bibliothèque")])
    b.page(f"""{sec(1, "Échauffement : les sorties", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "24.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 24.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 23 : <i>Depuis quand apprenez-vous le français ?</i></li>
<li>B : <i>au</i> + nom masculin, <i>à la</i> + nom féminin (unité 06).</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 lieux de sortie avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Des projets pour samedi</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>si</i> + présent · <i>qui, que</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les lieux · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Conditions et précisions</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Vos projets · devinettes</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : choisir selon la situation. Deux nouveautés : <i>si</i> + présent ; <i>qui</i> et <i>que</i>. <i>Et si on allait … ?</i> est une formule (réceptive).</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Camila fait des projets : s'il fait beau, le parc ; s'il pleut, le musée. Julien, le frère de Thomas qui habite à Paris, arrive samedi. À la gare, il fait la connaissance de Camila.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« se fizer sol » → <b>s'il fait beau</b> (présent, jamais le futur après <i>si</i>). &nbsp;·&nbsp; « que » en portugais = deux mots : <b>qui</b> (+ verbe) et <b>que</b> (+ personne + verbe). &nbsp;·&nbsp; <i>si il</i> → <b>s'il</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 24.1 Trois dialogues (lent et naturel) · Piste 24.2 Les lieux · Piste 24.3 Les phrases</div>""")

    q = [("S'il fait beau, Camila va …", "au parc"), ("S'il pleut, elle va …", "au musée"), ("Thomas demande : « Qu'est-ce que tu fais … ? »", "samedi")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("C'est le frère", "qui", " habite à Paris."), ("Il travaille à la", "SNCF", "."), ("C'est un jour", "que", " j'aime bien."),
          ("Tu es la graphiste", "qui", " vient de Recife ?"), ("", "Si", " tu veux, on va au restaurant."), ("Il y a un restaurant", "que", " j'adore.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : des projets", "10 min")}
<p>Que faire samedi ?</p>
{audiocard(["24.1 · SLOW", "24.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "24.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "24.1 · NATURAL")}
<div class="bank">que · que · qui · qui · Si · SNCF</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    si = "".join(f"<tr><td><b>{a}</b></td><td><b>{v}</b></td></tr>" for a, v in [("S'il fait beau,", "je vais au parc."), ("S'il pleut,", "je reste chez moi."), ("Si tu veux,", "on va au cinéma.")])
    rel = "".join(f"<tr><td style='width:18mm'><b>{a}</b></td><td>{v}</td><td>{e}</td></tr>" for a, v, e in
                  [("qui", "C'est un ami <u>qui</u> habite à Paris.", "qui + verbe"), ("que", "C'est un film <u>que</u> j'adore.", "que + personne + verbe"), ("qu'", "C'est la ville <u>qu'</u>il préfère.", "devant une voyelle")])
    ck = [("S'il", ["fait", "fera"], "fait", "beau, je sors."), ("", ["Si il", "S'il"], "S'il", "pleut, je reste."), ("Le voisin", ["qui", "que"], "qui", "chante."), ("La ville", ["qui", "que"], "que", "j'aime.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : si, qui, que", "10 min")}
{sub("A", "Lisez : si.", "3 min")}
<table style="margin:0"><tr><th>condition : si + présent</th><th>résultat : présent</th></tr>{si}</table>
{sub("B", "Lisez : qui, que.", "3 min")}
<table style="margin:0">{rel}</table>
<div class="box"><h4>LA RÈGLE</h4><b>si + présent</b> → présent. &nbsp; si + il = <b>s'il</b>.<br><b>qui</b> et <b>que</b> : pour les personnes <b>et</b> les choses.</div>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">S'il fait beau dimanche, je {A("vais à la piscine", "min-width:75mm")} .</p>""",
    18, """<ol><li>A : dites une condition, l'élève invente le résultat.</li>
<li>B : test simple : après <i>qui</i>, un verbe ; après <i>que</i>, une personne.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Si il pleut …</td><td><b>S'il pleut …</b></td></tr>
<tr><td>Un ami que habite à Paris.</td><td><b>Un ami qui habite à Paris.</b></td></tr>
<tr><td>Le film qui j'aime.</td><td><b>Le film que j'aime.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["24.2", "24.3"])}
{sub("A", "Écoutez et répétez. Les lieux.", "2 min", "24.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S242)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "24.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S243)}</div>
<div class="box"><h4>LES SONS</h4><i>qui</i> [ki] · <i>que</i> [kə]. &nbsp;·&nbsp; <i>s'il</i> [sil] : un seul mot à l'oral. &nbsp;·&nbsp; <i>piscine</i> [pisin].</div>""",
    36, """<ol><li>Erreurs : la deuxième vient du portugais. Répétez : <i>un ami <b>qui</b> habite</i>.</li>
<li>4A : piste 24.2. 4B : piste 24.3. Dites <i>qui</i> ou <i>que</i> : l'élève fait une phrase.</li></ol>""")

    ends = ["je vais à la piscine.", "je reste à la maison.", "je mange quelque chose."]
    conds = [("S'il fait chaud,", "a"), ("Si j'ai faim,", "c"), ("Si je suis fatigué,", "b")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("C'est une amie", "qui", "parle portugais."), ("C'est un quartier", "que", "nous aimons."), ("C'est le bus", "qui", "va à la gare."), ("C'est la photo", "que", "je préfère.")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("pleut / S'il / je / chez moi / reste / ,", "S'il pleut, je reste chez moi."), ("un film / j'adore / C'est / que", "C'est un film que j'adore.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("B", "Complétez : qui ou que.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : ensuite, l'élève donne son propre résultat.</li>
<li>B : demandez : <i>après le trou, un verbe ou une personne ?</i></li></ol>""")

    qs = [("S'il fait beau samedi, …", "je vais au parc."), ("S'il pleut, …", "je vais au musée."), ("Si un ami vient chez vous, …", "on va au restaurant."), ("Si vous avez un jour libre, …", "je vais au marché.")]
    qt = "".join(f'<tr><td style="width:40%"><b>{a}</b></td><td>{A(x, "min-width:90mm")}</td></tr>' for a, x in qs)
    dv = [("C'est une personne qui soigne les malades.", "le médecin"), ("C'est un lieu qui a beaucoup de livres.", "la bibliothèque"), ("C'est un objet que vous regardez pour avoir l'heure.", "la montre, le téléphone"), ("C'est un fruit que les singes adorent.", "la banane")]
    dt = "".join(f'<tr><td style="width:66%">{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in dv)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Vos projets. Complétez, puis parlez avec l'enseignant.", "6 min")}
<table class="ck">{qt}</table>
{sub("B", "Devinettes. Devinez, puis inventez deux devinettes.", "6 min")}
<table class="ck">{dt}</table>
<div class="bank">C'est une personne qui … · C'est un lieu qui … · C'est un objet que …</div>""",
    24, """<ol><li>A : demandez : <i>Et si vous êtes fatigué ?</i> Acceptez toute réponse au présent.</li>
<li>B : mimez <i>les singes</i> et <i>soigne</i>.</li></ol>""")

    pc = [("Unité 22", "Je peux donner un conseil."), ("Unité 23", "Je peux parler de mon expérience."),
          ("Unité 24", "Je peux dire ce que je fais si …"), ("Unité 24", "Je peux préciser avec qui et que.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("", "S'il", "fait froid, je prends un manteau."), ("J'ai une voisine", "qui", "est médecin."), ("Voici le livre", "que", "je lis."), ("Si tu", "veux", ", on y va. (vouloir)")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Présentez une personne avec « qui ».</b></p>
<div class="wline"></div>
<p style="margin-top:2mm"><b>3. Votre week-end idéal : écrivez quatre phrases avec « si ».</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit son week-end idéal (devoir 3).</p>""")

    b.extra("Transcriptions", f"""
{sub("24.1", "Des projets (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("24.2", "Les lieux")}
<p>{" · ".join(S242)}</p>
{sub("24.3", "Les phrases")}
<p>{" · ".join(S243)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 24 - Et si")
