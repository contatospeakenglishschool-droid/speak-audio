# Speak! Essentiel A1 - Unité 17 "Les règles de la maison" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 7): règles de la maison, colocation; pronoms COD le, la, les; il faut, interdit de.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 17", audio_json=os.path.join(HERE, "audio_fr-a1-unite-17.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'la porte', 'porte'), ('B', 'les courses', 'courses'), ('C', 'la poubelle', 'poubelle'), ('D', "l'aspirateur", 'aspirateur'),
          ('E', 'la fenêtre', 'fenêtre'), ('F', 'la vaisselle', 'vaisselle'), ('G', 'la clé', 'clé'), ('H', 'le linge', 'linge')]

SCRIPT = [('Narratrice', "Dialogue un. Lundi, dans l'immeuble."), ('Madame Lefèvre', "Camila, dans l'immeuble, il y a des règles."), ('Camila', "Je vous écoute, madame."), ('Madame Lefèvre', "Il faut fermer la porte le soir. Et il est interdit de fumer dans l'escalier."), ('Camila', "Pas de problème. La porte, je la ferme toujours."), ('Narratrice', "Dialogue deux. Mercredi, chez Hugo."), ('Léa', "Hugo, la vaisselle ! Tu la fais ?"), ('Hugo', "Oui, je la fais ce soir."), ('Léa', "Et le linge ?"), ('Hugo', "Je le fais demain."), ('Léa', "Et les courses ?"), ('Hugo', "Les courses ? Tu les fais, toi !"), ('Narratrice', "Dialogue trois. Vendredi soir."), ('Camila', "Hugo, il est dix heures. Il est interdit de faire du bruit !"), ('Hugo', "Oh, pardon ! La musique, je l'arrête tout de suite."), ('Camila', "Merci. Bonne nuit !")]
S172 = ["l'aspirateur", 'la clé', 'les courses', 'la fenêtre', 'le linge', 'la porte', 'la poubelle', 'la vaisselle']
S173 = ['Il faut fermer la porte.', 'Il est interdit de fumer.', 'La vaisselle ? Je la fais.', 'Le linge ? Je le fais.', 'Les courses ? Je les fais.', "La musique ? Je l'arrête.", 'le linge … les courses', 'Bonne nuit !']


def sign(kind, w=24):
    red, blue, ink = "#b3261e", "#176074", "#222"
    icons = {
        "fumer": '<rect x="14" y="30" width="26" height="6" fill="#222"/><rect x="42" y="30" width="5" height="6" fill="#b5793a"/><path d="M45 26q-6-5 0-10" stroke="#222" stroke-width="2.5" fill="none"/>',
        "bruit": '<path d="M22 40V20l20-4v20" stroke="#222" stroke-width="3" fill="none"/><ellipse cx="18" cy="41" rx="6" ry="4.5" fill="#222"/><ellipse cx="38" cy="37" rx="6" ry="4.5" fill="#222"/>',
        "telephone": '<rect x="22" y="13" width="16" height="32" rx="3" fill="#222"/><rect x="25" y="17" width="10" height="21" fill="#fff"/>',
        "porte": '<rect x="20" y="13" width="20" height="33" fill="#fff"/><circle cx="35" cy="30" r="2.2" fill="#176074"/>',
        "poubelle": '<path d="M19 22h22l-2.5 24h-17z" fill="#fff"/><path d="M17 18h26M26 18v-4h8v4" stroke="#fff" stroke-width="3" fill="none"/>',
        "lumiere": '<circle cx="30" cy="24" r="10" fill="#fff"/><path d="M26 33h8v9h-8z" fill="#fff"/>',
    }
    if kind in ("fumer", "bruit", "telephone"):
        frame = f'<circle cx="30" cy="30" r="27" fill="#fff" stroke="{red}" stroke-width="5"/>{icons[kind]}<path d="M11 11L49 49" stroke="{red}" stroke-width="4.5"/>'
    else:
        frame = f'<circle cx="30" cy="30" r="29" fill="{blue}"/>{icons[kind]}'
    return f'<svg width="{w}mm" height="{w}mm" viewBox="0 0 60 60">{frame}</svg>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 17", "Les règles de la maison", "Les tâches et les règles",
                       [("VOUS POUVEZ", "dire les règles et qui fait quoi à la maison"),
                        ("LANGUE", "il faut · il est interdit de · je le fais · je la fais · je les fais"),
                        ("PRONONCIATION", "le [ə] × les [e]")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("La vaisselle ? Chez moi, …", "je la fais"), ("Le ménage ? …", "je le fais / je ne le fais pas"), ("Les courses ? …", "je les fais")])
    b.page(f"""{sec(1, "Échauffement : à la maison", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "17.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 17.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 16 : <i>Où sont vos clés ?</i></li>
<li>B : donnez la formule <i>je la fais</i> sans expliquer : la grammaire arrive page 3.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de la maison avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Les règles, les tâches, le bruit</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>il faut, interdit de</i> · <i>le, la, les</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>La maison · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Les pronoms et les règles</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Les panneaux · qui fait quoi ?</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : parler des règles de la maison. Trois nouveautés : <i>il faut + infinitif</i> ; <i>il est interdit de + infinitif</i> ; <i>je le / la / les fais</i>.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Lundi, Madame Lefèvre explique les règles de l'immeuble à Camila. Mercredi, Léa, la sœur de Hugo, demande qui fait la vaisselle, le linge et les courses. Vendredi à dix heures, la musique de Hugo est trop forte.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>Le pronom est <b>avant</b> le verbe : <i>je la fais</i> (« eu faço »). On ne le supprime pas : <i>Oui, je fais.</i> ✗ &nbsp;·&nbsp; <i>Il faut</i> = « é preciso » ; il ne change jamais. &nbsp;·&nbsp; <i>La vaisselle</i> = louça ; <i>le linge</i> = roupa para lavar.</div>
<div class="box"><h4>AUDIO</h4>Piste 17.1 Trois dialogues (lent et naturel) · Piste 17.2 La maison · Piste 17.3 Les phrases</div>""")

    q = [("Il faut fermer …", "la porte"), ("Il est interdit de …", "fumer (dans l'escalier)"), ("La porte, Camila la … toujours.", "ferme")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("La vaisselle ? Je", "la", " fais ce soir."), ("Le linge ? Je", "le", " fais demain."), ("Les courses ? Tu", "les", " fais, toi !"),
          ("Il est dix", "heures", "."), ("Il est", "interdit", " de faire du bruit !"), ("La musique, je l'", "arrête", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : les règles", "10 min")}
<p>Trois moments dans l'immeuble de Camila.</p>
{audiocard(["17.1 · SLOW", "17.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "17.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "17.1 · NATURAL")}
<div class="bank">arrête · heures · interdit · la · le · les</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. Faites écouter la différence <i>le / les</i>.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Hugo, puis on change.</li></ol>""")

    ty = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td></tr>" for a, v in
                 [("<u>le</u> linge", "Je <u>le</u> fais."), ("<u>la</u> vaisselle", "Je <u>la</u> fais."), ("<u>les</u> courses", "Je <u>les</u> fais."), ("la musique (+ voyelle)", "Je <u>l'</u>arrête.")])
    rules = "".join(f'<td style="width:50%;text-align:center">{sign(k, 20)}<br><b>{w}</b><br><span class="small">{e}</span></td>' for k, w, e in
                    [("porte", "Il faut + infinitif", "Il faut fermer la porte."), ("fumer", "Il est interdit de + infinitif", "Il est interdit de fumer.")])
    ck = [("Le linge ? Je", ["le", "la"], "le", "fais."), ("La vaisselle ? Je", ["le", "la"], "la", "fais."), ("Il faut", ["fermer", "ferme"], "fermer", "la porte."), ("Il est interdit", ["de", "à"], "de", "fumer.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : les règles et les pronoms", "10 min")}
{sub("A", "Regardez et lisez.", "4 min")}
<table style="margin:0 0 2mm;background:#fff"><tr>{rules}</tr></table>
<table style="margin:0"><tr><th>le nom</th><th>le pronom</th></tr>{ty}</table>
<div class="box"><h4>LA RÈGLE</h4><b>le, la, les</b> remplacent un nom. Ils sont <b>avant le verbe</b> : La porte ? Je <b>la</b> ferme.<br>Devant une voyelle : <b>l'</b>. Après <i>il faut</i> et <i>interdit de</i> : <b>l'infinitif</b>.</div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Chez vous. Écrivez une règle.", "3 min")}
<p style="line-height:2.2">Chez moi, il faut {A("fermer la porte, sortir la poubelle…", "min-width:80mm")} .<br>Il est interdit de {A("fumer, faire du bruit…", "min-width:70mm")} .</p>""",
    30, """<ol><li>A : montrez un objet (la porte, le livre, les clés) ; l'élève dit <i>je la ferme, je le prends, je les prends</i>.</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : acceptez tout infinitif correct.</li></ol>""")

    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Je fais la.</td><td><b>Je la fais.</b></td></tr>
<tr><td>Il faut ferme la porte.</td><td><b>Il faut fermer la porte.</b></td></tr>
<tr><td>Il est interdit fumer.</td><td><b>Il est interdit de fumer.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["17.2", "17.3"])}
{sub("A", "Écoutez et répétez. La maison.", "2 min", "17.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S172)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "17.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S173)}</div>
<div class="box"><h4>LES SONS</h4><i>le</i> [lə] : bouche ronde. &nbsp;·&nbsp; <i>les</i> [le] : sourire. &nbsp;·&nbsp; <i>il faut</i> [ilfo], <i>interdit</i> [ɛ̃tɛʁdi] : le <i>t</i> final est muet.</div>""",
    36, """<ol><li>Erreurs : la première est la plus fréquente. Répétez : <i>je <b>la</b> fais</i>.</li>
<li>4A : piste 17.2. 4B : piste 17.3. Dites <i>le</i> ou <i>les</i> au hasard : l'élève montre un doigt ou la main.</li></ol>""")

    pr = [("Tu fais le ménage ?", "le", "fais."), ("Tu fais la cuisine ?", "la", "fais."), ("Tu sors la poubelle ?", "la", "sors."), ("Tu prends les clés ?", "les", "prends.")]
    pl = [f'<li value="{i+1}">{a} → Oui, je {A(x, "min-width:14mm")} {e}</li>' for i, (a, x, e) in enumerate(pr)]
    ru = [("porte", "Il faut", "fermer la porte."), ("fumer", "Il est interdit de", "fumer."), ("poubelle", "Il faut", "sortir la poubelle."), ("bruit", "Il est interdit de", "faire du bruit.")]
    rl = "".join(f'<td style="width:25%;text-align:center" class="small">{sign(k, 15)}<br>{A(x, "min-width:30mm")}<br>{e}</td>' for k, x, e in ru)
    od = [("fais / la / Je / ce soir", "Je la fais ce soir."), ("faut / la / Il / fermer / fenêtre", "Il faut fermer la fenêtre."), ("de / Il / fumer / est / interdit", "Il est interdit de fumer.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:100mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Complétez : le, la, les.", "3 min")}
<ol style="line-height:1.8">{"".join(pl)}</ol>
{sub("B", "Il faut ou il est interdit de ? Complétez.", "2 min")}
<table style="margin:0;background:#fff"><tr>{rl}</tr></table>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    24, """<ol><li>A : faites répéter la question et la réponse.</li>
<li>B : rond rouge = interdit ; rond bleu = il faut.</li></ol>""")

    sg = [("telephone", "Il est interdit de téléphoner."), ("lumiere", "Il faut éteindre la lumière."), ("bruit", "Il est interdit de faire du bruit."), ("poubelle", "Il faut sortir la poubelle.")]
    st = "".join(f'<tr><td style="width:24mm;text-align:center">{sign(k, 14)}</td><td>{A(x, "min-width:110mm")}</td></tr>' for k, x in sg)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez les panneaux. Dites et écrivez la règle.", "6 min")}
<div class="bank">téléphoner · éteindre la lumière · faire du bruit · sortir la poubelle</div>
<table class="ck">{st}</table>
{sub("B", "Qui fait quoi chez vous ? Parlez avec l'enseignant.", "6 min")}
<div class="msg"><b>A :</b> La vaisselle, qui la fait chez vous ?<br><b>B :</b> Moi, je la fais. Et les courses, mon mari les fait.</div>
<div class="bank">la vaisselle · le linge · les courses · le ménage · la cuisine</div>""",
    24, """<ol><li>A : mimez si nécessaire. <i>éteindre</i> est seulement pour cet exercice.</li>
<li>B : acceptez <i>ma femme, mon colocataire, mes enfants</i>. L'élève pose aussi les questions.</li></ol>""")

    pc = [("Unité 15", "Je peux dire ce que j'ai fait."), ("Unité 16", "Je peux dire où sont les objets."),
          ("Unité 17", "Je peux dire une règle."), ("Unité 17", "Je peux dire qui fait quoi.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Le linge ? Je", "le", "fais samedi."), ("La fenêtre ? Je", "la", "ferme."), ("Les courses ? Je", "les", "fais."), ("La musique ? Je", "l'", "arrête.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:14mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez : le, la, les, l'.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Complétez : il faut ou interdit ?</b><br>Il est {A("interdit", "min-width:25mm")} de fumer. {A("Il faut", "min-width:25mm")} fermer la porte.</p>
<p style="margin-top:2mm"><b>3. Écrivez quatre règles pour votre maison.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit ses règles (devoir 3). Puis : <i>Révision 2</i> (unités 10 à 17).</p>""")

    b.extra("Transcriptions", f"""
{sub("17.1", "Les règles (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("17.2", "La maison")}
<p>{" · ".join(S172)}</p>
{sub("17.3", "Les phrases")}
<p>{" · ".join(S173)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 17 - Les règles de la maison")
