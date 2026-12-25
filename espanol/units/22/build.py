# Speak! Esencial A1 - Unidad 22 "¿Cómo llego?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 7): pedir y dar indicaciones; a, de, en; al lado de, cerca, lejos; imperativo fijo (siga, gire).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 22", audio_json=os.path.join(HERE, "audio_es-a1-unidad-22.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "la iglesia", "iglesia"), ("B", "el puente", "puente"), ("C", "el cine", "cine"), ("D", "la plaza", "plaza"),
          ("E", "el hospital", "hospital"), ("F", "el semáforo", "semaforo"), ("G", "el museo", "museo"), ("H", "la estación", "estacion")]


def mapa():
    """Clean street map; black X = student, facing north."""
    def box(x, y, w, h, name):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#dfe5e3" stroke="#b9c4c1" stroke-width=".3"/>'
                f'<text x="{x+w/2}" y="{y+h/2+1.3}" text-anchor="middle" font-size="3.6" font-weight="700" fill="#27474f">{name}</text>')
    def st(x, y, t, rot=""):
        return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="2.7" letter-spacing=".3" fill="#8a8a80"{rot}>{t}</text>'
    return ('<svg viewBox="0 0 180 108" width="100%" style="display:block;border-radius:2mm">'
            '<rect width="180" height="108" fill="#f1eee6"/>'
            '<g stroke="#fff" stroke-width="9"><line x1="0" y1="34" x2="180" y2="34"/><line x1="0" y1="72" x2="180" y2="72"/><line x1="90" y1="0" x2="90" y2="108"/></g>'
            + box(20, 6, 62, 21, "MUSEO") + box(98, 6, 62, 21, "CINE")
            + box(20, 42, 62, 22, "HOSPITAL") + box(98, 42, 62, 22, "PLAZA")
            + box(20, 80, 62, 22, "FARMACIA") + box(98, 80, 62, 22, "BANCO")
            + st(40, 35, "CALLE HIDALGO") + st(140, 35, "CALLE HIDALGO") + st(40, 73, "AV. JUÁREZ") + st(140, 73, "AV. JUÁREZ")
            + st(90, 53, "CALLE MADERO", ' transform="rotate(-90 90 53)"')
            + '<path d="M87 92 L93 98 M93 92 L87 98" stroke="#111" stroke-width="1.8"/>'
            '<path d="M90 89 L90 83 M87.8 85.5 L90 83 L92.2 85.5" stroke="#111" stroke-width=".9" fill="none"/>'
            '</svg><p class="small" style="margin:1mm 0 0">X = Estás aquí</p>')

key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-22"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("22.1 Diálogo")
S192 = [t for _, t in lines("22.2 Repite palabras")]
S193 = [t for _, t in lines("22.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 22", "¿Cómo llego?", "Las indicaciones",
                       [("PUEDES", "preguntar y explicar cómo llegar a un lugar"),
                        ("LENGUA", "¿cómo llego a…? · siga · gire · cruce · al lado de · cerca / lejos"),
                        ("PRONUNCIACIÓN", "g / j · z = [s] · ll")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["cerca de mi casa", "lejos de mi casa", "no hay"])
    b.page(f"""{sec(1, "Calentamiento: la ciudad", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "22.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe un lugar en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 22.2. Preguntar: <i>¿Hay algún museo en tu ciudad?</i> (Unidad 21).</li>
<li>B: Respuestas libres. Aclarar <i>cerca</i> y <i>lejos</i> con gestos.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 lugares de la ciudad con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Pedro pregunta y explica: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>siga · gire · cruce · al lado de, enfrente de</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>g / j · z · ll</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>indicaciones y preposiciones</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>El mapa: ¿cómo llego?</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Tres órdenes fijas con <i>usted</i> (<b>siga, gire, cruce</b>), que se aprenden como frases, sin explicar el imperativo, y los lugares relativos: <b>al lado de, enfrente de, cerca de, lejos de</b>.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro busca un museo y pregunta a una señora. Javier le explica dónde está el cine. Después, un señor le pregunta a Pedro por un hospital: ¡Pedro ya puede ayudar!</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Vire à direita</i> ✗ → <b>Gire a la derecha</b>. <i>Siga direto</i> ✗ → <b>Siga derecho</b>. <i>Voy en pie</i> ✗ → <b>Voy a pie</b>. <i>al lado de el banco</i> ✗ → <b>al lado del banco</b>. <i>en frente a</i> ✗ → <b>enfrente de</b>. Ojo: <b>derecho</b> (recto) y <b>derecha</b> (lado) son diferentes.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se oye <b>dé vuelta a la derecha</b> además de <i>gire</i> o <i>doble</i>. Las distancias se cuentan en <b>cuadras</b>. En Buenos Aires el metro se llama <i>subte</i>.</div>
<div class="box"><h4>AUDIO</h4>Pista 22.1 Tres diálogos (lento y natural) · Pista 22.2 Lugares · Pista 22.3 Frases</div>""")

    # Página 2
    gr = [("1", "El museo está …", ["cerca", "lejos"], "cerca"), ("2", "Para ir al cine, es mejor ir …", ["a pie", "en metro"], "en metro"), ("3", "El hospital está a … cuadras.", ["dos", "cinco"], "dos")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("", "Siga", " derecho."), ("", "Gire", " a la izquierda."), ("Está", "enfrente", " de la plaza."),
          ("Al", "lado", " del banco."), ("", "Cruce", " la plaza."), ("A dos", "cuadras", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Cómo llego?", "10 min")}
<p>Pedro pregunta en la calle, habla con Javier y ayuda a un señor.</p>
{audiocard(["22.1 · SLOW", "22.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "22.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "22.1 · NATURAL")}
<div class="bank">Cruce · cuadras · enfrente · Gire · lado · Siga</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Preguntas en la calle cuando no sabes el camino?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. El alumno puede hacer los gestos (derecha, izquierda, derecho).</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    qt = [("→", "Gire a la derecha."), ("←", "Gire a la izquierda."), ("↑", "Siga derecho."), ("⇥", "Cruce la calle.")]
    tt = "".join(f"<td style='width:25%;text-align:center'><b style='font-size:13pt'>{a}</b><br><span class='small'>{x}</span></td>" for a, x in qt)
    pr = [("al lado de", "La farmacia está al lado del banco."), ("enfrente de", "El cine está enfrente de la plaza."), ("cerca de / lejos de", "Mi casa está cerca del metro."), ("a pie / en metro", "Voy a pie. Javier va en metro.")]
    tp = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td></tr>" for a, x in pr)
    chk = [("La iglesia está al lado … museo.", ["de el", "del"], "del"), ("Gire a la … .", ["derecha", "derecho"], "derecha"), ("Voy … pie.", ["a", "en"], "a"), ("¿Cómo llego … museo?", ["al", "en el"], "al")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: las indicaciones", "10 min")}
{sub("A", "Lee.", "3 min")}
<table class="ck" style="margin:0"><tr>{tt}</tr></table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>¿Cómo llego a</b> la plaza? · <b>a</b> + el = <b>al</b> &nbsp;·&nbsp; <b>de</b> + el = <b>del</b> &nbsp;·&nbsp; Con <i>usted</i>: <b>siga, gire, cruce</b>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre tu casa.", "3 min")}
<div class="wline">¿Qué hay cerca de tu casa? {R("Hay un mercado cerca de mi casa.")}</div><div class="wline">¿Cómo vas al trabajo? {R("Voy en metro.")}</div>""",
    32, """<ol><li>3A: Explicar primero con el cuerpo: levantarse, girar, seguir. Después, con objetos de la mesa: <i>El vaso está al lado del teléfono.</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Siga direto.</td><td><b>Siga derecho.</b></td></tr>
<tr><td>Voy en pie.</td><td><b>Voy a pie.</b></td></tr>
<tr><td>Al lado de el banco.</td><td><b>Al lado del banco.</b></td></tr>
<tr><td>Vire a la derecha.</td><td><b>Gire a la derecha.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["22.2", "22.3"])}
{sub("A", "Escucha y repite.", "2 min", "22.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "22.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>gi / ge</b> suenan como <b>j</b>: <i><b>gi</b>re</i> &nbsp;·&nbsp; <b>z</b> = <b>s</b>: <i>pla<b>z</b>a, i<b>z</b>quierda, cru<b>c</b>e</i> &nbsp;·&nbsp; <b>ll</b> = <b>y</b>: <i><b>ll</b>ego, ca<b>ll</b>e</i></div>""",
    36, """<ol><li>Errores: <i>derecho / derecha</i> se confunden mucho. Practicar con gestos.</li>
<li>4A/4B: Repetir dos veces. En 4B, el alumno repite y hace el gesto.</li></ol>""")

    # Página 5
    fr = [("Perdón, ¿cómo", "al museo?", "llego"), ("", "derecho por esta calle.", "Siga"), ("", "a la izquierda en el semáforo.", "Gire"),
          ("El banco está al lado", "cine.", "del"), ("¿Vas", "pie?", "a"), ("No está lejos: está", ".", "cerca")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:18mm")} {t}</li>' for i, (c, t, x) in enumerate(fr)]
    qa = [("¿Cómo llego a la plaza?", "Siga derecho."), ("¿Está lejos?", "No, a dos cuadras."), ("¿Hay un metro por aquí?", "Sí, en la esquina."), ("Muchas gracias.", "De nada.")]
    ans = ["Sí, en la esquina.", "De nada.", "Siga derecho.", "No, a dos cuadras."]
    al = "abcd"
    ql = "".join(f'<tr><td>{i+1}. {q}</td><td style="width:14mm">{A(al[ans.index(a)], "min-width:8mm")}</td><td>{al[i]}) {ans[i]}</td></tr>' for i, (q, a) in enumerate(qa))
    od = [("llego / ¿ / cómo / al / cine / ?", "¿Cómo llego al cine?"), ("derecha / la / a / gire", "Gire a la derecha."), ("enfrente / está / plaza / de / la", "Está enfrente de la plaza.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: a, cerca, del, Gire, llego, Siga.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Une la frase y la respuesta.", "3 min")}
<table class="ck">{ql}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>B: Después, leer en parejas sin mirar la columna de la derecha.</li>
<li>C: El alumno usa todas las palabras.</li></ol>""")

    # Página 6
    b.page(f"""{sec(6, "Conversación", "12 min")}
{mapa()}
{sub("A", "Pregunta al profesor: el museo, el cine, el banco.", "6 min")}
<div class="msg"><b>A:</b> Perdón, ¿cómo llego al hospital?<br><b>B:</b> Siga derecho y gire a la izquierda en la avenida Juárez. El hospital está a la derecha.</div>
{sub("B", "Ahora el profesor pregunta. Explica el camino.", "6 min")}
<p>¿Cómo llego a la plaza? ¿Y a la farmacia? ¿Dónde está el banco?</p>""",
    40, """<ol><li>Empezar siempre desde la X, mirando al norte (la flecha). <b>Museo:</b> derecho hasta la calle Hidalgo, izquierda; está a la derecha. <b>Cine:</b> derecho hasta Hidalgo, derecha; está a la izquierda. <b>Banco:</b> está a la derecha, antes de la avenida Juárez.</li>
<li><b>Plaza:</b> derecho hasta Juárez, derecha; está a la izquierda. <b>Farmacia:</b> a la izquierda, antes de Juárez.</li></ol>""")

    # Página 7
    pc = [("Unidad 20", "Puedo pedir en un restaurante."), ("Unidad 21", "Puedo decir qué hay en mi colonia."),
          ("Unidad 22", "Puedo preguntar cómo llegar a un lugar."), ("Unidad 22", "Puedo explicar un camino corto.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Siga {A("derecho", "min-width:18mm")}. · Gire a la {A("derecha", "min-width:18mm")}. · Está al lado {A("del", "min-width:14mm")} cine.</p>
<p style="margin-top:2mm"><b>2. Explica cómo llegar de tu casa a un lugar que te gusta (cinco frases).</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Unidad 23, ¿Sabes manejar?</b> Preguntar al alumno qué sabe hacer bien.</p>""")

    b.extra("Transcripciones", f"""
{sub("22.1", "¿Cómo llego? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("22.2", "Los lugares")}
<p>{" · ".join(S192)}</p>
{sub("22.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 22 - Como llego")
