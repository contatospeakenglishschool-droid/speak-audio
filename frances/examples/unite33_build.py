# Speak! Essentiel A1 - Unité 33 "Tu es libre samedi ?" (tout en français, pour vrais débutants)
# Bloc 4: inviter, accepter, refuser; on; pourquoi / parce que; pronoms toniques.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 33", audio_json=os.path.join(HERE, "audio_fr-a1-unite-33.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'le match', 'match'), ('B', 'le dîner', 'dîner'), ('C', 'le théâtre', 'théâtre'), ('D', 'le cinéma', 'cinéma'),
          ('E', 'la piscine', 'piscine'), ('F', "l'exposition", 'exposition'), ('G', 'le concert', 'concert'), ('H', 'la fête', 'fête')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a1-unite-33"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["33.1 Dialogue"].split("\n")]
S332 = [l.split(": ", 1)[1] for l in RD["33.2 Les mots"].split("\n")]
S333 = [l.split(": ", 1)[1] for l in RD["33.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 33", "Tu es libre samedi ?", "Inviter, accepter et refuser",
                       [("VOUS POUVEZ", "inviter un ami et répondre à une invitation"),
                        ("LANGUE", "on · pourquoi / parce que · avec moi"),
                        ("PRONONCIATION", "moi · toi · on a")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Le week-end, j'aime …", "le cinéma"), ("Samedi, je suis libre : oui / non", "oui"), ("Ma sortie préférée : …", "le concert")])
    b.page(f"""{sec(1, "Échauffement : les sorties", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "33.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 33.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 32 : <i>Quel temps fait-il aujourd'hui ?</i></li>
<li>B : réponses libres.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 sorties avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Trois invitations</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>on</i> · <i>pourquoi ?</i> · <i>moi, toi</i></td><td>3</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les mots · les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Inviter et répondre</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Invitations</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4><i>pouvoir, vouloir, devoir</i> sont déjà connus : ne les expliquez pas de nouveau, utilisez-les. Les nouveautés : <i>on</i>, <i>parce que</i> et <i>avec moi</i>.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>En mars, Julien est à Lyon. Camila invite Hugo au cinéma, mais il travaille au café. Elle invite Nadia à dîner. Thomas propose un match, mais Camila n'aime pas le football.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« a gente vai » → <b>on va</b> (verbe comme avec <i>il</i>). &nbsp;·&nbsp; « por que » → <b>pourquoi</b> ; « porque » → <b>parce que</b>. &nbsp;·&nbsp; « comigo » → <b>avec moi</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 33.1 Trois dialogues (lent et naturel) · Piste 33.2 Les mots · Piste 33.3 Les phrases</div>""")

    q = [("Camila invite Hugo au …", "cinéma"), ("Julien est à …", "Lyon"), ("Hugo ne peut pas : il doit …", "travailler")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("On fait un dîner", "chez", "moi."), ("Avec", "plaisir", "!"), ("Julien vient avec", "elle", "et le bébé."),
          ("J'apporte le pain pour", "vous", "."), ("Tu viens avec", "moi", "?"), ("", "Parce que", "je n'aime pas le football !")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : trois invitations", "10 min")}
<p>Camila et ses amis font des projets.</p>
{audiocard(["33.1 · SLOW", "33.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "33.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "33.1 · NATURAL")}
<div class="bank">chez · elle · moi · Parce que · plaisir · vous</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    on = "".join(f"<tr><td style='width:50mm'><b>{a}</b></td><td><i>{w}</i></td></tr>" for a, w in
                 [("on <b>va</b>", "On va au cinéma ?"), ("on <b>fait</b>", "Dimanche, on fait un dîner."), ("on <b>peut</b>", "On peut venir à sept heures.")])
    pr = ["moi", "toi", "lui", "elle", "nous", "vous", "eux"]
    sj = ["je", "tu", "il", "elle", "nous", "vous", "ils"]
    tt = "<tr>" + "".join(f"<td>{x}</td>" for x in sj) + "</tr><tr>" + "".join(f"<td><b>{x}</b></td>" for x in pr) + "</tr>"
    ck = [("On", ["va", "allons"], "va", "au match."), ("Tu viens avec", ["je", "moi"], "moi", "?"), ("Thomas ? Je vais chez", ["lui", "il"], "lui", "."), ("", ["Pourquoi", "Parce que"], "Pourquoi", "? Tu es libre ?")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : on · parce que · moi, toi", "10 min")}
{sub("A", "Lisez : on = nous.", "2 min")}
<table style="margin:0">{on}</table>
{sub("B", "Lisez : demander et expliquer.", "2 min")}
<div class="bank">– <b>Pourquoi</b> tu ne viens pas ? &nbsp; – <b>Parce que</b> je travaille.</div>
{sub("C", "Lisez : après avec, chez, pour.", "2 min")}
<table class="ck">{tt}</table>
<div class="box"><h4>LA RÈGLE</h4><i>on</i> = nous, avec le verbe de <i>il</i> : <i><b>on va</b></i>. &nbsp;·&nbsp; <i>avec, chez, pour</i> + <b>moi, toi, lui, elle, nous, vous, eux</b> : <i>avec <b>moi</b>, chez <b>toi</b>, pour <b>lui</b></i>.</div>
{sub("D", "Observez dans l'écoute. Complétez.", "1 min")}
<p>Camila : « {A("Parce que", "min-width:28mm")} Julien est à Lyon. {A("On", "min-width:18mm")} va au cinéma. »</p>
{sub("E", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>""",
    18, """<ol><li>A : dites <i>nous allons, nous faisons</i> ; l'élève transforme avec <i>on</i>.</li>
<li>B : posez trois fois <i>Pourquoi ?</i> ; l'élève répond avec <i>Parce que …</i></li>
<li>C : montrez une personne avec un geste ; l'élève dit <i>avec moi, avec toi, avec lui …</i></li></ol>""")

    b.page(f"""{sub("F", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>On allons au cinéma.</td><td><b>On va au cinéma.</b></td></tr>
<tr><td>Tu viens avec je ?</td><td><b>Tu viens avec moi ?</b></td></tr>
<tr><td>Pourquoi je travaille.</td><td><b>Parce que je travaille.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["33.2", "33.3"])}
{sub("A", "Écoutez et répétez. Les mots.", "2 min", "33.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S332)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "33.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S333)}</div>
<div class="box"><h4>LES SONS</h4><i>moi</i> [mwa] · <i>toi</i> [twa]. &nbsp;·&nbsp; <i>on‿a</i> [ɔ̃na] : on fait la liaison. &nbsp;·&nbsp; <i>parce que</i> [paʁskə].</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 33.2. 4B : piste 33.3.</li></ol>""")

    ends = ["Parce que je dois travailler.", "Avec plaisir !", "Chez moi, à huit heures."]
    conds = [("Tu viens au concert ?", "b"), ("Pourquoi tu ne viens pas ?", "a"), ("On se retrouve où ?", "c")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("Nous allons à la piscine. → On", "va", "à la piscine."), ("J'ai un ticket pour", "toi", ". (tu)"), ("Mes parents ? Je dîne avec", "eux", ". (ils)"), ("– Pourquoi ? –", "Parce que", "je suis fatigué(e).")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("libre / Tu / samedi / es / ?", "Tu es libre samedi ?"), ("ne / Je / pas / peux / venir", "Je ne peux pas venir.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("B", "Complétez.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : puis jouez les trois mini-dialogues.</li>
<li>B : l'élève lit les phrases à voix haute.</li></ol>""")

    tb = "".join(f"<tr><td style='width:30mm'><b>{d}</b></td><td>{m}</td><td>{s}</td></tr>" for d, m, s in
                 [("vendredi", "travail", "libre"), ("samedi", "piscine (10 h)", "cinéma (19 h)"), ("dimanche", "libre", "dîner chez Camila")])
    qs = [("Tu es libre vendredi soir ?", "Oui, je suis libre."), ("On va à la piscine samedi soir ?", "Non, je vais au cinéma."), ("Et dimanche matin ?", "Avec plaisir !")]
    qt = "".join(f'<tr><td style="width:45%"><b>{a}</b></td><td>{A(x, "min-width:80mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez l'agenda de Camila. Répondez pour Camila.", "5 min")}
<table style="margin:0"><tr><th></th><th>matin</th><th>soir</th></tr>{tb}</table>
<table class="ck">{qt}</table>
{sub("B", "Jeu de rôle : invitez un ami. Il accepte ou refuse. Il dit pourquoi.", "7 min")}
<div class="bank">Tu es libre … ? · On va … ? · Tu viens avec moi ? · Avec plaisir ! · Désolé(e), je ne peux pas. · Pourquoi ? · Parce que … · On se retrouve où ? À quelle heure ?</div>""",
    24, """<ol><li>A : puis inventez d'autres invitations.</li>
<li>B : d'abord vous invitez et l'élève répond ; puis l'élève invite et vous refusez, pour qu'il demande <i>Pourquoi ?</i></li></ol>""")

    pc = [("Unité 30", "Je peux acheter un billet."), ("Unité 31", "Je peux prendre un rendez-vous."), ("Unité 32", "Je peux parler du temps."),
          ("Unité 33", "Je peux inviter un ami et répondre.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Samedi, on", "va", "au concert. (aller)"), ("Tu viens avec", "moi", "? (je)"), ("Je vais chez", "elle", ". (Nadia)"), ("– Pourquoi ? –", "Parce que", "j'aime la musique.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Écrivez une invitation à un ami : une sortie, le jour et l'heure.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Refusez une invitation. Dites pourquoi.</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (unité 34, <i>À l'hôtel</i>) : lisez l'invitation du devoir 2 ; vous acceptez ou refusez oralement.</p>""")

    b.extra("Transcriptions", f"""
{sub("33.1", "Trois invitations (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("33.2", "Les mots")}
<p>{" · ".join(S332)}</p>
{sub("33.3", "Les phrases")}
<p>{" · ".join(S333)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 33 - Tu es libre samedi")
