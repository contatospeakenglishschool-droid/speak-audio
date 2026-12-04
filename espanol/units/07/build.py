# Speak! Esencial A1 - Unidad 07 "¿Qué haces?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 2): actividades de tiempo libre; presente regular -ar / -er / -ir (singular); artículos el / la / los / las · un / una.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 07", audio_json=os.path.join(HERE, "audio_es-a1-unidad-07.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "escribir", "escribir"), ("B", "bailar", "bailar"), ("C", "leer", "leer"), ("D", "cocinar", "cocinar"),
          ("E", "nadar", "nadar"), ("F", "correr", "correr"), ("G", "escuchar música", "escuchar música"), ("H", "caminar", "caminar")]
BANK = sorted(w for _, w, _ in PHOTOS)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Lucía", "Pedro, ¿qué haces los fines de semana?"), ("Pedro", "Corro en el parque y cocino. ¿Y tú?"),
          ("Lucía", "Yo bailo salsa y leo mucho."),
          ("Narradora", "Diálogo dos."), ("Sofía", "Pedro, ¿escuchas música en español?"), ("Pedro", "Sí, escucho música mexicana. ¿Y tú?"),
          ("Sofía", "Yo escribo un blog sobre México."), ("Pedro", "¿Un blog? ¡Qué interesante!"),
          ("Narradora", "Diálogo tres."), ("Pedro", "Doña Carmen, ¿qué hace usted los domingos?"),
          ("Doña Carmen", "Camino en el parque y como con mi familia. ¿Y usted?"), ("Pedro", "Yo nado en una alberca cerca de aquí."), ("Doña Carmen", "¡Qué bien!")]
S072 = [w for _, w, _ in PHOTOS]
S073 = ["¿Qué haces los fines de semana?", "Corro en el parque.", "Bailo salsa y leo mucho.", "Escribo un blog.", "¿Qué hace usted los domingos?", "Nado en una alberca."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 07", "¿Qué haces?", "Hablar de tu tiempo libre",
                       [("PUEDES", "decir qué haces en tu tiempo libre y preguntar a otras personas"),
                        ("LENGUA", "bailo, bailas, baila · como · escribo · el / la / los / las · un / una"),
                        ("PRONUNCIACIÓN", "la o final · rr · ce, ci = s")])
    me = "".join(f'<td style="text-align:center">☐<br><span class="small">{w}</span></td>' for w in ["bailar", "cocinar", "correr", "leer", "nadar", "escuchar música"])
    b.page(f"""{sec(1, "Calentamiento: tiempo libre", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "07.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Y tú? ¿Qué te gusta hacer? Marca.", "3 min")}
<table class="ck"><tr>{me}</tr></table>""",
    32, """<ol><li>A: Pista 07.2. Mostrar cada foto con un gesto. Recordar la Unidad 06: son infinitivos (-ar, -er, -ir). Separar en la pizarra o en un papel: <b>-ar</b> (bailar, caminar…), <b>-er</b> (correr, leer), <b>-ir</b> (escribir).</li>
<li>B: El alumno marca y dice solo el verbo. <i>Te gusta</i> en la instrucción es una frase hecha; <i>gustar</i> llega en la Unidad 15.</li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿Qué quieres hacer el sábado?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 actividades de tiempo libre con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>¿Qué haces los fines de semana? Tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>Presente regular -ar / -er / -ir (singular) · artículos</td><td>3–4</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>La o final · rr · ce, ci = s</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>Completar verbos, artículos, unir</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>El fin de semana de cuatro personas · preguntas personales</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>SIEMPRE DESPACIO</h4>Dos cosas nuevas: el presente de los verbos regulares en singular (<i>yo bailo, tú bailas, él / ella / usted baila</i>, y lo mismo con -er e -ir) y los artículos <i>el, la, los, las / un, una</i>. Los verbos que el alumno ya usa (<i>trabajar</i>, Unidad 04) siguen la misma regla. <i>haces / hace</i> se aprenden como frase hecha.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Es lunes. Lucía le pregunta a Pedro qué hace los fines de semana: corre en el parque y cocina; ella baila salsa y lee. Sofía escribe un blog sobre México. Doña Carmen camina en el parque y come con su familia los domingos; Pedro nada en una alberca cerca de casa.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Yo bailar salsa</i> ✗ → <b>Yo bailo salsa</b>: el verbo cambia. <i>en o parque</i> ✗ → <b>en el parque</b>; <i>os fines de semana</i> ✗ → <b>los fines de semana</b>. Los artículos son <b>el, la, los, las</b> (no <i>o, a, os, as</i>) y <b>un, una</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>La piscina se llama <b>alberca</b> en México, <b>pileta</b> en Argentina y <b>piscina</b> en España y otros países. En la Ciudad de México mucha gente corre o camina en el <b>Bosque de Chapultepec</b>, y el domingo es el día de comer en familia.</div>
<div class="box"><h4>AUDIO</h4>Pista 07.1 Tres diálogos (lento y natural) · Pista 07.2 Actividades · Pista 07.3 Frases</div>""")

    # Página 2
    gr = [("1", "Lucía, los fines de semana …", ["baila salsa", "corre"], "baila salsa"), ("2", "Sofía escribe …", ["un blog", "un libro"], "un blog"), ("3", "Doña Carmen, los domingos …", ["nada", "camina"], "camina")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("", "Corro", " en el parque y cocino."), ("Yo bailo salsa y", "leo", " mucho."), ("Pedro, ¿", "escuchas", " música en español?"),
          ("Yo escribo", "un", " blog sobre México."), ("Camino en", "el", " parque."), ("Yo", "nado", " en una alberca.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Qué haces los fines de semana?", "10 min")}
<p>Pedro habla del tiempo libre con Lucía, con Sofía y con doña Carmen.</p>
{audiocard(["07.1 · SLOW", "07.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "07.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "07.1 · NATURAL")}
<div class="bank">Corro · el · escuchas · leo · nado · un</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿Qué haces tú los fines de semana?</i> (respuesta libre, solo el verbo).</li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Y Pedro? ¿Qué hace?</i> (corre, cocina, nada). <i>Alberca</i> = piscina en México.</li>
<li>C: Los diálogos están en la última página. El alumno es Pedro; después, cambiar.</li></ol>""")

    # Página 3
    vb = [("yo", "bail<b>o</b>", "com<b>o</b>", "escrib<b>o</b>"), ("tú", "bail<b>as</b>", "com<b>es</b>", "escrib<b>es</b>"), ("él / ella / usted", "bail<b>a</b>", "com<b>e</b>", "escrib<b>e</b>")]
    tv = "".join(f"<tr><td>{p}</td><td>{a}</td><td>{e}</td><td>{i}</td></tr>" for p, a, e, i in vb)
    ar = [("el parque", "la música", "<b>un</b> blog"), ("los fines de semana", "las clases", "<b>una</b> alberca")]
    ta = "".join(f"<tr><td>{a}</td><td>{b_}</td><td>{c}</td></tr>" for a, b_, c in ar)
    chk = [("Yo … salsa.", ["bailo", "baila"], "bailo"), ("Doña Carmen … en el parque.", ["camino", "camina"], "camina"),
           ("¿Tú … un blog?", ["escribes", "escribe"], "escribes"), ("Corro en … parque.", ["el", "la"], "el")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: el presente · los artículos", "10 min")}
{sub("A", "Lee.", "3 min")}
<div class="two"><div><table style="margin:0"><tr><th></th><th>bailar</th><th>comer</th><th>escribir</th></tr>{tv}</table></div>
<div><table style="margin:0"><tr><th>♂ masculino</th><th>♀ femenino</th><th>uno cualquiera</th></tr>{ta}</table></div></div>
<div class="box"><h4>LA REGLA</h4>Presente: quita <b>-ar / -er / -ir</b> y pon la terminación: yo <b>-o</b> · tú <b>-as / -es</b> · él, ella, usted <b>-a / -e</b>. &nbsp;·&nbsp; Artículos: <b>el, la, los, las</b> (como <i>o, a, os, as</i> en portugués) y <b>un, una</b>: <i>en <b>el</b> parque</i>, <i><b>un</b> blog</i>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "¿Y tú? Escribe dos frases.", "3 min")}
<div class="two"><div class="wline">Los fines de semana {R("corro / leo / …")}.</div><div class="wline">Los domingos {R("como con mi familia / …")}.</div></div>""",
    32, """<ol><li>3A: Explicar primero. Solo el singular (el plural llega más adelante). <i>-er</i> e <i>-ir</i> son iguales en singular. El verbo de la Unidad 04 sigue la regla: <i>trabajo, trabajas, trabaja</i>. Artículos: comparar con el portugués; <i>el</i> no es <i>o</i>.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Frases reales del alumno.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Yo bailar salsa.</td><td><b>Yo bailo salsa.</b></td></tr>
<tr><td>Lucía bailo salsa.</td><td><b>Lucía baila salsa.</b></td></tr>
<tr><td>Corro en o parque.</td><td><b>Corro en el parque.</b></td></tr>
<tr><td>Os fines de semana leo.</td><td><b>Los fines de semana leo.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["07.2", "07.3"])}
{sub("A", "Escucha y repite.", "2 min", "07.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S072)}</div>
{sub("B", "Escucha y repite.", "3 min", "07.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S073)}</div>
<div class="box"><h4>SONIDOS</h4>la <b>o</b> final es <b>o</b>: <i>bail<b>o</b>, le<b>o</b>, com<b>o</b></i> &nbsp;·&nbsp; <b>rr</b> fuerte: <i>co<b>rr</b>o, co<b>rr</b>er</i> &nbsp;·&nbsp; <b>ce, ci</b> = s: <i>co<b>ci</b>no, ha<b>ce</b>s</i></div>""",
    36, """<ol><li>Errores: el error más común es no cambiar el verbo (<i>yo bailar</i>). Con <i>Lucía</i>, <i>él</i> o <i>usted</i>: <b>-a / -e</b>.</li>
<li>4A/4B: Repetir dos veces. La <b>o</b> final no se convierte en «u»: <i>bailo</i>, no «bailu». La <b>rr</b> vibra varias veces, con la lengua (no en la garganta).</li></ol>""")

    # Página 5
    gw = ["cocino", "lees", "escribe", "corre", "come", "bailas"]
    gs = [("Yo", " los domingos. (cocinar)"), ("¿Tú", " mucho? (leer)"), ("Sofía", " un blog. (escribir)"), ("Pedro", " en el parque. (correr)"), ("Doña Carmen", " con su familia. (comer)"), ("Lucía, ¿", " salsa? (bailar)")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    aw = [("el", "parque"), ("la", "música"), ("los", "domingos"), ("un", "blog"), ("una", "alberca"), ("las", "clases")]
    al = "".join(f'<td style="width:16%;text-align:center">{A(a, "min-width:12mm")} {n}</td>' for a, n in aw)
    mt = [("¿Qué haces los fines de semana?", "c", "Camino en el parque."), ("¿Qué hace usted los domingos?", "a", "Sí, música mexicana."),
          ("¿Escuchas música?", "b", "Corro y cocino.")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Escribe el artículo: el, la, los, las, un, una.", "3 min")}
<table class="ck"><tr>{al}</tr></table>
{sub("C", "Une.", "2 min")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A: El infinitivo está entre paréntesis. Frase 6: Lucía es amiga → tú → <i>bailas</i>.</li>
<li>B: En la 4 y la 5 también es posible <i>el / la</i> en otro contexto; aquí, como en el diálogo: <i>un blog, una alberca</i>.</li></ol>""")

    # Página 6
    ppl = [("Lucía", "baila salsa · lee mucho"), ("Javier", "viaja · camina en la montaña"), ("Doña Carmen", "camina en el parque · come con su familia"), ("Paco", "cocina · escucha música")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{n}</b><span class="small">Los fines de semana:</span><br>{R(d) if T else "________________<br>________________"}</div>' for n, d in ppl)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta al profesor. ¿Qué hace los fines de semana? Escribe.", "7 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
<div class="msg"><b>A:</b> ¿Qué hace Lucía los fines de semana?<br><b>B:</b> Baila salsa y lee mucho.<br><b>A:</b> ¿Y Javier?</div>
{sub("B", "Contesta al profesor.", "5 min")}
<ol style="line-height:1.8"><li>¿Qué haces los fines de semana?</li><li>¿Qué haces los domingos?</li><li>¿Escuchas música en español?</li><li>¿Lees mucho? ¿Cocinas?</li></ol>""",
    28, """<ol><li>A: El profesor contesta con los datos en rojo; el alumno escribe con <i>-a / -e</i> (él, ella). Después, el alumno cuenta: <i>Lucía baila salsa.</i></li>
<li>B: Respuestas libres con <i>yo -o</i>. Después, el alumno pregunta al profesor: <i>¿Y tú? ¿Qué haces …?</i></li></ol>""")

    # Página 7
    pc = [("Unidad 05", "Puedo decir mi edad, mi teléfono y mi correo."), ("Unidad 06", "Puedo decir qué quiero hacer y por qué."),
          ("Unidad 07", "Puedo decir qué hago en mi tiempo libre."), ("Unidad 07", "Puedo usar el, la, los, las, un, una.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    hv = [("Yo", "camino", "(caminar)"), ("Tú", "corres", "(correr)"), ("Javier", "escribe", "(escribir)"), ("Usted", "cocina", "(cocinar)")]
    hl = " · ".join(f"{p} {A(v, 'min-width:16mm')} {i}" for p, v, i in hv)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa con el verbo.</b> &nbsp; {hl}</p>
<p style="margin-top:2mm"><b>2. Completa con el artículo.</b> &nbsp; Leo {A("un", "min-width:10mm")} libro. · Corro en {A("el", "min-width:10mm")} parque. · {A("Los", "min-width:10mm")} domingos como con mi familia.</p>
<p style="margin-top:2mm"><b>3. Escribe: ¿Qué haces los fines de semana? (3 frases)</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿Qué haces los fines de semana?</i> El alumno lee las frases del ejercicio 3. En la Unidad 08: <i>¿Dónde está?</i> (lugares, <i>hay</i> y <i>está</i>).</p>""")

    b.extra("Transcripciones", f"""
{sub("07.1", "¿Qué haces los fines de semana? (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("07.2", "Actividades")}
<p>{" · ".join(S072)}</p>
{sub("07.3", "Las frases")}
<p>{" · ".join(S073)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 07 - Que haces")
