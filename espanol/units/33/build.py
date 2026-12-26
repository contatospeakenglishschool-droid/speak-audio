# Speak! Esencial A1 - Unidad 33 "¿Bueno?" - teléfono; presente plural de ser, estar, tener, ir; ¿quién? / ¿quiénes?
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 33", audio_json=os.path.join(HERE, "audio_es-a1-unidad-33.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (articles ignored)
PHOTOS = [("A", "el mensaje", "mensaje"), ("B", "el celular", "celular"), ("C", "la videollamada", "videollamada"), ("D", "los audífonos", "audifonos"),
          ("E", "la computadora", "computadora"), ("F", "el teléfono", "telefono"), ("G", "el cargador", "cargador"), ("H", "el enchufe", "enchufe")]
import unicodedata
key = lambda w: unicodedata.normalize("NFD", w.split(" ", 1)[1])
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-33"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("33.1 Diálogo")
S2 = [t for _, t in lines("33.2 Repite palabras")]
S3 = [t for _, t in lines("33.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 33", "¿Bueno?", "Al teléfono",
                       [("PUEDES", "contestar el teléfono y decir quién habla y dónde están"),
                        ("LENGUA", "somos · están · tenemos · van · ¿quién?"),
                        ("PRONUNCIACIÓN", "qu · v · s")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}<br>{A("", "min-width:36mm")}</td>' for x in ["Para llamar", "Para escribir", "Para la batería"])
    b.page(f"""{sec(1, "Calentamiento: el teléfono", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "33.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe dos palabras en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 33.2. En México, <i>celular</i> y <i>computadora</i>.</li>
<li>B: Posibles respuestas: <span class="red">para llamar: el celular, el teléfono · para escribir: el mensaje, la computadora · para la batería: el cargador, el enchufe</span>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 palabras del teléfono con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Tres llamadas</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>el plural: somos, están, tenemos, van</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>qu · v · s</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>verbos y frases al teléfono</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Una llamada</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>El <b>plural</b> de <b>ser, estar, tener, ir</b> (nosotros, ustedes, ellos) y <b>¿quién? / ¿quiénes?</b>. El singular es repaso.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro llama a Lucía, que está en el café de Paco con Javier y Sofía. Javier invita a Pedro al cine. Pedro llama a Doña Carmen: lleva pastel para sus nietos.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Alô?</i> → <b>¿Bueno?</b>. <i>A gente vai</i> → <b>nosotros vamos</b> (no existe <i>la gente vamos</i>). <i>Vocês têm</i> → <b>ustedes tienen</b>. <i>Temos</i> → <b>tenemos</b>. <i>Quem é?</i> → <b>¿Quién es?</b></div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>Al teléfono: <b>¿Bueno?</b> en México, <b>¿Aló?</b> en Colombia y Perú, <b>¿Hola?</b> en Argentina. En América Latina, el plural de <i>tú</i> y de <i>usted</i> es <b>ustedes</b>.</div>
<div class="box"><h4>LA REALIDAD ESPAÑOLA</h4>En España contestan <b>¿Diga?</b> y usan <i>vosotros</i> con amigos (solo para reconocer).</div>
<div class="box"><h4>AUDIO</h4>Pista 33.1 Tres diálogos (lento y natural) · Pista 33.2 Palabras · Pista 33.3 Frases y verbos</div>""")

    # Página 2
    gr = [("1", "Lucía está en …", ["casa", "el café"], "el café"), ("2", "La película es a las …", ["ocho", "nueve"], "ocho"), ("3", "Los nietos de Doña Carmen están …", ["en casa", "en el cine"], "en casa")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿", "Bueno", "?"), ("¿", "Quiénes", " están?"), ("Javier, Sofía y yo.", "Somos", " tres."),
          ("Sí,", "tenemos", " cuatro boletos."), ("¿", "Quién", " habla?"), ("Sí,", "están", " aquí.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Quién habla?", "10 min")}
<p>Pedro habla por teléfono.</p>
{audiocard(["33.1 · SLOW", "33.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "33.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "33.1 · NATURAL")}
<div class="bank">bueno · están · quién · quiénes · somos · tenemos</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Hablas mucho por teléfono?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    tb = [("yo", "soy", "estoy", "tengo", "voy"), ("tú", "eres", "estás", "tienes", "vas"), ("él · ella · usted", "es", "está", "tiene", "va"),
          ("nosotros / nosotras", "somos", "estamos", "tenemos", "vamos"), ("ustedes · ellos · ellas", "son", "están", "tienen", "van")]
    th = "<tr><th></th><th>ser</th><th>estar</th><th>tener</th><th>ir</th></tr>" + "".join(
        f"<tr><td><b>{p}</b></td>" + "".join(f"<td>{'<b>%s</b>' % v if i > 2 else v}</td>" for v in vs) + "</tr>" for i, (p, *vs) in enumerate(tb))
    pr = [("Contestar", "¿Bueno? · Soy Pedro. · Un momento, por favor."), ("Preguntar", "¿Quién habla? · ¿Está Lucía? · ¿Quiénes están?")]
    tp = "".join(f"<tr><td style='width:34mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in pr)
    chk = [("Nosotros … en el café.", ["estamos", "están"], "estamos"), ("¿Ustedes … boletos?", ["tienes", "tienen"], "tienen"), ("Mis nietos … altos.", ["somos", "son"], "son"), ("¿… es ella?", ["Quién", "Quiénes"], "Quién")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: el plural", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{th}</table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>yo + otra persona</b> = nosotros: <i>Javier y yo estamos</i>. <b>ustedes</b> y <b>ellos</b> usan la misma forma. <b>¿Quién?</b> una persona · <b>¿Quiénes?</b> dos o más.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Dónde están tú y tu familia el domingo? {R("Estamos en casa.")}</div><div class="wline">¿Adónde van tú y tus amigos? {R("Vamos al cine.")}</div>""",
    30, """<ol><li>3A: Leer la tabla por columnas. Después, decir <i>yo</i> o <i>nosotros</i> para que el alumno diga el verbo.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Nosotros temos boletos.</td><td><b>Nosotros tenemos boletos.</b></td></tr>
<tr><td>¿Ustedes tiene tiempo?</td><td><b>¿Ustedes tienen tiempo?</b></td></tr>
<tr><td>Vamos en el cine.</td><td><b>Vamos al cine.</b></td></tr>
<tr><td>¿Quién habla? — Es Pedro.</td><td><b>Soy Pedro.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["33.2", "33.3"])}
{sub("A", "Escucha y repite.", "2 min", "33.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S2)}</div>
{sub("B", "Escucha y repite.", "3 min", "33.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>SONIDOS</h4><b>qu</b> suena «k»: <i><b>qu</b>ién</i> &nbsp;·&nbsp; <b>v</b> igual que «b»: <i><b>v</b>amos, <b>v</b>oy</i> &nbsp;·&nbsp; <b>s</b> siempre «ss»: <i>somo<b>s</b> aquí</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li>
<li>4A/4B: Repetir dos veces. La <i>s</i> entre vocales no suena como en el portugués <i>casa</i>.</li></ol>""")

    # Página 5
    gs = [("Yo", "estoy", "(estar) en la oficina."), ("Lucía y yo", "somos", "(ser) colegas."), ("Los nietos", "tienen", "(tener) hambre."),
          ("¿Ustedes", "van", "(ir) al cine?"), ("Nosotros", "tenemos", "(tener) un pastel."), ("Javier y Sofía", "están", "(estar) en el café.")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")} {c}</li>' for i, (a, x, c) in enumerate(gs)]
    qa = [("¿Bueno?", "c"), ("¿Está Lucía?", "a"), ("¿Quién habla?", "d"), ("¿Quiénes están en casa?", "b")]
    ans = ["a. Sí. Un momento, por favor.", "b. Mis nietos.", "c. Hola. Soy Pedro.", "d. Habla Javier."]
    fl = "".join(f'<tr><td style="width:75mm">{i+1}. {q} {A(x, "min-width:10mm")}</td><td>{ans[i]}</td></tr>' for i, (q, x) in enumerate(qa))
    od = [("habla / ¿ / quién / ?", "¿Quién habla?"), ("cine / vamos / al", "Vamos al cine."), ("boletos / tienen / ¿ / ustedes / ?", "¿Ustedes tienen boletos?")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo.", "3 min")}
<ol>{"".join(gl5)}</ol>
{sub("B", "Une.", "3 min")}
<table class="ck">{fl}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: leer cada frase completa en voz alta.</li>
<li>B: Después, el profesor dice la primera frase y el alumno contesta sin mirar.</li></ol>""")

    # Página 6
    rows = [("Lucía y Javier", "en el café", "boletos para el cine"), ("Doña Carmen y sus nietos", "en casa", "hambre"), ("Paco y Sofía", "en el mercado", "flores"), ("Pedro", "en el metro", "un pastel")]
    bd = "<tr><th>¿Quién?</th><th>¿Dónde?</th><th>Tienen / tiene</th></tr>" + "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td></tr>" for a, x, y in rows)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta y contesta con el profesor.", "4 min")}
<table class="ck">{bd}</table>
<div class="msg"><b>A:</b> ¿Dónde están Lucía y Javier?<br><b>B:</b> Están en el café.<br><b>A:</b> ¿Qué tienen?<br><b>B:</b> Tienen boletos para el cine.</div>
{sub("B", "Llama por teléfono a tu profesor e invita: ¿adónde?, ¿a qué hora?, ¿quiénes van?", "6 min")}
<div class="wline">{R("¿Bueno? · Soy … · Vamos al cine a las ocho. ¿Quieres ir? · Vamos tres.")}</div><div class="wline"></div>
{sub("C", "¿Con quién hablas mucho por teléfono? ¿Dónde están ahora?", "2 min")}
<div class="wline">{R("Hablo mucho con mis padres. Están en Brasil.")}</div>""",
    24, """<ol><li>A: cambiar de papel después de dos preguntas.</li>
<li>B: sentarse de espaldas o apagar la cámara, como en una llamada real. Después, cambiar de papel.</li></ol>""")

    # Página 7
    pc = [("Unidad 31", "Puedo decir qué me duele."), ("Unidad 32", "Puedo decir fechas."),
          ("Unidad 33", "Puedo contestar el teléfono."), ("Unidad 33", "Puedo decir dónde estamos.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Nosotros {A("somos", "min-width:18mm")} de Brasil. · Mis amigos {A("están", "min-width:18mm")} en casa. · ¿Ustedes {A("tienen", "min-width:18mm")} planes?</p>
<p style="margin-top:2mm"><b>2. Escribe cuatro frases sobre tu familia o tus amigos: somos, están, tienen, van.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: Unidad 34, <b>En el trabajo</b>.</p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 33.1 · ¿Quién habla? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 33.2 · Las palabras")}
<p>{" · ".join(x.rstrip(".") for x in S2)}</p>
{sub("C", "Pista 33.3 · Las frases y los verbos")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 33 - Bueno")
