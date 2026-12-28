# Speak! Puente A2 - Unidad 05 "¿Qué hiciste ayer?" (todo en español latinoamericano) - shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
import speak_engine as _se
import grammar_ref_es
_se.SERIES = "Puente"
setup(band="A2 · UNIDAD 05", audio_json=os.path.join(HERE, "audio_es-a2-unidad-05.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "comer en familia", "familia"), ("B", "limpiar la casa", "limpiar"), ("C", "bailar", "bailar"), ("D", "comprar en el mercado", "mercado"),
          ("E", "cocinar", "cocinar"), ("F", "tomar fotos", "fotos"), ("G", "lavar la ropa", "ropa"), ("H", "caminar en el parque", "parque")]
BANK = sorted(w for _, w, _ in PHOTOS)

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a2-unidad-05"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("05.1 Diálogo")
S12 = [t for _, t in lines("05.2 Repite palabras")]
S13 = [t for _, t in lines("05.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def num(rows, w="24mm"):
        return "".join(f'<li>{a} {A(x, "min-width:" + w)} {c}</li>' for a, x, c in rows)

    # 1
    cover = cover_html(T, "NIVEL A2 · UNIDAD 05", "¿Qué hiciste ayer?", "El fin de semana",
                       [("PUEDES", "contar qué hiciste ayer y el fin de semana"),
                        ("LENGUA", "pretérito indefinido regular · ayer, anoche"),
                        ("PRONUNCIACIÓN", "hablo / habló: el acento")])
    b.page(f"""{sec(1, "Calentamiento: el fin de semana", "8 min")}
{sub("A", "¿Qué hacen? Escribe la expresión de cada foto.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Qué haces normalmente el sábado? Di tres cosas.", "3 min")}
<div class="wline">Normalmente, el sábado yo {R("limpio la casa, cocino y salgo.")}</div>""",
    26, """<ol><li>A: comprobar y repetir las ocho expresiones.</li><li>B: en presente. Luego anunciar: <i>Hoy vamos a hablar de ayer.</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 actividades del fin de semana</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>¿Qué tal el fin de semana?: tres conversaciones</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>pretérito indefinido regular</td><td>3</td></tr>
<tr><td>+ Referencia gramatical</td><td>consulta</td><td>cuadro completo (también para casa)</td><td>4</td></tr>
<tr><td>4 Errores y pronunciación</td><td>5 min</td><td>acento en el pasado</td><td>5</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>formas, orden y familias de palabras</td><td>6</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿Verdad o mentira?</td><td>7</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>8</td></tr></table>
<div class="box sand"><h4>LA HISTORIA</h4>Es lunes. Pedro cuenta su fin de semana: salió con Sofía, comió mole en casa de Lucía y conoció a Diego, el estudiante del intercambio. Doña Carmen cocinó para sus nietos.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Ontem eu comi</i> → <b>Ayer comí</b>. <i>Tu comeste</i> → <b>comiste</b>. <i>Ele comeu</i> → <b>comió</b>. <i>No sábado</i> → <b>el sábado</b> (sin <i>en</i>).</div>
<div class="box"><h4>ATENCIÓN AL PROGRAMA</h4>Hoy solo verbos <b>regulares</b>. <i>¿Qué hiciste? / ¿Qué hizo usted?</i> se aprende como frase fija. <i>Ir, ver, dar, ser</i> llegan en la unidad 06.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>Para algo terminado, en México se usa el indefinido: <b>Hoy comí temprano</b>.</div>
<div class="box"><h4>LA REALIDAD ESPAÑOLA</h4>En España, Sofía diría <b>Hoy he comido</b> (acción de hoy).</div>
<div class="box"><h4>AUDIO</h4>Pista 05.1 Tres diálogos (lento y natural) · Pista 05.2 Presente y pasado · Pista 05.3 Frases</div>""")

    # 2
    gr = [("1", "Con Lucía", ["el sábado y el domingo", "las vacaciones"], "el sábado y el domingo"), ("2", "Con Paco", ["un profesor", "un estudiante"], "un estudiante"), ("3", "Con Doña Carmen", ["sus nietos", "sus vecinos"], "sus nietos")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}: hablan de …</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    tf = [("El sábado Pedro limpió su departamento.", "V"), ("El sábado por la noche Pedro bailó salsa.", "V"), ("Pedro comió mole en un restaurante.", "F: en casa de Lucía."),
          ("Lucía se levantó muy temprano el sábado.", "F: durmió hasta las doce."), ("Pedro conoció a Diego el viernes.", "V"),
          ("Diego y Pedro hablaron solo en español.", "F: en español y en portugués."), ("Doña Carmen bailó con sus nietos.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: ¿qué tal el fin de semana?", "10 min")}
<p>Pedro habla con Lucía, con Paco y con Doña Carmen.</p>
{audiocard(["05.1 · SLOW", "05.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "05.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "05.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "¿Y tú? ¿Qué hiciste anoche?", "2 min")}
<div class="wline">Anoche {R("cené en casa y hablé con mi familia.")}</div>""",
    24, """<ol><li>A: versión lenta. Antes: <i>¿Qué consejo le dio Lucía a Pedro?</i> Respuesta: probar el mole.</li><li>B: versión natural, parar después de cada diálogo.</li><li>C: respuesta libre; ayudar con el verbo.</li></ol>""")

    # 3
    d1 = [("Pedro:", "Limpié", "mi departamento."), ("Pedro: Sofía y yo", "bailamos", "salsa."), ("Lucía:", "Comiste", "dos platos.")]
    d2 = [("Pedro: Lo", "conocí", "el viernes."), ("Doña Carmen:", "Cociné", "para mis nietos."), ("Doña Carmen: Raúl", "tomó", "muchas fotos.")]
    b.page(f"""{sec(3, "Gramática: ayer y el fin de semana", "10 min")}
{sub("A", "Completa con palabras de los diálogos.", "3 min")}
<div class="two"><div><ol>{num(d1)}</ol></div><div><ol>{num(d2)}</ol></div></div>
{sub("B", "Lee y completa.", "3 min")}
<table><tr><th>persona</th><th>bailar</th><th>comer</th><th>salir</th></tr>
<tr><td>yo</td><td>{A("bailé", "min-width:24mm")}</td><td>comí</td><td>{A("salí", "min-width:24mm")}</td></tr>
<tr><td>tú</td><td>bailaste</td><td>{A("comiste", "min-width:24mm")}</td><td>saliste</td></tr>
<tr><td>él, ella, usted</td><td>{A("bailó", "min-width:24mm")}</td><td>comió</td><td>{A("salió", "min-width:24mm")}</td></tr>
<tr><td>nosotros/as</td><td>bailamos</td><td>comimos</td><td>salimos</td></tr>
<tr><td>ustedes, ellos/as</td><td>bailaron</td><td>{A("comieron", "min-width:24mm")}</td><td>salieron</td></tr></table>
<div class="box"><h4>LA REGLA</h4>Indefinido = acción <b>terminada</b>: <i>ayer, anoche, el sábado, la semana pasada</i>. Los verbos en <b>-er</b> y en <b>-ir</b> tienen las mismas terminaciones. Más: página 4.</div>
{sub("C", "¿Presente o pasado? Elige.", "4 min")}
<ol><li>Ayer {ch(["cocino", "cociné"], "cociné")} para mis amigos.</li><li>Todos los días {ch(["camino", "caminé"], "camino")} al metro.</li>
<li>Anoche Lucía {ch(["llama", "llamó"], "llamó")} a Javier.</li><li>La semana pasada nosotros {ch(["comemos", "comimos"], "comimos")} tacos.</li></ol>""",
    28, """<ol><li>3B: marcar la sílaba fuerte: <i>bai-LÉ, co-MIÓ</i>.</li><li><i>bailamos, salimos</i> son iguales en presente y en pasado: el contexto lo indica.</li></ol>""")

    # 4 referencia
    grammar_ref_es.indefinido_regular(b)

    # 5
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Ayer yo como tacos.</td><td><b>Ayer comí tacos.</b></td></tr>
<tr><td>¿Tú comeste mole?</td><td><b>¿Comiste mole?</b></td></tr>
<tr><td>Lucía comeu en casa.</td><td><b>Lucía comió en casa.</b></td></tr>
<tr><td>En el sábado salí.</td><td><b>El sábado salí.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["05.2", "05.3"])}
{sub("A", "Escucha y repite: presente y pasado.", "2 min", "05.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S12)}</div>
{sub("B", "Escucha y repite.", "3 min", "05.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S13)}</div>
<div class="box"><h4>SONIDOS</h4>El acento cambia el tiempo: <i><b>ha</b>blo</i> (hoy) / <i>ha<b>bló</b></i> (ayer) &nbsp;·&nbsp; la <b>o</b> final es clara, nunca «u»: <i>comió</i> &nbsp;·&nbsp; <b>-aste, -iste</b>: <i>bail<b>a</b>ste, com<b>i</b>ste</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li><li>4A: dar un golpe en la mesa en la sílaba fuerte. Juego: decir una forma; el alumno responde «hoy» o «ayer».</li></ol>""")

    # 6
    g1 = [("Ayer yo", "trabajé", "ocho horas. (trabajar)"), ("Anoche tú", "escribiste", "un correo. (escribir)"), ("El sábado Paco", "cocinó", "en casa. (cocinar)"),
          ("Nosotros", "conocimos", "a Diego. (conocer)"), ("Ustedes", "visitaron", "Coyoacán. (visitar)"), ("Mis padres", "llamaron", "el domingo. (llamar)")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")} {c}</li>' for i, (a, x, c) in enumerate(g1)]
    od = [("Por la noche salí con Sofía.", "3"), ("Por la mañana limpié el departamento.", "1"), ("El domingo comí en casa de Lucía.", "4"), ("Después lavé la ropa.", "2")]
    odl = "".join(f'<tr><td style="width:14mm">{A(n, "min-width:8mm")}</td><td>{s}</td></tr>' for s, n in od)
    wb = [("bailar", "el baile"), ("comprar", "la compra"), ("limpiar", "la limpieza"), ("caminar", "la caminata")]
    wbr = "".join(f'<td style="width:25%;text-align:center"><b>{v}</b><br>{A(n, "min-width:34mm")}</td>' for v, n in wb)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo en indefinido.", "3 min")}
{twocol(gl, 4)}
{sub("B", "El fin de semana de Pedro. Ordena de 1 a 4.", "3 min")}
<table class="ck">{odl}</table>
{sub("C", "Constructor de palabras: verbo → nombre (con el o la).", "2 min")}
<table class="ck"><tr>{wbr}</tr></table>""",
    30, """<ol><li>A: revisar los acentos: <i>trabajé, cocinó</i>.</li><li>B: después, el alumno cuenta el fin de semana de Pedro en tercera persona.</li><li>C: <i>la caminata</i>; también <i>el paseo</i> (unidad 04).</li></ol>""")

    # 7
    ent = ["cocinar", "bailar", "comprar algo", "llamar a un amigo", "estudiar español", "caminar mucho"]
    tr = "".join(f"<tr><td>¿{q.capitalize()}? </td><td></td><td></td></tr>" for q in ent)
    b.page(f"""{sec(6, "Conversación: ¿verdad o mentira?", "12 min")}
{sub("A", "El fin de semana pasado, ¿qué hiciste? Marca sí o no.", "3 min")}
<table class="ck"><tr><th style="width:84mm">actividad</th><th>yo</th><th>mi profesor/a</th></tr>{tr}</table>
{sub("B", "Pregunta a tu profesor. Después, cambien.", "5 min")}
<div class="msg"><b>A:</b> ¿Cocinaste el fin de semana?<br><b>B:</b> Sí, cociné el sábado.<br><b>A:</b> ¿Qué cocinaste? ¿Con quién comiste?<br><b>B:</b> Cociné pasta y comí con mi familia.</div>
{sub("C", "Di tres frases sobre ayer: dos verdades y una mentira. Tu profesor adivina.", "4 min")}
<div class="box" style="margin-top:0">Ayer … · Anoche … · El sábado … · ¿A qué hora …? · ¿Con quién …? · ¡Mentira! · Es verdad.</div>""",
    26, """<ol><li>B: pedir dos preguntas más por cada «sí».</li><li>C: empieza el profesor como modelo. Si aparece un verbo irregular, dar la forma sin explicar.</li></ol>""")

    # 8
    pc = ["Puedo contar qué hice ayer.", "Puedo preguntar por el fin de semana.", "Puedo usar ayer, anoche y la semana pasada.", "Puedo dar un consejo."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>Mi fin de semana.</b> Escribe un mensaje para Diego (50–75 palabras): qué hiciste el sábado por la mañana y por la noche · qué comiste el domingo · con quién hablaste · pregunta por su fin de semana.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Modelo: <i>Hola, Diego: el sábado por la mañana compré fruta en el mercado y limpié la casa. Por la noche salí con unos amigos y bailamos. El domingo comí con mis padres; mi madre cocinó arroz con pollo. Por la tarde hablé con mi hermana. ¿Y tú? ¿Qué tal tu fin de semana?</i></p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 05.1 · ¿Qué tal el fin de semana? (lento y natural)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 05.2 · Presente y pasado")}
<p>{" · ".join(x.rstrip(".") for x in S12)}</p>
{sub("C", "Pista 05.3 · Las frases")}
<p>{" · ".join(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Puente 05 - Qué hiciste ayer")
