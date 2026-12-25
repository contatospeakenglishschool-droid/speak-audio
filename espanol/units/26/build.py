# Speak! Esencial A1 - Unidad 26 "Planes" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 7): planes e invitaciones; ir a + infinitivo; quedar; ¿por qué no…?
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 26", audio_json=os.path.join(HERE, "audio_es-a1-unidad-26.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "la fiesta", "fiesta"), ("B", "el picnic", "picnic"), ("C", "el cine", "cine"), ("D", "el partido", "partido"),
          ("E", "la exposición", "exposicion"), ("F", "el teatro", "teatro"), ("G", "el mercado", "mercado"), ("H", "el concierto", "concierto")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-26"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("26.1 Diálogo")
S192 = [t for _, t in lines("26.2 Repite palabras")]
S193 = [t for _, t in lines("26.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 26", "Planes", "Planes e invitaciones",
                       [("PUEDES", "decir tus planes, invitar, aceptar y rechazar"),
                        ("LENGUA", "ir a + infinitivo · ¿Por qué no…? · ¿Dónde quedamos?"),
                        ("PRONUNCIACIÓN", "la entonación · qu · r")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["me encanta", "a veces", "no me gusta"])
    b.page(f"""{sec(1, "Calentamiento: los planes", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "26.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe un plan en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 26.2. Explicar: <i>el partido</i> (de fútbol), <i>la exposición</i> (de arte).</li>
<li>B: Respuestas libres. El alumno lee en voz alta: <i>Me encanta el cine.</i> (Unidad 10).</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 planes con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>El fin de semana de Pedro: tres invitaciones</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>ir a + infinitivo · invitar y quedar</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>entonación · qu · r</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>planes e invitaciones</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>La agenda del fin de semana</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>El futuro con <b>ir a + infinitivo</b> (<i>ir</i> ya se conoce desde la Unidad 22) y tres frases para quedar: <b>¿Quieres venir? · ¿Por qué no…? · ¿Dónde quedamos?</b></div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro tiene un fin de semana lleno: el viernes, la fiesta de Sofía; el sábado cena con Paco (no puede ir al concierto con Lucía); el domingo, Teotihuacán con Javier.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Voy viajar</i> ✗ → <b>Voy a viajar</b> (la <i>a</i> es obligatoria). <i>Vamos ir</i> ✗ → <b>Vamos a ir</b>. <i>Combinamos</i> ✗ → <b>Quedamos</b>. <i>Quedar</i> = marcar de encontrarse, no «ficar» aquí.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México, <b>¿Te apuntas?</b> o <b>¿Jalas?</b> (muy informal) = ¿vienes? También se dice <i>Nos vemos allí</i> o <i>Ahí nos vemos</i>. Rechazar con <i>Lo siento</i> y una razón es lo educado.</div>
<div class="box"><h4>AUDIO</h4>Pista 26.1 Tres diálogos (lento y natural) · Pista 26.2 Planes · Pista 26.3 Frases</div>""")

    # Página 2
    gr = [("1", "La fiesta de Sofía es el …", ["viernes", "sábado"], "viernes"), ("2", "El sábado Pedro va a …", ["ir al concierto", "cenar con Paco"], "cenar con Paco"), ("3", "El domingo quedan en …", ["el museo", "el metro"], "el metro")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿Qué", "vas", " a hacer el viernes?"), ("Voy a hacer una fiesta. ¿Quieres", "venir", "?"), ("¿Por", "qué", " no vienes?"),
          ("Lo siento, no", "puedo", "."), ("¿Dónde", "quedamos", "?"), ("Perfecto. Nos", "vemos", " allí.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Quieres venir?", "10 min")}
<p>Pedro habla con Sofía, con Lucía y con Javier.</p>
{audiocard(["26.1 · SLOW", "26.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "26.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "26.1 · NATURAL")}
<div class="bank">puedo · qué · quedamos · vas · vemos · venir</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Qué haces los fines de semana?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    vb = [("yo", "voy"), ("tú", "vas"), ("usted / él / ella", "va"), ("nosotros/as", "vamos"), ("ustedes / ellos / ellas", "van")]
    tv = "".join(f"<tr><td class='small'>{a}</td><td><b>{x}</b></td><td><b>a</b> viajar · comer · salir</td></tr>" for a, x in vb)
    inv = [("invitar", "¿Quieres venir? · ¿Por qué no vienes?"), ("aceptar", "¡Claro! · ¡Sí, perfecto!"), ("rechazar", "Lo siento, no puedo. Voy a …"), ("quedar", "¿Dónde quedamos? · ¿A qué hora? · Nos vemos allí.")]
    tp = "".join(f"<tr><td class='small'>{a}</td><td>{x}</td></tr>" for a, x in inv)
    chk = [("Voy … estudiar.", ["a", "de"], "a"), ("Nosotros … a salir.", ["vamos", "van"], "vamos"), ("¿Por qué no …?", ["vienes", "venir"], "vienes"), ("¿Dónde …?", ["quedamos", "quedan"], "quedamos")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: ir a + infinitivo", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{tv}</table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>ir</b> (voy, vas, va …) + <b>a</b> + infinitivo = un plan: <i>El domingo <b>voy a ir</b> a Teotihuacán.</i></div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Qué vas a hacer hoy? {R("Voy a cocinar.")}</div><div class="wline">¿Y el sábado? {R("Voy a ir al cine.")}</div>""",
    32, """<ol><li>3A: Explicar primero con la agenda propia: <i>Mañana voy a trabajar. El domingo voy a descansar.</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Voy viajar.</td><td><b>Voy a viajar.</b></td></tr>
<tr><td>¿Dónde combinamos?</td><td><b>¿Dónde quedamos?</b></td></tr>
<tr><td>Voy a ir en la fiesta.</td><td><b>Voy a ir a la fiesta.</b></td></tr>
<tr><td>¿Por qué no venir?</td><td><b>¿Por qué no vienes?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["26.2", "26.3"])}
{sub("A", "Escucha y repite.", "2 min", "26.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "26.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4>Las preguntas: la voz <b>sube</b> en <i>¿Quieres venir?</i> ↗ &nbsp;·&nbsp; <b>qu</b> = «k»: <i><b>qu</b>é, <b>qu</b>edamos</i> &nbsp;·&nbsp; <b>r</b> suave: <i>quie<b>r</b>es, pa<b>r</b>tido, me<b>r</b>cado</i></div>""",
    36, """<ol><li>Errores: la <i>a</i> de <i>voy a</i> se une al verbo: repetir <i>voy-a-viajar</i>.</li>
<li>4A/4B: Repetir dos veces, con la mano que sube en las preguntas.</li></ol>""")

    # Página 5
    gs = [("Yo", "a cocinar.", "voy"), ("Tú", "a estudiar.", "vas"), ("Ella", "a viajar.", "va"),
          ("Nosotros", "a salir.", "vamos"), ("Ustedes", "a cenar.", "van"), ("¿Usted", "a venir?", "va")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:20mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    sp = [("¿Quieres venir al teatro?", "¡Claro!"), ("¿Por qué no vienes el lunes?", "Lo siento, no puedo."), ("¿Dónde quedamos?", "En el mercado."), ("¿A qué hora?", "A las seis.")]
    opts = ["A las seis.", "En el mercado.", "¡Claro!", "Lo siento, no puedo."]
    fl = [f'<li value="{i+1}">{a} → {A(x, "min-width:45mm")}</li>' for i, (a, x) in enumerate(sp)]
    od = [("vas / ¿ / qué / a / hacer / ?", "¿Qué vas a hacer?"), ("a / voy / al / ir / partido", "Voy a ir al partido."), ("no / ¿ / qué / por / vienes / ?", "¿Por qué no vienes?")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo ir.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Contesta.", "3 min")}
<div class="bank">{" · ".join(opts)}</div>
<ol>{"".join(fl)}</ol>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: <i>al</i> = <i>a</i> + <i>el</i>: <i>voy a ir al cine</i>.</li>
<li>B: Después, leer en pareja con el profesor.</li></ol>""")

    # Página 6
    dias = ["viernes por la noche", "sábado por la mañana", "sábado por la noche", "domingo"]
    tsv = "".join(f"<tr><td>{x}</td><td></td></tr>" for x in dias)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Tu fin de semana. Escribe dos planes. Deja dos huecos.", "3 min")}
<table class="ck"><tr><th style="width:55mm">día</th><th>mi plan</th></tr>{tsv}</table>
{sub("B", "Invita al profesor. Queden en un día, una hora y un lugar.", "6 min")}
<div class="msg"><b>A:</b> El sábado voy a ir al mercado. ¿Por qué no vienes?<br><b>B:</b> Lo siento, no puedo. ¿Y el domingo?<br><b>A:</b> ¡Claro! ¿Dónde quedamos?</div>
{sub("C", "Cuenta los planes.", "3 min")}
<div class="wline">El domingo mi profesor y yo vamos a {R("ir al cine.")}</div>""",
    28, """<ol><li>A: El alumno escribe solo dos planes; los huecos sirven para aceptar invitaciones.</li>
<li>B: El profesor rechaza la primera invitación con una razón. Después, cambiar de papel.</li></ol>""")

    # Página 7
    pc = [("Unidad 24", "Puedo hablar de mis experiencias."), ("Unidad 25", "Puedo describir mi carácter."),
          ("Unidad 26", "Puedo decir mis planes con ir a."), ("Unidad 26", "Puedo invitar, aceptar y rechazar.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Yo {A("voy", "min-width:14mm")} a viajar. · ¿Tú vas {A("a", "min-width:12mm")} venir? · ¿Dónde {A("quedamos", "min-width:22mm")}?</p>
<p style="margin-top:2mm"><b>2. Escribe un mensaje para invitar a un amigo: el plan, el día, la hora y el lugar.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Repaso 3</b> (Unidades 19 a 26), el último del nivel A1.</p>""")

    b.extra("Transcripciones", f"""
{sub("26.1", "Planes (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("26.2", "Los planes")}
<p>{" · ".join(S192)}</p>
{sub("26.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 26 - Planes")
