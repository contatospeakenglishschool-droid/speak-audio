# Speak! Essentiel A1 - Unité 20 "Souvenirs de voyage" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 7): raconter un voyage, la météo; passé composé avec être et accord; il faisait beau.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 20", audio_json=os.path.join(HERE, "audio_fr-a1-unite-20.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'le soleil', 'soleil'), ('B', 'la neige', 'neige'), ('C', 'le train', 'train'), ('D', "l'aéroport", 'aéroport'),
          ('E', 'le nuage', 'nuage'), ('F', 'le vent', 'vent'), ('G', "l'avion", 'avion'), ('H', 'la pluie', 'pluie')]

SCRIPT = [('Narratrice', "Dialogue un. En septembre, au café de Nadia."), ('Nadia', "Camila ! Tu es allée à Recife ?"), ('Camila', "Oui ! Je suis partie le deux août."), ('Nadia', "Il faisait beau ?"), ('Camila', "Il faisait très chaud !"), ('Narratrice', "Dialogue deux. Dans l'immeuble."), ('Camila', "Hugo, tu es resté à Lyon ?"), ('Hugo', "Non, je suis allé au camping, à la montagne."), ('Camila', "Et il faisait beau ?"), ('Hugo', "Non ! Il faisait froid."), ('Narratrice', "Dialogue trois. Au bureau."), ('Thomas', "Nadia est arrivée ?"), ('Camila', "Oui, elle est arrivée hier soir, en train."), ('Thomas', "Et toi, tu es arrivée quand ?"), ('Camila', "Lundi. Et maintenant, il pleut à Lyon !")]
S202 = ["l'aéroport", "l'avion", 'la neige', 'le nuage', 'la pluie', 'le soleil', 'le train', 'le vent']
S203 = ['Il fait beau.', 'Il faisait chaud.', 'Il pleut.', 'Je suis allé à la montagne.', 'Elle est allée à Recife.', 'Tu es parti quand ?', 'Je suis arrivée lundi.', 'Vous êtes resté à Lyon ?']


def icon(kind, w=11):
    sun = '<circle cx="30" cy="30" r="13" fill="#d9a441"/><path d="M30 5v8M30 47v8M5 30h8M47 30h8M12 12l6 6M42 42l6 6M48 12l-6 6M18 42l-6 6" stroke="#d9a441" stroke-width="4"/>'
    cloud = '<path d="M17 36a10 10 0 0 1 2-20 14 14 0 0 1 26 4 8 8 0 0 1-1 16z" fill="#8fa3ab"/>'
    rain = cloud + '<path d="M22 42l-4 10M32 42l-4 10M42 42l-4 10" stroke="#176074" stroke-width="4"/>'
    return f'<svg width="{w}mm" height="{w}mm" viewBox="0 0 60 60">{dict(sun=sun, cloud=cloud, rain=rain)[kind]}</svg>'


def trip():
    days = [("2 août", "Camila part de Lyon.", "cloud", "en avion"), ("3 août", "Elle arrive à Recife.", "sun", "30 °C"), ("10 août", "Elle va à la plage.", "sun", "31 °C"), ("23 août", "Elle reste chez sa mère.", "rain", "26 °C"), ("8 sept.", "Elle arrive à Lyon.", "rain", "17 °C")]
    c = "".join(f'<td style="width:20%;text-align:center;border-top:2.5px solid #176074;padding:1.5mm 1mm" class="small"><b>{d}</b><br>{icon(k)}<br>{t}<br>{x}</td>' for d, t, k, x in days)
    return f'<table style="margin:0 0 2mm;background:#fff"><tr>{c}</tr></table>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 20", "Souvenirs de voyage", "Les voyages et la météo",
                       [("VOUS POUVEZ", "raconter un voyage et parler du temps"),
                        ("LANGUE", "je suis allé(e) · elle est partie · il fait beau · il faisait chaud"),
                        ("PRONONCIATION", "il fait × il faisait")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Aujourd'hui, il fait …", "beau, chaud, froid"), ("J'aime voyager en …", "train, avion"), ("Mon temps préféré : …", "le soleil")])
    b.page(f"""{sec(1, "Échauffement : la météo et le voyage", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "20.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 20.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 19 : <i>La mer ou la montagne ?</i></li>
<li>B : donnez <i>il fait beau / chaud / froid</i> comme formules.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de voyage et de météo</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>Le retour des vacances</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Le passé composé avec <i>être</i> · <i>il faisait</i></td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>La météo · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td><i>être</i> ou <i>avoir</i>, l'accord</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>Le voyage de Camila et le vôtre</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : raconter un voyage. Trois nouveautés : <i>être</i> + <i>allé, parti, arrivé, resté</i> ; l'accord avec <i>-e</i> ; <i>il fait / il faisait</i>.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>En septembre, tout le monde rentre. Camila est allée à Recife : il faisait très chaud. Hugo est allé au camping, à la montagne : il faisait froid. Nadia est arrivée hier soir, en train.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4>« eu fui » → <b>je suis allé(e)</b> (jamais <i>j'ai allé</i>). &nbsp;·&nbsp; L'accord : <i>elle est allé<b>e</b></i>. &nbsp;·&nbsp; « fazia sol / calor » → <b>il faisait beau / chaud</b>. &nbsp;·&nbsp; <i>Il faisait</i> : seulement pour la météo, pas d'imparfait en général.</div>
<div class="box"><h4>AUDIO</h4>Piste 20.1 Trois dialogues (lent et naturel) · Piste 20.2 La météo et le voyage · Piste 20.3 Les phrases</div>""")

    q = [("Camila est allée à …", "Recife"), ("Elle est partie le …", "2 août"), ("À Recife, il faisait très …", "chaud")]
    pt = "".join(f'<tr><td>{a}</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("Hugo est", "allé", " au camping."), ("Il faisait", "froid", "."), ("Nadia est", "arrivée", " hier soir."),
          ("Elle est arrivée en", "train", "."), ("Camila est arrivée", "lundi", "."), ("Maintenant, il", "pleut", " à Lyon.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : le retour", "10 min")}
<p>C'est septembre. Les vacances sont finies.</p>
{audiocard(["20.1 · SLOW", "20.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "20.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "20.1 · NATURAL")}
<div class="bank">allé · arrivée · froid · lundi · pleut · train</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois.</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3.</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    fp = [("je", "suis", "allé(e)"), ("tu", "es", "parti(e)"), ("il", "est", "arrivé"), ("elle", "est", "arrivée"), ("vous", "êtes", "resté(e)")]
    tf = "".join(f"<tr><td>{p}</td><td><b>{a}</b> {v}</td></tr>" for p, a, v in fp)
    tp = "".join(f"<tr><td>{a}</td><td><b>{v}</b></td></tr>" for a, v in [("aller", "allé"), ("partir", "parti"), ("arriver", "arrivé"), ("rester", "resté")])
    w = "".join(f'<td style="width:33%;text-align:center">{icon(k, 14)}<br><b>{a}</b><br><span class="small">{p}</span></td>' for k, a, p in
                [("sun", "Il fait beau.", "Il faisait beau."), ("cloud", "Il fait froid.", "Il faisait froid."), ("rain", "Il pleut.", "Il faisait mauvais.")])
    ck = [("Je", ["ai", "suis"], "suis", "allé à Paris."), ("Je", ["ai", "suis"], "ai", "visité Paris."), ("Elle est", ["parti", "partie"], "partie", "."), ("Hier, il", ["fait", "faisait"], "faisait", "beau.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : être au passé, la météo", "10 min")}
{sub("A", "Lisez.", "3 min")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>être + participe</th></tr>{tf}</table></div>
<div><table style="margin:0"><tr><th>infinitif</th><th>participe</th></tr>{tp}</table></div></div>
<div class="box"><h4>LA RÈGLE</h4>Avec <b>aller, partir, arriver, rester</b> : <b>être</b> au présent + participe. Pour une femme : <b>+ e</b> (elle est allé<b>e</b>).</div>
{sub("B", "Regardez : aujourd'hui et avant.", "2 min")}
<table style="margin:0 0 2mm;background:#fff"><tr>{w}</tr></table>
{sub("C", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("D", "Et vous ? Écrivez.", "2 min")}
<p style="line-height:2.2">Hier, je suis {A("allé(e) au travail, resté(e) chez moi…", "min-width:75mm")} .</p>""",
    18, """<ol><li>A : <i>allé</i> et <i>allée</i> se prononcent pareil : l'accord est à l'écrit.</li>
<li>C : la plupart des verbes gardent <i>avoir</i> (unité 15) : <i>j'ai visité</i>.</li></ol>""")

    b.page(f"""{sub("E", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>J'ai allé à la plage.</td><td><b>Je suis allé à la plage.</b></td></tr>
<tr><td>Elle est arrivé.</td><td><b>Elle est arrivée.</b></td></tr>
<tr><td>Il était beau. (la météo)</td><td><b>Il faisait beau.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["20.2", "20.3"])}
{sub("A", "Écoutez et répétez. La météo et le voyage.", "2 min", "20.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S202)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "20.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S203)}</div>
<div class="box"><h4>LES SONS</h4><i>il fait</i> [ilfɛ] · <i>il faisait</i> [ilfəzɛ]. &nbsp;·&nbsp; <i>allé = allée</i>, <i>parti = partie</i> : même son. &nbsp;·&nbsp; <i>il pleut</i> [ilplø].</div>""",
    36, """<ol><li>Erreurs : la première est la plus fréquente. Répétez : <i>je <b>suis</b> allé</i>.</li>
<li>4A : piste 20.2. 4B : piste 20.3. Dites <i>il fait</i> ou <i>il faisait</i> : l'élève dit « aujourd'hui » ou « avant ».</li></ol>""")

    ea = [("Je", "suis", "arrivé lundi."), ("J'", "ai", "mangé une pizza."), ("Tu", "es", "parti quand ?"), ("Elle", "a", "travaillé."), ("Vous", "êtes", "resté à Lyon ?")]
    el = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")} {c}</li>' for i, (a, x, c) in enumerate(ea)]
    ac = [("Hugo est allé", "–", "à la montagne."), ("Camila est allé", "e", "à Recife."), ("Nadia est arrivé", "e", "en train."), ("Thomas est resté", "–", "à Lyon.")]
    al = [f'<li value="{i+1}">{a}{A(x, "min-width:10mm")} {c}</li>' for i, (a, x, c) in enumerate(ac)]
    od = [("suis / à / Je / la plage / allé", "Je suis allé à la plage."), ("faisait / très / Il / chaud", "Il faisait très chaud.")]
    ol = [f'<li value="{i+1}"><i>{a}</i><br>{A(x, "min-width:100mm")}</li>' for i, (a, x) in enumerate(od)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Avoir ou être ? Complétez.", "3 min")}
<ol style="line-height:1.8">{"".join(el)}</ol>
{sub("B", "Écrivez « e » ou « – ».", "3 min")}
<ol style="line-height:1.8">{"".join(al)}</ol>
{sub("C", "Mettez dans l'ordre.", "2 min")}
<ol style="line-height:1.9">{"".join(ol)}</ol>""",
    22, """<ol><li>A : demandez <i>quel verbe ?</i> avant la réponse.</li>
<li>B : « – » = rien à ajouter.</li></ol>""")

    qs = [("Quand est-ce que Camila est partie ?", "Elle est partie le 2 août."), ("Elle est arrivée quand à Recife ?", "Elle est arrivée le 3 août."), ("Quel temps faisait-il le 10 août ?", "Il faisait beau et chaud."), ("Elle est arrivée à Lyon quand ?", "Elle est arrivée le 8 septembre.")]
    qt = "".join(f'<tr><td style="width:44%"><b>{a}</b></td><td>{A(x, "min-width:80mm")}</td></tr>' for a, x in qs)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Regardez le voyage de Camila. Répondez.", "6 min")}
{trip()}
<table class="ck">{qt}</table>
{sub("B", "Racontez votre dernier voyage à l'enseignant.", "6 min")}
<div class="msg"><b>A :</b> Vous êtes allé où ?<br><b>B :</b> Je suis allé à Salvador. Je suis parti en avion. Il faisait très beau !</div>
<div class="bank">Je suis allé(e) à … · Je suis parti(e) en … · Je suis resté(e) … jours · Il faisait …</div>""",
    24, """<ol><li>A : <i>Quel temps faisait-il ?</i> est à reconnaître seulement.</li>
<li>B : <i>avec une femme, dites « Vous êtes allée où ? » (même son).</i></li></ol>""")

    pc = [("Unité 17", "Je peux dire une règle."), ("Unité 19", "Je peux comparer deux lieux."),
          ("Unité 20", "Je peux raconter un voyage."), ("Unité 20", "Je peux parler du temps.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("Je", "suis", "allé au cinéma."), ("Elle est parti", "e", "samedi."), ("Vous", "êtes", "arrivé quand ?"), ("Hier, il", "faisait", "froid.")]
    hl = [f'<li value="{i+1}">{a}{"" if x == "e" else " "}{A(x, "min-width:20mm")} {w}</li>' for i, (a, x, w) in enumerate(hw)]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez.</b></p>
<ol style="line-height:1.9">{"".join(hl)}</ol>
<p style="margin-top:2mm"><b>2. Quel temps fait-il chez vous aujourd'hui ?</b></p>
<div class="wline"></div>
<p style="margin-top:2mm"><b>3. Écrivez une carte postale : où vous êtes allé(e), quand, comment, quel temps.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève lit sa carte postale (devoir 3).</p>""")

    b.extra("Transcriptions", f"""
{sub("20.1", "Le retour (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t}" for n, t in SCRIPT)}</p>
{sub("20.2", "La météo et le voyage")}
<p>{" · ".join(S202)}</p>
{sub("20.3", "Les phrases")}
<p>{" · ".join(S203)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 20 - Souvenirs de voyage")
