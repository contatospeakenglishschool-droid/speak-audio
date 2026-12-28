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
