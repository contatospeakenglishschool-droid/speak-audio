# Speak! Esencial A1 - Unidad 21 "Mi colonia" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 7): describir la colonia y la ciudad, servicios y tiendas; algún / ningún / mucho; lo que más me gusta.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 21", audio_json=os.path.join(HERE, "audio_es-a1-unidad-21.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "la librería", "libreria"), ("B", "el parque", "parque"), ("C", "el banco", "banco"), ("D", "la panadería", "panaderia"),
          ("E", "la farmacia", "farmacia"), ("F", "el supermercado", "super"), ("G", "el mercado", "mercado"), ("H", "la escuela", "escuela")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-21"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("21.1 Diálogo")
S192 = [t for _, t in lines("21.2 Repite palabras")]
S193 = [t for _, t in lines("21.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 21", "Mi colonia", "El barrio y la ciudad",
                       [("PUEDES", "describir tu colonia y decir qué te gusta más"),
                        ("LENGUA", "algún / alguna · ningún / ninguna · mucho · lo que más me gusta"),
                        ("PRONUNCIACIÓN", "la tilde · ll · qu")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["para comprar", "para estudiar o leer", "para pasear"])
    b.page(f"""{sec(1, "Calentamiento: la colonia", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "21.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe un lugar en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 21.2. Preguntar: <i>¿Hay un parque en tu colonia?</i></li>
<li>B: Ejemplo: <i>para comprar: el mercado · para estudiar o leer: la librería · para pasear: el parque</i>.</li>
<li>Repaso: <i>hay</i> y <i>está</i> (Unidad 8): <i>¿Dónde está tu casa?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 lugares de la colonia con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>La colonia de Pedro: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>algún · ningún · mucho · lo que más me gusta</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>tilde · ll · qu</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>cuantificadores</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Dos colonias: ¿cuál prefieres?</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Tres cosas: <b>algún / alguna</b> (pregunta), <b>ningún / ninguna</b> (respuesta negativa) y <b>lo que más me gusta es…</b>. <i>Hay</i> y <i>está</i> vuelven de la Unidad 8.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro busca una farmacia y un banco con la ayuda de doña Carmen. A Lucía le cuenta que lo que más le gusta de su colonia es el parque. Sofía busca un mercado y una librería.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Tiene una farmacia en la esquina</i> ✗ → <b>Hay una farmacia</b>. <i>ninguno banco</i> ✗ → <b>ningún banco</b>. <i>muchas cafés</i> ✗ → <b>muchos cafés</b>. <i>bairro</i> → <b>colonia / barrio</b>; <i>padaria</i> → <b>panadería</b>; <i>escola</i> → <b>escuela</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México los barrios se llaman <b>colonias</b>; en otros países, <b>barrio</b>. Una <b>cuadra</b> es el espacio entre dos calles. El <b>tianguis</b> es un mercado en la calle, un día por semana.</div>
<div class="box"><h4>AUDIO</h4>Pista 21.1 Tres diálogos (lento y natural) · Pista 21.2 Lugares · Pista 21.3 Frases</div>""")

    # Página 2
    gr = [("1", "La farmacia está …", ["en la esquina", "cerca del metro"], "en la esquina"), ("2", "Lo que más le gusta a Pedro es …", ["el parque", "el café"], "el parque"), ("3", "En la colonia de Pedro no hay …", ["mercado", "librería"], "librería")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿Hay", "alguna", " farmacia por aquí?"), ("No hay", "ningún", " banco."), ("Tiene", "muchos", " cafés."),
          ("Lo que más me", "gusta", " es el parque."), ("¿Hay", "algún", " mercado cerca?"), ("Hay", "muchas", " tiendas.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: la colonia de Pedro", "10 min")}
<p>Pedro habla de su colonia con doña Carmen, con Lucía y con Sofía.</p>
{audiocard(["21.1 · SLOW", "21.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "21.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "21.1 · NATURAL")}
<div class="bank">algún · alguna · gusta · muchas · muchos · ningún</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Cómo es tu colonia?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Dónde hay un banco?</i> (Cerca del metro).</li>
<li>C: Los diálogos están en la última página. Pedro usa <i>usted</i> con doña Carmen.</li></ol>""")

    # Página 3
    qt = [("pregunta", "¿Hay <b>algún</b> mercado?", "¿Hay <b>alguna</b> farmacia?"), ("sí", "Sí, hay <b>uno</b>.", "Sí, hay <b>una</b>."), ("no", "No, no hay <b>ningún</b> mercado.", "No, no hay <b>ninguna</b>.")]
    tt = "".join(f"<tr><td class='small'>{a}</td><td>{x}</td><td>{y}</td></tr>" for a, x, y in qt)
    mu = [("mucho tráfico", "mucha gente"), ("muchos cafés", "muchas tiendas")]
    tm = "".join(f"<tr><td><b>{x}</b></td><td><b>{y}</b></td></tr>" for x, y in mu)
    chk = [("¿Hay … panadería?", ["algún", "alguna"], "alguna"), ("No hay … parque.", ["ningún", "ninguna"], "ningún"), ("Hay … tiendas.", ["muchos", "muchas"], "muchas"), ("… una escuela cerca.", ["Hay", "Tiene"], "Hay")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: algún, ningún, mucho", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0"><tr><th></th><th>el mercado</th><th>la farmacia</th></tr>{tt}</table>
<table class="ck" style="margin:1.5mm 0 0">{tm}</table>
<div class="box"><h4>LA REGLA</h4><b>No</b> hay <b>ningún</b> banco: con <i>ningún</i>, siempre <b>no</b> antes de <i>hay</i>. &nbsp;·&nbsp; Para elegir lo mejor: <b>Lo que más me gusta</b> de mi colonia <b>es</b> el parque.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre tu colonia.", "3 min")}
<div class="wline">¿Hay algún parque? {R("Sí, hay uno muy bonito.")}</div><div class="wline">¿Qué es lo que más te gusta? {R("Lo que más me gusta es el mercado.")}</div>""",
    32, """<ol><li>3A: Explicar primero con la propia colonia: <i>Hay una panadería. No hay ningún cine.</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>En mi calle tiene un banco.</td><td><b>En mi calle hay un banco.</b></td></tr>
<tr><td>No hay ninguno parque.</td><td><b>No hay ningún parque.</b></td></tr>
<tr><td>Hay muchas cafés.</td><td><b>Hay muchos cafés.</b></td></tr>
<tr><td>Lo que más gusto es el parque.</td><td><b>Lo que más me gusta es el parque.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["21.2", "21.3"])}
{sub("A", "Escucha y repite.", "2 min", "21.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "21.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4>La <b>tilde</b> marca la sílaba fuerte: <i>alg<b>ú</b>n, ning<b>ú</b>n, librer<b>í</b>a</i> &nbsp;·&nbsp; <b>ll</b> = <b>y</b>: <i>ca<b>ll</b>e</i> &nbsp;·&nbsp; <b>qu</b> sin u: <i>a<b>qu</b>í, es<b>qu</b>ina, tran<b>qu</b>ila</i></div>""",
    36, """<ol><li>Errores: <i>tiene</i> por <i>hay</i> es el más frecuente. Insistir.</li>
<li>4A/4B: Repetir dos veces.</li></ol>""")

    # Página 5
    gs = [("¿Hay", "supermercado por aquí?", "algún"), ("¿Hay", "librería cerca?", "alguna"), ("No, no hay", "cine.", "ningún"),
          ("No, no hay", "escuela en esta calle.", "ninguna"), ("En el centro hay", "tráfico.", "mucho"), ("En el parque hay", "gente.", "mucha")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:18mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    df = [("Compro pan en la …", "panadería"), ("Compro medicinas en la …", "farmacia"), ("Compro libros en la …", "librería"), ("Los niños estudian en la …", "escuela")]
    fl = [f'<li value="{i+1}">{a} {A(x, "min-width:30mm")}</li>' for i, (a, x) in enumerate(df)]
    od = [("hay / no / banco / ningún", "No hay ningún banco."), ("alguna / ¿ / farmacia / hay / ?", "¿Hay alguna farmacia?"), ("gusta / lo / me / que / es / más / el / parque", "Lo que más me gusta es el parque.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: algún, alguna, ningún, ninguna, mucho, mucha.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Escribe el lugar.", "3 min")}
<ol>{"".join(fl)}</ol>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: <i>gente</i> es singular en español: <i>mucha gente</i>.</li>
<li>B: Después, al revés: <i>¿Qué compras en el mercado?</i></li></ol>""")

    # Página 6
    cl = [("parque", "✓", "✗"), ("mercado", "✓", "✗"), ("supermercado", "✗", "✓"), ("cines", "✗", "✓✓✓"), ("cafés", "✓✓✓", "✓"), ("tráfico", "✓", "✓✓✓")]
    tc = "".join(f"<tr><td>{a}</td><td style='text-align:center'>{x}</td><td style='text-align:center'>{y}</td></tr>" for a, x, y in cl)
    b.page(f"""{sec(6, "Conversación", "12 min")}
<table style="margin:0"><tr><th></th><th style="width:45mm">Colonia Las Flores</th><th style="width:45mm">Colonia Centro</th></tr>{tc}</table>
<p class="small">✓ = sí hay · ✓✓✓ = hay muchos · ✗ = no hay</p>
{sub("A", "Pregunta y contesta sobre las dos colonias.", "5 min")}
<div class="msg"><b>A:</b> ¿Hay algún parque en la colonia Centro?<br><b>B:</b> No, no hay ninguno.<br><b>A:</b> ¿Cuál prefieres?<br><b>B:</b> Prefiero Las Flores porque…</div>
{sub("B", "Tu colonia. El profesor pregunta.", "7 min")}
<ol style="line-height:1.8"><li>¿Cómo es tu colonia? ¿Es tranquila?</li><li>¿Qué hay? ¿Qué no hay?</li><li>¿Qué es lo que más te gusta?</li></ol>""",
    28, """<ol><li>A: Turnos: primero el alumno pregunta, después contesta. Enseñar <i>no hay ninguno / ninguna</i> (sin sustantivo).</li>
<li>B: Si el alumno trae una foto de su barrio, usarla. Dar palabras: <i>tranquila, bonita, ruidosa, el gimnasio, el cine</i>.</li></ol>""")

    # Página 7
    pc = [("Unidad 19", "Puedo decir qué lleva un plato."), ("Unidad 20", "Puedo pedir en un restaurante."),
          ("Unidad 21", "Puedo decir qué hay en mi colonia."), ("Unidad 21", "Puedo decir qué es lo que más me gusta.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; ¿Hay {A("alguna", "min-width:16mm")} panadería? · No hay {A("ningún", "min-width:16mm")} cine. · Hay {A("muchos", "min-width:16mm")} cafés.</p>
<p style="margin-top:2mm"><b>2. Describe tu colonia en cinco frases: qué hay, qué no hay y qué es lo que más te gusta.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Unidad 22</b>. Pedir al alumno que repase los lugares de la colonia.</p>""")

    b.extra("Transcripciones", f"""
{sub("21.1", "La colonia de Pedro (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("21.2", "Los lugares")}
<p>{" · ".join(S192)}</p>
{sub("21.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 21 - Mi colonia")
