# Speak! Passerelle (A2 francais): grammar reference pages, placed right after the grammar page.
# Each function adds one SB/TB page to a Book (model: engine/grammar_ref.py).

def present_passe_compose(b):
    """A2 unite 01: present and passe compose (review), irregular participles."""
    h = 'style="color:#0f4a5a;margin:2mm 0 .7mm"'
    t = 'style="table-layout:fixed;margin-top:0;font-size:8.8pt"'
    b.page(f"""{b.sec("+", "Référence : le présent et le passé composé", "")}
<div class="box" style="margin-top:0"><h4>POURQUOI ?</h4>Le <b>présent</b> parle de maintenant et des habitudes : <i>Je travaille beaucoup.</i> Le <b>passé composé</b> raconte une action finie : <i>J'ai travaillé en août.</i> Pour donner des nouvelles, on utilise les deux.</div>
<h4 {h}>1. LA FORME : avoir ou être au présent + participe passé</h4>
<table {t}><tr><th style="width:26mm"></th><th>avec <i>avoir</i> (presque tous les verbes)</th><th>avec <i>être</i> (aller, venir, partir…)</th></tr>
<tr><td><b>je / tu</b></td><td>j'<b>ai</b> vu · tu <b>as</b> vu</td><td>je <b>suis</b> allé(e) · tu <b>es</b> allé(e)</td></tr>
<tr><td><b>il / elle / on</b></td><td>il <b>a</b> vu</td><td>il <b>est</b> allé · elle <b>est</b> allé<b>e</b></td></tr>
<tr><td><b>nous / vous</b></td><td>nous <b>avons</b> vu · vous <b>avez</b> vu</td><td>nous <b>sommes</b> allé(e)s · vous <b>êtes</b> allé(e)(s)</td></tr>
<tr><td><b>ils / elles</b></td><td>ils <b>ont</b> vu</td><td>ils <b>sont</b> allés · elles <b>sont</b> allé<b>es</b></td></tr>
<tr><td><b>négation</b></td><td>Je <b>n'</b>ai <b>pas</b> vu.</td><td>Je <b>ne</b> suis <b>pas</b> allé(e).</td></tr></table>
<h4 {h}>2. LE PARTICIPE PASSÉ</h4>
<table {t}><tr><th>-er → -é</th><th>-ir → -i</th><th>irréguliers : à apprendre par cœur</th></tr>
<tr><td>travailler → travaill<b>é</b><br>passer → pass<b>é</b></td><td>finir → fin<b>i</b><br>dormir → dorm<b>i</b></td><td>avoir → <b>eu</b> · être → <b>été</b> · prendre → <b>pris</b> · voir → <b>vu</b><br>boire → <b>bu</b> · mettre → <b>mis</b> · dire → <b>dit</b> · faire → <b>fait</b></td></tr></table>
<h4 {h}>3. PRÉSENT OU PASSÉ COMPOSÉ ?</h4>
<table {t}><tr><th>présent : maintenant, d'habitude</th><th>passé composé : c'est fini</th></tr>
<tr><td>maintenant · aujourd'hui · le lundi · cette année</td><td>hier · en juin · en août · la semaine dernière</td></tr>
<tr><td><i>Je bois un café tous les matins.</i></td><td><i>J'ai bu un café avec Hugo hier.</i></td></tr></table>
<div class="box sand" style="margin-top:2mm"><h4>NE DITES PAS</h4><s>J'ai allé à Marseille.</s> → Je <b>suis</b> allé(e). · <s>J'ai prendu le train.</s> → J'ai <b>pris</b>. · <s>Je n'ai vu pas Hugo.</s> → Je n'ai <b>pas</b> vu. · <s>J'ai une bonne été.</s> → J'ai <b>passé un bon été</b>.</div>""",
    21, """<p>Page à consulter quand l'élève hésite. Ne la lisez pas en entier : montrez la ligne nécessaire. <i>J'ai été en Bretagne</i> = <i>je suis allé en Bretagne</i> (à l'oral). <i>eu</i> se prononce [y], comme <i>u</i>.</p>""")


_LIGNE = """<svg viewBox="0 0 520 74" width="100%" height="19mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<line x1="20" y1="40" x2="500" y2="40" stroke="#77acb5" stroke-width="2"/><polygon points="500,40 490,35 490,45" fill="#77acb5"/>
<line x1="440" y1="24" x2="440" y2="56" stroke="#176074" stroke-width="2"/><text x="404" y="70" font-size="11" fill="#176074" font-weight="700">maintenant</text>
<circle cx="90" cy="40" r="6" fill="#176074"/><text x="40" y="70" font-size="11" fill="#7d858a">septembre 2025</text>
<rect x="90" y="37" width="350" height="6" fill="#176074" opacity=".45"/><text x="190" y="18" font-size="11" fill="#176074" font-weight="700">depuis … / ça fait … que (ça continue)</text>
<path d="M90 33 Q265 6 436 33" fill="none" stroke="#cbbca0" stroke-width="2.5" stroke-dasharray="5 4"/>
<text x="215" y="62" font-size="11" fill="#9a7b4f" font-weight="700">il y a un an</text></svg>"""


def expressions_de_temps(b):
    """A2 unite 02: depuis, il y a, pendant, ca fait ... que."""
    h = 'style="color:#0f4a5a;margin:2mm 0 .7mm"'
    t = 'style="table-layout:fixed;margin-top:0;font-size:8.8pt"'
    b.page(f"""{b.sec("+", "Référence : depuis, il y a, pendant, ça fait … que", "")}
<div class="box" style="margin-top:0"><h4>POURQUOI ?</h4>Pour dire <b>quand</b> une chose a commencé et <b>combien de temps</b> elle dure.{_LIGNE}</div>
<h4 {h}>1. LES QUATRE EXPRESSIONS</h4>
<table {t}><tr><th style="width:30mm">expression</th><th>sens</th><th style="width:30mm">temps du verbe</th><th>exemple</th></tr>
<tr><td><b>depuis</b> + durée ou date</td><td>ça a commencé avant et ça continue</td><td><b>présent</b></td><td>Je travaille pour le musée <b>depuis</b> deux semaines.</td></tr>
<tr><td><b>ça fait</b> + durée + <b>que</b></td><td>le même sens, très fréquent à l'oral</td><td><b>présent</b></td><td><b>Ça fait</b> dix ans <b>que</b> Julien travaille à la SNCF.</td></tr>
<tr><td><b>il y a</b> + durée</td><td>un moment dans le passé</td><td><b>passé composé</b></td><td>Sophie est rentrée <b>il y a</b> trois semaines.</td></tr>
<tr><td><b>pendant</b> + durée</td><td>une durée, avec un début et une fin</td><td>passé composé (ou présent : habitude)</td><td>Elle a été au Canada <b>pendant</b> six mois.</td></tr></table>
<h4 {h}>2. LES QUESTIONS</h4>
<table {t}><tr><th>question</th><th>réponse</th></tr>
<tr><td><b>Depuis quand</b> tu habites ici ?</td><td>Depuis septembre. / Depuis 2025.</td></tr>
<tr><td><b>Depuis combien de temps</b> tu habites ici ?</td><td>Depuis un an. / Ça fait un an.</td></tr>
<tr><td><b>Pendant combien de temps</b> tu as étudié ?</td><td>Pendant quatre ans.</td></tr>
<tr><td><b>Quand</b> est-ce que tu es arrivé(e) ?</td><td>Il y a un an.</td></tr></table>
<h4 {h}>3. ATTENTION</h4>
<p class="small" style="margin:.5mm 0"><i>il y a un café ici</i> (= il existe) et <i>il y a un an</i> (= un moment passé) : le contexte fait la différence.</p>
<div class="box sand" style="margin-top:2mm"><h4>NE DITES PAS</h4><s>J'ai habité ici depuis un an.</s> → J'<b>habite</b> ici depuis un an. · <s>Il fait un an que…</s> → <b>Ça fait</b> un an que… · <s>Je suis arrivé depuis un an.</s> → Je suis arrivé <b>il y a</b> un an. · <s>Ça fait un an j'habite ici.</s> → Ça fait un an <b>que</b> j'habite ici.</div>""",
    18, """<p>L'erreur brésilienne la plus fréquente : le passé avec <i>depuis</i>. Montrez la ligne : si la barre arrive à « maintenant », le verbe est au <b>présent</b>.</p>""")


def pronoms_toniques_qui(b):
    """A2 unite 03: stressed pronouns and the relative pronoun qui."""
    h = 'style="color:#0f4a5a;margin:2mm 0 .7mm"'
    t = 'style="table-layout:fixed;margin-top:0;font-size:8.8pt"'
    b.page(f"""{b.sec("+", "Référence : les pronoms toniques et qui", "")}
<div class="box" style="margin-top:0"><h4>POURQUOI ?</h4>Les <b>pronoms toniques</b> montrent une personne avec force. <b>qui</b> relie deux phrases et évite de répéter le nom.</div>
<h4 {h}>1. LES FORMES</h4>
<table {t}><tr><th style="width:26mm">sujet</th><td>je</td><td>tu</td><td>il</td><td>elle</td><td>nous</td><td>vous</td><td>ils</td><td>elles</td></tr>
<tr><th>tonique</th><td><b>moi</b></td><td><b>toi</b></td><td><b>lui</b></td><td><b>elle</b></td><td><b>nous</b></td><td><b>vous</b></td><td><b>eux</b></td><td><b>elles</b></td></tr></table>
<h4 {h}>2. QUAND LES UTILISER ?</h4>
<table {t}><tr><th style="width:55mm">usage</th><th>exemple</th></tr>
<tr><td>pour se présenter, insister</td><td><b>Moi</b>, c'est Karim. · <b>Lui</b>, il est photographe.</td></tr>
<tr><td>après <i>c'est</i></td><td>C'est <b>toi</b> ? – Oui, c'est <b>moi</b>.</td></tr>
<tr><td>après <i>avec, chez, pour, près de, à côté de</i></td><td>avec <b>elle</b> · chez <b>eux</b> · pour <b>vous</b> · près de <b>moi</b></td></tr>
<tr><td>réponse courte</td><td>Et <b>toi</b> ? · <b>Moi aussi.</b> (phrase positive) · <b>Moi non plus.</b> (phrase négative)</td></tr></table>
<h4 {h}>3. QUI : le sujet de la deuxième phrase</h4>
<div class="msg" style="max-width:none;padding:2mm 4mm;font-size:9pt;line-height:1.6">J'ai un ami. <b>Cet ami</b> fait des photos. → J'ai un ami <b>qui</b> fait des photos.<br>C'est une fête. <b>La fête</b> commence à 19 h. → C'est une fête <b>qui</b> commence à 19 h.</div>
<p class="small" style="margin:1mm 0"><i>qui</i> = une personne ou une chose. Le verbe vient juste après. <i>qui</i> ne perd jamais son <i>i</i>. · <i>C'est moi <b>qui</b> fais le gâteau.</i> (le verbe s'accorde avec <i>moi</i>)</p>
<div class="box sand" style="margin-top:2mm"><h4>NE DITES PAS</h4><s>avec je</s> → avec <b>moi</b> · <s>Je aussi.</s> → <b>Moi</b> aussi. · <s>la femme qui elle danse</s> → la femme <b>qui danse</b> · <s>un ami qu'habite ici</s> → un ami <b>qui habite</b> ici.</div>""",
    18, """<p>En portugais : <i>comigo</i> = <b>avec moi</b>, <i>eu também</i> = <b>moi aussi</b>, <i>eu também não</i> = <b>moi non plus</b>. Montrez les personnes du doigt pour pratiquer <i>lui, elle, eux</i>.</p>""")


def cest_il_est(b):
    """A2 unite 04: c'est / il est; adjective agreement; describing people."""
    h = 'style="color:#0f4a5a;margin:2mm 0 .7mm"'
    t = 'style="table-layout:fixed;margin-top:0;font-size:8.8pt"'
    b.page(f"""{b.sec("+", "Référence : c'est / il est et les adjectifs", "")}
<div class="box" style="margin-top:0"><h4>POURQUOI ?</h4>Pour <b>décrire</b> une personne : son physique et son caractère.</div>
<h4 {h}>1. C'EST OU IL EST ?</h4>
<table {t}><tr><th style="width:30mm">forme</th><th style="width:55mm">devant</th><th>exemple</th></tr>
<tr><td><b>c'est</b> / ce sont</td><td><i>un, une, des, mon, le</i> + nom ; un prénom</td><td><b>C'est</b> un bon photographe. · <b>C'est</b> Karim.</td></tr>
<tr><td><b>il est</b> / elle est</td><td>un adjectif seul ; une profession sans article</td><td><b>Il est</b> timide. · <b>Elle est</b> directrice.</td></tr></table>
<h4 {h}>2. LE FÉMININ DES ADJECTIFS</h4>
<table {t}><tr><th style="width:45mm">règle</th><th>masculin → féminin</th></tr>
<tr><td>+ e</td><td>grand → grand<b>e</b> · petit → petit<b>e</b> · brun → brun<b>e</b> · blond → blond<b>e</b></td></tr>
<tr><td>déjà un e : pas de changement</td><td>timide · calme · drôle · mince · sympa (invariable au féminin)</td></tr>
<tr><td>-il → -ille · -el → -elle</td><td>gentil → genti<b>lle</b> · exceptionnel → exceptionn<b>elle</b></td></tr>
<tr><td>-eux → -euse · -if → -ive</td><td>sérieux → séri<b>euse</b> · sportif → sporti<b>ve</b></td></tr>
<tr><td>formes spéciales</td><td>beau → <b>belle</b> · vieux → <b>vieille</b> · roux → <b>rousse</b> · doux → <b>douce</b></td></tr></table>
<h4 {h}>3. LE PHYSIQUE</h4>
<table {t}><tr><th style="width:45mm">structure</th><th>exemple</th></tr>
<tr><td><b>être</b> + adjectif</td><td>Il est grand et brun. · Elle est mince.</td></tr>
<tr><td><b>avoir les</b> cheveux / yeux</td><td>Il a <b>les</b> cheveux courts. · Elle a <b>les</b> yeux bleus.</td></tr>
<tr><td><b>porter</b> / avoir + objet</td><td>Il porte des lunettes. · Il a une barbe.</td></tr></table>
<p class="small" style="margin:1mm 0">Pour nuancer : <b>très</b> gentil · <b>assez</b> grand · <b>un peu</b> timide. Avant le nom : <i>grand, petit, jeune, vieux, beau, bon</i>.</p>
<div class="box sand" style="margin-top:2mm"><h4>NE DITES PAS</h4><s>Il est un photographe</s> → <b>C'est un</b> photographe. · <s>Il a le cheveu court</s> → <b>les cheveux courts</b>. · <s>Elle est avec les yeux bleus</s> → Elle <b>a les yeux bleus</b>.</div>""",
    18, """<p>Question clé : « Il y a <i>un / une</i> après le verbe ? » → <b>c'est</b>. Sinon → <b>il est / elle est</b>.</p>""")
