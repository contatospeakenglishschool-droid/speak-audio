# Speak! Esencial A1 - Repaso 1 (Unidades 01-08), todo en español latinoamericano - built with the shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · REPASO 1", audio_json=os.path.join(HERE, "audio_es-a1-repaso-1.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photo memory: one photo per unit, in unit order (exception to the shuffle rule)
PHOTOS = [("A", "¡Mucho gusto!", "Unidad 01"), ("B", "Más o menos.", "Unidad 02"), ("C", "México", "Unidad 03"), ("D", "el médico", "Unidad 04"),
          ("E", "el cumpleaños", "Unidad 05"), ("F", "viajar", "Unidad 06"), ("G", "bailar", "Unidad 07"), ("H", "la pirámide", "Unidad 08")]
BANK = ["bailar", "el cumpleaños", "Más o menos.", "el médico", "México", "¡Mucho gusto!", "la pirámide", "viajar"]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-repaso-1"]
def lines(k):
    return [(n, t.replace("...", "…")) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R1.1 Entrevista"), lines("R1.3 Diálogos")
SCRIPT = [(n, "A – ele – eme – e – i – de – a." if t.startswith("A… ele") else t) for n, t in SCRIPT]
DICT = [x.split(": ", 1)[1].replace("...", "…") for x in _r["R1.2 Dictado"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec

    # Página 1: portada + memoria de fotos
    cover = cover_html(T, "NIVEL A1 · REPASO 1", "Repaso 1", "Unidades 01–08 · presentarse · datos personales · tiempo libre · lugares",
                       [("PUEDES", "comprobar qué aprendiste en las unidades 01–08 y decidir qué repasar"),
                        ("LENGUA", "ser · tener · querer · presente -ar, -er, -ir · hay / está · el, la, un, una"),
                        ("PRONUNCIACIÓN", "números y datos · en la oficina y entre amigos")])
    b.page(f"""{sec(1, "Calentamiento: memoria de fotos", "5 min")}
{sub("A", "Una foto de cada unidad. Escribe la palabra o la expresión. Después, di una frase con ella.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Ejemplo:</b> viajar → <i>Quiero viajar por América Latina.</i></p>""",
    22, """<p>Las fotos A–H vienen de las unidades 01–08, en orden (por eso no están mezcladas). Aceptar cualquier frase correcta: <i>Mucho gusto. Estoy más o menos. Soy de México. Mi hermano es médico. Hoy es mi cumpleaños. Bailo salsa. En México hay pirámides.</i> Corregir los artículos y la tercera persona de los verbos.</p>""", cover=cover)

    b.extra("Panorama del repaso · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Unidades</th><th>Página</th></tr>
<tr><td>1 Calentamiento: memoria de fotos</td><td>5 min</td><td>01–08</td><td>1</td></tr>
<tr><td>2 Escucha: la entrevista de Sofía</td><td>10 min</td><td>01–08</td><td>2</td></tr>
<tr><td>3 Gramática: ser, trabajar, hombre / mujer, tú y usted</td><td>8 min</td><td>01–04</td><td>3</td></tr>
<tr><td>4 Gramática: tener, querer, presente, hay / está, porque / para</td><td>10 min</td><td>05–08</td><td>4</td></tr>
<tr><td>5 Vocabulario</td><td>8 min</td><td>01–08</td><td>5</td></tr>
<tr><td>6 Pronunciación y español social</td><td>9 min</td><td>01–08</td><td>6</td></tr>
<tr><td>7 Reflexión y tarea</td><td>5 min</td><td>01–08</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Es un repaso: no volver a explicar todo. El alumno trabaja solo; el profesor corrige los errores que se repiten.</div>
<div class="box sand"><h4>LA HISTORIA HASTA AHORA</h4>Diciembre. Sofía escribe un blog, «Extranjeros en México», y entrevista a Pedro: su nombre y cómo se escribe (unidades 01–02), de dónde es (03), su trabajo (04), su edad (05), por qué estudia español (06), qué hace los fines de semana (07) y qué quiere conocer en México (08).</div>
<div class="box"><h4>LOS 5 ERRORES QUE HAY QUE REVISAR</h4>1. <i>Me chamo / Tenho / Quero</i> → <b>Me llamo / Tengo / Quiero</b>. 2. <i>Yo bailar</i> → <b>Yo bailo</b>. 3. <i>Soy brasilero</i> → <b>brasileño</b>; <i>Ella es médico</i> → <b>médica</b>. 4. <i>En Cancún tiene playas</i> → <b>hay playas</b>. 5. Con <i>señor / señora</i>: <b>usted</b> + <b>-a / -e</b> (<i>¿De dónde es usted?</i>).</div>
<div class="box"><h4>AUDIO</h4>Pista R1.1 Entrevista (lenta y natural) · Pista R1.2 Dictado de números y datos · Pista R1.3 Dos diálogos</div>""")

    # Página 2: escucha
    topics = [("nombre y origen", True), ("la edad", True), ("el trabajo", True), ("la familia", False), ("por qué estudia español", True), ("el tiempo libre", True), ("un lugar de México", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("Pedro es de São Paulo.", "F: es de Recife."), ("Pedro tiene treinta y dos años.", "V"), ("Pedro es profesor.", "F: es ingeniero."),
          ("Pedro trabaja en una oficina en el centro.", "V"), ("Pedro quiere viajar por América Latina.", "V"), ("Los fines de semana Pedro baila salsa.", "F: corre, cocina y nada."),
          ("Oaxaca está en el norte.", "F: está en el sur."), ("En Oaxaca hay montañas y playas.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: la entrevista", "10 min")}
<p>Es diciembre. Sofía escribe un blog: «Extranjeros en México». Entrevista a Pedro.</p>
{audiocard(["R1.1 · SLOW", "R1.1 · NATURAL"])}
{sub("A", "Escucha. ¿De qué hablan? Marca (✓) seis temas. Hay un tema de más.", "3 min", "R1.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "R1.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Busca en la entrevista un ejemplo de…", "2 min")}
<table style="table-layout:fixed"><tr><td>ser / tener</td><td>{R("Soy brasileño · Tengo treinta y dos años")}</td></tr><tr><td>un verbo en -ar / -er</td><td>{R("Trabajo en una oficina · Corro en el parque · leo")}</td></tr>
<tr><td>querer + infinitivo · porque</td><td>{R("quiero viajar · Porque trabajo en México")}</td></tr><tr><td>está · hay</td><td>{R("Está en el sur · Hay montañas, playas")}</td></tr></table>""",
    18, """<p>A: tema de más = <span class="red">la familia</span>. B: el alumno corrige en voz alta las frases falsas. C: si hace falta, el alumno puede leer la transcripción en la última página de la guía.</p>""")

    # Página 3: gramática 01-04
    vt = [("yo", "soy", "me llamo", "trabajo"), ("tú", "eres", "te llamas", "trabajas"), ("él / ella / usted", "es", "se llama", "trabaja")]
    vtr = "".join(f"<tr><td>{p}</td><td>{A(a, 'min-width:16mm')}</td><td>{A(bb, 'min-width:22mm')}</td><td>{A(c, 'min-width:18mm')}</td></tr>" for p, a, bb, c in vt)
    mf = [("mexicano", "mexicana"), ("español", "española"), ("estadounidense", "estadounidense"), ("profesor", "profesora"), ("enfermero", "enfermera"), ("estudiante", "estudiante")]
    mfr = "".join(f"<tr><td>♂ {m}</td><td>♀ {A(f, 'min-width:26mm')}</td></tr>" for m, f in mf)
    tu = [("¿Cómo te llamas?", "¿Cómo se llama usted?"), ("¿De dónde eres?", "¿De dónde es usted?"), ("¿A qué te dedicas?", "¿A qué se dedica usted?"), ("¿Qué tal? / ¿Cómo estás?", "¿Cómo está usted?")]
    tul = "".join(f"<li>{a}<div class='wline'>{R(x)}</div></li>" for a, x in tu)
    b.page(f"""{sec(3, "Gramática: unidades 01–04", "8 min")}
{sub("A", "Unidades 01, 03 y 04. Completa la tabla.", "2 min")}
<table style="margin:0"><tr><th></th><th>ser</th><th>llamarse</th><th>trabajar</th></tr>{vtr}</table>
<div class="two"><div>{sub("B", "Unidades 03–04. Escribe la forma para mujer.", "3 min")}
<table style="margin:0">{mfr}</table></div>
<div>{sub("C", "Unidades 01–04. Del tú al usted.", "3 min")}<ol>{tul}</ol></div></div>""",
    26, """<ol><li>A: <i>usted</i> usa la forma de <i>él / ella</i>: <i>es, se llama, trabaja</i>.</li>
<li>B: las palabras en <b>-e</b> (<i>estadounidense, estudiante</i>) son iguales para hombre y mujer. C: con <i>usted</i>, el verbo y el pronombre cambian: <i>te → se</i>.</li></ol>""")

    # Página 4: gramática 05-08
    vw = [("Yo", "tengo", "treinta y dos años.", "tener"), ("¿Cuántos años", "tienes", "tú?", "tener"), ("Pedro", "quiere", "viajar.", "querer"), ("¿Tú", "quieres", "un café?", "querer"),
          ("Lucía", "baila", "salsa.", "bailar"), ("Yo", "leo", "los domingos.", "leer"), ("¿Tú", "escribes", "un blog?", "escribir"), ("Doña Carmen", "come", "con su familia.", "comer")]
    vl = [f'<li value="{i+1}">{a} {A(v, "min-width:16mm")} {c} <span class="small">({n})</span></li>' for i, (a, v, c, n) in enumerate(vw)]
    he = [("En Oaxaca", "hay", "montañas."), ("Cancún", "está", "en el este."), ("Las pirámides", "están", "cerca de la ciudad."), ("¿Qué", "hay", "en Monterrey?")]
    hel = "".join(f'<li>{a} {A(x, "min-width:16mm")} {c}</li>' for a, x, c in he)
    pp = [("Estudio español", "para", "viajar."), ("Quiero aprender español", "porque", "trabajo en México."), ("Corro en", "el", "parque."), ("Sofía escribe", "un", "blog.")]
    ppl = "".join(f'<li>{a} {A(x, "min-width:16mm")} {c}</li>' for a, x, c in pp)
    mk = [("Tenho 30 años.", "Tengo 30 años."), ("Quiero de viajar a Oaxaca.", "Quiero viajar a Oaxaca."), ("Yo bailar salsa.", "Yo bailo salsa."),
          ("En Cancún tiene playas.", "En Cancún hay playas."), ("Mi amiga es brasilero.", "Mi amiga es brasileña.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Gramática: unidades 05–08", "10 min")}
{sub("A", "Unidades 05–07. Completa con el verbo.", "3 min")}
{twocol(vl, 4)}
<div class="two"><div>{sub("B", "Unidad 08. hay, está o están.", "2 min")}<ol>{hel}</ol></div>
<div>{sub("C", "Unidades 06–07. porque, para, el o un.", "2 min")}<ol>{ppl}</ol></div></div>
{sub("D", "Unidades 03–08. Corrige los errores.", "3 min")}
<ol>{mkl}</ol>""",
    22, """<ol><li>A: revisar <i>tengo / tienes</i> y <i>quiero / quieres</i> (con ie); los regulares: yo <b>-o</b>, tú <b>-as / -es</b>, él <b>-a / -e</b>.</li>
<li>D: preguntar al alumno <i>¿por qué?</i> en cada corrección. Son los errores más frecuentes de las unidades 03–08.</li></ol>""")

    # Página 5: vocabulario
    hs = [("08:00", "¡Buenos días!"), ("15:00", "¡Buenas tardes!"), ("21:00", "¡Buenas noches!")]
    hsl = "".join(f'<td style="width:33%;text-align:center"><b>{h}</b><br>{A(s, "min-width:30mm")}</td>' for h, s in hs)
    nm = [(16, "dieciséis"), (29, "veintinueve"), (45, "cuarenta y cinco"), (78, "setenta y ocho"), (100, "cien")]
    nml = "".join(f'<td style="width:20%;text-align:center"><b>{n}</b><br>{A(w, "min-width:24mm")}</td>' for n, w in nm)
    df = [("Trabaja en un hospital y ayuda al médico.", "el enfermero / la enfermera"), ("Sirve la comida en un restaurante.", "el mesero / la mesera"),
          ("Una montaña con fuego.", "el volcán"), ("Hay mucha arena y agua del mar.", "la playa"), ("@", "arroba"), ("La fiesta de tu día: cumples años.", "el cumpleaños")]
    dfl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")}</li>' for i, (a, x) in enumerate(df)]
    od = [("médico · ingeniero · profesora · playa", "playa"), ("correr · nadar · bailar · cumpleaños", "cumpleaños"), ("México · Perú · Chile · colombiano", "colombiano")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Vocabulario", "8 min")}
{sub("A", "Unidad 01. ¿Qué dices a esta hora?", "1 min")}
<table class="ck"><tr>{hsl}</tr></table>
{sub("B", "Unidad 05. Escribe los números.", "2 min")}
<table class="ck"><tr>{nml}</tr></table>
{sub("C", "Unidades 04, 05 y 08. ¿Qué es? ¿Quién es?", "3 min")}
{twocol(dfl, 3)}
{sub("D", "Unidades 03–08. ¿Qué palabra es diferente?", "2 min")}
<ol>{odl}</ol>""",
    20, """<p>C: aceptar masculino o femenino en 1 y 2. D: preguntar por qué: <i>la playa no es una profesión</i>; <i>colombiano</i> es una nacionalidad, no un país.</p>""")

    # Página 6: pronunciación + español social
    da = ["27 años", "55 48 19 73 06", "15 estudiantes", "ana.ruiz@correo.com", "44 años", "60 personas", "68 años", "Juárez"]
    dal = [f'<li value="{i+1}">{A(x, "min-width:40mm")}</li>' for i, x in enumerate(da)]
    d1 = [("A", "Buenos días. ¿Cómo se chama usted?", "se llama"), ("B", "Me llamo Ernesto Ruiz. Mucho gusto.", ""), ("A", "Igualmente. ¿De dónde eres usted?", "es usted"),
          ("B", "Soy colombiano, de Bogotá. Soy un profesor.", "Soy profesor"), ("A", "¿Y dónde trabajas?", "trabaja"), ("B", "Trabajo en um escuela, cerca de aquí.", "una escuela")]
    d2 = [("A", "Pedro, ¿qué hace el sábado?", "haces"), ("B", "Quero ir a la playa. ¿Dónde es Acapulco?", "Quiero · está"),
          ("A", "Está en el suroeste. Tiene playas muy bonitas.", "Hay playas"), ("B", "¡Perfecto! ¿Tú quieres de ir?", "quieres ir"), ("A", "¡Sí, claro!", "")]
    def dl(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Pronunciación y español social", "9 min")}
{audiocard(["R1.2", "R1.3"])}
{sub("A", "Unidades 02 y 05. Dictado. Escucha y escribe los números y los datos.", "3 min", "R1.2")}
{twocol(dal, 4)}
{sub("B", "Unidades 01–08. Cada diálogo tiene errores. Corrige. Después, escucha y comprueba.", "4 min", "R1.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.55"><b style="color:{TEAL}">Diálogo 1: en la oficina (usted)</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.55"><b style="color:{TEAL}">Diálogo 2: entre amigos (tú)</b>{dl(d2)}</div></div>
{sub("C", "Haz los diálogos con el profesor. Después, cambia los datos: tu nombre, tu ciudad, tu plan para el sábado.", "2 min")}""",
    28, """<ol><li>A: hay una pausa después de cada frase. Aceptar los números en cifras o en letras. Después, el alumno le dicta al profesor su número (puede inventarlo) y su correo.</li>
<li>B: 5 errores en cada diálogo (la segunda línea del diálogo 2 tiene dos). El audio tiene las versiones correctas.</li></ol>""")

    # Página 7: reflexión
    cd = [("01", "Puedo saludar y presentarme con tú y con usted."), ("02", "Puedo preguntar ¿Qué tal?, deletrear y pedir ayuda en clase."), ("03", "Puedo decir de dónde soy y mi nacionalidad."),
          ("04", "Puedo decir mi profesión y dónde trabajo."), ("05", "Puedo decir mi edad, mi teléfono y mi correo."), ("06", "Puedo decir qué quiero hacer y por qué."),
          ("07", "Puedo hablar de mi tiempo libre."), ("08", "Puedo decir dónde está un lugar y qué hay.")]
    cdr = "".join(f"<tr><td><b>Unidad {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Reflexión y tarea", "5 min")}
{sub("A", "¿Cómo vas? Marca una casilla en cada línea.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{cdr}</table>
{sub("B", "Mis objetivos. ¿Qué quieres repasar? Escribe dos cosas.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Tarea", "1 min")}
<p><b>Un mensaje para el blog de Sofía.</b> Tú también participas en «Extranjeros en México». Escribe a Sofía (60–80 palabras):</p>
<ol><li>cómo te llamas, de dónde eres y cuántos años tienes;</li><li>a qué te dedicas y dónde trabajas;</li><li>por qué quieres aprender español;</li><li>qué haces los fines de semana y qué lugar quieres conocer.</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Mirar las líneas «Todavía no» y preparar dos actividades cortas de repaso para las próximas clases. La tarea usa toda la gramática de las unidades 01–08: corregirla con atención y guardarla como muestra de escritura. Después viene el Bloque 2 (Unidad 10: <i>¿Qué tiempo hace?</i>).</p>""")

    b.extra("Transcripciones", f"""
{sub("R1.1", "La entrevista (lenta y natural)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("R1.2", "Dictado (con una pausa después de cada frase)")}
<p>{" ".join(DICT)}</p>
{sub("R1.3", "Dos diálogos (versiones correctas)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 09 - Repaso 1")
