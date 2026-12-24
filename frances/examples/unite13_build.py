# Speak! Essentiel A1 - Unité 13 "C'est quoi le programme ?" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 5, Alter Ego 1 dossier 3): programme de la semaine, fréquence, consignes; adverbes de fréquence; impératif; avant / après.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 13", audio_json=os.path.join(HERE, "audio_fr-a1-unite-13.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'faire le ménage', 'ménage'), ('B', 'courir', 'courir'), ('C', 'nager', 'nager'), ('D', 'aller au cinéma', 'cinéma'),
          ('E', 'faire du vélo', 'vélo'), ('F', 'voir des amis', 'amis'), ('G', 'chanter', 'chanter'), ('H', 'faire du yoga', 'yoga')]

SCRIPT = [('Narratrice', "Dialogue un. Lundi soir, dans l'immeuble."), ('Camila', "Hugo, c'est quoi, ça ?"), ('Hugo', "C'est le programme du centre culturel. Il y a du yoga, de la natation et une chorale."), ('Camila', "Super ! Le yoga, c'est quand ?"), ('Hugo', 'Le mardi, à sept heures. Viens avec moi !'), ('Narratrice', 'Dialogue deux. Mercredi, au bureau.'), ('Camila', 'Thomas, tu fais du sport ?'), ('Thomas', 'Oui, je cours souvent, le matin, avant le travail.'), ('Camila', 'Et le soir ?'), ('Thomas', 'Après le travail ? Je vais parfois au cinéma. Je ne fais jamais le ménage !'), ('Narratrice', 'Dialogue trois. Mardi soir, au cours de yoga.'), ('Homme', 'Bonsoir ! Entrez et prenez un tapis.'), ('Homme', 'Fermez les yeux. Respirez.'), ('Homme', 'Camila, ne regardez pas Hugo !'), ('Camila', 'Pardon !')]
S132 = ['aller au cinéma', 'chanter', 'courir', 'faire du vélo', 'faire du yoga', 'faire le ménage', 'nager', 'voir des amis']
S133 = ['lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche', 'toujours … souvent', 'parfois … jamais', 'Je ne fais jamais de yoga.', 'avant le travail … après le travail', 'Entrez. Fermez les yeux. Respirez.', 'Viens avec moi !']
WEEK = [("lundi", "natation", "12 h 30"), ("mardi", "yoga", "19 h"), ("mercredi", "cuisine", "18 h"), ("jeudi", "chorale", "20 h"),
        ("vendredi", "cinéma", "20 h 30"), ("samedi", "vélo", "10 h"), ("dimanche", "danse", "16 h")]


def week():
    h = "".join(f'<th style="text-align:center;padding:1mm">{d}</th>' for d, _, _ in WEEK)
    c = "".join(f'<td style="text-align:center;padding:1.5mm 1mm" class="small"><b>{a}</b><br>{t}</td>' for _, a, t in WEEK)
    return f'<div class="box sand" style="margin:1.5mm 0"><h4>CENTRE CULTUREL DE LA CROIX-ROUSSE · LE PROGRAMME</h4><table style="margin:0;background:#fff"><tr>{h}</tr><tr>{c}</tr></table></div>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 13", "C'est quoi le programme ?", "La semaine, la fréquence et les consignes",
                       [("VOUS POUVEZ", "parler de votre semaine et comprendre des consignes"),
                        ("LANGUE", "toujours · souvent · parfois · jamais · avant / après · Entrez ! Fermez les yeux !"),
                        ("PRONONCIATION", "les jours de la semaine · fermez, respirez [e]")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("J'aime …", "nager, chanter…"), ("Je n'aime pas …", "faire le ménage…"), ("J'adore …", "voir des amis…")])
    b.page(f"""{sec(1, "Échauffement : les activités de la semaine", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "13.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 13.2. Montrez chaque photo ; l'élève répète et écrit l'activité. Révision de l'unité 12 : <i>Vous vous levez à quelle heure ?</i></li>
<li>B : <i>aimer / adorer + infinitif</i> (unité 11).</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 activités avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Le programme, la semaine de Thomas, le cours de yoga</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>La fréquence · <i>avant / après</i> · l'impératif</td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les activités · les jours et les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Le programme, la fréquence, les consignes</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Votre semaine · « Faites ! »</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : parler de sa semaine. Trois nouveautés : la fréquence (<i>toujours, souvent, parfois, jamais</i>) ; <i>avant / après</i> + nom ; l'impératif avec <i>vous</i> (et <i>Viens !</i> comme formule). L'impératif avec <i>tu</i> reste réceptif.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Lundi, Hugo montre à Camila le programme du centre culturel : le yoga, c'est le mardi à 19 h. Mercredi, au bureau, Thomas raconte sa semaine : il court souvent, va parfois au cinéma et ne fait jamais le ménage. Mardi suivant, au cours de yoga, le professeur donne les consignes ; Camila regarde Hugo !</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>Je jamais cours</i> ✗ → <b>Je ne cours jamais</b> (l'adverbe est après le verbe). &nbsp;·&nbsp; <i>Je fais jamais</i> : à l'écrit, gardez <b>ne</b>. &nbsp;·&nbsp; <b>le mardi</b> = « toda terça » ; <b>mardi</b> = « na terça » (pas de <i>en</i> ni <i>à</i>). &nbsp;·&nbsp; <i>après de</i> ✗ → <b>après le travail</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 13.1 Trois dialogues (lent et naturel) · Piste 13.2 Les activités · Piste 13.3 Les jours et les phrases</div>""")

    ag = [("Le yoga, c'est quel jour ?", "le mardi"), ("À quelle heure ?", "à sept heures (19 h)"), ("Il y a aussi …", "de la natation, une chorale")]
    pt = "".join(f'<tr><td>{q}</td><td>{A(x, "min-width:55mm")}</td></tr>' for q, x in ag)
    gp = [("Je cours", "souvent", ", avant le travail."), ("Je vais", "parfois", " au cinéma."), ("Je ne fais", "jamais", " le ménage !"),
          ("Bonsoir !", "Entrez", " et prenez un tapis."), ("", "Fermez", " les yeux."), ("Camila, ne", "regardez", " pas Hugo !")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : c'est quoi le programme ?", "10 min")}
<p>Camila découvre le centre culturel de son quartier.</p>
{audiocard(["13.1 · SLOW", "13.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Répondez.", "3 min", "13.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "13.1 · NATURAL")}
<div class="bank">Entrez · Fermez · jamais · parfois · regardez · souvent</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois. <i>La natation</i> = <i>nager</i>.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. Mimez les consignes du yoga.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    fr = [("toujours", "●●●●"), ("souvent", "●●●○"), ("parfois", "●○○○"), ("ne … jamais", "○○○○")]
    tf = "".join(f"<tr><td><b>{w}</b></td><td>{d}</td></tr>" for w, d in fr)
    im = [("Vous entrez.", "Entrez !"), ("Vous écoutez.", "Écoutez !"), ("Vous fermez les yeux.", "Fermez les yeux !"), ("Vous ne regardez pas.", "Ne regardez pas !")]
    ti = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td></tr>" for a, v in im)
    ck = [("Je nage", ["souvent", "avant"], "souvent", "."), ("Je ne chante", ["jamais", "toujours"], "jamais", "."), ("", ["Venez", "Vous venez"], "Venez", "!"), ("après", ["le", "de"], "le", "travail")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : la fréquence · avant / après · l'impératif", "10 min")}
{sub("A", "Lisez.", "4 min")}
<div class="two"><div><table style="margin:0"><tr><th>fréquence</th><th></th></tr>{tf}</table></div>
<div><table style="margin:0"><tr><th>présent</th><th>impératif</th></tr>{ti}</table></div></div>
<div class="box"><h4>LA RÈGLE</h4>La fréquence est <b>après le verbe</b> : Je cours <b>souvent</b>. Je <b>ne</b> cours <b>jamais</b>.<br><b>avant</b> ≠ <b>après</b> : avant le travail, après le dîner.<br><b>L'impératif</b> = une consigne : le verbe sans <i>vous</i> : <b>Entrez !</b> · avec un ami : <b>Viens !</b></div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Et vous ? Écrivez.", "3 min")}
<p style="line-height:2.2">Je {A("chante", "min-width:35mm")} souvent.<br>Je ne {A("cours", "min-width:35mm")} jamais.</p>""",
    30, """<ol><li>A : lisez avec l'élève. Faites un geste pour chaque consigne : l'élève comprend avant de produire.</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : puis demandez : <i>Et avant le travail ? Et après le dîner ?</i></li></ol>""")

    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je souvent cours.</td><td><b>Je cours souvent.</b></td></tr>
<tr><td>Je jamais nage.</td><td><b>Je ne nage jamais.</b></td></tr>
<tr><td>en mardi</td><td><b>mardi</b> · <b>le mardi</b> (chaque mardi)</td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["13.2", "13.3"])}
{sub("A", "Écoutez et répétez. Les activités.", "2 min", "13.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S132)}</div>
{sub("B", "Écoutez et répétez. Les jours et les phrases.", "3 min", "13.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S133)}</div>
<div class="box"><h4>LES SONS</h4><i>ferm<b>ez</b>, respir<b>ez</b>, entr<b>ez</b></i> : [e]. &nbsp;·&nbsp; <i>lun<b>di</b>, mar<b>di</b></i> : [di], pas « dji ». &nbsp;·&nbsp; <i>jeudi</i> [ʒødi] · <i>toujours</i> [tuʒuʁ] : le <i>s</i> final est muet.</div>""",
    36, """<ol><li>Erreurs : au Brésil, on dit « eu nunca corro » : en français, <i>jamais</i> va <b>après</b> le verbe.</li>
<li>4A : piste 13.2. 4B : piste 13.3. Dites un jour : l'élève dit le jour suivant.</li></ol>""")

    q = [("Le lundi, il y a", "natation"), ("La chorale, c'est le", "jeudi"), ("Le samedi, il y a", "vélo"), ("Le cinéma, c'est le", "vendredi")]
    ql = [f'<li value="{i+1}">{a} {A(x, "min-width:30mm")} .</li>' for i, (a, x) in enumerate(q)]
    ph = [("cours / souvent / Je", "Je cours souvent."), ("jamais / ne / Je / chante", "Je ne chante jamais."), ("parfois / Nous allons au cinéma / Je vais", "Je vais parfois au cinéma.")]
    ph[2] = ("au cinéma / parfois / Je vais", "Je vais parfois au cinéma.")
    pl = "".join(f'<li value="{i+1}">{a} → {A(x, "min-width:65mm")}</li>' for i, (a, x) in enumerate(ph))
    mt = [("Écoutez !", "c", "la porte"), ("Fermez !", "a", "Je ferme le livre."), ("Ouvrez !", "d", "J'ouvre le livre."), ("Écrivez !", "b", "J'écris.")]
    rs = ["Je ferme les yeux.", "J'écris.", "J'écoute.", "J'ouvre le livre."]
    ks = ["c", "a", "d", "b"]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(zip(["Écoutez !", "Fermez les yeux !", "Ouvrez le livre !", "Écrivez !"], ks, rs)))
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Lisez le programme. Complétez.", "3 min")}
{week()}
{twocol(ql, 3)}
{sub("B", "Mettez dans l'ordre.", "3 min")}
<ol>{pl}</ol>
{sub("C", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A : 12 h 30 = <i>midi et demie</i> ; 19 h = <i>sept heures du soir</i>.</li>
<li>C : après les paires, donnez les consignes : l'élève fait le geste.</li></ol>""")

    days = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
    ag = "".join(f'<tr><td style="width:24%"><b>{d}</b></td><td><div class="wline"></div></td></tr>' for d in days)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Votre semaine. Écrivez une activité par jour. Puis racontez.", "8 min")}
<table class="ck">{ag}</table>
<div class="msg"><b>A :</b> Qu'est-ce que vous faites le lundi ?<br><b>B :</b> Le lundi, après le travail, je nage. Et vous ?<br><b>A :</b> Moi, je ne nage jamais !</div>
{sub("B", "Vous êtes le professeur ! Donnez trois consignes à l'enseignant.", "4 min")}
<div class="bank">Écoutez · Fermez les yeux · Ouvrez le livre · Respirez · Chantez · Regardez</div>""",
    28, """<ol><li>A : posez aussi <i>Vous faites souvent du sport ? Qu'est-ce que vous faites avant le dîner ?</i></li>
<li>B : d'abord vous donnez les consignes, puis l'élève. Faites les gestes, avec humour.</li></ol>""")

    pc = [("Unité 11", "Je peux parler de mes projets (aller + infinitif)."), ("Unité 12", "Je peux dire l'heure et raconter ma journée."),
          ("Unité 13", "Je peux dire à quelle fréquence je fais une activité."), ("Unité 13", "Je comprends des consignes (Entrez ! Écoutez !).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Vous écoutez.", "Écoutez !"), ("Vous entrez.", "Entrez !"), ("Vous chantez.", "Chantez !"), ("Vous ne regardez pas.", "Ne regardez pas !")]
    hl = [f'<li value="{i+1}">{a} → {A(x, "min-width:30mm")}</li>' for i, (a, x) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Écrivez à l'impératif.</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Complétez : avant ou après ?</b><br>Je me douche {A("avant", "min-width:25mm")} le travail. Je regarde un film {A("après", "min-width:25mm")} le dîner.</p>
<p style="margin-top:2mm"><b>3. Votre semaine : écrivez quatre phrases avec toujours, souvent, parfois, jamais.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Devoir 2 : deux réponses sont possibles, acceptez-les. Au prochain cours : l'élève lit sa semaine (devoir 3). Dans l'unité 14 : <i>Ma famille</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("13.1", "C'est quoi le programme ? (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{'Le professeur' if n == 'Homme' else n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("13.2", "Les activités")}
<p>{" · ".join(S132)}</p>
{sub("13.3", "Les jours et les phrases")}
<p>{" · ".join(S133)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 13 - C'est quoi le programme")
