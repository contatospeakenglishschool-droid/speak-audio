# Speak! Puente (Spanish A2+): Referencia gramatical pages, one function per topic, page(b) style
# (modelled on italiano/grammar_ref_it.py). Each function adds one SB/TB page to a Book.

def _h(t):
    return f'<h4 style="color:#0f4a5a;margin:1.8mm 0 .6mm">{t}</h4>'

def _tbl(head, rows, size="8.8pt", widths=None):
    w = widths or [None] * len(head)
    th = "".join(f'<th{" style=width:" + x if x else ""}>{h}</th>' for h, x in zip(head, w))
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table style="table-layout:fixed;margin-top:0;font-size:{size}"><tr>{th}</tr>{tr}</table>'

def _dont(items):
    return '<div class="box sand" style="margin-top:2mm"><h4>NO DIGAS</h4>' + " · ".join(f"<s>{a}</s> → {b}" for a, b in items) + "</div>"

def desde_costar(b):
    """A2 Puente 01: desde, desde hace, hace ... que; costar y sentirse."""
    t1 = [("<b>desde</b> + fecha / momento", "el punto de inicio", "<i>Vivo en México <b>desde</b> marzo.</i>"),
          ("<b>desde hace</b> + cantidad de tiempo", "la duración", "<i>Estudio español <b>desde hace</b> un año.</i>"),
          ("<b>hace</b> + tiempo + <b>que</b> + presente", "la duración (frase al revés)", "<i><b>Hace</b> tres años <b>que</b> hacemos el intercambio.</i>")]
    q = [("¿<b>Desde cuándo</b> estudias español?", "Desde enero. / Desde el año pasado."),
         ("¿<b>Cuánto tiempo hace que</b> estudias español?", "Hace un año. / Desde hace un año.")]
    cos = [("a mí", "<b>me</b> cuesta / cuestan", "<i><b>Me cuesta</b> hablar por teléfono.</i>"), ("a ti", "<b>te</b> cuesta / cuestan", "<i>¿<b>Te cuestan</b> los verbos?</i>"),
           ("a él, ella, usted", "<b>le</b> cuesta / cuestan", "<i>A Pedro <b>le cuestan</b> las expresiones.</i>")]
    se = [("yo", "<b>me siento</b>"), ("tú", "<b>te sientes</b>"), ("él, ella, usted", "<b>se siente</b>"), ("nosotros/as", "<b>nos sentimos</b>"), ("ustedes, ellos/as", "<b>se sienten</b>")]
    b.page(f"""{b.sec("+", "Referencia gramatical: desde, costar, sentirse", "")}
<div class="box" style="margin-top:0"><h4>¿PARA QUÉ SIRVE?</h4>Para hablar de algo que <b>empezó antes y continúa hoy</b>, y para decir qué es difícil y cómo te sientes. El verbo va en <b>presente</b>.</div>
{_h("1. DESDE, DESDE HACE, HACE … QUE")}
{_tbl(["forma", "indica", "ejemplo"], t1, "8.8pt", ["56mm", "36mm", None])}
{_h("2. LAS PREGUNTAS")}
{_tbl(["pregunta", "respuesta"], q, "8.8pt")}
{_h("3. COSTAR = ser difícil (como gustar)")}
{_tbl(["persona", "forma", "ejemplo"], cos, "8.8pt", ["36mm", "40mm", None])}
<p class="small" style="margin:.8mm 0"><b>cuesta</b> + singular o infinitivo (<i>me cuesta escribir</i>) · <b>cuestan</b> + plural (<i>me cuestan los verbos</i>).</p>
{_h("4. SENTIRSE (e → ie) + adjetivo")}
{_tbl(["persona", "sentirse"], se, "8.8pt", ["50mm", None])}
<p class="small" style="margin:.8mm 0"><i>Me siento <b>nervioso / nerviosa</b>, <b>seguro / segura</b>, <b>cómodo / cómoda</b>, <b>útil</b>.</i> Con <b>nosotros</b> no cambia la vocal: <i>sentimos</i>.</p>
{_dont([("Estudio español hace un año.", "Estudio español <b>desde hace</b> un año."), ("desde hace marzo", "<b>desde</b> marzo"),
        ("Me cuesta los verbos.", "Me <b>cuestan</b> los verbos."), ("Estoy estudiando desde hace un año atrás.", "Estudio <b>desde hace</b> un año.")])}""",
    16, """<p>Pregunta clave: ¿un <b>momento</b> (desde) o una <b>cantidad</b> de tiempo (desde hace)? El portugués <i>faz um ano que estudo</i> corresponde a <i>hace un año que estudio</i>, siempre en presente.</p>""")
