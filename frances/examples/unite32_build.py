# Speak! Essentiel A1 - Unité 32 "Quel temps fait-il ?" (tout en français, pour vrais débutants)
# Bloc 4: météo, saisons, mois, dates; faire (toutes les personnes).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 32", audio_json=os.path.join(HERE, "audio_fr-a1-unite-32.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule: bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'le printemps', 'printemps'), ('B', "l'hiver", 'hiver'), ('C', 'le vent', 'vent'), ('D', "l'automne", 'automne'),
          ('E', 'le soleil', 'soleil'), ('F', 'la neige', 'neige'), ('G', "l'été", 'été'), ('H', 'la pluie', 'pluie')]

RD = json.load(open(os.path.join(HERE, "roteiro.json"), encoding="utf-8"))["units"]["fr-a1-unite-32"]
SCRIPT = [tuple(l.split(": ", 1)) for l in RD["32.1 Dialogue"].split("\n")]
S322 = [l.split(": ", 1)[1] for l in RD["32.2 Les mots"].split("\n")]
S323 = [l.split(": ", 1)[1] for l in RD["32.3 Les phrases"].split("\n")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 32", "Quel temps fait-il ?", "Parler du temps, des saisons et des dates",
                       [("VOUS POUVEZ", "dire le temps, la saison et la date"),
                        ("LANGUE", "il fait · il pleut · faire"),
                        ("PRONONCIATION", "ils font × ils vont")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Ma saison préférée : …", "l'été"), ("Mon mois préféré : …", "décembre"), ("Aujourd'hui, il fait …", "chaud")])
    b.page(f"""{sec(1, "Échauffement : le temps et les saisons", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "32.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 32.2 (les huit premiers mots). Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 31 : <i>Vous pouvez venir lundi ?</i></li>
<li>B : réponses libres. Au Brésil, les saisons sont inversées : en juillet, c'est l'hiver.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Trois conversations sur le temps</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>il fait</i> · <i>faire</i></td><td>3</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les mots, les mois, les phrases</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Le temps et les dates</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>La météo</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>C'est la première fois que l'élève voit <i>nous</i> et <i>ils</i> dans un tableau. D'abord <i>je, tu, il, vous</i> (connus), puis les deux nouvelles formes avec des phrases courtes. Les mois : écouter et répéter, sans les apprendre tous aujourd'hui.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>C'est février à Lyon. Il pleut, et Camila pense à la plage de Recife. Au café, elle parle du week-end avec Nadia. Julien téléphone de Paris : il vient le trois mars.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« está frio » → <b>il fait froid</b> (pas <i>il est froid</i>). &nbsp;·&nbsp; « vocês fazem » → <b>vous faites</b>. &nbsp;·&nbsp; « em março » → <b>en mars</b>, mais <b>le trois mars</b> (sans <i>de</i>).</div>
<div class="box"><h4>AUDIO</h4>Piste 32.1 Trois dialogues (lent et naturel) · Piste 32.2 Les mots et les mois · Piste 32.3 Les phrases</div>""")

    q = [("À Lyon, il fait …", "froid"), ("À Lyon, il …", "pleut"), ("En février, à Recife, il fait …", "chaud")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Avec Hugo, nous", "faisons", "du vélo."), ("Mes cousins", "font", "du ski."), ("Il y a du", "vent", "à Lyon."),
          ("À Paris, il", "neige", "."), ("Julien vient le trois", "mars", "."), ("C'est au", "printemps", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : quel temps fait-il ?", "10 min")}
<p>Trois conversations de Camila.</p>
{audiocard(["32.1 · SLOW", "32.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "32.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "32.1 · NATURAL")}
<div class="bank">faisons · font · mars · neige · printemps · vent</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    tm = "".join(f"<tr><td style='width:30mm'><b>{a}</b></td><td>{v}</td><td><i>{w}</i></td></tr>" for a, v, w in
                 [("je", "fai<b>s</b>", "Je fais du sport."), ("tu", "fai<b>s</b>", "Qu'est-ce que tu fais ?"), ("il / elle", "fai<b>t</b>", "Il fait du vélo."),
                  ("nous", "fais<b>ons</b>", "Nous faisons du vélo."), ("vous", "fai<b>tes</b>", "Qu'est-ce que vous faites ?"), ("ils / elles", "<b>font</b>", "Ils font du ski.")])
    ck = [("Il", ["fait", "est"], "fait", "froid."), ("Nous", ["faisons", "faites"], "faisons", "du sport."), ("Ils", ["fait", "font"], "font", "du ski."), ("Vous", ["faites", "faisez"], "faites", "du vélo ?")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : il fait · faire", "10 min")}
{sub("A", "Lisez : le temps et le verbe faire.", "4 min")}
<table style="margin:0"><tr><th>Le temps</th><th>La saison, le mois, la date</th></tr>
<tr><td><b>Il fait</b> beau / chaud / froid.<br><b>Il pleut.</b> <b>Il neige.</b><br><b>Il y a</b> du soleil / du vent.</td>
<td><b>au</b> printemps · <b>en</b> été, <b>en</b> automne, <b>en</b> hiver<br><b>en</b> mars, <b>en</b> juillet<br><b>le</b> trois mars · <b>le premier</b> mai</td></tr></table>
<table style="margin:1.5mm 0 0"><tr><th></th><th>faire</th><th></th></tr>{tm}</table>
<div class="box"><h4>LA RÈGLE</h4><i>Il fait, il pleut, il neige</i> : ce <i>il</i> n'est pas une personne. &nbsp;·&nbsp; <i>faire du / de la</i> + activité : <i>faire <b>du</b> sport, <b>de la</b> natation</i>.</div>
{sub("B", "Observez dans l'écoute. Complétez.", "2 min")}
<p>Julien : « Il {A("neige", "min-width:24mm")} ! » &nbsp; Camila : « Nous {A("faisons", "min-width:24mm")} du vélo. »</p>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>""",
    18, """<ol><li>A : d'abord la météo avec des gestes ; puis <i>faire</i>. Dites un pronom ; l'élève donne la forme.</li>
<li>C : l'élève lit chaque phrase complète à voix haute.</li></ol>""")

    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>Il est froid aujourd'hui.</td><td><b>Il fait froid aujourd'hui.</b></td></tr>
<tr><td>Vous faisez du sport ?</td><td><b>Vous faites du sport ?</b></td></tr>
<tr><td>Le trois de mars.</td><td><b>Le trois mars.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["32.2", "32.3"])}
{sub("A", "Écoutez et répétez. Les mots et les mois.", "2 min", "32.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S322[:8])}<br>{" &nbsp;·&nbsp; ".join(S322[8:])}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "32.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S323)}</div>
<div class="box"><h4>LES SONS</h4><i>ils font</i> [fɔ̃] (<i>faire</i>) · <i>ils vont</i> [vɔ̃] (<i>aller</i>). &nbsp;·&nbsp; <i>le temps</i> [tɑ̃] : le <i>ps</i> ne se prononce pas.</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 32.2. 4B : piste 32.3.</li></ol>""")

    ends = ["Il fait très chaud.", "Il neige.", "Nous faisons du sport."]
    conds = [("En janvier, à Recife, …", "a"), ("En hiver, à la montagne, …", "b"), ("Le samedi, avec mes amis, …", "c")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("Je", "fais", "du vélo. (faire)"), ("Nous", "faisons", "du ski en hiver. (faire)"), ("Mes parents", "font", "du sport. (faire)"), ("Qu'est-ce que vous", "faites", "en été ? (faire)")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("fait / temps / Quel / il / ?", "Quel temps fait-il ?"), ("du / a / Il / vent / y", "Il y a du vent.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("B", "Complétez.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A et B : l'élève lit les phrases à voix haute.</li>
<li>C : attention à l'inversion <i>fait-il</i> : une formule à apprendre telle quelle.</li></ol>""")

    tb = "".join(f"<tr><td style='width:35mm'><b>{d}</b></td><td>{m}</td><td>{s}</td></tr>" for d, m, s in
                 [("Lyon", "pluie", "8 °C"), ("Lille", "vent", "6 °C"), ("Nice", "soleil", "15 °C"), ("Chamonix", "neige", "- 2 °C"), ("Recife", "soleil", "31 °C")])
    qs = [("Quel temps fait-il à Nice ?", "Il fait beau. Il y a du soleil."), ("Et à Lyon ?", "Il pleut."), ("Où est-ce qu'il fait très chaud ?", "À Recife.")]
    qt = "".join(f'<tr><td style="width:45%"><b>{a}</b></td><td>{A(x, "min-width:80mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "La météo de février. Répondez.", "5 min")}
<table style="margin:0"><tr><th>Ville</th><th>Temps</th><th>Température</th></tr>{tb}</table>
<table class="ck">{qt}</table>
{sub("B", "Jeu de rôle : au téléphone avec un ami. Parlez du temps, de la saison et du week-end.", "7 min")}
<div class="bank">Quel temps fait-il chez toi ? · Il fait … · En été, je fais … · Et toi, qu'est-ce que tu fais ? · Tu viens quand ? · Le … (date).</div>""",
    24, """<ol><li>A : puis demandez : <i>Et dans votre ville, aujourd'hui ?</i></li>
<li>B : dos à dos. L'élève pose les questions, puis on change. Demandez aussi la date de son anniversaire : <i>C'est le …</i></li></ol>""")

    pc = [("Unité 29", "Je peux expliquer un chemin."), ("Unité 30", "Je peux acheter un billet."), ("Unité 31", "Je peux prendre un rendez-vous."),
          ("Unité 32", "Je peux parler du temps et dire une date.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Aujourd'hui, il", "fait", "froid."), ("En été, nous", "faisons", "du vélo. (faire)"), ("Ils", "font", "du sport le samedi. (faire)"), ("Je viens", "en", "avril.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Quel temps fait-il dans votre ville aujourd'hui ?</b></p>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Qu'est-ce que vous faites en été ? Et en hiver ?</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (unité 33, <i>Tu es libre samedi ?</i>) : lisez les devoirs 2 et 3 ; vous posez des questions oralement.</p>""")

    b.extra("Transcriptions", f"""
{sub("32.1", "Trois conversations (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("32.2", "Les mots")}
<p>{" · ".join(S322)}</p>
{sub("32.3", "Les phrases")}
<p>{" · ".join(S323)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 32 - Quel temps fait-il")
