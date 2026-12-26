# Speak! Essentiel A1 - Unité 28 "Au restaurant" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Bloc 4: commander un repas, demander l'addition; je voudrais / je prends; prendre.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 28", audio_json=os.path.join(HERE, "audio_fr-a1-unite-28.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'la salade', 'salade'), ('B', 'les pâtes', 'pâtes'), ('C', 'les sushis', 'sushis'), ('D', 'le gâteau au chocolat', 'gâteau au chocolat'),
          ('E', 'la soupe', 'soupe'), ('F', 'la pizza', 'pizza'), ('G', 'la glace', 'glace'), ('H', 'le poulet', 'poulet')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a1-unite-28"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["28.1 Dialogue"].split("\n")]
S282 = [l.split(": ", 1)[1] for l in RD["28.2 Les plats"].split("\n")]
S283 = [l.split(": ", 1)[1] for l in RD["28.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 28", "Au restaurant", "Commander un repas",
                       [("VOUS POUVEZ", "commander un repas et demander l'addition"),
                        ("LANGUE", "je voudrais · je prends · vous prenez"),
                        ("PRONONCIATION", "je prends × vous prenez")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Mon plat préféré : …", "la pizza"), ("Mon dessert préféré : …", "la glace"), ("Comme boisson : …", "de l'eau")])
    b.page(f"""{sec(1, "Échauffement : les plats", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "28.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 28.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 7 : <i>Vous mangez du poisson ?</i></li>
<li>B : acceptez tous les plats, brésiliens ou internationaux.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 plats avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Au restaurant</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>je voudrais</i> · <i>prendre</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les plats · les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Commander</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Jeu de rôle avec une carte</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : commander un repas. Deux outils : <i>je voudrais</i> et <i>je prends</i>. Le vocabulaire des aliments revient de l'unité 7.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Samedi soir, Camila et Nadia dînent au restaurant. Un serveur les accueille, prend la commande et apporte l'addition.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« eu quero » → <b>je voudrais</b> (plus poli que <i>je veux</i>). &nbsp;·&nbsp; « a conta » → <b>l'addition</b>. &nbsp;·&nbsp; <i>une entrée</i> = o prato de entrada, avant le plat.</div>
<div class="box"><h4>AUDIO</h4>Piste 28.1 Trois dialogues (lent et naturel) · Piste 28.2 Les plats · Piste 28.3 Les phrases</div>""")

    q = [("Camila et Nadia sont …", "deux"), ("Le serveur donne …", "la carte"), ("Comme boisson : de …", "l'eau")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Vous avez", "choisi", " ?"), ("Je", "voudrais", " une salade."), ("Moi, je", "prends", " la soupe."),
          ("Vous", "prenez", " un dessert ?"), ("L'", "addition", ", s'il vous plaît."), ("Ça", "fait", " trente-huit euros.")]
    gl = [f'<li value="{i+1}">{a}{"" if a.endswith(chr(39)) else " "}{A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : au restaurant", "10 min")}
<p>Camila et Nadia dînent ensemble.</p>
{audiocard(["28.1 · SLOW", "28.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1 et la fin du 2. Complétez.", "3 min", "28.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "28.1 · NATURAL")}
<div class="bank">addition · choisi · fait · prenez · prends · voudrais</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogues 1 et 2.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis le serveur.</li></ol>""")

    si = "".join(f"<tr><td style='width:55mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in
                 [("je voudrais + plat", "<b>Je voudrais</b> une salade. (poli)"), ("je prends + plat", "<b>Je prends</b> la soupe."), ("pour moi + plat", "<b>Pour moi</b>, un café.")])
    tm = "".join(f"<tr><td style='width:30mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in
                 [("je", "prend<b>s</b>"), ("tu", "prend<b>s</b>"), ("il / elle", "prend"), ("vous", "pre<b>nez</b>")])
    ck = [("Je", ["prends", "prenez"], "prends", "une pizza."), ("Vous", ["prends", "prenez"], "prenez", "un café ?"), ("Elle", ["prend", "prends"], "prend", "des sushis."), ("Tu", ["prend", "prends"], "prends", "une glace ?")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : commander", "10 min")}
{sub("A", "Lisez : trois façons de commander.", "3 min")}
<table style="margin:0">{si}</table>
<div class="box"><h4>LA CARTE</h4>une <b>entrée</b> → un <b>plat</b> → un <b>dessert</b> &nbsp;·&nbsp; une <b>boisson</b> &nbsp;·&nbsp; l'<b>addition</b></div>
{sub("B", "Lisez : le verbe prendre.", "3 min")}
<table style="margin:0">{tm}</table>
<div class="box"><h4>LA RÈGLE</h4><i>Je prends, tu prends, il prend</i> : même son [prɑ̃]. &nbsp; <i>Vous prenez</i> [prəne].</div>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">Au restaurant, je prends {A("une pizza et de l'eau", "min-width:80mm")} .</p>""",
    18, """<ol><li>A : dites un plat ; l'élève commande avec <i>je voudrais</i>, puis <i>je prends</i>.</li>
<li>B : écoutez bien la différence [prɑ̃] / [prəne].</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je veux un café.</td><td><b>Je voudrais un café, s'il vous plaît.</b></td></tr>
<tr><td>Vous prendez ?</td><td><b>Vous prenez ?</b></td></tr>
<tr><td>Le compte, s'il vous plaît.</td><td><b>L'addition, s'il vous plaît.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["28.2", "28.3"])}
{sub("A", "Écoutez et répétez. Les plats.", "2 min", "28.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S282)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "28.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S283)}</div>
<div class="box"><h4>LES SONS</h4><i>je voudrais</i> [ʒəvudʁɛ] · <i>l'addition</i> [ladisjɔ̃] · <i>le dessert</i> [desɛʁ] (≠ <i>le désert</i> [dezɛʁ]).</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 28.2. 4B : piste 28.3. Répétez avec un ton poli.</li></ol>""")

    ends = ["Nous sommes deux.", "De l'eau, s'il vous plaît.", "Oui, je prends une glace."]
    conds = [("Vous prenez un dessert ?", "c"), ("Vous êtes combien ?", "a"), ("Et comme boisson ?", "b")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("Je", "voudrais", "une salade, s'il vous plaît. (poli)"), ("Nadia", "prend", "les pâtes. (prendre)"), ("Vous", "prenez", "une entrée ? (prendre)"), ("Pour", "moi", ", le poulet.")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("voudrais / une / Je / pizza", "Je voudrais une pizza."), ("plaît / L' / s'il / addition / , / vous", "L'addition, s'il vous plaît.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("B", "Complétez.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : ensuite, posez les trois questions ; l'élève répond librement.</li>
<li>B : l'élève lit les phrases à voix haute.</li></ol>""")

    carte = "".join(f"<tr><td style='width:28mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in
                    [("Entrées", "la salade 6 € · la soupe 5 €"), ("Plats", "le poulet 14 € · les pâtes 12 € · la pizza 11 € · les sushis 16 €"),
                     ("Desserts", "la glace 5 € · le gâteau au chocolat 6 €"), ("Boissons", "l'eau 2 € · le jus d'orange 4 € · le café 2 €")])
    qs = [("Bonsoir ! Vous êtes combien ?", "Nous sommes deux."), ("Vous avez choisi ?", "Oui, je voudrais une soupe."), ("Et comme plat ?", "Je prends le poulet."), ("Et comme boisson ?", "De l'eau, s'il vous plaît.")]
    qt = "".join(f'<tr><td style="width:40%"><b>{a}</b></td><td>{A(x, "min-width:90mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Lisez la carte. Préparez votre commande.", "5 min")}
<table style="margin:0">{carte}</table>
<table class="ck">{qt}</table>
{sub("B", "Jeu de rôle : au restaurant. Demandez l'addition. Ça fait combien ?", "7 min")}
<div class="bank">Je voudrais … · Je prends … · Pour moi … · L'addition, s'il vous plaît.</div>
<p>Total : {A("réponse libre (ex. : 21 €)", "min-width:60mm")}</p>""",
    24, """<ol><li>A : l'élève note sa commande.</li>
<li>B : vous êtes le serveur ; l'élève commande sans lire. Puis changez de rôle.</li></ol>""")

    pc = [("Unité 28", "Je peux commander un repas."), ("Unité 28", "Je peux choisir une boisson."),
          ("Unité 28", "Je peux demander l'addition.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Je", "voudrais", "un café, s'il vous plaît. (poli)"), ("Tu", "prends", "un dessert ? (prendre)"), ("Vous", "prenez", "la carte. (prendre)"), ("Merci ! L'", "addition", ", s'il vous plaît.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Vous êtes au restaurant. Écrivez votre commande : entrée, plat, dessert et boisson.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Écrivez deux phrases pour demander quelque chose poliment.</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (unité 29, <i>C'est où ?</i>) : commencez par la commande du devoir 2.</p>""")

    b.extra("Transcriptions", f"""
{sub("28.1", "Au restaurant (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("28.2", "Les plats")}
<p>{" · ".join(S282)}</p>
{sub("28.3", "Les phrases")}
<p>{" · ".join(S283)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 28 - Au restaurant")
