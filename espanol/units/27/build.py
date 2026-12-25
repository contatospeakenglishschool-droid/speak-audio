# Speak! Esencial A1 - Repaso 3 (Unidades 19-26, cierre del A1), todo en español latinoamericano - built with the shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · REPASO 3", audio_json=os.path.join(HERE, "audio_es-a1-repaso-3.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photo memory: one photo per unit, in unit order (exception to the shuffle rule)
PHOTOS = [("A", "el aguacate", "Unidad 19"), ("B", "la cuenta", "Unidad 20"), ("C", "la farmacia", "Unidad 21"), ("D", "el semáforo", "Unidad 22"),
          ("E", "nadar", "Unidad 23"), ("F", "volar en globo", "Unidad 24"), ("G", "el fotógrafo", "Unidad 25"), ("H", "el concierto", "Unidad 26")]
BANK = ["el aguacate", "el concierto", "la cuenta", "la farmacia", "el fotógrafo", "nadar", "el semáforo", "volar en globo"]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-repaso-3"]
def lines(k):
    return [(n, t) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R3.1 Entrevista"), lines("R3.3 Diálogos")
DICT = [x.split(": ", 1)[1] for x in _r["R3.2 Dictado"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec

    # Página 1: portada + memoria de fotos
    cover = cover_html(T, "NIVEL A1 · REPASO 3", "Repaso 3", "Unidades 19–26 · la comida · la ciudad · las experiencias · los planes",
                       [("PUEDES", "comprobar qué aprendiste en las unidades 19–26 y cerrar el nivel A1"),
                        ("LENGUA", "lo / la · hay, algún, ningún · siga, gire · sé / puedo · he + participio · voy a"),
                        ("PRONUNCIACIÓN", "datos y direcciones · en el restaurante y entre amigos")])
    b.page(f"""{sec(1, "Calentamiento: memoria de fotos", "5 min")}
{sub("A", "Una foto de cada unidad. Escribe la palabra o la expresión. Después, di una frase con ella.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Ejemplo:</b> la farmacia → <i>En mi calle hay una farmacia.</i></p>""",
    22, """<p>Las fotos A–H vienen de las unidades 19–26, en orden (por eso no están mezcladas). Aceptar cualquier frase correcta: <i>Sé nadar. Nunca he volado en globo.</i> Corregir los artículos, <i>sé / puedo</i> y <i>he</i> + participio.</p>""", cover=cover)

    b.extra("Panorama del repaso · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Unidades</th><th>Página</th></tr>
<tr><td>1 Calentamiento: memoria de fotos</td><td>5 min</td><td>19–26</td><td>1</td></tr>
<tr><td>2 Escucha: la entrevista antes de las vacaciones</td><td>10 min</td><td>19–26</td><td>2</td></tr>
<tr><td>3 Gramática: comida, pronombres, hay, indicaciones</td><td>9 min</td><td>19–22</td><td>3</td></tr>
<tr><td>4 Gramática: saber / poder, experiencias, planes</td><td>9 min</td><td>23–26</td><td>4</td></tr>
<tr><td>5 Vocabulario</td><td>8 min</td><td>19–26</td><td>5</td></tr>
<tr><td>6 Pronunciación y español social</td><td>9 min</td><td>19–26</td><td>6</td></tr>
<tr><td>7 Reflexión final del A1 y tarea</td><td>5 min</td><td>1–26</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Es un repaso: no volver a explicar todo. El alumno trabaja solo; el profesor corrige los errores que se repiten.</div>
<div class="box sand"><h4>LA HISTORIA HASTA AHORA</h4>Pedro ya sabe pedir en un restaurante (unidades 19–20), conoce su colonia y sabe llegar a los sitios (21–22), sabe manejar y cocinar (23), ha comido chapulines (24), habla de su carácter (25) y tiene planes con sus amigos (26). Antes de las vacaciones, Sofía lo entrevista para su blog.</div>
<div class="box"><h4>LOS 5 ERRORES QUE HAY QUE REVISAR</h4>1. <i>Quiero la</i> → <b>La quiero</b>. 2. <i>En mi calle tiene un banco</i> → <b>Hay un banco</b>. 3. <i>Yo sabo nadar</i> → <b>Yo sé nadar</b>. 4. <i>Tengo comido</i> → <b>He comido</b>. 5. <i>Voy viajar</i> → <b>Voy a viajar</b>.</div>
<div class="box"><h4>AUDIO</h4>Pista R3.1 Entrevista (lenta y natural) · Pista R3.2 Dictado de datos · Pista R3.3 Dos diálogos</div>""")

    # Página 2: escucha
    topics = [("la comida", True), ("la colonia", True), ("el transporte", True), ("las habilidades", True), ("la ropa", False), ("las experiencias", True), ("el carácter", True), ("los planes", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("En Brasil Pedro come huevos con frijoles.", "F: come pan con queso."), ("En la colonia de Pedro hay muchos cafés.", "V"), ("En su colonia hay una librería.", "F: no hay ninguna."),
          ("Pedro sabe cocinar.", "V"), ("Pedro sabe cantar muy bien.", "F: no sabe cantar."), ("Pedro ha comido chapulines.", "V"),
          ("Pedro es un poco impaciente.", "V"), ("En las vacaciones va a ir a Oaxaca.", "F: va a ir a Recife.")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: la entrevista", "10 min")}
<p>Antes de las vacaciones, Sofía entrevista a Pedro para su blog «Extranjeros en México».</p>
{audiocard(["R3.1 · SLOW", "R3.1 · NATURAL"])}
{sub("A", "Escucha. ¿De qué hablan? Marca (✓) siete temas. Hay un tema de más.", "3 min", "R3.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "R3.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Busca en la entrevista un ejemplo de…", "2 min")}
<table style="table-layout:fixed"><tr><td>una comida</td><td>{R("pan con queso · huevos con frijoles")}</td></tr><tr><td>hay / no hay</td><td>{R("Hay muchos cafés · No hay ninguna librería")}</td></tr>
<tr><td>una experiencia</td><td>{R("he comido chapulines · nunca he volado")}</td></tr><tr><td>un plan</td><td>{R("Voy a ir a Recife · voy a ver a mi familia")}</td></tr></table>""",
    18, """<p>A: tema de más = <span class="red">la ropa</span>. B: el alumno corrige en voz alta las frases falsas. C: si hace falta, el alumno puede leer la transcripción en la última página de la guía.</p>""")

    # Página 3: gramática 19-22
    def items(rows): return "".join(f'<li>{a} {A(x, "min-width:18mm")} {c}</li>' for a, x, c in rows)
    co = [("Tacos", "de", "pollo."), ("Café", "con", "leche."), ("Un jugo", "sin", "azúcar."), ("Empanadas", "de", "queso.")]
    pr = [("¿La sopa? Ahora", "la", "traigo."), ("¿El pollo?", "Lo", "traigo ya."), ("¿Las tortillas?", "Las", "traigo."), ("¿Los vasos?", "Los", "traigo.")]
    hy = [("¿Hay", "alguna", "farmacia por aquí?"), ("¿Hay", "algún", "banco?"), ("No, no hay", "ningún", "parque."), ("En mi calle", "hay", "muchos cafés.")]
    ind = [("Perdón, ¿cómo", "llego", "al museo?"), ("", "Siga", "derecho."), ("", "Gire", "a la izquierda."), ("El cine está", "al", "lado del banco.")]
    b.page(f"""{sec(3, "Gramática: unidades 19–22", "9 min")}
<div class="two"><div>{sub("A", "Unidad 19. de, con o sin.", "2 min")}<ol>{items(co)}</ol></div>
<div>{sub("B", "Unidad 20. lo, la, los o las.", "2 min")}<ol>{items(pr)}</ol></div></div>
{sub("C", "Unidad 21. alguna, algún, ningún o hay.", "2 min")}
<ol>{items(hy)}</ol>
{sub("D", "Unidad 22. Completa: llego, siga, gire o al.", "3 min")}
<ol>{items(ind)}</ol>""",
    22, """<ol><li>A: <i>con</i> = con algo, <i>sin</i> = sin algo, <i>de</i> = el tipo o el relleno. B: el pronombre va antes del verbo: <i>la traigo</i>.</li>
<li>C: <i>algún / ningún</i> con masculino, <i>alguna / ninguna</i> con femenino. D: <i>siga, gire, cruce</i> son formas de usted.</li></ol>""")

    # Página 4: gramática 23-26
    sp = [("Yo no", "sé", "cocinar."), ("¿Tú", "sabes", "tocar la guitarra?"), ("El sábado no", "puedo", "ir."), ("¿Usted", "puede", "venir el viernes?")]
    pp = [("He", "comido", "chapulines.", "comer"), ("¿Has", "visto", "el Zócalo?", "ver"), ("Nunca he", "volado", "en globo.", "volar"), ("Lucía ha", "ido", "a Oaxaca.", "ir")]
    ppl = [f'<li value="{i+1}">{a} {A(v, "min-width:20mm")} {c} <span class="small">({n})</span></li>' for i, (a, v, c, n) in enumerate(pp)]
    ir = [("Yo", "voy a", "viajar en enero."), ("¿Tú", "vas a", "venir a la fiesta?"), ("Javier", "va a", "manejar el domingo."), ("Nosotros", "vamos a", "cenar juntos.")]
    mk = [("Estoy paciente.", "Soy paciente."), ("Ella es trabajador.", "Ella es trabajadora."), ("Yo sabo nadar.", "Yo sé nadar."), ("Tengo ido a Oaxaca.", "He ido a Oaxaca.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Gramática: unidades 23–26", "9 min")}
<div class="two"><div>{sub("A", "Unidad 23. sé, sabes, puedo o puede.", "2 min")}<ol>{items(sp)}</ol></div>
<div>{sub("B", "Unidad 26. voy a, vas a, va a, vamos a.", "2 min")}<ol>{items(ir)}</ol></div></div>
{sub("C", "Unidad 24. Completa con el participio.", "3 min")}
{twocol(ppl, 3)}
{sub("D", "Unidades 23–25. Corrige los errores.", "2 min")}
<ol>{mkl}</ol>""",
    22, """<ol><li>A: <i>saber</i> = habilidad aprendida; <i>poder</i> = posibilidad o permiso. B: <i>ir + a + infinitivo</i>: la <i>a</i> no desaparece.</li>
<li>C: <i>-ar → -ado</i>, <i>-er / -ir → -ido</i>; <i>visto, hecho</i> son irregulares. D: <i>ser</i> para el carácter.</li></ol>""")

    # Página 5: vocabulario
    pl = [("Compro medicinas en la", "farmacia"), ("Compro pan en la", "panadería"), ("Compro libros en la", "librería"), ("Tomo el metro en la", "estación")]
    pll = "".join(f'<li>{a} {A(x, "min-width:28mm")}.</li>' for a, x in pl)
    rs = [("Comes la sopa con la", "cuchara"), ("Bebes agua en un", "vaso"), ("Al final pides la", "cuenta"), ("Algo dulce al final: el", "postre")]
    rsl = "".join(f'<li>{a} {A(x, "min-width:28mm")}.</li>' for a, x in rs)
    df = [("Trabaja en un hospital.", "la enfermera"), ("Escribe noticias.", "el periodista"), ("Cuida a los animales.", "la veterinaria"), ("Cocina en un restaurante.", "el chef"),
          ("Trabaja en el teatro.", "el actor"), ("Saca fotos.", "el fotógrafo")]
    dfl = [f'<li value="{i+1}">{a} {A(x, "min-width:30mm")}</li>' for i, (a, x) in enumerate(df)]
    od = [("el tenedor · la cuchara · el vaso · el puente", "el puente"), ("la iglesia · el museo · el queso · el cine", "el queso"), ("paciente · abogado · simpático · sociable", "abogado")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Vocabulario", "8 min")}
<div class="two"><div>{sub("A", "Unidades 21–22. ¿Dónde?", "2 min")}<ol>{pll}</ol></div>
<div>{sub("B", "Unidad 20. En el restaurante.", "2 min")}<ol>{rsl}</ol></div></div>
{sub("C", "Unidad 25. ¿Quién es?", "2 min")}
{twocol(dfl, 4)}
{sub("D", "Unidades 19–25. ¿Qué palabra es diferente?", "2 min")}
<ol>{odl}</ol>""",
    20, """<p>A y B: practicar al revés: el profesor dice el lugar o el objeto y el alumno hace una frase. D: preguntar por qué: <i>el puente no está en la mesa; el queso es comida; abogado es una profesión</i>.</p>""")

    # Página 6: pronunciación + español social
    da = ["$250", "2 cuadras", "viernes, 8:00", "en la esquina", "3 cafés", "metro, 9:00", "número 35", "julio"]
    dal = [f'<li value="{i+1}">{A(x, "min-width:40mm")}</li>' for i, x in enumerate(da)]
    d1 = [("A", "Buenas tardes. ¿La sopa de tomate o de verduras?", ""), ("B", "De tomate. Quiero la sin chile.", "La quiero"), ("B", "¿Me trae un copo de agua y una cuchara?", "vaso"),
          ("A", "Sí, ahora lo traigo (la cuchara).", "la"), ("B", "Muchas gracias. La conta, por favor.", "cuenta"), ("A", "Sí, señor. Son doscientos pesos.", ""),
          ("B", "¿Puedo a pagar con tarjeta?", "Puedo pagar")]
    d2 = [("A", "Pedro, ¿qué vas hacer el sábado?", "vas a hacer"), ("B", "Voy a ir en el mercado.", "al mercado"), ("A", "El domingo hay un concierto. ¿Has ido alguna vez?", ""),
          ("B", "No, nunca no he ido.", "nunca he ido"), ("A", "Pues vamos. Hay música para bailar. ¿Sabes bailar?", ""), ("B", "¡Claro! Yo sabo bailar muy bien.", "sé"),
          ("A", "¿Dónde combinamos?", "quedamos"), ("B", "En la estación, a las cinco.", "")]
    def dl(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Pronunciación y español social", "9 min")}
{audiocard(["R3.2", "R3.3"])}
{sub("A", "Unidades 19–26. Dictado. Escucha y escribe los datos: precios, lugares y horas.", "3 min", "R3.2")}
{twocol(dal, 5)}
{sub("B", "Unidades 19–26. Cada diálogo tiene cinco errores. Corrige. Después, escucha y comprueba.", "4 min", "R3.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Diálogo 1: en el restaurante (usted)</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Diálogo 2: entre amigos (tú)</b>{dl(d2)}</div></div>
{sub("C", "Haz los diálogos con el profesor. Después, cambia los datos: la comida, el plan, el lugar.", "2 min")}""",
    28, """<ol><li>A: hay una pausa después de cada frase. Aceptar cifras o letras. Después, el alumno dicta al profesor una hora y un precio.</li>
<li>B: cinco errores en cada diálogo. El audio tiene las versiones correctas. Revisar la <b>h</b> muda (<i>hay, he, hacer</i>).</li></ol>""")

    # Página 7: reflexión
    cd = [("19", "Puedo decir qué como y qué lleva un plato."), ("20", "Puedo pedir en un restaurante y pagar."), ("21", "Puedo describir mi colonia."),
          ("22", "Puedo preguntar y explicar cómo llegar."), ("23", "Puedo decir qué sé hacer y qué puedo hacer."), ("24", "Puedo hablar de experiencias."),
          ("25", "Puedo describir mi carácter."), ("26", "Puedo hacer planes e invitar.")]
    cdr = "".join(f"<tr><td><b>Unidad {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Reflexión final y tarea", "5 min")}
{sub("A", "¿Cómo vas? Marca una casilla en cada línea.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{cdr}</table>
<div class="box sand"><h4>¡FELICIDADES!</h4>Has terminado el nivel <b>A1 Esencial</b>. El siguiente paso es <b>A2 Puente</b>.</div>
{sub("B", "Mi objetivo para el A2. Escribe una frase con «Voy a…».", "1 min")}
<div class="wline"></div>
{sub("C", "Tarea", "2 min")}
<p><b>Mi año en español.</b> Escribe a Sofía (70–90 palabras): cómo es tu colonia · qué sabes hacer · una cosa que has hecho y una que no · qué vas a hacer en las vacaciones.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Celebrar el final del A1: preguntar al alumno qué puede hacer ahora que antes no podía. Mirar las líneas «Todavía no» y preparar actividades cortas de repaso antes de empezar el A2 Puente. Corregir la tarea con atención.</p>""")

    b.extra("Transcripciones", f"""
{sub("R3.1", "La entrevista (lenta y natural)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("R3.2", "Dictado (con una pausa después de cada frase)")}
<p>{" ".join(DICT)}</p>
{sub("R3.3", "Dos diálogos (versiones correctas)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 27 - Repaso 3")
