# Speak! Essentiel A1 - Unité 26 "C'était bien ?" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan: parler d'une expérience et donner son avis; c'est / c'était; révision présent, futur proche, passé composé, pronoms.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 26", audio_json=os.path.join(HERE, "audio_fr-a1-unite-26.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,7,0,6,3,1,4).
PHOTOS = [('A', 'la randonnée', 'randonnée'), ('B', 'le film', 'film'), ('C', 'le voyage', 'voyage'), ('D', "l'exposition", 'exposition'),
          ('E', 'le spectacle', 'spectacle'), ('F', 'le match', 'match'), ('G', 'la fête', 'fête'), ('H', 'le pique-nique', 'pique-nique')]

SCRIPT = [('Narratrice', "Dialogue un. Lundi, au bureau."), ('Thomas', "Alors, ce week-end, c'était bien ?"), ('Camila', "C'était super ! J'ai fait une randonnée."), ('Thomas', "Ce n'était pas trop fatigant ?"), ('Camila', "Un peu, mais c'était très beau."), ('Narratrice', "Dialogue deux. À la gare."), ('Camila', "Tu as aimé Lyon ?"), ('Julien', "Beaucoup ! J'ai adoré le pique-nique."), ('Camila', "Tu vas revenir ?"), ('Julien', "Oui, je vais revenir en été."), ('Narratrice', "Dialogue trois. Au café de Nadia."), ('Nadia', "Et les films français, tu les aimes ?"), ('Camila', "Je les adore ! Hier, j'ai vu une comédie."), ('Nadia', "C'était comment ?"), ('Camila', "Très drôle. Ce soir, je vais voir un autre film.")]
S262 = ["l'exposition", 'la fête', 'le film', 'le match', 'le pique-nique', 'la randonnée', 'le spectacle', 'le voyage']
S263 = ["C'était bien ?", "C'était super !", "C'était très intéressant.", "C'était un peu fatigant.", "Ce n'était pas mal.", "C'était comment ?", "J'ai adoré !", "Je vais revenir."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 26", "C'était bien ?", "Raconter et donner son avis",
                       [("VOUS POUVEZ", "raconter une expérience et dire votre avis"),
                        ("LANGUE", "c'est · c'était · hier, aujourd'hui, demain"),
                        ("PRONONCIATION", "c'est × c'était")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Mon dernier film : …", "une comédie"), ("C'était …", "très drôle"), ("Ce week-end, je vais …", "faire une randonnée")])
    b.page(f"""{sec(1, "Échauffement : les sorties", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "26.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 26.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 25 : <i>Il y a plus de cafés ou plus d'arbres dans votre rue ?</i></li>
<li>B : aidez avec <i>drôle, beau, long, intéressant</i>.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 sorties avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>C'était comment ?</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td><i>c'est, c'était</i> · trois temps</td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>Les sorties · les avis</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>Révision des temps et des pronoms</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Raconter une expérience</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : raconter une sortie et dire son avis. Une seule nouveauté : <i>c'était</i> + adjectif. Le reste est une <b>révision</b> (unités 11, 15, 20, 25).</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Lundi, Camila raconte sa randonnée à Thomas. Julien rentre à Paris : à la gare, il donne son avis sur Lyon. Au café, Camila parle de cinéma avec Nadia.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« foi legal » → <b>c'était bien</b> (pas <i>c'est été</i>). &nbsp;·&nbsp; « eu adoro eles » → <b>je les adore</b>. &nbsp;·&nbsp; « vou voltar » → <b>je vais revenir</b>.</div>
<div class="box"><h4>AUDIO</h4>Piste 26.1 Trois dialogues (lent et naturel) · Piste 26.2 Les sorties · Piste 26.3 Les phrases</div>""")

    q = [("Camila a fait …", "une randonnée"), ("C'était très …", "beau"), ("C'était un peu …", "fatigant")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("J'ai", "adoré", " le pique-nique."), ("Je vais", "revenir", " en été."), ("Les films français ? Je", "les", " adore."),
          ("Hier, j'ai", "vu", " une comédie."), ("C'était", "comment", " ?"), ("Ce soir, je vais", "voir", " un autre film.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : c'était comment ?", "10 min")}
<p>Camila, Julien, Nadia : des avis.</p>
{audiocard(["26.1 · SLOW", "26.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "26.1 · SLOW")}
<table class="ck" style="width:90%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "26.1 · NATURAL")}
<div class="bank">adoré · comment · les · revenir · voir · vu</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    si = "".join(f"<tr><td style='width:45mm'><b>{a}</b></td><td>{v}</td></tr>" for a, v in [("maintenant : c'est", "Le film ? <b>C'est</b> drôle."), ("avant : c'était", "La fête ? <b>C'était</b> super."), ("négatif", "<b>Ce n'était pas</b> intéressant.")])
    tm = "".join(f"<tr><td style='width:30mm'><b>{a}</b></td><td>{v}</td><td><b>{e}</b></td></tr>" for a, v, e in
                 [("hier", "passé composé", "j'ai vu · je suis allé(e)"), ("aujourd'hui", "présent", "je vois · je vais"), ("demain", "futur proche", "je vais voir · je vais aller")])
    ck = [("Hier,", ["c'est", "c'était"], "c'était", "bien."), ("Demain, je", ["vais voir", "ai vu"], "vais voir", "Léa."), ("Hier, j'", ["ai vu", "vais voir"], "ai vu", "Léa."), ("Hier, je", ["suis allé", "ai allé"], "suis allé", "au parc.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : raconter", "10 min")}
{sub("A", "Lisez : donner son avis.", "3 min")}
<table style="margin:0">{si}</table>
<div class="bank">bien · super · beau · drôle · intéressant · long · fatigant · ennuyeux</div>
{sub("B", "Lisez : trois moments.", "3 min")}
<table style="margin:0">{tm}</table>
<div class="box"><h4>LA RÈGLE</h4><b>c'était</b> + adjectif au masculin. &nbsp; très · assez · un peu · trop.<br>Pronom <b>avant</b> le verbe : je <b>les</b> adore · j'<b>y</b> vais.</div>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "1 min")}
<p style="line-height:2.2">Hier, {A("j'ai travaillé, c'était long", "min-width:80mm")} .</p>""",
    18, """<ol><li>A : dites une sortie ; l'élève donne un avis avec <i>c'était</i>.</li>
<li>B : faites une ligne du temps avec la main : hier, aujourd'hui, demain.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>C'est été super.</td><td><b>C'était super.</b></td></tr>
<tr><td>J'adore les.</td><td><b>Je les adore.</b></td></tr>
<tr><td>Hier, j'ai allé au parc.</td><td><b>Hier, je suis allé(e) au parc.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["26.2", "26.3"])}
{sub("A", "Écoutez et répétez. Les sorties.", "2 min", "26.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S262)}</div>
{sub("B", "Écoutez et répétez. Les avis.", "3 min", "26.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S263)}</div>
<div class="box"><h4>LES SONS</h4><i>c'est</i> [sɛ] · <i>c'était</i> [setɛ]. &nbsp;·&nbsp; <i>spectacle</i> [spɛktakl]. &nbsp;·&nbsp; <i>randonnée</i> [rɑ̃dɔne].</div>""",
    36, """<ol><li>Erreurs : répétez la phrase correcte deux fois.</li>
<li>4A : piste 26.2. 4B : piste 26.3. Répétez avec l'intonation : content, puis fatigué.</li></ol>""")

    ends = ["C'était très drôle.", "C'était un peu fatigant.", "C'était délicieux."]
    conds = [("Une randonnée de cinq heures.", "b"), ("Un pique-nique avec du fromage.", "c"), ("Une bonne comédie.", "a")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {ends[i]}</td></tr>' for i, (l, k) in enumerate(conds))
    vb = [("Hier, j'ai", "visité", "une exposition. (visiter)"), ("Demain, je vais", "regarder", "le match. (regarder)"), ("Samedi dernier, je suis", "allé(e)", "à une fête. (aller)"), ("Ce match ? Je", "le", "regarde ce soir. (le / les)")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")} {c}</li>' for i, (a, x, c) in enumerate(vb)]
    od = [("pas / n' / Ce / intéressant / était", "Ce n'était pas intéressant."), ("adore / les / Je / voyages / . Je / fais / souvent / en", "J'adore les voyages.")]
    od[1] = ("vais / J' / demain / y", "J'y vais demain.")
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:120mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Reliez.", "2 min")}
<table style="margin:0">{mr}</table>
{sub("B", "Complétez.", "3 min")}
<ol style="line-height:1.8">{"".join(vl)}</ol>
{sub("C", "Mettez dans l'ordre.", "3 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : ensuite, l'élève invente une autre sortie et un avis.</li>
<li>B : demandez : <i>hier ou demain ?</i></li></ol>""")

    qs = [("Qu'est-ce que vous avez fait ?", "J'ai vu un spectacle."), ("Avec qui ?", "Avec des amis."), ("C'était comment ?", "C'était très beau."), ("Vous allez y retourner ?", "Oui, je vais y retourner.")]
    qt = "".join(f'<tr><td style="width:40%"><b>{a}</b></td><td>{A(x, "min-width:90mm")}</td></tr>' for a, x in qs)
    dv = [("Les films français", "Je les aime."), ("Le football", "Je ne l'aime pas."), ("La randonnée", "Je l'adore."), ("Les fêtes", "Je les aime un peu.")]
    dt = "".join(f'<tr><td style="width:55%">Vous aimez : {a.lower()} ?</td><td>{A(x, "min-width:60mm")}</td></tr>' for a, x in dv)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Une bonne sortie. Écrivez des notes, puis racontez.", "7 min")}
<table class="ck">{qt}</table>
{sub("B", "Vos goûts. Répondez avec le, la, l' ou les.", "5 min")}
<table class="ck">{dt}</table>
<div class="bank">J'ai adoré · C'était … · Je vais … · le · la · l' · les · y</div>""",
    24, """<ol><li>A : l'élève raconte sans lire. Puis vous racontez votre sortie et il pose les quatre questions.</li>
<li>B : acceptez toute réponse ; corrigez seulement la place du pronom.</li></ol>""")

    pc = [("Unité 24", "Je peux dire ce que je fais si …"), ("Unité 25", "Je peux comparer deux lieux."),
          ("Unité 26", "Je peux raconter une sortie."), ("Unité 26", "Je peux donner mon avis.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Le spectacle ?", "C'était", "très beau. (avant)"), ("Hier, nous avons", "fait", "un pique-nique. (faire)"), ("Demain, je vais", "travailler", ". (travailler)"), ("Mes voisins ? Je", "les", "trouve sympathiques.")]
    hl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Racontez votre dernier week-end : quatre phrases et un avis.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Et le week-end prochain ? Écrivez deux phrases.</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours (Révision 3) : l'élève raconte son week-end (devoir 2).</p>""")

    b.extra("Transcriptions", f"""
{sub("26.1", "C'était comment ? (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("26.2", "Les sorties")}
<p>{" · ".join(S262)}</p>
{sub("26.3", "Les phrases")}
<p>{" · ".join(S263)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 26 - C'était bien")
