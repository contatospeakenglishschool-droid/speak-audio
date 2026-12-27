# Speak! Puente A2 - Unidad 01 "¿Desde cuándo estás aquí?" (todo en español latinoamericano) - shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
import speak_engine as _se
import grammar_ref_es
_se.SERIES = "Puente"
setup(band="A2 · UNIDAD 01", audio_json=os.path.join(HERE, "audio_es-a2-unidad-01.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "hacer ejercicio", "ejercicio"), ("B", "salir con amigos", "amigos"), ("C", "andar en bicicleta", "bicicleta"), ("D", "llamar a la familia", "familia"),
          ("E", "estudiar español", "estudiar"), ("F", "trabajar en la oficina", "oficina"), ("G", "cocinar", "cocinar"), ("H", "ir al mercado", "mercado")]
BANK = sorted(w for _, w, _ in PHOTOS)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a2-unidad-01"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("01.1 Diálogo")
S12 = [t for _, t in lines("01.2 Repite palabras")]
S13 = [t for _, t in lines("01.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def num(rows, w="24mm"):
        return "".join(f'<li>{a} {A(x, "min-width:" + w)} {c}</li>' for a, x, c in rows)

    # 1
    cover = cover_html(T, "NIVEL A2 · UNIDAD 01", "¿Desde cuándo estás aquí?", "Balance del primer año",
                       [("PUEDES", "hablar de tu vida ahora y decir desde cuándo haces las cosas"),
                        ("LENGUA", "presente · desde · desde hace · hace … que"),
                        ("PRONUNCIACIÓN", "la h muda · ie · la d suave")])
    b.page(f"""{sec(1, "Calentamiento: tu vida ahora", "8 min")}
{sub("A", "¿Qué hace Pedro en México? Escribe la expresión de cada foto.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Qué haces tú cada semana? Di tres cosas.", "3 min")}
<div class="wline">Cada semana yo {R("trabajo, cocino y salgo con amigos.")}</div>""",
    26, """<ol><li>A: comprobar y repetir (pista 01.2 después, en la página 5).</li><li>B: repasar el presente: <i>trabajo, cocino, salgo, voy, hago</i>. Preguntar: <i>¿Cuántas veces por semana?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 actividades de la semana</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Un año en México: tres conversaciones</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>desde / desde hace / hace … que · presente</td><td>3</td></tr>
<tr><td>+ Referencia gramatical</td><td>consulta</td><td>cuadro completo (también para casa)</td><td>4</td></tr>
<tr><td>4 Errores y pronunciación</td><td>5 min</td><td>h · ie · d</td><td>5</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>presente, preguntas y familias de palabras</td><td>6</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Entrevista: tu último año</td><td>7</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>8</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las transcripciones están en la última página.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Empieza el segundo año de Pedro en la Ciudad de México. Hace balance con Sofía, con Lucía y con Doña Carmen: desde cuándo está aquí, cómo es su semana y qué cambia.</div>
<div class="box"><h4>PRIMERA UNIDAD DEL A2</h4>Es una unidad puente: repasa el presente del A1, en singular y en plural. Escuchar qué recuerda el alumno y anotar los errores frecuentes.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Moro aqui faz um ano</i> → <b>Vivo aquí desde hace un año</b> / <b>Hace un año que vivo aquí</b>. <i>Desde faz</i> no existe. <i>Faz tempo</i> → <b>hace tiempo</b> (con <b>h</b> muda).</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se oye <b>¿Ya cuánto llevas aquí?</b> — <b>Llevo un año</b> (receptivo: no hace falta producirlo todavía).</div>
<div class="box"><h4>AUDIO</h4>Pista 01.1 Tres diálogos (lento y natural) · Pista 01.2 Expresiones · Pista 01.3 Frases</div>""")

    # 2
    gr = [("1", "Con Sofía", ["su rutina", "sus vacaciones"], "su rutina"), ("2", "Con Lucía", ["el trabajo", "las compras"], "el trabajo"), ("3", "Con Doña Carmen", ["la familia", "el hotel"], "la familia")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}, Pedro habla de …</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    tf = [("Pedro está en México desde hace dos meses.", "F: desde hace más de un año."), ("Trabaja en la empresa desde hace cinco años.", "V"), ("Va a la oficina en autobús.", "F: va en metro."),
          ("Lucía y Pedro trabajan juntos desde hace un año.", "V"), ("Lucía y el señor Ramírez comen juntos los lunes.", "F: los viernes."),
          ("Doña Carmen vive en su casa desde hace treinta años.", "V"), ("La familia de Pedro vive en Recife.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: un año en México", "10 min")}
<p>Pedro habla de su vida con Sofía, con Lucía y con Doña Carmen.</p>
{audiocard(["01.1 · SLOW", "01.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "01.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "01.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "¿Y tú? ¿Desde cuándo vives en tu casa?", "2 min")}
<div class="wline">Vivo en mi casa {R("desde hace tres años.")}</div>""",
    24, """<ol><li>A: versión lenta. Antes: <i>¿Cuánto tiempo hace que estudias español?</i></li><li>B: versión natural, parar después de cada diálogo.</li><li>C: respuesta libre; devolver la pregunta: <i>¿Y usted?</i></li></ol>""")

    # 3
    d1 = [("Estoy en México", "desde", "marzo del año pasado."), ("Estamos en la empresa", "desde hace", "tres años."), ("", "Hace", "treinta años que vivo en esta casa.")]
    d2 = [("Me", "levanto", "a las seis y media."), ("Ahora", "comemos", "los tres."), ("Mis padres", "viven", "en Recife.")]
    b.page(f"""{sec(3, "Gramática: ¿desde cuándo?", "10 min")}
{sub("A", "Completa con frases de los diálogos.", "3 min")}
<div class="two"><div><ol>{num(d1)}</ol></div><div><ol>{num(d2)}</ol></div></div>
{sub("B", "Lee y completa la regla.", "3 min")}
<table><tr><th>Para decir …</th><th>Usamos</th></tr>
<tr><td>el momento de inicio (marzo, 2023, enero)</td><td>{A("desde", "min-width:35mm")}</td></tr>
<tr><td>la cantidad de tiempo (un año, dos meses)</td><td>{A("desde hace", "min-width:35mm")}</td></tr>
<tr><td>la cantidad de tiempo al principio de la frase</td><td>{A("hace", "min-width:30mm")} … {A("que", "min-width:20mm")}</td></tr></table>
<div class="box"><h4>LA REGLA</h4>Si la acción continúa hoy, el verbo va en <b>presente</b>: <i><b>Vivo</b> aquí desde marzo.</i> Más formas: página 4.</div>
{sub("C", "desde o desde hace.", "4 min")}
<ol><li>Trabajo aquí {A("desde", "min-width:30mm")} abril.</li><li>Tocamos la guitarra {A("desde hace", "min-width:30mm")} diez años.</li>
<li>Conozco a Lucía {A("desde hace", "min-width:30mm")} un año.</li><li>No comen carne {A("desde", "min-width:30mm")} enero.</li></ol>""",
    28, """<ol><li>3A: el alumno puede mirar la transcripción solo para comprobar.</li><li>3B: una línea de tiempo en la pizarra: un punto (marzo) y una flecha hasta hoy (un año).</li></ol>""")

    # 4 referencia
    grammar_ref_es.desde_presente(b)

    # 5
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Vivo aquí hace un año.</td><td><b>Vivo aquí desde hace un año.</b></td></tr>
<tr><td>Trabajo aquí desde hace marzo.</td><td><b>Trabajo aquí desde marzo.</b></td></tr>
<tr><td>Hace un año que vivo en México desde.</td><td><b>Hace un año que vivo en México.</b></td></tr>
<tr><td>Mis padres vive en Recife.</td><td><b>Mis padres viven en Recife.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["01.2", "01.3"])}
{sub("A", "Escucha y repite.", "2 min", "01.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S12)}</div>
{sub("B", "Escucha y repite.", "3 min", "01.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S13)}</div>
<div class="box"><h4>SONIDOS</h4><b>h</b> muda: <i><b>h</b>ace, a<b>h</b>ora</i> &nbsp;·&nbsp; <b>ie</b> en una sola sílaba: <i>t<b>ie</b>mpo, v<b>ie</b>ne</i> &nbsp;·&nbsp; <b>d</b> suave entre vocales y nunca «dj»: <i>to<b>d</b>os, <b>d</b>ía</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li><li>4A/4B: repetir dos veces; marcar el ritmo con la mano.</li></ol>""")

    # 6
    g1 = [("Yo", "hago", "ejercicio. (hacer)"), ("Tú", "vives", "aquí desde mayo. (vivir)"), ("Ella", "tiene", "clase los martes. (tener)"),
          ("Nosotros", "estudiamos", "desde hace dos meses. (estudiar)"), ("Ustedes", "comen", "en la fonda. (comer)"), ("Ellos", "salen", "los viernes. (salir)")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(g1)]
    pq = [("Desde hace un año.", "¿Desde cuándo estudias español?"), ("Hace tres años que vivimos aquí.", "¿Cuánto tiempo hace que viven aquí?"), ("Trabajo en una oficina.", "¿Dónde trabajas?")]
    pql = "".join(f'<div class="wline">¿ {R(q[1:])} &nbsp;— {a}</div>' for a, q in pq)
    wb = [("trabajar", "el trabajo"), ("comer", "la comida"), ("vivir", "la vida"), ("llegar", "la llegada")]
    wbr = "".join(f'<td style="width:25%;text-align:center"><b>{v}</b><br>{A(n, "min-width:34mm")}</td>' for v, n in wb)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo en presente.", "3 min")}
{twocol(gl, 4)}
{sub("B", "Escribe la pregunta.", "3 min")}
{pql}
{sub("C", "Constructor de palabras: verbo → nombre (con el o la).", "2 min")}
<table class="ck"><tr>{wbr}</tr></table>""",
    30, """<ol><li>A: <i>hacer, salir</i>: <i>yo hago, salgo</i>; <i>tener</i> e→ie.</li><li>B: aceptar otras preguntas correctas.</li><li>C: después, una frase con cada nombre: <i>Mi vida en México es…</i></li></ol>""")

    # 7
    ent = ["¿Dónde vives y desde cuándo?", "¿Desde cuándo trabajas o estudias?", "¿Cuánto tiempo hace que estudias español?", "¿Qué haces los fines de semana?", "¿Con quién hablas o sales?"]
    tr = "".join(f"<tr><td>{q}</td><td></td><td></td></tr>" for q in ent)
    b.page(f"""{sec(6, "Conversación: tu último año", "12 min")}
{sub("A", "Prepara tus respuestas con palabras clave.", "3 min")}
<table class="ck"><tr><th style="width:84mm">pregunta</th><th>yo</th><th>mi profesor/a</th></tr>{tr}</table>
{sub("B", "Entrevista a tu profesor. Después, cambien.", "6 min")}
<div class="msg"><b>A:</b> ¿Desde cuándo vives en tu ciudad?<br><b>B:</b> Hace diez años que vivo allí.<br><b>A:</b> ¿Y qué haces los fines de semana?<br><b>B:</b> Salgo con amigos y cocino.</div>
{sub("C", "Presenta a tu profesor en tres frases.", "3 min")}
<div class="wline">Mi profesor/a vive {R("en … desde hace … años.")}</div><div class="wline">Hace … que {R("trabaja … Los fines de semana …")}</div>""",
    26, """<ol><li>B: pedir al alumno preguntas extra: <i>¿Por qué? ¿Y con quién?</i></li><li>No interrumpir; anotar errores y corregir al final.</li></ol>""")

    # 8
    pc = ["Puedo decir desde cuándo hago algo.", "Puedo preguntar cuánto tiempo hace.", "Puedo contar cómo es mi semana.", "Puedo hablar de mí y de otras personas."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>Mi vida ahora.</b> Escribe un mensaje para Sofía (50–75 palabras): dónde vives y desde cuándo · dónde trabajas o estudias · cómo es tu semana · qué haces con tu familia o tus amigos.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Modelo: <i>Hola, Sofía. Vivo en São Paulo desde hace cuatro años. Trabajo en un banco desde enero. Por la semana hago ejercicio y estudio español. Los domingos comemos en casa de mis padres y hablamos de todo…</i></p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 01.1 · Un año en México (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 01.2 · Las expresiones")}
<p>{" · ".join(x.rstrip(".") for x in S12)}</p>
{sub("C", "Pista 01.3 · Las frases")}
<p>{" · ".join(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Puente 01 - Desde cuándo estás aquí")
