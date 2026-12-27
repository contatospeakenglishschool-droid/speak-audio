# Speak! Essentiel A1 - Unité 34 "À l'hôtel" (tout en français, pour vrais débutants)
# Bloc 4: hôtel; est-ce que; il n'y a pas de; notre / votre / leur; nombres jusqu'à 1000.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 34", audio_json=os.path.join(HERE, "audio_fr-a1-unite-34.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'la réception', 'réception'), ('B', 'la douche', 'douche'), ('C', 'la valise', 'valise'), ('D', 'la chambre', 'chambre'),
          ('E', 'la serviette', 'serviette'), ('F', 'le lit', 'lit'), ('G', 'la clé', 'clé'), ('H', 'le petit-déjeuner', 'petit-déjeuner')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a1-unite-34"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["34.1 Dialogue"].split("\n")]
S342 = [l.split(": ", 1)[1] for l in RD["34.2 Les mots"].split("\n")]
S343 = [l.split(": ", 1)[1] for l in RD["34.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 34", "À l'hôtel", "Réserver une chambre et dire un problème",
                       [("VOUS POUVEZ", "réserver une chambre et dire un problème"),
                        ("LANGUE", "est-ce que ? · il n'y a pas de · notre, votre, leur"),
                        ("PRONONCIATION", "les nombres · nos‿amis")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("En voyage, je préfère …", "un hôtel"), ("Dans ma valise, il y a …", "des vêtements"), ("Au petit-déjeuner, je prends …", "un café")])
    b.page(f"""{sec(1, "Échauffement : à l'hôtel", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "34.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 34.2 (les huit premiers mots). Montrez chaque photo ; l'élève répète et écrit.</li>
<li>B : réponses libres. Révision de l'unité 33 : <i>Tu es libre samedi ?</i></li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Réserver, arriver, un problème</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>notre, votre, leur</i> · <i>est-ce que</i></td><td>3</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les mots, les nombres, les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Possessifs et nombres</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>À la réception</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4><i>mon, ton, son</i> et <i>votre</i> sont déjà connus. Ajoutez <i>notre</i> et <i>leur</i> avec des gestes : vous et moi, eux. Les nombres : reconnaître d'abord, produire ensuite.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>En avril, Camila et Nadia passent un week-end à Annecy. Camila réserve une chambre à l'Hôtel du Lac. Dans la chambre, il n'y a pas de serviettes, et les voisins font la fête.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« seu / sua » (de vocês) → <b>votre</b> ; « deles » → <b>leur</b>. &nbsp;·&nbsp; « não tem toalhas » → <b>il n'y a pas de serviettes</b>. &nbsp;·&nbsp; <b>la clé</b> est féminin ; <b>le lit</b> = a cama (masculin).</div>
<div class="box"><h4>AUDIO</h4>Piste 34.1 Trois dialogues (lent et naturel) · Piste 34.2 Les mots et les nombres · Piste 34.3 Les phrases</div>""")

    q = [("Camila réserve pour … personnes.", "deux"), ("Pour … nuits.", "deux"), ("La nuit : … euros.", "cent vingt")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Voici", "nos", "papiers."), ("Voici vos", "clés", "."), ("Un problème dans", "notre", "chambre."),
          ("Il n'y a", "pas", "de serviettes."), ("J'apporte", "vos", "serviettes."), ("", "Leur", "fête finit à dix heures.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : un week-end à Annecy", "10 min")}
<p>Camila et Nadia à l'Hôtel du Lac.</p>
{audiocard(["34.1 · SLOW", "34.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "34.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "34.1 · NATURAL")}
<div class="bank">clés · Leur · nos · notre · pas · vos</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    tm = "".join(f"<tr><td style='width:40mm'><b>{a}</b></td><td>{v}</td><td>{w}</td></tr>" for a, v, w in
                 [("à moi · à toi · à lui", "mon, ton, son / ma, ta, sa", "mes, tes, ses"), ("à nous", "<b>notre</b> chambre", "<b>nos</b> papiers"),
                  ("à vous", "<b>votre</b> nom", "<b>vos</b> clés"), ("à eux / à elles", "<b>leur</b> fête", "<b>leurs</b> valises")])
    ck = [("Nous avons", ["notre", "nos"], "nos", "valises."), ("Madame, voici", ["votre", "vos"], "votre", "clé."), ("Ils cherchent", ["leur", "leurs"], "leur", "chambre."), ("Il n'y a pas", ["de", "des"], "de", "douche.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : notre, votre, leur", "10 min")}
{sub("A", "Lisez : à qui ?", "3 min")}
<table style="margin:0"><tr><th></th><th>un objet</th><th>deux objets ou plus</th></tr>{tm}</table>
{sub("B", "Lisez : la question et la négation.", "2 min")}
<div class="bank">– <b>Est-ce que</b> vous avez une chambre ? &nbsp; – Désolé, <b>il n'y a pas de</b> chambre libre.</div>
<div class="box"><h4>LA RÈGLE</h4><i>notre, votre, leur</i> : masculin et féminin, c'est pareil. Au pluriel : <i><b>nos, vos, leurs</b></i>. &nbsp;·&nbsp; <i><b>Est-ce que</b></i> + phrase = question. &nbsp;·&nbsp; <i>il y a <b>une</b></i> → <i>il n'y a pas <b>de</b></i>.</div>
{sub("C", "Observez dans l'écoute. Complétez.", "2 min")}
<p>Camila : « {A("Est-ce que", "min-width:28mm")} vous avez une chambre ? » &nbsp; Nadia : « Voici {A("nos", "min-width:18mm")} papiers. »</p>
{sub("D", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>""",
    18, """<ol><li>A : montrez des objets ; l'élève dit <i>notre, votre, leur …</i></li>
<li>D : l'élève lit chaque phrase complète.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Nos chambre est petite.</td><td><b>Notre chambre est petite.</b></td></tr>
<tr><td>Il n'y a pas des serviettes.</td><td><b>Il n'y a pas de serviettes.</b></td></tr>
<tr><td>Deux cents quatorze.</td><td><b>Deux cent quatorze.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["34.2", "34.3"])}
{sub("A", "Écoutez et répétez. Les mots et les nombres.", "2 min", "34.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S342[:8])}<br>{" &nbsp;·&nbsp; ".join(f"{n} ({d})" for n, d in zip(S342[8:], [100, 120, 200, 214, 500, 900, 1000]))}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "34.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S343)}</div>
<div class="box"><h4>LES SONS</h4><i>nos‿amis</i> [nozami] : on fait la liaison. &nbsp;·&nbsp; <i>cent</i> [sɑ̃] : le <i>t</i> ne se prononce pas. &nbsp;·&nbsp; <i>mille</i> [mil].</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 34.2. 4B : piste 34.3.</li></ol>""")

    ends = ["Deux nuits.", "Oui, pour combien de personnes ?", "Désolé, j'arrive tout de suite."]
    conds = [("Est-ce que vous avez une chambre ?", "b"), ("Pour combien de nuits ?", "a"), ("La douche ne marche pas.", "c")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("Nous cherchons", "notre", "hôtel. (à nous)"), ("Voici", "vos", "clés. (à vous)"), ("Ils ont", "leurs", "valises. (à eux)"), ("La chambre coûte", "trois cents", "euros. (300)")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("vous / une / Est-ce que / chambre / avez / ?", "Est-ce que vous avez une chambre ?"), ("pas / n'y / Il / a / de / lit", "Il n'y a pas de lit.")]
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

    tb = "".join(f"<tr><td style='width:45mm'><b>{d}</b></td><td>{m}</td><td>{s}</td></tr>" for d, m, s in
                 [("Hôtel du Lac", "120 € la nuit", "petit-déjeuner, douche"), ("Hôtel de la Gare", "75 € la nuit", "douche, pas de petit-déjeuner"), ("Hôtel Bellevue", "210 € la nuit", "petit-déjeuner, piscine")])
    qs = [("C'est combien à l'Hôtel de la Gare ?", "Soixante-quinze euros la nuit."), ("Est-ce qu'il y a une piscine à l'Hôtel du Lac ?", "Non, il n'y a pas de piscine."), ("Deux nuits à l'Hôtel du Lac : c'est combien ?", "Deux cent quarante euros.")]
    qt = "".join(f'<tr><td style="width:50%"><b>{a}</b></td><td>{A(x, "min-width:75mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez les trois hôtels. Répondez.", "5 min")}
<table style="margin:0"><tr><th>Hôtel</th><th>Prix</th><th>Services</th></tr>{tb}</table>
<table class="ck">{qt}</table>
{sub("B", "Jeu de rôle : à la réception. Réservez une chambre, puis dites un problème.", "7 min")}
<div class="bank">Est-ce que vous avez … ? · Pour … personnes, … nuits. · C'est combien ? · Voici … · Il y a un problème dans … · Il n'y a pas de … · … ne marche pas.</div>""",
    24, """<ol><li>A : puis demandez : <i>Quel hôtel est-ce que vous choisissez ? Pourquoi ?</i></li>
<li>B : vous êtes le réceptionniste. Puis on change.</li></ol>""")

    pc = [("Unité 31", "Je peux prendre un rendez-vous."), ("Unité 32", "Je peux parler du temps."), ("Unité 33", "Je peux inviter un ami."),
          ("Unité 34", "Je peux réserver une chambre.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Nous avons", "notre", "réservation. (à nous)"), ("Monsieur, voici", "votre", "chambre. (à vous)"), ("Ils aiment", "leur", "hôtel. (à eux)"), ("Il n'y a pas", "de", "serviettes.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Écrivez un message à un hôtel : les dates, les personnes, une question.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Écrivez en lettres : 150 · 320 · 1000.</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (unité 35, <i>Votre adresse, s'il vous plaît</i>) : corrigez les nombres du devoir 3 : <i>cent cinquante, trois cent vingt, mille</i>.</p>""")

    b.extra("Transcriptions", f"""
{sub("34.1", "Trois dialogues (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("34.2", "Les mots et les nombres")}
<p>{" · ".join(S342)}</p>
{sub("34.3", "Les phrases")}
<p>{" · ".join(S343)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 34 - À l'hôtel")
