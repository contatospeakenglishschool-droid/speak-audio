# Speak! Essentiel A1 - Unité 07 "Qu'est-ce qu'on mange ?" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 3, Alter Ego 1 dossier 6): food, meals; singular and plural of nouns; partitive articles du / de la / des; pas de.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 07", audio_json=os.path.join(HERE, "audio_fr-a1-unite-07.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key ignores du / de la / de l' / des), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'du pain', 'pain'), ('B', 'du fromage', 'fromage'), ('C', 'du poisson', 'poisson'), ('D', 'du café', 'café'),
          ('E', 'des fruits', 'fruits'), ('F', 'de la viande', 'viande'), ('G', "de l'eau", 'eau'), ('H', 'des légumes', 'légumes')]

SCRIPT = [("Narratrice", "Dialogue un."), ("Thomas", "Camila, qu'est-ce qu'on mange à midi ?"),
          ("Camila", "Moi, je mange du pain et du fromage. Et toi ?"), ("Thomas", "Moi, je mange de la viande et des légumes."),
          ("Camila", "Et tu bois du vin ?"), ("Thomas", "Non ! À midi, je bois de l'eau."),
          ("Narratrice", "Dialogue deux."), ("Camila", "Hugo, le matin, qu'est-ce que tu manges ?"), ("Hugo", "Du pain et des fruits. Et je bois du café."),
          ("Camila", "Tu manges de la viande ?"), ("Hugo", "Non, je ne mange pas de viande. Je suis végétarien."),
          ("Narratrice", "Dialogue trois."), ("Madame Lefèvre", "Camila, vous aimez le poisson ?"), ("Camila", "Oui, j'adore le poisson !"),
          ("Madame Lefèvre", "Ce soir, il y a du poisson et des légumes. Bon appétit !"), ("Camila", "Merci, madame ! Bon appétit !")]
S072 = ["du café", "de l'eau", "du fromage", "des fruits", "des légumes", "du pain", "du poisson", "de la viande"]
S073 = ["Qu'est-ce qu'on mange ?", "Je mange du pain et du fromage.", "Je bois de l'eau.", "Je ne mange pas de viande.", "J'adore le poisson.", "Bon appétit !"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def tick(yes):
        return R("✓") if (T and yes) else "☐"

    # Page 1
    cover = cover_html(T, "NIVEAU A1 · UNITÉ 07", "Qu'est-ce qu'on mange ?", "Les repas et les aliments",
                       [("VOUS POUVEZ", "dire ce que vous mangez et buvez, et ce que vous ne mangez pas"),
                        ("LANGUE", "du pain · de la viande · de l'eau · des fruits · je ne mange pas de …"),
                        ("PRONONCIATION", "du / de · pain, poisson · le s du pluriel")])
    foods = sorted((p[1] for p in PHOTOS), key=bank_key)
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Le matin, je mange …", "du pain, des fruits…"), ("À midi, je mange …", "de la viande, …"), ("Je bois …", "du café, de l'eau…")])
    b.page(f"""{sec(1, "Échauffement : les aliments", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "07.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(foods)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 07.2. Montrez chaque photo et dites le mot avec <i>du, de la, de l'</i> ou <i>des</i> ; l'élève répète et écrit le mot avec le petit mot devant. Révision de l'unité 06 : <i>Il y a une boulangerie dans votre quartier ? Qu'est-ce qu'il y a à la boulangerie ? Du pain !</i></li>
<li>B : l'élève copie les mots de la liste ; ne corrigez pas encore <i>du / de la</i> en détail : la règle est à la page 3.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 aliments et boissons avec photos (du / de la / de l' / des)</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>À midi, le matin, le soir : trois petits dialogues</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>du / de la / de l' / des</i> · <i>pas de</i> · <i>aimer le</i> ≠ <i>manger du</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les aliments · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Partitifs, négation, relier</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Vos repas · un dîner pour un invité</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : parler de ce qu'on mange et boit. Trois nouveautés : les partitifs <i>du / de la / de l' / des</i> (« uma quantidade de », sans équivalent en portugais) ; la négation <i>pas de</i> ; et deux formules : <i>je mange</i> (comme <i>aimer</i>) et <i>je bois</i> (seulement <i>je / tu bois</i> ici, <i>boire</i> complet vient plus tard). <i>le matin, à midi, le soir</i> suffisent pour les repas.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Une journée de Camila à Lyon. À midi, au bureau, Thomas demande : <i>Qu'est-ce qu'on mange ?</i> Camila mange du pain et du fromage, Thomas de la viande et des légumes, et à midi il boit de l'eau. Dans l'immeuble, Hugo raconte son petit-déjeuner : il est végétarien. Le soir, Madame Lefèvre invite Camila à dîner : du poisson et des légumes. Bon appétit !</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>Je mange pain</i> ✗ (« como pão ») → <b>Je mange du pain.</b> &nbsp;·&nbsp; <i>Je ne mange pas de la viande</i> ✗ → <b>pas de viande</b>. &nbsp;·&nbsp; <i>J'aime du café</i> ✗ → <b>J'aime le café</b> : avec <i>aimer / adorer / détester</i>, on garde <i>le / la / les</i> (unité 04). &nbsp;·&nbsp; <i>du</i> [dy] ≠ <i>de</i> [də] : le son [y] n'existe pas en portugais.</div>
<div class="box"><h4>AUDIO</h4>Piste 07.1 Trois dialogues (lent et naturel) · Piste 07.2 Les aliments · Piste 07.3 Les phrases</div>""")

    # Page 2
    who = [("du pain", (1, 0, 1)), ("du fromage", (1, 0, 0)), ("de la viande", (0, 1, 0)), ("des légumes", (0, 1, 0)),
           ("des fruits", (0, 0, 1)), ("du café", (0, 0, 1)), ("de l'eau", (0, 1, 0))]
    wt = "".join(f"<tr><td>{w}</td>" + "".join(f"<td style='text-align:center'>{tick(y)}</td>" for y in ys) + "</tr>" for w, ys in who)
    gp = [("Moi, je mange du pain et", "du", " fromage."), ("Moi, je mange", "de la", " viande et des légumes."), ("À midi, je bois", "de l'", "eau."),
          ("Non, je ne mange pas", "de", " viande."), ("Je suis", "végétarien", "."), ("Ce soir, il y a", "du", " poisson.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : qu'est-ce qu'on mange ?", "10 min")}
<p>Une journée de Camila à Lyon : à midi au bureau, avec Hugo, et le soir chez Madame Lefèvre.</p>
{audiocard(["07.1 · SLOW", "07.1 · NATURAL"])}
{sub("A", "Écoutez les dialogues 1 et 2. Qui mange quoi ? Cochez.", "4 min", "07.1 · SLOW")}
<table class="ck" style="width:70%"><tr><th></th><th>Camila</th><th>Thomas</th><th>Hugo</th></tr>{wt}</table>
{sub("B", "Écoutez les trois dialogues. Complétez.", "4 min", "07.1 · NATURAL")}
<div class="bank">de · de la · de l' · du · du · végétarien</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogues 1 et 2. Camila et Hugo mangent du pain tous les deux. Le vin : Thomas dit non, à midi il boit de l'eau.</li>
<li>B : version <b>naturelle</b>, les trois dialogues. Madame Lefèvre dit <i>vous</i>, comme toujours.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    # Page 3 (explanation first: 3A explanation, 3B check, 3C practice)
    pa = [("du", "masculin", "du pain · du fromage"), ("de la", "féminin", "de la viande"), ("de l'", "voyelle", "de l'eau"), ("des", "pluriel", "des fruits · des légumes")]
    tp = "".join(f"<tr><td><b>{a}</b></td><td class='small'>{g}</td><td>{e}</td></tr>" for a, g, e in pa)
    ng = [("Je mange <b>du</b> pain.", "Je ne mange pas <b>de</b> pain."), ("Je mange <b>de la</b> viande.", "Je ne mange pas <b>de</b> viande."),
          ("Je mange <b>des</b> fruits.", "Je ne mange pas <b>de</b> fruits.")]
    tn = "".join(f"<tr><td>{p}</td><td>{n}</td></tr>" for p, n in ng)
    ck = [("Je mange", ["du", "de la"], "du", "pain."), ("Je bois", ["de l'", "du"], "de l'", "eau."),
          ("Je ne mange pas", ["de", "de la"], "de", "viande."), ("J'adore", ["le", "du"], "le", "poisson.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : du / de la / des · pas de", "10 min")}
{sub("A", "Lisez.", "4 min")}
<div class="two"><div><table style="margin:0"><tr><th colspan="3">je mange · je bois + …</th></tr>{tp}</table></div>
<div><table style="margin:0"><tr><th>oui</th><th>non : pas de</th></tr>{tn}</table></div></div>
<div class="box"><h4>LA RÈGLE</h4><b>du / de la / de l' / des</b> = une quantité (« um pouco de ») : je mange <b>du</b> pain. En portugais, rien : « como pão ». &nbsp;·&nbsp; Négation : <b>pas de</b> (toujours <b>de</b>). &nbsp;·&nbsp; Avec <b>aimer / adorer / détester</b> : <b>le / la / les</b> (unité 04) : J'aime <b>le</b> café. Je bois <b>du</b> café. &nbsp;·&nbsp; Pluriel : un fruit → des fruit<b>s</b> (le <b>s</b> ne se prononce pas).</div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Et vous ? Écrivez.", "3 min")}
<p style="line-height:2.2">Le matin, je mange {A("du pain, des fruits…", "min-width:60mm")} et je bois {A("du café…", "min-width:30mm")} . <br>Je ne mange pas de {A("viande / poisson / …", "min-width:50mm")} .</p>""",
    30, """<ol><li>A : lisez les tableaux avec l'élève. Le genre est le même que pour <i>le / la</i> : <i>le pain</i> → <i>du pain</i> ; <i>la viande</i> → <i>de la viande</i>. Montrez la différence : <i>J'aime le fromage</i> (en général) / <i>Je mange du fromage</i> (une quantité).</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : donnez les mots dont l'élève a besoin (<i>du riz, des œufs, du thé, du lait…</i>).</li></ol>""")

    # Page 4
    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je mange pain.</td><td><b>Je mange du pain.</b></td></tr>
<tr><td>Je ne mange pas de la viande.</td><td><b>Je ne mange pas de viande.</b></td></tr>
<tr><td>J'aime du café.</td><td><b>J'aime le café.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["07.2", "07.3"])}
{sub("A", "Écoutez et répétez. Les aliments.", "2 min", "07.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S072)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "07.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S073)}</div>
<div class="box"><h4>LES SONS</h4><i><b>du</b></i> [dy] : faites « i » avec la bouche de « u ». <i><b>de</b></i> [də] : un son court. &nbsp;·&nbsp; <i>p<b>ain</b></i> [pɛ̃] : son nasal. &nbsp;·&nbsp; <i>poi<b>ss</b>on</i> [s] ≠ <i>poi<b>s</b>on</i> [z]. &nbsp;·&nbsp; <i>fruit<b>s</b>, légume<b>s</b></i> : le <b>s</b> final ne se prononce pas. &nbsp;·&nbsp; <i>eau</i> = [o].</div>""",
    36, """<ol><li>Erreurs : la première vient du portugais (« como pão »). Faites dire la phrase correcte deux fois.</li>
<li>4A : piste 07.2. Insistez sur <i>du</i> / <i>de</i> : l'élève dit <i>du pain</i>, puis <i>pas de pain</i>. 4B : piste 07.3.</li></ol>""")

    # Page 5
    ar = [("du", "pain"), ("de l'", "eau"), ("de la", "salade"), ("des", "légumes"), ("du", "fromage"), ("des", "fruits")]
    al = [f'<li value="{i+1}">Je mange / bois {A(a, "min-width:12mm")}{"" if a.endswith("'") else " "}{w}.</li>' for i, (a, w) in enumerate(ar)]
    ng5 = [("Je mange du fromage.", "Je ne mange pas de fromage."), ("Je mange de la viande.", "Je ne mange pas de viande."),
           ("Je mange des fruits.", "Je ne mange pas de fruits."), ("Je bois du café.", "Je ne bois pas de café.")]
    nl = [f'<li value="{i+1}">{p} → {A(n, "min-width:52mm")}</li>' for i, (p, n) in enumerate(ng5)]
    mt = [("Qu'est-ce que tu manges le matin ?", "c", "Oui, j'adore le poisson !"), ("Tu bois du café ?", "d", "Non, je suis végétarien."),
          ("Vous aimez le poisson ?", "a", "Du pain et des fruits."), ("Tu manges de la viande ?", "b", "Non, je bois de l'eau.")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez : du, de la, de l' ou des ?", "2 min")}
{twocol(al, 4)}
{sub("B", "Écrivez la phrase au négatif.", "3 min")}
<ol>{"".join(nl)}</ol>
{sub("C", "Reliez.", "3 min")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A : <i>la salade</i> → <i>de la salade</i> ; <i>l'eau</i> → <i>de l'eau</i>. B : <i>du, de la, des</i> → toujours <i>de</i>.</li>
<li>C : lisez les paires à voix haute : ce sont les questions de la page 6.</li></ol>""")

    # Page 6
    meals = [("Le matin", "Je mange … Je bois …"), ("À midi", "Je mange … Je bois …"), ("Le soir", "Je mange … Je bois …")]
    mt6 = "".join(f'<tr><td style="width:22%"><b>{m}</b></td><td><div class="wline"></div></td></tr>' for m, _ in meals)
    cards = [("Paul", "végétarien · adore les légumes", "des légumes et du fromage"), ("Léa", "ne mange pas de viande · adore le poisson", "du poisson et de la salade"),
             ("Kenji", "adore la viande · ne boit pas de vin", "de la viande et de l'eau")]
    cd = "".join(f'<div class="ad" style="flex:1"><b class="t">{n}</b>{d}<br><span class="small">Ce soir, il y a {A(r, "min-width:40mm")}</span></div>' for n, d, r in cards)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Vos repas. Répondez à l'enseignant. Écrivez.", "6 min")}
<table class="ck">{mt6}</table>
<div class="msg"><b>A :</b> Le matin, qu'est-ce que vous mangez ?<br><b>B :</b> Je mange du pain et des fruits.<br><b>A :</b> Et qu'est-ce que vous buvez ?<br><b>B :</b> Je bois du café.</div>
{sub("B", "Un dîner. Posez les questions à l'invité. Écrivez le menu.", "6 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{cd}</div>""",
    28, """<ol><li>A : posez les questions pour les trois moments ; l'élève répond et écrit. Puis l'élève vous pose les questions (<i>vous</i>).</li>
<li>B : l'enseignant joue Paul, Léa et Kenji ; l'élève demande <i>Vous mangez de la viande ? Vous aimez le poisson ?</i> et écrit un menu (réponses en rouge = exemples).</li></ol>""")

    # Page 7
    pc = [("Unité 05", "Je peux dire ma profession et où je travaille."), ("Unité 06", "Je peux dire ce qu'il y a dans mon quartier et où je vais."),
          ("Unité 07", "Je peux dire ce que je mange et bois (du, de la, des)."), ("Unité 07", "Je peux dire ce que je ne mange pas (pas de).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("du", "fromage"), ("de l'", "eau"), ("des", "fruits"), ("de la", "viande")]
    hl = [f'<li value="{i+1}">{A(a, "min-width:12mm")}{"" if a.endswith("'") else " "}{w}</li>' for i, (a, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez : du, de la, de l' ou des ?</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Qu'est-ce que vous mangez le matin, à midi, le soir ? Écrivez trois phrases.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Écrivez deux choses que vous ne mangez pas.</b> Je ne mange pas de …</p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit ses phrases (devoir 2). Dans l'unité 08 : au marché, les quantités et les prix, <i>Combien ?</i></p>""")

    b.extra("Transcriptions", f"""
{sub("07.1", "Qu'est-ce qu'on mange ? (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("07.2", "Les aliments")}
<p>{" · ".join(S072)}</p>
{sub("07.3", "Les phrases")}
<p>{" · ".join(S073)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 07 - Qu'est-ce qu'on mange")
