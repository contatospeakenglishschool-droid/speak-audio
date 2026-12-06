# Speak! Essentiel A1 - Révision 1 (Unités 01-08), tout en français - built with the shared engine + French layer
# Model: italiano/examples/ripasso1_build.py. Photo memory = one photo per unit, in unit order (exception to the warm-up shuffle rule).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · RÉVISION 1", audio_json=os.path.join(HERE, "audio_fr-a1-revision-1.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

PHOTOS = [("A", "Bonjour !", "Unité 01"), ("B", "Je ne comprends pas.", "Unité 02"), ("C", "brésilien(ne)", "Unité 03"), ("D", "le tennis", "Unité 04"),
          ("E", "graphiste", "Unité 05"), ("F", "une boulangerie", "Unité 06"), ("G", "du fromage", "Unité 07"), ("H", "un kilo de tomates", "Unité 08")]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["fr-a1-revision-1"]
def lines(k):
    return [(n, t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R1.1 Interview"), lines("R1.3 Dialogues")
DICT = [x.split(": ", 1)[1] for x in _r["R1.2 Dictée"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def sp(a):
        return "" if a.endswith("'") else " "

    # Page 1: cover + photo memory
    cover = cover_html(T, "NIVEAU A1 · RÉVISION 1", "Révision 1", "Unités 01–08 · se présenter · les goûts · la profession · le quartier · les repas · le marché",
                       [("VOUS POUVEZ", "vérifier ce que vous savez des unités 01–08 et choisir ce que vous voulez revoir"),
                        ("LANGUE", "être · aimer + le / la / les · travailler · il y a · je vais à / au / en · du / de la / des · un kilo de"),
                        ("PRONONCIATION", "les nombres et les prix · au marché et au café")])
    b.page(f"""{sec(1, "Échauffement : mémoire photo", "5 min")}
{sub("A", "Une photo pour chaque unité. Écrivez le mot ou l'expression. Puis dites une phrase avec le mot.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Exemple :</b> le tennis → <i>J'adore le tennis !</i></p>""",
    22, """<p>Les photos A–H viennent des unités 01 à 08, dans l'ordre (exception à la règle de l'échauffement : c'est un jeu de mémoire). Acceptez toute phrase correcte : <i>Je suis brésilien. Je suis graphiste. Il y a une boulangerie dans mon quartier. Je mange du fromage. Je voudrais un kilo de tomates.</i> Corrigez les articles et <i>ne … pas</i>.</p>""", cover=cover)

    b.extra("Vue d'ensemble de la révision · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Unités</th><th>Page</th></tr>
<tr><td>1 Échauffement : mémoire photo</td><td>5 min</td><td>01–08</td><td>1</td></tr>
<tr><td>2 Écoute : l'interview de Camila</td><td>10 min</td><td>01–08</td><td>2</td></tr>
<tr><td>3 Grammaire : être, aimer, nationalités, le / la / les, tu / vous</td><td>8 min</td><td>01–04</td><td>3</td></tr>
<tr><td>4 Grammaire : verbes, quel / quelle, à / au / en, du / de la, quantités</td><td>10 min</td><td>05–08</td><td>4</td></tr>
<tr><td>5 Vocabulaire</td><td>8 min</td><td>03–08</td><td>5</td></tr>
<tr><td>6 Prononciation et français social</td><td>9 min</td><td>02–08</td><td>6</td></tr>
<tr><td>7 Bilan et devoirs</td><td>5 min</td><td>01–08</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. C'est une révision : n'expliquez pas tout de nouveau. L'élève travaille seul ; vous corrigez les erreurs qui reviennent.</div>
<div class="box sand"><h4>L'HISTOIRE JUSQU'ICI</h4>Décembre. Hugo est étudiant ; pour l'université, il fait un projet, « Les étrangers à Lyon », et pose des questions à Camila : son nom et l'orthographe (unités 01–02), sa nationalité et son âge (03), ses goûts (04), sa profession (05), le quartier et les vacances (06), le petit-déjeuner (07) et le marché (08).</div>
<div class="box"><h4>LES 5 ERREURS À VÉRIFIER</h4>1. <i>Je ne suis brésilienne</i> → <b>Je ne suis pas brésilienne.</b> 2. <i>Je suis une graphiste</i> → <b>Je suis graphiste.</b> 3. <i>Je vais en Brésil</i> → <b>au Brésil.</b> 4. <i>Je mange pain / J'aime du café</i> → <b>du pain / le café.</b> 5. <i>un kilo des tomates</i> → <b>un kilo de tomates.</b></div>
<div class="box"><h4>AUDIO</h4>Piste R1.1 Interview (lent et naturel) · Piste R1.2 Dictée de nombres et de prix · Piste R1.3 Deux dialogues</div>""")

    # Page 2: listening
    topics = [("le nom", True), ("la nationalité et l'âge", True), ("la profession", True), ("la famille", False), ("les goûts", True), ("le quartier", True), ("le petit-déjeuner", True), ("les vacances", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Camila est portugaise.", "F : elle est brésilienne."), ("Camila a trente-deux ans.", "V"), ("Camila est professeure.", "F : elle est graphiste."),
          ("Camila adore le tennis.", "V"), ("Camila aime le football.", "F : elle déteste le football."), ("Dans le quartier, il y a une boulangerie.", "V"),
          ("Le matin, Camila boit du lait.", "F : elle boit du café ; pas de lait."), ("En août, Camila va en Italie.", "F : elle va au Brésil.")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Écoute : l'interview", "10 min")}
<p>C'est décembre. Hugo fait un projet pour l'université : « Les étrangers à Lyon ». Il pose des questions à Camila.</p>
{audiocard(["R1.1 · SLOW", "R1.1 · NATURAL"])}
{sub("A", "Écoutez. De quoi parlent-ils ? Cochez sept thèmes. Un thème est en plus.", "3 min", "R1.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Écoutez encore. Vrai (V) ou faux (F) ? Corrigez les phrases fausses.", "5 min", "R1.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Trouvez dans l'interview un exemple de …", "2 min")}
<table style="table-layout:fixed"><tr><td>s'appeler / être</td><td>{R("Je m'appelle Camila Souza · je suis brésilienne · je suis graphiste")}</td></tr><tr><td>adorer / aimer / détester + le</td><td>{R("J'adore le tennis · j'aime le cinéma · je déteste le football")}</td></tr>
<tr><td>il y a + un / une / des</td><td>{R("Il y a une boulangerie, une pharmacie et des restaurants")}</td></tr><tr><td>du / des · pas de · un kilo de</td><td>{R("du pain, des fruits, du café · pas de lait · un kilo de tomates")}</td></tr></table>""",
    18, """<p>A : thème en plus = <span class="red">la famille</span>. B : l'élève corrige les phrases fausses à voix haute. C : si nécessaire, l'élève peut lire la transcription à la dernière page du guide.</p>""")

    # Page 3: grammar 01-04
    vt = [("je", "suis", "aime"), ("tu", "es", "aimes"), ("il / elle", "est", "aime"), ("vous", "êtes", "aimez")]
    vtr = "".join(f"<tr><td>{p}</td><td>{A(a, 'min-width:16mm')}</td><td>{A(c, 'min-width:16mm')}</td></tr>" for p, a, c in vt)
    nat = [("brésilien", "brésilienne"), ("français", "française"), ("espagnol", "espagnole"), ("italien", "italienne"), ("belge", "belge")]
    natl = "".join(f"<li>{m} → {A(f, 'min-width:26mm')}</li>" for m, f in nat)
    ar = [("le", "tennis"), ("la", "musique"), ("l'", "opéra"), ("les", "voyages"), ("le", "cinéma"), ("la", "danse")]
    arl = [f'<li value="{i+1}">J\'aime {A(a, "min-width:10mm")}{sp(a)}{w}.</li>' for i, (a, w) in enumerate(ar)]
    tv = [("Tu t'appelles comment ?", "Vous vous appelez comment ?"), ("Tu es française ?", "Vous êtes française ?"), ("Tu aimes le cinéma ?", "Vous aimez le cinéma ?")]
    tvl = "".join(f"<li>{a}<div class='wline'>{R(x)}</div></li>" for a, x in tv)
    b.page(f"""{sec(3, "Grammaire : unités 01–04", "8 min")}
<div class="two"><div>{sub("A", "Unités 03–04. Complétez le tableau.", "2 min")}
<table style="margin:0"><tr><th></th><th>être</th><th>aimer</th></tr>{vtr}</table></div>
<div>{sub("B", "Unité 03. Écrivez le féminin.", "2 min")}<ol>{natl}</ol></div></div>
{sub("C", "Unité 04. Complétez avec le, la, l' ou les.", "2 min")}
{twocol(arl, 4)}
{sub("D", "Unité 01. Du tu au vous.", "2 min")}
<ol>{tvl}</ol>""",
    26, """<ol><li>A : <i>aime, aimes, aime</i> : même son. B : <i>belge</i> ne change pas. Faites entendre la différence <i>brésilien / brésilienne</i>, <i>français / française</i>.</li>
<li>C : <i>l'</i> devant une voyelle. D : avec <i>vous</i>, le verbe change aussi (<i>vous êtes, vous aimez</i>).</li></ol>""")

    # Page 4: grammar 05-08
    vw = [("Je", "travaille", "dans une agence.", "travailler"), ("Vous", "travaillez", "où ?", "travailler"), ("Tu", "vas", "où en août ?", "aller"),
          ("Je", "vais", "au marché.", "aller"), ("Hugo ne", "mange", "pas de viande.", "manger"), ("Vous", "allez", "où ?", "aller")]
    vl = [f'<li value="{i+1}">{a} {A(v, "min-width:18mm")} {c} <span class="small">({n})</span></li>' for i, (a, v, c, n) in enumerate(vw)]
    qq = [("Quelle", "est votre profession ?"), ("Quel", "est votre nom ?"), ("Quelle", "est votre nationalité ?"), ("Quel", "est votre numéro ?")]
    qql = "".join(f'<li>{A(a, "min-width:14mm")} {w}</li>' for a, w in qq)
    mx = [("Il y a", "une", "boulangerie."), ("Je vais", "au", "Brésil."), ("Je vais", "en", "Italie."), ("Je mange", "du", "pain."), ("Je bois", "de l'", "eau."), ("un kilo", "de", "tomates")]
    mxl = "".join(f'<li>{a} {A(x, "min-width:14mm")}{sp(x)}{c}</li>' for a, x, c in mx)
    mk = [("Je ne suis brésilienne.", "Je ne suis pas brésilienne."), ("Je suis une graphiste.", "Je suis graphiste."), ("Je vais en Brésil.", "Je vais au Brésil."),
          ("Je mange pain.", "Je mange du pain."), ("J'aime du café.", "J'aime le café.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Grammaire : unités 05–08", "10 min")}
{sub("A", "Unités 05–07. Complétez avec le verbe.", "3 min")}
{twocol(vl, 4)}
<div class="two"><div>{sub("B", "Unité 05. Quel ou quelle ?", "2 min")}<ol>{qql}</ol></div>
<div>{sub("C", "Unités 06–08. Complétez : une, au, en, du, de l', de.", "2 min")}<ol>{mxl}</ol></div></div>
{sub("D", "Unités 03–08. Corrigez les erreurs.", "3 min")}
<ol>{mkl}</ol>""",
    22, """<ol><li>A : <i>aller</i> est irrégulier : <i>je vais, tu vas, vous allez</i>. <i>travailler</i> et <i>manger</i> = comme <i>aimer</i>.</li>
<li>D : demandez à l'élève <i>pourquoi ?</i> pour chaque correction. Ce sont les erreurs les plus fréquentes des unités 03 à 08.</li></ol>""")

    # Page 5: vocabulary
    jb = [("serveur", "serveuse"), ("étudiant", "étudiante"), ("infirmier", "infirmière"), ("médecin", "médecin")]
    jbl = "".join(f"<li>{m} → {A(f, 'min-width:26mm')}</li>" for m, f in jb)
    df = [("Il y a du pain.", "la boulangerie"), ("Il y a des trains.", "la gare"), ("Il y a des médicaments.", "la pharmacie"),
          ("Il y a de l'argent.", "la banque"), ("Il y a des tableaux et de l'art.", "le musée"), ("Il y a des tomates, des pommes …", "le marché")]
    dfl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")}</li>' for i, (a, x) in enumerate(df)]
    od = [("le pain · le fromage · la gare · le poisson", "la gare"), ("le tennis · la danse · le football · la banque", "la banque"),
          ("un kilo · une bouteille · un paquet · un médecin", "un médecin"), ("brésilien · français · graphiste · belge", "graphiste")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Vocabulaire", "8 min")}
<div class="two"><div>{sub("A", "Unité 05. Les professions : écrivez le féminin.", "2 min")}<ol>{jbl}</ol></div>
<div>{sub("B", "Unités 06–08. C'est où ?", "3 min")}<ol>{"".join(dfl)}</ol></div></div>
{sub("C", "Unités 03–08. Quel est l'intrus ?", "3 min")}
<ol>{odl}</ol>""",
    20, """<p>A : <i>médecin</i> ne change pas. B : acceptez <i>une boulangerie / la boulangerie</i>. C : demandez pourquoi : <i>on ne mange pas la gare !</i></p>""")

    # Page 6: pronunciation + social French
    da = ["06 12 15 08 20", "22 ans", "14", "3,00 €", "2,40 €", "5,50 €", "32 ans", "19"]
    dal = [f'<li value="{i+1}">{A(x, "min-width:34mm")}</li>' for i, x in enumerate(da)]
    d1 = [("Vendeur", "Bonjour, madame ! Vous désirez ?", ""), ("Camila", "Je voudrais un kilo des tomates, s'il vous plaît.", "un kilo de tomates"),
          ("Vendeur", "Et avec ça ?", ""), ("Camila", "Une bouteille de l'eau.", "une bouteille d'eau"), ("Vendeur", "Voilà.", ""),
          ("Camila", "C'est comment ?", "C'est combien ?"), ("Vendeur", "Ça fait quatre euros.", "")]
    d2 = [("Nadia", "Bonsoir, Camila ! Qu'est-ce que tu manges ?", ""), ("Camila", "Je mange du pain et de la fromage.", "du fromage"),
          ("Nadia", "Tu aimes de la salade ?", "Tu aimes la salade ?"), ("Camila", "Non, je ne aime pas la salade.", "je n'aime pas"),
          ("Nadia", "Et ce soir, on va où ?", ""), ("Camila", "On va à le cinéma !", "au cinéma")]
    def dl(rows): return "".join(f"<div><b>{n} :</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Prononciation et français social", "9 min")}
{audiocard(["R1.2", "R1.3"])}
{sub("A", "Unités 02, 03, 08. Dictée. Écoutez et écrivez les nombres et les prix.", "3 min", "R1.2")}
{twocol(dal, 5)}
{sub("B", "Unités 04, 06–08. Chaque dialogue a des erreurs. Corrigez. Puis écoutez et vérifiez.", "4 min", "R1.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.55"><b style="color:{TEAL}">Dialogue 1 : au marché</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.55"><b style="color:{TEAL}">Dialogue 2 : au café</b>{dl(d2)}</div></div>
{sub("C", "Jouez les dialogues avec l'enseignant. Puis changez : vos courses, votre dîner, votre soirée.", "2 min")}""",
    28, """<ol><li>A : il y a une pause après chaque phrase. Ensuite, l'élève dicte à l'enseignant son numéro (inventé) et deux prix.</li>
<li>B : 3 erreurs dans le dialogue 1 et 4 dans le dialogue 2. L'audio a les versions correctes.</li></ol>""")

    # Page 7: reflect
    cd = [("01", "Je peux saluer et me présenter avec tu et avec vous."), ("02", "Je peux épeler mon nom et dire les nombres de 0 à 20."),
          ("03", "Je peux dire ma nationalité et mon âge."), ("04", "Je peux dire ce que j'aime et ce que je déteste."),
          ("05", "Je peux dire ma profession et où je travaille."), ("06", "Je peux parler de mon quartier et dire où je vais."),
          ("07", "Je peux dire ce que je mange et bois."), ("08", "Je peux acheter au marché et demander un prix.")]
    cdr = "".join(f"<tr><td><b>Unité {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Bilan et devoirs", "5 min")}
{sub("A", "Ça va ? Cochez une case pour chaque ligne.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{cdr}</table>
{sub("B", "Mes objectifs. Qu'est-ce que vous voulez revoir ? Écrivez deux choses.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Devoirs", "1 min")}
<p><b>Un message pour Hugo.</b> Vous participez aussi au projet « Les étrangers à Lyon ». Écrivez à Hugo (5 ou 6 phrases) :</p>
<ol><li>votre nom, votre nationalité et votre âge ;</li><li>votre profession ;</li><li>ce que vous aimez et ce que vous détestez ;</li><li>ce qu'il y a dans votre quartier ;</li><li>ce que vous mangez le matin.</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Regardez les lignes « Pas encore » et préparez deux petites activités de révision pour les prochains cours. Le devoir utilise toute la grammaire des unités 01 à 08 : corrigez-le avec attention et gardez-le comme exemple d'écriture. Ensuite : unité 10, <i>Les soldes</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("R1.1", "L'interview (lent et naturel)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("R1.2", "Dictée (une pause après chaque phrase)")}
<p>{" ".join(DICT)}</p>
{sub("R1.3", "Deux dialogues (versions correctes)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 09 - Révision 1")
