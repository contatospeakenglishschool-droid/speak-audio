# Speak! Esencial A1 - Unidad 16 "Día a día" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 6): la rutina, los días, las partes del día, la hora; verbos reflexivos; ¿qué hora es? / a las…
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 16", audio_json=os.path.join(HERE, "audio_es-a1-unidad-16.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "despertarse", "despertarse"), ("B", "cenar", "cenar"), ("C", "volver a casa", "volver"), ("D", "dormir", "dormir"),
          ("E", "desayunar", "desayunar"), ("F", "trabajar", "trabajar"), ("G", "cepillarse los dientes", "cepillarse"), ("H", "ducharse", "ducharse")]
BANK = sorted(w for _, w, _ in PHOTOS)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Lucía", "Pedro, ¿a qué hora te levantas?"), ("Pedro", "Me levanto a las seis y media. Me ducho y desayuno."),
          ("Lucía", "¿Y a qué hora llegas a la oficina?"), ("Pedro", "Llego a las ocho y media."), ("Lucía", "¡Qué temprano!"),
          ("Narradora", "Diálogo dos."), ("Sofía", "Pedro, ¿qué hora es?"), ("Pedro", "Son las diez."),
          ("Sofía", "¿A las diez de la noche estudias español?"), ("Pedro", "Sí, estudio por la noche. Me acuesto a la una."),
          ("Sofía", "¿A la una? ¡Yo me acuesto a las once!"),
          ("Narradora", "Diálogo tres."), ("Pedro", "Doña Carmen, ¿qué hace usted los domingos?"),
          ("Doña Carmen", "Los domingos me levanto a las nueve y desayuno con mi familia."), ("Pedro", "¿Y por la tarde?"),
          ("Doña Carmen", "Por la tarde descanso. ¿Y usted? ¿Trabaja el sábado?"), ("Pedro", "No, el sábado juego fútbol.")]
S162 = [w for _, w, _ in PHOTOS] + ["lunes, martes, miércoles, jueves, viernes, sábado, domingo"]
S163 = ["¿Qué hora es?", "Es la una.", "Son las diez y media.", "¿A qué hora te levantas?", "Me levanto a las siete.", "Los domingos descanso."]


def clock(h, m, size=17):
    def xy(deg, r):
        a = math.radians(deg - 90)
        return 50 + r * math.cos(a), 50 + r * math.sin(a)
    hx, hy = xy((h % 12) * 30 + m * 0.5, 23)
    mx, my = xy(m * 6, 35)
    ticks = "".join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#176074" stroke-width="3"/>' % (*xy(i * 30, 39), *xy(i * 30, 44)) for i in range(12))
    return (f'<svg viewBox="0 0 100 100" width="{size*4}" height="{size*4}" style="width:{size}mm;height:{size}mm">'
            f'<circle cx="50" cy="50" r="47" fill="#fff" stroke="#176074" stroke-width="4"/>{ticks}'
            f'<line x1="50" y1="50" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#222" stroke-width="6" stroke-linecap="round"/>'
            f'<line x1="50" y1="50" x2="{mx:.1f}" y2="{my:.1f}" stroke="#222" stroke-width="3.5" stroke-linecap="round"/></svg>')


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 16", "Día a día", "La rutina y la hora",
                       [("PUEDES", "contar tu rutina y decir la hora"),
                        ("LENGUA", "me levanto · ¿qué hora es? · a las siete · los lunes"),
                        ("PRONUNCIACIÓN", "ch · d / t · los días")])
    parts = [("por la mañana", "desayunar"), ("por la tarde", "volver a casa"), ("por la noche", "cenar")]
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x, _ in parts)
    b.page(f"""{sec(1, "Calentamiento: mi día", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "16.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe una actividad para cada parte del día.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 16.2 (al final, los días de la semana). Mimar cada acción.</li>
<li>B: Respuestas libres. Ejemplo: <i>desayunar · volver a casa · cenar</i>. Atención: <b>cenar</b> = «jantar».</li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿Qué te gusta hacer?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 acciones de la rutina con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>El día de Pedro y doña Carmen: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>verbos con <i>me, te, se</i> · la hora · los días</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ch · d / t · los días</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>relojes y rutina</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>La semana de Pedro · tu rutina</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Tres cosas: los verbos con pronombre (<i>me levanto, te levantas</i>), la hora (<i>Es la una / Son las dos</i>) y <i>a las…</i>.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro cuenta su rutina a Lucía: se levanta temprano. Sofía descubre que estudia español por la noche y se acuesta tarde. Doña Carmen habla de sus domingos con la familia; Pedro juega fútbol los sábados.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4>El pronombre no se olvida: <i>Yo levanto</i> ✗ → <b>Me levanto</b>. <i>Son la una</i> ✗ → <b>Es la una</b>. <i>cenar</i> = «jantar»; en México <b>comer</b> = «almoçar». Los días son masculinos: <b>el lunes</b> (<i>na segunda-feira</i>), sin «en».</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se come tarde (entre las 2 y las 4) y la cena es ligera. En muchas ciudades la gente sale muy temprano por el tráfico. Para la hora se oye también <i>un cuarto para las tres</i> (2:45).</div>
<div class="box"><h4>AUDIO</h4>Pista 16.1 Tres diálogos (lento y natural) · Pista 16.2 La rutina y los días · Pista 16.3 Frases</div>""")

    # Página 2
    gr = [("1", "Pedro se levanta a las …", ["6:30", "8:30"], "6:30"), ("2", "Pedro se acuesta a …", ["las once", "la una"], "la una"), ("3", "Doña Carmen, el domingo por la tarde …", ["descansa", "trabaja"], "descansa")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿A qué hora te", "levantas", "?"), ("Me", "ducho", " y desayuno."), ("Son las", "diez", "."),
          ("Me", "acuesto", " a la una."), ("Los domingos me levanto a las", "nueve", "."), ("No, el", "sábado", " juego fútbol.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: Día a día", "10 min")}
<p>Pedro habla de su rutina con Lucía, con Sofía y con doña Carmen.</p>
{audiocard(["16.1 · SLOW", "16.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "16.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "16.1 · NATURAL")}
<div class="bank">acuesto · diez · ducho · levantas · nueve · sábado</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿A qué hora te levantas tú?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Cuándo estudia español Pedro?</i> (Por la noche).</li>
<li>C: Los diálogos están en la última página. Notar <i>¿Trabaja el sábado?</i> = usted.</li></ol>""")

    # Página 3
    vb = [("yo", "<b>me</b> levant<b>o</b>", "<b>me</b> acuest<b>o</b>"), ("tú", "<b>te</b> levant<b>as</b>", "<b>te</b> acuest<b>as</b>"), ("usted / él / ella", "<b>se</b> levant<b>a</b>", "<b>se</b> acuest<b>a</b>")]
    tv = "".join(f"<tr><td class='small'>{a}</td><td>{x}</td><td>{y}</td></tr>" for a, x, y in vb)
    hs = [(1, 0, "Es la una."), (3, 0, "Son las tres."), (7, 15, "Son las siete y cuarto."), (10, 30, "Son las diez y media.")]
    th = "".join(f'<td style="width:25%;text-align:center">{clock(h, m)}<br><span class="small">{t}</span></td>' for h, m, t in hs)
    chk = [("… levanto a las seis.", ["Me", "Se"], "Me"), ("… la una.", ["Es", "Son"], "Es"), ("… las cinco.", ["Es", "Son"], "Son"), ("Trabajo … lunes.", ["el", "en el"], "el")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: la rutina y la hora", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0"><tr><th></th><th>levantarse</th><th>acostarse (o → ue)</th></tr>{tv}</table>
<table class="ck" style="margin:1.5mm 0 0"><tr><th colspan="4">¿Qué hora es?</th></tr><tr>{th}</tr></table>
<div class="box"><h4>LA REGLA</h4><b>Es</b> la una; <b>Son</b> las dos, las tres … &nbsp;·&nbsp; Para decir cuándo: <b>a</b> la una, <b>a</b> las siete. &nbsp;·&nbsp; <b>El</b> lunes = un día; <b>los</b> lunes = todos. &nbsp;·&nbsp; <i>por la mañana · por la tarde · por la noche</i>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta con una frase.", "3 min")}
<div class="wline">¿A qué hora te levantas? {R("Me levanto a las siete.")}</div><div class="wline">¿Qué hora es ahora? {R("Son las nueve y media.")}</div>""",
    32, """<ol><li>3A: Explicar primero con la propia rutina: <i>Me levanto a las siete.</i> Después, los relojes. <i>y cuarto</i> = 15 min; <i>y media</i> = 30 min.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Yo levanto a las siete.</td><td><b>Me levanto a las siete.</b></td></tr>
<tr><td>Son la una.</td><td><b>Es la una.</b></td></tr>
<tr><td>Me levanto las ocho.</td><td><b>Me levanto a las ocho.</b></td></tr>
<tr><td>En el lunes trabajo.</td><td><b>El lunes trabajo.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["16.2", "16.3"])}
{sub("A", "Escucha y repite.", "2 min", "16.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S162)}</div>
{sub("B", "Escucha y repite.", "3 min", "16.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S163)}</div>
<div class="box"><h4>SONIDOS</h4><b>ch</b> = «tch» de «tchau»: <i>du<b>ch</b>o, o<b>ch</b>o, no<b>ch</b>e</i> &nbsp;·&nbsp; <b>d</b> y <b>t</b> + i sin «dj/tch»: <i><b>d</b>ía, <b>d</b>iez</i> &nbsp;·&nbsp; La fuerza: <i><b>sá</b>bado, <b>miér</b>coles, do<b>min</b>go</i></div>""",
    36, """<ol><li>Errores: pedir siempre el pronombre. Gesto: señalarse (<i>me</i>), señalar al alumno (<i>te</i>).</li>
<li>4A/4B: Repetir dos veces. <i>día</i> y <i>diez</i> se pronuncian con [d], no como en el portugués de Brasil.</li></ol>""")

    # Página 5
    cl = [(2, 0, "Son las dos."), (8, 30, "Son las ocho y media."), (1, 15, "Es la una y cuarto."), (11, 0, "Son las once.")]
    tc = "".join(f'<td style="width:25%;text-align:center">{clock(h, m)}<br>{A(t, "min-width:36mm")}</td>' for h, m, t in cl)
    gs = [("Yo", "(levantarse) a las siete.", "me levanto"), ("Tú", "(ducharse) por la mañana.", "te duchas"), ("Pedro", "(acostarse) a la una.", "se acuesta"),
          ("Usted", "(levantarse) a las nueve.", "se levanta"), ("Yo", "(desayunar) en casa.", "desayuno"), ("Lucía", "(trabajar) los viernes.", "trabaja")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:24mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    od = [("hora / es / ¿ / qué / ?", "¿Qué hora es?"), ("las / a / trabajo / nueve", "Trabajo a las nueve."), ("acuesto / a / me / once / las", "Me acuesto a las once.")]
    ol = "".join(f'<div class="wline">{x.replace(" / ¿", "").replace(" / ?", "")} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "¿Qué hora es? Escribe.", "3 min")}
<table class="ck"><tr>{tc}</tr></table>
{sub("B", "Completa con el verbo.", "3 min")}
{twocol(gl5, 3)}
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    24, """<ol><li>A: Primero decidir <i>es</i> o <i>son</i>.</li>
<li>B: Frases 5 y 6: <i>desayunar</i> y <i>trabajar</i> no usan <i>me / se</i>.</li>
<li>C: Recordar los signos <b>¿ ?</b>.</li></ol>""")

    # Página 6
    wk = [("lunes", "6:30 levantarse", "20:00 estudiar español"), ("miércoles", "8:30 oficina", "19:00 cocinar"), ("viernes", "8:30 oficina", "21:00 bailar"), ("sábado", "9:00 levantarse", "11:00 fútbol")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{d}</b><span class="small">{x}<br>{y}</span></div>' for d, x, y in wk)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "La semana de Pedro. Pregunta y contesta con el profesor.", "5 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
<div class="msg"><b>A:</b> ¿Qué hace Pedro los lunes a las ocho de la noche?<br><b>B:</b> Estudia español.</div>
{sub("B", "Tu rutina. Contesta al profesor.", "7 min")}
<ol style="line-height:1.8"><li>¿A qué hora te levantas?</li><li>¿Qué haces por la mañana?</li><li>¿A qué hora cenas?</li><li>¿A qué hora te acuestas?</li><li>¿Qué haces los sábados?</li></ol>""",
    28, """<ol><li>A: 20:00 = <i>las ocho de la noche</i>. Primero pregunta el profesor; después el alumno.</li>
<li>B: Al final, el alumno resume su día en tres frases. El profesor puede preguntar también con <i>usted</i>.</li></ol>""")

    # Página 7
    pc = [("Unidad 14", "Puedo describir a una persona."), ("Unidad 15", "Puedo decir lo que me gusta."),
          ("Unidad 16", "Puedo contar mi rutina."), ("Unidad 16", "Puedo preguntar y decir la hora.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; {A("Me", "min-width:16mm")} levanto a las seis. · {A("Son", "min-width:16mm")} las cuatro. · Ceno {A("a", "min-width:14mm")} las ocho.</p>
<p style="margin-top:2mm"><b>2. Escribe cuatro frases sobre tu día, con la hora.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿A qué hora te levantas?</i> El alumno lee las frases del ejercicio 2. En la Unidad 17: <i>¿Con qué frecuencia?</i></p>""")

    b.extra("Transcripciones", f"""
{sub("16.1", "Día a día (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("16.2", "La rutina y los días")}
<p>{" · ".join(S162)}</p>
{sub("16.3", "Las frases")}
<p>{" · ".join(S163)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 16 - Dia a dia")
