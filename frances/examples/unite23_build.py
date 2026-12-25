# Speak! Essentiel A1 - Unité 23 "Beau travail !" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 7): travail, études, expérience; depuis, pendant, il y a; très, trop, assez.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 23", audio_json=os.path.join(HERE, "audio_fr-a1-unite-23.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'la réunion', 'réunion'), ('B', 'le cahier', 'cahier'), ('C', 'le téléphone', 'téléphone'), ('D', "l'agenda", 'agenda'),
          ('E', "l'entretien", 'entretien'), ('F', "l'université", 'université'), ('G', 'le bureau', 'bureau'), ('H', "l'ordinateur", 'ordinateur')]

SCRIPT = [('Narratrice', "Dialogue un. Au bureau."), ('Thomas', "Camila, tu travailles ici depuis un an. Beau travail !"), ('Camila', "Déjà un an ! Merci, Thomas."), ('Thomas', "Tu aimes ton travail ?"), ('Camila', "Oui, il est très intéressant."), ('Narratrice', "Dialogue deux. Au café de Nadia."), ('Nadia', "Camila, et au Brésil, qu'est-ce que tu as fait ?"), ('Camila', "J'ai étudié le design pendant quatre ans, à Recife."), ('Nadia', "Et après ?"), ('Camila', "Après, j'ai travaillé pendant cinq ans."), ('Narratrice', "Dialogue trois. Dans l'immeuble."), ('Hugo', "Demain, j'ai un entretien. Je suis trop stressé !"), ('Camila', "Tu as de l'expérience ?"), ('Hugo', "Un peu. J'ai fait un stage il y a six mois."), ('Camila', "C'est assez pour commencer. Bon courage !")]
S232 = ["l'agenda", 'le bureau', 'le cahier', "l'entretien", "l'ordinateur", 'la réunion', 'le téléphone', "l'université"]
S233 = ['depuis un an', 'pendant quatre ans', 'il y a six mois', "Je travaille ici depuis un an.", "J'ai étudié pendant quatre ans.", "C'est très intéressant.", 'Je suis trop stressé.', 'Beau travail !']


def line3():
    pts = [("il y a 6 mois", "J'ai fait un stage.", "un moment passé"), ("pendant 4 ans", "J'ai étudié.", "une durée finie"), ("depuis 1 an", "Je travaille ici.", "ça continue")]
    c = "".join(f'<td style="width:33%;text-align:center;border-top:2.5px solid {"#b5793a" if i == 2 else "#176074"};padding:1.5mm 1mm" class="small"><b>{a}</b><br>{v}<br><i>{d}</i></td>' for i, (a, v, d) in enumerate(pts))
    return f'<table style="margin:2mm 0;background:#fff"><tr>{c}</tr></table>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 23", "Beau travail !", "Le travail et les études",
                       [("VOUS POUVEZ", "parler de vos études et de votre expérience"),
                        ("LANGUE", "depuis · pendant · il y a · très · trop · assez"),
                        ("PRONONCIATION", "très × trop · depuis")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Je travaille comme …", "professeur, ingénieur"), ("J'ai étudié …", "le droit, l'informatique"), ("Mon travail est …", "intéressant, difficile")])
    b.page(f"""{sec(1, "Échauffement : le travail", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "23.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 23.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 22 : <i>Donnez-moi un conseil.</i></li>
<li>B : aidez avec le nom du métier (unité 05).</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots du travail avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Un an à Lyon, les études, un entretien</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>depuis, pendant, il y a</i> · <i>très, trop, assez</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Le travail · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>La durée et l'intensité</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Le parcours de Camila et le vôtre</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : dire depuis quand et pendant combien de temps. Trois nouveautés : <i>depuis</i> ; <i>pendant / il y a</i> ; <i>très, trop, assez</i>.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Camila travaille à l'agence depuis un an. Au café, elle raconte à Nadia ses études à Recife. Hugo a un entretien demain : il est trop stressé, mais il a fait un stage il y a six mois.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« trabalho aqui <b>há</b> um ano » → <b>je travaille ici depuis un an</b> (présent). &nbsp;·&nbsp; « <b>há</b> seis meses » (passado) → <b>il y a six mois</b>. &nbsp;·&nbsp; <i>trop</i> = « demais » (problème) ; <i>très</i> = « muito ».</div>
<div class="box"><h4>AUDIO</h4>Piste 23.1 Trois dialogues (lent et naturel) · Piste 23.2 Le travail · Piste 23.3 Les phrases</div>""")

    q = [("Camila travaille à l'agence depuis …", "un an"), ("Son travail est très …", "intéressant"), ("Thomas dit : « Beau … ! »", "travail")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("J'ai étudié le design", "pendant", " quatre ans."), ("J'ai travaillé pendant", "cinq", " ans."), ("Demain, j'ai un", "entretien", "."),
          ("Je suis", "trop", " stressé !"), ("J'ai fait un stage", "il y a", " six mois."), ("C'est", "assez", " pour commencer.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : un an déjà !", "10 min")}
<p>Camila, un an à Lyon.</p>
{audiocard(["23.1 · SLOW", "23.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "23.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "23.1 · NATURAL")}
<div class="bank">assez · cinq · entretien · il y a · pendant · trop</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    it = "".join(f"<tr><td style='width:24mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in [("assez", "Le film est <u>assez</u> long. (un peu)"), ("très", "Mon travail est <u>très</u> intéressant. (beaucoup)"), ("trop", "Le café est <u>trop</u> chaud. (problème !)")])
    ck = [("J'habite ici", ["depuis", "pendant"], "depuis", "un an."), ("J'ai étudié", ["depuis", "pendant"], "pendant", "quatre ans."), ("Il est parti", ["il y a", "depuis"], "il y a", "une heure."), ("C'est", ["très", "trop"], "trop", "cher : non !")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : le temps et l'intensité", "10 min")}
{sub("A", "Regardez.", "3 min")}
{line3()}
<div class="box"><h4>LA RÈGLE</h4><b>depuis</b> + durée : avec le <b>présent</b> (ça continue). &nbsp; <b>pendant</b> : la durée d'une action. &nbsp; <b>il y a</b> : avec le <b>passé composé</b>.<br>Question : <b>Depuis quand ? Pendant combien de temps ?</b></div>
{sub("B", "Lisez : très, trop, assez.", "2 min")}
<table style="margin:0">{it}</table>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "2 min")}
<p style="line-height:2.2">J'apprends le français depuis {A("six mois", "min-width:45mm")} .</p>""",
    18, """<ol><li>A : montrez avec la main : passé fini, ou flèche jusqu'à aujourd'hui.</li>
<li>C : l'élève lit la phrase complète.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je travaille ici il y a un an.</td><td><b>Je travaille ici depuis un an.</b></td></tr>
<tr><td>J'ai arrivé depuis six mois.</td><td><b>Je suis arrivé il y a six mois.</b></td></tr>
<tr><td>C'est très cher, je ne peux pas !</td><td><b>C'est trop cher, je ne peux pas !</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["23.2", "23.3"])}
{sub("A", "Écoutez et répétez. Le travail.", "2 min", "23.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S232)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "23.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S233)}</div>
<div class="box"><h4>LES SONS</h4><i>très</i> [tʁɛ] · <i>trop</i> [tʁo] : le <i>s</i> et le <i>p</i> sont muets. &nbsp;·&nbsp; <i>depuis</i> [dəpɥi]. &nbsp;·&nbsp; <i>six mois</i> [simwa], <i>six ans</i> [sizɑ̃].</div>""",
    36, """<ol><li>Erreurs : la première est la plus fréquente. Répétez : <i><b>depuis</b> un an</i>.</li>
<li>4A : piste 23.2. 4B : piste 23.3.</li></ol>""")

    pr = [("J'habite à Lyon", "depuis", "un an."), ("Hugo a fait un stage", "il y a", "six mois."), ("Camila a étudié", "pendant", "quatre ans."), ("Thomas travaille là", "depuis", "trois ans.")]
    pl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {e}</li>' for i, (a, x, e) in enumerate(pr)]
    vb = [("Le bus est", "trop", "plein : je ne monte pas."), ("Ce film est", "très", "bon. J'adore !"), ("Il fait", "assez", "chaud : un tee-shirt, ça va.")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("depuis / travaille / un an / Je / ici", "Je travaille ici depuis un an."), ("un stage / il y a / J'ai / six mois / fait", "J'ai fait un stage il y a six mois.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez : depuis, pendant, il y a.", "3 min")}
<ol style="line-height:1.8">{"".join(pl)}</ol>
{sub("B", "Complétez : très, trop, assez.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "2 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : demandez : <i>ça continue ?</i></li>
<li>B : lisez la fin de la phrase avant de choisir.</li></ol>""")

    cv = [("Études de design, à Recife", "pendant 4 ans"), ("Graphiste, à Recife", "pendant 5 ans"), ("Arrivée à Lyon", "il y a 1 an"), ("Graphiste à l'agence", "depuis 1 an"), ("Club de tennis", "depuis 10 mois")]
    cvt = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td></tr>" for a, v in cv)
    qs = [("Qu'est-ce que Camila a étudié ?", "Elle a étudié le design."), ("Pendant combien de temps ?", "Pendant quatre ans."), ("Quand est-elle arrivée à Lyon ?", "Il y a un an."), ("Depuis quand joue-t-elle au club ?", "Depuis dix mois.")]
    qt = "".join(f'<tr><td style="width:44%"><b>{a}</b></td><td>{A(x, "min-width:80mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez le parcours de Camila. Répondez.", "6 min")}
<table style="margin:0 0 2mm"><tr><th>Camila Souza</th><th>Quand ?</th></tr>{cvt}</table>
<table class="ck">{qt}</table>
{sub("B", "Un entretien. Jouez avec l'enseignant.", "6 min")}
<div class="msg"><b>A :</b> Depuis quand travaillez-vous ?<br><b>B :</b> Je travaille depuis trois ans. Avant, j'ai étudié pendant quatre ans.</div>
<div class="bank">J'ai étudié … · pendant … ans · Je travaille … depuis … · J'ai fait un stage il y a … · C'est très intéressant.</div>""",
    24, """<ol><li>A : les questions avec inversion (<i>est-elle, joue-t-elle</i>) sont à reconnaître seulement.</li>
<li>B : l'élève répond, puis pose les questions.</li></ol>""")

    pc = [("Unité 21", "Je peux dire où j'ai mal."), ("Unité 22", "Je peux donner un conseil."),
          ("Unité 23", "Je peux dire depuis quand je fais une chose."), ("Unité 23", "Je peux parler de mon expérience.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("J'habite ici", "depuis", "deux ans. (ça continue)"), ("J'ai dormi", "pendant", "huit heures."), ("Elle est arrivée", "il y a", "une heure."), ("Le thé est", "trop", "chaud : attention !")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Depuis quand habitez-vous dans votre ville ?</b></p>
<div class="wline"></div>
<p style="margin-top:2mm"><b>3. Présentez votre parcours en quatre phrases (études, travail).</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit son parcours (devoir 3).</p>""")

    b.extra("Transcriptions", f"""
{sub("23.1", "Un an déjà ! (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("23.2", "Le travail")}
<p>{" · ".join(S232)}</p>
{sub("23.3", "Les phrases")}
<p>{" · ".join(S233)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 23 - Beau travail")
