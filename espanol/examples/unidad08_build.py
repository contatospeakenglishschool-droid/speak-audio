# Speak! Esencial A1 - Unidad 08 "¿Dónde está?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 3): lugares de un país; existencia y ubicación: hay vs está / están; norte, sur…; qué, dónde, cuántos, cómo.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 08", audio_json=os.path.join(HERE, "audio_es-a1-unidad-08.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "el lago", "lago"), ("B", "el volcán", "volcán"), ("C", "la pirámide", "pirámide"), ("D", "la ciudad", "ciudad"),
          ("E", "la selva", "selva"), ("F", "la montaña", "montaña"), ("G", "el desierto", "desierto"), ("H", "la playa", "playa")]
BANK = sorted((w for _, w, _ in PHOTOS), key=lambda w: w.split()[1])
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Pedro", "Javier, ¿dónde está Oaxaca?"), ("Javier", "Está en el sur de México."),
          ("Pedro", "¿Y qué hay en Oaxaca?"), ("Javier", "Hay montañas, playas y una ciudad muy bonita."),
          ("Narradora", "Diálogo dos."), ("Sofía", "Pedro, ¿dónde está Cancún?"), ("Pedro", "Está en el este, en el Caribe. Hay playas muy bonitas."),
          ("Sofía", "¿Cuántas playas hay?"), ("Pedro", "¡Muchas!"),
          ("Narradora", "Diálogo tres."), ("Pedro", "Lucía, ¿cómo es Monterrey?"), ("Lucía", "Es una ciudad grande. Está en el norte, cerca de Estados Unidos."),
          ("Pedro", "¿Hay montañas?"), ("Lucía", "Sí, hay montañas muy altas. Y hay muchas empresas.")]
S082 = [w for _, w, _ in PHOTOS] + ["el norte, el sur, el este, el oeste, el centro"]
S083 = ["¿Dónde está Oaxaca?", "Está en el sur de México.", "¿Qué hay en Cancún?", "Hay playas muy bonitas.", "¿Cuántas playas hay?", "¿Cómo es Monterrey?"]

# schematic map of Mexico: 3 x 3 positions (not to scale)
CITIES = [("Tijuana", 0, 0, "noroeste"), ("Chihuahua", 1, 0, "norte"), ("Monterrey", 2, 0, "noreste"),
          ("Guadalajara", 0, 1, "oeste"), ("Ciudad de México", 1, 1, "centro"), ("Veracruz", 2, 1, "este"),
          ("Acapulco", 0, 2, "suroeste"), ("Oaxaca", 1, 2, "sur"), ("Cancún", 2, 2, "sureste")]


def mapa():
    W, H, cw, chh = 620, 250, 160, 70
    x0, y0 = 70, 30
    g = [f'<rect x="{x0}" y="{y0}" width="{3*cw}" height="{3*chh}" rx="10" fill="#e8eef0" stroke="#b9c8cd" stroke-width="1.2"/>']
    for i in (1, 2):
        g.append(f'<line x1="{x0+i*cw}" y1="{y0}" x2="{x0+i*cw}" y2="{y0+3*chh}" stroke="#fff" stroke-width="3"/>')
        g.append(f'<line x1="{x0}" y1="{y0+i*chh}" x2="{x0+3*cw}" y2="{y0+i*chh}" stroke="#fff" stroke-width="3"/>')
    for name, cx, cy, _ in CITIES:
        px, py = x0 + cx * cw + cw / 2, y0 + cy * chh + chh / 2
        g.append(f'<circle cx="{px}" cy="{py - 8}" r="5" fill="#176074"/>')
        g.append(f'<text x="{px}" y="{py + 12}" font-size="12" text-anchor="middle" fill="#1d2b30" font-family="Inter" font-weight="600">{name}</text>')
    lab = 'font-size="10" fill="#6b7f86" font-family="Inter" letter-spacing="1.5" text-anchor="middle"'
    g.append(f'<text x="{x0+1.5*cw}" y="{y0-10}" {lab}>NORTE</text><text x="{x0+1.5*cw}" y="{y0+3*chh+18}" {lab}>SUR</text>')
    g.append(f'<text x="{x0-30}" y="{y0+1.5*chh+4}" {lab}>OESTE</text><text x="{x0+3*cw+28}" y="{y0+1.5*chh+4}" {lab}>ESTE</text>')
    return f'<svg viewBox="0 0 {W} {H+20}" style="width:150mm;display:block;margin:1mm auto">{"".join(g)}</svg>'


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 08", "¿Dónde está?", "Lugares de un país: qué hay y dónde está",
                       [("PUEDES", "decir dónde está un lugar y qué hay en él"),
                        ("LENGUA", "hay … · está / están en el norte … · ¿qué?, ¿dónde?, ¿cuántos?, ¿cómo?"),
                        ("PRONUNCIACIÓN", "hay · la sílaba fuerte · z = s")])
    dirs = [("Monterrey", ["el norte", "el sur"], "el norte"), ("Oaxaca", ["el este", "el sur"], "el sur"),
            ("Cancún", ["el este", "el oeste"], "el este"), ("Guadalajara", ["el norte", "el oeste"], "el oeste")]
    dr = "".join(f'<td style="width:25%;text-align:center"><b>{c}</b><br>{ch(o, d)}</td>' for c, o, d in dirs)
    b.page(f"""{sec(1, "Calentamiento: lugares", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "08.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Mira el mapa de la página 6. ¿Dónde está? Elige.", "3 min")}
<table class="ck"><tr>{dr}</tr></table>""",
    32, """<ol><li>A: Pista 08.2 (también dice los puntos cardinales al final). Mostrar cada foto: <i>¿Qué es?</i> Todas las fotos son de lugares de México.</li>
<li>B: Abrir el mapa de la página 6 y mostrar <i>norte, sur, este, oeste, centro</i>. El alumno dice: <i>Monterrey, el norte.</i> La frase completa (<i>Está en el norte</i>) llega en la página 3.</li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿Qué haces los fines de semana?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 lugares con fotos · puntos cardinales</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Oaxaca, Cancún y Monterrey: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td><i>hay</i> × <i>está / están</i> · interrogativos</td><td>3–4</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>hay · la sílaba fuerte · z = s</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>Completar, elegir la pregunta, unir</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Mapa de México · tu país y tu ciudad</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>SIEMPRE DESPACIO</h4>Tres cosas nuevas: <i>hay</i> (existencia), <i>está / están</i> (ubicación) con los puntos cardinales, y los interrogativos <i>¿qué?, ¿dónde?, ¿cuántos / cuántas?, ¿cómo?</i>. Es la última unidad del Bloque 1: después viene el Repaso 1 (Unidades 01–08).</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro quiere conocer México. Javier, el guía, le explica dónde está Oaxaca y qué hay allí. Pedro le cuenta a Sofía cómo es Cancún, en el Caribe. Lucía le describe Monterrey: una ciudad grande en el norte, con montañas y muchas empresas.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>En Cancún tiene playas</i> ✗ → <b>En Cancún hay playas</b>: para la existencia, <b>hay</b> (no <i>tener</i>). <i>Hay la pirámide</i> ✗ → <b>Hay una pirámide</b> / <b>La pirámide está en …</b>. <i>¿Dónde es Oaxaca?</i> ✗ → <b>¿Dónde está?</b> <i>¿Cuántos playas?</i> ✗ → <b>¿Cuántas playas?</b></div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>México tiene 32 estados. <b>Teotihuacan</b>, con sus pirámides, está cerca de la Ciudad de México; el <b>Popocatépetl</b> es un volcán activo. Cancún está en la península de Yucatán, en el Caribe. El mapa de la página 6 es un esquema, no está a escala.</div>
<div class="box"><h4>AUDIO</h4>Pista 08.1 Tres diálogos (lento y natural) · Pista 08.2 Lugares y puntos cardinales · Pista 08.3 Frases</div>""")

    # Página 2
    gr = [("1", "Oaxaca está en el …", ["norte", "sur"], "sur"), ("2", "Cancún está en el …", ["este", "oeste"], "este"), ("3", "Monterrey es una ciudad …", ["grande", "pequeña"], "grande")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Javier, ¿dónde", "está", " Oaxaca?"), ("¿Y qué", "hay", " en Oaxaca?"), ("", "Hay", " montañas, playas y una ciudad muy bonita."),
          ("¿", "Cuántas", " playas hay?"), ("Lucía, ¿", "cómo", " es Monterrey?"), ("Está en el norte,", "cerca", " de Estados Unidos.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Dónde está?", "10 min")}
<p>Pedro quiere conocer México. Habla con Javier, con Sofía y con Lucía.</p>
{audiocard(["08.1 · SLOW", "08.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "08.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "08.1 · NATURAL")}
<div class="bank">cerca · cómo · Cuántas · está · Hay · hay</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, mostrar el mapa de la página 6 y buscar Oaxaca, Cancún y Monterrey.</li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Qué hay en Monterrey?</i> (montañas y muchas empresas).</li>
<li>C: Los diálogos están en la última página. El alumno es Pedro; después, cambiar.</li></ol>""")

    # Página 3
    hy = [("hay", "un / una · número · muchos", "Hay <b>una</b> pirámide. Hay <b>muchas</b> playas."), ("está", "el / la + nombre", "<b>La</b> pirámide está en el centro. Oaxaca está en el sur."),
          ("están", "los / las", "<b>Las</b> playas están en el este.")]
    th = "".join(f"<tr><td><b>{v}</b></td><td class='small'>{u}</td><td>{e}</td></tr>" for v, u, e in hy)
    qq = [("¿Qué hay?", "Hay playas."), ("¿Dónde está?", "Está en el sur."), ("¿Cuántos / Cuántas … hay?", "Hay muchas."), ("¿Cómo es?", "Es grande / bonita.")]
    tq = "".join(f"<tr><td><b>{q}</b></td><td class='small'>{a}</td></tr>" for q, a in qq)
    chk = [("En Cancún … playas.", ["hay", "tiene"], "hay"), ("Oaxaca … en el sur.", ["hay", "está"], "está"),
           ("Las pirámides … en el centro.", ["está", "están"], "están"), ("¿… volcanes hay?", ["Cuántos", "Cuántas"], "Cuántos")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: hay · está / están", "10 min")}
{sub("A", "Lee.", "3 min")}
<div class="two"><div><table style="margin:0"><tr><th colspan="3">Existencia y ubicación</th></tr>{th}</table></div>
<div><table style="margin:0"><tr><th colspan="2">Las preguntas</th></tr>{tq}</table></div></div>
<div class="box"><h4>LA REGLA</h4><b>hay</b> = existe (una cosa nueva): <i>Hay un volcán.</i> No: <i>tiene</i>. &nbsp;·&nbsp; <b>está / están</b> = el lugar de una cosa conocida (con <i>el, la, los, las</i> o un nombre): <i>Cancún está en el este.</i> &nbsp;·&nbsp; <b>en el norte / sur / este / oeste / centro</b> &nbsp;·&nbsp; <b>cuántos</b> (masculino) · <b>cuántas</b> (femenino).</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "¿Y tú? Escribe sobre tu ciudad.", "3 min")}
<div class="two"><div class="wline">Mi ciudad está en el {R("… de Brasil")}.</div><div class="wline">En mi ciudad hay {R("… (playas, montañas …)")}.</div></div>""",
    32, """<ol><li>3A: Explicar primero. En portugués se dice «tem praias»; en español, <b>hay playas</b>. <i>hay</i> no cambia (singular y plural). <i>está</i> (una cosa) / <i>están</i> (varias). <i>¿Cómo es?</i> pide una descripción.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Frases sobre la ciudad real del alumno: <i>Recife está en el noreste de Brasil. Hay playas.</i></li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>En Cancún tiene playas.</td><td><b>En Cancún hay playas.</b></td></tr>
<tr><td>Hay la pirámide en el centro.</td><td><b>La pirámide está en el centro.</b></td></tr>
<tr><td>¿Dónde es Oaxaca?</td><td><b>¿Dónde está Oaxaca?</b></td></tr>
<tr><td>¿Cuántos playas hay?</td><td><b>¿Cuántas playas hay?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["08.2", "08.3"])}
{sub("A", "Escucha y repite.", "2 min", "08.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S082)}</div>
{sub("B", "Escucha y repite.", "3 min", "08.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S083)}</div>
<div class="box"><h4>SONIDOS</h4><b>hay</b> = [ai] (la h no suena) &nbsp;·&nbsp; la sílaba fuerte: <i>vol<b>CÁN</b>, pi<b>RÁ</b>mide, <b>MÉ</b>xico, mon<b>TA</b>ña</i> &nbsp;·&nbsp; <b>z</b> = s: <i>Veracru<b>z</b></i></div>""",
    36, """<ol><li>Errores: <i>tiene playas</i> es el error más frecuente (portugués «tem»). Con <i>la / el</i> y nombres de lugares: <i>está</i>.</li>
<li>4A/4B: Repetir dos veces. <i>hay</i> suena como «ai». Marcar con la mano la sílaba fuerte; la tilde la indica.</li></ol>""")

    # Página 5
    gw = ["hay", "está", "están", "hay", "está", "hay"]
    gs = [("En Oaxaca", " montañas."), ("Monterrey", " en el norte."), ("Las playas", " en el este."), ("¿Qué", " en Cancún?"), ("La Ciudad de México", " en el centro."), ("En México", " muchos volcanes.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    qs = [("¿… está Cancún?", ["Dónde", "Qué"], "Dónde"), ("¿… hay en Oaxaca?", ["Cómo", "Qué"], "Qué"), ("¿… playas hay?", ["Cuántas", "Cuántos"], "Cuántas"), ("¿… es Monterrey?", ["Cómo", "Dónde"], "Cómo")]
    ql = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in qs)
    mt = [("¿Dónde está Tijuana?", "c", "Es grande y bonita."), ("¿Qué hay en Cancún?", "a", "Hay muchos."), ("¿Cuántos volcanes hay?", "b", "Hay playas."), ("¿Cómo es la Ciudad de México?", "d", "Está en el noroeste.")]
    mr = "".join(f'<tr><td>{i+1}. {l} &nbsp;{A(k, "min-width:9mm")}</td><td>{chr(97+i)}) {r}</td></tr>' for i, (l, k, r) in enumerate(mt))
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: hay, está o están.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Elige la pregunta.", "2 min")}
<table class="ck"><tr>{ql}</tr></table>
{sub("C", "Une.", "3 min")}
<table style="margin:0">{mr}</table>""",
    24, """<ol><li>A: Frase 3: <i>las playas</i> = varias → <i>están</i>. Frase 4: <i>¿Qué hay …?</i></li>
<li>C: Leer las respuestas completas. Pregunta 1: buscar Tijuana en el mapa de la página 6.</li></ol>""")

    # Página 6
    info = [("Tijuana", "el noroeste", "playas · está cerca de Estados Unidos"), ("Guadalajara", "el oeste", "una ciudad grande · tequila"),
            ("Veracruz", "el este", "playas · un puerto"), ("Acapulco", "el suroeste", "playas muy famosas")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{n}</b>¿Dónde está?<br>{R(d) if T else "__________"}<br>¿Qué hay?<br>{R(h) if T else "__________"}</div>' for n, d, h in info)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{mapa()}
{sub("A", "Pregunta al profesor: ¿Dónde está? ¿Qué hay? Escribe.", "7 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
{sub("B", "Contesta al profesor.", "5 min")}
<ol style="line-height:1.7"><li>¿Dónde está tu ciudad?</li><li>¿Qué hay en tu ciudad? ¿Cómo es?</li><li>¿Hay playas en tu ciudad? ¿Cuántas?</li></ol>""",
    28, """<ol><li>A: El profesor contesta con los datos en rojo, mirando el mapa. Después, el alumno pregunta por Oaxaca, Cancún o Monterrey y el profesor contesta libremente.</li>
<li>B: El alumno habla de su ciudad en Brasil: <i>Recife está en el noreste de Brasil. Hay playas.</i> Aceptar <i>noreste, sureste…</i></li></ol>""")

    # Página 7
    pc = [("Unidad 06", "Puedo decir qué quiero hacer y por qué."), ("Unidad 07", "Puedo decir qué hago en mi tiempo libre."),
          ("Unidad 08", "Puedo decir dónde está un lugar: Está en el norte …"), ("Unidad 08", "Puedo decir qué hay en un lugar: Hay …")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa: hay, está o están.</b> &nbsp; Cancún {A("está", "min-width:14mm")} en el este. · En Oaxaca {A("hay", "min-width:14mm")} montañas. · Las pirámides {A("están", "min-width:14mm")} cerca de la Ciudad de México.</p>
<p style="margin-top:2mm"><b>2. Escribe la pregunta.</b> &nbsp; {A("¿Dónde está Monterrey?", "min-width:50mm")} – Está en el norte. · {A("¿Qué hay en Cancún?", "min-width:50mm")} – Hay playas.</p>
<p style="margin-top:2mm"><b>3. Escribe tres frases sobre tu país o tu ciudad: dónde está, qué hay, cómo es.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿Dónde está tu ciudad?</i> El alumno lee las frases del ejercicio 3. Después viene el <b>Repaso 1</b> (número 09), con las Unidades 01–08.</p>""")

    b.extra("Transcripciones", f"""
{sub("08.1", "¿Dónde está? (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("08.2", "Lugares y puntos cardinales")}
<p>{" · ".join(S082)}</p>
{sub("08.3", "Las frases")}
<p>{" · ".join(S083)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 08 - Donde esta")
