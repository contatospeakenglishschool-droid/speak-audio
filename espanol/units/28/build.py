# Speak! Esencial A1 - Unidad 28 "¿Dónde vives?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (bloque 4 del A1): la casa y los muebles; hay / está(n); en, sobre, debajo de, al lado de
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 28", audio_json=os.path.join(HERE, "audio_es-a1-unidad-28.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "el sofá", "sofa"), ("B", "la lámpara", "lampara"), ("C", "el refrigerador", "refri"), ("D", "la cama", "cama"),
          ("E", "la estufa", "estufa"), ("F", "la silla", "silla"), ("G", "el clóset", "closet"), ("H", "la mesa", "mesa")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-28"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("28.1 Diálogo")
S192 = [t for _, t in lines("28.2 Repite palabras")]
S193 = [t for _, t in lines("28.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 28", "¿Dónde vives?", "La casa y los muebles",
                       [("PUEDES", "describir tu casa y decir dónde están las cosas"),
                        ("LENGUA", "hay · está / están · en, sobre, debajo de, al lado de"),
                        ("PRONUNCIACIÓN", "ll · la s · la tilde")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["en la sala", "en la cocina", "en la recámara"])
    b.page(f"""{sec(1, "Calentamiento: en casa", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "28.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe las palabras en su lugar.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 28.2. <i>Refrigerador</i> se dice también <i>refri</i>.</li>
<li>B: Posibles respuestas: <span class="red">sala: el sofá, la mesa · cocina: la estufa, el refrigerador · recámara: la cama, el clóset</span>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 muebles con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>El departamento de Pedro</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>hay · está / están · lugar</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ll · s · la tilde</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>la casa y el lugar de las cosas</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>La sala y tu casa</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Las partes de la casa y los muebles, y <b>sobre / debajo de</b>. <i>Hay, está</i> (Unidad 8) y <i>al lado de</i> (Unidad 22) ya se conocen.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Sofía y Lucía preguntan a Pedro cómo es su departamento. Después, Pedro pierde sus llaves y Doña Carmen las encuentra debajo del periódico.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Tem uma mesa</i> → <b>Hay una mesa</b> (no <i>tiene</i>). <i>Geladeira</i> → <b>refrigerador</b>. <i>Fogão</i> → <b>estufa</b>. <i>Chave</i> → <b>llave</b>. <i>De el</i> → <b>del</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México: <b>departamento, recámara, clóset</b>. En España: <i>piso, dormitorio, armario</i>. En Argentina: <i>departamento, pieza, heladera</i>.</div>
<div class="box"><h4>AUDIO</h4>Pista 28.1 Tres diálogos (lento y natural) · Pista 28.2 Muebles · Pista 28.3 Frases</div>""")

    # Página 2
    gr = [("1", "El departamento es …", ["grande", "pequeño"], "pequeño"), ("2", "En la sala hay … sillas.", ["dos", "cuatro"], "dos"), ("3", "Las llaves son de …", ["Pedro", "Doña Carmen"], "Pedro")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Hay una sala, una cocina, un baño y una", "recámara", "."), ("No, no hay", "balcón", "."), ("¿Qué", "hay", " en la sala?"),
          ("La tele está", "sobre", " una mesa pequeña."), ("¿Dónde", "están", " mis llaves?"), ("Las llaves están", "debajo", " del periódico.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Cómo es tu departamento?", "10 min")}
<p>Pedro habla con Sofía, con Lucía y con Doña Carmen.</p>
{audiocard(["28.1 · SLOW", "28.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "28.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "28.1 · NATURAL")}
<div class="bank">balcón · debajo · están · hay · recámara · sobre</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Vives en casa o en departamento?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    hy = [("Hay", "un / una / dos …", "Hay <b>una</b> cama. · No hay balcón."), ("Está", "el / la / mi …", "<b>La</b> tele está en la sala."), ("Están", "los / las / mis …", "<b>Mis</b> llaves están aquí.")]
    th = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{e}</td></tr>" for a, x, e in hy)
    pr = [("en", "en la sala"), ("sobre", "sobre la mesa"), ("debajo de", "debajo de la cama · debajo del sofá"), ("al lado de", "al lado de la silla · al lado del clóset")]
    tp = "".join(f"<tr><td style='width:40mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in pr)
    chk = [("… un sofá.", ["Hay", "Está"], "Hay"), ("La cama … aquí.", ["hay", "está"], "está"), ("Los libros …", ["está", "están"], "están"), ("debajo … sofá", ["del", "de el"], "del")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: hay, está, están", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{th}</table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>hay</b> = existe (<i>un, una, dos</i>). <b>está / están</b> = dónde está una cosa que conocemos (<i>el, la, mis</i>). <b>de + el = del</b>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Qué hay en tu recámara? {R("Hay una cama y un clóset.")}</div><div class="wline">¿Dónde está tu celular? {R("Está sobre la mesa.")}</div>""",
    32, """<ol><li>3A: Mostrar con objetos reales: un bolígrafo <i>sobre, debajo de, al lado de</i> un libro.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>En mi sala tiene un sofá.</td><td><b>En mi sala hay un sofá.</b></td></tr>
<tr><td>Hay la cama.</td><td><b>Hay una cama.</b></td></tr>
<tr><td>Las llaves está aquí.</td><td><b>Las llaves están aquí.</b></td></tr>
<tr><td>Debajo de el sofá.</td><td><b>Debajo del sofá.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["28.2", "28.3"])}
{sub("A", "Escucha y repite.", "2 min", "28.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "28.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>ll</b> = «y»: <i>si<b>ll</b>a, <b>ll</b>aves</i> &nbsp;·&nbsp; <b>s</b> siempre como en «sopa»: <i>ca<b>s</b>a, me<b>s</b>a</i> &nbsp;·&nbsp; la <b>tilde</b> marca la sílaba fuerte: <i>so<b>fá</b>, <b>lám</b>para, bal<b>cón</b></i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li>
<li>4A/4B: Repetir dos veces. <i>Casa</i> y <i>mesa</i> sin la «z» del portugués.</li></ol>""")

    # Página 5
    gs = [("En la recámara", "una cama.", "hay"), ("El refrigerador", "en la cocina.", "está"), ("Las sillas", "en la sala.", "están"),
          ("No", "balcón.", "hay"), ("¿Dónde", "el baño?", "está"), ("¿Dónde", "mis libros?", "están")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:20mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    sp = [("Duermes en la …", "cama"), ("La comida fría está en el …", "refrigerador"), ("La ropa está en el …", "clóset"), ("Cocinas en la …", "estufa")]
    fl = [f'<li value="{i+1}">{a} {A(x, "min-width:45mm")}</li>' for i, (a, x) in enumerate(sp)]
    od = [("hay / ¿ / en / qué / cocina / la / ?", "¿Qué hay en la cocina?"), ("está / sofá / gato / el / debajo / del", "El gato está debajo del sofá."), ("no / mi / balcón / casa / hay / en", "En mi casa no hay balcón.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: hay, está o están.", "3 min")}
{twocol(gl5, 4)}
{sub("B", "Completa con un mueble.", "3 min")}
<ol>{"".join(fl)}</ol>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: decir en voz alta la frase completa.</li>
<li>B: Después, el alumno inventa una definición y el profesor adivina.</li></ol>""")

    # Página 6
    room = """<svg viewBox="0 0 520 190" width="100%" height="52mm" xmlns="http://www.w3.org/2000/svg">
<rect x="4" y="4" width="512" height="182" rx="6" fill="#f4f1ea" stroke="#cbbca0"/><line x1="4" y1="160" x2="516" y2="160" stroke="#cbbca0" stroke-width="2"/>
<rect x="30" y="102" width="150" height="34" rx="8" fill="#77acb5"/><rect x="22" y="122" width="166" height="28" rx="8" fill="#176074"/><rect x="32" y="150" width="7" height="10" fill="#555"/><rect x="171" y="150" width="7" height="10" fill="#555"/>
<line x1="210" y1="70" x2="210" y2="160" stroke="#555" stroke-width="3"/><polygon points="196,48 224,48 234,74 186,74" fill="#cbbca0"/>
<rect x="250" y="112" width="130" height="8" fill="#8c6a48"/><rect x="258" y="120" width="6" height="40" fill="#8c6a48"/><rect x="366" y="120" width="6" height="40" fill="#8c6a48"/>
<rect x="286" y="102" width="44" height="10" fill="#0f4a5a"/>
<circle cx="316" cy="148" r="10" fill="#7d858a"/><circle cx="330" cy="140" r="7" fill="#7d858a"/><polygon points="325,135 327,127 331,134" fill="#7d858a"/><polygon points="332,134 337,128 337,137" fill="#7d858a"/>
<rect x="420" y="40" width="74" height="120" fill="#b59a76"/><line x1="457" y1="40" x2="457" y2="160" stroke="#8c6a48" stroke-width="2"/><circle cx="450" cy="100" r="3" fill="#555"/><circle cx="464" cy="100" r="3" fill="#555"/>
<rect x="88" y="28" width="60" height="40" fill="#fff" stroke="#8c6a48" stroke-width="4"/></svg>"""
    tsv = "".join(f'<div class="wline">{x} {R(y)}</div>' for x, y in [("El sofá está", "al lado de la lámpara."), ("El libro está", "sobre la mesa."), ("El gato está", "debajo de la mesa.")])
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Describe la imagen: ¿qué hay en la sala? ¿Dónde está cada cosa?", "4 min")}
{room}
{tsv}
{sub("B", "Pregunta al profesor cómo es su casa. Después, cambien.", "6 min")}
<div class="msg"><b>A:</b> ¿Vives en casa o en departamento?<br><b>B:</b> En departamento.<br><b>A:</b> ¿Qué hay en tu sala?<br><b>B:</b> Hay un sofá y una mesa. ¿Y en tu sala?</div>
{sub("C", "¿Cuál es tu lugar favorito de la casa? ¿Por qué?", "2 min")}
<div class="wline">Mi lugar favorito es {R("la cocina, porque me gusta cocinar.")}</div>""",
    24, """<ol><li>A: hay un sofá, una lámpara, una mesa, un libro, un gato, un clóset y una ventana. Enseñar <i>gato</i> y <i>ventana</i>.</li>
<li>B: El alumno puede mostrar su casa por la cámara si quiere.</li></ol>""")

    # Página 7
    pc = [("Unidad 25", "Puedo describir mi carácter."), ("Unidad 26", "Puedo decir mis planes con ir a."),
          ("Unidad 28", "Puedo describir mi casa."), ("Unidad 28", "Puedo decir dónde están las cosas.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; En mi casa {A("hay", "min-width:14mm")} dos baños. · La cama {A("está", "min-width:16mm")} en la recámara. · Las llaves {A("están", "min-width:18mm")} en la mesa.</p>
<p style="margin-top:2mm"><b>2. Describe tu casa: las partes, los muebles y tu lugar favorito.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: Unidad 29, <b>En el hotel</b>.</p>""")

    b.extra("Transcripciones", f"""
{sub("28.1", "¿Cómo es tu departamento? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("28.2", "Los muebles")}
<p>{" · ".join(x.rstrip(".") for x in S192)}</p>
{sub("28.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 28 - Donde vives")
