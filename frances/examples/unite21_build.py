# Speak! Essentiel A1 - Unité 21 "Pas de chance !" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 7): petits accidents, le corps; passé composé des verbes pronominaux; avoir mal à.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 21", audio_json=os.path.join(HERE, "audio_fr-a1-unite-21.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'le pied', 'pied'), ('B', 'le dos', 'dos'), ('C', 'la tête', 'tête'), ('D', 'le bras', 'bras'),
          ('E', 'la jambe', 'jambe'), ('F', 'le ventre', 'ventre'), ('G', 'les dents', 'dents'), ('H', 'la main', 'main')]

SCRIPT = [('Narratrice', "Dialogue un. Lundi, au bureau."), ('Thomas', "Camila, il est dix heures !"), ('Camila', "Pas de chance ! Je me suis réveillée à neuf heures."), ('Thomas', "Oh là là !"), ('Camila', "Et après, je me suis trompée de bus."), ('Narratrice', "Dialogue deux. Au café de Nadia."), ('Hugo', "Aïe ! J'ai mal à la jambe."), ('Nadia', "Qu'est-ce qui s'est passé ?"), ('Hugo', "Je suis tombé dans l'escalier."), ('Nadia', "Tu t'es blessé ?"), ('Hugo', "Oui, un peu. J'ai aussi mal au bras."), ('Narratrice', "Dialogue trois. À la pharmacie."), ('Pharmacienne', "Bonjour, madame. Qu'est-ce qui ne va pas ?"), ('Camila', "J'ai mal à la tête et au dos."), ('Pharmacienne', "Il faut vous reposer. Voilà pour la tête."), ('Camila', "Merci, au revoir !")]
S212 = ['le bras', 'les dents', 'le dos', 'la jambe', 'la main', 'le pied', 'la tête', 'le ventre']
S213 = ["J'ai mal à la tête.", "J'ai mal au dos.", "J'ai mal aux dents.", "Qu'est-ce qui s'est passé ?", 'Je me suis réveillé tard.', "Elle s'est blessée.", 'Vous vous êtes trompé.', 'Pas de chance !']


def figure():
    ink, blue = "#176074", "#77acb5"
    def num(n, x, y, tx, ty):
        return f'<line x1="{x}" y1="{y}" x2="{tx}" y2="{ty}" stroke="#b5793a" stroke-width="2"/><circle cx="{x}" cy="{y}" r="11" fill="#b5793a"/><text x="{x}" y="{y+4.5}" font-size="13" font-weight="bold" text-anchor="middle" fill="#fff">{n}</text>'
    return f"""<svg width="70mm" height="78mm" viewBox="0 0 270 300">
<circle cx="135" cy="42" r="28" fill="{blue}"/><rect x="105" y="74" width="60" height="105" rx="20" fill="{ink}"/>
<path d="M112 90L62 158M158 90L208 158" stroke="{blue}" stroke-width="17" stroke-linecap="round" fill="none"/>
<circle cx="58" cy="166" r="11" fill="{blue}"/><circle cx="212" cy="166" r="11" fill="{blue}"/>
<path d="M120 175v90M150 175v90" stroke="{ink}" stroke-width="21" stroke-linecap="round" fill="none"/>
<ellipse cx="111" cy="281" rx="21" ry="9" fill="{blue}"/><ellipse cx="159" cy="281" rx="21" ry="9" fill="{blue}"/>
{num(1,40,30,115,38)}{num(2,235,75,185,126)}{num(3,25,205,55,170)}{num(4,40,100,135,135)}{num(5,235,225,152,225)}{num(6,235,285,175,281)}
</svg>"""


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 21", "Pas de chance !", "Le corps et les petits problèmes",
                       [("VOUS POUVEZ", "dire où vous avez mal et raconter un petit problème"),
                        ("LANGUE", "j'ai mal à la / au / aux · je me suis réveillé(e) · elle s'est blessée"),
                        ("PRONONCIATION", "mal au dos · je me suis")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Aujourd'hui, j'ai mal …", "à la tête / nulle part"), ("Le lundi, je me réveille à …", "sept heures"), ("Ma main préférée : …", "la droite, la gauche")])
    b.page(f"""{sec(1, "Échauffement : le corps", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "21.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 21.2. Touchez la partie du corps ; l'élève répète et écrit. Révision de l'unité 20 : <i>Vous êtes allé où ?</i></li>
<li>B : <i>nulle part</i>, <i>droite / gauche</i> : aidez avec la main.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 parties du corps avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Une mauvaise journée</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>avoir mal à</i> · <i>je me suis …</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Le corps · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Le corps et le passé</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Où avez-vous mal ?</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : dire ce qui ne va pas. Trois nouveautés : le corps ; <i>avoir mal à</i> ; <i>je me suis réveillé(e), blessé(e), trompé(e)</i>.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Lundi, rien ne va. Camila s'est réveillée tard et s'est trompée de bus. Hugo est tombé dans l'escalier : il a mal à la jambe et au bras. À la pharmacie, Camila a mal à la tête et au dos.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« estou com dor de cabeça » → <b>j'ai mal à la tête</b>. &nbsp;·&nbsp; <i>à + le</i> → <b>au</b> ; <i>à + les</i> → <b>aux</b>. &nbsp;·&nbsp; « eu me machuquei » → <b>je me <u>suis</u> blessé(e)</b> (avec <i>être</i>). &nbsp;·&nbsp; <i>Pas de chance !</i> = « que azar ! »</div>
<div class="box"><h4>AUDIO</h4>Piste 21.1 Trois dialogues (lent et naturel) · Piste 21.2 Le corps · Piste 21.3 Les phrases</div>""")

    q = [("Camila s'est réveillée à …", "neuf heures"), ("Elle s'est trompée de …", "bus"), ("Quand Camila arrive, il est …", "dix heures")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Hugo a mal à la", "jambe", "."), ("Il est", "tombé", " dans l'escalier."), ("Il a aussi mal au", "bras", "."),
          ("Camila a mal à la", "tête", "."), ("Elle a aussi mal au", "dos", "."), ("Il faut vous", "reposer", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : quelle journée !", "10 min")}
<p>C'est lundi. Rien ne va.</p>
{audiocard(["21.1 · SLOW", "21.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "21.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "21.1 · NATURAL")}
<div class="bank">bras · dos · jambe · reposer · tête · tombé</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. Mimez la douleur : <i>Aïe !</i></li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    am = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td></tr>" for a, v in [("le dos", "J'ai mal <u>au</u> dos."), ("la tête", "J'ai mal <u>à la</u> tête."), ("les dents", "J'ai mal <u>aux</u> dents.")])
    vt = "".join(f"<tr><td>{p}</td><td><b>{a}</b> réveillé{e}</td></tr>" for p, a, e in [("je", "me suis", "(e)"), ("tu", "t'es", "(e)"), ("il", "s'est", ""), ("elle", "s'est", "e"), ("vous", "vous êtes", "(e)")])
    ck = [("J'ai mal", ["au", "à la"], "au", "ventre."), ("J'ai mal", ["aux", "au"], "aux", "pieds."), ("Je me", ["ai", "suis"], "suis", "trompé."), ("Elle s'est", ["blessé", "blessée"], "blessée", ".")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : avoir mal, je me suis …", "10 min")}
{sub("A", "Lisez : avoir mal à.", "3 min")}
<table style="margin:0">{am}</table>
{sub("B", "Lisez : se réveiller au passé.", "3 min")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>être + participe</th></tr>{vt}</table></div>
<div class="box" style="margin:0"><h4>LA RÈGLE</h4>Les verbes avec <b>se</b> (se réveiller, se blesser, se tromper) prennent <b>être</b>. Pronom <b>avant</b> <i>être</i>. Pour une femme : <b>+ e</b>.</div></div>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">Ce matin, je me suis {A("réveillé(e) à sept heures", "min-width:75mm")} .</p>""",
    18, """<ol><li>A : touchez votre dos, votre tête, vos dents ; l'élève dit la phrase.</li>
<li>C : <i>se réveiller, se blesser, se tromper</i> : trois verbes suffisent.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>J'ai mal à le dos.</td><td><b>J'ai mal au dos.</b></td></tr>
<tr><td>Je m'ai réveillé.</td><td><b>Je me suis réveillé.</b></td></tr>
<tr><td>Je suis mal à la tête.</td><td><b>J'ai mal à la tête.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["21.2", "21.3"])}
{sub("A", "Écoutez et répétez. Le corps.", "2 min", "21.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S212)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "21.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S213)}</div>
<div class="box"><h4>LES SONS</h4><i>au dos</i> [odo] : le <i>s</i> est muet. &nbsp;·&nbsp; <i>aux dents</i> [odɑ̃] : voyelle nasale. &nbsp;·&nbsp; <i>je me suis</i> [ʒəmsɥi] : très vite.</div>""",
    36, """<ol><li>Erreurs : la deuxième est très fréquente. Répétez : <i>je me <b>suis</b></i>.</li>
<li>4A : piste 21.2. 4B : piste 21.3.</li></ol>""")

    pr = [("J'ai mal", "à la", "jambe."), ("J'ai mal", "au", "bras."), ("Il a mal", "aux", "pieds."), ("Elle a mal", "au", "ventre.")]
    pl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")} {e}</li>' for i, (a, x, e) in enumerate(pr)]
    vb = [("Je", "me suis", "réveillée tard.", "femme"), ("Tu", "t'es", "trompé de bus.", "homme"), ("Il", "s'est", "blessé à la main.", "homme"), ("Vous", "vous êtes", "réveillé à midi ?", "homme")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")} {c}</li>' for i, (a, x, c, n) in enumerate(vb)]
    od = [("mal / J'ai / tête / à la", "J'ai mal à la tête."), ("passé / Qu'est-ce qui / s'est / ?", "Qu'est-ce qui s'est passé ?")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:100mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez : au, à la, aux.", "3 min")}
<ol style="line-height:1.8">{"".join(pl)}</ol>
{sub("B", "Complétez : me suis, t'es, s'est, vous êtes.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "2 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : <i>un pied, des pieds</i> : même son.</li>
<li>B : faites lire la phrase complète.</li></ol>""")

    qs = ["la tête", "le bras", "la main", "le ventre", "la jambe", "le pied"]
    qt = "".join(f'<tr><td style="width:8mm"><b>{i+1}</b></td><td>{A(x, "min-width:45mm")}</td></tr>' for i, x in enumerate(qs))
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez. Écrivez la partie du corps.", "4 min")}
<div class="two"><div>{figure()}</div><div><table class="ck" style="margin:0">{qt}</table></div></div>
{sub("B", "À la pharmacie. Jouez avec l'enseignant.", "4 min")}
<div class="msg"><b>A :</b> Qu'est-ce qui ne va pas ?<br><b>B :</b> J'ai mal au ventre.<br><b>A :</b> Il faut vous reposer.</div>
{sub("C", "Pas de chance ! Racontez une mauvaise journée.", "4 min")}
<div class="bank">Je me suis réveillé(e) tard · Je me suis trompé(e) de bus · Je suis tombé(e) · Je me suis blessé(e) · J'ai mal …</div>""",
    24, """<ol><li>B : l'élève est le malade, puis le pharmacien.</li>
<li>C : l'élève peut inventer. Répondez : <i>Oh là là ! Pas de chance !</i></li></ol>""")

    pc = [("Unité 19", "Je peux comparer deux lieux."), ("Unité 20", "Je peux raconter un voyage."),
          ("Unité 21", "Je peux dire où j'ai mal."), ("Unité 21", "Je peux raconter un petit problème.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("J'ai mal", "au", "dos."), ("J'ai mal", "aux", "dents."), ("Je me", "suis", "réveillé à six heures."), ("Elle s'est blessé", "e", "à la jambe.")]
    hl = [f'<li value="{i+1}">{a}{"" if x == "e" else " "}{A(x, "min-width:20mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Où avez-vous mal après le sport ?</b></p>
<div class="wline"></div>
<p style="margin-top:2mm"><b>3. Racontez une mauvaise journée en quatre phrases.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit sa mauvaise journée (devoir 3).</p>""")

    b.extra("Transcriptions", f"""
{sub("21.1", "Quelle journée ! (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("21.2", "Le corps")}
<p>{" · ".join(S212)}</p>
{sub("21.3", "Les phrases")}
<p>{" · ".join(S213)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 21 - Pas de chance")
