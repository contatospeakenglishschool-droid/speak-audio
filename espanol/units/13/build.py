# Speak! Esencial A1 - Unidad 13 "Mi familia" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 5): la familia y las relaciones; los posesivos mi, tu, su, nuestro.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 13", audio_json=os.path.join(HERE, "audio_es-a1-unidad-13.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank, article ignored (rule 2026-11-23)
PHOTOS = [("A", "los esposos", "esposos"), ("B", "la abuela", "abuela"), ("C", "el niño", "nino"), ("D", "la familia", "familia"),
          ("E", "el bebé", "bebe"), ("F", "la niña", "nina"), ("G", "el abuelo", "abuelo"), ("H", "las gemelas", "gemelas")]
BANK = sorted((w for _, w, _ in PHOTOS), key=lambda w: w.split()[1])
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Lucía", "Pedro, mira: ellos son mis padres. Mi papá se llama Antonio y mi mamá se llama Rosa."),
          ("Pedro", "¡Qué bien! ¿Y ella? ¿Quién es?"), ("Lucía", "Es nuestra abuela. Tiene ochenta años."), ("Pedro", "¿Ochenta? ¡Qué bien!"),
          ("Narradora", "Diálogo dos."), ("Javier", "Pedro, ¿tienes hermanos?"), ("Pedro", "Sí, tengo una hermana. Mira su foto. Se llama Ana."),
          ("Javier", "¿Cuántos años tiene tu hermana?"), ("Pedro", "Tiene veintiocho años. Vive en Recife con mis padres."),
          ("Javier", "¿Y tú? ¿Estás casado?"), ("Pedro", "No, soy soltero."),
          ("Narradora", "Diálogo tres."), ("Pedro", "Buenas tardes, doña Carmen. ¿Es su familia?"),
          ("Doña Carmen", "Sí. Este es mi hijo Raúl y estos son mis nietos."), ("Pedro", "Sus nietos son muy bonitos."),
          ("Doña Carmen", "Muchas gracias. Y su familia, ¿dónde vive?"), ("Pedro", "Mi familia vive en Brasil.")]
S132 = [w for _, w, _ in PHOTOS] + ["el padre, la madre", "el hermano, la hermana", "el hijo, la hija"]
S133 = ["Ellos son mis padres.", "Es nuestra abuela.", "¿Tienes hermanos?", "Tengo una hermana.", "¿Es su familia?", "¿Cuántos años tiene tu hermana?"]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 13", "Mi familia", "La familia y las relaciones",
                       [("PUEDES", "presentar a tu familia"),
                        ("LENGUA", "mi · tu · su · nuestro / nuestra · ¿Tienes hermanos?"),
                        ("PRONUNCIACIÓN", "ñ · la h muda · la j")])
    pairs = [("padre", "madre"), ("hermano", "hermana"), ("hijo", "hija"), ("abuelo", "abuela")]
    tr = "".join(f'<td style="width:25%;text-align:center">el <b>{x}</b><br>la {A(y, "min-width:18mm")}</td>' for x, y in pairs)
    b.page(f"""{sec(1, "Calentamiento: la familia", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "13.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Completa la pareja.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 13.2 (al final, seis palabras de la familia). Preguntar: <i>¿Quién es? Es la abuela.</i></li>
<li>B: Regla fácil: <b>-o → -a</b>. La excepción: <i>padre / madre</i>. El plural masculino incluye a todos: <i>mis hermanos</i> = hermanos y hermanas.</li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿Qué tienes que hacer hoy?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 palabras de la familia con fotos · parejas</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>La fiesta de Javier y la familia de doña Carmen: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td><i>mi, tu, su, nuestro</i> y sus plurales</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ñ · la h muda · la j</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>posesivos y familia</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>La familia de Lucía · tu familia</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Dos cosas: las palabras de la familia y los posesivos (<i>mi / mis, tu / tus, su / sus, nuestro / nuestra</i>). La edad (<i>¿Cuántos años tiene?</i>) ya es conocida y vuelve. Nuevo para reconocer: <i>casado / soltero</i>.</div>
<div class="box sand"><h4>LA HISTORIA</h4>En la fiesta, Lucía presenta a sus padres (Antonio y Rosa) y a la abuela. Javier pregunta por la familia de Pedro: tiene una hermana, Ana, que vive en Recife con sus padres. Después, doña Carmen le muestra una foto de su hijo Raúl y sus nietos.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4>Sin artículo: <i>la mi mamá</i> ✗ → <b>mi mamá</b>. <i>mis pais</i> ✗ → <b>mis padres</b> (<i>país</i> es otra cosa). «Parentes» = <b>parientes</b>. «Sobrenome» = <b>apellido</b>; «apelido» = <b>sobrenombre</b>. <b>años</b> siempre con ñ. <i>su</i> puede ser de él, de ella, de usted o de ellos: el contexto lo dice.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se dice mucho <b>papá</b> y <b>mamá</b>, también los adultos. Las familias suelen reunirse el domingo para comer. Muchas personas tienen dos apellidos: el del padre y el de la madre. <b>Doña</b> + nombre muestra respeto; con doña Carmen, Pedro usa <b>usted</b> y <b>su</b>.</div>
<div class="box"><h4>AUDIO</h4>Pista 13.1 Tres diálogos (lento y natural) · Pista 13.2 La familia · Pista 13.3 Frases</div>""")

    # Página 2
    gr = [("1", "La abuela tiene …", ["18 años", "80 años"], "80 años"), ("2", "Pedro tiene …", ["una hermana", "un hermano"], "una hermana"), ("3", "En la foto de doña Carmen están su hijo y sus …", ["nietos", "padres"], "nietos")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Ellos son", "mis", " padres."), ("Es", "nuestra", " abuela."), ("Mira", "su", " foto. Se llama Ana."),
          ("¿Cuántos años tiene", "tu", " hermana?"), ("¿Es", "su", " familia, doña Carmen?"), ("", "Sus", " nietos son muy bonitos.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: Mi familia", "10 min")}
<p>Es sábado. Pedro está en la fiesta de Javier. Después, habla con doña Carmen.</p>
{audiocard(["13.1 · SLOW", "13.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "13.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "13.1 · NATURAL")}
<div class="bank">mis · nuestra · su · su · Sus · tu</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿Cuántos años tiene Pedro?</i> (32).</li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Cómo se llaman los padres de Lucía? ¿Dónde vive Ana?</i></li>
<li>C: Los diálogos están en la última página. Notar <i>¿Es <b>su</b> familia?</i> (usted) y <i><b>tu</b> hermana</i> (tú).</li></ol>""")

    # Página 3
    po = [("yo", "<b>mi</b> hermano", "<b>mis</b> hermanos"), ("tú", "<b>tu</b> hermano", "<b>tus</b> hermanos"), ("él / ella / usted", "<b>su</b> hermano", "<b>sus</b> hermanos"),
          ("nosotros", "<b>nuestro</b> hermano<br><b>nuestra</b> hermana", "<b>nuestros</b> hermanos<br><b>nuestras</b> hermanas"), ("ellos / ustedes", "<b>su</b> hermano", "<b>sus</b> hermanos")]
    tp = "".join(f"<tr><td class='small'>{a}</td><td>{x}</td><td>{y}</td></tr>" for a, x, y in po)
    chk = [("(yo) … padres", ["mi", "mis"], "mis"), ("(tú) … mamá", ["tu", "tus"], "tu"), ("(usted) … nietos", ["su", "sus"], "sus"), ("(nosotros) … casa", ["nuestro", "nuestra"], "nuestra")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: los posesivos", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0"><tr><th></th><th>una persona o cosa</th><th>dos o más</th></tr>{tp}</table>
<div class="box"><h4>LA REGLA</h4>El posesivo va antes del nombre, <b>sin artículo</b>: <i><b>mi</b> mamá</i>. &nbsp;·&nbsp; Cambia con la cosa, no con la persona que habla: <i>mi hijo, mi<b>s</b> hijos</i>. &nbsp;·&nbsp; Solo <i>nuestro</i> cambia también en femenino: <i>nuestr<b>a</b> abuela</i>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta con una frase.", "3 min")}
<div class="wline">¿Cómo se llama tu mamá? {R("Mi mamá se llama Sandra.")}</div><div class="wline">¿Tienes hermanos? {R("Sí, tengo un hermano. / No, no tengo.")}</div>""",
    32, """<ol><li>3A: Explicar primero con objetos: <i>mi libro, mis libros, tu computadora</i>. Comparar con el portugués: en español no hay <i>la mi</i>.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres. Si el alumno no quiere hablar de su familia, puede usar la familia de Lucía (página 6).</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>La mi mamá se llama Rosa.</td><td><b>Mi mamá se llama Rosa.</b></td></tr>
<tr><td>Mis pais viven en Brasil.</td><td><b>Mis padres viven en Brasil.</b></td></tr>
<tr><td>Nuestro casa es bonita.</td><td><b>Nuestra casa es bonita.</b></td></tr>
<tr><td>Sus hijo tiene diez años.</td><td><b>Su hijo tiene diez años.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["13.2", "13.3"])}
{sub("A", "Escucha y repite.", "2 min", "13.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S132)}</div>
{sub("B", "Escucha y repite.", "3 min", "13.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S133)}</div>
<div class="box"><h4>SONIDOS</h4><b>ñ</b> = «nh» del portugués: <i>ni<b>ñ</b>o, a<b>ñ</b>os</i> &nbsp;·&nbsp; La <b>h</b> no suena: <i><b>h</b>ijo, <b>h</b>ermana</i> &nbsp;·&nbsp; <b>j</b> = [x], como la «rr» de «carro»: <i>hi<b>j</b>o</i> &nbsp;·&nbsp; <b>g</b> (+ e, i) suena igual que la <b>j</b>: <i><b>g</b>emelas</i></div>""",
    36, """<ol><li>Errores: el más frecuente es el artículo antes del posesivo. Practicar: <i>mi papá, mi mamá, mis padres</i>.</li>
<li>4A/4B: Repetir dos veces. Comparar <i>niño</i> con el portugués «ninho».</li></ol>""")

    # Página 5
    gs = [("(yo)", "hermana se llama Ana.", "Mi"), ("(tú)", "padres viven aquí.", "Tus"), ("(él)", "abuela tiene ochenta años.", "Su"),
          ("(nosotros)", "hijos son pequeños.", "Nuestros"), ("(usted)", "nietos son muy bonitos.", "Sus"), ("(yo)", "abuelos son de Recife.", "Mis")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:20mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    fm = [("El padre de mi padre es mi", "abuelo"), ("La hija de mi madre es mi", "hermana"), ("El hijo de mi hijo es mi", "nieto"), ("Mi padre y mi madre son mis", "padres")]
    fl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}.</li>' for i, (a, x) in enumerate(fm)]
    od = [("hermanos / tienes", "¿Tienes hermanos?"), ("soltero / soy", "Soy soltero."), ("se llama / mi / Rosa / mamá", "Mi mamá se llama Rosa.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el posesivo.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Completa: ¿quién es?", "3 min")}
{twocol(fl, 2)}
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    24, """<ol><li>A: Primero decidir la persona, después singular o plural.</li>
<li>B: Después, el alumno inventa una frase igual para el profesor: <i>La hija de mi tía es mi …</i> (<i>prima</i>, palabra nueva).</li>
<li>C: Recordar los signos <b>¿ ?</b>.</li></ol>""")

    # Página 6
    def card(n, r):
        return f'<div class="ad" style="flex:1;text-align:center"><b class="t">{n}</b><span class="small">{r}</span></div>'
    row = lambda items: '<div style="display:flex;gap:2.5mm;margin:1mm 0;justify-content:center">' + "".join(card(n, r) for n, r in items) + "</div>"
    tree = (row([("Lupe", "80 años")]) + '<div style="text-align:center">│</div>' + row([("Antonio", "58 años"), ("Rosa", "55 años · hija de Lupe")])
            + '<div style="text-align:center">│</div>' + row([("Lucía", "26 años"), ("Javier", "30 años")]))
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "La familia de Lucía. Pregunta y contesta con el profesor.", "6 min")}
{tree}
<div class="msg"><b>A:</b> ¿Quién es Rosa?<br><b>B:</b> Es la mamá de Lucía.<br><b>A:</b> ¿Cuántos años tiene?<br><b>B:</b> Tiene cincuenta y cinco años.</div>
{sub("B", "Presenta a tu familia. Contesta al profesor.", "6 min")}
<ol style="line-height:1.8"><li>¿Tienes hermanos? ¿Cómo se llaman?</li><li>¿Cuántos años tienen?</li><li>¿Dónde viven tus padres?</li><li>¿Estás casado / casada o soltero / soltera?</li></ol>""",
    28, """<ol><li>A: Más preguntas: <i>¿Quiénes son los padres de Javier? ¿Quién es Lupe?</i> (su abuela).</li>
<li>B: El alumno puede mostrar una foto. Después, el profesor presenta a su familia y el alumno repite la información con <i>su / sus</i>.</li></ol>""")

    # Página 7
    pc = [("Unidad 11", "Puedo preguntar el precio y decir los colores."), ("Unidad 12", "Puedo elegir y decir qué tengo que hacer."),
          ("Unidad 13", "Puedo presentar a mi familia."), ("Unidad 13", "Puedo usar mi, tu, su y nuestro.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; {A("Mis", "min-width:16mm")} (yo) padres viven en Brasil. · ¿Cómo se llama {A("tu", "min-width:16mm")} (tú) hermano? · {A("Nuestra", "min-width:16mm")} (nosotros) casa es bonita.</p>
<p style="margin-top:2mm"><b>2. Escribe cuatro frases sobre tu familia: nombre y edad.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿Cómo está tu familia?</i> El alumno lee las frases del ejercicio 2. En la Unidad 14: <i>¿Cómo es?</i></p>""")

    b.extra("Transcripciones", f"""
{sub("13.1", "Mi familia (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("13.2", "La familia")}
<p>{" · ".join(S132)}</p>
{sub("13.3", "Las frases")}
<p>{" · ".join(S133)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 13 - Mi familia")
