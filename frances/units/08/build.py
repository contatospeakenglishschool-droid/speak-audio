# Speak! Essentiel A1 - Unité 08 "Combien ?" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 3, Alter Ego 1 dossier 7): at the market, quantities, prices; un kilo de, une bouteille de, beaucoup de; the pronoun en (receptive chunk).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 08", audio_json=os.path.join(HERE, "audio_fr-a1-unite-08.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'un paquet de pâtes', 'pâtes'), ('B', 'un kilo de tomates', 'tomates'), ('C', 'des pommes', 'pommes'), ('D', 'une baguette', 'baguette'),
          ('E', 'du lait', 'lait'), ('F', 'un pot de confiture', 'confiture'), ('G', "une bouteille d'eau", 'eau'), ('H', 'des œufs', 'œufs')]

SCRIPT = [("Narratrice", "Dialogue un."), ("Vendeur", "Bonjour, madame ! Vous désirez ?"), ("Camila", "Bonjour ! Je voudrais des tomates, s'il vous plaît."),
          ("Vendeur", "Vous en voulez combien ?"), ("Camila", "Un kilo."), ("Vendeur", "Et avec ça ?"), ("Camila", "Des pommes. C'est combien, le kilo ?"),
          ("Vendeur", "Trois euros le kilo."), ("Camila", "Un kilo, s'il vous plaît. Ça fait combien ?"), ("Vendeur", "Ça fait cinq euros cinquante."),
          ("Narratrice", "Dialogue deux."), ("Hugo", "Camila, pour la fête de Nadia, qu'est-ce qu'il y a dans le sac ?"),
          ("Camila", "Il y a deux bouteilles d'eau, un paquet de pâtes et beaucoup de fromage !"), ("Hugo", "Beaucoup de fromage ? Super !"),
          ("Narratrice", "Dialogue trois."), ("Boulangère", "Bonjour, madame ! Vous désirez ?"), ("Camila", "Deux baguettes, s'il vous plaît. C'est combien ?"),
          ("Boulangère", "Deux euros quarante."), ("Camila", "Voilà. Merci, au revoir !"), ("Boulangère", "Merci, bonne journée !")]
S082 = ["une baguette", "une bouteille d'eau", "un kilo de tomates", "du lait", "des œufs", "un paquet de pâtes", "des pommes", "un pot de confiture"]
S083 = ["C'est combien ?", "Je voudrais un kilo de pommes, s'il vous plaît.", "Vous en voulez combien ?", "Ça fait cinq euros cinquante.", "Deux euros quarante.", "Il y a beaucoup de fromage."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def sp(a):
        return "" if a.endswith("'") else " "

    # Page 1
    cover = cover_html(T, "NIVEAU A1 · UNITÉ 08", "Combien ?", "Au marché et à la boulangerie",
                       [("VOUS POUVEZ", "acheter au marché : demander une quantité et le prix"),
                        ("LANGUE", "un kilo de · une bouteille de · beaucoup de · C'est combien ? · Je voudrais …"),
                        ("PRONONCIATION", "les prix : deux_euros, trois_euros · combien")])
    items = sorted((p[1] for p in PHOTOS), key=bank_key)
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Au marché, j'achète …", "des tomates, des pommes…"), ("À la boulangerie, j'achète …", "une baguette…"), ("Au supermarché, j'achète …", "du lait, des pâtes…")])
    b.page(f"""{sec(1, "Échauffement : les courses", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "08.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(items)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 08.2. Montrez chaque photo ; l'élève répète et écrit le mot. Révision de l'unité 07 : <i>Vous mangez des œufs le matin ? Vous buvez du lait ?</i></li>
<li>B : <i>j'achète</i> = « eu compro » : donnez-le comme formule. L'élève copie des mots de la liste ou demande d'autres mots.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 produits avec photos (quantités)</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Au marché, le sac de la fête, à la boulangerie : trois petits dialogues</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Quantité + <i>de</i> · <i>beaucoup de</i> · les prix</td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les courses · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Quantités, prix en lettres, relier</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Au marché : client et vendeur</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : acheter. Trois nouveautés : quantité + <i>de</i> (<i>un kilo de, une bouteille de, beaucoup de</i>) ; les prix (<i>C'est combien ? Ça fait combien ?</i> avec les nombres de l'unité 03) ; deux formules du commerce : <i>Je voudrais…</i> (poli) et <i>Vous en voulez combien ?</i> (l'élève comprend seulement ; <i>en</i> = « disso », il revient plus tard). Pas d'autres prépositions de lieu ici.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Samedi matin, le marché de la Croix-Rousse (unité 06). Camila achète des tomates et des pommes : ça fait 5,50 €. Pour la fête de Nadia ce soir, Hugo regarde le sac : de l'eau, des pâtes et beaucoup de fromage. Et à la boulangerie, deux baguettes : 2,40 €. Prochaine étape : la Révision 1.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>un kilo des tomates</i> ✗ (« um quilo dos tomates ») → <b>un kilo de tomates</b>. &nbsp;·&nbsp; <i>une bouteille de l'eau</i> ✗ → <b>une bouteille d'eau</b>. &nbsp;·&nbsp; <i>beaucoup du fromage</i> ✗ → <b>beaucoup de fromage</b>. Après une quantité : toujours <b>de / d'</b>. Les prix : 2,40 € = <b>deux euros quarante</b> (on ne dit pas « vírgula »).</div>
<div class="box"><h4>AUDIO</h4>Piste 08.1 Trois dialogues (lent et naturel) · Piste 08.2 Les courses · Piste 08.3 Les phrases</div>""")

    # Page 2
    rc = [("tomates", "1 kg", "2,50 €"), ("pommes", "1 kg", "3,00 €")]
    rt = "".join(f"<tr><td>{p}</td><td>{A(q, 'min-width:16mm')}</td><td>{A(v, 'min-width:18mm')}</td></tr>" for p, q, v in rc)
    gp = [("Vous en voulez", "combien", " ?"), ("Il y a deux", "bouteilles", " d'eau."), ("un paquet", "de", " pâtes"),
          ("et", "beaucoup", " de fromage !"), ("Deux", "baguettes", ", s'il vous plaît."), ("Deux euros", "quarante", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : au marché", "10 min")}
<p>Samedi matin, au marché de la Croix-Rousse. Camila fait les courses.</p>
{audiocard(["08.1 · SLOW", "08.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez le ticket.", "4 min", "08.1 · SLOW")}
<table class="ck" style="width:60%"><tr><th>Produit</th><th>Quantité</th><th>Prix</th></tr>{rt}<tr><td><b>Total</b></td><td></td><td>{A("5,50 €", "min-width:18mm")}</td></tr></table>
{sub("B", "Écoutez les trois dialogues. Complétez.", "4 min", "08.1 · NATURAL")}
<div class="bank">baguettes · beaucoup · bouteilles · combien · de · quarante</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois. L'élève écrit les prix en chiffres. Vérifiez le total : 2,50 + 3,00 = 5,50.</li>
<li>B : version <b>naturelle</b>, les trois dialogues. <i>Vous désirez ?</i> et <i>Et avec ça ?</i> sont les questions de tous les commerçants.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis le vendeur.</li></ol>""")

    # Page 3 (explanation first: 3A explanation, 3B check, 3C practice)
    qt = [("un kilo", "de", "tomates"), ("une bouteille", "d'", "eau"), ("un paquet", "de", "pâtes"), ("un pot", "de", "confiture"), ("beaucoup", "de", "fromage")]
    tq = "".join(f"<tr><td>{q}</td><td><b>{d}</b>{'' if d.endswith(chr(39)) else ' '}{n}</td></tr>" for q, d, n in qt)
    pr = [("1,20 €", "un euro vingt"), ("2,40 €", "deux euros quarante"), ("3,00 €", "trois euros"), ("5,50 €", "cinq euros cinquante")]
    tp = "".join(f"<tr><td>{a}</td><td>{b_}</td></tr>" for a, b_ in pr)
    ck = [("un kilo", ["de", "des"], "de", "tomates"), ("une bouteille", ["d'", "de l'"], "d'", "eau"),
          ("beaucoup", ["de", "du"], "de", "fromage"), ("", ["Combien", "Comment"], "Combien", "ça fait ?")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : les quantités · les prix", "10 min")}
{sub("A", "Lisez.", "4 min")}
<div class="two"><div><table style="margin:0"><tr><th colspan="2">quantité + de</th></tr>{tq}</table></div>
<div><table style="margin:0"><tr><th colspan="2">C'est combien ? · Ça fait combien ?</th></tr>{tp}</table></div></div>
<div class="box"><h4>LA RÈGLE</h4>Après une quantité : <b>de</b> (ou <b>d'</b> + voyelle), jamais <i>du / de la / des</i> : un kilo <b>de</b> tomates, une bouteille <b>d'</b>eau. &nbsp;·&nbsp; <b>Je voudrais</b> … = forme polie pour acheter. &nbsp;·&nbsp; Prix : <b>euros</b> + centimes, sans « vírgula » : 2,40 € = deux euros quarante. &nbsp;·&nbsp; <i>Vous <b>en</b> voulez combien ?</i> = « Quantos (disso) você quer ? » : comprenez seulement.</div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Votre liste de courses. Écrivez.", "3 min")}
<p style="line-height:2.2">Je voudrais un kilo de {A("pommes…", "min-width:40mm")} , une bouteille de {A("lait / d'eau…", "min-width:35mm")} et un paquet de {A("café…", "min-width:30mm")} .</p>""",
    30, """<ol><li>A : lisez les tableaux avec l'élève. Comparez avec l'unité 07 : <i>Je mange <b>des</b> tomates</i> mais <i>un kilo <b>de</b> tomates</i>. Révisez les dizaines (unité 03) avec les prix : vingt, trente, quarante, cinquante.</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : donnez les mots dont l'élève a besoin (<i>un litre de, un morceau de, une boîte de…</i>).</li></ol>""")

    # Page 4
    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>un kilo des tomates</td><td><b>un kilo de tomates</b></td></tr>
<tr><td>une bouteille de l'eau</td><td><b>une bouteille d'eau</b></td></tr>
<tr><td>beaucoup du fromage</td><td><b>beaucoup de fromage</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["08.2", "08.3"])}
{sub("A", "Écoutez et répétez. Les courses.", "2 min", "08.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S082)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "08.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S083)}</div>
<div class="box"><h4>LES SONS</h4>Liaison avec <i>euros</i> : un_euro [ɛ̃nøʁo], deux_euros [døzøʁo], trois_euros [tʁwazøʁo]. &nbsp;·&nbsp; <i>comb<b>ien</b></i> [kɔ̃bjɛ̃] : deux sons nasals. &nbsp;·&nbsp; <i>boutei<b>lle</b></i> : <b>ill</b> = [j], comme <i>travaille</i> (unité 05). &nbsp;·&nbsp; <i>des œufs</i> [dezø] : le <b>f</b> ne se prononce pas au pluriel.</div>""",
    36, """<ol><li>Erreurs : faites dire chaque forme correcte deux fois. Rappel : après une quantité, toujours <i>de</i>.</li>
<li>4A : piste 08.2. 4B : piste 08.3. Faites compter les prix : <i>un euro, deux euros, trois euros…</i> avec la liaison.</li></ol>""")

    # Page 5
    qa = [("kilo", "pommes", "de"), ("bouteille", "lait", "de"), ("paquet", "café", "de"), ("pot", "confiture", "de"), ("bouteille", "eau", "d'"), ("kilo", "tomates", "de")]
    al = [f'<li value="{i+1}">{"une" if q == "bouteille" else "un"} {A(q, "min-width:18mm")} {d}{sp(d)}{n}</li>' for i, (q, n, d) in enumerate(qa)]
    px = [("1,50 €", "un euro cinquante"), ("3,20 €", "trois euros vingt"), ("4,40 €", "quatre euros quarante"), ("10,00 €", "dix euros")]
    pl = [f'<li value="{i+1}">{p} → {A(t, "min-width:45mm")}</li>' for i, (p, t) in enumerate(px)]
    mt = [("Vous désirez ?", "c", "Trois euros le kilo."), ("Vous en voulez combien ?", "d", "C'est tout, merci."),
          ("C'est combien, le kilo ?", "a", "Un kilo de pommes, s'il vous plaît."), ("Et avec ça ?", "b", "Deux kilos.")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez avec kilo, bouteille, paquet ou pot.", "2 min")}
{twocol(al, 4)}
{sub("B", "Écrivez le prix en lettres.", "3 min")}
{twocol(pl, 3)}
{sub("C", "Reliez.", "3 min")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A : plusieurs réponses sont parfois possibles (<i>une bouteille de lait</i> / <i>un paquet de café</i>) ; acceptez ce qui est logique. B : l'élève lit les prix à voix haute avec la liaison.</li>
<li>C : ce sont les phrases du jeu de rôle de la page 6. <i>C'est tout, merci</i> = « só isso, obrigado(a) ».</li></ol>""")

    # Page 6
    board = [("les pommes", "3,00 € le kilo"), ("les tomates", "2,50 € le kilo"), ("les oranges", "2,80 € le kilo"),
             ("les œufs", "2,20 € la boîte de 6"), ("le lait", "1,10 € la bouteille"), ("le fromage", "4,00 € le morceau")]
    bd = "".join(f"<tr><td>{p}</td><td><b>{v}</b></td></tr>" for p, v in board)
    lst = "".join(f'<tr><td style="width:60%"><div class="wline"></div></td><td><div class="wline"></div></td></tr>' for _ in range(3))
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Au marché. Vous êtes le client, l'enseignant est le vendeur. Achetez trois produits.", "6 min")}
<div class="two"><div><table style="margin:0"><tr><th colspan="2">Le marché de la Croix-Rousse</th></tr>{bd}</table></div>
<div><table style="margin:0"><tr><th>Produit</th><th>Prix</th></tr>{lst}<tr><td><b>Ça fait …</b></td><td><div class="wline"></div></td></tr></table></div></div>
<div class="msg"><b>Vendeur :</b> Bonjour ! Vous désirez ?<br><b>Client :</b> Je voudrais un kilo de pommes, s'il vous plaît.<br><b>Vendeur :</b> Et avec ça ?<br><b>Client :</b> … C'est tout, merci. Ça fait combien ?</div>
{sub("B", "Changez de rôle. Vous êtes le vendeur. Dites les prix et le total.", "6 min")}""",
    28, """<ol><li>A : l'enseignant est le vendeur. L'élève achète trois produits, écrit les prix et calcule le total. Exemple : pommes 3,00 + lait 1,10 + fromage 4,00 = <i>huit euros dix</i>.</li>
<li>B : l'enseignant achète deux ou trois produits ; l'élève dit <i>Vous désirez ? Et avec ça ?</i> et le total. Pour finir : <i>Merci, bonne journée !</i></li></ol>""")

    # Page 7
    pc = [("Unité 06", "Je peux dire ce qu'il y a dans mon quartier et où je vais."), ("Unité 07", "Je peux dire ce que je mange et bois (du, de la, des)."),
          ("Unité 08", "Je peux demander une quantité (un kilo de, une bouteille de)."), ("Unité 08", "Je peux demander et dire un prix (C'est combien ?).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("un kilo", "d'", "oranges"), ("une bouteille", "de", "lait"), ("beaucoup", "d'", "eau"), ("un paquet", "de", "café")]
    hl = [f'<li value="{i+1}">{q} {A(d, "min-width:12mm")}{sp(d)}{n}</li>' for i, (q, d, n) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez : de ou d' ?</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Votre liste de courses : écrivez quatre produits avec la quantité.</b></p>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Écrivez les prix en lettres.</b> 2,30 € · 6,50 € · 12,00 €</p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit sa liste de courses (devoir 2). Ensuite : la <b>Révision 1</b> (unités 01 à 08). Réponses du devoir 3 : <i>deux euros trente · six euros cinquante · douze euros</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("08.1", "Au marché et à la boulangerie (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("08.2", "Les courses")}
<p>{" · ".join(S082)}</p>
{sub("08.3", "Les phrases")}
<p>{" · ".join(S083)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 08 - Combien")
