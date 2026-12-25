# Speak! Essentiel A1 - Unité 16 "Chez moi" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 7): logement, pièces, meubles; sur, sous, dans, à côté de; le pronom y.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 16", audio_json=os.path.join(HERE, "audio_fr-a1-unite-16.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'la salle de bains', 'salle de bains'), ('B', 'la chambre', 'chambre'), ('C', 'le salon', 'salon'), ('D', 'le canapé', 'canapé'),
          ('E', 'la cuisine', 'cuisine'), ('F', 'la table', 'table'), ('G', 'la chaise', 'chaise'), ('H', 'le lit', 'lit')]

SCRIPT = [('Narratrice', "Dialogue un. Samedi, chez Camila."), ('Camila', "Bienvenue chez moi, Hugo ! Voici le salon et la cuisine."), ('Hugo', "C'est très joli ! Et ta chambre ?"), ('Camila', "La chambre est à côté de la salle de bains."), ('Hugo', "Il y a un balcon ?"), ('Camila', "Non, mais il y a une grande fenêtre."), ('Narratrice', "Dialogue deux. Dans le salon."), ('Camila', "Hugo, où sont mes clés ?"), ('Hugo', "Sur la table ?"), ('Camila', "Non, elles ne sont pas sur la table."), ('Hugo', "Dans ton sac ?"), ('Camila', "Non... Ah ! Elles sont sous le canapé !"), ('Narratrice', "Dialogue trois. Dans l'immeuble."), ('Madame Lefèvre', "Bonjour, Camila. Vous êtes bien dans votre appartement ?"), ('Camila', "Oui, j'y suis très bien !"), ('Madame Lefèvre', "Parfait. Vous allez à la boulangerie ?"), ('Camila', "Oui, j'y vais. À bientôt, madame !")]
S162 = ['le canapé', 'la chaise', 'la chambre', 'la cuisine', 'le lit', 'la salle de bains', 'le salon', 'la table']
S163 = ['sur la table', 'sous la table', 'dans le sac', 'à côté du lit', 'Où sont mes clés ?', 'Il y a un balcon ?', "Oui, j'y vais.", "J'y suis très bien."]


def prep(kind, w=36):
    bx, by = {"sur": (30, 13), "sous": (30, 49), "dans": (30, 32), "cote": (54, 37)}[kind]
    if kind in ("sur", "sous"):
        obj = '<path d="M8 24h44M13 24v32M47 24v32" stroke="#176074" stroke-width="4" fill="none"/>'
    else:
        obj = '<path d="M14 20v26h32V20" stroke="#176074" stroke-width="4" fill="none"/>'
    if kind == "cote":
        obj = '<rect x="10" y="20" width="30" height="26" fill="#77acb5" stroke="#176074" stroke-width="3"/>'
    return f'<svg width="{w*0.62}mm" height="{w*0.55}mm" viewBox="0 0 66 58">{obj}<circle cx="{bx}" cy="{by}" r="7" fill="#b5793a"/></svg>'


def room():
    ink, wood, blue, sand = "#176074", "#b5793a", "#77acb5", "#cbbca0"
    def t(x, y, s):
        return f'<text x="{x}" y="{y}" font-size="11" text-anchor="middle" fill="#333">{s}</text>'
    return f"""<svg width="174mm" height="72mm" viewBox="0 0 580 240">
<rect x="2" y="2" width="576" height="236" fill="#f7f4ee" stroke="{sand}" stroke-width="2"/><line x1="2" y1="200" x2="578" y2="200" stroke="{sand}" stroke-width="2"/>
<rect x="30" y="120" width="150" height="45" rx="12" fill="{blue}"/><rect x="22" y="148" width="166" height="38" rx="8" fill="{ink}"/><path d="M36 186v14M174 186v14" stroke="{ink}" stroke-width="5"/>
<circle cx="70" cy="140" r="14" fill="#8a8a8a"/><path d="M59 131l2-13 9 9M81 131l-2-13-9 9" fill="#8a8a8a"/>{t(105, 222, "le canapé · le chat")}
<path d="M230 130h130M242 130v70M348 130v70" stroke="{wood}" stroke-width="8" fill="none"/>
<path d="M275 126v-34" stroke="{ink}" stroke-width="3"/><path d="M258 94h34l-8-22h-18z" fill="{sand}"/><rect x="304" y="120" width="34" height="8" fill="{ink}"/>
<g stroke="{ink}" stroke-width="3" fill="none"><circle cx="282" cy="180" r="7"/><path d="M289 180h24M305 180v7M312 180v7"/></g>{t(295, 222, "la table · la lampe · le livre · les clés")}
<path d="M420 90v110M420 150h55M475 150v50" stroke="{wood}" stroke-width="7" fill="none"/>
<rect x="428" y="118" width="42" height="30" rx="4" fill="{ink}"/><path d="M438 118q11-18 22 0" stroke="{ink}" stroke-width="3" fill="none"/>
<rect x="508" y="182" width="44" height="18" rx="8" fill="{wood}"/>{t(470, 222, "la chaise · le sac · les chaussures")}
</svg>"""


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 16", "Chez moi", "La maison et les objets",
                       [("VOUS POUVEZ", "présenter votre logement et dire où sont les objets"),
                        ("LANGUE", "le salon · la chambre · sur · sous · dans · à côté de · j'y vais"),
                        ("PRONONCIATION", "sur [y] × sous [u]")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("J'habite dans …", "un appartement, une maison"), ("Chez moi, il y a …", "deux chambres"), ("Ma pièce préférée, c'est …", "la cuisine")])
    b.page(f"""{sec(1, "Échauffement : la maison", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "16.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 16.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 15 : <i>Qu'est-ce que vous avez fait hier ?</i></li>
<li>B : <i>une pièce</i> = salon, cuisine, chambre… Aidez avec les nombres.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de la maison avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Une visite, des clés, la propriétaire</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>sur, sous, dans, à côté de</i> · <i>y</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>La maison · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Les prépositions et <i>y</i></td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Où est … ? Chez vous</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : dire où sont les choses. Trois nouveautés : les pièces et les meubles ; <i>sur, sous, dans, à côté de</i> ; <i>j'y vais / j'y suis</i> (comme des formules).</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Samedi, Camila montre son appartement à Hugo. Elle cherche ses clés : elles sont sous le canapé. Dans l'immeuble, Madame Lefèvre, sa propriétaire, demande si tout va bien.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>sur</i> = em cima de ; <i>sous</i> = embaixo de : les deux sons sont différents. &nbsp;·&nbsp; <i>La chambre</i> = quarto. &nbsp;·&nbsp; <i>à côté de + le</i> → <b>à côté du</b>. &nbsp;·&nbsp; <i>y</i> est avant le verbe : <i>j'y vais</i> (« eu vou lá »).</div>
<div class="box"><h4>AUDIO</h4>Piste 16.1 Trois dialogues (lent et naturel) · Piste 16.2 La maison · Piste 16.3 Les phrases</div>""")

    q = [("La chambre est à côté de …", "la salle de bains"), ("Il y a un balcon ?", "non"), ("Il y a une grande …", "fenêtre")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Les clés ne sont pas", "sur", " la table."), ("Elles sont", "sous", " le canapé."), ("Vous êtes bien", "dans", " votre appartement ?"),
          ("Oui, j'", "y", " suis très bien !"), ("Vous allez à la", "boulangerie", " ?"), ("Oui, j'y", "vais", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : chez Camila", "10 min")}
<p>Hugo visite l'appartement de Camila.</p>
{audiocard(["16.1 · SLOW", "16.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "16.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "16.1 · NATURAL")}
<div class="bank">boulangerie · dans · sous · sur · vais · y</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. Mimez <i>sur</i> et <i>sous</i> avec la main.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    cells = "".join(f'<td style="width:25%;text-align:center">{prep(k)}<br><b>{w}</b><br><span class="small">{e}</span></td>' for k, w, e in
                    [("sur", "sur", "sur la table"), ("sous", "sous", "sous la table"), ("dans", "dans", "dans le sac"), ("cote", "à côté de", "à côté du lit")])
    ty = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td></tr>" for a, v in
                 [("Tu vas <u>à la boulangerie</u> ?", "Oui, j'y vais."), ("Vous êtes <u>dans le salon</u> ?", "Oui, j'y suis."), ("Tu habites <u>à Lyon</u> ?", "Oui, j'y habite.")])
    ck = [("Les clés sont", ["sur", "y"], "sur", "la table."), ("À côté", ["de le", "du"], "du", "lit."), ("Oui,", ["j'y vais", "je vais y"], "j'y vais", "."), ("Le chat est", ["sous", "y"], "sous", "la chaise.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : où est-ce ?", "10 min")}
{sub("A", "Regardez et lisez.", "4 min")}
<table style="margin:0 0 2mm;background:#fff"><tr>{cells}</tr></table>
<table style="margin:0"><tr><th>question</th><th>réponse avec y</th></tr>{ty}</table>
<div class="box"><h4>LA RÈGLE</h4><b>Où est … ? Où sont … ?</b> → sur, sous, dans, à côté de (de + le = <b>du</b> ; de + la = <b>de la</b>).<br><b>y</b> remplace un lieu. Il est <b>avant le verbe</b> : j'<b>y</b> vais.</div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Et vous ? Écrivez.", "3 min")}
<p style="line-height:2.2">Mes clés sont {A("sur la table, dans mon sac…", "min-width:60mm")} .<br>Mon lit est à côté {A("de la fenêtre, de la table…", "min-width:60mm")} .</p>""",
    30, """<ol><li>A : avec un stylo et un livre, montrez <i>sur, sous, dans, à côté de</i>. L'élève dit la phrase.</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : acceptez toute réponse correcte avec une préposition.</li></ol>""")

    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>à côté de le lit</td><td><b>à côté du lit</b></td></tr>
<tr><td>Je vais y.</td><td><b>J'y vais.</b></td></tr>
<tr><td>Le chat est sur la chaise. (embaixo)</td><td><b>Le chat est sous la chaise.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["16.2", "16.3"])}
{sub("A", "Écoutez et répétez. La maison.", "2 min", "16.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S162)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "16.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S163)}</div>
<div class="box"><h4>LES SONS</h4><i>sur</i> [syʁ] : dites [i] avec la bouche ronde. &nbsp;·&nbsp; <i>sous</i> [su] : comme « su » en portugais. &nbsp;·&nbsp; <i>j'y</i> [ʒi].</div>""",
    36, """<ol><li>Erreurs : la troisième est une confusion de son et de sens. Alternez <i>sur / sous</i>.</li>
<li>4A : piste 16.2. 4B : piste 16.3. Dites <i>sur</i> ou <i>sous</i> au hasard : l'élève montre avec la main.</li></ol>""")

    pr = [("sur", "Le livre est", "sur"), ("sous", "Le chat est", "sous"), ("dans", "Les clés sont", "dans"), ("cote", "La chaise est", "à côté de")]
    ends = ["la table.", "le canapé.", "le sac.", "la table."]
    pl = "".join(f'<td style="width:25%;text-align:center" class="small">{prep(k, 26)}<br>{s} {A(x, "min-width:18mm")}<br>{e}</td>' for (k, s, x), e in zip(pr, ends))
    mt = [("Tu vas au café ?", "c", "Oui, ils y sont."), ("Vous habitez à Lyon ?", "a", "Oui, j'y vais."), ("Les livres sont dans le sac ?", "b", "Oui, j'y habite.")]
    mt = [(mt[0][0], "b", mt[0][2]), (mt[1][0], "c", mt[1][2]), (mt[2][0], "a", mt[2][2])]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    od = [("table / la / Les / sur / sont / clés", "Les clés sont sur la table."), ("y / Oui, / vais / j'", "Oui, j'y vais."), ("un / a / y / balcon / Il", "Il y a un balcon.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:100mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Regardez. Complétez.", "3 min")}
<table style="margin:0;background:#fff"><tr>{pl}</tr></table>
{sub("B", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    24, """<ol><li>A : montrez chaque dessin ; l'élève lit la phrase complète.</li>
<li>C : commencez par la majuscule et le verbe.</li></ol>""")

    qs = [("Où est le chat ?", "Il est sur le canapé."), ("Où sont les clés ?", "Elles sont sous la table."), ("Où est le sac ?", "Il est sur la chaise."), ("Où sont les chaussures ?", "Elles sont à côté de la chaise.")]
    qt = "".join(f'<tr><td style="width:36%"><b>{a}</b></td><td>{A(x, "min-width:95mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Décrivez l'image. Répondez.", "6 min")}
{room()}
<table class="ck">{qt}</table>
{sub("B", "Présentez votre logement à l'enseignant.", "6 min")}
<div class="msg"><b>A :</b> Chez vous, il y a un balcon ?<br><b>B :</b> Non, mais il y a une grande cuisine. J'y prépare le dîner.</div>
<div class="bank">J'habite dans … · Il y a … · Ma chambre est à côté de … · Dans le salon, il y a …</div>""",
    24, """<ol><li>A : ajoutez <i>Où est la lampe ? Où est le livre ?</i> (sur la table). Puis l'élève pose les questions.</li>
<li>B : relancez : <i>Il y a un canapé ? Où est votre lit ?</i></li></ol>""")

    pc = [("Unité 14", "Je peux présenter ma famille."), ("Unité 15", "Je peux dire ce que j'ai fait."),
          ("Unité 16", "Je peux présenter mon logement."), ("Unité 16", "Je peux dire où sont les objets.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Les clés sont", "dans", "le sac."), ("Le lit est", "à côté de", "la fenêtre."), ("Le chat est", "sous", "le lit."), ("La lampe est", "sur", "la table.")]
    ic = ["(•) dedans", "(• |) à côté", "en bas ↓", "en haut ↑"]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {w} <span class="small">({c})</span></li>' for i, ((a, x, w), c) in enumerate(zip(hw, ["dedans", "près", "en bas", "en haut"]))]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez : sur, sous, dans, à côté de.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Répondez avec y.</b><br>Vous allez à la boulangerie ? Oui, {A("j'y vais", "min-width:35mm")} .</p>
<p style="margin-top:2mm"><b>3. Décrivez votre chambre en quatre phrases.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit sa description (devoir 3). Dans l'unité 17 : <i>Les règles de la maison</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("16.1", "Chez Camila (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("16.2", "La maison")}
<p>{" · ".join(S162)}</p>
{sub("16.3", "Les phrases")}
<p>{" · ".join(S163)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 16 - Chez moi")
