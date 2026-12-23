# Speak! Essentiel A1 - Unité 12 "Ma journée" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 5, Alter Ego 1 dossier 3): la routine, l'heure; verbes pronominaux au présent; à / de … à + heure.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 12", audio_json=os.path.join(HERE, "audio_fr-a1-unite-12.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'se lever', 'lever'), ('B', 'prendre le petit-déjeuner', 'petit-déj'), ('C', 'se réveiller', 'réveil'), ('D', 'aller au travail', 'travail'),
          ('E', 'se coucher', 'coucher'), ('F', 'travailler', 'bureau'), ('G', 'dîner', 'dîner'), ('H', 'se doucher', 'douche')]

SCRIPT = [('Narratrice', 'Dialogue un. Lundi, au bureau.'), ('Thomas', 'Camila, à quelle heure tu te lèves ?'), ('Camila', 'Je me lève à sept heures. Je me douche et je prends le petit-déjeuner à sept heures et demie.'), ('Thomas', 'Sept heures ! Moi, je me lève à huit heures et quart.'), ('Narratrice', 'Dialogue deux. Mercredi, au café de Nadia.'), ('Camila', 'Nadia, tu te lèves à quelle heure ?'), ('Nadia', 'Je me lève à cinq heures ! Le café ouvre à sept heures.'), ('Camila', 'Cinq heures ! Et tu te couches à quelle heure ?'), ('Nadia', 'Je me couche à dix heures.'), ('Narratrice', "Dialogue trois. Vendredi soir, dans l'immeuble."), ('Camila', 'Hugo, il est quelle heure ?'), ('Hugo', 'Il est onze heures moins le quart.'), ('Camila', 'Bonne nuit, Hugo. Je vais me coucher.'), ('Hugo', 'Déjà ? Moi, le vendredi, je me couche à une heure !')]
S122 = ['aller au travail', 'dîner', 'prendre le petit-déjeuner', 'se coucher', 'se doucher', 'se lever', 'se réveiller', 'travailler']
S123 = ['Il est quelle heure ?', 'Il est huit heures.', 'Il est huit heures et quart.', 'Il est huit heures et demie.', 'Il est neuf heures moins le quart.', 'À quelle heure tu te lèves ?', 'Je me lève à sept heures.']


def clock(h, m, size=21):
    s = '<svg viewBox="0 0 100 100" style="width:%dmm;height:%dmm"><circle cx="50" cy="50" r="46" fill="#fff" stroke="#176074" stroke-width="4"/>' % (size, size)
    for i in range(12):
        x, y = math.sin(i * math.pi / 6), -math.cos(i * math.pi / 6)
        s += f'<line x1="{50+37*x:.1f}" y1="{50+37*y:.1f}" x2="{50+42*x:.1f}" y2="{50+42*y:.1f}" stroke="#176074" stroke-width="{4 if i % 3 == 0 else 2}"/>'
    for ang, ln, w, col in [((h % 12 + m / 60) * 30, 22, 6, "#176074"), (m * 6, 35, 3.5, "#b5793a")]:
        a = math.radians(ang)
        s += f'<line x1="50" y1="50" x2="{50+ln*math.sin(a):.1f}" y2="{50-ln*math.cos(a):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return s + '<circle cx="50" cy="50" r="4" fill="#176074"/></svg>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Page 1
    cover = cover_html(T, "NIVEAU A1 · UNITÉ 12", "Ma journée", "La routine et l'heure",
                       [("VOUS POUVEZ", "demander et dire l'heure, et raconter votre journée"),
                        ("LANGUE", "je me lève · tu te couches · il est huit heures et quart · à sept heures"),
                        ("PRONONCIATION", "la liaison deux_heures · neuf_heures")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Le matin, je …", "travailler…"), ("L'après-midi, je …", "travailler, lire…"), ("Le soir, je …", "dîner, regarder un film…")])
    b.page(f"""{sec(1, "Échauffement : une journée", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "12.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS).replace(">prendre le petit-déjeuner<", '><span style="font-size:6.3pt;white-space:nowrap">prendre le petit-déjeuner</span><')}
{sub("B", "Et vous ? Écrivez une activité.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 12.2. Montrez chaque photo ; l'élève répète et écrit l'activité. <i>se</i> = « se » (se levantar, se deitar). Révision de l'unité 11 : <i>Qu'est-ce que vous venez de faire ?</i></li>
<li>B : un seul verbe suffit. Ne corrigez pas encore la forme : la grammaire vient à la page 3.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 activités de la journée avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Les horaires de Camila, Thomas, Nadia et Hugo</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Les verbes avec <i>me / te / se / vous</i> · l'heure · <i>à</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les activités · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Les horloges, <i>me / te / se</i>, relier</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>La journée de Camila · votre journée</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : raconter sa journée. Trois nouveautés : les verbes avec <i>me / te / se</i> (singulier et <i>vous</i> seulement) ; l'heure (heure juste, <i>et quart, et demie, moins le quart</i>) ; <i>à</i> + heure. Les minutes précises et le 24 heures viennent plus tard.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Lundi au bureau, Thomas demande à Camila à quelle heure elle se lève (7 h ; lui, 8 h 15). Mercredi, au café, Nadia raconte ses horaires : elle se lève à 5 h, le café ouvre à 7 h, elle se couche à 10 h. Vendredi soir, Camila demande l'heure à Hugo (11 h moins le quart) et va se coucher ; Hugo, le vendredi, se couche à 1 h.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>Je lève à sept heures</i> ✗ → <b>Je me lève</b> (au Brésil, on dit souvent « eu levanto » !). &nbsp;·&nbsp; <i>C'est huit heures</i> ✗ → <b>Il est huit heures</b> (toujours au singulier : « são oito horas »). &nbsp;·&nbsp; <i>à sept</i> ✗ → <b>à sept heures</b>. &nbsp;·&nbsp; Négation : <b>Je ne me lève pas</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 12.1 Trois dialogues (lent et naturel) · Piste 12.2 Les activités · Piste 12.3 L'heure et les phrases</div>""")

    # Page 2
    pl = [("Camila se lève", "7 h"), ("Camila prend le petit-déjeuner", "7 h 30"), ("Thomas se lève", "8 h 15")]
    pt = "".join(f'<tr><td>{q}</td><td>à {A(x, "min-width:30mm")}</td></tr>' for q, x in pl)
    gp = [("Nadia, tu", "te", " lèves à quelle heure ?"), ("Je me lève à", "cinq", " heures !"), ("Je me couche à", "dix", " heures."),
          ("Hugo, il est quelle", "heure", " ?"), ("Il est onze heures moins le", "quart", "."), ("Je vais me", "coucher", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : à quelle heure ?", "10 min")}
<p>Lundi, mercredi, vendredi : les horaires de Camila et de ses amis.</p>
{audiocard(["12.1 · SLOW", "12.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Écrivez l'heure.", "3 min", "12.1 · SLOW")}
<table class="ck" style="width:80%"><tr><th>Qui ?</th><th>À quelle heure ?</th></tr>{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "12.1 · NATURAL")}
<div class="bank">cinq · coucher · dix · heure · quart · te</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois. Acceptez les chiffres (7 h 30) ou les mots.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. Nadia a une boulangerie : on se lève très tôt !</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    # Page 3 (explanation first: 3A explanation, 3B check, 3C practice)
    fp = [("je", "me", "lève"), ("tu", "te", "lèves"), ("il / elle", "se", "lève"), ("vous", "vous", "levez")]
    tf = "".join(f"<tr><td>{p}</td><td><b>{m}</b> {v}</td></tr>" for p, m, v in fp)
    hs = [(8, 0, "huit heures"), (8, 15, "huit heures et quart"), (8, 30, "huit heures et demie"), (8, 45, "neuf heures moins le quart")]
    th = "".join(f'<td style="width:25%;text-align:center">{clock(h, m, 19)}<br><span class="small">Il est <b>{w}</b>.</span></td>' for h, m, w in hs)
    ck = [("Je", ["me", "te"], "me", "douche."), ("Tu", ["se", "te"], "te", "couches."), ("", ["Il est", "C'est"], "Il est", "dix heures."), ("Je dîne", ["à", "en"], "à", "huit heures.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : je me lève · quelle heure est-il ?", "10 min")}
{sub("A", "Lisez.", "4 min")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>se lever</th></tr>{tf}</table></div>
<div><div class="box" style="margin:0"><h4>LA RÈGLE</h4>Avec <i>se lever, se coucher, se doucher, se réveiller</i> : toujours un petit mot avant le verbe (<b>me, te, se, vous</b>).<br>Négation : Je <b>ne me lève pas</b> à six heures.</div></div></div>
<table style="margin-top:2mm"><tr>{th}</tr></table>
<div class="box"><h4>L'HEURE</h4><b>Il est quelle heure ?</b> → <b>Il est</b> … &nbsp;·&nbsp; <b>À quelle heure ?</b> → <b>à</b> sept heures &nbsp;·&nbsp; 1 h = <b>une</b> heure &nbsp;·&nbsp; 12 h = <b>midi</b> / <b>minuit</b></div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Et vous ? Écrivez.", "3 min")}
<p style="line-height:2.2">Je me lève à {A("sept heures…", "min-width:55mm")} .<br>Je me couche à {A("onze heures…", "min-width:55mm")} .</p>""",
    30, """<ol><li>A : lisez avec l'élève. <i>lève, lèves</i> se prononcent pareil ; <i>levez</i> n'a pas d'accent. Montrez les horloges : après la demie, on enlève (<i>moins le quart</i>).</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : puis demandez : <i>Et le dimanche ?</i></li></ol>""")

    # Page 4
    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je lève à sept heures.</td><td><b>Je me lève à sept heures.</b></td></tr>
<tr><td>C'est huit heures.</td><td><b>Il est huit heures.</b></td></tr>
<tr><td>Je dîne à huit.</td><td><b>Je dîne à huit heures.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["12.2", "12.3"])}
{sub("A", "Écoutez et répétez. Les activités.", "2 min", "12.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S122)}</div>
{sub("B", "Écoutez et répétez. L'heure et les phrases.", "3 min", "12.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S123)}</div>
<div class="box"><h4>LES SONS</h4>Liaison : <i>deux_heures</i> [døzœʁ], <i>trois_heures</i> [tʁwazœʁ], <i>huit_heures</i> [ɥitœʁ]. &nbsp;·&nbsp; Attention : <i>neuf_heures</i> [nœvœʁ], le <i>f</i> devient [v]. &nbsp;·&nbsp; <i>je me lève</i> [ʒəmlɛv].</div>""",
    36, """<ol><li>Erreurs : la première est la plus fréquente chez les Brésiliens. Répétez : <i>je <b>me</b> lève</i>.</li>
<li>4A : piste 12.2. 4B : piste 12.3. Dites des heures au hasard : l'élève montre l'horloge à la page 3.</li></ol>""")

    # Page 5
    hr = [(7, 0, "sept heures"), (10, 30, "dix heures et demie"), (2, 15, "deux heures et quart"), (5, 45, "six heures moins le quart")]
    th = "".join(f'<td style="width:25%;text-align:center">{clock(h, m, 24)}<br><span class="small">Il est</span><br>{A(w, "min-width:36mm")}</td>' for h, m, w in hr)
    pr = [("Je", "me", "réveille à six heures."), ("Tu", "te", "douches le matin."), ("Elle", "se", "couche à minuit."), ("Vous", "vous", "levez à quelle heure ?"),
          ("Il", "se", "lève à midi !"), ("Je ne", "me", "couche pas à neuf heures.")]
    pl = [f'<li value="{i+1}">{a} {A(x, "min-width:14mm")} {c}</li>' for i, (a, x, c) in enumerate(pr)]
    mt = [("Il est quelle heure ?", "c", "À huit heures."), ("Tu te lèves à quelle heure ?", "d", "Non, je me couche à minuit."),
          ("Vous dînez à quelle heure ?", "a", "Il est midi."), ("Tu te couches à dix heures ?", "b", "Je me lève à six heures.")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Il est quelle heure ? Écrivez.", "3 min")}
<table><tr>{th}</tr></table>
{sub("B", "Complétez : me, te, se ou vous.", "2 min")}
{twocol(pl, 4)}
{sub("C", "Reliez.", "3 min")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A : acceptez aussi <i>sept heures du matin</i>. B : le petit mot change avec la personne.</li>
<li>C : lisez les paires à voix haute.</li></ol>""")

    # Page 6
    day = [(7, 0, "se lever"), (7, 30, "prendre le petit-déjeuner"), (9, 0, "travailler"), (8, 0, "dîner"), (11, 0, "se coucher")]
    td = "".join(f'<td style="width:20%;text-align:center">{clock(h, m, 19)}<br><span class="small">{v}</span></td>' for h, m, v in day)
    mine = ["Je me lève", "Je prends le petit-déjeuner", "Je travaille", "Je dîne", "Je me couche"]
    ag = "".join(f'<tr><td style="width:40%"><b>{d}</b> à …</td><td><div class="wline"></div></td></tr>' for d in mine)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "La journée de Camila. Regardez et racontez.", "4 min")}
<table><tr>{td}</tr></table>
{"<p>"+A("Camila se lève à sept heures. Elle prend le petit-déjeuner à sept heures et demie. Elle travaille à neuf heures. Elle dîne à huit heures. Elle se couche à onze heures.", "min-width:160mm")+"</p>" if T else ""}
{sub("B", "Votre journée. Écrivez les heures. Puis répondez à l'enseignant et posez les questions.", "8 min")}
<table class="ck">{ag}</table>
<div class="msg"><b>A :</b> Vous vous levez à quelle heure ?<br><b>B :</b> Je me lève à six heures et demie. Et vous ?<br><b>A :</b> Moi, je me lève à sept heures.</div>""",
    28, """<ol><li>A : l'élève parle de Camila avec <i>elle</i> : <i>elle se lève, elle prend le petit-déjeuner</i> (formule), <i>elle travaille</i>.</li>
<li>B : d'abord vous posez les questions, puis l'élève. Racontez aussi votre vraie journée.</li></ol>""")

    # Page 7
    pc = [("Unité 10", "Je peux acheter un vêtement et dire la couleur."), ("Unité 11", "Je peux parler de mes projets (aller + infinitif)."),
          ("Unité 12", "Je peux demander et dire l'heure."), ("Unité 12", "Je peux raconter ma journée (je me lève …).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Je", "me", "douche."), ("Tu", "te", "réveilles."), ("Il", "se", "couche."), ("Vous", "vous", "levez.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:14mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez : me, te, se ou vous.</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Écrivez en lettres.</b> 9 h 30 : Il est {A("neuf heures et demie", "min-width:60mm")} .<br>4 h 15 : Il est {A("quatre heures et quart", "min-width:60mm")} .</p>
<p style="margin-top:2mm"><b>3. Votre journée : écrivez quatre phrases avec l'heure.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit sa journée (devoir 3). Dans l'unité 13 : le programme de la semaine, <i>C'est quoi le programme ?</i></p>""")

    b.extra("Transcriptions", f"""
{sub("12.1", "À quelle heure ? (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("12.2", "Les activités")}
<p>{" · ".join(S122)}</p>
{sub("12.3", "L'heure et les phrases")}
<p>{" · ".join(S123)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 12 - Ma journée")
