# Speak! Esencial A1 - Unidad 17 "¿Con qué frecuencia?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 6): hábitos y frecuencia; presentes irregulares frecuentes (e>ie, o>ue, ir, hacer, salir); siempre, a veces, nunca; primero, después, luego.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 17", audio_json=os.path.join(HERE, "audio_es-a1-unidad-17.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "ir al gimnasio", "gimnasio"), ("B", "andar en bicicleta", "bicicleta"), ("C", "ver la tele", "tele"), ("D", "ir de compras", "compras"),
          ("E", "hacer yoga", "yoga"), ("F", "salir con amigos", "amigos"), ("G", "escuchar música", "musica"), ("H", "limpiar la casa", "limpiar")]
BANK = sorted(w for _, w, _ in PHOTOS)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Lucía", "Pedro, ¿con qué frecuencia vas al gimnasio?"), ("Pedro", "Voy dos veces por semana. ¿Y tú?"),
          ("Lucía", "Yo nunca voy. Prefiero hacer yoga."),
          ("Narradora", "Diálogo dos."), ("Javier", "¿Qué haces los viernes, Pedro?"),
          ("Pedro", "Primero vuelvo a casa, después me ducho y luego salgo con amigos."), ("Javier", "¿Siempre?"),
          ("Pedro", "Casi siempre. A veces estoy cansado y duermo."),
          ("Narradora", "Diálogo tres."), ("Paco", "Pedro, el sábado hay música aquí. ¿Puede venir?"), ("Pedro", "El sábado no puedo. Juego fútbol."),
          ("Paco", "¿Y el domingo?"), ("Pedro", "El domingo sí. ¿Usted nunca descansa?"), ("Paco", "A veces. Los lunes hago la comida para mi familia.")]
S172 = [w for _, w, _ in PHOTOS] + ["siempre, casi siempre, a veces, casi nunca, nunca", "primero, después, luego"]
S173 = ["¿Con qué frecuencia vas al gimnasio?", "Voy dos veces por semana.", "Nunca voy.", "Salgo con amigos.", "El sábado no puedo.", "Primero me ducho, después salgo."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 17", "¿Con qué frecuencia?", "Los hábitos",
                       [("PUEDES", "decir con qué frecuencia haces las cosas"),
                        ("LENGUA", "voy · hago · salgo · puedo · siempre / nunca · primero, después"),
                        ("PRONUNCIACIÓN", "ue / ie · la h muda · la v")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["siempre", "a veces", "nunca"])
    b.page(f"""{sec(1, "Calentamiento: los hábitos", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "17.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe una actividad en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 17.2 (al final, las palabras de frecuencia). Preguntar: <i>¿Te gusta hacer yoga?</i></li>
<li>B: Respuestas libres. Ejemplo: <i>siempre: escuchar música · nunca: hacer yoga</i>.</li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿A qué hora te levantas?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 hábitos con fotos · siempre, a veces, nunca</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>La semana de Pedro: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>verbos irregulares · frecuencia · el orden</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ue / ie · h · v</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>verbos y frecuencia</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Una encuesta de hábitos</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Tres cosas: algunos verbos irregulares muy usados (<i>voy, hago, salgo, puedo</i>), la frecuencia (<i>siempre … nunca</i>) y el orden (<i>primero, después, luego</i>). La rutina de la Unidad 16 vuelve.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro va al gimnasio dos veces por semana; Lucía prefiere el yoga. Los viernes, Pedro sale con amigos. Paco lo invita a una tarde de música el sábado, pero Pedro juega fútbol, así que quedan para el domingo.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Yo salo</i> ✗ → <b>salgo</b>. <i>Yo poso</i> ✗ → <b>puedo</b>. <i>Nunca no voy</i> ✗ → <b>Nunca voy</b> (o <b>No voy nunca</b>). <i>Voy en el gimnasio</i> ✗ → <b>Voy al gimnasio</b>. <i>vezes</i> ✗ → <b>veces</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se dice <b>ver la tele</b>; para «bicicleta» también <b>bici</b>. <b>Lo de siempre</b> es lo que se pide habitualmente en un café. «Fin de semana» incluye muchas veces una comida larga en familia.</div>
<div class="box"><h4>AUDIO</h4>Pista 17.1 Tres diálogos (lento y natural) · Pista 17.2 Hábitos y frecuencia · Pista 17.3 Frases</div>""")

    # Página 2
    gr = [("1", "Pedro va al gimnasio …", ["dos veces por semana", "todos los días"], "dos veces por semana"), ("2", "Los viernes Pedro … con amigos.", ["sale", "no sale"], "sale"), ("3", "El sábado Pedro …", ["va al café", "juega fútbol"], "juega fútbol")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("", "Voy", " dos veces por semana."), ("Yo", "nunca", " voy."), ("", "Primero", " vuelvo a casa."),
          ("Luego", "salgo", " con amigos."), ("El sábado no", "puedo", "."), ("Los lunes", "hago", " la comida.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Con qué frecuencia?", "10 min")}
<p>Pedro habla de sus hábitos con Lucía, con Javier y con Paco.</p>
{audiocard(["17.1 · SLOW", "17.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "17.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "17.1 · NATURAL")}
<div class="bank">hago · nunca · Primero · puedo · salgo · Voy</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿Vas al gimnasio?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Lucía va al gimnasio?</i> (Nunca).</li>
<li>C: Los diálogos están en la última página. Notar <i>¿Puede venir?</i> = usted.</li></ol>""")

    # Página 3
    vb = [("ir", "voy", "vas", "va"), ("hacer", "hago", "haces", "hace"), ("salir", "salgo", "sales", "sale"), ("poder (o → ue)", "puedo", "puedes", "puede"), ("querer (e → ie)", "quiero", "quieres", "quiere")]
    tv = "".join(f"<tr><td class='small'>{a}</td><td><b>{x}</b></td><td>{y}</td><td>{z}</td></tr>" for a, x, y, z in vb)
    fq = ["siempre", "casi siempre", "a veces", "casi nunca", "nunca"]
    tf = "".join(f'<td style="width:20%;text-align:center"><b>{x}</b><br><span class="small">{p}</span></td>' for x, p in zip(fq, ["●●●●", "●●●○", "●●○○", "●○○○", "○○○○"]))
    chk = [("Yo … al gimnasio.", ["voy", "va"], "voy"), ("Yo … con amigos.", ["salo", "salgo"], "salgo"), ("Ana no … venir.", ["puede", "pode"], "puede"), ("Voy … cine.", ["al", "en el"], "al")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: los hábitos", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0"><tr><th></th><th>yo</th><th>tú</th><th>usted / él / ella</th></tr>{tv}</table>
<table class="ck" style="margin:1.5mm 0 0"><tr>{tf}</tr></table>
<div class="box"><h4>LA REGLA</h4><b>Nunca</b> voy. = <b>No</b> voy <b>nunca</b>. &nbsp;·&nbsp; <b>una vez / dos veces</b> por semana. &nbsp;·&nbsp; Para ordenar: <b>primero</b> … <b>después</b> … <b>luego</b> …</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta con una frase.", "3 min")}
<div class="wline">¿Con qué frecuencia ves la tele? {R("A veces veo la tele.")}</div><div class="wline">¿Qué haces los sábados? {R("Primero limpio la casa, después salgo.")}</div>""",
    32, """<ol><li>3A: Explicar primero con la propia semana: <i>Siempre escucho música. Nunca hago yoga.</i> Después, los verbos: la forma de <i>yo</i> es la especial.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres. <i>ver</i>: yo <b>veo</b>.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Nunca no voy al cine.</td><td><b>Nunca voy al cine.</b></td></tr>
<tr><td>Yo salo los viernes.</td><td><b>Salgo los viernes.</b></td></tr>
<tr><td>Voy en el gimnasio.</td><td><b>Voy al gimnasio.</b></td></tr>
<tr><td>Dos vezes por semana.</td><td><b>Dos veces por semana.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["17.2", "17.3"])}
{sub("A", "Escucha y repite.", "2 min", "17.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S172)}</div>
{sub("B", "Escucha y repite.", "3 min", "17.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S173)}</div>
<div class="box"><h4>SONIDOS</h4><b>ue / ie</b> en una sola sílaba: <i>p<b>ue</b>do, q<b>uie</b>ro, s<b>ie</b>mpre</i> &nbsp;·&nbsp; La <b>h</b> no suena: <i><b>h</b>ago, <b>h</b>acer</i> &nbsp;·&nbsp; <b>v</b> = <b>b</b>: <i><b>v</b>oy, <b>v</b>eces</i></div>""",
    36, """<ol><li>Errores: el más frecuente es la doble negación mal hecha. Practicar las dos formas.</li>
<li>4A/4B: Repetir dos veces.</li></ol>""")

    # Página 5
    gs = [("Yo", "(ir) al trabajo en metro.", "voy"), ("Tú", "(hacer) yoga los lunes.", "haces"), ("Yo", "(hacer) la comida.", "hago"),
          ("Lucía", "(salir) los sábados.", "sale"), ("Yo", "(poder) venir el domingo.", "puedo"), ("Usted", "(querer) un café.", "quiere")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:20mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    fm = [("●●●●", "siempre"), ("●●○○", "a veces"), ("○○○○", "nunca"), ("●●●○", "casi siempre")]
    fl = [f'<li value="{i+1}">{a} = {A(x, "min-width:30mm")}</li>' for i, (a, x) in enumerate(fm)]
    od = [("voy / nunca / cine / al", "Nunca voy al cine."), ("veces / dos / salgo / semana / por", "Salgo dos veces por semana."), ("me / después / ducho / desayuno / y", "Me ducho y después desayuno.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Escribe la palabra de frecuencia.", "3 min")}
{twocol(fl, 2)}
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: Recordar: la forma de <i>yo</i> en <i>ir, hacer, salir</i> es especial.</li>
<li>B: El alumno hace una frase con cada palabra.</li>
<li>C: Otras respuestas correctas: <i>No voy nunca al cine</i> (con <i>no</i>) · <i>Desayuno y después me ducho</i>.</li></ol>""")

    # Página 6
    sv = ["hacer deporte", "salir con amigos", "ver la tele", "cocinar", "ir de compras"]
    tsv = "".join(f"<tr><td>{x}</td><td></td><td></td></tr>" for x in sv)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta al profesor. Escribe la frecuencia.", "7 min")}
<table class="ck"><tr><th>¿Con qué frecuencia …?</th><th style="width:34mm">yo</th><th style="width:34mm">mi profesor</th></tr>{tsv}</table>
<div class="msg"><b>A:</b> ¿Con qué frecuencia haces deporte?<br><b>B:</b> Dos veces por semana. ¿Y tú?<br><b>A:</b> Yo casi nunca.</div>
{sub("B", "Tu fin de semana. Contesta al profesor.", "5 min")}
<ol style="line-height:1.8"><li>¿Qué haces el sábado? Usa <i>primero, después, luego</i>.</li><li>¿Sales por la noche?</li><li>¿Qué no haces nunca?</li></ol>""",
    28, """<ol><li>A: Al final, el alumno compara: <i>Yo cocino siempre, pero mi profesor cocina a veces.</i></li>
<li>B: Ayudar con los verbos. El profesor puede preguntar con <i>usted</i> para practicar <i>puede, quiere</i>.</li></ol>""")

    # Página 7
    pc = [("Unidad 15", "Puedo decir lo que me gusta."), ("Unidad 16", "Puedo contar mi rutina y decir la hora."),
          ("Unidad 17", "Puedo decir con qué frecuencia hago algo."), ("Unidad 17", "Puedo ordenar: primero, después, luego.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Yo {A("voy", "min-width:16mm")} (ir) al cine. · {A("Salgo", "min-width:16mm")} (salir, yo) los viernes. · Nunca {A("hago", "min-width:16mm")} (hacer, yo) yoga.</p>
<p style="margin-top:2mm"><b>2. Escribe cuatro frases sobre tu semana: siempre, a veces, nunca.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Repaso 2</b> (Unidades 10–17). Pedir al alumno que repase las autoevaluaciones.</p>""")

    b.extra("Transcripciones", f"""
{sub("17.1", "¿Con qué frecuencia? (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("17.2", "Hábitos y frecuencia")}
<p>{" · ".join(S172)}</p>
{sub("17.3", "Las frases")}
<p>{" · ".join(S173)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 17 - Con que frecuencia")
