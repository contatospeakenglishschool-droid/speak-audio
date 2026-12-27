# Speak! Essentiel A1 - Unité 35 "Votre adresse, s'il vous plaît" (tout en français, pour vrais débutants)
# Bloc 4: formulaires; nous et ils (être, avoir, aller, -er); Qui est-ce ?; mots interrogatifs.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 35", audio_json=os.path.join(HERE, "audio_fr-a1-unite-35.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'le passeport', 'passeport'), ('B', "l'enveloppe", 'enveloppe'), ('C', 'le stylo', 'stylo'), ('D', 'la bibliothèque', 'bibliothèque'),
          ('E', 'la photo', 'photo'), ('F', 'le formulaire', 'formulaire'), ('G', 'la boîte aux lettres', 'boîte aux lettres'), ('H', 'la maison', 'maison')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a1-unite-35"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["35.1 Dialogue"].split("\n")]
S352 = [l.split(": ", 1)[1] for l in RD["35.2 Les mots"].split("\n")]
S353 = [l.split(": ", 1)[1] for l in RD["35.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 35", "Votre adresse, s'il vous plaît", "Remplir un formulaire et parler de la famille",
                       [("VOUS POUVEZ", "donner votre adresse et vos informations"),
                        ("LANGUE", "nous sommes · ils habitent · Qui est-ce ?"),
                        ("PRONONCIATION", "ils habitent · ils‿ont / ils sont")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Mon nom : …", "Silva"), ("Ma ville : …", "São Paulo"), ("Mon e-mail : …", "ana@mail.com")])
    b.page(f"""{sec(1, "Échauffement : les papiers", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "35.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 35.2. Montrez chaque photo ; l'élève répète et écrit.</li>
<li>B : l'élève peut inventer. @ se dit <i>arobase</i>.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Un formulaire, une photo, une carte</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>nous</i> et <i>ils</i> · <i>Qui est-ce ?</i></td><td>3</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les mots · les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Verbes et questions</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Le formulaire</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4><i>je, tu, il, vous</i> sont connus. Aujourd'hui, concentrez-vous sur <b>nous</b> et <b>ils / elles</b>. Ne demandez pas le tableau par cœur : des phrases sur la famille de l'élève suffisent.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>En mai, Camila s'inscrit à la médiathèque. Elle montre une photo de sa famille à Hugo : ses parents vont venir à Lyon en juin.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>ils habitent</i> : <b>-ent</b> ne se prononce pas. &nbsp;·&nbsp; « nós somos » → <b>nous sommes</b>. &nbsp;·&nbsp; « o que é isso? » → <b>Qu'est-ce que c'est ?</b> &nbsp;·&nbsp; « são meus pais » → <b>Ce sont mes parents</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 35.1 Trois dialogues (lent et naturel) · Piste 35.2 Les mots · Piste 35.3 Les phrases</div>""")

    q = [("Le nom de Camila : …", "Souza"), ("Son adresse : …, rue Royale.", "12"), ("Sa ville : …", "Lyon")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Dans ma famille, nous", "sommes", "quatre."), ("Ils", "habitent", "à Recife."), ("Ils", "ont", "une petite maison."),
          ("Ils", "vont", "venir en juin."), ("Nous", "avons", "des livres."), ("Nous", "allons", "à la médiathèque.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : à la médiathèque", "10 min")}
<p>Camila donne ses informations et montre une photo.</p>
{audiocard(["35.1 · SLOW", "35.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "35.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "35.1 · NATURAL")}
<div class="bank">allons · avons · habitent · ont · sommes · vont</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    rows = [("je", "suis", "ai", "vais", "habit<b>e</b>"), ("tu", "es", "as", "vas", "habit<b>es</b>"), ("il / elle / on", "est", "a", "va", "habit<b>e</b>"),
            ("<b>nous</b>", "<b>sommes</b>", "<b>avons</b>", "<b>allons</b>", "<b>habitons</b>"), ("vous", "êtes", "avez", "allez", "habit<b>ez</b>"),
            ("<b>ils / elles</b>", "<b>sont</b>", "<b>ont</b>", "<b>vont</b>", "<b>habitent</b>")]
    tm = "".join("<tr>" + f"<td style='width:34mm'>{r[0]}</td>" + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in rows)
    ck = [("Nous", ["sommes", "sont"], "sommes", "brésiliens."), ("Ils", ["ont", "sont"], "ont", "un chat."), ("Elles", ["vont", "allez"], "vont", "à Lyon."), ("Nous", ["habitons", "habitent"], "habitons", "ici.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : nous et ils · les questions", "10 min")}
{sub("A", "Lisez : quatre verbes.", "3 min")}
<table style="margin:0"><tr><th></th><th>être</th><th>avoir</th><th>aller</th><th>habiter</th></tr>{tm}</table>
{sub("B", "Lisez : les questions.", "2 min")}
<div class="bank">– <b>Qui est-ce ?</b> – C'est Hugo. / Ce sont mes parents. &nbsp; – <b>Qu'est-ce que c'est ?</b> – C'est une carte.<br><b>Quel / Quelle</b> est votre … ? · <b>Où</b> ? · <b>Quand</b> ? · <b>Comment</b> ?</div>
<div class="box"><h4>LA RÈGLE</h4>Verbes en <i>-er</i> : <i>-e, -es, -e, <b>-ons</b>, -ez, <b>-ent</b></i> (<i>-ent</i> ne se prononce pas). &nbsp;·&nbsp; <i>Qui</i> = une personne ; <i>qu'est-ce que</i> = une chose.</div>
{sub("C", "Observez dans l'écoute. Complétez.", "2 min")}
<p>Camila : « Ils {A("habitent", "min-width:24mm")} à Recife. » &nbsp; Hugo : « {A("Qui", "min-width:16mm")} est-ce, sur la photo ? »</p>
{sub("D", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>""",
    12, """<ol><li>A : lisez surtout <i>nous</i> et <i>ils</i>.</li>
<li>D : l'élève lit chaque phrase complète.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Nous habite à Lyon.</td><td><b>Nous habitons à Lyon.</b></td></tr>
<tr><td>C'est mes parents.</td><td><b>Ce sont mes parents.</b></td></tr>
<tr><td>Qui est votre adresse ?</td><td><b>Quelle est votre adresse ?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["35.2", "35.3"])}
{sub("A", "Écoutez et répétez. Les mots.", "2 min", "35.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S352)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "35.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S353)}</div>
<div class="box"><h4>LES SONS</h4><i>ils‿ont</i> [ilzɔ̃] (avoir) · <i>ils sont</i> [ilsɔ̃] (être). &nbsp;·&nbsp; <i>il habite</i> = <i>ils habitent</i> : liaison [ilzabit] au pluriel.</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 35.2. 4B : piste 35.3. Insistez sur [z] × [s].</li></ol>""")

    ends = ["C'est ma mère.", "12, rue Royale.", "C'est un passeport."]
    conds = [("Qui est-ce ?", "a"), ("Qu'est-ce que c'est ?", "c"), ("Quelle est votre adresse ?", "b")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("Nous", "sommes", "à la maison. (être)"), ("Mes parents", "ont", "un chien. (avoir)"), ("Nous", "allons", "au cinéma. (aller)"), ("Mes amis", "travaillent", "à Lyon. (travailler)")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("votre / Quel / nom / est / ?", "Quel est votre nom ?"), ("habitez / Où / vous / ?", "Où habitez-vous ?")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("B", "Complétez.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : puis jouez les trois mini-dialogues.</li>
<li>C2 : <i>Vous habitez où ?</i> est aussi correct à l'oral.</li></ol>""")

    f = "".join(f"<tr><td style='width:55mm'><b>{d}</b></td><td>{A(x, 'min-width:80mm')}</td></tr>" for d, x in
                [("Nom", "Silva"), ("Prénom", "Ana"), ("Adresse", "10, rue des Fleurs"), ("Ville", "Recife"), ("Téléphone", "81 …"), ("E-mail", "ana@mail.com")])
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Jeu de rôle : à la médiathèque. Posez les questions et remplissez la fiche de votre enseignant.", "6 min")}
<table style="margin:0">{f}</table>
<div class="bank">Quel est votre nom ? · Et votre prénom ? · Quelle est votre adresse ? · Vous habitez où ? · Quel est votre numéro ? · Ça s'écrit comment ?</div>
{sub("B", "Parlez de votre famille ou de vos amis avec nous et ils.", "6 min")}
<div class="bank">Nous sommes … · Ma famille : nous habitons … · Mes parents / Mes amis, ils sont … · Ils ont … · Le week-end, nous allons …</div>""",
    26, """<ol><li>A : répondez avec des informations inventées. Puis on change.</li>
<li>B : demandez une photo sur le téléphone de l'élève : <i>Qui est-ce ?</i></li></ol>""")

    pc = [("Unité 32", "Je peux parler du temps."), ("Unité 33", "Je peux inviter un ami."), ("Unité 34", "Je peux réserver une chambre."),
          ("Unité 35", "Je peux remplir un formulaire.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Nous", "avons", "deux enfants. (avoir)"), ("Ils", "sont", "brésiliens. (être)"), ("Elles", "vont", "à la piscine. (aller)"), ("Nous", "parlons", "français. (parler)")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Présentez votre famille : 4 phrases avec nous et ils.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Écrivez deux questions pour un nouvel ami.</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (Révision 4, unités 28–35, fin du niveau A1) : lisez le devoir 2 ; vous posez des questions oralement.</p>""")

    b.extra("Transcriptions", f"""
{sub("35.1", "Trois dialogues (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("35.2", "Les mots")}
<p>{" · ".join(S352)}</p>
{sub("35.3", "Les phrases")}
<p>{" · ".join(S353)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 35 - Votre adresse, s'il vous plaît")
