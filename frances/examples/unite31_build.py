# Speak! Essentiel A1 - Unité 31 "Allô ?" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Bloc 4: téléphone, messages, rendez-vous; pouvoir, vouloir.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 31", audio_json=os.path.join(HERE, "audio_fr-a1-unite-31.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'le rendez-vous', 'rendez-vous'), ('B', 'le message', 'message'), ('C', 'le téléphone', 'téléphone'), ('D', "l'agenda", 'agenda'),
          ('E', 'la réunion', 'réunion'), ('F', 'le numéro', 'numéro'), ('G', 'le coiffeur', 'coiffeur'), ('H', "l'ordinateur", 'ordinateur')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a1-unite-31"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["31.1 Dialogue"].split("\n")]
S312 = [l.split(": ", 1)[1] for l in RD["31.2 Les mots"].split("\n")]
S313 = [l.split(": ", 1)[1] for l in RD["31.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 31", "Allô ?", "Téléphoner et prendre rendez-vous",
                       [("VOUS POUVEZ", "prendre un rendez-vous et laisser un message"),
                        ("LANGUE", "je peux · je veux · vous pouvez"),
                        ("PRONONCIATION", "je peux × ils peuvent")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Je téléphone souvent à …", "ma mère"), ("Je préfère les messages ou le téléphone ?", "les messages"), ("Mon jour libre : …", "le samedi")])
    b.page(f"""{sec(1, "Échauffement : au téléphone", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "31.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 31.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 30 : <i>Vous allez au travail comment ?</i></li>
<li>B : réponses libres.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Trois appels</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>pouvoir</i> · <i>vouloir</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les mots · les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Messages et rendez-vous</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Au téléphone</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : un appel court et simple. Mettez-vous dos à dos pour les jeux de rôle : au téléphone, on ne voit pas la personne.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>De retour de Paris, Camila prend rendez-vous chez le coiffeur, note un message pour Thomas au bureau, puis Thomas l'appelle pour une réunion.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« alô » → <b>allô</b> (seulement au téléphone). &nbsp;·&nbsp; « marcar um horário » → <b>prendre un rendez-vous</b>. &nbsp;·&nbsp; « me ligar de volta » → <b>me rappeler</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 31.1 Trois dialogues (lent et naturel) · Piste 31.2 Les mots · Piste 31.3 Les phrases</div>""")

    q = [("Camila veut un …", "rendez-vous"), ("Mardi à dix heures, elle ne … pas.", "peut"), ("Le rendez-vous est à … heures.", "dix-huit")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Je voudrais", "parler", "à Thomas."), ("Vous voulez laisser un", "message", "?"), ("Il peut me", "rappeler", "?"),
          ("Quel est votre", "numéro", "?"), ("Tu peux venir à la", "réunion", "?"), ("Je veux", "bien", ", merci !")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")} {c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : trois appels", "10 min")}
<p>Une journée au téléphone.</p>
{audiocard(["31.1 · SLOW", "31.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "31.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "31.1 · NATURAL")}
<div class="bank">bien · message · numéro · parler · rappeler · réunion</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    tm = "".join(f"<tr><td style='width:30mm'><b>{a}</b></td><td>{v}</td><td>{w}</td></tr>" for a, v, w in
                 [("je", "peu<b>x</b>", "veu<b>x</b>"), ("tu", "peu<b>x</b>", "veu<b>x</b>"), ("il / elle", "peu<b>t</b>", "veu<b>t</b>"), ("vous", "pouv<b>ez</b>", "voul<b>ez</b>")])
    si = "".join(f"<tr><td style='width:60mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in
                 [("demander", "Vous <b>pouvez</b> répéter, s'il vous plaît ?"), ("proposer", "Tu <b>veux</b> un café ?"), ("accepter", "Je <b>veux bien</b>, merci."), ("refuser", "Désolé(e), je <b>ne peux pas</b>.")])
    ck = [("Je", ["peux", "peut"], "peux", "venir."), ("Il", ["peux", "peut"], "peut", "rappeler."), ("Vous", ["voulez", "veux"], "voulez", "un café ?"), ("Tu", ["veux", "veut"], "veux", "venir ?")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : pouvoir et vouloir", "10 min")}
{sub("A", "Lisez : les formes.", "3 min")}
<table style="margin:0"><tr><th></th><th>pouvoir</th><th>vouloir</th></tr>{tm}</table>
<div class="box"><h4>LA RÈGLE</h4><i>pouvoir / vouloir</i> + verbe à l'infinitif : <i>Je peux <b>venir</b>. Il veut <b>parler</b>.</i> Négation : <i>Je <b>ne</b> peux <b>pas</b> venir.</i></div>
{sub("B", "Lisez : à quoi ça sert.", "3 min")}
<table style="margin:0">{si}</table>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">Ce week-end, je veux {A("visiter un musée", "min-width:80mm")} .</p>""",
    18, """<ol><li>A : dites un pronom ; l'élève donne les deux formes.</li>
<li>B : faites des invitations ; l'élève accepte ou refuse.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je peux de venir.</td><td><b>Je peux venir.</b></td></tr>
<tr><td>Je ne pas peux.</td><td><b>Je ne peux pas.</b></td></tr>
<tr><td>Je veux parler avec Thomas, s'il vous plaît.</td><td><b>Je voudrais parler à Thomas, s'il vous plaît.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["31.2", "31.3"])}
{sub("A", "Écoutez et répétez. Les mots.", "2 min", "31.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S312)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "31.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S313)}</div>
<div class="box"><h4>LES SONS</h4><i>je peux</i> [pø] · <i>ils peuvent</i> [pœv]. &nbsp;·&nbsp; Les numéros : deux chiffres à la fois : <i>06 12 30</i> = zéro six, douze, trente.</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 31.2. 4B : piste 31.3.</li></ol>""")

    ends = ["Bien sûr. Quel est votre numéro ?", "Non, désolé, je ne peux pas.", "Je veux bien, merci."]
    conds = [("Vous pouvez venir lundi ?", "b"), ("Tu veux un café ?", "c"), ("Il peut me rappeler ?", "a")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("Je", "peux", "venir à quinze heures. (pouvoir)"), ("Elle", "veut", "un rendez-vous. (vouloir)"), ("Vous", "pouvez", "répéter, s'il vous plaît ? (pouvoir)"), ("Tu", "veux", "laisser un message ? (vouloir)")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("peux / Je / pas / ne / venir", "Je ne peux pas venir."), ("voudrais / à / Je / parler / Nadia", "Je voudrais parler à Nadia.")]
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
                 [("lundi", "réunion (9 h)", "libre"), ("mardi", "libre", "coiffeur (18 h)"), ("mercredi", "libre", "tennis"), ("jeudi", "médecin (10 h)", "libre")])
    qs = [("Vous pouvez venir lundi matin ?", "Non, je ne peux pas. J'ai une réunion."), ("Et mardi matin ?", "Oui, je peux."), ("Tu veux jouer au tennis mercredi matin ?", "Je veux bien !")]
    qt = "".join(f'<tr><td style="width:45%"><b>{a}</b></td><td>{A(x, "min-width:80mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez l'agenda de Camila. Répondez pour Camila.", "5 min")}
<table style="margin:0"><tr><th></th><th>matin</th><th>soir</th></tr>{tb}</table>
<table class="ck">{qt}</table>
{sub("B", "Jeu de rôle : appelez et prenez un rendez-vous. Puis laissez un message.", "7 min")}
<div class="bank">Allô, bonjour ! · Je voudrais un rendez-vous. · Vous pouvez … ? · Désolé(e), je ne peux pas. · Je voudrais parler à … · Il peut me rappeler ?</div>""",
    24, """<ol><li>A : <i>jouer au tennis</i> : expression à apprendre comme un bloc.</li>
<li>B : dos à dos. D'abord le salon de coiffure, puis le message. L'élève dit son numéro (ou un numéro inventé).</li></ol>""")

    pc = [("Unité 31", "Je peux répondre au téléphone."), ("Unité 31", "Je peux prendre un rendez-vous."),
          ("Unité 31", "Je peux laisser un message.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Je ne", "peux", "pas venir. (pouvoir)"), ("Il", "veut", "un café. (vouloir)"), ("Vous", "voulez", "laisser un message ? (vouloir)"), ("Allô, je voudrais", "parler", "à Julien.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Écrivez un message pour un ami : proposez un jour et une heure.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Qu'est-ce que vous voulez faire ce week-end ? Qu'est-ce que vous ne pouvez pas faire ?</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (unité 32, <i>Quel temps fait-il ?</i>) : lisez le message du devoir 2 ; vous répondez oralement.</p>""")

    b.extra("Transcriptions", f"""
{sub("31.1", "Trois appels (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("31.2", "Les mots")}
<p>{" · ".join(S312)}</p>
{sub("31.3", "Les phrases")}
<p>{" · ".join(S313)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 31 - Allô")
