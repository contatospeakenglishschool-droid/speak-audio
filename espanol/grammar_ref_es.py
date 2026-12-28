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

def desde_presente(b):
    """A2 Puente 01: desde, desde hace, hace ... que; repaso del presente (singular y plural)."""
    t1 = [("<b>desde</b> + fecha / momento", "el punto de inicio", "<i>Vivo en México <b>desde</b> marzo.</i>"),
          ("<b>desde hace</b> + cantidad de tiempo", "la duración", "<i>Trabajo aquí <b>desde hace</b> un año.</i>"),
          ("<b>hace</b> + tiempo + <b>que</b> + presente", "la duración (frase al revés)", "<i><b>Hace</b> treinta años <b>que</b> vivo aquí.</i>")]
    q = [("¿<b>Desde cuándo</b> estás aquí?", "Desde marzo. / Desde el año pasado."),
         ("¿<b>Cuánto tiempo hace que</b> estás aquí?", "Hace un año. / Desde hace un año.")]
    reg = [("yo", "habl<b>o</b>", "com<b>o</b>", "viv<b>o</b>"), ("tú", "habl<b>as</b>", "com<b>es</b>", "viv<b>es</b>"), ("él, ella, usted", "habl<b>a</b>", "com<b>e</b>", "viv<b>e</b>"),
           ("nosotros/as", "habl<b>amos</b>", "com<b>emos</b>", "viv<b>imos</b>"), ("ustedes, ellos/as", "habl<b>an</b>", "com<b>en</b>", "viv<b>en</b>")]
    irr = [("yo", "soy", "estoy", "tengo", "voy", "hago"), ("tú", "eres", "estás", "tienes", "vas", "haces"), ("él, ella, usted", "es", "está", "tiene", "va", "hace"),
           ("nosotros/as", "somos", "estamos", "tenemos", "vamos", "hacemos"), ("ustedes, ellos/as", "son", "están", "tienen", "van", "hacen")]
    b.page(f"""{b.sec("+", "Referencia gramatical: desde cuándo y el presente", "")}
<div class="box" style="margin-top:0"><h4>¿PARA QUÉ SIRVE?</h4>Para hablar de algo que <b>empezó antes y continúa hoy</b>. El verbo va en <b>presente</b>.</div>
{_h("1. DESDE, DESDE HACE, HACE … QUE")}
{_tbl(["forma", "indica", "ejemplo"], t1, "8.8pt", ["56mm", "36mm", None])}
{_h("2. LAS PREGUNTAS")}
{_tbl(["pregunta", "respuesta"], q, "8.8pt")}
{_h("3. EL PRESENTE REGULAR (repaso)")}
{_tbl(["persona", "hablar", "comer", "vivir"], reg, "8.8pt", ["40mm", None, None, None])}
{_h("4. CINCO VERBOS IRREGULARES (repaso)")}
{_tbl(["persona", "ser", "estar", "tener", "ir", "hacer"], irr, "8.8pt", ["36mm", None, None, None, None, None])}
<p class="small" style="margin:.8mm 0">Reflexivos: <i><b>me</b> levanto, <b>te</b> levantas, <b>se</b> levanta, <b>nos</b> levantamos, <b>se</b> levantan.</i></p>
{_dont([("Vivo aquí hace un año.", "Vivo aquí <b>desde hace</b> un año."), ("desde hace marzo", "<b>desde</b> marzo"),
        ("Hace un año que estoy aquí desde.", "<b>Hace</b> un año <b>que</b> estoy aquí.")])}""",
    16, """<p>Pregunta clave: ¿un <b>momento</b> (desde) o una <b>cantidad</b> de tiempo (desde hace)? El portugués <i>faz um ano que moro</i> corresponde a <i>hace un año que vivo</i>, siempre en presente.</p>""")

def sentirse_estar(b):
    """A2 Puente 02: estar y sentirse + adjetivo; concordancia; ser / estar."""
    v = [("yo", "estoy", "me siento"), ("tú", "estás", "te sientes"), ("él, ella, usted", "está", "se siente"), ("nosotros/as", "estamos", "nos sentimos"), ("ustedes, ellos/as", "están", "se sienten")]
    ag = [("-o / -a", "content<b>o</b>", "content<b>a</b>", "content<b>os</b>, content<b>as</b>"), ("-e", "trist<b>e</b>", "trist<b>e</b>", "trist<b>es</b>"), ("-z", "feli<b>z</b>", "feli<b>z</b>", "feli<b>ces</b>")]
    se = [("<b>ser</b> = cómo es (carácter)", "<i>Lucía <b>es</b> alegre.</i>"), ("<b>estar</b> = cómo está (ahora)", "<i>Hoy Lucía <b>está</b> preocupada.</i>")]
    p = [("¿Cómo estás? / ¿Cómo te sientes?", "Muy bien. / Más o menos. / Me siento mal."), ("¿Qué te pasa?", "Estoy triste porque extraño a mi familia.")]
    b.page(f"""{b.sec("+", "Referencia gramatical: estar, sentirse + adjetivo", "")}
<div class="box" style="margin-top:0"><h4>¿PARA QUÉ SIRVE?</h4>Para decir <b>cómo estás ahora</b> y <b>por qué</b>.</div>
{_h("1. LOS VERBOS (sentirse: e → ie)")}
{_tbl(["persona", "estar", "sentirse"], v, "8.8pt", ["50mm", None, None])}
{_h("2. LA CONCORDANCIA")}
{_tbl(["final", "él", "ella", "plural"], ag, "8.8pt", ["24mm", None, None, "60mm"])}
<p class="small" style="margin:.8mm 0">Intensidad: <i><b>muy</b> nervioso · <b>bastante</b> cansado · <b>un poco</b> triste</i> (un poco: para cosas negativas).</p>
{_h("3. ¿SER O ESTAR?")}
{_tbl(["verbo", "ejemplo"], se, "8.8pt", ["66mm", None])}
{_h("4. PREGUNTAR Y RESPONDER")}
{_tbl(["pregunta", "respuesta"], p, "8.8pt")}
{_dont([("Soy cansado.", "<b>Estoy</b> cansado."), ("Me siento de contento.", "Me siento contento."), ("Estoy enjoado.", "Estoy <b>mareado</b>.")])}""",
    16, """<p><b>enojado</b> = irritado, bravo. <b>Estar bien / mal</b> va con <i>estar</i> o <i>sentirse</i>, nunca con <i>ser</i>.</p>""")

def costar_gustar(b):
    """A2 Puente 03: costar y verbos como gustar."""
    v = [("a mí", "<b>me</b>"), ("a ti", "<b>te</b>"), ("a él, ella, usted", "<b>le</b>"), ("a nosotros/as", "<b>nos</b>"), ("a ustedes, ellos/as", "<b>les</b>")]
    f = [("infinitivo(s)", "gusta, cuesta", "<i>Me gusta <b>leer y escribir</b>.</i>"), ("nombre singular", "gusta, cuesta", "<i>Me cuesta <b>el inglés</b>.</i>"),
         ("nombre plural", "gust<b>an</b>, cuest<b>an</b>", "<i>Me cuestan <b>los verbos</b>.</i>")]
    o = [("encantar", "gustar muchísimo", "<i>Me encanta México.</i> (sin <i>mucho</i>)"), ("interesar", "despertar interés", "<i>Nos interesa la historia.</i>"),
         ("aburrir", "no divertir", "<i>Le aburre la gramática.</i>"), ("molestar", "incomodar", "<i>Me molestan los ruidos.</i>")]
    t = [("Me gusta. ¿Y a ti?", "A mí <b>también</b>. / A mí <b>no</b>."), ("No me gusta. ¿Y a ti?", "A mí <b>tampoco</b>. / A mí <b>sí</b>.")]
    b.page(f"""{b.sec("+", "Referencia gramatical: me cuesta, me gusta", "")}
<div class="box" style="margin-top:0"><h4>¿PARA QUÉ SIRVE?</h4>Para decir qué es <b>difícil</b> y qué te <b>gusta o molesta</b>. La cosa es el sujeto del verbo.</div>
{_h("1. LOS PRONOMBRES")}
{_tbl(["persona", "pronombre"], v, "8.8pt", ["70mm", None])}
{_h("2. SINGULAR O PLURAL")}
{_tbl(["después viene", "verbo", "ejemplo"], f, "8.8pt", ["40mm", "46mm", None])}
{_h("3. OTROS VERBOS IGUALES")}
{_tbl(["verbo", "significa", "ejemplo"], o, "8.8pt", ["32mm", "46mm", None])}
{_h("4. TAMBIÉN / TAMPOCO")}
{_tbl(["frase", "reacción"], t, "8.8pt")}
{_dont([("Yo gusto de leer.", "<b>Me gusta</b> leer."), ("Me cuesta de escribir.", "Me cuesta escribir."), ("Lucía le gusta.", "<b>A</b> Lucía le gusta.")])}""",
    16, """<p><b>A mí, a ti, a Lucía</b> aclara o contrasta. El pronombre <b>me, te, le</b> no se puede omitir: <i>A Pedro <b>le</b> gusta.</i></p>""")

def consejos(b):
    """A2 Puente 04: condicional de consejo (deberías, podrías)."""
    v = [("yo", "deber<b>ía</b>", "podr<b>ía</b>"), ("tú", "deber<b>ías</b>", "podr<b>ías</b>"), ("él, ella, usted", "deber<b>ía</b>", "podr<b>ía</b>"),
         ("nosotros/as", "deber<b>íamos</b>", "podr<b>íamos</b>"), ("ustedes, ellos/as", "deber<b>ían</b>", "podr<b>ían</b>")]
    u = [("<b>deberías</b> + infinitivo", "consejo", "<i>Deberías descansar.</i>"), ("<b>podrías</b> + infinitivo", "idea, sugerencia", "<i>Podrías viajar a Oaxaca.</i>"),
         ("<b>¿Por qué no</b> + presente?", "propuesta suave", "<i>¿Por qué no haces un intercambio?</i>")]
    p = [("pedir consejo", "¿Qué me recomiendas? · ¿Qué puedo hacer? · ¿Qué debería llevar?"), ("aceptar", "¡Buena idea! · Sí, tienes razón."), ("rechazar", "No sé, es que… · Es difícil porque…")]
    b.page(f"""{b.sec("+", "Referencia gramatical: deberías, podrías", "")}
<div class="box" style="margin-top:0"><h4>¿PARA QUÉ SIRVE?</h4>Para <b>aconsejar y sugerir</b> de forma amable.</div>
{_h("1. LAS FORMAS")}
{_tbl(["persona", "deber", "poder (podr-)"], v, "8.8pt", ["50mm", None, None])}
{_h("2. LOS USOS")}
{_tbl(["forma", "indica", "ejemplo"], u, "8.8pt", ["50mm", "34mm", None])}
{_h("3. PEDIR, ACEPTAR, RECHAZAR")}
{_tbl(["para", "frases"], p, "8.8pt", ["36mm", None])}
{_h("4. COMPARA")}
<p class="small" style="margin:.8mm 0"><i><b>Debes</b> descansar</i> (presente: más fuerte, casi una orden) · <i><b>Deberías</b> descansar</i> (consejo amable).</p>
{_dont([("Deberías de descansar.", "Deberías descansar."), ("Poderías venir.", "<b>Podrías</b> venir."), ("Usted deberías.", "Usted <b>debería</b>.")])}""",
    16, """<p><i>Deber de</i> + infinitivo expresa suposición (<i>deben de ser las tres</i>): no sirve para aconsejar. No explicarlo si el alumno no pregunta.</p>""")

def indefinido_regular(b):
    """A2 Puente 05: pretérito indefinido regular."""
    v = [("yo", "habl<b>é</b>", "com<b>í</b>", "viv<b>í</b>"), ("tú", "habl<b>aste</b>", "com<b>iste</b>", "viv<b>iste</b>"), ("él, ella, usted", "habl<b>ó</b>", "com<b>ió</b>", "viv<b>ió</b>"),
         ("nosotros/as", "habl<b>amos</b>", "com<b>imos</b>", "viv<b>imos</b>"), ("ustedes, ellos/as", "habl<b>aron</b>", "com<b>ieron</b>", "viv<b>ieron</b>")]
    u = [("acción terminada", "<i>Ayer <b>lavé</b> la ropa.</i>"), ("acciones en serie", "<i><b>Cené</b>, <b>llamé</b> a mi madre y <b>estudié</b>.</i>"), ("una duración cerrada", "<i><b>Hablamos</b> dos horas.</i>")]
    m = [("ayer · anteayer", "anoche"), ("el sábado · el fin de semana pasado", "la semana pasada · el mes pasado"), ("el año pasado · en 2025", "hace dos días")]
    b.page(f"""{b.sec("+", "Referencia gramatical: el pretérito indefinido", "")}
<div class="box" style="margin-top:0"><h4>¿PARA QUÉ SIRVE?</h4>Para contar lo que pasó en un <b>momento terminado</b>.</div>
{_h("1. LOS VERBOS REGULARES")}
{_tbl(["persona", "hablar", "comer", "vivir"], v, "8.8pt", ["40mm", None, None, None])}
{_h("2. LOS USOS")}
{_tbl(["uso", "ejemplo"], u, "8.8pt", ["52mm", None])}
{_h("3. LAS MARCAS DE TIEMPO")}
{_tbl(["cuándo", "cuándo"], m, "8.8pt")}
{_h("4. COMPARA")}
<p class="small" style="margin:.8mm 0"><i>Todos los días <b>camino</b></i> (presente: costumbre) · <i>Ayer <b>caminé</b></i> (indefinido: terminado) · <i>¿Alguna vez <b>has probado</b> el mole?</i> (experiencia).</p>
<p class="small" style="margin:.8mm 0">Preguntas útiles: <i><b>¿Qué hiciste?</b> (tú) · <b>¿Qué hizo?</b> (usted)</i>. Reflexivos: <i><b>me</b> levanté, <b>se</b> levantó.</i></p>
{_dont([("Ayer hablo con Paco.", "Ayer <b>hablé</b> con Paco."), ("Tú comeste.", "<b>Comiste</b>."), ("Nosotros hablemos.", "<b>Hablamos</b>.")])}""",
    16, """<p><i>-ar</i> y <i>-ir</i> mantienen la forma de <i>nosotros</i> del presente (<i>hablamos, vivimos</i>); <i>-er</i> cambia: <i>comemos → comimos</i>.</p>""")

def ser_ir_dar_ver(b):
    """A2 Puente 06: indefinido de ser, ir, dar y ver."""
    v = [("yo", "<b>fui</b>", "<b>di</b>", "<b>vi</b>"), ("tú", "<b>fuiste</b>", "<b>diste</b>", "<b>viste</b>"), ("él, ella, usted", "<b>fue</b>", "<b>dio</b>", "<b>vio</b>"),
         ("nosotros/as", "<b>fuimos</b>", "<b>dimos</b>", "<b>vimos</b>"), ("ustedes, ellos/as", "<b>fueron</b>", "<b>dieron</b>", "<b>vieron</b>")]
    u = [("<b>ir</b> + a / al: destino", "<i><b>Fui</b> al mercado.</i>"), ("<b>ir</b> + en: transporte", "<i><b>Fuimos</b> en autobús.</i>"),
         ("<b>ser</b> + adjetivo: opinión", "<i>El viaje <b>fue</b> increíble.</i>"), ("<b>dar</b>", "<i>dar una vuelta · dar un paseo · me <b>dio</b> miedo</i>"),
         ("<b>ver</b>", "<i><b>Vimos</b> las pirámides. · ¿<b>Viste</b> el partido?</i>")]
    p = [("¿Adónde fuiste?", "¿Adónde fue?"), ("¿Cómo fue el viaje?", "¿Cómo fue su viaje?"), ("¿Qué viste?", "¿Qué vio?")]
    b.page(f"""{b.sec("+", "Referencia gramatical: ser, ir, dar y ver", "")}
<div class="box" style="margin-top:0"><h4>¿POR QUÉ SON ESPECIALES?</h4>Se usan muchísimo para contar viajes y <b>no llevan acento</b>.</div>
{_h("1. LAS FORMAS")}
{_tbl(["persona", "ser / ir", "dar", "ver"], v, "8.8pt", ["40mm", None, None, None])}
{_h("2. LOS USOS")}
{_tbl(["verbo", "ejemplo"], u, "8.8pt", ["58mm", None])}
{_h("3. PREGUNTAS ÚTILES")}
{_tbl(["tú", "usted"], p, "8.8pt")}
{_h("4. REPASA LOS REGULARES")}
<p class="small" style="margin:.8mm 0"><i>habl<b>é</b>, habl<b>ó</b> · com<b>í</b>, com<b>ió</b> · sal<b>í</b>, sal<b>ió</b></i> (con acento).</p>
{_dont([("Fuí a casa.", "<b>Fui</b> a casa."), ("Fui en el cine.", "Fui <b>al</b> cine."), ("Ella deu una vuelta.", "Ella <b>dio</b> una vuelta.")])}""",
    16, """<p><i>Fue</i> puede ser <i>ser</i> o <i>ir</i>: el contexto lo indica. En portugués pasa lo mismo con <i>foi</i>.</p>""")
