# Speak! Essentiel A1 - Unité 29 "C'est où ?" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Bloc 4: demander et indiquer le chemin; impératif (allez, tournez); en face de, à côté de.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 29", audio_json=os.path.join(HERE, "audio_fr-a1-unite-29.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'la pharmacie', 'pharmacie'), ('B', 'la gare', 'gare'), ('C', 'le supermarché', 'supermarché'), ('D', 'la banque', 'banque'),
          ('E', 'la poste', 'poste'), ('F', 'le musée', 'musée'), ('G', 'la boulangerie', 'boulangerie'), ('H', 'le parc', 'parc')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a1-unite-29"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["29.1 Dialogue"].split("\n")]
S292 = [l.split(": ", 1)[1] for l in RD["29.2 Les lieux"].split("\n")]
S293 = [l.split(": ", 1)[1] for l in RD["29.3 Les phrases"].split("\n")]


def plan():
    def bx(x, y, t, w=150):
        return f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="5" fill="#E8F0F2" stroke="#155e70"/><text x="{x+w//2}" y="{y+24}" font-size="14" text-anchor="middle" fill="#134a58">{t}</text>'
    road = "#d9d2c3"
    g = f'<rect x="232" y="50" width="36" height="160" fill="{road}"/><rect x="40" y="60" width="420" height="24" fill="{road}"/><rect x="40" y="134" width="420" height="24" fill="{road}"/>'
    g += bx(208, 8, "le parc", 84) + bx(50, 90, "la pharmacie") + bx(300, 90, "la banque") + bx(50, 18, "la poste") + bx(300, 18, "le musée")
    g += bx(50, 164, "la boulangerie") + bx(300, 164, "le supermarché")
    g += '<circle cx="250" cy="202" r="7" fill="#c0392b"/><text x="250" y="226" font-size="13" text-anchor="middle" fill="#c0392b">Vous êtes ici</text>'
    return f'<div style="text-align:center"><svg width="125mm" viewBox="0 0 500 232">{g}</svg></div>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 29", "C'est où ?", "Demander son chemin",
                       [("VOUS POUVEZ", "demander et indiquer le chemin"),
                        ("LANGUE", "allez · tournez · en face de · à côté de"),
                        ("PRONONCIATION", "à droite × tout droit")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Près de chez moi, il y a …", "une pharmacie"), ("Il n'y a pas de …", "musée"), ("J'aime aller …", "au parc")])
    b.page(f"""{sec(1, "Échauffement : la ville", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "29.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 29.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 6 : <i>Dans votre quartier, qu'est-ce qu'il y a ?</i></li>
<li>B : réponses libres.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 lieux avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Dans la rue</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Impératif · <i>en face de, à côté de</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les lieux · les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Indiquer le chemin</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Le plan du quartier</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : trouver un lieu. L'impératif avec <i>vous</i> revient de l'unité 13. Faites les gestes : gauche, droite, tout droit.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Camila cherche la poste (elle envoie un paquet à sa mère). Devant la gare, un homme lui demande le musée : maintenant, c'est elle qui explique ! Puis elle téléphone à Hugo.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« vire à esquerda » → <b>tournez à gauche</b>. &nbsp;·&nbsp; « em frente » (tout droit) ≠ <b>en face de</b> (em frente de). &nbsp;·&nbsp; <i>de + le</i> = <b>du</b> : en face <b>du</b> parc.</div>
<div class="box"><h4>AUDIO</h4>Piste 29.1 Trois dialogues (lent et naturel) · Piste 29.2 Les lieux · Piste 29.3 Les phrases</div>""")

    q = [("Camila cherche …", "la poste"), ("Il faut aller tout …", "droit"), ("C'est à … minutes.", "cinq")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Où est le", "musée", " ?"), ("Prenez la deuxième rue à", "droite", "."), ("", "Traversez", " le parc."),
          ("Le musée est en", "face", "."), ("C'est à", "côté", " de la banque."), ("En face de la", "pharmacie", " ?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : dans la rue", "10 min")}
<p>Camila demande et explique le chemin.</p>
{audiocard(["29.1 · SLOW", "29.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "29.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "29.1 · NATURAL")}
<div class="bank">côté · droite · face · musée · pharmacie · Traversez</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    si = "".join(f"<tr><td style='width:55mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in
                 [("← à gauche", "<b>Tournez</b> à gauche."), ("→ à droite", "<b>Tournez</b> à droite."), ("↑ tout droit", "<b>Allez</b> / <b>Continuez</b> tout droit."),
                  ("la 1re, la 2e rue", "<b>Prenez</b> la première / la deuxième rue."), ("le parc, la rue", "<b>Traversez</b> le parc.")])
    tm = "".join(f"<tr><td style='width:35mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in
                 [("à côté de", "à côté <b>de la</b> banque · à côté <b>du</b> parc"), ("en face de", "en face <b>de la</b> gare · en face <b>du</b> musée"), ("entre … et …", "entre la banque et la poste")])
    ck = [("Le café est à côté", ["du", "de la"], "du", "musée."), ("La poste est en face", ["du", "de la"], "de la", "gare."), ("", ["Tournez", "Tourner"], "Tournez", "à gauche."), ("C'est à côté", ["du", "de la"], "de la", "boulangerie.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : le chemin", "10 min")}
{sub("A", "Lisez : indiquer la direction (impératif avec vous).", "3 min")}
<table style="margin:0">{si}</table>
{sub("B", "Lisez : situer un lieu.", "3 min")}
<table style="margin:0">{tm}</table>
<div class="box"><h4>LA RÈGLE</h4>Impératif : le verbe <b>sans</b> <i>vous</i> : <i>vous tournez → Tournez !</i> &nbsp; de + le = <b>du</b> · de + la = <b>de la</b>.</div>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">Ma maison est à côté {A("d'un supermarché", "min-width:80mm")} .</p>""",
    18, """<ol><li>A : dites une direction ; l'élève fait le geste. Puis changez.</li>
<li>B : posez deux objets sur la table : <i>à côté de, en face de, entre</i>.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Vous tournez à gauche !</td><td><b>Tournez à gauche, s'il vous plaît.</b></td></tr>
<tr><td>En face de le parc.</td><td><b>En face du parc.</b></td></tr>
<tr><td>Où est-il la poste ?</td><td><b>Où est la poste ?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["29.2", "29.3"])}
{sub("A", "Écoutez et répétez. Les lieux.", "2 min", "29.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S292)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "29.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S293)}</div>
<div class="box"><h4>LES SONS</h4><i>à droite</i> [adʁwat] : on entend le [t]. &nbsp;·&nbsp; <i>tout droit</i> [tudʁwa] : on n'entend pas le <i>t</i>.</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 29.2. 4B : piste 29.3. Répétez avec les gestes.</li></ol>""")

    ends = ["Non, c'est à cinq minutes.", "Elle est à côté de la banque.", "Allez tout droit."]
    conds = [("La gare, s'il vous plaît ?", "c"), ("C'est loin ?", "a"), ("Où est la boulangerie ?", "b")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("", "Allez", "tout droit. (aller)"), ("", "Prenez", "la première rue. (prendre)"), ("La banque est en face", "du", "musée. (du / de la)"), ("", "Traversez", "la rue. (traverser)")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("à / Tournez / droite", "Tournez à droite."), ("la / est / Où / pharmacie / ?", "Où est la pharmacie ?")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("B", "Complétez.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : puis jouez les trois mini-dialogues.</li>
<li>B : l'élève lit les phrases avec les gestes.</li></ol>""")

    qs = [("La banque, s'il vous plaît ?", "Prenez la première rue à droite."), ("Où est la poste ?", "Prenez la deuxième rue à gauche."), ("Le parc, c'est où ?", "Allez tout droit.")]
    qt = "".join(f'<tr><td style="width:40%"><b>{a}</b></td><td>{A(x, "min-width:90mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez le plan. Vous êtes au point rouge. Répondez.", "5 min")}
{plan()}
<table class="ck">{qt}</table>
{sub("B", "Jeu : choisissez un lieu. L'enseignant demande le chemin. Puis changez.", "7 min")}
<div class="bank">Pardon … ? · Allez tout droit. · Tournez à … · Prenez la … rue · C'est à côté de … · C'est en face de …</div>""",
    24, """<ol><li>A : puis demandez : <i>Qu'est-ce qu'il y a à côté de la … ?</i></li>
<li>B : l'élève guide ; vous suivez avec le doigt sur le plan, même quand il se trompe : il corrige.</li></ol>""")

    pc = [("Unité 29", "Je peux demander où est un lieu."), ("Unité 29", "Je peux indiquer le chemin."),
          ("Unité 29", "Je peux situer un lieu.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("", "Tournez", "à gauche. (tourner)"), ("", "Continuez", "tout droit. (continuer)"), ("La poste est à côté", "du", "supermarché."), ("La gare est en face", "de la", "pharmacie.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Expliquez le chemin de chez vous au supermarché (trois ou quatre phrases).</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Qu'est-ce qu'il y a à côté de chez vous ? Écrivez deux phrases.</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (unité 30, <i>Un billet, s'il vous plaît</i>) : commencez par le chemin du devoir 2.</p>""")

    b.extra("Transcriptions", f"""
{sub("29.1", "Dans la rue (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("29.2", "Les lieux")}
<p>{" · ".join(S292)}</p>
{sub("29.3", "Les phrases")}
<p>{" · ".join(S293)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 29 - C'est où")
