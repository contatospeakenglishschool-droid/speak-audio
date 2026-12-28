# Speak! Puente A2 - Unidad 06 "Fui y vi" (todo en español latinoamericano) - shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
import speak_engine as _se
import grammar_ref_es
_se.SERIES = "Puente"
setup(band="A2 · UNIDAD 06", audio_json=os.path.join(HERE, "audio_es-a2-unidad-06.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "la iglesia", "iglesia"), ("B", "el museo", "museo"), ("C", "la artesanía", "artesanía"), ("D", "el mercado", "mercado"),
          ("E", "el hotel", "hotel"), ("F", "la pirámide", "pirámide"), ("G", "la mochila", "mochila"), ("H", "el autobús", "autobús")]
BANK = sorted((w for _, w, _ in PHOTOS), key=lambda w: w.split(" ", 1)[1])

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a2-unidad-06"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("06.1 Diálogo")
S12 = [t for _, t in lines("06.2 Repite palabras")]
S13 = [t for _, t in lines("06.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def num(rows, w="24mm"):
        return "".join(f'<li>{a} {A(x, "min-width:" + w)} {c}</li>' for a, x, c in rows)

    # 1
    cover = cover_html(T, "NIVEL A2 · UNIDAD 06", "Fui y vi", "Un viaje a Oaxaca",
                       [("PUEDES", "contar un viaje corto y decir cómo fue"),
                        ("LENGUA", "indefinido de ser, ir, dar y ver"),
                        ("PRONUNCIACIÓN", "fui, fue, dio, vio: una sílaba")])
    b.page(f"""{sec(1, "Calentamiento: de viaje", "8 min")}
{sub("A", "¿Qué es? Escribe la palabra de cada foto.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Qué te gusta ver cuando viajas? Di dos cosas.", "3 min")}
<div class="wline">Cuando viajo, me gusta ver {R("mercados y museos.")}</div>""",
    26, """<ol><li>A: comprobar y repetir las ocho palabras con el artículo.</li><li>B: en presente. Luego anunciar: <i>Pedro fue a Oaxaca. ¿Qué vio?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 palabras de viaje</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>El viaje a Oaxaca: tres conversaciones</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>indefinido de ser, ir, dar, ver</td><td>3</td></tr>
<tr><td>+ Referencia gramatical</td><td>consulta</td><td>cuadro completo (también para casa)</td><td>4</td></tr>
<tr><td>4 Errores y pronunciación</td><td>5 min</td><td>diptongos del pasado</td><td>5</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>formas, orden y familias de palabras</td><td>6</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Mi último viaje</td><td>7</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>8</td></tr></table>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro pasó el fin de semana en Oaxaca con Javier, como le aconsejó Doña Carmen. Vio las pirámides de Monte Albán, comió chapulines y trae chocolate para Doña Carmen, que fue allí en su luna de miel.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>fomos</i> → <b>fuimos</b> · <i>viu</i> → <b>vio</b> · <i>deu</i> → <b>dio</b> · <i>fui no mercado</i> → <b>fui al mercado</b> · <i>a viagem</i> → <b>el viaje</b>.</div>
<div class="box"><h4>ATENCIÓN AL PROGRAMA</h4>Solo <b>ser, ir, dar, ver</b> y los regulares. <i>Tener, estar, hacer</i> llegan en la unidad 07.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México, <b>el camión</b> es también el autobús. Para viajes largos: <b>ir en autobús</b>. Los <b>chapulines</b> son saltamontes tostados, típicos de Oaxaca.</div>
<div class="box"><h4>LA REALIDAD ESPAÑOLA</h4>En España, para este fin de semana, Sofía también usaría el indefinido: <b>¿Adónde fuiste?</b></div>
<div class="box"><h4>AUDIO</h4>Pista 06.1 Tres diálogos (lento y natural) · Pista 06.2 Formas · Pista 06.3 Frases</div>""")

    # 2
    gr = [("1", "Con Lucía", ["en avión", "en autobús"], "en autobús"), ("2", "Con Paco", ["los chapulines", "los tacos"], "los chapulines"), ("3", "Con Doña Carmen", ["una mochila", "el chocolate"], "el chocolate")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}: hablan de …</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    tf = [("Pedro fue a Oaxaca con Javier.", "V"), ("Fueron en avión.", "F: en autobús."), ("El sábado vieron las pirámides.", "V"),
          ("A Pedro no le gustaron los chapulines.", "F: le gustaron."), ("Paco nunca fue a Oaxaca.", "F: fue hace diez años."),
          ("Pedro no vio el museo.", "F: lo vio."), ("Doña Carmen fue a Oaxaca en su luna de miel.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: un viaje a Oaxaca", "10 min")}
<p>Pedro habla con Lucía, con Paco y con Doña Carmen.</p>
{audiocard(["06.1 · SLOW", "06.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "06.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "06.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "¿Y tú? ¿Adónde fuiste en tus últimas vacaciones?", "2 min")}
<div class="wline">Fui a {R("Salvador. ¡Fue increíble!")}</div>""",
    24, """<ol><li>A: versión lenta. Antes: <i>¿Adónde fue Pedro?</i> Respuesta: a Oaxaca.</li><li>B: versión natural, parar después de cada diálogo.</li><li>C: respuesta libre.</li></ol>""")

    # 3
    d1 = [("Pedro:", "Fui", "a Oaxaca."), ("Pedro: Javier", "fue", "mi guía."), ("Pedro:", "Fuimos", "en autobús.")]
    d2 = [("Pedro: El sábado", "vimos", "las pirámides."), ("Pedro: Me", "dio", "un poco de miedo."), ("Pedro: Javier y yo", "dimos", "una vuelta.")]
    g = lambda x: A(x, "min-width:24mm")
    b.page(f"""{sec(3, "Gramática: ser, ir, dar y ver", "10 min")}
{sub("A", "Completa con palabras de los diálogos.", "3 min")}
<div class="two"><div><ol>{num(d1)}</ol></div><div><ol>{num(d2)}</ol></div></div>
{sub("B", "Lee y completa.", "3 min")}
<table><tr><th>persona</th><th>ir / ser</th><th>dar</th><th>ver</th></tr>
<tr><td>yo</td><td>{g("fui")}</td><td>di</td><td>{g("vi")}</td></tr>
<tr><td>tú</td><td>fuiste</td><td>{g("diste")}</td><td>viste</td></tr>
<tr><td>él, ella, usted</td><td>{g("fue")}</td><td>dio</td><td>{g("vio")}</td></tr>
<tr><td>nosotros/as</td><td>fuimos</td><td>dimos</td><td>vimos</td></tr>
<tr><td>ustedes, ellos/as</td><td>{g("fueron")}</td><td>dieron</td><td>{g("vieron")}</td></tr></table>
<div class="box"><h4>LA REGLA</h4><b>Ser</b> e <b>ir</b> tienen el mismo pasado. Estas formas <b>no llevan acento</b>: <i>fui, fue, di, dio, vi, vio</i>. Más: página 4.</div>
{sub("C", "¿Es «ser» o «ir»? Elige.", "4 min")}
<ol><li>El viaje <b>fue</b> largo. {ch(["ser", "ir"], "ser")}</li><li>Paco <b>fue</b> a Oaxaca. {ch(["ser", "ir"], "ir")}</li>
<li>La comida <b>fue</b> deliciosa. {ch(["ser", "ir"], "ser")}</li><li><b>Fuimos</b> al museo. {ch(["ser", "ir"], "ir")}</li></ol>""",
    28, """<ol><li>3B: comparar <i>ver</i> con <i>comer</i>: mismas terminaciones, sin acento. <i>Dar</i> usa las terminaciones de <i>-er</i>.</li><li>3C: con <i>a / al</i> = ir; con un adjetivo = ser.</li></ol>""")

    # 4 referencia
    grammar_ref_es.ser_ir_dar_ver(b)

    # 5
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Fui en el mercado.</td><td><b>Fui al mercado.</b></td></tr>
<tr><td>Fomos en autobús.</td><td><b>Fuimos en autobús.</b></td></tr>
<tr><td>Él viu las pirámides.</td><td><b>Él vio las pirámides.</b></td></tr>
<tr><td>Yo fuí a Oaxaca.</td><td><b>Yo fui a Oaxaca.</b> (sin acento)</td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["06.2", "06.3"])}
{sub("A", "Escucha y repite: las formas.", "2 min", "06.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S12)}</div>
{sub("B", "Escucha y repite.", "3 min", "06.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S13)}</div>
<div class="box"><h4>SONIDOS</h4>Una sola sílaba: <i><b>fui, fue, dio, vio</b></i> &nbsp;·&nbsp; <b>ui</b>: la <b>i</b> es fuerte: <i>fu<b>i</b></i> &nbsp;·&nbsp; la <b>v</b> suena como <b>b</b>: <i>vi, vimos</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li><li>4A: comparar con el portugués <i>viu, deu</i>: en español la boca termina en <b>o</b>.</li></ol>""")

    # 6
    g1 = [("Ayer yo", "fui", "al museo. (ir)"), ("¿Tú", "viste", "el partido? (ver)"), ("El viaje", "fue", "muy bonito. (ser)"),
          ("Nosotros", "dimos", "una vuelta. (dar)"), ("Mis padres", "fueron", "a la playa. (ir)"), ("Javier", "vio", "las pirámides. (ver)")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")} {c}</li>' for i, (a, x, c) in enumerate(g1)]
    od = [("El domingo dieron una vuelta por el centro.", "3"), ("Fueron a Oaxaca en autobús.", "1"), ("El lunes Pedro contó el viaje en la oficina.", "4"), ("El sábado vieron las pirámides.", "2")]
    odl = "".join(f'<tr><td style="width:14mm">{A(n, "min-width:8mm")}</td><td>{s}</td></tr>' for s, n in od)
    wb = [("viajar", "el viaje"), ("visitar", "la visita"), ("llegar", "la llegada"), ("pasear", "el paseo")]
    wbr = "".join(f'<td style="width:25%;text-align:center"><b>{v}</b><br>{A(n, "min-width:34mm")}</td>' for v, n in wb)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo en indefinido.", "3 min")}
{twocol(gl, 4)}
{sub("B", "El viaje de Pedro. Ordena de 1 a 4.", "3 min")}
<table class="ck">{odl}</table>
{sub("C", "Constructor de palabras: verbo → nombre (con el o la).", "2 min")}
<table class="ck"><tr>{wbr}</tr></table>""",
    30, """<ol><li>B: después, el alumno cuenta el viaje de Pedro en tercera persona.</li><li>C: atención al género: <b>el viaje</b> (en portugués, <i>a viagem</i>).</li></ol>""")

    # 7
    ent = ["ir a la playa", "ir en avión", "ver ruinas o pirámides", "comer algo nuevo", "ir a un museo", "dar una vuelta de noche"]
    tr = "".join(f"<tr><td>¿{q.capitalize()}? </td><td></td><td></td></tr>" for q in ent)
    b.page(f"""{sec(6, "Conversación: mi último viaje", "12 min")}
{sub("A", "En tu último viaje, ¿qué hiciste? Marca sí o no.", "3 min")}
<table class="ck"><tr><th style="width:84mm">actividad</th><th>yo</th><th>mi profesor/a</th></tr>{tr}</table>
{sub("B", "Pregunta a tu profesor. Después, cambien.", "5 min")}
<div class="msg"><b>A:</b> ¿Adónde fuiste en tu último viaje?<br><b>B:</b> Fui a Recife.<br><b>A:</b> ¿Cómo fuiste? ¿Qué viste?<br><b>B:</b> Fui en avión y vi el mar. ¡Fue increíble!</div>
{sub("C", "Adivina el lugar: di tres frases sin decir el nombre. Tu profesor adivina.", "4 min")}
<div class="box" style="margin-top:0">Fui en … · Vi … · Comí … · Fue … · ¿Con quién fuiste? · ¿Es en Brasil? · ¡Ya sé!</div>""",
    26, """<ol><li>B: pedir dos preguntas más por cada «sí».</li><li>C: empieza el profesor como modelo. Si aparece otro verbo irregular, dar la forma sin explicar.</li></ol>""")

    # 8
    pc = ["Puedo decir adónde fui.", "Puedo contar qué vi en un viaje.", "Puedo decir cómo fue.", "Puedo contar qué hice ayer."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>Un viaje.</b> Escribe un mensaje para Javier (50–75 palabras): adónde fuiste · cómo fuiste y con quién · qué viste y qué comiste · cómo fue.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Modelo: <i>Hola, Javier: el año pasado fui a Ouro Preto con mi hermana. Fuimos en autobús. Vimos iglesias muy bonitas y un museo interesante. Por la noche dimos una vuelta por el centro y comimos en un restaurante pequeño. El viaje fue corto, pero fue increíble. ¿Conoces Brasil?</i></p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 06.1 · Un viaje a Oaxaca (lento y natural)")}
<p style="line-height:1.4">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 06.2 · Las formas")}
<p>{" · ".join(x.rstrip(".") for x in S12)}</p>
{sub("C", "Pista 06.3 · Las frases")}
<p>{" · ".join(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Puente 06 - Fui y vi")
