# Speak! Essentiel A1 - Unité 19 "Bonnes vacances" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 7): vacances, lieux, activités; comparaison plus / moins / aussi ... que; verbes en -ir au présent.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 19", audio_json=os.path.join(HERE, "audio_fr-a1-unite-19.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'la montagne', 'montagne'), ('B', "l'hôtel", 'hôtel'), ('C', 'la plage', 'plage'), ('D', 'le camping', 'camping'),
          ('E', 'le lac', 'lac'), ('F', 'la valise', 'valise'), ('G', 'la forêt', 'forêt'), ('H', 'la mer', 'mer')]

SCRIPT = [('Narratrice', "Dialogue un. En juin, au café de Nadia."), ('Nadia', "Camila, qu'est-ce que tu choisis pour les vacances ?"), ('Camila', "Je choisis Recife ! Il fait plus chaud qu'à Lyon."), ('Nadia', "Moi, j'hésite : la mer ou la montagne ?"), ('Narratrice', "Dialogue deux. Au bureau."), ('Thomas', "Nadia, la montagne est plus calme que la mer."), ('Nadia', "Oui, mais la mer est aussi belle que la montagne !"), ('Thomas', "En août, la plage est moins tranquille."), ('Nadia', "D'accord. Je choisis la montagne."), ('Narratrice', "Dialogue trois. Dans l'immeuble."), ('Camila', "Hugo, tu finis les examens quand ?"), ('Hugo', "Je finis vendredi. Après, c'est les vacances !"), ('Camila', "Qu'est-ce que tu choisis ? L'hôtel ?"), ('Hugo', "Non, le camping. C'est moins cher que l'hôtel."), ('Camila', "Bonnes vacances, Hugo !"), ('Hugo', "Merci ! Bonnes vacances à toi aussi !")]
S192 = ['le camping', 'la forêt', "l'hôtel", 'le lac', 'la mer', 'la montagne', 'la plage', 'la valise']
S193 = ['plus chaud que', 'moins cher que', 'aussi belle que', 'Je choisis la mer.', 'Vous choisissez quoi ?', 'Tu finis quand ?', 'Il finit vendredi.', 'Bonnes vacances !']


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    def cities():
        rows = [("", "Marseille (la mer)", "Chamonix (la montagne)"), ("Température en août", "30 °C", "22 °C"), ("Hôtel, une nuit", "90 €", "130 €"),
                ("Train depuis Lyon", "2 heures", "4 heures"), ("Habitants", "870 000", "9 000")]
        h = "".join(f"<th>{x}</th>" for x in rows[0])
        r = "".join(f"<tr><td>{a}</td><td><b>{b_}</b></td><td><b>{c}</b></td></tr>" for a, b_, c in rows[1:])
        return f'<table style="margin:0 0 2mm"><tr>{h}</tr>{r}</table>'

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 19", "Bonnes vacances", "Les lieux de vacances",
                       [("VOUS POUVEZ", "comparer des lieux et choisir vos vacances"),
                        ("LANGUE", "plus / moins / aussi … que · je choisis · vous finissez"),
                        ("PRONONCIATION", "il choisit · vous choisissez")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("En vacances, j'aime …", "la mer, la montagne"), ("Je dors …", "à l'hôtel, au camping"), ("Dans ma valise, il y a …", "un tee-shirt, un pull")])
    b.page(f"""{sec(1, "Échauffement : les vacances", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "19.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 19.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 17 : <i>La vaisselle, qui la fait chez vous ?</i></li>
<li>B : <i>je dors</i> est une formule ici.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de vacances avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Trois choix de vacances</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>plus, moins, aussi … que</i> · <i>choisir, finir</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les vacances · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Comparer et conjuguer</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Marseille ou Chamonix ?</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : comparer pour choisir. Trois nouveautés : les lieux de vacances ; <i>plus / moins / aussi … que</i> ; <i>choisir</i> et <i>finir</i> au présent.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>En juin, Camila choisit Recife. Nadia hésite entre la mer et la montagne ; Thomas l'aide à choisir. Hugo finit ses examens vendredi et part au camping.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« mais quente <b>do que</b> » → <b>plus chaud que</b> (jamais <i>de</i>). &nbsp;·&nbsp; <i>Que</i> + voyelle → <b>qu'</b> : <i>qu'à Lyon</i>. &nbsp;·&nbsp; L'adjectif s'accorde : <i>la mer est plus bell<b>e</b></i>. &nbsp;·&nbsp; <i>meilleur</i> (« melhor ») est seulement réceptif.</div>
<div class="box"><h4>AUDIO</h4>Piste 19.1 Trois dialogues (lent et naturel) · Piste 19.2 Les vacances · Piste 19.3 Les phrases</div>""")

    q = [("Camila choisit …", "Recife"), ("À Recife, il fait plus …", "chaud qu'à Lyon"), ("Nadia hésite : la mer ou …", "la montagne")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("La montagne est plus", "calme", " que la mer."), ("La mer est", "aussi", " belle que la montagne."), ("En août, la plage est", "moins", " tranquille."),
          ("Je", "finis", " vendredi."), ("C'est moins", "cher", " que l'hôtel."), ("Bonnes", "vacances", ", Hugo !")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : quelles vacances ?", "10 min")}
<p>C'est juin. Tout le monde pense aux vacances.</p>
{audiocard(["19.1 · SLOW", "19.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "19.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "19.1 · NATURAL")}
<div class="bank">aussi · calme · cher · finis · moins · vacances</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. Montrez avec la main : <i>plus</i> (en haut), <i>moins</i> (en bas), <i>aussi</i> (égal).</li>
<li>C : les dialogues sont à la dernière page. L'élève est Hugo, puis on change.</li></ol>""")

    tc = "".join(f"<tr><td style='width:14mm;text-align:center'><b>{a}</b></td><td><b>{v}</b></td><td>{e}</td></tr>" for a, v, e in
                 [("+", "plus … que", "Recife est <u>plus</u> chaud <u>que</u> Lyon."), ("−", "moins … que", "Le camping est <u>moins</u> cher <u>que</u> l'hôtel."), ("=", "aussi … que", "La mer est <u>aussi</u> belle <u>que</u> la montagne.")])
    vt = "".join(f"<tr><td>{p}</td><td><b>{a}</b></td><td><b>{c}</b></td></tr>" for p, a, c in
                 [("je", "choisis", "finis"), ("tu", "choisis", "finis"), ("il / elle", "choisit", "finit"), ("vous", "choisissez", "finissez")])
    ck = [("Plus chaud", ["que", "de"], "que", "Lyon."), ("La plage est plus", ["beau", "belle"], "belle", "."), ("Vous", ["choisez", "choisissez"], "choisissez", "?"), ("Il", ["finit", "finis"], "finit", "vendredi.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : comparer et choisir", "10 min")}
{sub("A", "Lisez : comparer.", "3 min")}
<table style="margin:0 0 2mm">{tc}</table>
{sub("B", "Lisez : choisir, finir.", "2 min")}
<table style="margin:0"><tr><th></th><th>choisir</th><th>finir</th></tr>{vt}</table>
<div class="box"><h4>LA RÈGLE</h4><b>plus / moins / aussi + adjectif + que</b> (qu' devant une voyelle). L'adjectif s'accorde.<br>Verbes en <b>-ir</b> : -is, -is, -it, <b>-issez</b>.</div>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "2 min")}
<p style="line-height:2.2">Ma ville est plus {A("grande, calme…", "min-width:30mm")} que {A("Lyon", "min-width:30mm")} .<br>Pour les vacances, je choisis {A("la mer…", "min-width:50mm")} .</p>""",
    24, """<ol><li>A : comparez deux objets sur la table (<i>le livre est plus grand que le stylo</i>).</li>
<li>C : l'élève lit la phrase complète à voix haute.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>plus chaud de Lyon</td><td><b>plus chaud que Lyon</b></td></tr>
<tr><td>La mer est plus beau.</td><td><b>La mer est plus belle.</b></td></tr>
<tr><td>Vous choisez quoi ?</td><td><b>Vous choisissez quoi ?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["19.2", "19.3"])}
{sub("A", "Écoutez et répétez. Les vacances.", "2 min", "19.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "19.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>LES SONS</h4><i>je choisis, il choisit</i> [ʃwazi] : pas de <i>s</i>, pas de <i>t</i>. &nbsp;·&nbsp; <i>vous choisissez</i> [ʃwazise] : on entend le [s]. &nbsp;·&nbsp; <i>moins</i> [mwɛ̃] : voyelle nasale.</div>""",
    36, """<ol><li>Erreurs : la première est la plus fréquente. Répétez : <i>plus chaud <b>que</b></i>.</li>
<li>4A : piste 19.2. 4B : piste 19.3.</li></ol>""")

    pr = [("Le camping / cher / l'hôtel (−)", "Le camping est moins cher que l'hôtel."), ("La plage / calme / la forêt (−)", "La plage est moins calme que la forêt."),
          ("La montagne / haute / la colline (+)", "La montagne est plus haute que la colline."), ("Le lac / beau / la mer (=)", "Le lac est aussi beau que la mer.")]
    pl = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:110mm")}</li>' for i, (a, x) in enumerate(pr)]
    vb = [("Je", "choisis", "le train.", "choisir"), ("Vous", "finissez", "quand ?", "finir"), ("Elle", "choisit", "un hôtel.", "choisir"), ("Tu", "finis", "à six heures.", "finir")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")} {c} <span class="small">({n})</span></li>' for i, (a, x, c, n) in enumerate(vb)]
    od = [("vacances / Bonnes / !", "Bonnes vacances !"), ("choisissez / quoi / Vous / ?", "Vous choisissez quoi ?")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:100mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Comparez : + plus, − moins, = aussi.", "3 min")}
<ol style="line-height:1.9">{"".join(pl)}</ol>
{sub("B", "Complétez avec le verbe.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "2 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : attention à l'accord : <i>calme, haute, beau</i>.</li>
<li>B : faites épeler <i>finissez</i> (deux <i>s</i>).</li></ol>""")

    qs = [("chaud", "Marseille est plus chaude que Chamonix."), ("cher (l'hôtel)", "L'hôtel à Chamonix est plus cher qu'à Marseille."), ("loin de Lyon", "Chamonix est plus loin que Marseille."), ("grand", "Chamonix est moins grande que Marseille.")]
    qt = "".join(f'<tr><td style="width:30%"><b>{a}</b></td><td>{A(x, "min-width:105mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez. Comparez les deux villes.", "6 min")}
{cities()}
<table class="ck">{qt}</table>
{sub("B", "Vos vacances : choisissez et expliquez à l'enseignant.", "6 min")}
<div class="msg"><b>A :</b> Vous choisissez quoi, la mer ou la montagne ?<br><b>B :</b> Je choisis la montagne. C'est plus calme que la mer. Et vous ?</div>
<div class="bank">Je choisis … · C'est plus … que … · C'est moins … que … · Je dors à l'hôtel / au camping.</div>""",
    24, """<ol><li>A : <i>une ville</i> est féminin : <i>chaude, grande</i>. Les chiffres sont des exemples.</li>
<li>B : relancez : <i>Vous finissez le travail quand ? Qu'est-ce qu'il y a dans votre valise ?</i></li></ol>""")

    pc = [("Unité 16", "Je peux dire où sont les objets."), ("Unité 17", "Je peux dire une règle."),
          ("Unité 19", "Je peux comparer deux lieux."), ("Unité 19", "Je peux dire ce que je choisis.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("La mer est plus belle", "que", "le lac."), ("Le camping est", "moins", "cher que l'hôtel. (−)"), ("Vous", "choisissez", "la plage ? (choisir)"), ("Il", "finit", "à midi. (finir)")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Comparez votre ville et une autre ville (deux phrases).</b></p>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Vos vacances idéales : écrivez quatre phrases.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit ses vacances idéales (devoir 3).</p>""")

    b.extra("Transcriptions", f"""
{sub("19.1", "Quelles vacances ? (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("19.2", "Les vacances")}
<p>{" · ".join(S192)}</p>
{sub("19.3", "Les phrases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 19 - Bonnes vacances")
