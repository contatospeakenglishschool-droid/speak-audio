# Speak! Esencial A1 - Unidad 10 "¿Qué tiempo hace?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 3): el tiempo, el clima, las estaciones; muy / mucho / mucha / muchos / muchas; la sílaba fuerte.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 10", audio_json=os.path.join(HERE, "audio_es-a1-unidad-10.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "hace frío", "frío"), ("B", "nieva", "nieva"), ("C", "hace viento", "viento"), ("D", "está nublado", "nublado"),
          ("E", "llueve", "llueve"), ("F", "hace sol", "sol"), ("G", "hace calor", "calor"), ("H", "hay tormenta", "tormenta")]
BANK = sorted(w for _, w, _ in PHOTOS)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Lucía", "¡Buenos días, Pedro! ¡Qué frío!"), ("Pedro", "Sí, hace mucho frío. ¿Cuántos grados hay?"),
          ("Lucía", "Estamos a diez grados. ¿Qué tiempo hace en Recife ahora?"), ("Pedro", "Hace mucho calor. Estamos a treinta y dos grados."),
          ("Narradora", "Diálogo dos."), ("Pedro", "Javier, ¿qué tiempo hace en Oaxaca en enero?"), ("Javier", "Hace sol y hace calor. No llueve mucho."),
          ("Pedro", "¿Y en Monterrey?"), ("Javier", "En invierno hace mucho frío. A veces nieva en las montañas."),
          ("Narradora", "Diálogo tres."), ("Sofía", "En Madrid, en diciembre, hace mucho frío. Es invierno."), ("Pedro", "¡En Brasil, en diciembre, es verano!"),
          ("Sofía", "¡Qué diferente! ¿Y llueve mucho?"), ("Pedro", "En Recife, sí. Pero las playas son muy bonitas.")]
S102 = [w for _, w, _ in PHOTOS] + ["la primavera, el verano, el otoño, el invierno"]
S103 = ["¿Qué tiempo hace?", "Hace mucho calor.", "Estamos a diez grados.", "En invierno hace mucho frío.", "No llueve mucho.", "Las playas son muy bonitas."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 10", "¿Qué tiempo hace?", "El tiempo, el clima y las estaciones",
                       [("PUEDES", "hablar del tiempo y del clima de tu ciudad"),
                        ("LENGUA", "hace calor · llueve · está nublado · muy bonito · mucho frío"),
                        ("PRONUNCIACIÓN", "la sílaba fuerte · ll · ñ")])
    th = [("35 °C", "hace calor"), ("3 °C", "hace frío"), ("29 °C", "hace calor"), ("8 °C", "hace frío")]
    tr = "".join(f'<td style="width:25%;text-align:center"><b style="font-size:13pt">{t}</b><br>{ch(["hace frío", "hace calor"], a)}</td>' for t, a in th)
    b.page(f"""{sec(1, "Calentamiento: el tiempo", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "10.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Frío o calor? Elige.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 10.2 (al final, las cuatro estaciones). Mostrar cada foto con un gesto: frotarse los brazos (frío), abanicarse (calor), la mano como lluvia.</li>
<li>B: Preguntar también: <i>¿Y hoy? ¿Qué tiempo hace en tu ciudad?</i> Respuesta corta: <i>Hace calor.</i></li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿Dónde está tu ciudad?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 expresiones del tiempo con fotos · temperaturas</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Frío en México, calor en Brasil: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td><i>hace / llueve / está</i> · <i>muy</i> × <i>mucho</i></td><td>3–4</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>La sílaba fuerte · ll · ñ</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>Completar, muy / mucho, unir</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>El tiempo hoy en cuatro ciudades · tu ciudad</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>EMPIEZA EL BLOQUE 2</h4>Tres cosas nuevas: las expresiones del tiempo (<i>hace calor, llueve, está nublado</i>), las estaciones, y la diferencia entre <i>muy</i> y <i>mucho / mucha / muchos / muchas</i>. <i>hay</i> y <i>está</i> (Unidad 08) vuelven a aparecer.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Es diciembre y en la Ciudad de México hace frío por la mañana. Pedro le cuenta a Lucía que en Recife hace calor. Javier le explica el clima de Oaxaca y de Monterrey. Sofía se sorprende: en Madrid es invierno, ¡y en Brasil es verano!</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Hace muy calor</i> ✗ → <b>Hace mucho calor</b>: <i>calor</i> es un sustantivo. <i>Está calor</i> ✗ → <b>Hace calor</b>. <i>Llueve muy</i> ✗ → <b>Llueve mucho</b>. <i>Mucho bonito</i> ✗ → <b>muy bonito</b>. Regla: <b>muy</b> + adjetivo; <b>mucho</b> + sustantivo o después del verbo.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En la Ciudad de México hay <b>temporada de lluvias</b> (de mayo a octubre): llueve casi todas las tardes. En invierno las mañanas son frías y las tardes, agradables. En América Latina se usan los grados <b>Celsius</b>. Las estaciones del hemisferio sur son al revés: diciembre es verano en Brasil, Chile y Argentina.</div>
<div class="box"><h4>AUDIO</h4>Pista 10.1 Tres diálogos (lento y natural) · Pista 10.2 El tiempo y las estaciones · Pista 10.3 Frases</div>""")

    # Página 2
    gr = [("1", "En la Ciudad de México estamos a …", ["10 grados", "32 grados"], "10 grados"), ("2", "En Oaxaca, en enero, …", ["hace sol", "nieva"], "hace sol"), ("3", "En Madrid, en diciembre, es …", ["verano", "invierno"], "invierno")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Sí, hace", "mucho", " frío."), ("¿Qué", "tiempo", " hace en Recife ahora?"), ("Hace sol y hace calor. No", "llueve", " mucho."),
          ("A veces", "nieva", " en las montañas."), ("¡En Brasil, en diciembre, es", "verano", "!"), ("Las playas son", "muy", " bonitas.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Qué tiempo hace?", "10 min")}
<p>Es diciembre. Pedro habla del tiempo con Lucía, con Javier y con Sofía.</p>
{audiocard(["10.1 · SLOW", "10.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "10.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "10.1 · NATURAL")}
<div class="bank">llueve · mucho · muy · nieva · tiempo · verano</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿En diciembre hace frío o calor en Brasil?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Qué tiempo hace en Recife?</i> (mucho calor, 32 grados).</li>
<li>C: Los diálogos están en la última página. El alumno es Pedro; después, cambiar.</li></ol>""")

    # Página 3
    ti = [("hace", "calor · frío · sol · viento · buen tiempo"), ("verbo", "llueve · nieva"), ("está", "nublado"), ("hay", "tormenta · nubes"), ("grados", "Estamos a 10 grados.")]
    tt = "".join(f"<tr><td><b>{a}</b></td><td>{b_}</td></tr>" for a, b_ in ti)
    mm = [("muy", "+ adjetivo", "muy bonito, muy grande"), ("mucho / mucha", "+ sustantivo", "mucho calor, mucha lluvia"), ("muchos / muchas", "+ plural", "muchas playas"), ("verbo + mucho", "", "llueve mucho")]
    tm = "".join(f"<tr><td><b>{a}</b></td><td class='small'>{b_}</td><td>{c}</td></tr>" for a, b_, c in mm)
    chk = [("Hace … calor.", ["muy", "mucho"], "mucho"), ("Oaxaca es … bonita.", ["muy", "mucho"], "muy"), ("En verano llueve …", ["muy", "mucho"], "mucho"), ("En Cancún hay … playas.", ["muchos", "muchas"], "muchas")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: el tiempo · muy / mucho", "10 min")}
{sub("A", "Lee.", "3 min")}
<div class="two"><div><table style="margin:0"><tr><th colspan="2">¿Qué tiempo hace?</th></tr>{tt}</table></div>
<div><table style="margin:0"><tr><th colspan="3">muy / mucho</th></tr>{tm}</table></div></div>
<div class="box"><h4>LA REGLA</h4>El tiempo: <b>hace</b> + calor / frío / sol / viento (no <i>está calor</i>) · <b>llueve</b>, <b>nieva</b> · <b>está nublado</b>. &nbsp;·&nbsp; <b>muy</b> va con adjetivos: <i>muy bonito</i>. <b>mucho</b> va con sustantivos (y cambia: <i>mucho, mucha, muchos, muchas</i>) o después del verbo: <i>hace mucho frío, llueve mucho</i>. En portugués es siempre «muito».</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "¿Y tú? Escribe sobre tu ciudad.", "3 min")}
<div class="two"><div class="wline">En verano {R("hace mucho calor / llueve mucho …")}.</div><div class="wline">En invierno {R("hace frío / hace buen tiempo …")}.</div></div>""",
    32, """<ol><li>3A: Explicar primero. <i>calor</i> y <i>frío</i> son sustantivos → <i>mucho</i>. <i>bonito, grande</i> son adjetivos → <i>muy</i>. <i>mucha</i> con sustantivos femeninos (<i>mucha lluvia</i>). Para la temperatura: <i>Estamos a … grados</i> (también se oye <i>Hace … grados</i>).</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Frases sobre la ciudad real del alumno.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Hace muy calor.</td><td><b>Hace mucho calor.</b></td></tr>
<tr><td>Hoy está calor.</td><td><b>Hoy hace calor.</b></td></tr>
<tr><td>En verano llueve muy.</td><td><b>En verano llueve mucho.</b></td></tr>
<tr><td>Oaxaca es mucho bonita.</td><td><b>Oaxaca es muy bonita.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["10.2", "10.3"])}
{sub("A", "Escucha y repite.", "2 min", "10.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S102)}</div>
{sub("B", "Escucha y repite.", "3 min", "10.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S103)}</div>
<div class="box"><h4>SONIDOS</h4>la sílaba fuerte: <i>ca-<b>LOR</b>, <b>VIEN</b>-to, pri-ma-<b>VE</b>-ra, in-<b>VIER</b>-no, nu-<b>BLA</b>-do</i> &nbsp;·&nbsp; <b>ll</b> = [y]: <i><b>ll</b>ueve</i> &nbsp;·&nbsp; <b>ñ</b>: <i>oto<b>ñ</b>o</i></div>""",
    36, """<ol><li>Errores: «muito» en portugués es <i>muy</i> o <i>mucho</i> en español. Preguntar siempre: <i>¿es un adjetivo o un sustantivo?</i></li>
<li>4A/4B: Repetir dos veces y marcar con la mano la sílaba fuerte. Regla simple: si la palabra termina en vocal, <b>n</b> o <b>s</b>, la fuerte es la penúltima (<i>VIENto, invierno</i>); si termina en otra consonante, la última (<i>caLOR</i>). Si no sigue esta regla, lleva tilde: <i>es-TÁ, MÉ-xi-co</i>.</li></ol>""")

    # Página 5
    gw = ["hace", "llueve", "está", "hay", "hace", "nieva"]
    gs = [("Hoy", " sol."), ("En la Ciudad de México", " mucho en verano."), ("El cielo", " nublado."), ("¡Cuidado!", " tormenta."), ("En diciembre", " frío en Madrid."), ("En las montañas", " en invierno.")]
    gl5 = [f'<li value="{i+1}">{a} {A(gw[i], "min-width:16mm")}{c}</li>' for i, (a, c) in enumerate(gs)]
    mw = [("Hace", "mucho", "viento."), ("Cancún es", "muy", "bonito."), ("En Oaxaca hay", "muchas", "montañas."), ("En otoño hay", "mucha", "lluvia."), ("Estoy", "muy", "bien."), ("En la ciudad hay", "muchos", "carros.")]
    ml = [f'<li value="{i+1}">{a} {A(x, "min-width:16mm")} {c}</li>' for i, (a, x, c) in enumerate(mw)]
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: hace, llueve, nieva, está o hay.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Completa: muy, mucho, mucha, muchos o muchas.", "3 min")}
{twocol(ml, 3)}
{sub("C", "¿Y en tu ciudad? Escribe una frase con muy y una con mucho.", "2 min")}
<div class="wline">{R("Mi ciudad es muy bonita.")}</div><div class="wline">{R("En verano hace mucho calor.")}</div>""",
    24, """<ol><li>A: Frase 3: <i>está nublado</i>. Frase 4: <i>hay tormenta</i>.</li>
<li>B: Frase 6: <i>carros</i> = plural masculino → <i>muchos</i>. En México se dice <i>carro</i>; en España, <i>coche</i>.</li></ol>""")

    # Página 6
    ct = [("Cancún", "31 °C", "hace sol · hace mucho calor"), ("Monterrey", "4 °C", "hace frío · hace mucho viento"), ("Ciudad de México", "15 °C", "está nublado"), ("Madrid", "1 °C", "nieva · hace mucho frío")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{n}</b>Hoy: {R(g) if T else "____"}<br>{R(w) if T else "__________<br>__________"}</div>' for n, g, w in ct)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta al profesor: ¿Qué tiempo hace hoy en …? Escribe.", "7 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
<div class="msg"><b>A:</b> ¿Qué tiempo hace hoy en Cancún?<br><b>B:</b> Hace sol. Hace mucho calor.<br><b>A:</b> ¿Cuántos grados hay?<br><b>B:</b> Estamos a 31 grados.</div>
{sub("B", "Contesta al profesor.", "5 min")}
<ol style="line-height:1.8"><li>¿Qué tiempo hace hoy en tu ciudad?</li><li>¿Qué tiempo hace en tu ciudad en verano? ¿Y en invierno?</li><li>¿Llueve mucho en tu ciudad? ¿Cuándo?</li><li>¿Qué estación te gusta más?</li></ol>""",
    28, """<ol><li>A: El profesor contesta con los datos en rojo. El alumno escribe la temperatura y el tiempo. Después, el alumno pregunta por una ciudad de Brasil y el profesor contesta libremente.</li>
<li>B: Pregunta 4: <i>te gusta</i> como frase hecha; aceptar solo la estación: <i>El verano.</i></li></ol>""")

    # Página 7
    pc = [("Unidad 07", "Puedo decir qué hago en mi tiempo libre."), ("Unidad 08", "Puedo decir dónde está un lugar y qué hay."),
          ("Unidad 10", "Puedo decir qué tiempo hace: hace calor, llueve …"), ("Unidad 10", "Puedo usar muy y mucho.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa: muy o mucho.</b> &nbsp; Hace {A("mucho", "min-width:14mm")} frío. · Recife es {A("muy", "min-width:14mm")} bonita. · En verano llueve {A("mucho", "min-width:14mm")}. · Estoy {A("muy", "min-width:14mm")} bien.</p>
<p style="margin-top:2mm"><b>2. Escribe la pregunta.</b> &nbsp; {A("¿Qué tiempo hace hoy?", "min-width:46mm")} – Hace sol.</p>
<p style="margin-top:2mm"><b>3. Escribe tres frases: el clima de tu ciudad en verano y en invierno.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿Qué tiempo hace hoy?</i> El alumno lee las frases del ejercicio 3. En la Unidad 11: <i>De compras</i> (precios y colores).</p>""")

    b.extra("Transcripciones", f"""
{sub("10.1", "¿Qué tiempo hace? (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("10.2", "El tiempo y las estaciones")}
<p>{" · ".join(S102)}</p>
{sub("10.3", "Las frases")}
<p>{" · ".join(S103)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 10 - Que tiempo hace")
