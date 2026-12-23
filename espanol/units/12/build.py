# Speak! Esencial A1 - Unidad 12 "¿Cuál prefieres?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 4): elegir cosas y ropa; este / ese; ¿qué? / ¿cuál?; preferir; tener que + infinitivo.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 12", audio_json=os.path.join(HERE, "audio_es-a1-unidad-12.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank, article ignored (rule 2026-11-23)
PHOTOS = [("A", "el reloj", "reloj"), ("B", "la gorra", "gorra"), ("C", "el paraguas", "paraguas"), ("D", "la bufanda", "bufanda"),
          ("E", "el suéter", "sueter"), ("F", "la mochila", "mochila"), ("G", "la cartera", "cartera"), ("H", "los lentes de sol", "lentes")]
BANK = sorted((w for _, w, _ in PHOTOS), key=lambda w: w.split()[1])
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Vendedora", "Buenas tardes. ¿Qué busca?"), ("Pedro", "Busco una mochila."),
          ("Vendedora", "¿Cuál prefiere? ¿Esta negra o esa verde?"), ("Pedro", "Prefiero esa verde. ¿Cuánto cuesta?"),
          ("Vendedora", "Cuesta cuatrocientos pesos."), ("Pedro", "Muy bien. Esa verde, por favor."),
          ("Narradora", "Diálogo dos."), ("Lucía", "Pedro, el sábado es la fiesta de mi hermano Javier."),
          ("Pedro", "¡Qué bien! Tengo que comprar un regalo. ¿Qué prefiere Javier? ¿Un reloj o una gorra?"),
          ("Lucía", "Prefiere las gorras."), ("Pedro", "Mira. ¿Cuál prefieres? ¿Esta o esa?"), ("Lucía", "Prefiero esa, la azul."),
          ("Narradora", "Diálogo tres."), ("Sofía", "Pedro, ¿qué camisa prefieres para la fiesta?"), ("Pedro", "Prefiero esta, la blanca."),
          ("Sofía", "Muy bien. La fiesta es en el jardín. Tienes que llevar un jersey."), ("Pedro", "¿Un jersey?"),
          ("Sofía", "Un suéter. ¡En España decimos jersey!"), ("Pedro", "¿Y tengo que llevar paraguas?"), ("Sofía", "No, no llueve.")]
S122 = [w for _, w, _ in PHOTOS] + ["este, esta, ese, esa"]
S123 = ["¿Cuál prefieres?", "Prefiero esta.", "¿Qué color prefiere?", "Prefiero esa mochila.", "Tengo que comprar un regalo.", "Tienes que llevar un suéter."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 12", "¿Cuál prefieres?", "Elegir cosas y ropa",
                       [("PUEDES", "elegir cosas y decir lo que tienes que hacer"),
                        ("LENGUA", "este / ese · ¿qué? / ¿cuál? · prefiero · tengo que"),
                        ("PRONUNCIACIÓN", "ie · que / qui · la s de ese")])
    pairs = [("la gorra", "el reloj"), ("la mochila", "la cartera"), ("la bufanda", "el suéter"), ("el paraguas", "los lentes de sol")]
    tr = "".join(f'<td style="width:25%;text-align:center"><b>{x}</b><br>o<br><b>{y}</b></td>' for x, y in pairs)
    b.page(f"""{sec(1, "Calentamiento: mis cosas", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "12.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Qué prefieres para un regalo? Elige.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 12.2 (al final: <i>este, esta, ese, esa</i>). Mostrar objetos reales: <i>¿Tienes reloj? ¿Tienes mochila?</i></li>
<li>B: El alumno marca una cosa de cada par. Respuesta libre: <i>Prefiero el reloj.</i> Dar la frase; la gramática viene después.</li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿De qué color es tu ropa hoy?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 cosas y accesorios con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Una mochila, un regalo y una camisa: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td><i>este / ese</i> · <i>¿qué? / ¿cuál?</i> · <i>preferir</i> · <i>tener que</i></td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ie · que / qui · la s de ese</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>elegir la palabra y completar</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿Cuál prefieres? · ¿Qué tienes que hacer?</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Tres cosas: señalar (<i>este / ese</i>), elegir (<i>¿Cuál prefieres? Prefiero …</i>) y la obligación (<i>tengo que + verbo</i>). Vuelven los precios y los colores de la Unidad 11.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro compra una mochila verde. Lucía lo invita a la fiesta de su hermano Javier, y Pedro elige un regalo: una gorra azul. Sofía, la vecina española, lo ayuda con la ropa: la camisa blanca y un suéter (en España, <i>jersey</i>).</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4>El portugués oral mezcla «este» y «esse»; en español la diferencia es clara: <b>este</b> (aquí, conmigo) y <b>ese</b> (ahí, contigo). <i>Prefiro</i> ✗ → <b>prefiero</b>. <i>Tengo de comprar</i> ✗ → <b>tengo que comprar</b>. <i>¿Cuál color?</i> → <b>¿Qué color?</b> (<i>cuál</i> no va antes del nombre en este nivel).</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se dice <b>lentes</b> (en España, <i>gafas</i>), <b>suéter</b> (en España, <i>jersey</i>; en Argentina, <i>pulóver</i>) y <b>gorra</b>. A una fiesta en casa se suele llevar algo: una bebida, un postre o un regalo pequeño.</div>
<div class="box"><h4>AUDIO</h4>Pista 12.1 Tres diálogos (lento y natural) · Pista 12.2 Las cosas · Pista 12.3 Frases</div>""")

    # Página 2
    gr = [("1", "Pedro compra la mochila …", ["negra", "verde"], "verde"), ("2", "Javier prefiere …", ["las gorras", "los relojes"], "las gorras"), ("3", "Para la fiesta, Pedro prefiere la camisa …", ["roja", "blanca"], "blanca")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿Cuál", "prefiere", "?"), ("Prefiero", "esa", " verde."), ("", "Tengo", " que comprar un regalo."),
          ("¿Cuál prefieres? ¿", "Esta", " o esa?"), ("¿", "Qué", " camisa prefieres?"), ("Tienes que", "llevar", " un jersey.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Cuál prefieres?", "10 min")}
<p>El sábado hay una fiesta. Pedro va de compras y habla con Lucía y con Sofía.</p>
{audiocard(["12.1 · SLOW", "12.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "12.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "12.1 · NATURAL")}
<div class="bank">esa · Esta · llevar · prefiere · Qué · Tengo</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿Qué compra Pedro? ¿Para quién es el regalo?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Cuánto cuesta la mochila?</i> ($400). <i>¿Qué tiene que llevar Pedro?</i> (un suéter).</li>
<li>C: Los diálogos están en la última página. El alumno es Pedro; después cambian.</li></ol>""")

    # Página 3
    de = [("aquí", "este reloj", "esta gorra", "estos lentes", "estas gorras"), ("ahí", "ese reloj", "esa gorra", "esos lentes", "esas gorras")]
    td = "".join(f"<tr><td class='small'>{a}</td><td><b>{x}</b></td><td><b>{y}</b></td><td>{z}</td><td>{w}</td></tr>" for a, x, y, z, w in de)
    vb = [("yo", "prefiero", "tengo que"), ("tú", "prefieres", "tienes que"), ("usted / él / ella", "prefiere", "tiene que")]
    tv = "".join(f"<tr><td class='small'>{a}</td><td>{x}</td><td>{y} + llevar</td></tr>" for a, x, y in vb)
    chk = [("… mochila (aquí)", ["este", "esta"], "esta"), ("… reloj (ahí)", ["ese", "esa"], "ese"), ("¿… color prefieres?", ["Qué", "Cuál"], "Qué"), ("Tengo … comprar.", ["de", "que"], "que")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: este / ese · ¿qué? / ¿cuál? · tener que", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0"><tr><th></th><th>masc.</th><th>fem.</th><th>masc. plural</th><th>fem. plural</th></tr>{td}</table>
<div class="two"><div><table style="margin:1.5mm 0 0"><tr><th></th><th>preferir</th><th>tener que</th></tr>{tv}</table></div>
<div><table style="margin:1.5mm 0 0"><tr><th>¿Qué + cosa?</th><th>¿Cuál + verbo?</th></tr><tr><td><i>¿<b>Qué</b> camisa prefieres?</i></td><td><i>¿<b>Cuál</b> prefieres?</i></td></tr></table></div></div>
<div class="box"><h4>LA REGLA</h4><b>este</b> = cerca de mí (aquí). <b>ese</b> = cerca de ti (ahí). &nbsp;·&nbsp; Sin el nombre: <i>Prefiero <b>esta</b>.</i> &nbsp;·&nbsp; <i>preferir</i>: la <b>e</b> cambia a <b>ie</b>: <i>pref<b>ie</b>ro</i>. &nbsp;·&nbsp; Obligación: <b>tener que</b> + verbo: <i>Tengo que comprar un regalo.</i></div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta con una frase.", "3 min")}
<div class="wline">¿Qué color prefieres? {R("Prefiero el azul.")}</div><div class="wline">¿Qué tienes que hacer hoy? {R("Tengo que trabajar.")}</div>""",
    32, """<ol><li>3A: Explicar primero con dos objetos: uno en la mano (<i>este</i>) y uno en la pantalla del alumno (<i>ese</i>). Después, <i>¿Cuál prefieres?</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres. <i>el azul</i> = el color azul.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Este mochila es bonita.</td><td><b>Esta mochila es bonita.</b></td></tr>
<tr><td>Prefiro la gorra.</td><td><b>Prefiero la gorra.</b></td></tr>
<tr><td>Tengo de comprar un regalo.</td><td><b>Tengo que comprar un regalo.</b></td></tr>
<tr><td>¿Cuál color prefieres?</td><td><b>¿Qué color prefieres?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["12.2", "12.3"])}
{sub("A", "Escucha y repite.", "2 min", "12.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S122)}</div>
{sub("B", "Escucha y repite.", "3 min", "12.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S123)}</div>
<div class="box"><h4>SONIDOS</h4><b>ie</b> en una sola sílaba: <i>pref<b>ie</b>ro, t<b>ie</b>nes</i> &nbsp;·&nbsp; <b>qu</b> = [k], sin «u»: <i><b>qu</b>é, <b>qu</b>e</i> &nbsp;·&nbsp; La <b>s</b> entre vocales nunca es «z»: <i>e<b>s</b>e, e<b>s</b>a</i> &nbsp;·&nbsp; La <b>e</b> final no es «i»: <i>est<b>e</b></i></div>""",
    36, """<ol><li>Errores: en <i>esta / esa</i>, pedir siempre el nombre primero: <i>mochila → femenino → esta</i>.</li>
<li>4A/4B: Repetir dos veces. Comparar <i>ese</i> con el portugués «esse»: el sonido es casi el mismo, pero la primera <b>e</b> es más cerrada.</li></ol>""")

    # Página 5
    gs = [("(aquí)", "gorra es muy bonita.", "Esta"), ("(ahí)", "reloj es muy caro.", "Ese"), ("(aquí)", "lentes son negros.", "Estos"),
          ("(ahí)", "bufanda es roja.", "Esa"), ("(aquí)", "suéter es azul.", "Este"), ("(ahí)", "carteras son nuevas.", "Esas")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:18mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    qc = [("¿", " mochila prefieres?", "Qué"), ("Hay dos gorras. ¿", " prefieres?", "Cuál"), ("¿", " color prefiere usted?", "Qué"), ("Este reloj o ese: ¿", " es tu favorito?", "cuál")]
    ql = [f'<li value="{i+1}">{a} {A(x, "min-width:14mm")}{c}</li>' for i, (a, c, x) in enumerate(qc)]
    tq = [("Yo", "(preferir) el suéter gris.", "prefiero"), ("Usted", "(tener que) pagar en la caja.", "tiene que"), ("Tú", "(preferir) los lentes negros.", "prefieres"), ("Yo", "(tener que) trabajar mañana.", "tengo que")]
    vl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")} {c}</li>' for i, (a, c, x) in enumerate(tq)]
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: este, esta, estos · ese, esa, esas.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Completa: qué o cuál.", "2 min")}
{twocol(ql, 2)}
{sub("C", "Completa con el verbo.", "3 min")}
{twocol(vl, 2)}""",
    24, """<ol><li>A: Primero decidir <i>aquí / ahí</i>, después masculino o femenino.</li>
<li>B: Antes de un nombre: <i>qué</i>. Antes de un verbo: <i>cuál</i>.</li>
<li>C: <i>Usted</i> usa la forma de <i>él / ella</i>.</li></ol>""")

    # Página 6
    ct = [("la mochila", "negra · $450", "verde · $400"), ("la gorra", "roja · $150", "azul · $180"), ("el reloj", "blanco · $900", "negro · $750"), ("el suéter", "gris · $500", "amarillo · $600")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{n}</b><span class="small">aquí:</span><br>{x}<br><span class="small">ahí:</span><br>{y}</div>' for n, x, y in ct)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Estás en una tienda con el profesor. Elige.", "7 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
<div class="msg"><b>A:</b> ¿Cuál prefiere? ¿Esta mochila negra o esa verde?<br><b>B:</b> Prefiero esa verde. ¿Cuánto cuesta?<br><b>A:</b> Cuesta cuatrocientos pesos.<br><b>B:</b> Muy bien. Esa, por favor.</div>
{sub("B", "Contesta al profesor.", "5 min")}
<ol style="line-height:1.8"><li>¿Qué color prefieres para tu ropa?</li><li>¿Qué prefieres: el café o el té?</li><li>¿Qué tienes que hacer mañana?</li><li>¿Qué tienes que llevar en tu mochila?</li></ol>""",
    28, """<ol><li>A: Primero el profesor vende y el alumno elige los cuatro objetos. Después, cambiar: el alumno es el vendedor.</li>
<li>B: Respuestas cortas: <i>Prefiero el café. Tengo que trabajar. Tengo que llevar mi computadora.</i></li></ol>""")

    # Página 7
    pc = [("Unidad 10", "Puedo decir qué tiempo hace."), ("Unidad 11", "Puedo preguntar el precio y decir los colores."),
          ("Unidad 12", "Puedo elegir: este, ese, ¿cuál prefieres?"), ("Unidad 12", "Puedo decir qué tengo que hacer.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; {A("Esta", "min-width:16mm")} (aquí) mochila es nueva. · ¿{A("Cuál", "min-width:16mm")} prefieres? · Tengo {A("que", "min-width:16mm")} estudiar.</p>
<p style="margin-top:2mm"><b>2. Escribe dos cosas que tienes que hacer esta semana.</b></p>
<div class="wline"></div><div class="wline"></div>
<p style="margin-top:2mm"><b>3. Escribe dos frases: ¿qué prefieres?</b></p>
<div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿Qué tienes que hacer hoy?</i> El alumno lee las frases de los ejercicios 2 y 3. En la Unidad 13: <i>Mi familia</i>.</p>""")

    b.extra("Transcripciones", f"""
{sub("12.1", "¿Cuál prefieres? (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("12.2", "Las cosas")}
<p>{" · ".join(S122)}</p>
{sub("12.3", "Las frases")}
<p>{" · ".join(S123)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 12 - Cual prefieres")
