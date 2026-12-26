# Speak! Esencial A1 - Unidad 34 "En el trabajo" - presente plural regular y reflexivos
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 34", audio_json=os.path.join(HERE, "audio_es-a1-unidad-34.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (articles ignored)
PHOTOS = [("A", "la impresora", "impresora"), ("B", "la silla", "silla"), ("C", "la carpeta", "carpeta"), ("D", "el pizarrón", "pizarron"),
          ("E", "la taza", "taza"), ("F", "la agenda", "agenda"), ("G", "la sala de juntas", "sala"), ("H", "el escritorio", "escritorio")]
import unicodedata
key = lambda w: unicodedata.normalize("NFD", w.split(" ", 1)[1])
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-34"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("34.1 Diálogo")
S2 = [t for _, t in lines("34.2 Repite palabras")]
S3 = [t for _, t in lines("34.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 34", "En el trabajo", "Un día en la oficina",
                       [("PUEDES", "contar qué hacen tú y tus colegas"),
                        ("LENGUA", "trabajamos · comen · nos levantamos"),
                        ("PRONUNCIACIÓN", "j · ll · z")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}<br>{A("", "min-width:36mm")}</td>' for x in ["Para escribir", "Para la reunión", "Para mi escritorio"])
    b.page(f"""{sec(1, "Calentamiento: la oficina", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "34.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe dos palabras en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 34.2. En México, <i>pizarrón</i> y <i>sala de juntas</i>.</li>
<li>B: Posibles respuestas: <span class="red">para escribir: la agenda, el pizarrón · para la reunión: la sala de juntas, la carpeta · para mi escritorio: la taza, la impresora</span>. Aceptar otras.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 palabras de la oficina con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Un día en la oficina</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>el presente en plural y los reflexivos</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>j · ll · z</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>verbos en plural</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Tu día y el día de tus colegas</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>El <b>plural</b> de los verbos regulares (-ar, -er, -ir) y de los reflexivos. El singular es repaso (unidades 07 y 16).</div>
<div class="box sand"><h4>LA HISTORIA</h4>El señor Ramírez, el colega de Bogotá, pregunta por los horarios. Lucía explica dónde comen. El viernes van a cenar todos juntos.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>A gente trabalha</i> → <b>trabajamos</b>. <i>Nós trabalhamos</i> → <b>nosotros trabajamos</b> (la <i>j</i> no es «lh»). <i>Escrevemos</i> → <b>escribimos</b>. <i>A gente se levanta</i> → <b>nos levantamos</b>: el pronombre <b>nos</b> es obligatorio. <i>Reunião</i> (de trabajo) → <b>junta</b> o <b>reunión</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México, una reunión de trabajo es <b>una junta</b>. En muchas oficinas la comida es entre las 2 y las 3 de la tarde, no a las 12.</div>
<div class="box"><h4>AUDIO</h4>Pista 34.1 Tres diálogos (lento y natural) · Pista 34.2 Palabras · Pista 34.3 Frases y verbos</div>""")

    # Página 2
    gr = [("1", "Lucía llega a las …", ["ocho y media", "nueve"], "ocho y media"), ("2", "Lucía come en …", ["la oficina", "la fonda"], "la fonda"), ("3", "Los viernes Pedro sale a las …", ["cinco", "seis"], "cinco")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿A qué hora", "llegan", " ustedes?"), ("", "Llegamos", " a las ocho y media."), ("Yo me", "levanto", " a las seis y media."),
          ("", "Comemos", " en la fonda de la esquina."), ("Ellos", "comen", " en la oficina."), ("", "Salimos", " a las cinco.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: en la oficina", "10 min")}
<p>El señor Ramírez habla con Lucía y con Pedro.</p>
{audiocard(["34.1 · SLOW", "34.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "34.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "34.1 · NATURAL")}
<div class="bank">comemos · comen · levanto · llegamos · llegan · salimos</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Trabajas en una oficina?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    tb = [("yo", "trabajo", "como", "escribo", "me levanto"), ("tú", "trabajas", "comes", "escribes", "te levantas"),
          ("él · ella · usted", "trabaja", "come", "escribe", "se levanta"),
          ("nosotros / nosotras", "trabajamos", "comemos", "escribimos", "nos levantamos"),
          ("ustedes · ellos · ellas", "trabajan", "comen", "escriben", "se levantan")]
    th = "<tr><th></th><th>trabajar</th><th>comer</th><th>escribir</th><th>levantarse</th></tr>" + "".join(
        f"<tr><td><b>{p}</b></td>" + "".join(f"<td>{'<b>%s</b>' % v if i > 2 else v}</td>" for v in vs) + "</tr>" for i, (p, *vs) in enumerate(tb))
    chk = [("Nosotros … a las nueve.", ["llegamos", "llegan"], "llegamos"), ("¿Ustedes … en la fonda?", ["comemos", "comen"], "comen"), ("Ellos … correos.", ["escriben", "escribimos"], "escriben"), ("Nosotros … levantamos temprano.", ["se", "nos"], "nos")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: el presente en plural", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{th}</table>
<div class="box"><h4>LA REGLA</h4>nosotros: <b>-amos · -emos · -imos</b> · ustedes y ellos: <b>-an · -en · -en</b>. Reflexivos: <b>nos</b> levantamos, <b>se</b> levantan. Con nosotros la vocal no cambia: <i>queremos, podemos, nos acostamos</i>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿A qué hora se levantan en tu casa? {R("Nos levantamos a las siete.")}</div><div class="wline">¿Dónde comen tú y tus colegas? {R("Comemos en un restaurante.")}</div>""",
    30, """<ol><li>3A: Leer la tabla por columnas. Después, decir <i>yo</i> o <i>nosotros</i> para que el alumno diga el verbo.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres. Si no trabaja en equipo, hablar de la familia.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Nosotros se levantamos.</td><td><b>Nosotros nos levantamos.</b></td></tr>
<tr><td>¿Ustedes trabaja aquí?</td><td><b>¿Ustedes trabajan aquí?</b></td></tr>
<tr><td>Nosotros escrevemos.</td><td><b>Nosotros escribimos.</b></td></tr>
<tr><td>La gente trabajamos.</td><td><b>Trabajamos.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["34.2", "34.3"])}
{sub("A", "Escucha y repite.", "2 min", "34.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S2)}</div>
{sub("B", "Escucha y repite.", "3 min", "34.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>SONIDOS</h4><b>j</b> de garganta: <i>traba<b>j</b>amos</i> &nbsp;·&nbsp; <b>ll</b> como «i» fuerte: <i><b>ll</b>egamos, si<b>ll</b>a</i> &nbsp;·&nbsp; <b>z</b> suena «s»: <i>pi<b>z</b>arrón, ta<b>z</b>a</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li>
<li>4A/4B: Repetir dos veces. En 4B, marcar la sílaba fuerte: traba<b>ja</b>mos, tra<b>ba</b>jan.</li></ol>""")

    # Página 5
    gs = [("Nosotros", "trabajamos", "(trabajar) en México."), ("Ustedes", "comen", "(comer) a las dos."), ("Mis colegas", "escriben", "(escribir) correos."),
          ("Lucía y yo", "hablamos", "(hablar) en español."), ("Los jefes", "se levantan", "(levantarse) temprano."), ("Nosotros", "nos levantamos", "(levantarse) a las siete.")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:36mm")} {c}</li>' for i, (a, x, c) in enumerate(gs)]
    qa = [("¿A qué hora llegan?", "c"), ("¿Dónde comen ustedes?", "a"), ("¿Trabajan los sábados?", "d"), ("¿Qué hacen los viernes?", "b")]
    ans = ["a. En la fonda.", "b. Cenamos juntos.", "c. A las ocho y media.", "d. No, solo de lunes a viernes."]
    fl = "".join(f'<tr><td style="width:75mm">{i+1}. {q} {A(x, "min-width:10mm")}</td><td>{ans[i]}</td></tr>' for i, (q, x) in enumerate(qa))
    od = [("comemos / la / en / oficina", "Comemos en la oficina."), ("levantan / hora / ¿ / a / se / qué / ?", "¿A qué hora se levantan?"), ("salimos / cinco / las / a", "Salimos a las cinco.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo.", "3 min")}
<ol>{"".join(gl5)}</ol>
{sub("B", "Une.", "3 min")}
<table class="ck">{fl}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: leer cada frase completa en voz alta.</li>
<li>B: Después, el profesor dice la pregunta y el alumno contesta con su información.</li></ol>""")

    # Página 6
    rows = [("Lucía y Pedro", "8:30", "en la fonda", "5:00"), ("El señor Ramírez y los jefes", "8:00", "en la oficina", "7:00"), ("Paco y su equipo", "7:00", "en el café", "8:00")]
    bd = "<tr><th>¿Quiénes?</th><th>Llegan</th><th>Comen</th><th>Salen</th></tr>" + "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td><td>{z}</td></tr>" for a, x, y, z in rows)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta y contesta con el profesor.", "4 min")}
<table class="ck">{bd}</table>
<div class="msg"><b>A:</b> ¿A qué hora llegan Lucía y Pedro?<br><b>B:</b> Llegan a las ocho y media.<br><b>A:</b> ¿Dónde comen?<br><b>B:</b> Comen en la fonda.</div>
{sub("B", "Cuenta un día con tus colegas o tu familia: ¿a qué hora se levantan?, ¿dónde comen?, ¿qué hacen por la noche?", "6 min")}
<div class="wline">{R("Nos levantamos a las siete. Comemos en casa. Por la noche vemos series.")}</div><div class="wline"></div>
{sub("C", "¿Qué hacen ustedes los viernes?", "2 min")}
<div class="wline">Los viernes {R("salimos con amigos.")}</div>""",
    24, """<ol><li>A: cambiar de papel después de dos preguntas.</li>
<li>B: el profesor pregunta en plural (<i>¿Y ustedes?</i>) para que el alumno conteste con nosotros.</li></ol>""")

    # Página 7
    pc = [("Unidad 32", "Puedo decir fechas."), ("Unidad 33", "Puedo contestar el teléfono."),
          ("Unidad 34", "Puedo decir qué hacemos."), ("Unidad 34", "Puedo preguntar a ustedes.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Nosotros {A("vivimos", "min-width:20mm")} (vivir) en Brasil. · Mis padres {A("trabajan", "min-width:20mm")} (trabajar) mucho. · Nosotros nos {A("acostamos", "min-width:20mm")} (acostarse) tarde.</p>
<p style="margin-top:2mm"><b>2. Escribe cuatro frases sobre un día con tu familia o tus colegas.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: Unidad 35, <b>En el tianguis</b>.</p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 34.1 · En la oficina (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 34.2 · Las palabras")}
<p>{" · ".join(x.rstrip(".") for x in S2)}</p>
{sub("C", "Pista 34.3 · Las frases y los verbos")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 34 - En el trabajo")
