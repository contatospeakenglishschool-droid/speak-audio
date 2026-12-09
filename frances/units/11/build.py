# Speak! Essentiel A1 - Unité 11 "Ce week-end" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 4, Alter Ego 1 dossiers 4-5): plans, recent events; futur proche (aller + inf.) and passé récent (venir de + inf.); ce / cet / cette / ces.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 11", audio_json=os.path.join(HERE, "audio_fr-a1-unite-11.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'lire', 'lire'), ('B', 'dormir', 'dormir'), ('C', 'regarder un film', 'film'), ('D', 'cuisiner', 'cuisiner'),
          ('E', 'faire les courses', 'courses'), ('F', 'visiter un musée', 'musée'), ('G', 'danser', 'danser'), ('H', 'jouer au tennis', 'tennis')]

SCRIPT = [("Narratrice", "Dialogue un. Vendredi, au bureau."), ("Thomas", "Camila, qu'est-ce que tu vas faire ce week-end ?"),
          ("Camila", "Samedi, je vais jouer au tennis au club. Et dimanche, je vais visiter le musée des Confluences."),
          ("Thomas", "Super ! Moi, ce week-end, je vais dormir ! Et ce soir, je vais regarder un film."),
          ("Narratrice", "Dialogue deux. Samedi, au café de Nadia."), ("Nadia", "Salut, Camila ! Ça va ?"),
          ("Camila", "Oui ! Je viens de jouer au tennis avec Sophie."), ("Nadia", "Super ! Cet après-midi, je vais faire les courses. Tu viens ?"),
          ("Camila", "Non, merci. Je vais cuisiner pour Madame Lefèvre."),
          ("Narratrice", "Dialogue trois. Dimanche soir, dans l'immeuble."), ("Hugo", "Camila, tu viens de visiter le musée ?"),
          ("Camila", "Oui, je viens de visiter le musée des Confluences. C'est super !"), ("Hugo", "Et cette semaine, tu vas travailler beaucoup ?"),
          ("Camila", "Oui ! Mais cet été, je vais aller à Recife."), ("Hugo", "Super !")]
S112 = ["cuisiner", "danser", "dormir", "faire les courses", "jouer au tennis", "lire", "regarder un film", "visiter un musée"]
S113 = ["Qu'est-ce que tu vas faire ce week-end ?", "Je vais jouer au tennis.", "Je vais dormir !", "Je viens de visiter le musée.",
        "ce soir … ce week-end", "cet après-midi … cet été", "cette semaine … ces vacances"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Page 1
    cover = cover_html(T, "NIVEAU A1 · UNITÉ 11", "Ce week-end", "Les projets et les activités",
                       [("VOUS POUVEZ", "dire ce que vous allez faire et ce que vous venez de faire"),
                        ("LANGUE", "je vais jouer · je viens de jouer · ce soir, cet été, cette semaine, ces vacances"),
                        ("PRONONCIATION", "vais / viens · la liaison cet_été")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Le week-end, j'aime …", "lire, dormir…"), ("Je n'aime pas …", "faire les courses…"), ("J'adore …", "danser…")])
    b.page(f"""{sec(1, "Échauffement : les activités du week-end", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "11.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 11.2. Montrez chaque photo ; l'élève répète et écrit l'activité. Ce sont des infinitifs (comme « ler, dormir »). Révision de l'unité 10 : <i>Qu'est-ce que vous portez aujourd'hui ?</i></li>
<li>B : <i>aimer / adorer + infinitif</i> (unité 04 avec un nom ; ici avec un verbe) : <i>J'aime lire. J'adore danser.</i></li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 activités du week-end avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Le week-end de Camila : vendredi, samedi, dimanche</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>aller</i> + infinitif · <i>venir de</i> + infinitif · <i>ce / cet / cette / ces</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les activités · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Futur proche, démonstratifs, relier</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Votre agenda du week-end · Qu'est-ce que vous venez de faire ?</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : parler du week-end. Trois nouveautés : le futur proche <i>aller + infinitif</i> (facile : c'est comme « vou jogar » ; <i>je vais, tu vas, vous allez</i> viennent de l'unité 06) ; le passé récent <i>venir de + infinitif</i> (= « acabar de ») ; <i>ce / cet / cette / ces</i> avec les mots du temps. <i>Tu viens ?</i> (= « você vem ? ») est une formule.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Vendredi au bureau, Thomas demande à Camila ses projets : samedi tennis, dimanche le musée des Confluences ; lui, il va dormir. Samedi, au café, Camila vient de jouer au tennis avec Sophie (unité 05) ; Nadia va faire les courses, Camila va cuisiner pour Madame Lefèvre. Dimanche soir, Hugo : Camila vient de visiter le musée, et cet été elle va aller à Recife.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>Je vais à jouer</i> ✗ → <b>Je vais jouer</b> (pas de <i>à</i>, comme en portugais). &nbsp;·&nbsp; <i>Je viens jouer</i> ≠ <b>Je viens de jouer</b> : sans <i>de</i>, c'est « venho jogar » ! &nbsp;·&nbsp; <i>ce été</i> ✗ → <b>cet été</b> (devant une voyelle). &nbsp;·&nbsp; Négation : <b>Je ne vais pas</b> travailler.</div>
<div class="box"><h4>AUDIO</h4>Piste 11.1 Trois dialogues (lent et naturel) · Piste 11.2 Les activités · Piste 11.3 Les phrases</div>""")

    # Page 2
    pl = [("Camila", "samedi", "jouer au tennis"), ("Camila", "dimanche", "visiter le musée"), ("Thomas", "ce week-end", "dormir"), ("Thomas", "ce soir", "regarder un film")]
    pt = "".join(f'<tr><td>{w}</td><td>{q}</td><td>{A(x, "min-width:42mm")}</td></tr>' for w, q, x in pl)
    gp = [("Je viens", "de", " jouer au tennis avec Sophie."), ("", "Cet", " après-midi, je vais faire les courses."), ("Je vais", "cuisiner", " pour Madame Lefèvre."),
          ("Je viens de", "visiter", " le musée des Confluences."), ("Et", "cette", " semaine, tu vas travailler beaucoup ?"), ("Mais cet été, je vais", "aller", " à Recife.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : le week-end de Camila", "10 min")}
<p>Vendredi, samedi, dimanche : le week-end de Camila à Lyon.</p>
{audiocard(["11.1 · SLOW", "11.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Qu'est-ce qu'ils vont faire ? Complétez.", "3 min", "11.1 · SLOW")}
<table class="ck" style="width:80%"><tr><th>Qui ?</th><th>Quand ?</th><th>Qu'est-ce qu'il / elle va faire ?</th></tr>{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "11.1 · NATURAL")}
<div class="bank">aller · Cet · cette · cuisiner · de · visiter</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois. Le musée des Confluences est un grand musée de Lyon (sciences et sociétés).</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. Faites remarquer : <i>je <b>vais</b> faire</i> (après) / <i>je <b>viens de</b> jouer</i> (avant, juste maintenant).</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    # Page 3 (explanation first: 3A explanation, 3B check, 3C practice)
    fp = [("je", "vais", "viens de"), ("tu", "vas", "viens de"), ("il / elle", "va", "vient de"), ("vous", "allez", "venez de")]
    tf = "".join(f"<tr><td>{p}</td><td><b>{a}</b> jouer</td><td><b>{v}</b> jouer</td></tr>" for p, a, v in fp)
    dm = [("ce", "masculin", "ce soir · ce week-end"), ("cet", "masc. + voyelle", "cet après-midi · cet été"), ("cette", "féminin", "cette semaine"), ("ces", "pluriel", "ces vacances")]
    td = "".join(f"<tr><td><b>{a}</b></td><td class='small'>{g}</td><td>{e}</td></tr>" for a, g, e in dm)
    ck = [("Demain, je", ["vais", "viens de"], "vais", "jouer au tennis."), ("Je viens", ["de", "à"], "de", "visiter le musée."),
          ("", ["cet", "cette"], "cet", "après-midi"), ("", ["cette", "ce"], "cette", "semaine")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : le futur proche · venir de · ce / cet / cette / ces", "10 min")}
{sub("A", "Lisez.", "4 min")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>après : aller + inf.</th><th>avant : venir de + inf.</th></tr>{tf}</table></div>
<div><table style="margin:0"><tr><th colspan="3">ce / cet / cette / ces</th></tr>{td}</table></div></div>
<div class="box"><h4>LA RÈGLE</h4><b>aller + infinitif</b> = un projet (« vou jogar ») : Je <b>vais jouer</b> au tennis samedi. &nbsp;·&nbsp; <b>venir de + infinitif</b> = juste avant (« acabei de jogar ») : Je <b>viens de jouer</b>. &nbsp;·&nbsp; Négation : Je <b>ne vais pas</b> travailler. &nbsp;·&nbsp; <b>ce / cet / cette / ces</b> = « este / esta / estes » : <b>cet</b> devant une voyelle (cet été).</div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Et vous ? Écrivez.", "3 min")}
<p style="line-height:2.2">Ce week-end, je vais {A("dormir, jouer au tennis…", "min-width:60mm")} .<br>Aujourd'hui, je viens de {A("travailler, manger…", "min-width:55mm")} .</p>""",
    30, """<ol><li>A : lisez les tableaux avec l'élève. <i>aller</i> et <i>venir</i> sont irréguliers : seulement ces formes pour l'instant. Montrez la ligne du temps : <i>je viens de</i> ← maintenant → <i>je vais</i>.</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : acceptez aussi la négation : <i>Ce week-end, je ne vais pas travailler.</i></li></ol>""")

    # Page 4
    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je vais à jouer au tennis.</td><td><b>Je vais jouer au tennis.</b></td></tr>
<tr><td>Je viens jouer au tennis. (= « acabei de »)</td><td><b>Je viens de jouer au tennis.</b></td></tr>
<tr><td>ce été</td><td><b>cet été</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["11.2", "11.3"])}
{sub("A", "Écoutez et répétez. Les activités.", "2 min", "11.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S112)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "11.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S113)}</div>
<div class="box"><h4>LES SONS</h4><i>je <b>vais</b></i> [vɛ] ≠ <i>je <b>viens</b></i> [vjɛ̃] : écoutez bien, le sens change ! &nbsp;·&nbsp; Liaison : <i>cet_été</i> [sɛtete], <i>cet_après-midi</i> [sɛtapʁɛmidi]. &nbsp;·&nbsp; <i>ce</i> [sə] / <i>ces</i> [se]. &nbsp;·&nbsp; <i>vous_allez</i> [vuzale].</div>""",
    36, """<ol><li>Erreurs : la deuxième est importante : <i>je viens jouer</i> existe, mais veut dire « venho jogar ».</li>
<li>4A : piste 11.2. 4B : piste 11.3. Dictez <i>je vais / je viens</i> au hasard : l'élève dit « après » ou « avant ».</li></ol>""")

    # Page 5
    tr = [("Je cuisine.", "je vais cuisiner."), ("Tu danses.", "tu vas danser."), ("Il regarde un film.", "il va regarder un film."), ("Vous visitez le musée.", "vous allez visiter le musée.")]
    tl = [f'<li value="{i+1}">{a} → Demain, {A(x, "min-width:52mm")}</li>' for i, (a, x) in enumerate(tr)]
    dw = [("ce", "soir"), ("cette", "semaine"), ("cet", "après-midi"), ("ces", "vacances"), ("ce", "week-end"), ("cet", "été")]
    dl = [f'<li value="{i+1}">{A(a, "min-width:14mm")} {w}</li>' for i, (a, w) in enumerate(dw)]
    mt = [("Qu'est-ce que tu vas faire ce soir ?", "c", "Oui, dimanche."), ("Tu viens de jouer au tennis ?", "d", "Je vais aller au Brésil."),
          ("Vous allez visiter le musée ?", "a", "Je vais regarder un film."), ("Et cet été ?", "b", "Oui, avec Sophie.")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Demain ! Écrivez avec aller + infinitif.", "3 min")}
<ol>{"".join(tl)}</ol>
{sub("B", "Complétez : ce, cet, cette ou ces ?", "2 min")}
{twocol(dl, 4)}
{sub("C", "Reliez.", "3 min")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A : le verbe conjugué devient infinitif : <i>je cuisine → je vais cuisiner</i>. B : <i>après-midi</i> et <i>été</i> commencent par une voyelle → <i>cet</i>.</li>
<li>C : lisez les paires à voix haute : ce sont les questions de la page 6.</li></ol>""")

    # Page 6
    days = ["Vendredi soir", "Samedi", "Dimanche"]
    ag = "".join(f'<tr><td style="width:24%"><b>{d}</b></td><td><div class="wline"></div></td></tr>' for d in days)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Votre agenda du week-end. Écrivez. Puis répondez à l'enseignant.", "6 min")}
<table class="ck">{ag}</table>
<div class="msg"><b>A :</b> Qu'est-ce que vous allez faire samedi ?<br><b>B :</b> Samedi, je vais faire les courses et je vais lire.<br><b>A :</b> Et dimanche ?<br><b>B :</b> Dimanche, je ne vais pas travailler ! Je vais dormir.</div>
{sub("B", "Aujourd'hui, qu'est-ce que vous venez de faire ? Dites trois choses. Puis posez la question à l'enseignant.", "6 min")}
<p style="line-height:2.2">Je viens de {A("manger, travailler, parler avec…", "min-width:75mm")} .<br>L'enseignant(e) vient de {A("…", "min-width:70mm")} .</p>""",
    28, """<ol><li>A : l'élève écrit trois projets, puis répond. Posez aussi la question au <i>tu</i> si vous le tutoyez. Racontez votre week-end : l'élève pose les questions.</li>
<li>B : <i>Je viens de</i> + infinitif. Répondez aussi aux questions de l'élève (<i>Vous venez de manger ?</i>).</li></ol>""")

    # Page 7
    pc = [("Unité 08", "Je peux acheter au marché et demander un prix."), ("Unité 10", "Je peux acheter un vêtement et dire la couleur."),
          ("Unité 11", "Je peux dire ce que je vais faire (aller + infinitif)."), ("Unité 11", "Je peux dire ce que je viens de faire (venir de).")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("ce", "matin"), ("cette", "année"), ("cet", "hôtel"), ("ces", "chaussures")]
    hl = [f'<li value="{i+1}">{A(a, "min-width:14mm")} {w}</li>' for i, (a, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez : ce, cet, cette ou ces ?</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Votre week-end : écrivez trois phrases avec je vais …</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Écrivez deux choses que vous venez de faire.</b> Je viens de …</p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit ses projets (devoir 2). <i>une année</i> est féminin → <i>cette année</i> ; <i>un hôtel</i> : <b>h</b> muet → <i>cet hôtel</i>. Dans l'unité 12 : la routine et l'heure, <i>Ma journée</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("11.1", "Le week-end de Camila (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("11.2", "Les activités")}
<p>{" · ".join(S112)}</p>
{sub("11.3", "Les phrases")}
<p>{" · ".join(S113)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 11 - Ce week-end")
