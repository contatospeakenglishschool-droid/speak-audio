# Speak! Esencial A1 - Unidad 24 "¿Alguna vez…?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 7): experiencias; pretérito perfecto y participios irregulares frecuentes; ya / todavía no / nunca.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 24", audio_json=os.path.join(HERE, "audio_es-a1-unidad-24.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "montar a caballo", "caballo"), ("B", "viajar en avión", "avion"), ("C", "acampar", "acampar"), ("D", "subir a una pirámide", "piramide"),
          ("E", "comer chapulines", "chapulines"), ("F", "volar en globo", "globo"), ("G", "nadar en un cenote", "cenote"), ("H", "bucear", "bucear")]
key = lambda w: w
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-24"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("24.1 Diálogo")
S192 = [t for _, t in lines("24.2 Repite palabras")]
S193 = [t for _, t in lines("24.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 24", "¿Alguna vez…?", "Las experiencias",
                       [("PUEDES", "hablar de experiencias: lo que has hecho y lo que no"),
                        ("LENGUA", "he · has · ha + -ado / -ido · ya · todavía no · nunca"),
                        ("PRONUNCIACIÓN", "la h muda · ch · la d suave")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["me gusta", "quiero probar", "no, gracias"])
    b.page(f"""{sec(1, "Calentamiento: las experiencias", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "24.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe una actividad en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 24.2. Explicar con la foto: <i>los chapulines</i> son saltamontes fritos; un <i>cenote</i> es un pozo natural de agua.</li>
<li>B: Respuestas libres.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 experiencias con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Las experiencias de Pedro: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>pretérito perfecto · ya, todavía no, nunca</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>h · ch · d</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>participios y frecuencia</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿Alguna vez has…?</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>El primer pasado: <b>he / has / ha + participio</b>, solo para experiencias (<i>alguna vez</i>). Cuatro participios irregulares: <i>visto, hecho, escrito, puesto</i>. No hace falta introducir otros pasados.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Javier, que es guía, pregunta a Pedro por las pirámides de Teotihuacán. Pedro ya ha probado los chapulines (¡Lucía nunca!). Doña Carmen ha ido muchas veces a Oaxaca; Pedro, todavía no.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Tengo comido</i> ✗ → <b>He comido</b> (el auxiliar es siempre <i>haber</i>). <i>He veído</i> ✗ → <b>He visto</b>. <i>Lo he ya visto</i> ✗ → <b>Ya lo he visto</b> (no separar <i>he</i> + participio). En español, <i>tengo comido</i> no significa «tenho comido».</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México y otros países, para una acción terminada se prefiere el pasado simple (<i>Ayer comí</i>, que se estudia en A2). El perfecto se usa sobre todo para experiencias. Los <b>chapulines</b> son típicos de Oaxaca.</div>
<div class="box"><h4>AUDIO</h4>Pista 24.1 Tres diálogos (lento y natural) · Pista 24.2 Experiencias · Pista 24.3 Frases</div>""")

    # Página 2
    gr = [("1", "Pedro … en globo.", ["ha volado", "no ha volado"], "no ha volado"), ("2", "Pedro … chapulines.", ["ha comido", "no ha comido"], "ha comido"), ("3", "Doña Carmen ha ido a Oaxaca …", ["una vez", "muchas veces"], "muchas veces")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿", "Has", " subido a las pirámides?"), ("No,", "todavía", " no he ido."), ("No,", "nunca", ". ¡Quiero hacerlo!"),
          ("Sí,", "ya", " los he probado."), ("Yo nunca los he", "comido", "."), ("¿Ya ha", "visto", " usted el Zócalo?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Alguna vez…?", "10 min")}
<p>Pedro habla con Javier, con Lucía y con doña Carmen.</p>
{audiocard(["24.1 · SLOW", "24.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "24.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "24.1 · NATURAL")}
<div class="bank">comido · Has · nunca · todavía · visto · ya</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Te gusta viajar?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página. Notar <i>¿Ha visto usted…?</i> (usted) y <i>¿Has…?</i> (tú).</li></ol>""")

    # Página 3
    vb = [("yo", "he"), ("tú", "has"), ("usted / él / ella", "ha")]
    tv = "".join(f"<tr><td class='small'>{a}</td><td><b>{x}</b></td><td>viajado · comido · ido</td></tr>" for a, x in vb)
    pt = [("-ar → -ado", "viajar → viaj<b>ado</b>"), ("-er / -ir → -ido", "comer → com<b>ido</b> · ir → <b>ido</b>"), ("irregulares", "ver → <b>visto</b> · hacer → <b>hecho</b> · escribir → <b>escrito</b> · poner → <b>puesto</b>")]
    tp = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td></tr>" for a, x in pt)
    chk = [("Yo … comido tacos.", ["he", "tengo"], "he"), ("¿Has … esta película?", ["visto", "veído"], "visto"), ("No, … no he ido.", ["ya", "todavía"], "todavía"), ("Sí, … .", ["ya lo he hecho", "lo he ya hecho"], "ya lo he hecho")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: ¿Alguna vez has…?", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{tv}</table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>¿Alguna vez has</b> …? — Sí, <b>ya</b> he … / Sí, <b>muchas veces</b>. · No, <b>todavía no</b>. / No, <b>nunca</b>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Has viajado en avión? {R("Sí, muchas veces.")}</div><div class="wline">¿Has nadado en un cenote? {R("No, todavía no.")}</div>""",
    32, """<ol><li>3A: Explicar primero con la propia vida: <i>He viajado a Perú. Nunca he volado en globo.</i> <i>He, has, ha</i> + participio, siempre juntos.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Tengo comido chapulines.</td><td><b>He comido chapulines.</b></td></tr>
<tr><td>He veído la pirámide.</td><td><b>He visto la pirámide.</b></td></tr>
<tr><td>Lo he ya visto.</td><td><b>Ya lo he visto.</b></td></tr>
<tr><td>Nunca no he ido.</td><td><b>Nunca he ido.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["24.2", "24.3"])}
{sub("A", "Escucha y repite.", "2 min", "24.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "24.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4>La <b>h</b> no suena: <i><b>h</b>e, <b>h</b>as, <b>h</b>echo</i> &nbsp;·&nbsp; <b>ch</b> = «tch»: <i><b>ch</b>apulines, he<b>ch</b>o</i> &nbsp;·&nbsp; La <b>d</b> entre vocales es suave: <i>comi<b>d</b>o, viaja<b>d</b>o</i></div>""",
    36, """<ol><li>Errores: <i>tener</i> como auxiliar es el error número uno. Repetir <i>he comido</i> varias veces.</li>
<li>4A/4B: Repetir dos veces.</li></ol>""")

    # Página 5
    gs = [("Yo he", "(viajar) a Chile.", "viajado"), ("¿Has", "(comer) mole?", "comido"), ("Ella ha", "(subir) a la pirámide.", "subido"),
          ("No he", "(ver) el Zócalo.", "visto"), ("Hoy he", "(hacer) la comida.", "hecho"), ("Usted ha", "(escribir) un correo.", "escrito")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:20mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    sp = [("●●● Sí, … veces.", "muchas"), ("✓ Sí, … he ido.", "ya"), ("… no, pero quiero ir.", "Todavía"), ("✗ No, … he buceado.", "nunca")]
    fl = [f'<li value="{i+1}">{a} → {A(x, "min-width:26mm")}</li>' for i, (a, x) in enumerate(sp)]
    od = [("vez / alguna / ¿ / has / acampado / ?", "¿Alguna vez has acampado?"), ("he / globo / nunca / volado / en", "Nunca he volado en globo."), ("he / ya / visto / lo", "Ya lo he visto.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el participio.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Completa: muchas, nunca, Todavía, ya.", "3 min")}
<ol>{"".join(fl)}</ol>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: Los participios no cambian con la persona ni con el género: <i>ella ha subido</i>.</li>
<li>C: Otra respuesta correcta en 2: <i>No he volado nunca en globo</i> (con <i>no</i>).</li></ol>""")

    # Página 6
    sv = ["montar a caballo", "comer chapulines", "acampar", "bucear", "volar en globo"]
    tsv = "".join(f"<tr><td>¿Has … {x}?</td><td></td><td></td></tr>".replace("¿Has … ", "") for x in sv)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta al profesor. Contesta también.", "7 min")}
<table class="ck"><tr><th>¿Alguna vez has …?</th><th style="width:44mm">yo</th><th style="width:44mm">mi profesor</th></tr>{tsv}</table>
<div class="msg"><b>A:</b> ¿Alguna vez has montado a caballo?<br><b>B:</b> Sí, dos veces. ¿Y tú?<br><b>A:</b> No, todavía no.</div>
{sub("B", "Tu lista. Contesta al profesor.", "5 min")}
<ol style="line-height:1.8"><li>¿Qué has hecho que te gusta mucho?</li><li>¿Qué no has hecho todavía y quieres hacer?</li><li>¿Qué no quieres hacer nunca?</li></ol>""",
    28, """<ol><li>A: El alumno transforma el infinitivo: <i>montar → has montado</i>. Si la respuesta es <i>sí</i>, preguntar <i>¿Cuántas veces?</i> o <i>¿Te ha gustado?</i> (como frase hecha).</li>
<li>B: Para lo que quiere hacer: <i>quiero</i> + infinitivo (Unidad 6).</li></ol>""")

    # Página 7
    pc = [("Unidad 22", "Puedo preguntar cómo llegar."), ("Unidad 23", "Puedo decir qué sé hacer."),
          ("Unidad 24", "Puedo preguntar ¿Alguna vez has…?"), ("Unidad 24", "Puedo usar ya, todavía no y nunca.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Yo {A("he", "min-width:14mm")} viajado. · ¿Tú {A("has", "min-width:14mm")} comido? · No he {A("visto", "min-width:18mm")} (ver) el mar de Cancún.</p>
<p style="margin-top:2mm"><b>2. Escribe cinco frases sobre tus experiencias: ya, muchas veces, todavía no, nunca.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Unidad 25, ¿Cómo eres?</b> Las cualidades y los defectos.</p>""")

    b.extra("Transcripciones", f"""
{sub("24.1", "¿Alguna vez…? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("24.2", "Las experiencias")}
<p>{" · ".join(S192)}</p>
{sub("24.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 24 - Alguna vez")
