# Speak! Esencial A1 - Repaso 4 (Unidades 28-35), todo en español latinoamericano - built with the shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · REPASO 4", audio_json=os.path.join(HERE, "audio_es-a1-repaso-4.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photo memory: one photo per unit, in unit order (exception to the shuffle rule)
PHOTOS = [("A", "la cama", "Unidad 28"), ("B", "la llave", "Unidad 29"), ("C", "el avión", "Unidad 30"), ("D", "la cabeza", "Unidad 31"),
          ("E", "el pastel", "Unidad 32"), ("F", "el celular", "Unidad 33"), ("G", "la impresora", "Unidad 34"), ("H", "el aguacate", "Unidad 35")]
BANK = ["el aguacate", "el avión", "la cabeza", "la cama", "el celular", "la impresora", "la llave", "el pastel"]

_r = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-repaso-4"]
def lines(k):
    return [(n, t) for n, t in (x.split(": ", 1) for x in _r[k].split("\n"))]
SCRIPT, S13 = lines("R4.1 La cena"), lines("R4.3 Diálogos")
DICT = [x.split(": ", 1)[1] for x in _r["R4.2 Dictado"].split("\n")][1:]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec

    # Página 1: portada + memoria de fotos
    cover = cover_html(T, "NIVEL A1 · REPASO 4", "Repaso 4", "Unidades 28–35 · la casa · los viajes · la salud · el trabajo · el mercado",
                       [("PUEDES", "comprobar qué aprendiste en las unidades 28–35 y cerrar el nivel A1"),
                        ("LENGUA", "hay / está · quisiera · me duele(n) · el presente en plural · plural · el más … de"),
                        ("PRONUNCIACIÓN", "datos, fechas y horas · en el hotel y al teléfono")])
    b.page(f"""{sec(1, "Calentamiento: memoria de fotos", "5 min")}
{sub("A", "Una foto de cada unidad. Escribe la palabra. Después, di una frase con ella.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
<p class="small" style="margin-top:2mm"><b>Ejemplo:</b> la cama → <i>En mi recámara hay una cama grande.</i></p>""",
    22, """<p>Las fotos A–H vienen de las unidades 28–35, en orden (por eso no están mezcladas). Aceptar cualquier frase correcta: <i>Me duele la cabeza. El avión sale a las ocho.</i> Corregir los artículos y <i>hay / está</i>.</p>""", cover=cover)

    b.extra("Panorama del repaso · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Unidades</th><th>Página</th></tr>
<tr><td>1 Calentamiento: memoria de fotos</td><td>5 min</td><td>28–35</td><td>1</td></tr>
<tr><td>2 Escucha: una cena en casa de Pedro</td><td>10 min</td><td>28–35</td><td>2</td></tr>
<tr><td>3 Gramática: casa, hotel, viajes, salud, fechas</td><td>9 min</td><td>28–32</td><td>3</td></tr>
<tr><td>4 Gramática: el plural, esto / eso, el más</td><td>9 min</td><td>33–35</td><td>4</td></tr>
<tr><td>5 Vocabulario</td><td>8 min</td><td>28–35</td><td>5</td></tr>
<tr><td>6 Pronunciación y español social</td><td>9 min</td><td>28–35</td><td>6</td></tr>
<tr><td>7 Reflexión, cierre del A1 y tarea</td><td>5 min</td><td>28–35</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Es un repaso: no volver a explicar todo. El alumno trabaja solo; el profesor corrige los errores que se repiten.</div>
<div class="box sand"><h4>LA HISTORIA HASTA AHORA</h4>Pedro describe su departamento (28), reserva un hotel (29), viaja a Oaxaca (30), va a la farmacia (31), celebra el cumpleaños de Lucía (32), habla por teléfono (33), cuenta su día en la oficina (34) y va al tianguis con Doña Carmen (35). Ahora invita a sus amigos a cenar.</div>
<div class="box"><h4>LOS 5 ERRORES QUE HAY QUE REVISAR</h4>1. <i>En la sala está un sofá</i> → <b>Hay un sofá</b>. 2. <i>Me duele los pies</i> → <b>Me duelen los pies</b>. 3. <i>Nosotros son</i> → <b>Nosotros somos</b>. 4. <i>Dos limóns</i> → <b>Dos limones</b>. 5. <i>El más grande en la colonia</i> → <b>El más grande de la colonia</b>.</div>
<div class="box"><h4>AUDIO</h4>Pista R4.1 La cena (lenta y natural) · Pista R4.2 Dictado de datos · Pista R4.3 Dos diálogos</div>""")

    # Página 2: escucha
    topics = [("la casa", True), ("el mercado", True), ("el trabajo", True), ("la salud", True), ("la ropa", False), ("los viajes", True), ("el hotel", True), ("los cumpleaños", True)]
    tl = " &nbsp; ".join(f"{'☒' if (T and ok) else '☐'} {t}" for t, ok in topics)
    tf = [("En el departamento de Pedro hay balcón.", "F: no hay balcón."), ("Las fresas son del tianguis.", "V"), ("Doña Carmen y Pedro van al tianguis los domingos.", "F: van los sábados."),
          ("Los viernes Lucía trabaja mucho.", "V"), ("A Javier le duelen los pies.", "F: le duele la cabeza."), ("Javier va a Oaxaca en avión.", "F: va en autobús."),
          ("La reservación del hotel es para dos noches.", "V"), ("El cumpleaños de Pedro es el tres de agosto.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: una cena en casa de Pedro", "10 min")}
<p>Pedro invita a Lucía, a Javier y a Doña Carmen a cenar en su departamento.</p>
{audiocard(["R4.1 · SLOW", "R4.1 · NATURAL"])}
{sub("A", "Escucha. ¿De qué hablan? Marca (✓) siete temas. Hay un tema de más.", "3 min", "R4.1 · SLOW")}
<div class="bank" style="background:#fff;line-height:1.7">{tl}</div>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "R4.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "Busca en la cena un ejemplo de…", "2 min")}
<table style="table-layout:fixed"><tr><td>hay / no hay</td><td>{R("Hay una sala · No hay balcón")}</td></tr><tr><td>nosotros</td><td>{R("vamos · compramos · tenemos · salimos")}</td></tr>
<tr><td>una comida en plural</td><td>{R("tacos · fresas · frutas · verduras")}</td></tr><tr><td>el / las más…</td><td>{R("las más dulces del tianguis · el hotel más bonito")}</td></tr></table>""",
    18, """<p>A: tema de más = <span class="red">la ropa</span>. B: el alumno corrige en voz alta las frases falsas. C: si hace falta, el alumno puede leer la transcripción en la última página de la guía.</p>""")

    # Página 3: gramática 28-32
    def items(rows): return "".join(f'<li>{a} {A(x, "min-width:18mm")} {c}</li>' for a, x, c in rows)
    hy = [("En la sala", "hay", "un sofá."), ("La tele", "está", "sobre la mesa."), ("¿Dónde", "están", "mis llaves?"), ("¿", "Hay", "balcón?")]
    ho = [("", "Quisiera", "reservar una habitación."), ("¿", "Puedo", "pedir otra toalla?"), ("¿A qué hora", "sale", "el autobús?"), ("Voy", "en", "autobús.")]
    du = [("Me", "duele", "la garganta."), ("Me", "duelen", "los pies."), ("", "Tengo", "fiebre."), ("¿Qué le", "duele", "?")]
    fe = [("¿Cuándo", "es", "tu cumpleaños?"), ("Es el veinte", "de", "mayo."), ("¿Cuántos años", "cumples", "?"), ("¡", "Feliz", "cumpleaños!")]
    b.page(f"""{sec(3, "Gramática: unidades 28–32", "9 min")}
<div class="two"><div>{sub("A", "Unidad 28. hay, está o están.", "2 min")}<ol>{items(hy)}</ol></div>
<div>{sub("B", "Unidades 29–30. Quisiera, puedo, sale o en.", "2 min")}<ol>{items(ho)}</ol></div></div>
<div class="two"><div>{sub("C", "Unidad 31. duele, duelen o tengo.", "2 min")}<ol>{items(du)}</ol></div>
<div>{sub("D", "Unidad 32. es, de, cumples o feliz.", "2 min")}<ol>{items(fe)}</ol></div></div>""",
    22, """<ol><li>A: <i>hay</i> + un / una; <i>está / están</i> + el / la / los / las / mis. B: <i>quisiera</i> y <i>puedo</i> + infinitivo, sin <i>a</i>.</li>
<li>C: <i>duele</i> con singular, <i>duelen</i> con plural. D: <i>el</i> + número + <i>de</i> + mes.</li></ol>""")

    # Página 4: gramática 33-35
    ve = [("Nosotros", "somos", "tres.", "ser"), ("¿Dónde", "están", "ustedes?", "estar"), ("Ellos", "tienen", "hambre.", "tener"), ("Nosotros", "vamos", "al cine.", "ir")]
    rg = [("Nosotros", "comemos", "en la fonda.", "comer"), ("Ellos", "trabajan", "mucho.", "trabajar"), ("Ustedes", "escriben", "correos.", "escribir"), ("Nosotros", "nos levantamos", "temprano.", "levantarse")]
    def vl(rows): return "".join(f'<li>{a} {A(x, "min-width:24mm")} {c} <span class="small">({n})</span></li>' for a, x, c, n in rows)
    pls = [("un limón → dos", "limones"), ("una flor → dos", "flores"), ("un lápiz → dos", "lápices"), ("una fresa → dos", "fresas")]
    pll = "".join(f'<li value="{i+1}">{a} {A(x, "min-width:24mm")}</li>' for i, (a, x) in enumerate(pls))
    mk = [("Nosotros son de Brasil.", "Nosotros somos de Brasil."), ("¿Qué es eso? (en tu mano)", "¿Qué es esto?"), ("Es el más grande en la colonia.", "Es el más grande de la colonia."), ("Ellos va al tianguis.", "Ellos van al tianguis.")]
    mkl = "".join(f"<li>{a} {R('→ ' + c)}</li>" for a, c in mk)
    b.page(f"""{sec(4, "Gramática: unidades 33–35", "9 min")}
<div class="two"><div>{sub("A", "Unidad 33. ser, estar, tener, ir.", "2 min")}<ol>{vl(ve)}</ol></div>
<div>{sub("B", "Unidad 34. El presente en plural.", "2 min")}<ol>{vl(rg)}</ol></div></div>
{sub("C", "Unidad 35. Escribe el plural.", "2 min")}
{twocol(pll, 4)}
{sub("D", "Unidades 33–35. Corrige los errores.", "3 min")}
<ol>{mkl}</ol>""",
    22, """<ol><li>A y B: <i>nosotros</i> termina en <i>-mos</i>; <i>ustedes</i> y <i>ellos</i> terminan en <i>-n</i>. C: vocal + <i>-s</i>; consonante + <i>-es</i>; <i>z → ces</i>. <i>Limón</i> pierde el acento en <i>limones</i>.</li>
<li>D: <i>esto</i> = cerca de mí; <i>eso</i> = cerca de ti. El superlativo usa <i>de</i>.</li></ol>""")

    # Página 5: vocabulario
    ca = [("Duermes en la", "cama"), ("Cocinas en la", "estufa"), ("La leche está en el", "refrigerador"), ("La ropa está en el", "clóset")]
    vj = [("Abres la puerta con la", "llave"), ("Pones la ropa en la", "maleta"), ("Para viajar, compras un", "boleto"), ("El avión sale del", "aeropuerto")]
    def fl(rows): return "".join(f'<li>{a} {A(x, "min-width:28mm")}.</li>' for a, x in rows)
    cp = [("Ves con los", "ojos"), ("Comes con la", "boca"), ("Escribes con la", "mano"), ("Caminas con los", "pies")]
    cpl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")}.</li>' for i, (a, x) in enumerate(cp)]
    od = [("el pastel · las velas · el regalo · la rodilla", "la rodilla"), ("la impresora · la carpeta · el barco · el escritorio", "el barco"), ("el mango · la piña · la fresa · la cebolla", "la cebolla")]
    odl = "".join(f"<li>{a} {R('→ ' + x)}</li>" for a, x in od)
    b.page(f"""{sec(5, "Vocabulario", "8 min")}
<div class="two"><div>{sub("A", "Unidad 28. En casa.", "2 min")}<ol>{fl(ca)}</ol></div>
<div>{sub("B", "Unidades 29–30. De viaje.", "2 min")}<ol>{fl(vj)}</ol></div></div>
{sub("C", "Unidad 31. El cuerpo.", "2 min")}
{twocol(cpl, 2)}
{sub("D", "Unidades 31–35. ¿Qué palabra es diferente?", "2 min")}
<ol>{odl}</ol>""",
    20, """<p>A, B y C: practicar al revés: el profesor dice la palabra y el alumno hace una frase. D: preguntar por qué: <i>la rodilla es parte del cuerpo; el barco es un transporte; la cebolla es una verdura</i>.</p>""")

    # Página 6: pronunciación + español social
    da = ["28", "de 7 a 10", "8:00", "3 de agosto", "$80", "4 aguacates, 6 limones", "8:30", "debajo del periódico"]
    dal = [f'<li value="{i+1}">{A(x, "min-width:40mm")}</li>' for i, x in enumerate(da)]
    d1 = [("A", "Hotel Colonial, buenas tardes.", ""), ("B", "Quisiera reservar un habitación", "una"), ("B", "para dos noche.", "noches"),
          ("A", "Claro. ¿A nombre de quién?", ""), ("B", "De Pedro Almeida. ¿Hay elevador?", ""), ("A", "Sí, hay al lado de la escalera.", "está"),
          ("B", "¿A qué hora está el desayuno?", "es"), ("A", "De siete a diez.", ""), ("B", "¿Puedo a pedir dos toallas?", "Puedo pedir")]
    d1[4] = ("B", "A nombre de Pedro Almeida. ¿Hay elevador?", "")
    d2 = [("A", "¿Bueno?", ""), ("B", "Hola, Lucía. Estoy Pedro.", "Soy"), ("B", "¿Dónde son?", "están"), ("A", "Estamos en el tianguis.", ""),
          ("B", "¿Qué compran?", ""), ("A", "Compramos mangos y limóns.", "limones"), ("B", "¿Cómo está Javier?", ""), ("A", "No muy bien. Le duele los pies.", "duelen"),
          ("B", "Los mangos de ese tianguis son los más ricos en la colonia.", "de la colonia")]
    def dl(rows): return "".join(f"<div><b>{n}:</b> {t} {R('→ ' + c) if c else ''}</div>" for n, t, c in rows)
    b.page(f"""{sec(6, "Pronunciación y español social", "9 min")}
{audiocard(["R4.2", "R4.3"])}
{sub("A", "Unidades 28–35. Dictado. Escucha y escribe los datos: números, horas y lugares.", "3 min", "R4.2")}
{twocol(dal, 5)}
{sub("B", "Unidades 28–35. Cada diálogo tiene cinco errores. Corrige. Después, escucha y comprueba.", "4 min", "R4.3")}
<div class="two"><div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Diálogo 1: en el hotel (usted)</b>{dl(d1)}</div>
<div class="msg" style="max-width:none;padding:2mm 3mm;line-height:1.5"><b style="color:{TEAL}">Diálogo 2: al teléfono (tú)</b>{dl(d2)}</div></div>
{sub("C", "Haz los diálogos con el profesor. Después, cambia los datos: las noches, el lugar, las frutas.", "2 min")}""",
    28, """<ol><li>A: hay una pausa después de cada frase. Aceptar cifras o letras. Después, el alumno dicta al profesor una fecha y una hora.</li>
<li>B: cinco errores en cada diálogo. El audio tiene las versiones correctas. Revisar la <b>h</b> muda (<i>hay, hotel, habitación, hora</i>).</li></ol>""")

    # Página 7: reflexión y cierre del A1
    cd = [("28", "Puedo describir mi casa."), ("29", "Puedo reservar y pedir cosas en un hotel."), ("30", "Puedo comprar un boleto y preguntar horarios."),
          ("31", "Puedo decir qué me duele."), ("32", "Puedo decir fechas y felicitar."), ("33", "Puedo hablar por teléfono."),
          ("34", "Puedo contar un día de trabajo."), ("35", "Puedo comprar en un mercado y comparar.")]
    cdr = "".join(f"<tr><td><b>Unidad {u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in cd)
    b.page(f"""{sec(7, "Reflexión y tarea", "5 min")}
{sub("A", "¿Cómo vas? Marca una casilla en cada línea.", "2 min")}
<table class="ck"><tr><th style="width:17mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{cdr}</table>
<div class="box sand" style="margin:2mm 0"><h4>¡FELICIDADES!</h4>Terminaste el nivel A1. Ya puedes presentarte, comprar, pedir en un restaurante, moverte por la ciudad, viajar y hablar de tu casa, tu salud, tu trabajo y tus planes. Ahora empieza <b>Speak! Puente (A2)</b>.</div>
{sub("B", "Tarea", "3 min")}
<p><b>Mi vida en español.</b> Escribe a Pedro (70–90 palabras): cómo es tu casa · qué hacen tú y tus colegas · qué compras en el mercado · cuándo es tu cumpleaños.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Mirar las líneas «Todavía no» y preparar actividades cortas de repaso. Felicitar al alumno: es el final del A1. Preguntar: <i>¿Qué puedes hacer ahora en español?</i> Corregir la tarea con atención antes de empezar el A2.</p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista R4.1 · La cena (lenta y natural)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista R4.2 · Dictado (con una pausa después de cada frase)")}
<p>{" ".join(DICT)}</p>
{sub("C", "Pista R4.3 · Dos diálogos (versiones correctas)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 36 - Repaso 4")
