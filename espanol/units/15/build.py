# Speak! Esencial A1 - Unidad 15 "Me gusta" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 5): gustos e intereses; gustar / encantar; a mí también / tampoco / sí / no.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 15", audio_json=os.path.join(HERE, "audio_es-a1-unidad-15.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank, article ignored (rule 2026-11-23)
PHOTOS = [("A", "correr", "correr"), ("B", "bailar", "bailar"), ("C", "viajar", "viajar"), ("D", "el fútbol", "futbol"),
          ("E", "cocinar", "cocinar"), ("F", "nadar", "nadar"), ("G", "el cine", "cine"), ("H", "leer", "leer")]
BANK = sorted((w for _, w, _ in PHOTOS), key=lambda w: w.split()[-1])
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Sofía", "Pedro, ¿qué te gusta hacer los fines de semana?"),
          ("Pedro", "Me gusta cocinar y me encanta bailar."), ("Sofía", "¡A mí también me encanta bailar!"),
          ("Pedro", "¿Te gusta correr?"), ("Sofía", "No, no me gusta."), ("Pedro", "A mí tampoco."),
          ("Narradora", "Diálogo dos."), ("Lucía", "Pedro, ¿te gustan las películas mexicanas?"),
          ("Pedro", "Sí, me gustan mucho. ¿Y a ti?"), ("Lucía", "A mí no. Me gustan las series."),
          ("Javier", "A mí sí me gustan las películas."),
          ("Narradora", "Diálogo tres."), ("Paco", "¿Le gusta el café, Pedro?"), ("Pedro", "¡Me encanta! Y me gustan mucho sus tacos."),
          ("Paco", "Muchas gracias. ¿Y el fútbol?"), ("Pedro", "Soy brasileño: ¡me encanta el fútbol!"), ("Paco", "¡A mí también!")]
S152 = [w for _, w, _ in PHOTOS] + ["la música, el café, los tacos, las series"]
S153 = ["¿Qué te gusta hacer?", "Me gusta cocinar.", "Me encanta bailar.", "Me gustan las series.", "A mí también.", "A mí tampoco."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 15", "Me gusta", "Gustos e intereses",
                       [("PUEDES", "decir lo que te gusta y reaccionar"),
                        ("LENGUA", "me gusta / me gustan · me encanta · a mí también / tampoco"),
                        ("PRONUNCIACIÓN", "gu · c = [s] · la v")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br><span class="small">{y}</span><br>{A("", "min-width:30mm")}</td>' for x, y in [("Me encanta.", "+ + +"), ("Me gusta.", "+ +"), ("No me gusta.", "–")])
    b.page(f"""{sec(1, "Calentamiento: el tiempo libre", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "15.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe una actividad en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 15.2 (al final, cuatro cosas más). Hacer gestos para cada actividad.</li>
<li>B: Respuestas libres. Ejemplo: <i>Me encanta viajar. No me gusta correr.</i> Dar la frase; la gramática viene después.</li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿Cómo eres?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 actividades con fotos · mis gustos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Gustos de Pedro, Sofía, Lucía y Paco: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td><i>gustar / encantar</i> · <i>también / tampoco</i></td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>gu · c = [s] · v</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>gusta / gustan · reaccionar</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿Y a ti? · una pequeña encuesta</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Dos cosas: <i>me gusta / me gustan</i> (y <i>me encanta</i>) y las reacciones (<i>a mí también, a mí tampoco, a mí sí, a mí no</i>).</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro y Sofía descubren que a los dos les encanta bailar y no les gusta correr. Lucía prefiere las series; Javier, las películas. En el café, Paco y Pedro comparten dos pasiones: el café y el fútbol.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Yo gusto de café</i> ✗ → <b>Me gusta el café</b>: la cosa es el sujeto. Sin «de» y con artículo. <i>Yo también no</i> ✗ → <b>A mí tampoco</b>. <i>Me gusta los tacos</i> ✗ → <b>Me gustan los tacos</b>. «Adoro» existe, pero es más natural <b>me encanta</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México y en gran parte de América Latina se oye <b>fútbol</b> (con acento en la u); en algunos países, <i>futbol</i>. Para «piscina», muchas personas dicen <b>alberca</b> (México) y <b>pileta</b> (Argentina). <b>Película</b> informal en México: <i>una peli</i>.</div>
<div class="box"><h4>AUDIO</h4>Pista 15.1 Tres diálogos (lento y natural) · Pista 15.2 Actividades · Pista 15.3 Frases</div>""")

    # Página 2
    gr = [("1", "A Sofía y a Pedro … bailar.", ["les encanta", "no les gusta"], "les encanta"), ("2", "A Lucía le gustan …", ["las series", "las películas"], "las series"), ("3", "A Paco y a Pedro les encanta …", ["el fútbol", "correr"], "el fútbol")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Me", "encanta", " bailar."), ("¿Te", "gusta", " correr?"), ("A mí", "tampoco", "."),
          ("Sí, me", "gustan", " mucho."), ("A mí", "sí", " me gustan las películas."), ("¿", "Le", " gusta el café, Pedro?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: Me gusta", "10 min")}
<p>Pedro habla de sus gustos con Sofía, con Lucía y Javier, y con Paco.</p>
{audiocard(["15.1 · SLOW", "15.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "15.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "15.1 · NATURAL")}
<div class="bank">encanta · gusta · gustan · Le · sí · tampoco</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿Qué te gusta hacer a ti?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿A Sofía le gusta correr?</i> (No).</li>
<li>C: Los diálogos están en la última página. Notar que Paco usa <b>usted</b>: <i>¿Le gusta…?</i></li></ol>""")

    # Página 3
    gu = [("(a mí)", "me", "gusta", "gustan"), ("(a ti)", "te", "gusta", "gustan"), ("(a él, ella, usted)", "le", "gusta", "gustan"),
          ("(a nosotros)", "nos", "gusta", "gustan"), ("(a ellos, ustedes)", "les", "gusta", "gustan")]
    tg = "".join(f"<tr><td class='small'>{a}</td><td><b>{p}</b></td><td>{x} el café / bailar</td><td>{y} los tacos</td></tr>" for a, p, x, y in gu)
    re_ = [("Me gusta el cine.", "A mí <b>también</b>.", "A mí <b>no</b>."), ("No me gusta correr.", "A mí <b>tampoco</b>.", "A mí <b>sí</b>.")]
    tre = "".join(f"<tr><td>{a}</td><td>{x}</td><td>{y}</td></tr>" for a, x, y in re_)
    chk = [("Me … la música.", ["gusta", "gustan"], "gusta"), ("Me … las series.", ["gusta", "gustan"], "gustan"), ("¿… gusta leer, Ana? (tú)", ["Te", "Le"], "Te"), ("– No me gusta. – A mí …", ["también", "tampoco"], "tampoco")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: gustar y encantar", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0"><tr><th></th><th></th><th>una cosa o verbo</th><th>dos o más cosas</th></tr>{tg}</table>
<table style="margin:1.5mm 0 0"><tr><th>frase</th><th>igual que yo</th><th>diferente</th></tr>{tre}</table>
<div class="box"><h4>LA REGLA</h4><b>gusta</b> + el/la … o verbo &nbsp;·&nbsp; <b>gustan</b> + los/las … &nbsp;·&nbsp; <i>encantar</i> funciona igual y significa «mucho, mucho»: sin <i>mucho</i>. &nbsp;·&nbsp; Con la cosa, siempre artículo: <i>Me gusta <b>el</b> café.</i></div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta con una frase.", "3 min")}
<div class="wline">¿Qué te gusta hacer? {R("Me gusta leer y viajar.")}</div><div class="wline">¿Qué comida te encanta? {R("Me encantan los tacos.")}</div>""",
    32, """<ol><li>3A: Explicar primero con «agradar»: <i>El café me agrada</i>. La cosa es el sujeto. Dibujar flechas en la pantalla.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres. Reaccionar: <i>¡A mí también!</i></li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Yo gusto de café.</td><td><b>Me gusta el café.</b></td></tr>
<tr><td>Me gusta los tacos.</td><td><b>Me gustan los tacos.</b></td></tr>
<tr><td>Me encanta mucho bailar.</td><td><b>Me encanta bailar.</b></td></tr>
<tr><td>Yo también no.</td><td><b>A mí tampoco.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["15.2", "15.3"])}
{sub("A", "Escucha y repite.", "2 min", "15.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S152)}</div>
{sub("B", "Escucha y repite.", "3 min", "15.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S153)}</div>
<div class="box"><h4>SONIDOS</h4><b>gu</b> + a = [gu]: <i><b>gu</b>sta</i> &nbsp;·&nbsp; <b>c</b> + i = [s]: <i><b>c</b>ine, co<b>c</b>inar</i> &nbsp;·&nbsp; <b>v</b> = <b>b</b>: <i><b>v</b>iajar</i> &nbsp;·&nbsp; <i>ta<b>mbién</b>, tam<b>po</b>co</i>: la fuerza en la sílaba marcada</div>""",
    36, """<ol><li>Errores: el más frecuente es <i>yo gusto</i>. Corregir siempre con la mano: primero <i>me</i>, después <i>gusta</i>.</li>
<li>4A/4B: Repetir dos veces.</li></ol>""")

    # Página 5
    gs = [("Me", "el cine.", "gusta"), ("Me", "las películas.", "gustan"), ("¿Te", "cocinar?", "gusta"),
          ("A Lucía le", "las series.", "gustan"), ("A Paco le", "el café.", "gusta"), ("Nos", "los tacos.", "gustan")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:18mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    rx = [("Me encanta viajar. (+)", "A mí también."), ("No me gusta nadar. (–)", "A mí tampoco."), ("Me gusta correr. (–)", "A mí no."), ("No me gusta el fútbol. (+)", "A mí sí.")]
    rl = [f'<li value="{i+1}">{a} → {A(x, "min-width:30mm")}</li>' for i, (a, x) in enumerate(rx)]
    od = [("gusta / me / música / la", "Me gusta la música."), ("gustan / te / ¿ / series / las / ?", "¿Te gustan las series?"), ("encanta / le / leer", "Le encanta leer.")]
    ol = "".join(f'<div class="wline">{x.replace(" / ¿", "").replace(" / ?", "")} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: gusta o gustan.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Reacciona. (+) = a ti te gusta; (–) = no te gusta.", "3 min")}
{twocol(rl, 2)}
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    24, """<ol><li>A: Mirar la palabra que sigue: singular, plural o verbo.</li>
<li>B: Primero leer la frase, después mirar el signo.</li>
<li>C: Frase 2: recordar los signos <b>¿ ?</b>.</li></ol>""")

    # Página 6
    cs = [("Me encanta cocinar.", "comida"), ("No me gusta el fútbol.", "deporte"), ("Me gustan las películas.", "cine"), ("No me gusta bailar.", "música")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{t}</b><span class="small">«{s}»</span></div>' for s, t in cs)
    sv = ["viajar", "el café", "leer", "las series", "correr"]
    tsv = "".join(f"<tr><td>{x}</td><td></td><td></td></tr>" for x in sv)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "El profesor lee una frase. Reacciona.", "4 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
{sub("B", "Pregunta al profesor. Escribe + o –.", "8 min")}
<table class="ck"><tr><th>¿Te gusta …? / ¿Te gustan …?</th><th style="width:28mm">yo</th><th style="width:28mm">mi profesor</th></tr>{tsv}</table>
<div class="msg"><b>A:</b> ¿Te gusta viajar?<br><b>B:</b> Sí, me encanta. ¿Y a ti?<br><b>A:</b> A mí también.</div>""",
    28, """<ol><li>A: Leer cada frase. El alumno reacciona con la verdad y da otra información: <i>A mí tampoco. Me gusta el tenis.</i></li>
<li>B: Al final, el alumno resume: <i>A nosotros nos gusta viajar.</i></li></ol>""")

    # Página 7
    pc = [("Unidad 13", "Puedo presentar a mi familia."), ("Unidad 14", "Puedo describir a una persona."),
          ("Unidad 15", "Puedo decir lo que me gusta y lo que no."), ("Unidad 15", "Puedo reaccionar: a mí también / tampoco.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Me {A("gustan", "min-width:16mm")} los perros. · Me {A("gusta", "min-width:16mm")} nadar. · – No me gusta el frío. – A mí {A("tampoco", "min-width:18mm")}.</p>
<p style="margin-top:2mm"><b>2. Escribe cuatro frases: dos cosas que te gustan y dos que no.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿Qué te gusta hacer?</i> El alumno lee las frases del ejercicio 2. En la Unidad 16: <i>Día a día</i>.</p>""")

    b.extra("Transcripciones", f"""
{sub("15.1", "Me gusta (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("15.2", "Las actividades")}
<p>{" · ".join(S152)}</p>
{sub("15.3", "Las frases")}
<p>{" · ".join(S153)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 15 - Me gusta")
