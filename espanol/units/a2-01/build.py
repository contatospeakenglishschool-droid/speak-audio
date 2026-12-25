# Speak! Puente A2 - Unidad 01 "El español y yo" (todo en español latinoamericano) - shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
import speak_engine as _se
import grammar_ref_es
_se.SERIES = "Puente"
setup(band="A2 · UNIDAD 01", audio_json=os.path.join(HERE, "audio_es-a2-unidad-01.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "ver series", "series"), ("B", "escuchar pódcast", "podcast"), ("C", "tomar apuntes", "apuntes"), ("D", "cantar canciones", "cantar"),
          ("E", "escribir mensajes", "mensajes"), ("F", "usar una aplicación", "app"), ("G", "conversar con amigos", "conversar"), ("H", "leer el periódico", "periodico")]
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
    cover = cover_html(T, "NIVEL A2 · UNIDAD 01", "El español y yo", "Aprender un idioma",
                       [("PUEDES", "hablar de tu relación con el español: desde cuándo, qué te cuesta y cómo te sientes"),
                        ("LENGUA", "desde · desde hace · hace … que · me cuesta(n) · me siento"),
                        ("PRONUNCIACIÓN", "ie · ue · la d suave")])
    b.page(f"""{sec(1, "Calentamiento: aprender español", "8 min")}
{sub("A", "¿Qué hacen? Escribe la expresión de cada foto.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Qué haces tú para practicar? Di dos cosas.", "3 min")}
<div class="wline">Para practicar español, yo {R("veo series y escucho pódcast.")}</div>""",
    26, """<ol><li>A: comprobar y repetir (pista 01.2 después, en la página 5).</li><li>B: repasar el presente: <i>veo, escucho, leo, escribo, converso</i>. Preguntar: <i>¿Cuántas veces por semana?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 formas de practicar un idioma</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Pedro y su español: tres conversaciones</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>desde / desde hace · costar · sentirse</td><td>3</td></tr>
<tr><td>+ Referencia gramatical</td><td>consulta</td><td>cuadro completo (también para casa)</td><td>4</td></tr>
<tr><td>4 Errores y pronunciación</td><td>5 min</td><td>ie · ue · d</td><td>5</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>formas, preguntas y familias de palabras</td><td>6</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Entrevista: tu español</td><td>7</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>8</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las transcripciones están en la última página.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro vuelve de las vacaciones en Recife. Vive en México desde marzo y quiere mejorar su español: en el trabajo le cuestan las reuniones, y Paco lo invita al intercambio de idiomas de los jueves.</div>
<div class="box"><h4>PRIMERA UNIDAD DEL A2</h4>Es una unidad puente: repasa el presente del A1. Escuchar qué recuerda el alumno y anotar los errores frecuentes.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Estudo faz um ano</i> → <b>Estudio desde hace un año</b> / <b>Hace un año que estudio</b>. <i>Tenho dificuldade</i> → <b>Me cuesta</b>. <i>Me sinto</i> → <b>Me siento</b>. <i>Nervoso</i> → <b>nervioso</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se oye <b>¿Desde cuándo?</b> y también <b>¿Ya cuánto llevas aquí?</b> (receptivo). <i>Platicar</i> = conversar.</div>
<div class="box"><h4>AUDIO</h4>Pista 01.1 Tres diálogos (lento y natural) · Pista 01.2 Expresiones · Pista 01.3 Frases</div>""")

    # 2
    gr = [("1", "Con Sofía", ["el teléfono", "los verbos"], "el teléfono"), ("2", "Con Lucía", ["las reuniones", "las compras"], "las reuniones"), ("3", "Con Paco", ["un curso", "un intercambio"], "un intercambio")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}, Pedro habla de …</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    tf = [("Pedro estudia español desde hace dos años.", "F: desde hace un año."), ("Vive en México desde marzo.", "V"), ("En las reuniones se siente tranquilo.", "F: se siente nervioso."),
          ("Escucha pódcast en el metro.", "V"), ("Le cuestan las expresiones mexicanas.", "V"), ("El intercambio es los martes.", "F: los jueves."), ("Muchas personas quieren aprender portugués.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: ¿Desde cuándo?", "10 min")}
<p>Pedro habla de su español con Sofía, con Lucía y con Paco.</p>
{audiocard(["01.1 · SLOW", "01.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "01.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "01.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "¿Y tú? ¿Te pasa lo mismo que a Pedro?", "2 min")}
<div class="wline">A mí también me cuesta {R("hablar por teléfono.")}</div>""",
    24, """<ol><li>A: versión lenta. Antes: <i>¿Qué te cuesta en español?</i></li><li>B: versión natural, parar después de cada diálogo.</li><li>C: respuesta libre; enseñar <i>A mí no / A mí tampoco</i>.</li></ol>""")

    # 3
    d1 = [("Estudio español", "desde hace", "un año."), ("Vivo en México", "desde", "marzo."), ("", "Hace", "tres años que lo hacemos.")]
    d2 = [("Me", "cuesta", "hablar por teléfono."), ("Me", "cuestan", "las expresiones."), ("Me", "siento", "un poco nervioso.")]
    b.page(f"""{sec(3, "Gramática: desde cuándo y qué cuesta", "10 min")}
{sub("A", "Completa con frases del diálogo.", "3 min")}
<div class="two"><div><ol>{num(d1)}</ol></div><div><ol>{num(d2)}</ol></div></div>
{sub("B", "Lee y completa la regla.", "3 min")}
<table><tr><th>Para decir …</th><th>Usamos</th></tr>
<tr><td>el momento de inicio (marzo, 2024, enero)</td><td>{A("desde", "min-width:35mm")}</td></tr>
<tr><td>la cantidad de tiempo (un año, dos meses)</td><td>{A("desde hace", "min-width:35mm")}</td></tr>
<tr><td>algo difícil + un verbo o un singular</td><td>me {A("cuesta", "min-width:30mm")}</td></tr>
<tr><td>algo difícil + un plural</td><td>me {A("cuestan", "min-width:30mm")}</td></tr></table>
<div class="box"><h4>LA REGLA</h4>Si la acción continúa hoy, el verbo va en <b>presente</b>: <i><b>Vivo</b> aquí desde marzo.</i> Más formas: página 4.</div>
{sub("C", "desde o desde hace.", "4 min")}
<ol><li>Trabajo aquí {A("desde", "min-width:30mm")} abril.</li><li>Toco la guitarra {A("desde hace", "min-width:30mm")} diez años.</li>
<li>Conozco a Lucía {A("desde hace", "min-width:30mm")} un año.</li><li>No como carne {A("desde", "min-width:30mm")} enero.</li></ol>""",
    28, """<ol><li>3A: el alumno puede mirar la transcripción solo para comprobar.</li><li>3B: una línea de tiempo en la pizarra: un punto (marzo) y una flecha hasta hoy (un año).</li></ol>""")

    # 4 referencia
    grammar_ref_es.desde_costar(b)

    # 5
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Estudio español hace un año.</td><td><b>Estudio español desde hace un año.</b></td></tr>
<tr><td>Me cuesta las reuniones.</td><td><b>Me cuestan las reuniones.</b></td></tr>
<tr><td>Yo cuesto entender.</td><td><b>Me cuesta entender.</b></td></tr>
<tr><td>Me siento nervoso.</td><td><b>Me siento nervioso.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["01.2", "01.3"])}
{sub("A", "Escucha y repite.", "2 min", "01.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S12)}</div>
{sub("B", "Escucha y repite.", "3 min", "01.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S13)}</div>
<div class="box"><h4>SONIDOS</h4><b>ie</b> en una sola sílaba: <i>s<b>ie</b>nto, b<b>ie</b>n</i> &nbsp;·&nbsp; <b>ue</b>: <i>c<b>ue</b>sta, l<b>ue</b>go</i> &nbsp;·&nbsp; <b>d</b> suave entre vocales y nunca «dj»: <i>pue<b>d</b>o, to<b>d</b>avía</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li><li>4A/4B: repetir dos veces; marcar el ritmo con la mano.</li></ol>""")

    # 6
    g1 = [("Yo", "me siento", "bien. (sentirse)"), ("Tú", "vives", "aquí desde mayo. (vivir)"), ("A ella", "le cuestan", "los verbos. (costar)"),
          ("Nosotros", "estudiamos", "desde hace dos meses. (estudiar)"), ("Ustedes", "quieren", "aprender portugués. (querer)"), ("Yo", "veo", "series. (ver)")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(g1)]
    pq = [("Desde hace un año.", "¿Desde cuándo estudias español?"), ("Me siento cómodo.", "¿Cómo te sientes en clase?"), ("La pronunciación.", "¿Qué te cuesta más?")]
    pql = "".join(f'<div class="wline">¿ {R(q[1:])} &nbsp;— {a}</div>' for a, q in pq)
    wb = [("conversar", "la conversación"), ("pronunciar", "la pronunciación"), ("explicar", "la explicación"), ("traducir", "la traducción")]
    wbr = "".join(f'<td style="width:25%;text-align:center"><b>{v}</b><br>{A(n, "min-width:34mm")}</td>' for v, n in wb)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo en presente.", "3 min")}
{twocol(gl, 4)}
{sub("B", "Escribe la pregunta.", "3 min")}
{pql}
{sub("C", "Constructor de palabras: verbo → la …ción.", "2 min")}
<table class="ck"><tr>{wbr}</tr></table>""",
    30, """<ol><li>A: <i>sentirse</i> e→ie, <i>costar</i> o→ue, <i>querer</i> e→ie.</li><li>B: aceptar otras preguntas correctas.</li><li>C: <b>-ción</b> = portugués <i>-ção</i>; siempre femenino: <i>la conversación</i>. Plural sin tilde: <i>las conversaciones</i>.</li></ol>""")

    # 7
    ent = ["¿Desde cuándo estudias español?", "¿Por qué o para qué estudias?", "¿Qué haces para practicar?", "¿Qué te cuesta más?", "¿Cómo te sientes cuando hablas?"]
    tr = "".join(f"<tr><td>{q}</td><td></td><td></td></tr>" for q in ent)
    b.page(f"""{sec(6, "Conversación: tu español", "12 min")}
{sub("A", "Prepara tus respuestas con palabras clave.", "3 min")}
<table class="ck"><tr><th style="width:84mm">pregunta</th><th>yo</th><th>mi profesor/a</th></tr>{tr}</table>
{sub("B", "Entrevista a tu profesor. Después, cambien.", "6 min")}
<div class="msg"><b>A:</b> ¿Desde cuándo estudias otro idioma?<br><b>B:</b> Desde hace cinco años. Todavía me cuesta hablar rápido.<br><b>A:</b> ¿Y cómo te sientes? <br><b>B:</b> Cada vez más seguro.</div>
{sub("C", "Da dos consejos para practicar.", "3 min")}
<div class="wline">Para practicar, puedes {R("ver series con subtítulos en español.")}</div><div class="wline">También puedes {R("conversar en un intercambio.")}</div>""",
    26, """<ol><li>B: el profesor responde sobre otro idioma que estudia. Pedir al alumno preguntas extra: <i>¿Por qué? ¿Y eso?</i></li><li>No interrumpir; anotar errores y corregir al final.</li></ol>""")

    # 8
    pc = ["Puedo decir desde cuándo hago algo.", "Puedo decir qué me cuesta.", "Puedo decir cómo me siento.", "Puedo hablar de cómo practico un idioma."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>Mi español y yo.</b> Escribe un texto para el intercambio de Paco (50–75 palabras): desde cuándo estudias · para qué · qué haces para practicar · qué te cuesta · cómo te sientes.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Modelo: <i>Estudio español desde hace un año para mi trabajo. Veo series y converso con un amigo. Me cuestan los verbos, pero me siento cada vez más seguro…</i></p>""")

    b.extra("Transcripciones", f"""
{sub("01.1", "¿Desde cuándo? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("01.2", "Las expresiones")}
<p>{" · ".join(x.rstrip(".") for x in S12)}</p>
{sub("01.3", "Las frases")}
<p>{" · ".join(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Puente 01 - El español y yo")
