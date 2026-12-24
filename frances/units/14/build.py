# Speak! Essentiel A1 - Unité 14 "Ma famille" (tout en français, pour vrais débutants) - built with the shared engine + French layer
# Plan (Édito A1 unité 6, Alter Ego 1 dossier 4): famille, description; mon/ma/mes, ton/ta/tes, son/sa/ses; c'est un(e) / il, elle est.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_fr import *
setup(band="A1 · UNITÉ 14", audio_json=os.path.join(HERE, "audio_fr-a1-unite-14.json"), img_dir=os.path.join(HERE, "img"), lang="fr-FR")

# Warm-up rule (2026-11-23): bank alphabetical (bank_key), photos shuffled (bank order 5,2,6,0,3,7,1,4).
PHOTOS = [('A', 'le grand-père', 'grand-père'), ('B', 'la famille', 'famille'), ('C', 'les grands-parents', 'grands-parents'), ('D', 'le bébé', 'bébé'),
          ('E', 'les frères', 'frères'), ('F', 'les sœurs', 'sœurs'), ('G', 'le couple', 'couple'), ('H', 'la grand-mère', 'grand-mère')]

SCRIPT = [('Narratrice', 'Dialogue un. Chez Madame Lefèvre.'), ('Madame Lefèvre', "C'est votre famille, Camila ?"), ('Camila', "Oui ! C'est ma mère, Ana. Elle est professeure."), ('Madame Lefèvre', "Et là, c'est votre père ?"), ('Camila', "Oui, c'est mon père, Paulo. Il est très sympa. Et voici mes grands-parents."), ('Narratrice', 'Dialogue deux. Au bureau.'), ('Camila', "Thomas, c'est qui ? C'est ton frère ?"), ('Thomas', "Oui, c'est mon frère, Julien. Il travaille à la S N C F."), ('Camila', 'Il habite à Lyon ?'), ('Thomas', 'Non, il habite à Paris avec sa femme.'), ('Narratrice', "Dialogue trois. Dans l'immeuble."), ('Camila', 'Hugo, tu as des frères et sœurs ?'), ('Hugo', "J'ai une sœur, Léa. C'est une étudiante. Elle est grande et blonde."), ('Camila', "Moi, j'ai un frère, Rafael. Il est grand et brun."), ('Hugo', 'Et tes parents, ils habitent à Recife ?'), ('Camila', 'Oui, avec mon frère.')]
S142 = ['le bébé', 'le couple', 'la famille', 'les frères', 'la grand-mère', 'le grand-père', 'les grands-parents', 'les sœurs']
S143 = ["C'est ma mère. C'est mon père.", 'Ce sont mes parents.', 'son frère … sa sœur … ses parents', "C'est une étudiante. Elle est grande.", 'Il est grand et brun.', 'Tu as des frères et sœurs ?']


def tree():
    def box(x, y, name, role, me=False):
        return (f'<rect x="{x}" y="{y}" width="120" height="38" rx="6" fill="{"#176074" if me else "#fff"}" stroke="#176074" stroke-width="1.2"/>'
                f'<text x="{x+60}" y="{y+17}" text-anchor="middle" font-size="13" font-weight="700" fill="{"#fff" if me else "#176074"}">{name}</text>'
                f'<text x="{x+60}" y="{y+31}" text-anchor="middle" font-size="10" fill="{"#fff" if me else "#555"}">{role}</text>')
    s = '<svg viewBox="0 0 600 190" style="width:150mm;height:47.5mm;display:block;margin:1mm auto;font-family:Inter">'
    s += '<path d="M230 25H370M300 25V55H170V76M230 95H370M300 95V128M170 128H430M170 128V146M430 128V146" fill="none" stroke="#cbbca0" stroke-width="2.5"/>'
    s += box(110, 6, "Rosa", "la grand-mère") + box(370, 6, "Antônio", "le grand-père")
    s += box(110, 76, "Ana", "la mère · la femme") + box(370, 76, "Paulo", "le père · le mari")
    s += box(110, 146, "Camila", "la fille · la sœur", True) + box(370, 146, "Rafael", "le fils · le frère")
    return s + '</svg>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    cover = cover_html(T, "NIVEAU A1 · UNITÉ 14", "Ma famille", "La famille et la description",
                       [("VOUS POUVEZ", "présenter votre famille et décrire une personne"),
                        ("LANGUE", "mon, ma, mes · ton, ta, tes · son, sa, ses · c'est une … · elle est …"),
                        ("PRONONCIATION", "frère, mère, père · sœur · mon_ami, mes_amis")])
    me = "".join(f'<td style="width:33%" class="small">{q}<br>{A(a, "min-width:40mm")}</td>' for q, a in
                 [("Ma mère s'appelle …", "un prénom"), ("Mon père s'appelle …", "un prénom"), ("J'ai … frère(s) / sœur(s).", "un, deux…")])
    b.page(f"""{sec(1, "Échauffement : la famille", "8 min")}
{sub("A", "Écoutez et répétez. Écrivez.", "5 min", "14.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(sorted((p[1] for p in PHOTOS), key=bank_key))}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Et vous ? Écrivez.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    30, """<ol><li>A : piste 14.2. Montrez chaque photo ; l'élève répète et écrit. Révision de l'unité 13 : <i>Qu'est-ce que vous faites souvent le dimanche ?</i></li>
<li>B : respectez la vie privée : l'élève peut inventer une famille.</li></ol>""", cover=cover)

    b.extra("Déroulement de la leçon · 55 min", """
<table><tr><th>Étape</th><th>Durée</th><th>Objectif</th><th>Page</th></tr>
<tr><td>1 Échauffement</td><td>8 min</td><td>8 mots de la famille avec photos</td><td>1</td></tr>
<tr><td>2 Écoute</td><td>10 min</td><td>La famille de Camila, de Thomas et de Hugo</td><td>2</td></tr>
<tr><td>3 Grammaire</td><td>10 min</td><td>Les possessifs · <i>c'est</i> ou <i>il / elle est</i> ?</td><td>3–4</td></tr>
<tr><td>4 Labo de prononciation</td><td>5 min</td><td>La famille · phrases utiles</td><td>4</td></tr>
<tr><td>5 Pratique</td><td>8 min</td><td>L'arbre, les possessifs, les descriptions</td><td>5</td></tr>
<tr><td>6 Parler</td><td>12 min</td><td>La famille de Camila · votre famille</td><td>6</td></tr>
<tr><td>7 Bilan</td><td>2 min</td><td>Auto-évaluation et devoirs</td><td>7</td></tr></table>
<div class="box"><h4>COMMENT UTILISER CE GUIDE</h4>Chaque page correspond à la page du livre de l'élève avec le même numéro. Vos notes sont dans l'<b>encadré jaune</b>.
<span class="red">Les réponses en rouge</span> ne sont pas dans le livre de l'élève. Les étiquettes <span class="time">5 min</span> indiquent la durée de chaque activité. Les transcriptions sont à la dernière page.</div>
<div class="box"><h4>TOUJOURS LENTEMENT</h4>Une seule mission : présenter sa famille. Trois nouveautés : les mots de la famille ; <i>mon / ma / mes</i> (puis <i>ton, son</i>) ; <i>c'est un(e) …</i> × <i>il / elle est …</i>. <i>votre</i> (à Camila, avec <i>vous</i>) reste réceptif.</div>
<div class="box sand"><h4>L'HISTOIRE</h4>Chez Madame Lefèvre, Camila montre une photo : sa mère Ana (professeure), son père Paulo, ses grands-parents. Au bureau, Thomas présente son frère Julien, qui travaille à la SNCF et habite à Paris avec sa femme. Hugo a une sœur, Léa, étudiante ; Camila a un frère, Rafael.</div>
<div class="box"><h4>LE PROBLÈME POUR LES BRÉSILIENS</h4><i>son mère</i> ✗ → <b>sa mère</b> : le possessif s'accorde avec <b>la chose possédée</b> (comme « seu / sua »), pas avec la personne : <i>sa mère</i> = la mère de lui ou d'elle. &nbsp;·&nbsp; <i>le mon frère</i> ✗ → <b>mon frère</b> (jamais d'article, à la différence de « o meu »). &nbsp;·&nbsp; <i>Elle est une étudiante</i> ✗ → <b>C'est une étudiante</b>. &nbsp;·&nbsp; <i>les parents</i> = les pais ; <i>les pères</i> = seulement les hommes.</div>
<div class="box"><h4>AUDIO</h4>Piste 14.1 Trois dialogues (lent et naturel) · Piste 14.2 La famille · Piste 14.3 Les phrases</div>""")

    q = [("La mère de Camila s'appelle", "Ana"), ("Elle est", "professeure"), ("Le père de Camila est très", "sympa")]
    pt = "".join(f'<tr><td>{a} …</td><td>{A(x, "min-width:45mm")}</td></tr>' for a, x in q)
    gp = [("C'est mon", "frère", ", Julien."), ("Il habite à Paris avec sa", "femme", "."), ("J'ai une", "sœur", ", Léa."),
          ("C'est une", "étudiante", "."), ("Elle est grande et", "blonde", "."), ("Rafael est grand et", "brun", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Écoute : des photos de famille", "10 min")}
<p>Camila, Thomas et Hugo parlent de leur famille.</p>
{audiocard(["14.1 · SLOW", "14.1 · NATURAL"])}
{sub("A", "Écoutez le dialogue 1. Complétez.", "3 min", "14.1 · SLOW")}
<table class="ck" style="width:85%">{pt}</table>
{sub("B", "Écoutez les dialogues 2 et 3. Complétez.", "5 min", "14.1 · NATURAL")}
<div class="bank">blonde · brun · étudiante · femme · frère · sœur</div>
{twocol(gl, 4)}
{sub("C", "Lisez les dialogues avec l'enseignant.", "2 min")}""",
    30, """<ol><li>A : version <b>lente</b>, dialogue 1 deux fois. Madame Lefèvre dit <i>votre</i> (vous).</li>
<li>B : version <b>naturelle</b>, dialogues 2 et 3. <i>la femme</i> = ici « a esposa ».</li>
<li>C : les dialogues sont à la dernière page. L'élève est Camila, puis on change.</li></ol>""")

    po = [("moi", "mon", "ma", "mes"), ("toi", "ton", "ta", "tes"), ("lui / elle", "son", "sa", "ses")]
    tf = "".join(f"<tr><td>{p}</td><td><b>{a}</b> père</td><td><b>{c}</b> mère</td><td><b>{d}</b> parents</td></tr>" for p, a, c, d in po)
    ck = [("", ["mon", "ma"], "ma", "sœur"), ("", ["son", "sa"], "son", "frère"), ("", ["C'est", "Elle est"], "C'est", "une étudiante."), ("", ["C'est", "Elle est"], "Elle est", "blonde.")]
    ct = "".join(f'<td style="width:25%">{s} {ch(o, a)} {e}</td>' for s, o, a, e in ck)
    b.page(f"""{sec(3, "Grammaire : mon, ton, son · c'est ou il est ?", "10 min")}
{sub("A", "Lisez.", "4 min")}
<table style="margin:0"><tr><th></th><th>masculin</th><th>féminin</th><th>pluriel</th></tr>{tf}</table>
<div class="two" style="margin-top:2mm"><div><table style="margin:0"><tr><th>C'est + un / une / mon …</th></tr><tr><td>C'est <b>une</b> étudiante.</td></tr><tr><td>C'est <b>mon</b> frère.</td></tr><tr><td>Ce sont <b>mes</b> parents.</td></tr></table></div>
<div><table style="margin:0"><tr><th>Il / Elle est + adjectif ou profession</th></tr><tr><td>Il est <b>grand</b> et <b>brun</b>.</td></tr><tr><td>Elle est <b>grande</b> et <b>blonde</b>.</td></tr><tr><td>Elle est <b>professeure</b>.</td></tr></table></div></div>
<div class="box"><h4>LA RÈGLE</h4><b>son / sa / ses</b> = de lui <b>ou</b> d'elle : <i>son frère</i> (le frère de Thomas ou de Camila). Pas d'article : <b>mon</b> père. Féminin avec une voyelle : <b>mon</b> amie.</div>
{sub("B", "Choisissez.", "3 min")}
<table class="ck"><tr>{ct}</tr></table>
{sub("C", "Et vous ? Décrivez une personne de votre famille.", "3 min")}
<p style="line-height:2.2">C'est {A("ma sœur, mon père…", "min-width:55mm")} . Il / Elle est {A("grand(e), sympa…", "min-width:55mm")} .</p>""",
    30, """<ol><li>A : lisez avec l'élève. Montrez des objets : <i>mon livre, ma photo, mes clés</i>.</li>
<li>B : l'élève lit la phrase complète à voix haute.</li>
<li>C : aidez avec <i>grand / petit, brun / blond, sympa</i>.</li></ol>""")

    b.page(f"""{sub("D", "Erreurs fréquentes", "2 min")}
<div class="box sand"><h4>ATTENTION : ERREURS FRÉQUENTES</h4>
<table style="margin:0"><tr><th>Ne dites pas</th><th>Dites</th></tr>
<tr><td>son mère</td><td><b>sa mère</b></td></tr>
<tr><td>le mon frère</td><td><b>mon frère</b></td></tr>
<tr><td>Elle est une étudiante.</td><td><b>C'est une étudiante.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Labo de prononciation", "5 min")}
{audiocard(["14.2", "14.3"])}
{sub("A", "Écoutez et répétez. La famille.", "2 min", "14.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S142)}</div>
{sub("B", "Écoutez et répétez. Les phrases.", "3 min", "14.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S143)}</div>
<div class="box"><h4>LES SONS</h4><i>père, mère, frère</i> [ɛʁ] · <i>sœur</i> [sœʁ]. &nbsp;·&nbsp; <i>fils</i> [fis] : on prononce le <i>s</i>. &nbsp;·&nbsp; <i>fille</i> [fij] · <i>femme</i> [fam].</div>""",
    36, """<ol><li>Erreurs : la première est la plus importante. Répétez : <i><b>sa</b> mère, <b>son</b> père</i>.</li>
<li>4A : piste 14.2. 4B : piste 14.3.</li></ol>""")

    ar = [("Ana est la", "mère", "de Camila."), ("Paulo est son", "père", "."), ("Rafael est son", "frère", "."), ("Rosa est sa", "grand-mère", "."),
          ("Ana est la", "femme", "de Paulo."), ("Camila est la", "fille", "d'Ana.")]
    al = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(ar)]
    po2 = [("mon", "père (moi)"), ("ma", "mère (moi)"), ("tes", "parents (toi)"), ("sa", "sœur (lui)"), ("son", "frère (elle)"), ("ses", "grands-parents (elle)")]
    pl = [f'<li value="{i+1}">{A(a, "min-width:14mm")} {w}</li>' for i, (a, w) in enumerate(po2)]
    ce = [("une professeure.", "C'est"), ("sympa.", "Il est"), ("mon frère.", "C'est"), ("grande.", "Elle est")]
    cl = [f'<li value="{i+1}">{A(a, "min-width:24mm")} {w}</li>' for i, (w, a) in enumerate(ce)]
    b.page(f"""{sec(5, "Pratique", "8 min")}
{sub("A", "Regardez l'arbre de Camila. Complétez.", "3 min")}
{tree()}
{twocol(al, 3)}
{sub("B", "Complétez : mon, ma, tes, sa, son, ses.", "3 min")}
{twocol(pl, 3)}
{sub("C", "C'est, Il est ou Elle est ?", "2 min")}
{twocol(cl, 2)}""",
    24, """<ol><li>A : l'arbre montre la famille de Camila. <i>la femme / le mari</i> = a esposa / o marido.</li>
<li>B : la personne entre parenthèses choisit <i>mon, ton</i> ou <i>son</i> ; le nom choisit le masculin, le féminin ou le pluriel.</li></ol>""")

    mine = ["Sa mère / Son père", "Son frère / Sa sœur", "Ses grands-parents"]
    mt = "".join(f'<tr><td style="width:34%"><b>{d}</b></td><td><div class="wline"></div></td></tr>' for d in mine)
    b.page(f"""{sec(6, "Parler", "12 min")}
{sub("A", "Présentez la famille de Camila.", "4 min")}
{tree()}
{sub("B", "Écrivez les prénoms de votre famille. Puis présentez-la à l'enseignant.", "8 min")}
<table class="ck"><tr><th>Qui ?</th><th>Prénom, profession, description</th></tr><tr><td><b>Ma mère / Mon père</b></td><td><div class="wline"></div></td></tr><tr><td><b>Mon frère / Ma sœur</b></td><td><div class="wline"></div></td></tr><tr><td><b>Une autre personne</b></td><td><div class="wline"></div></td></tr></table>
<div class="msg"><b>A :</b> Vous avez des frères et sœurs ?<br><b>B :</b> Oui, j'ai une sœur. C'est une étudiante.<br><b>A :</b> Elle est comment ?<br><b>B :</b> Elle est petite et brune. Elle est très sympa.</div>""",
    28, """<ol><li>A : l'élève utilise <i>sa mère, son père</i>.</li>
<li>B : posez : <i>Comment s'appelle votre mère ? Elle habite où ? Elle est comment ?</i> Puis l'élève pose les mêmes questions.</li></ol>""")

    pc = [("Unité 12", "Je peux dire l'heure et raconter ma journée."), ("Unité 13", "Je peux dire à quelle fréquence je fais une activité."),
          ("Unité 14", "Je peux présenter ma famille (mon, ma, mes)."), ("Unité 14", "Je peux décrire une personne.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hw = [("ma", "famille"), ("mon", "frère"), ("mes", "sœurs"), ("son", "père")]
    hl = [f'<li value="{i+1}">{A(a, "min-width:14mm")} {w} ({p})</li>' for i, ((a, w), p) in enumerate(zip(hw, ["moi", "moi", "moi", "elle"]))]
    b.page(f"""{sec(7, "Bilan et devoirs", "2 min")}
{sub("A", "Auto-évaluation", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En français …</th><th style="width:18mm">Facile !</th><th style="width:18mm">Parfois</th><th style="width:18mm">Pas encore</th></tr>{pcr}</table>
{sub("B", "Devoirs", "1 min")}
<p><b>1. Complétez avec un possessif.</b></p>
{twocol(hl, 3)}
<p style="margin-top:2mm"><b>2. Complétez : C'est ou Elle est ?</b><br>{A("C'est", "min-width:25mm")} ma sœur. {A("Elle est", "min-width:25mm")} grande.</p>
<p style="margin-top:2mm"><b>3. Présentez votre famille en quatre phrases.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Au prochain cours : l'élève présente sa famille (devoir 3), avec une photo s'il veut. Dans l'unité 15 : <i>Félicitations !</i></p>""")

    b.extra("Transcriptions", f"""
{sub("14.1", "Des photos de famille (lent et naturel)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n} :</b> {t.replace('S N C F', 'SNCF')}" for n, t in SCRIPT)}</p>
{sub("14.2", "La famille")}
<p>{" · ".join(S142)}</p>
{sub("14.3", "Les phrases")}
<p>{" · ".join(S143)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Essentiel 14 - Ma famille")
