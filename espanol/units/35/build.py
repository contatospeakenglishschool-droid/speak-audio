# Speak! Esencial A1 - Unidad 35 "En el tianguis" - plural de nombres y adjetivos, esto / eso, superlativo
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 35", audio_json=os.path.join(HERE, "audio_es-a1-unidad-35.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (articles ignored)
PHOTOS = [("A", "el limón", "limon"), ("B", "el chile", "chile"), ("C", "la piña", "pina"), ("D", "el aguacate", "aguacate"),
          ("E", "la fresa", "fresa"), ("F", "el mango", "mango"), ("G", "la cebolla", "cebolla"), ("H", "el jitomate", "jitomate")]
import unicodedata
key = lambda w: unicodedata.normalize("NFD", w.split(" ", 1)[1])
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-35"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("35.1 Diálogo")
S2 = [t for _, t in lines("35.2 Repite palabras")]
S3 = [t for _, t in lines("35.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 35", "En el tianguis", "Frutas y verduras",
                       [("PUEDES", "comprar en un mercado y comparar"),
                        ("LENGUA", "limones · esto / eso · el más … de"),
                        ("PRONUNCIACIÓN", "ch · ñ · j")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}<br>{A("", "min-width:36mm")}</td>' for x in ["Fruta dulce", "Para el guacamole", "Para una salsa"])
    b.page(f"""{sec(1, "Calentamiento: el tianguis", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "35.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe dos palabras en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 35.2. En México, <i>jitomate</i> es el tomate rojo; <i>tomate</i> es el verde.</li>
<li>B: Posibles respuestas: <span class="red">fruta dulce: el mango, la piña, la fresa · para el guacamole: el aguacate, la cebolla, el limón · para una salsa: el chile, el jitomate</span>. Aceptar otras.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 frutas y verduras con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>En el tianguis</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>plural, esto / eso, el más … de</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ch · ñ · j</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>plurales y compras</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Comprar y comparar</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>El <b>plural</b> de nombres y adjetivos, <b>esto / eso</b> y el superlativo <b>el más … de</b>.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Doña Carmen lleva a Pedro al tianguis de la colonia. Compran aguacates, limones, cebollas y fresas para la cena.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Limões</i> → <b>limones</b> (nunca <i>limóns</i>). <i>Flores</i> y <i>lápices</i>: consonante + <b>-es</b>, z → c. <i>Isto / isso</i> → <b>esto / eso</b>. <b>La tuna</b> es una fruta del nopal, no es atún. <i>O mais grande da colônia</i> → <b>el más grande de la colonia</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México, el mercado en la calle se llama <b>tianguis</b>; en Argentina y Chile, <b>feria</b>. <i>Fresa</i> es <b>frutilla</b> en el Cono Sur.</div>
<div class="box"><h4>AUDIO</h4>Pista 35.1 Tres diálogos (lento y natural) · Pista 35.2 Palabras · Pista 35.3 Frases y plurales</div>""")

    # Página 2
    gr = [("1", "Pedro va al tianguis con …", ["Lucía", "Doña Carmen"], "Doña Carmen"), ("2", "Doña Carmen lleva … aguacates.", ["cuatro", "seis"], "cuatro"), ("3", "Es el tianguis más grande de …", ["la ciudad", "la colonia"], "la colonia")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿Qué es", "esto", "?"), ("Eso es una", "tuna", "."), ("Cuatro aguacates, seis", "limones", " y dos cebollas."),
          ("Los aguacates están muy", "ricos", "."), ("Es el", "más", " grande de la colonia."), ("Son las más", "dulces", " del tianguis.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Qué es esto?", "10 min")}
<p>Pedro y Doña Carmen compran fruta.</p>
{audiocard(["35.1 · SLOW", "35.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "35.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "35.1 · NATURAL")}
<div class="bank">dulces · esto · limones · más · ricos · tuna</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Compras en mercados?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    pl = [("vocal + s", "el mango → los mangos · grande → grandes"), ("consonante + es", "el limón → los limones · la flor → las flores · azul → azules"), ("z → ces", "el lápiz → los lápices")]
    tp = "".join(f"<tr><td style='width:40mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in pl)
    es = [("¿Qué es esto?", "cerca de mí, no sé qué es"), ("¿Y eso?", "cerca de ti"), ("el más … de", "Es el tianguis más grande de la colonia."), ("las más … de", "Son las fresas más dulces del tianguis.")]
    te = "".join(f"<tr><td style='width:40mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in es)
    chk = [("un limón, dos …", ["limones", "limóns"], "limones"), ("Las fresas están …", ["ricos", "ricas"], "ricas"), ("¿Qué es …?", ["esto", "este"], "esto"), ("el más grande … la ciudad", ["de", "que"], "de")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: plural, esto, el más", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{tp}</table>
<table style="margin:1.5mm 0 0">{te}</table>
<div class="box"><h4>LA REGLA</h4>El artículo, el nombre y el adjetivo van juntos en plural: <b>las fresas ricas</b>. <b>esto / eso</b> van solos; con nombre: <i>este chile, esa fruta</i>. Superlativo: <b>el / la / los / las</b> + nombre + <b>más</b> + adjetivo + <b>de</b>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Cuál es la fruta más rica? {R("La fruta más rica es el mango.")}</div><div class="wline">¿Cuál es la ciudad más grande de tu país? {R("Es São Paulo.")}</div>""",
    30, """<ol><li>3A: El profesor señala objetos y pregunta <i>¿Qué es esto?</i>, <i>¿Y eso?</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Dos limóns, por favor.</td><td><b>Dos limones, por favor.</b></td></tr>
<tr><td>Las frutas están rico.</td><td><b>Las frutas están ricas.</b></td></tr>
<tr><td>¿Qué es este? (no sé qué es)</td><td><b>¿Qué es esto?</b></td></tr>
<tr><td>El más grande en la colonia.</td><td><b>El más grande de la colonia.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["35.2", "35.3"])}
{sub("A", "Escucha y repite.", "2 min", "35.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S2)}</div>
{sub("B", "Escucha y repite.", "3 min", "35.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S3)}</div>
<div class="box"><h4>SONIDOS</h4><b>ch</b> como «tch»: <i><b>ch</b>ile, o<b>ch</b>enta</i> &nbsp;·&nbsp; <b>ñ</b> como «nh»: <i>pi<b>ñ</b>a</i> &nbsp;·&nbsp; <b>j</b> de garganta: <i><b>j</b>itomate</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li>
<li>4A/4B: Repetir dos veces. En los plurales, pronunciar bien la <i>-s</i> final.</li></ol>""")

    # Página 5
    gs = [("un limón → dos", "limones"), ("una flor → dos", "flores"), ("un mango → tres", "mangos"),
          ("una cebolla → dos", "cebollas"), ("un chile verde → dos", "chiles verdes"), ("una fruta dulce → dos", "frutas dulces")]
    gl5 = [f'<li value="{i+1}">{a} {A(x, "min-width:40mm")}</li>' for i, (a, x) in enumerate(gs)]
    qa = [("¿Qué es esto?", "c"), ("¿Qué va a llevar?", "a"), ("¿Cuánto cuesta todo?", "d"), ("¿Cómo están las fresas?", "b")]
    ans = ["a. Dos cebollas, por favor.", "b. Muy ricas.", "c. Es una tuna.", "d. Ochenta pesos."]
    fl = "".join(f'<tr><td style="width:75mm">{i+1}. {q} {A(x, "min-width:10mm")}</td><td>{ans[i]}</td></tr>' for i, (q, x) in enumerate(qa))
    od = [("es / ¿ / qué / eso / ?", "¿Qué es eso?"), ("más / es / grande / el / mercado", "Es el mercado más grande."), ("ricos / los / están / aguacates", "Los aguacates están ricos.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Escribe el plural.", "3 min")}
{twocol(gl5, 4)}
{sub("B", "Une.", "3 min")}
<table class="ck">{fl}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: leer en voz alta el singular y el plural.</li>
<li>B: Después, el profesor dice la pregunta y el alumno contesta sin mirar.</li></ol>""")

    # Página 6
    rows = [("La Güera", "30 pesos", "grandes"), ("Don Toño", "25 pesos", "ricos"), ("El Paisa", "40 pesos", "muy ricos")]
    bd = "<tr><th>Puesto</th><th>Los mangos (un kilo)</th><th>Cómo son</th></tr>" + "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td></tr>" for a, x, y in rows)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Compara los puestos con el profesor.", "4 min")}
<table class="ck">{bd}</table>
<div class="msg"><b>A:</b> ¿Cuál es el puesto más caro?<br><b>B:</b> El Paisa.<br><b>A:</b> ¿Cómo son sus mangos?<br><b>B:</b> Son muy ricos.</div>
{sub("B", "Tú compras y el profesor vende: fruta, cantidad y precio.", "6 min")}
<div class="wline">{R("¿Qué es esto? · Dos mangos y tres limones, por favor. · ¿Cuánto cuesta todo?")}</div><div class="wline"></div>
{sub("C", "¿Cuál es el mercado más grande de tu ciudad?", "2 min")}
<div class="wline">El mercado más grande {R("es el Mercado Central.")}</div>""",
    24, """<ol><li>A: preguntar también por el más barato.</li>
<li>B: usar las fotos de la página 1; después, cambiar de papel.</li></ol>""")

    # Página 7
    pc = [("Unidad 33", "Puedo contestar el teléfono."), ("Unidad 34", "Puedo decir qué hacemos."),
          ("Unidad 35", "Puedo comprar en un mercado."), ("Unidad 35", "Puedo comparar con «el más».")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Dos {A("limones", "min-width:20mm")} (limón). · Las flores son {A("bonitas", "min-width:20mm")} (bonito). · ¿Qué es {A("esto", "min-width:14mm")}?</p>
<p style="margin-top:2mm"><b>2. Escribe cuatro frases sobre tu ciudad con «el más» o «la más».</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Repaso 4</b>, unidades 28 a 35.</p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 35.1 · En el tianguis (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 35.2 · Las palabras")}
<p>{" · ".join(x.rstrip(".") for x in S2)}</p>
{sub("C", "Pista 35.3 · Las frases y los plurales")}
<p>{" · ".join(S3)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 35 - En el tianguis")
