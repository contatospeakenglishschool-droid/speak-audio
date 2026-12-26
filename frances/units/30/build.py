# Speak! Essentiel A1 - Unité 30 "Un billet, s'il vous plaît" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Bloc 4: transports, billets, horaires; en / à + transport; à quelle heure ?
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 30", audio_json=os.path.join(HERE, "audio_fr-a1-unite-30.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'le tramway', 'tramway'), ('B', 'le bus', 'bus'), ('C', 'la voiture', 'voiture'), ('D', "l'avion", 'avion'),
          ('E', 'le vélo', 'vélo'), ('F', 'le métro', 'métro'), ('G', 'le billet', 'billet'), ('H', 'le train', 'train')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a1-unite-30"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["30.1 Dialogue"].split("\n")]
S302 = [l.split(": ", 1)[1] for l in RD["30.2 Les transports"].split("\n")]
S303 = [l.split(": ", 1)[1] for l in RD["30.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 30", "Un billet, s'il vous plaît", "Prendre le train et le métro",
                       [("VOUS POUVEZ", "acheter un billet et demander l'heure du train"),
                        ("LANGUE", "en métro · à vélo · à quelle heure ?"),
                        ("PRONONCIATION", "le train × le tramway")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Je vais au travail …", "en bus"), ("Le week-end, je vais …", "à pied"), ("J'aime voyager …", "en avion")])
    b.page(f"""{sec(1, "Échauffement : les transports", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "30.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 30.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 29 : <i>La gare, s'il vous plaît ?</i></li>
<li>B : réponses libres.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>À la gare</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>en / à</i> · <i>à quelle heure ?</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les transports · les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Billets et horaires</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Au guichet</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : acheter un billet. L'heure revient de l'unité 12 ; écrivez les heures au tableau.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Camila va voir Julien à Paris ce week-end. Elle achète son billet, parle des transports avec Thomas et téléphone à Julien.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« de metrô » → <b>en métro</b> (pas <i>de métro</i>). &nbsp;·&nbsp; « de bicicleta, a pé » → <b>à vélo, à pied</b>. &nbsp;·&nbsp; « passagem de ida e volta » → <b>un aller-retour</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 30.1 Trois dialogues (lent et naturel) · Piste 30.2 Les transports · Piste 30.3 Les phrases</div>""")

    q = [("Camila va à …", "Paris"), ("Son billet est un …", "aller-retour"), ("Le train part à … heures.", "neuf")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Camila va à la gare en", "métro", "."), ("Thomas va au bureau à", "vélo", "."), ("Quand il pleut, il prend le", "tramway", "."),
          ("Le train arrive à", "onze", "heures."), ("Julien vient en", "voiture", "."), ("À", "samedi", " !")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")} {c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : à la gare", "10 min")}
<p>Camila va à Paris ce week-end.</p>
{audiocard(["30.1 · SLOW", "30.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "30.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "30.1 · NATURAL")}
<div class="bank">métro · onze · samedi · tramway · vélo · voiture</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois. Expliquez <i>aller simple</i> / <i>aller-retour</i> avec la main.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    si = "".join(f"<tr><td style='width:25mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in
                 [("en", "en métro · en bus · en train · en tramway · en voiture · en avion"), ("à", "à pied · à vélo")])
    tm = "".join(f"<tr><td style='width:70mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in
                 [("Le train part à quelle heure ?", "Il part <b>à</b> neuf heures."), ("Le train arrive à quelle heure ?", "Il arrive <b>à</b> onze heures."), ("Vous allez au travail comment ?", "J'y vais <b>en</b> bus.")])
    ck = [("Je vais au travail", ["en", "à"], "en", "bus."), ("Elle va à l'école", ["en", "à"], "à", "pied."), ("Nous partons", ["en", "à"], "en", "train."), ("Il vient", ["en", "à"], "à", "vélo.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : comment et à quelle heure ?", "10 min")}
{sub("A", "Lisez : les transports.", "3 min")}
<table style="margin:0">{si}</table>
<div class="box"><h4>LA RÈGLE</h4><b>en</b> : on est <b>dans</b> le transport. &nbsp; <b>à</b> : à pied, à vélo (on est dessus ou dehors).<br><i>prendre</i> + article : je prends <b>le</b> métro.</div>
{sub("B", "Lisez : l'heure et la question.", "3 min")}
<table style="margin:0">{tm}</table>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">Le matin, je pars à {A("huit heures, en métro", "min-width:80mm")} .</p>""",
    18, """<ol><li>A : montrez une photo de la page 1 ; l'élève dit <i>en …</i> ou <i>à …</i>.</li>
<li>B : écrivez 3 heures au tableau ; l'élève demande et répond.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je vais de métro.</td><td><b>Je vais en métro.</b></td></tr>
<tr><td>Je vais en pied.</td><td><b>Je vais à pied.</b></td></tr>
<tr><td>Quelle heure part le train ?</td><td><b>Le train part à quelle heure ?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["30.2", "30.3"])}
{sub("A", "Écoutez et répétez. Les transports.", "2 min", "30.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S302)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "30.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S303)}</div>
<div class="box"><h4>LES SONS</h4><i>le train</i> [tʁɛ̃] · <i>le tramway</i> [tʁamwɛ]. &nbsp;·&nbsp; <i>neuf heures</i> [nœvœʁ] : le <i>f</i> se prononce [v].</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 30.2. 4B : piste 30.3.</li></ol>""")

    ends = ["Aller-retour, s'il vous plaît.", "À neuf heures.", "En métro."]
    conds = [("Le train part à quelle heure ?", "b"), ("Vous allez à la gare comment ?", "c"), ("Aller simple ou aller-retour ?", "a")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("Un billet", "pour", "Marseille, s'il vous plaît."), ("Je vais à Paris", "en", "train. (en / à)"), ("Tu vas au parc", "à", "pied ? (en / à)"), ("Le train part à quelle", "heure", "?")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("billet / Un / Nice / pour", "Un billet pour Nice."), ("arrive / train / Le / à / heures / dix", "Le train arrive à dix heures.")]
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

    tb = "".join(f"<tr><td style='width:45mm'><b>{a}</b></td><td>{h}</td><td>{v}</td><td>{p}</td></tr>" for a, h, v, p in
                 [("Paris", "9 h 00", "voie 3", "45 €"), ("Marseille", "10 h 15", "voie 1", "32 €"), ("Genève", "11 h 30", "voie 5", "28 €"), ("Nice", "14 h 45", "voie 2", "50 €")])
    qs = [("Le train pour Marseille part à quelle heure ?", "À dix heures quinze."), ("Le train pour Genève, c'est quelle voie ?", "Voie cinq."), ("Un billet pour Nice, c'est combien ?", "C'est cinquante euros.")]
    qt = "".join(f'<tr><td style="width:50%"><b>{a}</b></td><td>{A(x, "min-width:70mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Gare de Lyon Part-Dieu : les départs. Répondez.", "5 min")}
<table style="margin:0"><tr><th>Destination</th><th>Départ</th><th>Voie</th><th>Aller simple</th></tr>{tb}</table>
<table class="ck">{qt}</table>
{sub("B", "Jeu de rôle : au guichet. Achetez un billet. Puis changez de rôle.", "7 min")}
<div class="bank">Un billet pour … · aller simple · aller-retour · Ça fait combien ? · Le train part à quelle heure ? · C'est quelle voie ?</div>""",
    24, """<ol><li>A : puis demandez les autres destinations.</li>
<li>B : vous êtes d'abord au guichet. Pour un aller-retour, doublez le prix.</li></ol>""")

    pc = [("Unité 30", "Je peux acheter un billet."), ("Unité 30", "Je peux demander l'heure d'un train."),
          ("Unité 30", "Je peux dire comment je me déplace.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Je vais au travail", "en", "bus. (en / à)"), ("Nous allons au cinéma", "à", "pied. (en / à)"), ("Elle", "prend", "le métro. (prendre)"), ("Un aller", "simple", "ou un aller-retour ?")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Comment est-ce que vous allez au travail ? À quelle heure ? Écrivez trois phrases.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Au guichet : écrivez deux questions.</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (unité 31, <i>Allô ?</i>) : commencez par les phrases du devoir 2.</p>""")

    b.extra("Transcriptions", f"""
{sub("30.1", "À la gare (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("30.2", "Les transports")}
<p>{" · ".join(S302)}</p>
{sub("30.3", "Les phrases")}
<p>{" · ".join(S303)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 30 - Un billet, s'il vous plaît")
