# Speak! Essentiel A1 - Unité 25 "Au grand air" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan: nature, environnement, campagne; plus de / moins de / autant de … que; y (lieu); au, à la, à l', aux.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 25", audio_json=os.path.join(HERE, "audio_fr-a1-unite-25.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 3,6,0,5,1,7,2,4).
PHOTOS = [('A', 'la forêt', 'forêt'), ('B', "l'oiseau", 'oiseau'), ('C', "l'arbre", 'arbre'), ('D', 'la montagne', 'montagne'),
          ('E', 'la campagne', 'campagne'), ('F', 'la rivière', 'rivière'), ('G', 'la fleur', 'fleur'), ('H', 'le lac', 'lac')]

SCRIPT = [('Narratrice', "Dialogue un. Samedi soir."), ('Julien', "Demain, on va à la campagne ?"), ('Camila', "Bonne idée ! Tu y vas souvent ?"), ('Julien', "Oui, j'y vais à vélo."), ('Narratrice', "Dialogue deux. Au bord du lac."), ('Camila', "C'est beau ! Il y a beaucoup d'arbres."), ('Julien', "Oui. Il y a plus d'oiseaux qu'à Paris."), ('Camila', "Et moins de voitures !"), ('Thomas', "Mais il y a autant de monde qu'à Lyon !"), ('Narratrice', "Dialogue trois. Lundi, chez Madame Lefèvre."), ('Madame Lefèvre', "Vous aimez la campagne ?"), ('Camila', "Oui, beaucoup. J'y suis allée dimanche."), ('Madame Lefèvre', "La nature, il faut la protéger."), ('Camila', "Oui ! Moi, je vais au travail à vélo.")]
S252 = ["l'arbre", 'la campagne', 'la fleur', 'la forêt', 'le lac', 'la montagne', "l'oiseau", 'la rivière']
S253 = ["Il y a plus d'arbres.", 'Il y a moins de voitures.', "Il y a autant de monde qu'à Lyon.", "Tu y vas souvent ?", "Oui, j'y vais à vélo.", "J'y suis allée dimanche.", 'Il faut protéger la nature.', 'Bonne idée !']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 25", "Au grand air", "La nature et la campagne",
                       [("VOUS POUVEZ", "parler de la nature et comparer des lieux"),
                        ("LANGUE", "plus de · moins de · autant de · y"),
                        ("PRONONCIATION", "plus de · j'y vais")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Près de chez moi, il y a …", "un parc, une rivière"), ("Dans la nature, j'aime …", "les arbres, les fleurs"), ("Je préfère (la ville / la campagne) …", "la campagne")])
    b.page(f"""{sec(1, "Échauffement : la nature", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "25.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 25.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 24 : <i>S'il fait beau dimanche, qu'est-ce que vous faites ?</i></li>
<li>B : <i>il y a</i> + <i>un / une / des</i> (unité 06).</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de la nature avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Un dimanche à la campagne</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>plus de, moins de, autant de</i> · <i>y</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>La nature · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Comparer · répondre avec <i>y</i></td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Ville ou campagne ? · questions</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : comparer deux lieux. Deux nouveautés : <i>plus / moins / autant de</i> + nom ; <i>y</i> avec <i>aller</i> (surtout <i>j'y vais</i>). <i>J'y suis allée</i> est une formule (réceptive).</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Julien est à Lyon. Dimanche, il va à la campagne, au bord d'un lac, avec Camila et Thomas. Lundi, Camila raconte sa journée à Madame Lefèvre.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« mais árvores » → <b>plus <u>d'</u>arbres</b> (jamais <i>plus des arbres</i>). &nbsp;·&nbsp; « eu vou lá » → <b>j'y vais</b> (<i>y</i> avant le verbe). &nbsp;·&nbsp; <i>à + le</i> → <b>au</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 25.1 Trois dialogues (lent et naturel) · Piste 25.2 La nature · Piste 25.3 Les phrases</div>""")

    q = [("Julien propose d'aller …", "à la campagne"), ("Julien y va …", "à vélo"), ("Camila demande : « Tu y vas … ? »", "souvent")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Il y a beaucoup", "d'", "arbres."), ("Il y a", "plus", " d'oiseaux qu'à Paris."), ("Et", "moins", " de voitures !"),
          ("Il y a", "autant", " de monde qu'à Lyon."), ("J'", "y", " suis allée dimanche."), ("La nature, il faut la", "protéger", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : à la campagne", "10 min")}
<p>Que faire dimanche ?</p>
{audiocard(["25.1 · SLOW", "25.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "25.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "25.1 · NATURAL")}
<div class="bank">autant · d' · moins · plus · protéger · y</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    si = "".join(f"<tr><td style='width:26mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in [("+ plus de", "À la campagne, il y a <b>plus d'</b>arbres <b>qu'</b>en ville."), ("− moins de", "Il y a <b>moins de</b> voitures <b>qu'</b>en ville."), ("= autant de", "Il y a <b>autant de</b> fleurs <b>que</b> dans un jardin.")])
    rel = "".join(f"<tr><td><b>{a}</b></td><td><b>{v}</b></td></tr>" for a, v in
                  [("Tu vas à la campagne ?", "Oui, j'y vais."), ("Vous allez au lac ?", "Oui, nous y allons."), ("Camila va à la forêt ?", "Non, elle n'y va pas.")])
    ck = [("Plus", ["de", "des"], "de", "fleurs."), ("Autant", ["de", "d'"], "d'", "oiseaux."), ("Je vais", ["au", "à le"], "au", "lac."), ("", ["J'y vais", "Je vais y"], "J'y vais", "lundi.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : comparer, y", "10 min")}
{sub("A", "Lisez : comparer des quantités.", "3 min")}
<table style="margin:0">{si}</table>
{sub("B", "Lisez : y (= à ce lieu).", "3 min")}
<table style="margin:0">{rel}</table>
<div class="box"><h4>LA RÈGLE</h4><b>plus / moins / autant + de (d')</b> + nom + <b>que (qu')</b>.<br><b>y</b> = un lieu ; <b>avant</b> le verbe. &nbsp; à + le = <b>au</b> · à + les = <b>aux</b> · <b>à la</b> · <b>à l'</b></div>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">Dans ma ville, il y a plus de {A("voitures que de vélos", "min-width:75mm")} .</p>""",
    18, """<ol><li>A : montrez avec les mains : +, −, =.</li>
<li>B : demandez : <i>Vous allez au travail à pied ?</i> L'élève répond avec <i>j'y vais</i>.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Plus des arbres.</td><td><b>Plus d'arbres.</b></td></tr>
<tr><td>Je vais y.</td><td><b>J'y vais.</b></td></tr>
<tr><td>Je vais à le lac.</td><td><b>Je vais au lac.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["25.2", "25.3"])}
{sub("A", "Écoutez et répétez. La nature.", "2 min", "25.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S252)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "25.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S253)}</div>
<div class="box"><h4>LES SONS</h4><i>j'y vais</i> [ʒivɛ] : un seul bloc. &nbsp;·&nbsp; <i>oiseau</i> [wazo]. &nbsp;·&nbsp; <i>campagne</i> [kɑ̃paɲ].</div>""",
    36, """<ol><li>Erreurs : les trois viennent du portugais. Répétez la phrase correcte deux fois.</li>
<li>4A : piste 25.2. 4B : piste 25.3. Dites un lieu : l'élève répond <i>j'y vais</i>.</li></ol>""")

    ends = ["j'y vais à pied.", "il y a plus d'arbres.", "il y a moins de bruit."]
    conds = [("Dans la forêt,", "b"), ("Le parc est près ;", "a"), ("La nuit, à la campagne,", "c")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("À la montagne, il y a", "moins", "de voitures. (−)"), ("Au parc, il y a", "plus", "de fleurs. (+)"), ("Ici, il y a", "autant", "d'arbres que là-bas. (=)"), ("– Tu vas au lac ? – Oui, j'", "y", "vais.")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("vais / J' / à vélo / y", "J'y vais à vélo."), ("plus / qu'en ville / d'oiseaux / Il y a", "Il y a plus d'oiseaux qu'en ville.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("B", "Complétez : plus, moins, autant, y.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : ensuite, cachez la colonne de droite : l'élève invente une fin.</li>
<li>B : demandez : <i>plus, moins ou égal ?</i></li></ol>""")

    qs = [("Les arbres : ville < campagne", "Il y a plus d'arbres à la campagne."), ("Les voitures : campagne < ville", "Il y a moins de voitures à la campagne."), ("Les cafés : ville > campagne", "Il y a plus de cafés en ville."), ("Les fleurs : parc = jardin", "Il y a autant de fleurs au parc qu'au jardin.")]
    qt = "".join(f'<tr><td style="width:40%"><b>{a}</b></td><td>{A(x, "min-width:90mm")}</td></tr>' for a, x in qs)
    dv = [("Vous allez souvent à la campagne ?", "Oui, j'y vais souvent."), ("Vous allez au parc le dimanche ?", "Non, je n'y vais pas."), ("Comment allez-vous au travail ?", "J'y vais en bus."), ("Vous préférez la mer ou la montagne ?", "Je préfère la mer.")]
    dt = "".join(f'<tr><td style="width:55%">{a}</td><td>{A(x, "min-width:60mm")}</td></tr>' for a, x in dv)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Ville ou campagne ? Comparez.", "6 min")}
<table class="ck">{qt}</table>
{sub("B", "Répondez, puis posez les questions à l'enseignant.", "6 min")}
<table class="ck">{dt}</table>
<div class="bank">J'y vais … · Je n'y vais pas. · à pied · à vélo · en bus · en voiture</div>""",
    24, """<ol><li>A : <i>&lt;</i> = moins que, <i>&gt;</i> = plus que. Puis : <i>Et dans votre ville ?</i></li>
<li>B : acceptez toute réponse ; corrigez seulement la place de <i>y</i>.</li></ol>""")

    pc = [("Unité 23", "Je peux parler de mon expérience."), ("Unité 24", "Je peux dire ce que je fais si …"),
          ("Unité 25", "Je peux comparer deux lieux."), ("Unité 25", "Je peux répondre avec « y ».")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Il y a plus", "de", "vélos."), ("Il y a autant", "d'", "arbres."), ("Nous allons", "à la", "montagne."), ("– Vous allez au musée ? – Oui, j'", "y", "vais.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Votre lieu préféré dans la nature : où est-ce ? Vous y allez quand ?</b></p>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Comparez votre ville et la campagne : écrivez trois phrases.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit ses comparaisons (devoir 3).</p>""")

    b.extra("Transcriptions", f"""
{sub("25.1", "À la campagne (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("25.2", "La nature")}
<p>{" · ".join(S252)}</p>
{sub("25.3", "Les phrases")}
<p>{" · ".join(S253)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 25 - Au grand air")
