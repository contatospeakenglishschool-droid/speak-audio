# Speak! Esencial A1 - Unidad 29 "En el hotel" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (bloque 4 del A1): reserva y check-in; quisiera y ¿puedo...? + infinitivo
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 29", audio_json=os.path.join(HERE, "audio_es-a1-unidad-29.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "la toalla", "toalla"), ("B", "la maleta", "maleta"), ("C", "la recepción", "recepcion"), ("D", "el elevador", "elevador"),
          ("E", "la llave", "llave"), ("F", "la regadera", "regadera"), ("G", "la habitación", "habitacion"), ("H", "el pasaporte", "pasaporte")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-29"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("29.1 Diálogo")
S192 = [t for _, t in lines("29.2 Repite palabras")]
S193 = [t for _, t in lines("29.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 29", "En el hotel", "Reservar y registrarse",
                       [("PUEDES", "reservar una habitación, registrarte y pedir cosas en un hotel"),
                        ("LENGUA", "quisiera · ¿puedo…? + infinitivo"),
                        ("PRONUNCIACIÓN", "la h muda · qu · la r")])
    tr = "".join(f'<td style="width:50%;text-align:center"><b>{x}</b><br>{A("", "min-width:60mm")}<br>{A("", "min-width:60mm")}</td>' for x in ["Tú llevas en el viaje", "El hotel tiene"])
    b.page(f"""{sec(1, "Calentamiento: de viaje", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "29.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe las palabras en su lugar.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 29.2. <i>Regadera</i> se dice <i>ducha</i> en otros países.</li>
<li>B: Posibles respuestas: <span class="red">tú llevas: la maleta, el pasaporte · el hotel tiene: la recepción, el elevador, la habitación, la regadera, la toalla, la llave</span>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 palabras del hotel con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Pedro en Guadalajara</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>quisiera · ¿puedo…?</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>h · qu · r</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>pedir con cortesía</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Reservar y registrarse</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4><b>Quisiera</b> y <b>¿puedo…?</b> con infinitivo, para pedir con cortesía. Se usa <b>usted</b> todo el tiempo.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro viaja un fin de semana a Guadalajara. Reserva por teléfono, llega al Hotel Colonial y pide una toalla y el horario del desayuno.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Reserva</i> → en México, <b>reservación</b>. <i>Quarto</i> → <b>habitación</b>. <i>Chuveiro</i> → <b>regadera</b>. <i>Café da manhã</i> → <b>desayuno</b>. <b>Puedo</b> + infinitivo, sin preposición.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México: <b>elevador, regadera, reservación</b>. En otros países: <i>ascensor, ducha, reserva</i>. En muchos hoteles piden el pasaporte al registrarse.</div>
<div class="box"><h4>AUDIO</h4>Pista 29.1 Tres diálogos (lento y natural) · Pista 29.2 Palabras · Pista 29.3 Frases</div>""")

    # Página 2
    gr = [("1", "La reservación es para … noches", ["dos", "tres"], "dos"), ("2", "La habitación es la …", ["dieciocho", "veintiocho"], "veintiocho"), ("3", "El desayuno es de siete a …", ["nueve", "diez"], "diez")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Buenos días.", "Quisiera", " reservar una habitación."), ("¿Para cuántas", "noches", "?"), ("¿Me permite su", "pasaporte", ", por favor?"),
          ("Aquí", "está", " la llave."), ("¿", "Puedo", " pedir otra toalla?"), ("¿A qué", "hora", " es el desayuno?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: Quisiera una habitación", "10 min")}
<p>Pedro habla con la recepcionista del Hotel Colonial.</p>
{audiocard(["29.1 · SLOW", "29.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "29.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "29.1 · NATURAL")}
<div class="bank">está · hora · noches · pasaporte · puedo · quisiera</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Te gusta viajar? ¿Adónde?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    hy = [("Quisiera", "+ una cosa", "Quisiera <b>una habitación</b>."), ("Quisiera", "+ infinitivo", "Quisiera <b>reservar</b>. · Quisiera <b>pagar</b>."), ("¿Puedo", "+ infinitivo?", "¿Puedo <b>pagar</b> con tarjeta?")]
    th = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{e}</td></tr>" for a, x, e in hy)
    pr = [("Para pedir", "¿Puedo pedir otra toalla? · ¿Me da la llave, por favor?"), ("Para preguntar", "¿Hay elevador? · ¿A qué hora es el desayuno?"), ("Para contestar", "Claro. · Por supuesto. · Sin problema.")]
    tp = "".join(f"<tr><td style='width:40mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in pr)
    chk = [("Quisiera … una habitación.", ["reservar", "reservo"], "reservar"), ("¿Puedo … con tarjeta?", ["pago", "pagar"], "pagar"), ("Quisiera … habitación doble.", ["un", "una"], "una"), ("¿A qué … es el desayuno?", ["hora", "horas"], "hora")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: quisiera, ¿puedo…?", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{th}</table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>Quisiera</b> es más cortés que <i>quiero</i>. Después de <b>quisiera</b> y <b>puedo</b>, el verbo va en <b>infinitivo</b> (-ar, -er, -ir).</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Pide con cortesía.", "3 min")}
<div class="wline">Quieres un café. {R("Quisiera un café, por favor.")}</div><div class="wline">Quieres salir a las dos. {R("¿Puedo salir a las dos?")}</div>""",
    32, """<ol><li>3A: Comparar <i>Quiero una habitación</i> y <i>Quisiera una habitación</i>. Mostrar el tono.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Posibles respuestas.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Quisiera de reservar.</td><td><b>Quisiera reservar.</b></td></tr>
<tr><td>¿Puedo pago con tarjeta?</td><td><b>¿Puedo pagar con tarjeta?</b></td></tr>
<tr><td>Un habitación.</td><td><b>Una habitación.</b></td></tr>
<tr><td>¿A qué horas es?</td><td><b>¿A qué hora es?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["29.2", "29.3"])}
{sub("A", "Escucha y repite.", "2 min", "29.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "29.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4>La <b>h</b> no suena: <i><b>h</b>otel, <b>h</b>abitación, <b>h</b>ora</i> &nbsp;·&nbsp; <b>qui, que</b> sin «u»: <i><b>qui</b>siera, ¿a <b>qué</b> hora?</i> &nbsp;·&nbsp; <b>r</b> suave al final: <i>reserva<b>r</b>, paga<b>r</b></i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li>
<li>4A/4B: Repetir dos veces. La <i>r</i> final no suena como la «r» carioca o paulista del interior.</li></ol>""")

    # Página 5
    gs = [("Buenas tardes.", "una habitación.", "Quisiera"), ("¿", "pagar en efectivo?", "Puedo"), ("", "reservar para tres noches.", "Quisiera"),
          ("¿", "dejar mi maleta aquí?", "Puedo"), ("", "otra llave, por favor.", "Quisiera"), ("¿", "salir a la una?", "Puedo")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:20mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    qa = [("¿Para cuántas noches?", "c"), ("¿A nombre de quién?", "a"), ("¿Hay elevador?", "d"), ("¿Puedo pagar con tarjeta?", "b")]
    ans = ["a. A nombre de Ana Souza.", "b. Claro, sin problema.", "c. Para tres noches.", "d. Sí, al lado de la escalera."]
    fl = "".join(f'<tr><td style="width:75mm">{i+1}. {q} {A(x, "min-width:10mm")}</td><td>{ans[i]}</td></tr>' for i, (q, x) in enumerate(qa))
    od = [("reservar / quisiera / habitación / una", "Quisiera reservar una habitación."), ("la / puedo / ¿ / ver / habitación / ?", "¿Puedo ver la habitación?"), ("es / hora / ¿ / qué / a / el / desayuno / ?", "¿A qué hora es el desayuno?")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: quisiera o puedo.", "3 min")}
{twocol(gl5, 4)}
{sub("B", "Une la pregunta con la respuesta.", "3 min")}
<table class="ck">{fl}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: decir en voz alta la frase completa.</li>
<li>B: Después, leer en parejas: el profesor pregunta, el alumno contesta sin mirar.</li></ol>""")

    # Página 6
    cards = [("Hotel Colonial · Guadalajara", ["habitación sencilla o doble", "desayuno de 7 a 10", "elevador · wifi", "salida: 12 h"]),
             ("Hotel Sol · Oaxaca", ["habitación doble", "desayuno de 8 a 11", "no hay elevador · wifi", "salida: 13 h"])]
    cd = "".join(f'<td style="width:50%;vertical-align:top"><b>{n}</b><br>{"<br>".join(x)}</td>' for n, x in cards)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Llama al Hotel Colonial y reserva. El profesor es el recepcionista.", "4 min")}
<table class="ck"><tr>{cd}</tr></table>
<div class="msg"><b>A:</b> Hotel Colonial, buenos días.<br><b>B:</b> Quisiera reservar una habitación.<br><b>A:</b> ¿Para cuántas noches?<br><b>B:</b> Para … noches.<br><b>A:</b> ¿A nombre de quién?<br><b>B:</b> …</div>
{sub("B", "Llegas al Hotel Sol. Regístrate, pregunta dos cosas y pide una.", "6 min")}
<div class="wline">{R("Tengo una reservación. · ¿Hay elevador? · ¿A qué hora es el desayuno? · ¿Puedo pedir otra toalla?")}</div><div class="wline"></div>
{sub("C", "¿Qué es importante para ti en un hotel?", "2 min")}
<div class="wline">Para mí es importante {R("el desayuno.")}</div>""",
    24, """<ol><li>A: sentarse de espaldas o apagar la cámara, como en una llamada.</li>
<li>B: Cambiar de papel si hay tiempo: el alumno es el recepcionista.</li></ol>""")

    # Página 7
    pc = [("Unidad 26", "Puedo decir mis planes con ir a."), ("Unidad 28", "Puedo describir mi casa."),
          ("Unidad 29", "Puedo reservar una habitación."), ("Unidad 29", "Puedo pedir cosas en un hotel.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; {A("Quisiera", "min-width:20mm")} reservar una habitación. · ¿{A("Puedo", "min-width:18mm")} pagar con tarjeta? · Aquí {A("está", "min-width:14mm")} la llave.</p>
<p style="margin-top:2mm"><b>2. Escribe un correo a un hotel: saluda, reserva (noches y días) y haz dos preguntas.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: Unidad 30, <b>De viaje</b>.</p>""")

    b.extra("Transcripciones", f"""
{sub("29.1", "Quisiera una habitación (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("29.2", "Las palabras")}
<p>{" · ".join(x.rstrip(".") for x in S192)}</p>
{sub("29.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 29 - En el hotel")
