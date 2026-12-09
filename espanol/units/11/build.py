# Speak! Esencial A1 - Unidad 11 "De compras" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 4): la ropa, los colores, los precios; ¿cuánto cuesta / cuestan?; los números del 100 al 1000.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 11", audio_json=os.path.join(HERE, "audio_es-a1-unidad-11.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank, article ignored (rule 2026-11-23)
PHOTOS = [("A", "la falda", "falda"), ("B", "los zapatos", "zapatos"), ("C", "la camisa", "camisa"), ("D", "la playera", "playera"),
          ("E", "la bolsa", "bolsa"), ("F", "el vestido", "vestido"), ("G", "la chamarra", "chamarra"), ("H", "los pantalones", "pantalones")]
BANK = sorted((w for _, w, _ in PHOTOS), key=lambda w: w.split()[1])
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Vendedora", "¡Buenas tardes! ¿Qué busca?"), ("Pedro", "Busco una chamarra. ¡Hace mucho frío!"),
          ("Vendedora", "¿De qué color?"), ("Pedro", "Negra o azul."), ("Vendedora", "La chamarra azul es muy bonita."),
          ("Pedro", "Sí, es muy bonita. ¿Cuánto cuesta?"), ("Vendedora", "Cuesta ochocientos cincuenta pesos."),
          ("Pedro", "Muy bien. ¿Puedo pagar con tarjeta?"), ("Vendedora", "Sí, claro."),
          ("Narradora", "Diálogo dos."), ("Lucía", "Buenos días. ¿Cuánto cuestan los zapatos negros?"), ("Vendedor", "Cuestan quinientos pesos."),
          ("Lucía", "¿Y la bolsa roja?"), ("Vendedor", "La bolsa cuesta trescientos veinte pesos."), ("Lucía", "¿Tiene una bolsa negra?"),
          ("Vendedor", "Sí, aquí está. Cuesta lo mismo."), ("Lucía", "Muy bien. La bolsa negra, por favor."),
          ("Narradora", "Diálogo tres."), ("Lucía", "¡Pedro! ¡Qué bonita tu chamarra!"), ("Pedro", "Gracias. Es azul, mi color favorito. ¿Y tú? ¿Tienes una bolsa nueva?"),
          ("Lucía", "Sí, es negra. Cuesta trescientos veinte pesos."), ("Pedro", "¡Qué bonita! ¿Y los zapatos?"),
          ("Lucía", "No. Son muy caros. Cuestan quinientos pesos.")]
S112 = [w for _, w, _ in PHOTOS] + ["rojo, azul, negro, blanco, verde, amarillo"]
S113 = ["¿Cuánto cuesta la camisa?", "¿Cuánto cuestan los zapatos?", "Cuesta ochocientos cincuenta pesos.", "¿De qué color es?", "¿Tiene una bolsa negra?", "Son muy caros."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def dot(c):
        return f'<span style="display:inline-block;width:11mm;height:11mm;border-radius:50%;background:{c};border:0.4mm solid #555"></span>'

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 11", "De compras", "La ropa, los colores y los precios",
                       [("PUEDES", "comprar ropa y preguntar el precio"),
                        ("LENGUA", "¿Cuánto cuesta? · ¿Cuánto cuestan? · rojo / roja · cien, doscientos, mil"),
                        ("PRONUNCIACIÓN", "c y z = [s] · la r fuerte · la j")])
    sw = [("#d62828", ["rojo", "azul"], "rojo"), ("#1d4fa3", ["verde", "azul"], "azul"), ("#111111", ["negro", "blanco"], "negro"), ("#f2c80f", ["amarillo", "verde"], "amarillo")]
    tr = "".join(f'<td style="width:25%;text-align:center">{dot(c)}<br>{ch(o, a)}</td>' for c, o, a in sw)
    b.page(f"""{sec(1, "Calentamiento: la ropa", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "11.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿De qué color es? Elige.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 11.2 (al final, seis colores). Señalar la ropa del profesor y del alumno: <i>Mi camisa, tus zapatos …</i></li>
<li>B: Después, señalar objetos de la sala: <i>¿De qué color es?</i> Respuesta corta: <i>Es azul.</i></li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿Qué tiempo hace hoy?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 prendas de ropa con fotos · colores</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Pedro y Lucía de compras: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td><i>cuesta / cuestan</i> · los colores · del 100 al 1000</td><td>3–4</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>c y z = [s] · la r fuerte · la j</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>cuesta / cuestan, colores, precios</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿Cuánto cuesta? en una tienda · tu ropa</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Tres cosas: <i>¿Cuánto cuesta?</i> (una cosa) y <i>¿Cuánto cuestan?</i> (dos o más), los colores que cambian (<i>rojo / roja</i>) y los números del 100 al 1000. El tiempo de la Unidad 10 vuelve: Pedro busca una chamarra porque hace frío.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Hace frío en la Ciudad de México y Pedro compra una chamarra azul. Lucía busca una bolsa en el mercado: la roja no, ¡la negra! Los zapatos son muy caros. Después, los dos se encuentran y hablan de sus compras.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><b>rojo</b> = «vermelho» (¡no es «roxo»! «roxo» = <b>morado</b>). <i>¿Cuánto cuesta los zapatos?</i> ✗ → <b>¿Cuánto cuestan …?</b> <i>La camisa rojo</i> ✗ → <b>la camisa roja</b>. <i>Cien y veinte</i> ✗ → <b>ciento veinte</b>. <i>Cincocientos</i> ✗ → <b>quinientos</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se paga en <b>pesos</b> (símbolo <b>$</b>). En los mercados se puede pedir un descuento: <i>¿Me hace un descuento?</i> Palabras de México: <b>chamarra</b> (en España, <i>chaqueta</i>; en Argentina, <i>campera</i>) y <b>playera</b> (en España, <i>camiseta</i>; en Argentina, <i>remera</i>). El vendedor usa <b>usted</b>: <i>¿Qué busca? ¿Tiene …?</i></div>
<div class="box"><h4>AUDIO</h4>Pista 11.1 Tres diálogos (lento y natural) · Pista 11.2 La ropa y los colores · Pista 11.3 Frases</div>""")

    # Página 2
    gr = [("1", "Pedro compra una chamarra …", ["azul", "negra"], "azul"), ("2", "Los zapatos negros cuestan …", ["$500", "$320"], "$500"), ("3", "Lucía compra una bolsa …", ["roja", "negra"], "negra")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿De qué", "color", "?"), ("Sí, es muy bonita. ¿Cuánto", "cuesta", "?"), ("Cuesta", "ochocientos", " cincuenta pesos."),
          ("¿Cuánto", "cuestan", " los zapatos negros?"), ("¿Tiene una bolsa", "negra", "?"), ("No. Son muy", "caros", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: De compras", "10 min")}
<p>Hace frío en la Ciudad de México. Pedro y Lucía van de compras.</p>
{audiocard(["11.1 · SLOW", "11.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "11.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "11.1 · NATURAL")}
<div class="bank">caros · color · cuesta · cuestan · negra · ochocientos</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿Qué compra Pedro cuando hace frío?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Cuánto cuesta la chamarra?</i> ($850). <i>Cuesta lo mismo</i> = el mismo precio.</li>
<li>C: Los diálogos están en la última página. El alumno es el cliente; después, el vendedor.</li></ol>""")

    # Página 3
    cc = [("una cosa", "¿Cuánto <b>cuesta</b> la camisa?", "<b>Cuesta</b> 200 pesos."), ("dos o más", "¿Cuánto <b>cuestan</b> los zapatos?", "<b>Cuestan</b> 500 pesos.")]
    tc = "".join(f"<tr><td class='small'>{a}</td><td>{q}</td><td>{r}</td></tr>" for a, q, r in cc)
    co = [("rojo", "roja", "rojos / rojas"), ("negro", "negra", "negros / negras"), ("blanco", "blanca", "blancos / blancas"), ("azul", "azul", "azules"), ("verde", "verde", "verdes")]
    tco = "".join(f"<tr><td>{a}</td><td>{b_}</td><td>{c}</td></tr>" for a, b_, c in co)
    nu = [("100", "cien"), ("120", "ciento veinte"), ("200", "doscientos"), ("300", "trescientos"), ("400", "cuatrocientos"), ("500", "<b>quinientos</b>"),
          ("600", "seiscientos"), ("700", "<b>setecientos</b>"), ("800", "ochocientos"), ("900", "<b>novecientos</b>"), ("1000", "mil")]
    tn = "".join(f"<tr><td><b>{a}</b></td><td>{b_}</td></tr>" for a, b_ in nu)
    chk = [("¿Cuánto … la falda?", ["cuesta", "cuestan"], "cuesta"), ("¿Cuánto … los pantalones?", ["cuesta", "cuestan"], "cuestan"), ("la camisa …", ["blanco", "blanca"], "blanca"), ("500 = …", ["quinientos", "cincocientos"], "quinientos")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: ¿cuánto cuesta? · los colores · los números", "10 min")}
{sub("A", "Lee.", "3 min")}
<div class="two"><div><table style="margin:0"><tr><th colspan="3">¿Cuánto cuesta? / ¿Cuánto cuestan?</th></tr>{tc}</table>
<table style="margin:1.5mm 0 0"><tr><th>el … (masc.)</th><th>la … (fem.)</th><th>plural</th></tr>{tco}</table></div>
<div><table style="margin:0"><tr><th colspan="2">del 100 al 1000</th></tr>{tn}</table></div></div>
<div class="box"><h4>LA REGLA</h4>Una cosa: <b>cuesta</b>. Dos o más: <b>cuestan</b>. &nbsp;·&nbsp; El color va después de la cosa y cambia como ella: <i>la camisa blanc<b>a</b>, los zapatos negr<b>os</b></i>. <i>azul</i> y <i>verde</i> no cambian (solo el plural). &nbsp;·&nbsp; <b>100 = cien</b>, pero <b>101–199 = ciento …</b> (<i>ciento veinte</i>). Sin «y» después de cien: <i>ciento veinte</i>, <i>trescientos cincuenta</i>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Escribe el precio con letras.", "3 min")}
<div class="two"><div class="wline">$250 = {R("doscientos cincuenta pesos")}</div><div class="wline">$700 = {R("setecientos pesos")}</div></div>""",
    32, """<ol><li>3A: Explicar primero, con objetos de la sala: <i>¿Cuánto cuesta el libro? ¿Cuánto cuestan los lápices?</i> Los colores funcionan como <i>bonito / bonita</i> (Unidad 03). Números: comparar con el portugués; 500, 700 y 900 son diferentes (<i>quinientos, setecientos, novecientos</i>).</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Si el alumno termina rápido, dictar más precios: $150, $480, $999.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>¿Cuánto cuesta los zapatos?</td><td><b>¿Cuánto cuestan los zapatos?</b></td></tr>
<tr><td>La camisa es rojo.</td><td><b>La camisa es roja.</b></td></tr>
<tr><td>Cuesta cien y veinte pesos.</td><td><b>Cuesta ciento veinte pesos.</b></td></tr>
<tr><td>Cuesta cincocientos pesos.</td><td><b>Cuesta quinientos pesos.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["11.2", "11.3"])}
{sub("A", "Escucha y repite.", "2 min", "11.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S112)}</div>
{sub("B", "Escucha y repite.", "3 min", "11.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S113)}</div>
<div class="box"><h4>SONIDOS</h4><b>c</b> (+ e, i) y <b>z</b> = [s] en América Latina: <i><b>c</b>ien, do<b>sc</b>ientos, <b>z</b>apatos</i> &nbsp;·&nbsp; <b>r</b> fuerte al principio y <b>rr</b>: <i><b>r</b>ojo, chama<b>rr</b>a</i> &nbsp;·&nbsp; <b>j</b> = [x], como la «rr» de «carro» en portugués: <i>ro<b>j</b>o, ro<b>j</b>a</i></div>""",
    36, """<ol><li>Errores: el más frecuente es <i>rojo</i> = «roxo». Hacer la pregunta: <i>¿De qué color es una fresa?</i> → <i>Es roja.</i></li>
<li>4A/4B: Repetir dos veces. La <b>r</b> de <i>rojo</i> vibra fuerte, como <b>rr</b>; la <b>r</b> de <i>caros</i> es suave. En España, <i>cien</i> y <i>zapatos</i> se dicen con [θ]; aquí usamos [s].</li></ol>""")

    # Página 5
    gw = ["cuesta", "cuestan", "cuesta", "cuestan", "cuesta", "cuestan"]
    gs = [("¿Cuánto", " la playera?"), ("¿Cuánto", " los pantalones?"), ("El vestido", " seiscientos pesos."), ("Las faldas", " trescientos pesos."), ("La bolsa", " mucho."), ("Los zapatos", " mil pesos.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:18mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    mw = [("la falda", "negro", "negra"), ("los zapatos", "blanco", "blancos"), ("la chamarra", "rojo", "roja"), ("las camisas", "amarillo", "amarillas"), ("el vestido", "verde", "verde"), ("las bolsas", "azul", "azules")]
    ml = [f'<li value="{i+1}">{a} ({c}) → {A(x, "min-width:18mm")}</li>' for i, (a, c, x) in enumerate(mw)]
    pr = [("$150", "ciento cincuenta"), ("$480", "cuatrocientos ochenta"), ("$900", "novecientos")]
    pt = "".join(f'<div class="wline">{p} = {R(w + " pesos")}</div>' for p, w in pr)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: cuesta o cuestan.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Escribe el color correcto.", "3 min")}
{twocol(ml, 3)}
{sub("C", "Escribe el precio con letras.", "2 min")}
<div class="two">{pt}</div>""",
    24, """<ol><li>A: Frase 5: <i>La bolsa cuesta mucho</i> = es cara.</li>
<li>B: Frases 5 y 6: <i>verde</i> y <i>azul</i> no cambian con el femenino; en plural: <i>azules</i>.</li>
<li>C: <i>ciento cincuenta</i> sin «y» después de <i>ciento</i>.</li></ol>""")

    # Página 6
    ct = [("la chamarra roja", "$950", "novecientos cincuenta"), ("los zapatos negros", "$620", "seiscientos veinte"), ("la playera blanca", "$180", "ciento ochenta"), ("la bolsa azul", "$340", "trescientos cuarenta")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{n}</b>{R(p) if T else "$ ______"}<br>{R(w) if T else "__________<br>__________"}</div>' for n, p, w in ct)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Estás en una tienda. Pregunta al profesor el precio. Escribe.", "7 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
<div class="msg"><b>A:</b> ¡Buenas tardes! ¿Cuánto cuesta la chamarra roja?<br><b>B:</b> Cuesta novecientos cincuenta pesos.<br><b>A:</b> ¿Tiene una chamarra negra?<br><b>B:</b> Sí, aquí está.</div>
{sub("B", "Contesta al profesor.", "5 min")}
<ol style="line-height:1.8"><li>¿De qué color es tu ropa hoy?</li><li>¿Cuál es tu color favorito?</li><li>¿Dónde compras ropa en tu ciudad?</li><li>¿Cuánto cuesta un café en tu ciudad?</li></ol>""",
    28, """<ol><li>A: El profesor es el vendedor y contesta con los precios en rojo. El alumno escribe el precio en números y con letras. Después, cambiar: el profesor es el cliente y el alumno inventa los precios.</li>
<li>B: Pregunta 1: respuesta corta: <i>Mi camisa es blanca.</i> Pregunta 4: el precio en reales: <i>Cuesta cinco reales.</i></li></ol>""")

    # Página 7
    pc = [("Unidad 08", "Puedo decir dónde está un lugar y qué hay."), ("Unidad 10", "Puedo decir qué tiempo hace."),
          ("Unidad 11", "Puedo preguntar el precio: ¿Cuánto cuesta? ¿Cuánto cuestan?"), ("Unidad 11", "Puedo decir los colores y los números hasta 1000.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; ¿Cuánto {A("cuestan", "min-width:16mm")} las playeras? · La falda es {A("negra", "min-width:16mm")} (negro). · Los zapatos {A("cuestan", "min-width:16mm")} mil pesos.</p>
<p style="margin-top:2mm"><b>2. Escribe con letras.</b> &nbsp; $500 = {A("quinientos", "min-width:28mm")} pesos · $130 = {A("ciento treinta", "min-width:28mm")} pesos</p>
<p style="margin-top:2mm"><b>3. Escribe tres frases: tu ropa favorita, el color y el precio.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿De qué color es tu ropa hoy?</i> El alumno lee las frases del ejercicio 3. En la Unidad 12: <i>¿Cuál prefieres?</i> (este / esta, comparar cosas).</p>""")

    b.extra("Transcripciones", f"""
{sub("11.1", "De compras (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("11.2", "La ropa y los colores")}
<p>{" · ".join(S112)}</p>
{sub("11.3", "Las frases")}
<p>{" · ".join(S113)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 11 - De compras")
