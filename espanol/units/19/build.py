# Speak! Esencial A1 - Unidad 19 "¡A comer!" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 7): comida, hábitos alimentarios, platos de México y de América Latina; de, con (y sin).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 19", audio_json=os.path.join(HERE, "audio_es-a1-unidad-19.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "la fruta", "fruta"), ("B", "el pollo", "pollo"), ("C", "el aguacate", "aguacate"), ("D", "el pan", "pan"),
          ("E", "los frijoles", "frijoles"), ("F", "el queso", "queso"), ("G", "el huevo", "huevo"), ("H", "el arroz", "arroz")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-19"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("19.1 Diálogo")
S192 = [t for _, t in lines("19.2 Repite palabras")]
S193 = [t for _, t in lines("19.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 19", "¡A comer!", "La comida y los platos",
                       [("PUEDES", "decir qué comes y qué lleva un plato"),
                        ("LENGUA", "tacos de pollo · café con leche · sin azúcar · ¿Qué lleva?"),
                        ("PRONUNCIACIÓN", "ll · la h muda · la j")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["el desayuno", "la comida", "la cena"])
    b.page(f"""{sec(1, "Calentamiento: la comida", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "19.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Qué comes? Escribe una comida en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 19.2 (al final, <i>el café con leche</i> y <i>el jugo de naranja</i>). Preguntar: <i>¿Te gusta el queso?</i></li>
<li>B: Respuestas libres. En México, <i>la comida</i> es la de mediodía.</li>
<li>Repaso: empezar con <i>¿Con qué frecuencia cocinas?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 alimentos con fotos · desayuno, comida, cena</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>¿Qué come Pedro? Tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>de · con · sin · ¿Qué lleva?</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ll · h · j</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>platos e ingredientes</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Mis comidas y mi plato favorito</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Dos cosas: <b>de / con / sin</b> para hablar de platos, y la pregunta <i>¿Qué lleva?</i> (<i>llevar</i> ya salió con la ropa en la Unidad 14).</div>
<div class="box sand"><h4>LA HISTORIA</h4>Paco le ofrece a Pedro huevos con frijoles en el desayuno. Pedro quiere comer a las doce, pero en la oficina se come a las dos o a las tres. Sofía le habla del ceviche y de las arepas.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>el leite / el leche</i> ✗ → <b>la leche</b>. <i>el sal</i> ✗ → <b>la sal</b>. <i>Almozo a las dos</i> ✗ → <b>Como a las dos</b>. <i>frango</i> → <b>pollo</b>; <i>suco</i> → <b>jugo</b>. <i>La cena</i> no es «a cena»: es la comida de la noche.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se dice <b>desayuno, comida</b> (de 2 a 4) y <b>cena</b> (ligera). En otros países, <i>almuerzo</i>. <b>Frijoles</b> en México; <i>porotos</i> en Argentina y Chile. <b>Aguacate</b>; <i>palta</i> en el Cono Sur.</div>
<div class="box"><h4>AUDIO</h4>Pista 19.1 Tres diálogos (lento y natural) · Pista 19.2 Alimentos · Pista 19.3 Frases</div>""")

    # Página 2
    gr = [("1", "En México, Paco ofrece …", ["huevos con frijoles", "pan con queso"], "huevos con frijoles"), ("2", "Lucía come tacos de …", ["carne", "pollo"], "pollo"), ("3", "El ceviche es de …", ["Perú", "Colombia"], "Perú")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Como pan", "con", " queso."), ("Tomo café", "con", " leche."), ("Como tacos", "de", " pollo."),
          ("Son", "de", " maíz."), ("Lleva pescado,", "limón", " y cebolla."), ("Me gustan las empanadas de", "carne", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Qué comes?", "10 min")}
<p>Pedro habla de comida con Paco, con Lucía y con Sofía.</p>
{audiocard(["19.1 · SLOW", "19.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "19.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "19.1 · NATURAL")}
<div class="bank">carne · con · con · de · de · limón</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿Qué comes en el desayuno?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿A qué hora comen en México?</i> (A las dos o a las tres).</li>
<li>C: Los diálogos están en la última página. Notar <i>¿Qué come usted?</i> (Paco) y <i>¿Qué comes?</i> (Lucía).</li></ol>""")

    # Página 3
    tg = [("de", "¿de qué es?", "tacos <b>de</b> pollo · jugo <b>de</b> naranja"), ("con", "+", "café <b>con</b> leche · pan <b>con</b> queso"), ("sin", "−", "café <b>sin</b> azúcar · tacos <b>sin</b> chile")]
    tt = "".join(f"<tr><td><b>{a}</b></td><td class='small'>{x}</td><td>{y}</td></tr>" for a, x, y in tg)
    vb = [("comer", "como", "comes", "come"), ("tomar", "tomo", "tomas", "toma"), ("llevar", "llevo", "llevas", "lleva")]
    tv = "".join(f"<tr><td class='small'>{a}</td><td>{x}</td><td>{y}</td><td><b>{z}</b></td></tr>" for a, x, y, z in vb)
    chk = [("Un jugo … naranja.", ["de", "con"], "de"), ("Café … azúcar: no quiero azúcar.", ["con", "sin"], "sin"), ("Los frijoles … ricos.", ["es", "son"], "son"), ("… leche está fría.", ["El", "La"], "La")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: de, con, sin", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{tt}</table>
<table style="margin:1.5mm 0 0"><tr><th></th><th>yo</th><th>tú</th><th>usted / él / ella</th></tr>{tv}</table>
<div class="box"><h4>LA REGLA</h4><b>¿Qué lleva</b> el guacamole? <b>Lleva</b> aguacate, cebolla y limón. &nbsp;·&nbsp; <b>¿Qué es</b> una arepa? <b>Es</b> un plato <b>de</b> Colombia y Venezuela.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta con una frase.", "3 min")}
<div class="wline">¿Cómo tomas el café? {R("Tomo café sin azúcar.")}</div><div class="wline">¿Qué comes en la cena? {R("Como fruta y pan con queso.")}</div>""",
    32, """<ol><li>3A: Explicar primero con la propia comida: <i>Tomo café con leche, sin azúcar. Como pan de queso.</i> Después, los verbos.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>El leche está fría.</td><td><b>La leche está fría.</b></td></tr>
<tr><td>Almozo a las dos.</td><td><b>Como a las dos.</b></td></tr>
<tr><td>Me gusta las empanadas.</td><td><b>Me gustan las empanadas.</b></td></tr>
<tr><td>Un taco de frango.</td><td><b>Un taco de pollo.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["19.2", "19.3"])}
{sub("A", "Escucha y repite.", "2 min", "19.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "19.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>ll</b> suena como <b>y</b>: <i>po<b>ll</b>o, <b>ll</b>eva</i> &nbsp;·&nbsp; La <b>h</b> no suena: <i><b>h</b>uevo</i> &nbsp;·&nbsp; La <b>j</b> es fuerte: <i><b>j</b>ugo, naran<b>j</b>a, fri<b>j</b>oles</i></div>""",
    36, """<ol><li>Errores: <i>la leche</i> y <i>la sal</i> son femeninos en español.</li>
<li>4A/4B: Repetir dos veces. No decir la <i>-o</i> final como «u».</li></ol>""")

    # Página 5
    gs = [("Un jugo", "naranja.", "de"), ("Un café", "leche, por favor.", "con"), ("No como chile: tacos", "chile.", "sin"),
          ("El ceviche es un plato", "Perú.", "de"), ("Pan", "queso: ¡qué rico!", "con"), ("Las empanadas", "carne.", "de")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:16mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    df = [("Es verde y está en el guacamole.", "el aguacate"), ("Es blanco y va muy bien con los frijoles.", "el arroz"), ("Sale de la gallina.", "el huevo"), ("Se hace con leche.", "el queso")]
    fl = [f'<li value="{i+1}">{a} {A(x, "min-width:30mm")}</li>' for i, (a, x) in enumerate(df)]
    od = [("lleva / qué / el / ceviche / ?", "¿Qué lleva el ceviche?"), ("café / sin / tomo / azúcar", "Tomo café sin azúcar."), ("gustan / me / de / pollo / tacos / los", "Me gustan los tacos de pollo.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con de, con o sin.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "¿Qué es?", "3 min")}
<ol>{"".join(fl)}</ol>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: <i>de</i> = tipo u origen; <i>con</i> = +; <i>sin</i> = −.</li>
<li>B: Después, al revés: el alumno describe un alimento y el profesor adivina.</li></ol>""")

    # Página 6
    sv = ["en el desayuno", "en la comida", "en la cena"]
    tsv = "".join(f"<tr><td>{x}</td><td></td><td></td></tr>" for x in sv)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta al profesor. Escribe.", "6 min")}
<table class="ck"><tr><th>¿Qué comes …?</th><th style="width:50mm">yo</th><th style="width:50mm">mi profesor</th></tr>{tsv}</table>
<div class="msg"><b>A:</b> ¿Qué comes en el desayuno?<br><b>B:</b> Como fruta y tomo café con leche. ¿Y tú?<br><b>A:</b> Yo como huevos.</div>
{sub("B", "Tu plato favorito. El profesor pregunta.", "6 min")}
<ol style="line-height:1.8"><li>¿Cuál es tu plato favorito? ¿De qué país es?</li><li>¿Qué lleva?</li><li>¿A qué hora comes? ¿Con quién?</li></ol>""",
    28, """<ol><li>A: Al final, el alumno compara: <i>Yo como arroz; mi profesor come pan.</i></li>
<li>B: Dar las palabras que falten (<i>la carne, la cebolla, el tomate, la sal</i>). Aceptar platos de cualquier país.</li></ol>""")

    # Página 7
    pc = [("Unidad 16", "Puedo contar mi rutina y decir la hora."), ("Unidad 17", "Puedo decir con qué frecuencia hago algo."),
          ("Unidad 19", "Puedo decir qué como."), ("Unidad 19", "Puedo decir qué lleva un plato: de, con, sin.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Un jugo {A("de", "min-width:16mm")} naranja. · Un café {A("sin", "min-width:16mm")} azúcar: no quiero azúcar. · Pan {A("con", "min-width:16mm")} queso.</p>
<p style="margin-top:2mm"><b>2. Escribe cuatro frases: qué comes en el desayuno, en la comida y en la cena, y qué lleva tu plato favorito.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Unidad 20, En el restaurante</b>. Pedir al alumno que repase los alimentos.</p>""")

    b.extra("Transcripciones", f"""
{sub("19.1", "¿Qué comes? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("19.2", "Alimentos")}
<p>{" · ".join(S192)}</p>
{sub("19.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 19 - A comer")
