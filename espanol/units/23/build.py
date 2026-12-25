# Speak! Esencial A1 - Unidad 23 "¿Sabes manejar?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 7): habilidades y capacidades; saber + infinitivo; poder + infinitivo.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 23", audio_json=os.path.join(HERE, "audio_es-a1-unidad-23.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "manejar", "manejar"), ("B", "tocar el piano", "piano"), ("C", "cantar", "cantar"), ("D", "pintar", "pintar"),
          ("E", "jugar tenis", "tenis"), ("F", "tocar la guitarra", "guitarra"), ("G", "nadar", "nadar"), ("H", "cocinar", "cocinar")]
key = lambda w: w
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-23"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("23.1 Diálogo")
S192 = [t for _, t in lines("23.2 Repite palabras")]
S193 = [t for _, t in lines("23.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 23", "¿Sabes manejar?", "Las habilidades",
                       [("PUEDES", "decir qué sabes hacer y qué puedes hacer"),
                        ("LENGUA", "sé · sabes · sabe + verbo · puedo · puedes · puede + verbo"),
                        ("PRONUNCIACIÓN", "gui · j · la s final")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}</td>' for x in ["muy bien", "un poco", "no sé"])
    b.page(f"""{sec(1, "Calentamiento: ¿qué sabes hacer?", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "23.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe una actividad en cada columna.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 23.2. Preguntar: <i>¿Te gusta cantar?</i></li>
<li>B: Respuestas libres. Ejemplo: <i>muy bien: cocinar · un poco: nadar · no sé: pintar</i>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 habilidades con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>¿Qué sabe hacer Pedro? Tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>saber y poder + infinitivo</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>gui · j · s</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>saber o poder</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Habilidades e invitaciones</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4><b>Saber + infinitivo</b> = algo que aprendiste (<i>sé nadar</i>). <b>Poder + infinitivo</b> = posibilidad hoy o permiso (<i>no puedo, juego fútbol</i>). <i>Puedo</i> ya salió en la Unidad 17.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Javier descubre que Pedro sabe manejar y le propone usar su carro el domingo. Pedro cocina muy bien; Lucía solo sabe hacer huevos. Sofía lo invita a su casa el viernes.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Yo sabo / sei</i> ✗ → <b>Yo sé</b>. <i>Jugar la guitarra</i> ✗ → <b>tocar la guitarra</b>. <i>Sé de cocinar</i> ✗ → <b>Sé cocinar</b>. <i>dirigir</i> → <b>manejar</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México y casi toda América Latina se dice <b>manejar</b> y <b>carro</b> o <b>coche</b>; en España, <i>conducir</i>. También se oye <i>jugar tenis</i> (en España, <i>jugar al tenis</i>).</div>
<div class="box"><h4>AUDIO</h4>Pista 23.1 Tres diálogos (lento y natural) · Pista 23.2 Habilidades · Pista 23.3 Frases</div>""")

    # Página 2
    gr = [("1", "Pedro sabe manejar, pero no tiene …", ["carro", "tiempo"], "carro"), ("2", "Lucía solo sabe hacer …", ["huevos", "tacos"], "huevos"), ("3", "Pedro sabe tocar la guitarra …", ["muy bien", "un poco"], "un poco")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿", "Sabes", " manejar?"), ("Sí,", "sé", " manejar."), ("El sábado no", "puedo", "."),
          ("Yo no sé", "cocinar", "."), ("¿Sabes", "tocar", " la guitarra?"), ("¿Puedes", "venir", " el viernes?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Qué sabes hacer?", "10 min")}
<p>Pedro habla con Javier, con Lucía y con Sofía.</p>
{audiocard(["23.1 · SLOW", "23.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "23.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "23.1 · NATURAL")}
<div class="bank">cocinar · puedo · Sabes · sé · tocar · venir</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Sabes manejar?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿Cuándo puede manejar Pedro?</i> (El domingo).</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    vb = [("yo", "sé", "puedo"), ("tú", "sabes", "puedes"), ("usted / él / ella", "sabe", "puede")]
    tv = "".join(f"<tr><td class='small'>{a}</td><td><b>{x}</b></td><td><b>{y}</b></td></tr>" for a, x, y in vb)
    lv = ["muy bien", "bien", "un poco", "no sé"]
    tl = "".join(f'<td style="width:25%;text-align:center"><b>{x}</b><br><span class="small">{p}</span></td>' for x, p in zip(lv, ["●●●", "●●○", "●○○", "○○○"]))
    chk = [("Yo … nadar.", ["sé", "sabo"], "sé"), ("Hoy no … salir: tengo que trabajar.", ["sé", "puedo"], "puedo"), ("¿… tocar el piano?", ["Sabes", "Puede tú"], "Sabes"), ("Sé … la guitarra.", ["jugar", "tocar"], "tocar")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: saber y poder", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0"><tr><th></th><th>saber</th><th>poder</th></tr>{tv}</table>
<table class="ck" style="margin:1.5mm 0 0"><tr>{tl}</tr></table>
<div class="box"><h4>LA REGLA</h4><b>saber</b> + verbo = aprendiste: <i>Sé manejar.</i> &nbsp;·&nbsp; <b>poder</b> + verbo = es posible hoy: <i>No puedo manejar: no tengo carro.</i></div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Qué sabes hacer muy bien? {R("Sé cocinar muy bien.")}</div><div class="wline">¿Qué no puedes hacer hoy? {R("Hoy no puedo salir.")}</div>""",
    32, """<ol><li>3A: Explicar primero con la propia vida: <i>Sé cocinar. No sé pintar. Hoy no puedo nadar: no hay piscina.</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Yo sabo nadar.</td><td><b>Yo sé nadar.</b></td></tr>
<tr><td>Sé de cocinar.</td><td><b>Sé cocinar.</b></td></tr>
<tr><td>Juego la guitarra.</td><td><b>Toco la guitarra.</b></td></tr>
<tr><td>Puedo a venir.</td><td><b>Puedo venir.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["23.2", "23.3"])}
{sub("A", "Escucha y repite.", "2 min", "23.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "23.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>gui</b>: la u no suena: <i><b>gui</b>tarra</i> &nbsp;·&nbsp; <b>j</b> fuerte: <i><b>j</b>ugar, mane<b>j</b>ar</i> &nbsp;·&nbsp; La <b>s</b> final siempre suena: <i>sabe<b>s</b>, puede<b>s</b></i></div>""",
    36, """<ol><li>Errores: <i>sé</i> lleva tilde. Sin tilde, <i>se</i> es otra palabra.</li>
<li>4A/4B: Repetir dos veces.</li></ol>""")

    # Página 5
    gs = [("Yo", "(saber) nadar.", "sé"), ("Tú", "(saber) manejar.", "sabes"), ("Lucía no", "(saber) cocinar.", "sabe"),
          ("Yo no", "(poder) salir hoy.", "puedo"), ("¿Tú", "(poder) venir?", "puedes"), ("¿Usted", "(poder) repetir?", "puede")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:18mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    sp = [("Tengo una guitarra, pero no … tocar.", "sé"), ("No … ir al cine: trabajo.", "puedo"), ("¿… hablar francés?", "Sabes"), ("¿… abrir la ventana, por favor?", "Puedes")]
    fl = [f'<li value="{i+1}">{a} → {A(x, "min-width:26mm")}</li>' for i, (a, x) in enumerate(sp)]
    od = [("sabes / ¿ / cocinar / ?", "¿Sabes cocinar?"), ("un / tocar / sé / poco / piano / el", "Sé tocar el piano un poco."), ("no / sábado / puedo / el", "El sábado no puedo.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "¿Saber o poder? Completa.", "3 min")}
<ol>{"".join(fl)}</ol>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>B: Preguntar <i>¿Por qué?</i>: ¿es algo que aprendiste o algo posible ahora?</li>
<li>C: Otras respuestas correctas: <i>Sé tocar un poco el piano</i> · <i>No puedo el sábado</i>.</li></ol>""")

    # Página 6
    sv = ["manejar", "nadar", "cocinar", "cantar", "hablar francés"]
    tsv = "".join(f"<tr><td>¿Sabes {x}?</td><td></td><td></td></tr>" for x in sv)
    ag = [("jueves", "nadar"), ("viernes", "cocinar"), ("sábado", "jugar tenis")]
    tag = "".join(f"<tr><td>el {d}</td><td>{a}</td><td></td></tr>" for d, a in ag)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Pregunta al profesor. Contesta también.", "6 min")}
<table class="ck"><tr><th></th><th style="width:44mm">yo</th><th style="width:44mm">mi profesor</th></tr>{tsv}</table>
<div class="msg"><b>A:</b> ¿Sabes nadar?<br><b>B:</b> Sí, sé nadar bien. ¿Y tú?<br><b>A:</b> Un poco.</div>
{sub("B", "Invita al profesor. ¿Puede o no puede?", "6 min")}
<table class="ck"><tr><th style="width:30mm">día</th><th>actividad</th><th style="width:60mm">¿puede?</th></tr>{tag}</table>
<p class="small">¿Puedes nadar el jueves? — Sí, puedo. / No, no puedo: …</p>""",
    28, """<ol><li>A: Usar los cuatro niveles: <i>muy bien, bien, un poco, no sé</i>.</li>
<li>B: El profesor solo puede un día. El alumno tiene que encontrarlo. Después, cambiar de papel.</li></ol>""")

    # Página 7
    pc = [("Unidad 21", "Puedo decir qué hay en mi colonia."), ("Unidad 22", "Puedo preguntar cómo llegar."),
          ("Unidad 23", "Puedo decir qué sé hacer."), ("Unidad 23", "Puedo decir qué puedo o no puedo hacer.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Yo {A("sé", "min-width:16mm")} cocinar. · Hoy no {A("puedo", "min-width:16mm")} salir. · ¿Tú {A("sabes", "min-width:16mm")} manejar?</p>
<p style="margin-top:2mm"><b>2. Escribe cinco frases: qué sabes hacer, qué no sabes y qué no puedes hacer esta semana.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: <b>Unidad 24, ¿Alguna vez…?</b> Las experiencias.</p>""")

    b.extra("Transcripciones", f"""
{sub("23.1", "¿Qué sabes hacer? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("23.2", "Las habilidades")}
<p>{" · ".join(S192)}</p>
{sub("23.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 23 - Sabes manejar")
