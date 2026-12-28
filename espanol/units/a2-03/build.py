# Speak! Puente A2 - Unidad 03 "Me cuesta, me encanta" (todo en español latinoamericano) - shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
import speak_engine as _se
import grammar_ref_es
_se.SERIES = "Puente"
setup(band="A2 · UNIDAD 03", audio_json=os.path.join(HERE, "audio_es-a2-unidad-03.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "hablar por teléfono", "telefono"), ("B", "usar el diccionario", "diccionario"), ("C", "conversar con amigos", "amigos"), ("D", "leer el periódico", "periodico"),
          ("E", "escuchar música", "musica"), ("F", "ver series", "series"), ("G", "tomar apuntes", "apuntes"), ("H", "escribir un correo", "correo")]
BANK = sorted(w for _, w, _ in PHOTOS)

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a2-unidad-03"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("03.1 Diálogo")
S12 = [t for _, t in lines("03.2 Repite palabras")]
S13 = [t for _, t in lines("03.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def num(rows, w="24mm"):
        return "".join(f'<li>{a} {A(x, "min-width:" + w)} {c}</li>' for a, x, c in rows)

    # 1
    cover = cover_html(T, "NIVEL A2 · UNIDAD 03", "Me cuesta, me encanta", "Aprender un idioma",
                       [("PUEDES", "decir qué te cuesta, qué te gusta y qué te molesta"),
                        ("LENGUA", "me cuesta · verbos como gustar"),
                        ("PRONUNCIACIÓN", "ue · r y rr · g y j")])
    b.page(f"""{sec(1, "Calentamiento: aprender español", "8 min")}
{sub("A", "¿Qué hacen? Escribe la expresión de cada foto.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Qué haces para aprender español? Di dos cosas.", "3 min")}
<div class="wline">Para aprender español yo {R("escucho música y veo series.")}</div>""",
    26, """<ol><li>A: comprobar y repetir las ocho expresiones.</li><li>B: preguntar <i>¿Cuántas veces por semana? ¿Desde cuándo?</i> (unidad 01).</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 formas de aprender</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>¿Qué te cuesta?: tres conversaciones</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>me cuesta · verbos como gustar</td><td>3</td></tr>
<tr><td>+ Referencia gramatical</td><td>consulta</td><td>cuadro completo (también para casa)</td><td>4</td></tr>
<tr><td>4 Errores y pronunciación</td><td>5 min</td><td>ue · r/rr · g/j</td><td>5</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>pronombres, orden y familias de palabras</td><td>6</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿A ti también?</td><td>7</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>8</td></tr></table>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro habla de su español: con Sofía, con Lucía (que estudia inglés) y con Paco, que le enseña expresiones mexicanas.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Eu gosto de ver séries</i> → <b>Me gusta ver series</b> (sin <i>de</i>). La cosa es el sujeto: <b>me gustan los verbos</b>. <i>Tenho dificuldade de falar</i> → <b>Me cuesta hablar</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4><b>¡Órale!</b> (México): ¡vamos!, ¡de acuerdo!, ¡qué sorpresa! <b>Está padre</b> = está muy bien. Solo para reconocer.</div>
<div class="box"><h4>LA REALIDAD ESPAÑOLA</h4>En España, Sofía diría <b>¡Vale!</b> y <b>mola</b> (me gusta, informal).</div>
<div class="box"><h4>AUDIO</h4>Pista 03.1 Tres diálogos (lento y natural) · Pista 03.2 Expresiones · Pista 03.3 Frases</div>""")

    # 2
    gr = [("1", "Con Sofía", ["hablar por teléfono", "leer"], "hablar por teléfono"), ("2", "Con Lucía", ["la pronunciación", "el vocabulario"], "la pronunciación"), ("3", "Con Paco", ["los verbos", "las expresiones"], "las expresiones")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}: cuesta …</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    tf = [("A Pedro le cuestan los verbos irregulares.", "V"), ("A Pedro no le gustan las series mexicanas.", "F: le encantan."), ("Lucía estudia inglés.", "V"),
          ("A Lucía le encanta la gramática.", "F: le aburre."), ("A Pedro le molestan sus errores.", "V"),
          ("Paco dice que «¡Órale!» significa una sola cosa.", "F: muchas cosas."), ("A Pedro le encanta hablar con la gente del barrio.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: ¿qué te cuesta?", "10 min")}
<p>Pedro habla de su español con Sofía, con Lucía y con Paco.</p>
{audiocard(["03.1 · SLOW", "03.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "03.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "03.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "¿Y a ti? ¿Qué te cuesta en español?", "2 min")}
<div class="wline">A mí me cuesta {R("entender a la gente.")}</div>""",
    24, """<ol><li>A: versión lenta. Antes: <i>¿Es fácil o difícil hablar por teléfono?</i></li><li>B: versión natural, parar después de cada diálogo.</li><li>C: respuesta libre; devolver: <i>¿Y a usted?</i></li></ol>""")

    # 3
    d1 = [("Pedro: Me", "cuesta", "hablar por teléfono."), ("Pedro: También me", "cuestan", "los verbos."), ("Pedro: Me", "encanta", "ver series.")]
    d2 = [("Lucía: Me", "aburre", "la gramática."), ("Pedro: Me", "molestan", "mis errores."), ("Paco: ¿Te", "gustan", "los dichos?")]
    b.page(f"""{sec(3, "Gramática: me cuesta, me encanta", "10 min")}
{sub("A", "Completa con palabras de los diálogos.", "3 min")}
<div class="two"><div><ol>{num(d1)}</ol></div><div><ol>{num(d2)}</ol></div></div>
{sub("B", "Lee y completa.", "3 min")}
<table><tr><th>persona</th><th>pronombre</th><th>+ infinitivo o singular</th><th>+ plural</th></tr>
<tr><td>a mí</td><td>{A("me", "min-width:14mm")}</td><td rowspan="5"><b>gusta · cuesta</b><br>hablar / la pronunciación</td><td rowspan="5"><b>{A("gustan", "min-width:22mm")} · {A("cuestan", "min-width:22mm")}</b><br>los verbos</td></tr>
<tr><td>a ti</td><td>{A("te", "min-width:14mm")}</td></tr>
<tr><td>a él, ella, usted</td><td>{A("le", "min-width:14mm")}</td></tr>
<tr><td>a nosotros/as</td><td>nos</td></tr>
<tr><td>a ustedes, ellos/as</td><td>{A("les", "min-width:14mm")}</td></tr></table>
<div class="box"><h4>LA REGLA</h4>El verbo concuerda con <b>la cosa</b>, no con la persona: <i>A Pedro le <b>gustan</b> las series.</i> Más: página 4.</div>
{sub("C", "Elige.", "4 min")}
<ol><li>Me {ch(["encanta", "encantan"], "encantan")} los dichos.</li><li>Nos {ch(["interesa", "interesan"], "interesa")} aprender idiomas.</li>
<li>A Lucía {ch(["le", "se"], "le")} cuesta el inglés.</li><li>¿A ustedes {ch(["les", "los"], "les")} molesta el ruido?</li></ol>""",
    28, """<ol><li>3B: señalar la flecha: <i>los verbos</i> → <i>me cuestan</i>.</li><li>Con infinitivos (uno o varios), siempre singular.</li></ol>""")

    # 4 referencia
    grammar_ref_es.costar_gustar(b)

    # 5
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Yo gusto de ver series.</td><td><b>Me gusta ver series.</b></td></tr>
<tr><td>Me cuesta de hablar.</td><td><b>Me cuesta hablar.</b></td></tr>
<tr><td>Me gusta los verbos.</td><td><b>Me gustan los verbos.</b></td></tr>
<tr><td>Me encanta mucho.</td><td><b>Me encanta.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["03.2", "03.3"])}
{sub("A", "Escucha y repite.", "2 min", "03.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S12)}</div>
{sub("B", "Escucha y repite.", "3 min", "03.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S13)}</div>
<div class="box"><h4>SONIDOS</h4><b>ue</b> en una sola sílaba: <i>c<b>ue</b>sta, p<b>ue</b>do</i> &nbsp;·&nbsp; <b>r</b> / <b>rr</b>: <i>pe<b>r</b>o, abu<b>rr</b>e</i> &nbsp;·&nbsp; <b>g</b> suave: <i>me <b>g</b>usta</i>, pero <b>ge</b> = j: <i><b>g</b>ente</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li><li>4A/4B: repetir dos veces; vibrar bien la <b>rr</b>.</li></ol>""")

    # 6
    g1 = [("A mí", "me cuesta", "escribir. (costar)"), ("¿A ti", "te gustan", "las canciones? (gustar)"), ("A Paco", "le encanta", "su barrio. (encantar)"),
          ("A nosotros", "nos interesan", "los idiomas. (interesar)"), ("A ellos", "les molesta", "el ruido. (molestar)"), ("A usted", "le cuestan", "los nombres. (costar)")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")} {c}</li>' for i, (a, x, c) in enumerate(g1)]
    pq = [("cuesta / me / por teléfono / hablar", "Me cuesta hablar por teléfono."), ("le / a Lucía / la gramática / aburre", "A Lucía le aburre la gramática."), ("los dichos / te / ¿ / gustan / ?", "¿Te gustan los dichos?")]
    pql = "".join(f'<div class="wline"><span class="small">{q}</span> &nbsp;→ {R(a)}</div>' for q, a in pq)
    wb = [("aburrir", "aburrido"), ("interesar", "interesante"), ("molestar", "molesto"), ("encantar", "encantador")]
    wbr = "".join(f'<td style="width:25%;text-align:center"><b>{v}</b><br>{A(n, "min-width:34mm")}</td>' for v, n in wb)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el pronombre y el verbo.", "3 min")}
{twocol(gl, 4)}
{sub("B", "Ordena y escribe.", "3 min")}
{pql}
{sub("C", "Constructor de palabras: verbo → adjetivo.", "2 min")}
<table class="ck"><tr>{wbr}</tr></table>""",
    30, """<ol><li>A: primero el pronombre, después el verbo.</li><li>B: aceptar <i>Hablar por teléfono me cuesta.</i></li><li>C: una frase con cada adjetivo: <i>Es una serie interesante.</i></li></ol>""")

    # 7
    ent = ["hablar por teléfono", "la pronunciación", "los verbos", "ver series sin subtítulos", "escribir correos"]
    tr = "".join(f"<tr><td>{q}</td><td></td><td></td></tr>" for q in ent)
    b.page(f"""{sec(6, "Conversación: ¿a ti también?", "12 min")}
{sub("A", "¿Te cuesta o te gusta? Prepara tus respuestas.", "3 min")}
<table class="ck"><tr><th style="width:84mm">en español</th><th>yo</th><th>mi profesor/a</th></tr>{tr}</table>
{sub("B", "Pregunta a tu profesor. Después, cambien.", "5 min")}
<div class="msg"><b>A:</b> ¿Te cuesta hablar por teléfono?<br><b>B:</b> Sí, me cuesta mucho. ¿Y a ti?<br><b>A:</b> A mí también. / A mí no.<br><b>B:</b> ¿Por qué?<br><b>A:</b> Porque me encanta hablar.</div>
{sub("C", "Tu vida: di una cosa de cada tipo y explica por qué.", "4 min")}
<div class="box" style="margin-top:0">Me encanta … · Me interesa … · Me aburre … · Me molesta … · Me cuesta … · A mí también. · A mí tampoco.</div>""",
    26, """<ol><li>B: enseñar <i>A mí también / A mí tampoco / A mí no / A mí sí</i>.</li><li>C: no interrumpir; anotar errores y corregir al final.</li></ol>""")

    # 8
    pc = ["Puedo decir qué me cuesta.", "Puedo decir qué me gusta y qué me molesta.", "Puedo decir a mí también / tampoco.", "Puedo decir cómo me siento."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>Mi español y yo.</b> Escribe un texto (50–75 palabras): desde cuándo estudias español · qué te encanta · qué te cuesta · qué te aburre o te molesta · cómo te sientes cuando hablas.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Modelo: <i>Estudio español desde hace un año. Me encanta escuchar música y ver series. Me interesan los países de América Latina. Me cuesta hablar por teléfono y me cuestan los verbos irregulares. No me aburre la gramática, pero me molestan mis errores. Cuando hablo, me siento un poco nervioso.</i></p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 03.1 · ¿Qué te cuesta? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 03.2 · Las expresiones")}
<p>{" · ".join(x.rstrip(".") for x in S12)}</p>
{sub("C", "Pista 03.3 · Las frases")}
<p>{" · ".join(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Puente 03 - Me cuesta, me encanta")
