# Speak! Esencial A1 - Unidad 32 "¡Feliz cumpleaños!" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (bloque 4 del A1): meses, fechas y celebraciones; ¿cuándo es?; cumplir años
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 32", audio_json=os.path.join(HERE, "audio_es-a1-unidad-32.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "las velas", "velas"), ("B", "los globos", "globos"), ("C", "el regalo", "regalo"), ("D", "el calendario", "calendario"),
          ("E", "las flores", "flores"), ("F", "la tarjeta", "tarjeta"), ("G", "la fiesta", "fiesta"), ("H", "el pastel", "pastel")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-32"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("32.1 Diálogo")
S192 = [t for _, t in lines("32.2 Repite palabras")]
S193 = [t for _, t in lines("32.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 32", "¡Feliz cumpleaños!", "Fechas y celebraciones",
                       [("PUEDES", "decir fechas, preguntar un cumpleaños y felicitar"),
                        ("LENGUA", "¿cuándo es? · el … de … · cumplir años"),
                        ("PRONUNCIACIÓN", "ñ · j · z")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}<br>{A("", "min-width:36mm")}</td>' for x in ["Para regalar", "Para la fiesta", "Para saber la fecha"])
    b.page(f"""{sec(1, "Calentamiento: la fiesta", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "32.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe las palabras en su lugar.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 32.2. En México, <i>pastel</i>; en otros países, <i>torta</i>.</li>
<li>B: Posibles respuestas: <span class="red">para regalar: el regalo, las flores, la tarjeta · para la fiesta: el pastel, las velas, los globos, la fiesta · para saber la fecha: el calendario</span>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 palabras de fiesta con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>El cumpleaños de Lucía</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>meses y fechas</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ñ · j · z</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>fechas y felicitaciones</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Cumpleaños y fiestas</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Los <b>meses</b>, la fecha (<b>el veinte de mayo</b>) y <b>cumplir años</b>. Repasar antes los números hasta 31.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro pregunta a Javier cuándo es el cumpleaños de Lucía. Javier prepara una fiesta en el café de Paco y Pedro felicita a Lucía.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>No dia vinte</i> → <b>el veinte</b> (sin <i>en</i>). <i>Vou fazer 30 anos</i> → <b>Voy a cumplir 30 años</b>. <i>Bolo</i> → <b>pastel</b>. <i>Parabéns</i> → <b>¡Feliz cumpleaños!</b> / <b>¡Felicidades!</b> Los meses van con minúscula.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se canta <b>«Las mañanitas»</b>. Fechas importantes: el 16 de septiembre (Independencia) y el 2 de noviembre (Día de Muertos).</div>
<div class="box"><h4>AUDIO</h4>Pista 32.1 Tres diálogos (lento y natural) · Pista 32.2 Palabras · Pista 32.3 Frases y meses</div>""")

    # Página 2
    gr = [("1", "El cumpleaños de Lucía es el … de mayo.", ["dos", "veinte"], "veinte"), ("2", "La fiesta es a las …", ["siete", "ocho"], "siete"), ("3", "El cumpleaños de Pedro es en …", ["abril", "agosto"], "agosto")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿", "Cuándo", " es el cumpleaños de Lucía?"), ("Es el veinte de", "mayo", "."), ("¿Cuántos años", "cumple", "?"),
          ("A Lucía le gustan los", "libros", "."), ("¡Feliz", "cumpleaños", ", Lucía!"), ("¿Quieres", "pastel", "?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Cuándo es?", "10 min")}
<p>Pedro habla con Javier y con Lucía.</p>
{audiocard(["32.1 · SLOW", "32.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "32.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "32.1 · NATURAL")}
<div class="bank">cuándo · cumpleaños · cumple · libros · mayo · pastel</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Te gustan las fiestas?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    ms = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    th = "".join("<tr>" + "".join(f"<td style='width:25%'>{i+1}. <b>{ms[i]}</b></td>" for i in range(r, r+4)) + "</tr>" for r in (0, 4, 8))
    pr = [("Preguntar", "¿Cuándo es tu cumpleaños? · ¿Qué fecha es hoy?"), ("La fecha", "Es el tres de agosto. · Es el primero de mayo."), ("El mes", "Mi cumpleaños es en julio."), ("La edad", "¿Cuántos años cumples? · Cumplo treinta.")]
    tp = "".join(f"<tr><td style='width:34mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in pr)
    chk = [("Es … cinco de junio.", ["el", "en"], "el"), ("Mi cumpleaños es … abril.", ["el", "en"], "en"), ("el diez … marzo", ["de", "del"], "de"), ("Hoy … veinte años.", ["hago", "cumplo"], "cumplo")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: las fechas", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{th}</table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>el</b> + número + <b>de</b> + mes · <b>en</b> + mes (sin día). El día 1 se dice <b>primero</b>. Los meses se escriben con minúscula.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Cuándo es tu cumpleaños? {R("Es el diez de marzo.")}</div><div class="wline">¿Qué fecha es hoy? {R("Respuesta libre.")}</div>""",
    30, """<ol><li>3A: Decir los meses en orden, por turnos.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Es en veinte de mayo.</td><td><b>Es el veinte de mayo.</b></td></tr>
<tr><td>El veinte mayo.</td><td><b>El veinte de mayo.</b></td></tr>
<tr><td>Voy a hacer 30 años.</td><td><b>Voy a cumplir 30 años.</b></td></tr>
<tr><td>Hoy tengo cumpleaños.</td><td><b>Hoy es mi cumpleaños.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["32.2", "32.3"])}
{sub("A", "Escucha y repite.", "2 min", "32.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "32.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>ñ</b> como «nh»: <i>cumplea<b>ñ</b>os</i> &nbsp;·&nbsp; <b>j</b> de garganta: <i><b>j</b>unio, <b>j</b>ulio, tar<b>j</b>eta</i> &nbsp;·&nbsp; <b>z</b> suena «s»: <i>mar<b>z</b>o, feli<b>z</b></i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li>
<li>4A/4B: Repetir dos veces. La <i>z</i> nunca suena como en el portugués <i>zero</i>.</li></ol>""")

    # Página 5
    gs = [("3/1", "el tres de enero"), ("14/2", "el catorce de febrero"), ("1/5", "el primero de mayo"),
          ("12/10", "el doce de octubre"), ("20/11", "el veinte de noviembre"), ("31/12", "el treinta y uno de diciembre")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:45mm")}</li>' for i, (c, x) in enumerate(gs)]
    qa = [("¿Cuándo es la fiesta?", "c"), ("¿Cuántos años cumples?", "a"), ("¡Feliz cumpleaños!", "d"), ("¿Quieres pastel?", "b")]
    ans = ["a. Veintiocho.", "b. Sí, claro. Gracias.", "c. El sábado, a las siete.", "d. ¡Muchas gracias!"]
    fl = "".join(f'<tr><td style="width:75mm">{i+1}. {q} {A(x, "min-width:10mm")}</td><td>{ans[i]}</td></tr>' for i, (q, x) in enumerate(qa))
    od = [("es / ¿ / cumpleaños / tu / cuándo / ?", "¿Cuándo es tu cumpleaños?"), ("es / de / el / julio / ocho", "Es el ocho de julio."), ("años / cumplo / treinta", "Cumplo treinta años.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Escribe la fecha (día / mes).", "3 min")}
{twocol(gl5, 4)}
{sub("B", "Une.", "3 min")}
<table class="ck">{fl}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: escribir con letras y leer en voz alta.</li>
<li>B: Después, el profesor dice la primera frase y el alumno contesta sin mirar.</li></ol>""")

    # Página 6
    rows = [("Lucía", "20 de mayo", "los libros"), ("Javier", "8 de julio", "el fútbol"), ("Doña Carmen", "15 de septiembre", "las flores"), ("Paco", "2 de febrero", "el café"), ("Pedro", "3 de agosto", "la música")]
    bd = "<tr><th>Nombre</th><th>Cumpleaños</th><th>Le gusta(n)</th></tr>" + "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td></tr>" for a, x, y in rows)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta y contesta con el profesor.", "4 min")}
<table class="ck">{bd}</table>
<div class="msg"><b>A:</b> ¿Cuándo es el cumpleaños de Javier?<br><b>B:</b> Es el ocho de julio.<br><b>A:</b> ¿Qué le regalas?<br><b>B:</b> Un balón, porque le gusta el fútbol.</div>
{sub("B", "Organiza una fiesta con el profesor: ¿qué día?, ¿a qué hora?, ¿dónde?, ¿qué hay?", "6 min")}
<div class="wline">{R("¿Qué día es la fiesta? · ¿A qué hora? · ¿Dónde? · Hay pastel y globos.")}</div><div class="wline"></div>
{sub("C", "¿Cómo celebras tu cumpleaños?", "2 min")}
<div class="wline">En mi cumpleaños {R("como pastel con mi familia.")}</div>""",
    24, """<ol><li>A: cambiar de papel después de dos preguntas.</li>
<li>B: anotar el plan juntos y repetirlo en voz alta.</li></ol>""")

    # Página 7
    pc = [("Unidad 30", "Puedo comprar un boleto."), ("Unidad 31", "Puedo decir qué me duele."),
          ("Unidad 32", "Puedo decir fechas."), ("Unidad 32", "Puedo felicitar a alguien.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; ¿{A("Cuándo", "min-width:18mm")} es tu cumpleaños? · Es {A("el", "min-width:10mm")} dos de abril. · Mi hermana {A("cumple", "min-width:18mm")} veinte años.</p>
<p style="margin-top:2mm"><b>2. Escribe una invitación para tu fiesta: día, fecha, hora, lugar y qué hay.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: Unidad 33, <b>¿Bueno?</b>.</p>""")

    b.extra("Transcripciones", f"""
{sub("32.1", "¿Cuándo es? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("32.2", "Las palabras")}
<p>{" · ".join(x.rstrip(".") for x in S192)}</p>
{sub("32.3", "Las frases y los meses")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 32 - Feliz cumpleaños")
