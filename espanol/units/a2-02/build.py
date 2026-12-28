# Speak! Puente A2 - Unidad 02 "¿Cómo te sientes?" (todo en español latinoamericano) - shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
import speak_engine as _se
import grammar_ref_es
_se.SERIES = "Puente"
setup(band="A2 · UNIDAD 02", audio_json=os.path.join(HERE, "audio_es-a2-unidad-02.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "enojado", "enojado"), ("B", "tranquila", "tranquilo"), ("C", "aburrida", "aburrido"), ("D", "nerviosa", "nervioso"),
          ("E", "contenta", "contento"), ("F", "triste", "triste"), ("G", "preocupado", "preocupado"), ("H", "cansada", "cansado")]
BANK = ["aburrido/a", "cansado/a", "contento/a", "enojado/a", "nervioso/a", "preocupado/a", "tranquilo/a", "triste"]

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a2-unidad-02"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("02.1 Diálogo")
S12 = [t for _, t in lines("02.2 Repite palabras")]
S13 = [t for _, t in lines("02.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def num(rows, w="24mm"):
        return "".join(f'<li>{a} {A(x, "min-width:" + w)} {c}</li>' for a, x, c in rows)

    # 1
    cover = cover_html(T, "NIVEL A2 · UNIDAD 02", "¿Cómo te sientes?", "Emociones en la vida nueva",
                       [("PUEDES", "decir cómo estás, cómo te sientes y por qué"),
                        ("LENGUA", "sentirse · estar + adjetivo"),
                        ("PRONUNCIACIÓN", "la j · la s entre vocales · ie")])
    b.page(f"""{sec(1, "Calentamiento: ¿cómo está?", "8 min")}
{sub("A", "¿Cómo está la persona de cada foto? Escribe. Atención: -o / -a.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Cómo estás hoy? Di dos cosas.", "3 min")}
<div class="wline">Hoy estoy {R("un poco cansado/a, pero contento/a.")}</div>""",
    26, """<ol><li>A: el adjetivo concuerda con la persona de la foto. Repetir las dos formas: <i>cansado, cansada</i>.</li><li>B: enseñar <i>muy, bastante, un poco</i>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 adjetivos de estado</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>¿Qué te pasa?: tres conversaciones</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>sentirse · estar + adjetivo</td><td>3</td></tr>
<tr><td>+ Referencia gramatical</td><td>consulta</td><td>cuadro completo (también para casa)</td><td>4</td></tr>
<tr><td>4 Errores y pronunciación</td><td>5 min</td><td>j · s · ie</td><td>5</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>formas, concordancia y familias de palabras</td><td>6</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿Cómo te sientes cuando…?</td><td>7</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>8</td></tr></table>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro tiene una presentación importante en la oficina y está nervioso. Lucía está preocupada por Javier, y Sofía se siente sola: extraña su casa.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><b>Enojado</b> = <i>bravo, irritado</i> (no es <i>enjoado</i>, que es <b>mareado</b>). <b>Embarazada</b> = <i>grávida</i>. <i>Estou com saudade</i> → <b>Extraño a mi familia</b>. <i>Eu me sinto</i> → <b>me siento</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México, <b>¿Qué te pasa?</b> con voz suave muestra interés. <b>Me da pena</b> = tengo vergüenza. <b>Ahorita estoy bien</b> = ahora mismo.</div>
<div class="box"><h4>TEMA SENSIBLE</h4>El alumno puede inventar las respuestas. No insistir en asuntos personales.</div>
<div class="box"><h4>AUDIO</h4>Pista 02.1 Tres diálogos (lento y natural) · Pista 02.2 Adjetivos · Pista 02.3 Frases</div>""")

    # 2
    gr = [("1", "En el café", ["cansado y nervioso", "triste y solo"], "cansado y nervioso"), ("2", "En la oficina", ["enojado", "contento"], "contento"), ("3", "En casa de Sofía", ["se siente sola", "está enojada"], "se siente sola")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    tf = [("Pedro tiene hoy una presentación.", "V"), ("Paco está nervioso.", "F: Pedro está nervioso."), ("Después de la presentación, Pedro está tranquilo.", "V"),
          ("Lucía está preocupada por el señor Ramírez.", "F: por Javier."), ("Javier está enojado con Lucía.", "V"),
          ("Los padres de Sofía están en México.", "F: están en Madrid."), ("Al final, Sofía se siente mejor.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: ¿qué te pasa?", "10 min")}
<p>Pedro habla con Paco, con Lucía y con Sofía.</p>
{audiocard(["02.1 · SLOW", "02.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "02.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "02.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "¿Y tú? ¿Cómo te sientes antes de una reunión importante?", "2 min")}
<div class="wline">Me siento {R("un poco nervioso/a.")}</div>""",
    24, """<ol><li>A: versión lenta. Antes: <i>¿Cómo estás hoy?</i></li><li>B: versión natural, parar después de cada diálogo.</li><li>C: respuesta libre; preguntar <i>¿Por qué?</i></li></ol>""")

    # 3
    d1 = [("Paco: ¿Cómo", "estás", "?"), ("Pedro:", "Estoy", "un poco cansado."), ("Lucía: ¿Cómo", "te sientes", "ahora?")]
    d2 = [("Sofía:", "Me siento", "sola."), ("Lucía: Estoy", "preocupada", "por Javier."), ("Sofía: Ya me", "siento", "mejor.")]
    b.page(f"""{sec(3, "Gramática: ¿cómo estás?", "10 min")}
{sub("A", "Completa con palabras de los diálogos.", "3 min")}
<div class="two"><div><ol>{num(d1)}</ol></div><div><ol>{num(d2)}</ol></div></div>
{sub("B", "Lee y completa.", "3 min")}
<table><tr><th>persona</th><th>estar</th><th>sentirse</th></tr>
<tr><td>yo</td><td>estoy</td><td>{A("me siento", "min-width:30mm")}</td></tr>
<tr><td>tú</td><td>{A("estás", "min-width:30mm")}</td><td>te sientes</td></tr>
<tr><td>él, ella, usted</td><td>está</td><td>{A("se siente", "min-width:30mm")}</td></tr>
<tr><td>nosotros/as</td><td>estamos</td><td>nos sentimos</td></tr>
<tr><td>ustedes, ellos/as</td><td>{A("están", "min-width:30mm")}</td><td>se sienten</td></tr></table>
<div class="box"><h4>LA REGLA</h4><b>estar / sentirse</b> + adjetivo = cómo estás <b>ahora</b>. El adjetivo concuerda: <i>él está contento, ella está contenta, ellos están contentos.</i> Más: página 4.</div>
{sub("C", "¿ser o estar?", "4 min")}
<ol><li>Pedro {ch(["es", "está"], "es")} muy amable.</li><li>Hoy Pedro {ch(["es", "está"], "está")} nervioso.</li>
<li>Elena {ch(["es", "está"], "es")} tímida.</li><li>Sofía {ch(["es", "está"], "está")} triste esta tarde.</li></ol>""",
    28, """<ol><li>3B: <i>sentirse</i> cambia e → ie (no en <i>nosotros</i>).</li><li>3C: <b>ser</b> = carácter; <b>estar</b> = estado de hoy.</li></ol>""")

    # 4 referencia
    grammar_ref_es.sentirse_estar(b)

    # 5
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Me sinto bien.</td><td><b>Me siento bien.</b></td></tr>
<tr><td>Soy cansado hoy.</td><td><b>Estoy cansado hoy.</b></td></tr>
<tr><td>Ella está contento.</td><td><b>Ella está contenta.</b></td></tr>
<tr><td>Estoy con saudade de mi familia.</td><td><b>Extraño a mi familia.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["02.2", "02.3"])}
{sub("A", "Escucha y repite.", "2 min", "02.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S12)}</div>
{sub("B", "Escucha y repite.", "3 min", "02.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S13)}</div>
<div class="box"><h4>SONIDOS</h4><b>j</b> fuerte: <i>eno<b>j</b>ado, me<b>j</b>or</i> &nbsp;·&nbsp; <b>s</b> entre vocales, nunca «z»: <i>preo<b>c</b>upado, ca<b>s</b>a</i> &nbsp;·&nbsp; <b>ie</b> en una sola sílaba: <i>s<b>ie</b>nto, b<b>ie</b>n</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li><li>4A/4B: repetir dos veces, con la emoción en la voz.</li></ol>""")

    # 6
    g1 = [("Yo", "me siento", "muy bien. (sentirse)"), ("¿Tú", "te sientes", "solo? (sentirse)"), ("Lucía", "se siente", "feliz. (sentirse)"),
          ("Nosotros", "nos sentimos", "cómodos aquí. (sentirse)"), ("Ustedes", "están", "ocupados. (estar)"), ("Mis padres", "están", "tranquilos. (estar)")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:26mm")} {c}</li>' for i, (a, x, c) in enumerate(g1)]
    mt = [("Trabajo doce horas.", "c"), ("Mañana tengo un examen.", "a"), ("No tengo planes el sábado.", "d"), ("Mi mejor amigo vive lejos.", "b")]
    op = ["a) Estoy nervioso.", "b) Me siento triste.", "c) Estoy cansado.", "d) Estoy aburrido."]
    mtl = "".join(f'<tr><td style="width:80mm">{i+1}. {s} {A(k, "min-width:10mm")}</td><td>{o}</td></tr>' for i, ((s, k), o) in enumerate(zip(mt, op)))
    wb = [("alegre", "la alegría"), ("triste", "la tristeza"), ("cansado", "el cansancio"), ("preocupado", "la preocupación")]
    wbr = "".join(f'<td style="width:25%;text-align:center"><b>{v}</b><br>{A(n, "min-width:34mm")}</td>' for v, n in wb)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo en presente.", "3 min")}
{twocol(gl, 4)}
{sub("B", "Une la situación con la frase.", "3 min")}
<table class="ck">{mtl}</table>
{sub("C", "Constructor de palabras: adjetivo → nombre (con el o la).", "2 min")}
<table class="ck"><tr>{wbr}</tr></table>""",
    30, """<ol><li>A: <i>nos sentimos</i> no cambia la vocal.</li><li>B: después, el alumno da otra situación para cada frase.</li><li>C: ayudar con los sufijos <i>-eza, -ción, -cio</i>.</li></ol>""")

    # 7
    ent = ["los lunes por la mañana", "antes de un examen o una reunión", "después del trabajo", "en una ciudad nueva", "los domingos por la noche"]
    tr = "".join(f"<tr><td>… {q}</td><td></td><td></td></tr>" for q in ent)
    b.page(f"""{sec(6, "Conversación: ¿cómo te sientes cuando…?", "12 min")}
{sub("A", "Prepara tus respuestas con palabras clave.", "3 min")}
<table class="ck"><tr><th style="width:84mm">¿Cómo te sientes … ?</th><th>yo</th><th>mi profesor/a</th></tr>{tr}</table>
{sub("B", "Pregunta a tu profesor. Después, cambien.", "5 min")}
<div class="msg"><b>A:</b> ¿Cómo te sientes los lunes por la mañana?<br><b>B:</b> Me siento un poco cansado.<br><b>A:</b> ¿Por qué?<br><b>B:</b> Porque tengo mucho trabajo.</div>
{sub("C", "Tu amigo/a no está bien. Pregunta y propone un plan.", "4 min")}
<div class="box" style="margin-top:0">¿Qué te pasa? · ¿Estás triste? · Te entiendo. · ¿Vamos al cine / a tomar un café? · Ya me siento mejor.</div>""",
    26, """<ol><li>B: pedir siempre <i>¿Por qué?</i> → <i>Porque…</i></li><li>C: primero el profesor está triste; después, el alumno. No interrumpir; corregir al final.</li></ol>""")

    # 8
    pc = ["Puedo decir cómo estoy y cómo me siento.", "Puedo preguntar ¿qué te pasa?", "Puedo explicar por qué con porque.", "Puedo decir desde cuándo hago algo."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>Mi semana y yo.</b> Escribe un mensaje para un amigo (50–75 palabras): cómo estás hoy y por qué · cómo te sientes en tu trabajo o en tus estudios · a quién extrañas · qué haces para sentirte mejor.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Modelo: <i>Hola, Marta. Hoy estoy cansada porque tengo mucho trabajo. En la oficina me siento bien: mis compañeros son amables. Extraño a mi hermano porque vive lejos, en Portugal. Para sentirme mejor, camino en el parque o llamo a mi familia. ¿Y tú? ¿Cómo estás?</i></p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 02.1 · ¿Qué te pasa? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 02.2 · Los adjetivos")}
<p>{" · ".join(x.rstrip(".") for x in S12)}</p>
{sub("C", "Pista 02.3 · Las frases")}
<p>{" · ".join(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Puente 02 - Cómo te sientes")
