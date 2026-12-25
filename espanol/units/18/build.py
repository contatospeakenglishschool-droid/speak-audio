# Speak! Esencial A1 - Repaso 2 (Unidades 10-17), todo en español latinoamericano - built with the shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · REPASO 2", audio_json=os.path.join(HERE, "audio_es-a1-repaso-2.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photo memory: one photo per unit, in unit order (exception to the shuffle rule)
PHOTOS = [("A", "hace calor", "Unidad 10"), ("B", "la chamarra", "Unidad 11"), ("C", "la mochila", "Unidad 12"), ("D", "la familia", "Unidad 13"),
          ("E", "la barba", "Unidad 14"), ("F", "cocinar", "Unidad 15"), ("G", "ducharse", "Unidad 16"), ("H", "ir al gimnasio", "Unidad 17")]
BANK = ["la barba", "la chamarra", "cocinar", "ducharse", "la familia", "hace calor", "ir al gimnasio", "la mochila"]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-repaso-2"]
def lines(k):
    return [(n, t) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R2.1 Entrevista"), lines("R2.3 Diálogos")
DICT = [x.split(": ", 1)[1] for x in _r["R2.2 Dictado"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec

    # Página 1: portada + memoria de fotos
    cover = cover_html(T, "NIVEL A1 · REPASO 2", "Repaso 2", "Unidades 10–17 · el tiempo · de compras · la familia · la rutina",
                       [("PUEDES", "comprobar qué aprendiste en las unidades 10–17 y decidir qué repasar"),
                        ("LENGUA", "hace / está · este / ese · mi, tu, su · me gusta(n) · me levanto · voy, hago, puedo"),
                        ("PRONUNCIACIÓN", "horas y precios · en la casa y entre hermanos")])
    b.page(f"""{sec(1, "Calentamiento: memoria de fotos", "5 min")}
{sub("A", "Una foto de cada unidad. Escribe la palabra o la expresión. Después, di una frase con ella.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Ejemplo:</b> hace calor → <i>En mi ciudad hace calor en enero.</i></p>""",
    22, """<p>Las fotos A–H vienen de las unidades 10–17, en orden (por eso no están mezcladas). Aceptar cualquier frase correcta: <i>Hoy hace calor. Mi chamarra es negra. Llevo una mochila. Mi familia es grande. Mi papá tiene barba. Me gusta cocinar. Me ducho por la mañana. Voy al gimnasio dos veces por semana.</i> Corregir los artículos, <i>gusta / gustan</i> y el pronombre reflexivo.</p>""", cover=cover)

    b.extra("Panorama del repaso · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Unidades</th><th>Página</th></tr>
<tr><td>1 Calentamiento: memoria de fotos</td><td>5 min</td><td>10–17</td><td>1</td></tr>
<tr><td>2 Escucha: la segunda entrevista de Sofía</td><td>10 min</td><td>10–17</td><td>2</td></tr>
<tr><td>3 Gramática: el tiempo, este / ese, los posesivos, precios</td><td>9 min</td><td>10–13</td><td>3</td></tr>
<tr><td>4 Gramática: describir, gustar, la rutina y los hábitos</td><td>9 min</td><td>14–17</td><td>4</td></tr>
<tr><td>5 Vocabulario</td><td>8 min</td><td>10–17</td><td>5</td></tr>
<tr><td>6 Pronunciación y español social</td><td>9 min</td><td>10–17</td><td>6</td></tr>
<tr><td>7 Reflexión y tarea</td><td>5 min</td><td>10–17</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Es un repaso: no volver a explicar todo. El alumno trabaja solo; el profesor corrige los errores que se repiten.</div>
<div class="box sand"><h4>LA HISTORIA HASTA AHORA</h4>Pedro ya conoce el frío de diciembre en México (unidad 10), compró una chamarra (11), una mochila y un regalo para Javier (12), conoció a la familia de Lucía (13) y al señor Ramírez (14), y habla de sus gustos (15), su rutina (16) y sus hábitos (17). Sofía lo entrevista otra vez para su blog.</div>
<div class="box"><h4>LOS 5 ERRORES QUE HAY QUE REVISAR</h4>1. <i>Está mucho frío</i> → <b>Hace mucho frío</b>. 2. <i>Tengo de comprar</i> → <b>Tengo que comprar</b>. 3. <i>Me gusta los tacos</i> → <b>Me gustan los tacos</b>. 4. <i>Levanto a las siete</i> → <b>Me levanto</b>. 5. <i>Yo podo / salo</i> → <b>puedo / salgo</b>.</div>
<div class="box"><h4>AUDIO</h4>Pista R2.1 Entrevista (lenta y natural) · Pista R2.2 Dictado de horas, precios y datos · Pista R2.3 Dos diálogos</div>""")

    # Página 2: escucha
    topics = [("el tiempo", True), ("la ropa", True), ("la familia", True), ("una persona de la oficina", True), ("las vacaciones", False), ("los gustos", True), ("la rutina", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("En Recife hace frío.", "F: hace mucho calor."), ("Pedro tiene una chamarra azul.", "V"), ("Ana, la hermana de Pedro, es alta.", "F: es baja."),
          ("El señor Ramírez lleva lentes.", "V"), ("A Pedro le gusta correr.", "F: no le gusta."), ("Pedro se levanta a las seis y media.", "V"),
          ("Pedro va al gimnasio tres veces por semana.", "F: dos veces."), ("Los sábados Pedro juega fútbol.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: la entrevista", "10 min")}
<p>Sofía escribe otra vez en su blog «Extranjeros en México». Entrevista a Pedro.</p>
{audiocard(["R2.1 · SLOW", "R2.1 · NATURAL"])}
{sub("A", "Escucha. ¿De qué hablan? Marca (✓) seis temas. Hay un tema de más.", "3 min", "R2.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "R2.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Busca en la entrevista un ejemplo de…", "2 min")}
<table style="table-layout:fixed"><tr><td>el tiempo</td><td>{R("En diciembre hace frío · hace mucho calor")}</td></tr><tr><td>un posesivo (mi, tu)</td><td>{R("tu familia · mis padres")}</td></tr>
<tr><td>me gusta / me encanta</td><td>{R("Me gusta cocinar · me encanta bailar")}</td></tr><tr><td>una frecuencia</td><td>{R("dos veces por semana · los viernes")}</td></tr></table>""",
    18, """<p>A: tema de más = <span class="red">las vacaciones</span>. B: el alumno corrige en voz alta las frases falsas. C: si hace falta, el alumno puede leer la transcripción en la última página de la guía.</p>""")

    # Página 3: gramática 10-13
    wx = [("En Recife", "hace", "mucho calor."), ("Hoy", "está", "nublado."), ("En las montañas", "hace", "viento."), ("Hace", "mucho", "frío."), ("Las playas son", "muy", "bonitas.")]
    wxl = "".join(f'<li>{a} {A(x, "min-width:16mm")} {c}</li>' for a, x, c in wx)
    dm = [("el reloj", "este", "ese"), ("la gorra", "esta", "esa"), ("los zapatos", "estos", "esos"), ("las playeras", "estas", "esas")]
    dmr = "".join(f"<tr><td>{n}</td><td>{A(x, 'min-width:18mm')}</td><td>{A(y, 'min-width:18mm')}</td></tr>" for n, x, y in dm)
    po = [("Yo tengo una hermana.", "Mi", "hermana se llama Ana."), ("Tú tienes un reloj.", "Tu", "reloj es bonito."), ("Lucía tiene dos padres.", "Sus", "padres son amables."),
          ("Nosotros tenemos una abuela.", "Nuestra", "abuela es divertida.")]
    pol = "".join(f'<li>{a} {A(x, "min-width:18mm")} {c}</li>' for a, x, c in po)
    vb = [("¿Cuánto", "cuesta", "la bolsa?", "costar"), ("¿Cuánto", "cuestan", "los zapatos?", "costar"), ("¿Cuál", "prefieres", "tú?", "preferir"), ("Yo", "tengo", "que comprar un regalo.", "tener")]
    vbl = [f'<li value="{i+1}">{a} {A(v, "min-width:18mm")} {c} <span class="small">({n})</span></li>' for i, (a, v, c, n) in enumerate(vb)]
    b.page(f"""{sec(3, "Gramática: unidades 10–13", "9 min")}
<div class="two"><div>{sub("A", "Unidad 10. hace, está, muy o mucho.", "2 min")}<ol>{wxl}</ol></div>
<div>{sub("B", "Unidad 12. Completa la tabla.", "3 min")}
<table style="margin:0"><tr><th></th><th>(aquí)</th><th>(allí)</th></tr>{dmr}</table></div></div>
{sub("C", "Unidad 13. mi, tu, sus o nuestra.", "2 min")}
<ol>{pol}</ol>
{sub("D", "Unidades 11–12. Completa con el verbo.", "2 min")}
{twocol(vbl, 2)}""",
    26, """<ol><li>A: <i>hace</i> + calor, frío, viento, sol; <i>está</i> + nublado; <i>muy</i> + adjetivo; <i>mucho / mucha</i> + sustantivo.</li>
<li>B: señalar objetos reales cerca y lejos. C: <i>sus</i> va en plural porque <i>padres</i> es plural. D: <i>costar</i> y <i>preferir</i> cambian la vocal: <i>cuesta, prefieres</i>.</li></ol>""")

    # Página 4: gramática 14-17
    gs = [("A mí", "me gustan", "las series."), ("A Paco", "le gusta", "el café."), ("¿A ti", "te gusta", "bailar?"), ("No me gusta correr. — A mí", "tampoco", ".")]
    gsl = "".join(f'<li>{a} {A(x, "min-width:22mm")} {c}</li>' for a, x, c in gs)
    ds = [("El señor Ramírez", "es", "alto."), ("Él", "tiene", "barba."), ("También", "lleva", "lentes."), ("Ana", "tiene", "el pelo rizado.")]
    dsl = "".join(f'<li>{a} {A(x, "min-width:16mm")} {c}</li>' for a, x, c in ds)
    rt = [("Yo", "me levanto", "temprano.", "levantarse"), ("Pedro", "se acuesta", "a la una.", "acostarse"), ("Yo", "voy", "al gimnasio.", "ir"), ("Yo", "hago", "la comida.", "hacer"),
          ("Yo", "salgo", "con amigos.", "salir"), ("¿Tú", "puedes", "venir?", "poder"), ("Yo", "juego", "fútbol.", "jugar"), ("Lucía", "prefiere", "el yoga.", "preferir")]
    rtl = [f'<li value="{i+1}">{a} {A(v, "min-width:20mm")} {c} <span class="small">({n})</span></li>' for i, (a, v, c, n) in enumerate(rt)]
    mk = [("Me gusta los tacos.", "Me gustan los tacos."), ("Levanto a las siete.", "Me levanto a las siete."), ("Siempre yo no salgo.", "Nunca salgo."), ("Tengo de trabajar.", "Tengo que trabajar.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Gramática: unidades 14–17", "9 min")}
<div class="two"><div>{sub("A", "Unidad 15. Completa.", "2 min")}<ol>{gsl}</ol></div>
<div>{sub("B", "Unidad 14. es, tiene o lleva.", "2 min")}<ol>{dsl}</ol></div></div>
{sub("C", "Unidades 16–17. Completa con el verbo.", "3 min")}
{twocol(rtl, 4)}
{sub("D", "Unidades 12–17. Corrige los errores.", "2 min")}
<ol>{mkl}</ol>""",
    22, """<ol><li>A: <i>gusta</i> + singular o infinitivo; <i>gustan</i> + plural. B: <i>es</i> + adjetivo, <i>tiene</i> + partes del cuerpo, <i>lleva</i> + lentes o ropa.</li>
<li>C: revisar <i>voy, hago, salgo</i> y los cambios <i>o → ue</i> (<i>puedes, se acuesta</i>), <i>u → ue</i> (<i>juego</i>), <i>e → ie</i> (<i>prefiere</i>). D: en la frase 3, <i>nunca</i> sustituye a <i>siempre … no</i>.</li></ol>""")

    # Página 5: vocabulario
    we = [("Estamos a 35 grados.", "Hace calor."), ("Necesito un paraguas.", "Llueve."), ("La montaña está blanca.", "Nieva."), ("El cielo está gris.", "Está nublado.")]
    wel = "".join(f'<li>{a} → {A(x, "min-width:28mm")}</li>' for a, x in we)
    nm = [(150, "ciento cincuenta"), (320, "trescientos veinte"), (500, "quinientos"), (850, "ochocientos cincuenta"), (1000, "mil")]
    nml = "".join(f'<td style="width:20%;text-align:center"><b>${n}</b><br>{A(w, "min-width:24mm")}</td>' for n, w in nm)
    df = [("La mamá de mi mamá.", "la abuela"), ("Los hijos de mis hijos.", "los nietos"), ("Pelo entre la nariz y la boca.", "el bigote"), ("La usas en la cabeza.", "la gorra"),
          ("La primera comida del día.", "el desayuno"), ("La comida de la noche.", "la cena")]
    dfl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")}</li>' for i, (a, x) in enumerate(df)]
    od = [("la camisa · la falda · el vestido · el reloj", "el reloj"), ("alto · rubio · simpático · moreno", "simpático"), ("siempre · a veces · temprano · nunca", "temprano")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Vocabulario", "8 min")}
{sub("A", "Unidad 10. ¿Qué tiempo hace?", "2 min")}<ol>{wel}</ol>
{sub("B", "Unidad 11. Escribe los precios.", "2 min")}
<table class="ck"><tr>{nml}</tr></table>
{sub("C", "Unidades 12–16. ¿Qué es? ¿Quién es?", "2 min")}
{twocol(dfl, 3)}
{sub("D", "Unidades 11–17. ¿Qué palabra es diferente?", "2 min")}
<ol>{odl}</ol>""",
    20, """<p>A: practicar al revés: el profesor dice el tiempo y el alumno dice qué ropa lleva. D: preguntar por qué: <i>el reloj no es ropa; simpático es carácter; temprano no es una frecuencia</i>.</p>""")

    # Página 6: pronunciación + español social
    da = ["6:30", "$850", "lunes y jueves", "28 grados", "10:30", "$500", "sábados, 9:00", "80 años"]
    dal = [f'<li value="{i+1}">{A(x, "min-width:40mm")}</li>' for i, x in enumerate(da)]
    d1 = [("A", "Buenos días, doña Carmen. ¡Está mucho frío!", "Hace"), ("B", "Sí, estamos a ocho grados. ¿Usted sale ahora?", ""), ("A", "Sí. Tengo de comprar un regalo.", "Tengo que"),
          ("B", "¿Un regalo para tu hermana?", "su"), ("A", "Sí, para Ana. Le gusta los libros.", "gustan"), ("B", "¡Qué bien! ¿Usted puede comer con nosotros el domingo?", ""), ("A", "Sí, claro que podo.", "puedo")]
    d2 = [("A", "Javier, ¿a qué hora levantas los sábados?", "te levantas"), ("B", "Me levanto a las nueve. Desayuno y después salo en bicicleta.", "salgo"),
          ("A", "¿Quieres ir de compras? Me gusta esos zapatos.", "gustan"), ("B", "¿Cuál zapatos?", "Qué"), ("A", "Esos, los negros. Cuesta quinientos pesos.", "Cuestan"),
          ("B", "Son muy bonitos. ¿Y por la tarde?", ""), ("A", "Por la tarde veo la tele.", "")]
    def dl(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Pronunciación y español social", "9 min")}
{audiocard(["R2.2", "R2.3"])}
{sub("A", "Unidades 10–17. Dictado. Escucha y escribe las horas, los precios y los datos.", "3 min", "R2.2")}
{twocol(dal, 4)}
{sub("B", "Unidades 10–17. Cada diálogo tiene cinco errores. Corrige. Después, escucha y comprueba.", "4 min", "R2.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Diálogo 1: en la casa (usted)</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Diálogo 2: entre hermanos (tú)</b>{dl(d2)}</div></div>
{sub("C", "Haz los diálogos con el profesor. Después, cambia los datos: el tiempo, el regalo, tu sábado.", "2 min")}""",
    28, """<ol><li>A: hay una pausa después de cada frase. Aceptar cifras o letras. Después, el alumno dicta al profesor una hora y un precio.</li>
<li>B: cinco errores en cada diálogo. El audio tiene las versiones correctas. Revisar la <b>h</b> muda (<i>hace, hora, hermana</i>).</li></ol>""")

    # Página 7: reflexión
    cd = [("10", "Puedo hablar del tiempo y del clima."), ("11", "Puedo comprar ropa y preguntar el precio."), ("12", "Puedo elegir cosas y decir lo que tengo que hacer."),
          ("13", "Puedo presentar a mi familia."), ("14", "Puedo describir a una persona."), ("15", "Puedo decir lo que me gusta y reaccionar."),
          ("16", "Puedo contar mi rutina y decir la hora."), ("17", "Puedo decir con qué frecuencia hago las cosas.")]
    cdr = "".join(f"<tr><td><b>Unidad {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Reflexión y tarea", "5 min")}
{sub("A", "¿Cómo vas? Marca una casilla en cada línea.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{cdr}</table>
{sub("B", "Mis objetivos. ¿Qué quieres repasar? Escribe dos cosas.", "2 min")}
<div class="wline"></div><div class="wline"></div>
{sub("C", "Tarea", "1 min")}
<p><b>Un día en mi vida, para el blog de Sofía.</b> Escribe a Sofía (60–80 palabras):</p>
<ol><li>qué tiempo hace en tu ciudad;</li><li>cómo es una persona de tu familia;</li><li>a qué hora te levantas y qué haces en un día normal;</li><li>qué te gusta hacer y con qué frecuencia.</li></ol>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Mirar las líneas «Todavía no» y preparar dos actividades cortas de repaso para las próximas clases. La tarea usa la gramática de las unidades 10–17: corregirla con atención y compararla con la tarea del Repaso 1. Después viene el Bloque 3 (Unidad 19).</p>""")

    b.extra("Transcripciones", f"""
{sub("R2.1", "La entrevista (lenta y natural)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("R2.2", "Dictado (con una pausa después de cada frase)")}
<p>{" ".join(DICT)}</p>
{sub("R2.3", "Dos diálogos (versiones correctas)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 18 - Repaso 2")
