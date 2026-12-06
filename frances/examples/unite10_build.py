# Speak! Essentiel A1 - Unité 10 "Les soldes" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 4, Alter Ego 1 dossier 7): clothes, colours, shopping; gender, number and place of adjectives.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 10", audio_json=os.path.join(HERE, "audio_fr-a1-unite-10.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'un pull', 'pull'), ('B', 'une jupe', 'jupe'), ('C', 'une robe', 'robe'), ('D', 'des chaussures', 'chaussures'),
          ('E', 'un manteau', 'manteau'), ('F', 'un tee-shirt', 'tee-shirt'), ('G', 'une chemise', 'chemise'), ('H', 'un pantalon', 'pantalon')]

SCRIPT = [("Narratrice", "Dialogue un."), ("Vendeuse", "Bonjour, madame ! Vous cherchez quelque chose ?"), ("Camila", "Oui, je cherche une robe."),
          ("Vendeuse", "Il y a des robes rouges, bleues et noires."), ("Camila", "Une robe noire, s'il vous plaît. C'est combien ?"),
          ("Vendeuse", "Trente euros, avec les soldes."), ("Camila", "Super ! Je prends la robe noire."),
          ("Narratrice", "Dialogue deux."), ("Nadia", "Camila, regarde ! Un pull vert !"), ("Camila", "Vert ? Non, je n'aime pas le vert. J'aime le bleu."),
          ("Nadia", "Et les chaussures blanches ?"), ("Camila", "Elles sont jolies ! Mais c'est cinquante euros. C'est cher !"),
          ("Narratrice", "Dialogue trois."), ("Hugo", "Camila, qu'est-ce que tu achètes aux soldes ?"), ("Camila", "Une robe noire et un pull bleu. Et toi ?"),
          ("Hugo", "Moi, un tee-shirt blanc et un petit sac."), ("Camila", "Un petit sac ? Super !")]
S102 = ["des chaussures", "une chemise", "une jupe", "un manteau", "un pantalon", "un pull", "une robe", "un tee-shirt"]
S103 = ["un pull noir … une robe noire", "un tee-shirt blanc … des chaussures blanches", "un petit sac … une petite robe",
        "Je cherche une robe.", "C'est combien ?", "Je prends la robe noire.", "C'est cher !"]
COLORS = [("noir", "#1f2528", "#fff"), ("blanc", "#ffffff", "#1f2528"), ("rouge", "#c62828", "#fff"), ("bleu", "#1e5aa8", "#fff"),
          ("vert", "#2e7d32", "#fff"), ("gris", "#8a8f93", "#fff"), ("jaune", "#f2c230", "#1f2528"), ("rose", "#f2a0b8", "#1f2528")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Page 1
    cover = cover_html(T, "NIVEAU A1 · UNITÉ 10", "Les soldes", "Les vêtements et les couleurs",
                       [("VOUS POUVEZ", "acheter un vêtement et dire la couleur"),
                        ("LANGUE", "une robe noire · des chaussures blanches · un petit sac · Je cherche … · Je prends …"),
                        ("PRONONCIATION", "masculin / féminin : vert / verte, blanc / blanche")])
    sw = "".join(f'<td style="width:12.5%;text-align:center"><div style="height:9mm;border:1px solid #cbd3d6;border-radius:2mm;background:{bg}"></div>'
                 f'{A(n, "min-width:16mm")}</td>' for n, bg, _ in COLORS)
    b.page(f"""{sec(1, "Échauffement : les vêtements", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "10.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Les couleurs. Écrivez : blanc, bleu, gris, jaune, noir, rose, rouge, vert.", "3 min")}
<table class="ck"><tr>{sw}</tr></table>""",
    30, """<ol><li>A : piste 10.2. Montrez chaque photo ; l'élève répète et écrit le mot avec l'article. Révision de l'unité 08 : <i>C'est combien ? Un pull, vingt euros !</i></li>
<li>B : dites les couleurs au masculin. Puis montrez des objets de la salle (ou de l'écran) : <i>De quelle couleur est …?</i> Le féminin des couleurs est à la page 3.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 vêtements avec photos · 8 couleurs</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Les soldes : dans un magasin, avec Nadia, avec Hugo</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>L'adjectif : masculin / féminin, singulier / pluriel, place</td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les vêtements · masculin / féminin à l'oral</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Accord, ordre des mots, relier</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Aux soldes avec 50 € · Qu'est-ce que vous portez ?</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : acheter un vêtement. Trois nouveautés : les vêtements ; l'accord de l'adjectif (couleur) avec le nom (+ <b>e</b> au féminin, + <b>s</b> au pluriel) ; la place : la couleur <b>après</b> le nom, mais <i>petit, grand, joli</i> <b>avant</b>. Formules : <i>Je cherche …</i>, <i>Je prends …</i>, <i>C'est cher !</i> (et <i>C'est combien ?</i> de l'unité 08). Début du Bloc 2.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Janvier à Lyon : les soldes ! Dans un magasin, Camila cherche une robe et prend une robe noire, à 30 €. Avec Nadia, elle regarde un pull vert (non, elle n'aime pas le vert) et des chaussures blanches (jolies, mais 50 €, c'est cher). Le soir, Hugo raconte ses achats : un tee-shirt blanc et un petit sac.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>une robe noir</i> ✗ → <b>une robe noire</b> (comme « preta » : l'accord existe aussi en portugais, mais à l'oral on ne l'entend pas toujours en français). &nbsp;·&nbsp; <i>des chaussures blanc</i> ✗ → <b>blanches</b>. &nbsp;·&nbsp; <i>un rouge pull</i> ✗ → <b>un pull rouge</b>. &nbsp;·&nbsp; <i>une robe petite</i> → plus naturel : <b>une petite robe</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 10.1 Trois dialogues (lent et naturel) · Piste 10.2 Les vêtements · Piste 10.3 Les phrases</div>""")

    # Page 2
    fc = [("Camila cherche", "une robe"), ("La couleur", "noire"), ("Le prix", "30 €")]
    ft = "".join(f'<tr><td style="width:40%"><b>{k}</b></td><td>{A(v, "min-width:35mm")}</td></tr>' for k, v in fc)
    gp = [("Oui, je cherche une", "robe", "."), ("Une robe", "noire", ", s'il vous plaît."), ("Non, je n'aime pas le", "vert", "."),
          ("Et les chaussures", "blanches", " ?"), ("Moi, un tee-shirt", "blanc", "…"), ("… et un", "petit", " sac.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : les soldes", "10 min")}
<p>Janvier à Lyon : c'est les soldes ! Camila fait les magasins.</p>
{audiocard(["10.1 · SLOW", "10.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "10.1 · SLOW")}
<table class="ck" style="width:65%">{ft}</table>
{sub("B", "Écoutez les trois dialogues. Complétez.", "5 min", "10.1 · NATURAL")}
<div class="bank">blanc · blanches · noire · petit · robe · vert</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois. <i>Vous cherchez quelque chose ?</i> = la question de tous les vendeurs.</li>
<li>B : version <b>naturelle</b>, les trois dialogues. Faites remarquer : <i>une robe noir<b>e</b></i>, <i>des chaussures blanch<b>es</b></i>, <i>un tee-shirt blanc</i>.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    # Page 3 (explanation first: 3A explanation, 3B check, 3C practice)
    ag = [("noir", "noire", "noirs", "noires"), ("bleu", "bleue", "bleus", "bleues"), ("vert", "verte", "verts", "vertes"),
          ("blanc", "<b>blanche</b>", "blancs", "<b>blanches</b>"), ("rouge", "rouge", "rouges", "rouges")]
    ta = "".join(f"<tr><td>{a}</td><td>{b_}</td><td>{c}</td><td>{d}</td></tr>" for a, b_, c, d in ag)
    pl = [("après le nom", "une robe <b>rouge</b> · un pull <b>noir</b>"), ("avant le nom", "un <b>petit</b> sac · une <b>grande</b> robe · une <b>jolie</b> jupe")]
    tp = "".join(f"<tr><td class='small'>{a}</td><td>{e}</td></tr>" for a, e in pl)
    ck = [("une robe", ["noir", "noire"], "noire", ""), ("des chaussures", ["blanches", "blanc"], "blanches", ""),
          ("un pull", ["bleu", "bleue"], "bleu", ""), ("un", ["petit sac", "sac petit"], "petit sac", "")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : l'adjectif (accord et place)", "10 min")}
{sub("A", "Lisez.", "4 min")}
<div class="two"><div><table style="margin:0"><tr><th>un pull</th><th>une robe</th><th>des pulls</th><th>des robes</th></tr>{ta}</table></div>
<div><table style="margin:0"><tr><th colspan="2">la place de l'adjectif</th></tr>{tp}</table></div></div>
<div class="box"><h4>LA RÈGLE</h4>L'adjectif change avec le nom : féminin <b>+ e</b> (noir → noir<b>e</b>), pluriel <b>+ s</b> (noir → noir<b>s</b>). Adjectif en <b>-e</b> : pas de changement au féminin (rouge, jaune, rose). Attention : blanc → <b>blanche</b>. &nbsp;·&nbsp; La couleur est <b>après</b> le nom ; <b>petit, grand, joli</b> sont <b>avant</b>. &nbsp;·&nbsp; Formules : <b>Je cherche</b> une robe. <b>Je prends</b> la robe noire.</div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Et vous ? Écrivez.", "3 min")}
<p style="line-height:2.2">Aujourd'hui, je porte un / une {A("pantalon noir, chemise blanche…", "min-width:62mm")} . <br>J'aime le {A("bleu…", "min-width:25mm")} . Je n'aime pas le {A("jaune…", "min-width:25mm")} .</p>""",
    30, """<ol><li>A : lisez les tableaux avec l'élève. Au pluriel, le <b>s</b> ne s'entend pas : <i>noirs = noir</i>. Au féminin, on entend la consonne finale : <i>vert / verte</i>, <i>petit / petite</i>.</li>
<li>B : l'élève lit le groupe complet à voix haute.</li>
<li>C : <i>je porte</i> = « estou usando / visto » : donnez-le comme formule. Les couleurs comme noms : <i>le bleu, le vert</i> (masculin).</li></ol>""")

    # Page 4
    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>une robe noir</td><td><b>une robe noire</b></td></tr>
<tr><td>des chaussures blanc</td><td><b>des chaussures blanches</b></td></tr>
<tr><td>un rouge pull</td><td><b>un pull rouge</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["10.2", "10.3"])}
{sub("A", "Écoutez et répétez. Les vêtements.", "2 min", "10.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S102)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "10.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S103)}</div>
<div class="box"><h4>LES SONS</h4><i>noir / noire</i> : même son [nwaʁ]. &nbsp;·&nbsp; <i>ver<b>t</b> / ver<b>te</b></i> [vɛʁ] / [vɛʁt] ; <i>peti<b>t</b> / peti<b>te</b></i> [pəti] / [pətit] : au féminin, on entend la consonne. &nbsp;·&nbsp; <i>blan<b>c</b></i> [blɑ̃] / <i>blan<b>che</b></i> [blɑ̃ʃ]. &nbsp;·&nbsp; <i>pull</i> [pyl] : le son [y], comme <i>du</i> (unité 07).</div>""",
    36, """<ol><li>Erreurs : la place de la couleur est la même qu'en portugais (« um pulôver vermelho ») ; l'erreur vient souvent de l'anglais.</li>
<li>4A : piste 10.2. 4B : piste 10.3. Faites répéter les paires <i>vert / verte, petit / petite, blanc / blanche</i> : l'élève doit entendre la différence.</li></ol>""")

    # Page 5
    ac = [("un pantalon", "noir", "noir"), ("une chemise", "blanc", "blanche"), ("des chaussures", "vert", "vertes"),
          ("une jupe", "gris", "grise"), ("des pulls", "bleu", "bleus"), ("un manteau", "rouge", "rouge")]
    al = [f'<li value="{i+1}">{n} <span class="small">({b_})</span> {A(f, "min-width:22mm")}</li>' for i, (n, b_, f) in enumerate(ac)]
    od = [("robe · une · rouge", "une robe rouge"), ("sac · un · petit", "un petit sac"), ("chaussures · noires · des", "des chaussures noires"), ("jupe · jolie · une", "une jolie jupe")]
    ol = [f'<li value="{i+1}">{a} → {A(x, "min-width:40mm")}</li>' for i, (a, x) in enumerate(od)]
    mt = [("Vous cherchez quelque chose ?", "c", "Bleu, s'il vous plaît."), ("Quelle couleur ?", "a", "Oui, je prends le pull bleu."),
          ("C'est combien ?", "d", "Oui, je cherche un pull."), ("Vous prenez le pull ?", "b", "Vingt-cinq euros.")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Écrivez la couleur avec la bonne forme.", "3 min")}
{twocol(al, 4)}
{sub("B", "Mettez les mots dans l'ordre.", "2 min")}
{twocol(ol, 3)}
{sub("C", "Reliez.", "3 min")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A : en 6, <i>rouge</i> ne change pas. En 4, <i>grise</i> : on entend le [z]. B : la couleur après, <i>petit / joli</i> avant.</li>
<li>C : lisez les paires à voix haute : ce sont les phrases du jeu de rôle de la page 6.</li></ol>""")

    # Page 6
    shop = [("une robe rouge", "25 €"), ("un pull gris", "20 €"), ("une chemise blanche", "15 €"), ("des chaussures noires", "40 €"),
            ("un manteau bleu", "60 €"), ("un tee-shirt vert", "8 €")]
    sh = "".join(f"<tr><td>{p}</td><td><b>{v}</b></td></tr>" for p, v in shop)
    lst = "".join(f'<tr><td style="width:65%"><div class="wline"></div></td><td><div class="wline"></div></td></tr>' for _ in range(3))
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Aux soldes ! Vous avez 50 €. L'enseignant est le vendeur. Achetez des vêtements.", "6 min")}
<div class="two"><div><table style="margin:0"><tr><th colspan="2">SOLDES – 50 %</th></tr>{sh}</table></div>
<div><table style="margin:0"><tr><th>J'achète …</th><th>Prix</th></tr>{lst}<tr><td><b>Total</b></td><td><div class="wline"></div></td></tr></table></div></div>
<div class="msg"><b>Vendeur :</b> Bonjour ! Vous cherchez quelque chose ?<br><b>Client :</b> Oui, je cherche un pull.<br><b>Vendeur :</b> Il y a un pull gris, à vingt euros.<br><b>Client :</b> Je prends le pull gris, s'il vous plaît.</div>
{sub("B", "Qu'est-ce que vous portez aujourd'hui ? Et l'enseignant ? Dites et écrivez.", "6 min")}
<p style="line-height:2.2">Je porte {A("un pantalon noir et un pull bleu…", "min-width:70mm")} .<br>L'enseignant(e) porte {A("une chemise blanche…", "min-width:62mm")} .</p>""",
    28, """<ol><li>A : l'enseignant est le vendeur. L'élève achète un ou deux vêtements sans dépasser 50 € et écrit le total. Exemple : <i>une robe rouge, 25 € + une chemise blanche, 15 € = 40 €.</i></li>
<li>B : l'élève décrit ses vêtements, puis ceux de l'enseignant. Vérifiez l'accord : <i>une chemise blanch<b>e</b></i>.</li></ol>""")

    # Page 7
    pc = [("Unité 07", "Je peux dire ce que je mange et bois."), ("Unité 08", "Je peux acheter au marché et demander un prix."),
          ("Unité 10", "Je peux dire les vêtements et les couleurs."), ("Unité 10", "Je peux acheter un vêtement (Je cherche … Je prends …).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("une robe", "blanc", "blanche"), ("des pulls", "noir", "noirs"), ("une jupe", "vert", "verte"), ("un pantalon", "gris", "gris")]
    hl = [f'<li value="{i+1}">{n} <span class="small">({b_})</span> {A(f, "min-width:20mm")}</li>' for i, (n, b_, f) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Écrivez la couleur avec la bonne forme.</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Vos vêtements préférés : écrivez trois phrases.</b> J'aime … Je porte …</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Aux soldes, qu'est-ce que vous achetez ?</b> J'achète un / une … C'est …</p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit ses phrases (devoir 2) ; corrigez l'accord des couleurs. Dans l'unité 11 : les projets, <i>Ce week-end</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("10.1", "Les soldes (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("10.2", "Les vêtements")}
<p>{" · ".join(S102)}</p>
{sub("10.3", "Les phrases")}
<p>{" · ".join(S103)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 10 - Les soldes")
