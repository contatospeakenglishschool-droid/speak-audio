# Speak! Esencial A1 - Unidad 20 "En el restaurante" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 7): pedir en un restaurante, comida corrida; poner, traer; lo / la / los / las.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 20", audio_json=os.path.join(HERE, "audio_es-a1-unidad-20.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "el menú", "menu"), ("B", "el tenedor", "tenedor"), ("C", "la cuchara", "cuchara"), ("D", "la sopa", "sopa"),
          ("E", "la ensalada", "ensalada"), ("F", "el vaso", "vaso"), ("G", "el postre", "postre"), ("H", "la cuenta", "cuenta")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-20"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("20.1 Diálogo")
S192 = [t for _, t in lines("20.2 Repite palabras")]
S193 = [t for _, t in lines("20.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 20", "En el restaurante", "Pedir la comida",
                       [("PUEDES", "pedir en un restaurante y pagar la cuenta"),
                        ("LENGUA", "para mí… · ¿me trae…? · lo / la / los / las"),
                        ("PRONUNCIACIÓN", "r / rr · cue / que")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["para comer", "para beber", "en la mesa"])
    b.page(f"""{sec(1, "Calentamiento: en la mesa", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "20.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe una palabra en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 20.2. Señalar objetos reales: <i>¿Qué es esto?</i></li>
<li>B: Ejemplo: <i>para comer: la sopa · para beber: agua · en la mesa: el vaso</i>.</li>
<li>Repaso: empezar con <i>¿Qué comes normalmente?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 palabras de la mesa con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Comida corrida: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>pedir · traer · lo / la / los / las</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>r / rr · cue / que</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>pronombres y frases del restaurante</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>En la fonda: juego de papeles</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Dos cosas: las frases para pedir (<i>para mí…, ¿me trae…?, la cuenta, por favor</i>) y los pronombres <b>lo, la, los, las</b> delante del verbo. <i>Poner</i> solo se reconoce (<i>¿Le pongo salsa?</i>).</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro y Lucía comen en una fonda cerca de la oficina. Piden la comida corrida, Pedro quiere la sopa sin chile y, al final, paga con tarjeta.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Quiero lo</i> ✗ → <b>Lo quiero</b>. <i>La sopa, lo traigo</i> ✗ → <b>la traigo</b>. <i>La conta</i> ✗ → <b>la cuenta</b>. <i>garçom</i> → <b>mesero</b>; <i>copo</i> → <b>vaso</b>; <i>sobremesa</i> → <b>postre</b> (en español, <i>la sobremesa</i> es la charla después de comer).</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México, la <b>comida corrida</b> es el menú del día: sopa, plato fuerte y <b>agua fresca</b>. La propina es del 10 % al 15 %. <b>Mesero</b> en México; <i>mozo</i> en Argentina y Perú.</div>
<div class="box"><h4>AUDIO</h4>Pista 20.1 Tres diálogos (lento y natural) · Pista 20.2 Palabras · Pista 20.3 Frases</div>""")

    # Página 2
    gr = [("1", "Pedro pide …", ["la comida corrida", "tacos"], "la comida corrida"), ("2", "Pedro necesita …", ["un tenedor", "una cuchara"], "una cuchara"), ("3", "Pedro paga …", ["con tarjeta", "en efectivo"], "con tarjeta")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("", "Para", " mí, la comida corrida."), ("¿Me", "trae", " una cuchara?"), ("Ahora la", "traigo", "."),
          ("La", "cuenta", ", por favor."), ("¿Quieren", "postre", "?"), ("¿Puedo pagar con", "tarjeta", "?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: la comida corrida", "10 min")}
<p>Pedro y Lucía comen en una fonda cerca de la oficina.</p>
{audiocard(["20.1 · SLOW", "20.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "20.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "20.1 · NATURAL")}
<div class="bank">cuenta · Para · postre · tarjeta · trae · traigo</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Comes en restaurantes? ¿Con qué frecuencia?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Cuánto es?</i> (Doscientos cincuenta pesos).</li>
<li>C: Los diálogos están en la última página. El mesero usa <i>usted</i>.</li></ol>""")

    # Página 3
    tg = [("el pollo", "lo", "<b>Lo</b> traigo."), ("la sopa", "la", "<b>La</b> traigo."), ("los tacos", "los", "<b>Los</b> traigo."), ("las tortillas", "las", "<b>Las</b> traigo.")]
    tt = "".join(f"<tr><td>{a}</td><td><b>{x}</b></td><td>{y}</td></tr>" for a, x, y in tg)
    fr = [("Para pedir", "Para mí, la sopa. · ¿Me trae un vaso de agua?"), ("Para pagar", "La cuenta, por favor. · ¿Puedo pagar con tarjeta?")]
    tf = "".join(f"<tr><td class='small'>{a}</td><td><b>{x}</b></td></tr>" for a, x in fr)
    chk = [("¿El postre? Ahora … traigo.", ["lo", "la"], "lo"), ("¿La cuenta? Ahora … traigo.", ["lo", "la"], "la"), ("¿Los vasos? Ahora … traigo.", ["los", "las"], "los"), ("¿La ensalada? …", ["La quiero.", "Quiero la."], "La quiero.")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: lo, la, los, las", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{tf}</table>
<table style="margin:1.5mm 0 0"><tr><th>la cosa</th><th>pronombre</th><th>la respuesta</th></tr>{tt}</table>
<div class="box"><h4>LA REGLA</h4>Para no repetir la palabra, usa <b>lo, la, los, las</b> <b>antes</b> del verbo: ¿La sopa? <b>La</b> quiero sin chile. &nbsp;·&nbsp; <i>traer</i>: yo <b>traigo</b>, tú <b>traes</b>, usted <b>trae</b>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta. Usa lo, la, los o las.", "3 min")}
<div class="wline">¿Cómo tomas el café? {R("Lo tomo sin azúcar.")}</div><div class="wline">¿Comes las verduras? {R("Sí, las como.")}</div>""",
    32, """<ol><li>3A: Explicar primero con objetos: <i>¿Mi vaso? Lo tengo aquí. ¿La cuchara? La tengo aquí.</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres; lo importante es el género y el número.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Quiero lo.</td><td><b>Lo quiero.</b></td></tr>
<tr><td>¿La sopa? Lo traigo.</td><td><b>¿La sopa? La traigo.</b></td></tr>
<tr><td>La conta, por favor.</td><td><b>La cuenta, por favor.</b></td></tr>
<tr><td>Un copo de agua.</td><td><b>Un vaso de agua.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["20.2", "20.3"])}
{sub("A", "Escucha y repite.", "2 min", "20.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "20.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>r</b> suave: <i>pa<b>r</b>a, tenedo<b>r</b></i> &nbsp;·&nbsp; <b>rr</b> fuerte: <i>co<b>rr</b>ida</i> &nbsp;·&nbsp; <b>cue</b> se oye la u (<i><b>cue</b>nta</i>); <b>que</b> no (<i><b>que</b>so</i>)</div>""",
    36, """<ol><li>Errores: <i>copo</i> en español es de nieve o de avena, no sirve para beber.</li>
<li>4A/4B: Repetir dos veces. Comparar <i>cuenta</i> y <i>queso</i>.</li></ol>""")

    # Página 5
    gs = [("¿El menú?", "traigo ahora.", "Lo"), ("¿La ensalada?", "quiero sin cebolla.", "La"), ("¿Los cubiertos?", "traigo enseguida.", "Los"),
          ("¿Las tortillas?", "como con salsa.", "Las"), ("¿El agua de limón?", "tomo sin azúcar.", "La"), ("¿El postre?", "quiero, gracias.", "No lo")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:16mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    qa = [("¿Mesa para dos?", "Sí, gracias."), ("¿Qué va a pedir?", "Para mí, la sopa."), ("¿Quieren postre?", "No, gracias."), ("¿Puedo pagar con tarjeta?", "Sí, claro.")]
    ans = ["No, gracias.", "Sí, claro.", "Sí, gracias.", "Para mí, la sopa."]
    al = "abcd"
    ql = "".join(f'<tr><td>{i+1}. {q}</td><td style="width:14mm">{A(al[ans.index(a)], "min-width:8mm")}</td><td>{al[i]}) {ans[i]}</td></tr>' for i, (q, a) in enumerate(qa))
    od = [("trae / me / cuchara / una / ?", "¿Me trae una cuchara?"), ("cuenta / favor / la / por", "La cuenta, por favor."), ("sin / quiero / la / chile", "La quiero sin chile.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con lo, la, los, las o no lo.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Une la pregunta y la respuesta.", "3 min")}
<table class="ck">{ql}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: En 5, <i>agua</i> es femenina (<i>el agua, la tomo</i>). En 6, <i>no</i> va antes de <i>lo</i>.</li>
<li>B: Después, leer en parejas con <i>usted</i>.</li></ol>""")

    # Página 6
    mn = [("Sopa", "de tomate · de verduras"), ("Plato fuerte", "pollo con arroz · tacos de carne · enchiladas de queso"), ("Para beber", "agua de limón · jugo de naranja"), ("Postre", "flan · fruta")]
    tm = "".join(f"<tr><td style='width:38mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in mn)
    b.page(f"""{sec(6, "Conversación", "12 min")}
<table style="margin:0"><tr><th colspan="2">Fonda La Esquina · Comida corrida $125</th></tr>{tm}</table>
{sub("A", "Tú eres el cliente. El profesor es el mesero.", "6 min")}
<div class="msg"><b>Mesero:</b> Buenas tardes. ¿Qué va a pedir?<br><b>Tú:</b> Para mí, la sopa de verduras.<br><b>Mesero:</b> Muy bien. ¿Y para beber?</div>
{sub("B", "Ahora tú eres el mesero. Toma nota.", "6 min")}
<table class="ck"><tr><th>sopa</th><th>plato fuerte</th><th>para beber</th><th>postre</th></tr><tr><td style="height:9mm"></td><td></td><td></td><td></td></tr></table>""",
    28, """<ol><li>A: Pedir algo más: <i>¿Me trae una cuchara?</i> y la cuenta al final. El mesero contesta con <i>lo / la traigo</i>.</li>
<li>B: El profesor es un cliente difícil: <i>sin chile, sin cebolla</i>. Al final: <i>¿Cuánto es?</i> (dos comidas: 250 pesos).</li></ol>""")

    # Página 7
    pc = [("Unidad 17", "Puedo decir con qué frecuencia hago algo."), ("Unidad 19", "Puedo decir qué lleva un plato."),
          ("Unidad 20", "Puedo pedir en un restaurante y pagar."), ("Unidad 20", "Puedo usar lo, la, los, las.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; ¿La sopa? {A("La", "min-width:16mm")} quiero. · ¿El postre? {A("Lo", "min-width:16mm")} traigo. · ¿Los vasos? {A("Los", "min-width:16mm")} traigo.</p>
<p style="margin-top:2mm"><b>2. Escribe un diálogo corto en un restaurante (seis líneas): pide la comida, pide algo más y pide la cuenta.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Unidad 21, Mi colonia</b>. Pedir al alumno que traiga una foto de su barrio.</p>""")

    b.extra("Transcripciones", f"""
{sub("20.1", "La comida corrida (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("20.2", "Las palabras")}
<p>{" · ".join(S192)}</p>
{sub("20.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 20 - En el restaurante")
