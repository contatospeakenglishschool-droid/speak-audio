# Speak! Esencial A1 - Unidad 25 "¿Cómo eres?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 7): cualidades y defectos, adjetivos de carácter, profesiones; pronunciación de p, t, k.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 25", audio_json=os.path.join(HERE, "audio_es-a1-unidad-25.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "la enfermera", "enfermera"), ("B", "el programador", "programador"), ("C", "el abogado", "abogado"), ("D", "la periodista", "periodista"),
          ("E", "el chef", "chef"), ("F", "la veterinaria", "veterinaria"), ("G", "el fotógrafo", "fotografo"), ("H", "el actor", "actor")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-25"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("25.1 Diálogo")
S192 = [t for _, t in lines("25.2 Repite palabras")]
S193 = [t for _, t in lines("25.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 25", "¿Cómo eres?", "Cualidades y defectos",
                       [("PUEDES", "describir tu carácter y decir qué trabajo es para ti"),
                        ("LENGUA", "soy muy · bastante · un poco + adjetivo"),
                        ("PRONUNCIACIÓN", "p · t · k sin aire")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["un trabajo interesante", "un trabajo difícil", "un trabajo para mí"])
    b.page(f"""{sec(1, "Calentamiento: las profesiones", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "25.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe una profesión en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 25.2. Preguntar: <i>¿A qué te dedicas?</i> (Unidad 4).</li>
<li>B: Respuestas libres. Ejemplo: <i>interesante: periodista · difícil: veterinaria · para mí: chef</i>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 profesiones con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>¿Cómo es Pedro? Tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>ser + adjetivo · muy, bastante, un poco</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>p · t · k</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>adjetivos y concordancia</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿Qué trabajo es para ti?</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Adjetivos de carácter y los grados <b>muy, bastante, un poco</b>. <i>Un poco</i> se usa con cosas negativas. La descripción física y <i>ser</i> vienen de la Unidad 14.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro es trabajador, pero un poco impaciente. Javier busca un guía para los sábados (¡y es un poco despistado!). Sofía es creativa y desordenada: Pedro la imagina fotógrafa.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Soy un poco simpático</i> ✗ → <b>Soy muy simpático</b>. <i>Estoy paciente</i> ✗ → <b>Soy paciente</b>. <i>periodisto</i> ✗ → <b>el periodista / la periodista</b>. <i>preguiçoso</i> → <b>perezoso</b>. <i>t</i> antes de <i>i</i> nunca es «tch»: <i>tímido</i>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México, <b>flojo</b> = perezoso y <b>chido</b> = muy bueno (informal). En Argentina y Chile, <i>fiaca</i> es pereza. <b>Despistado</b>: que olvida las cosas.</div>
<div class="box"><h4>AUDIO</h4>Pista 25.1 Tres diálogos (lento y natural) · Pista 25.2 Profesiones · Pista 25.3 Frases</div>""")

    # Página 2
    gr = [("1", "El defecto de Pedro: es un poco …", ["impaciente", "perezoso"], "impaciente"), ("2", "Javier busca un guía para …", ["los sábados", "los lunes"], "los sábados"), ("3", "Sofía es …", ["muy organizada", "muy creativa"], "muy creativa")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Soy trabajador y bastante", "organizado", "."), ("Soy un poco", "impaciente", "."), ("Es simpático,", "paciente", " y sociable."),
          ("Soy un poco", "despistado", "."), ("Soy muy creativa, pero bastante", "desordenada", "."), ("Puedes ser", "fotógrafa", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:24mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Cómo eres?", "10 min")}
<p>Pedro habla con Lucía, con Javier y con Sofía.</p>
{audiocard(["25.1 · SLOW", "25.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "25.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "25.1 · NATURAL")}
<div class="bank">desordenada · despistado · fotógrafa · impaciente · organizado · paciente</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Cómo eres?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    aj = [("-o / -a", "organizado · organizada"), ("-or / -ora", "trabajador · trabajadora"), ("-e, -ista, -ble", "paciente · optimista · sociable (igual para él y ella)")]
    ta = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td></tr>" for a, x in aj)
    pos = [("cualidades", "paciente · organizado · creativo · sociable · trabajador"), ("defectos", "impaciente · desordenado · despistado · perezoso · tímido")]
    tp = "".join(f"<tr><td class='small'>{a}</td><td>{x}</td></tr>" for a, x in pos)
    chk = [("Lucía es muy … .", ["trabajador", "trabajadora"], "trabajadora"), ("Pedro … paciente.", ["es", "está"], "es"), ("Soy … despistado.", ["un poco", "poco un"], "un poco"), ("Ella es … .", ["periodisto", "periodista"], "periodista")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: el carácter", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{tp}</table>
<table style="margin:1.5mm 0 0">{ta}</table>
<div class="box"><h4>LA REGLA</h4><b>ser</b> + adjetivo: <b>muy</b> paciente &gt; <b>bastante</b> paciente &gt; <b>un poco</b> impaciente. <i>Un poco</i>, solo con defectos.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Cuál es tu cualidad? {R("Soy muy organizado.")}</div><div class="wline">¿Y tu defecto? {R("Soy un poco impaciente.")}</div>""",
    32, """<ol><li>3A: Explicar primero con la propia persona: <i>Soy bastante paciente, pero un poco despistado.</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Estoy paciente.</td><td><b>Soy paciente.</b></td></tr>
<tr><td>Soy un poco simpático.</td><td><b>Soy muy simpático.</b></td></tr>
<tr><td>Ella es trabajador.</td><td><b>Ella es trabajadora.</b></td></tr>
<tr><td>Él es periodisto.</td><td><b>Él es periodista.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["25.2", "25.3"])}
{sub("A", "Escucha y repite.", "2 min", "25.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "25.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>p, t, k</b> sin aire: <i><b>p</b>aciente, <b>t</b>ímido, <b>qu</b>e, <b>c</b>ómo</i> &nbsp;·&nbsp; <b>t</b> antes de <b>i</b> es una t normal: <i>op<b>ti</b>mista</i></div>""",
    36, """<ol><li>Errores: con el carácter se usa <i>ser</i>, no <i>estar</i>.</li>
<li>4A/4B: Poner una hoja delante de la boca: casi no se mueve con <i>p, t, k</i>.</li></ol>""")

    # Página 5
    gs = [("Pedro es", "(trabajador).", "trabajador"), ("Lucía es", "(organizado).", "organizada"), ("Sofía es", "(creativo).", "creativa"),
          ("Javier es", "(sociable).", "sociable"), ("Doña Carmen es", "(trabajador).", "trabajadora"), ("Paco es", "(optimista).", "optimista")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:24mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    sp = [("Olvida las cosas: es …", "despistado"), ("No quiere trabajar: es …", "perezoso"), ("Habla con todo el mundo: es …", "sociable"), ("Sus cosas están por toda la casa: es …", "desordenado")]
    fl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")}</li>' for i, (a, x) in enumerate(sp)]
    od = [("eres / ¿ / cómo / ?", "¿Cómo eres?"), ("poco / un / soy / tímido", "Soy un poco tímido."), ("muy / guía / es / paciente / el", "El guía es muy paciente.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el adjetivo.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "¿Cómo es?", "3 min")}
<ol>{"".join(fl)}</ol>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: <i>sociable</i> y <i>optimista</i> no cambian.</li>
<li>B: Aceptar el femenino. Después, al revés: el alumno define un adjetivo y el profesor lo adivina.</li></ol>""")

    # Página 6
    tb = [("un buen chef", ""), ("una buena periodista", ""), ("un buen programador", ""), ("un buen profesor", "")]
    tsv = "".join(f"<tr><td>{x}</td><td></td></tr>" for x, _ in tb)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "¿Cómo es …? Escribe dos adjetivos. Habla con el profesor.", "5 min")}
<table class="ck"><tr><th style="width:55mm">…</th><th>adjetivos</th></tr>{tsv}</table>
<div class="msg"><b>A:</b> ¿Cómo es un buen chef?<br><b>B:</b> Es creativo y organizado.<br><b>A:</b> Sí, y bastante paciente.</div>
{sub("B", "Entrevista. El profesor pregunta.", "7 min")}
<ol style="line-height:1.8"><li>¿Cómo eres? Di dos cualidades.</li><li>¿Cuál es tu defecto?</li><li>¿Qué sabes hacer muy bien?</li><li>¿Qué trabajo es para ti? ¿Por qué?</li></ol>""",
    28, """<ol><li>A: Aceptar cualquier adjetivo con una razón. Dar palabras: <i>atento, rápido, serio, curioso</i>.</li>
<li>B: Al final, el profesor propone un trabajo y el alumno dice <i>sí</i> o <i>no</i>, y por qué (<i>porque soy…</i>).</li></ol>""")

    # Página 7
    pc = [("Unidad 23", "Puedo decir qué sé hacer."), ("Unidad 24", "Puedo hablar de mis experiencias."),
          ("Unidad 25", "Puedo describir mi carácter."), ("Unidad 25", "Puedo decir qué trabajo es para mí.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Yo {A("soy", "min-width:14mm")} paciente. · Ella es muy {A("creativa", "min-width:20mm")} (creativo). · Soy un {A("poco", "min-width:14mm")} tímido.</p>
<p style="margin-top:2mm"><b>2. Descríbete y describe a una persona de tu familia: dos cualidades y un defecto de cada uno.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Unidad 26, Planes</b>. Planes e invitaciones.</p>""")

    b.extra("Transcripciones", f"""
{sub("25.1", "¿Cómo eres? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("25.2", "Las profesiones")}
<p>{" · ".join(S192)}</p>
{sub("25.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 25 - Como eres")
