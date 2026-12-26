# Speak! Esencial A1 - Unidad 31 "Me duele la cabeza" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (bloque 4 del A1): el cuerpo y la farmacia; me duele / me duelen; tengo fiebre
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 31", audio_json=os.path.join(HERE, "audio_es-a1-unidad-31.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "la rodilla", "rodilla"), ("B", "la mano", "mano"), ("C", "el ojo", "ojo"), ("D", "la boca", "boca"),
          ("E", "la espalda", "espalda"), ("F", "el pie", "pie"), ("G", "la cabeza", "cabeza"), ("H", "la nariz", "nariz")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-31"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("31.1 Diálogo")
S192 = [t for _, t in lines("31.2 Repite palabras")]
S193 = [t for _, t in lines("31.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 31", "Me duele la cabeza", "El cuerpo y la farmacia",
                       [("PUEDES", "decir qué te duele y pedir algo en la farmacia"),
                        ("LENGUA", "me duele · me duelen · tengo fiebre"),
                        ("PRONUNCIACIÓN", "ue · ll · g")])
    tr = "".join(f'<td style="width:50%;text-align:center"><b>{x}</b><br>{A("", "min-width:60mm")}<br>{A("", "min-width:60mm")}</td>' for x in ["En la cara", "En el resto del cuerpo"])
    b.page(f"""{sec(1, "Calentamiento: el cuerpo", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "31.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe las palabras en su lugar.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 31.2. Señalar cada parte del cuerpo al repetir.</li>
<li>B: Posibles respuestas: <span class="red">en la cara: el ojo, la nariz, la boca · en el resto del cuerpo: la cabeza, la espalda, la mano, la rodilla, el pie</span>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 partes del cuerpo con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Pedro no está bien</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>me duele · me duelen · tengo</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>ue · ll · g</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>dolores y síntomas</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>En la farmacia</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4><b>Me duele / me duelen</b> (funciona como <i>gustar</i>) y <b>tengo fiebre, tos, gripa</b>. Los consejos (<i>tome, descanse</i>) solo se reconocen.</div>
<div class="box sand"><h4>LA HISTORIA</h4>A Pedro le duele la cabeza en la oficina. Va a la farmacia y, en casa, Doña Carmen le prepara un té.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Estou com dor de cabeça</i> → <b>Me duele la cabeza</b>. <i>Estou com febre</i> → <b>Tengo fiebre</b>. <i>O nariz</i> → <b>la nariz</b>. <i>Minha cabeça</i> → <b>la cabeza</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México se dice <b>gripa</b> (en otros países, <i>gripe</i>). Muchas farmacias tienen un consultorio con médico al lado.</div>
<div class="box"><h4>AUDIO</h4>Pista 31.1 Tres diálogos (lento y natural) · Pista 31.2 El cuerpo · Pista 31.3 Frases</div>""")

    # Página 2
    gr = [("1", "A Pedro le duele la cabeza y …", ["la garganta", "la espalda"], "la garganta"), ("2", "Toma una pastilla cada … horas.", ["seis", "ocho"], "ocho"), ("3", "Doña Carmen prepara …", ["un café", "un té"], "un té")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Me", "duele", " la cabeza."), ("¿", "Tienes", " fiebre?"), ("¿Qué le", "duele", "?"),
          ("Me duele la garganta y tengo", "tos", "."), ("Me", "duelen", " los pies."), ("Usted necesita", "descansar", ".")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Qué te pasa?", "10 min")}
<p>Pedro habla con Lucía, con una farmacéutica y con Doña Carmen.</p>
{audiocard(["31.1 · SLOW", "31.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "31.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "31.1 · NATURAL")}
<div class="bank">descansar · duele (2) · duelen · tienes · tos</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: hacer mímica de un dolor de cabeza.</li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    hy = [("(a mí)", "me", "Me duele la cabeza.", "Me duelen los pies."), ("(a ti)", "te", "¿Te duele la espalda?", "¿Te duelen los ojos?"), ("(a él, ella, usted)", "le", "Le duele la mano.", "Le duelen las rodillas.")]
    th = "<tr><th></th><th></th><th>duele + una cosa</th><th>duelen + varias</th></tr>" + "".join(f"<tr><td>{p}</td><td><b>{a}</b></td><td>{c}</td><td>{d}</td></tr>" for p, a, c, d in hy)
    pr = [("tengo", "fiebre · tos · gripa"), ("Pregunta", "¿Qué te pasa? · ¿Qué le duele? · ¿Desde cuándo?"), ("Consejos", "Tome una pastilla. · Beba agua. · Descanse.")]
    tp = "".join(f"<tr><td style='width:34mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in pr)
    chk = [("Me … la garganta.", ["duele", "duelen"], "duele"), ("Me … los ojos.", ["duele", "duelen"], "duelen"), ("… fiebre.", ["Tengo", "Estoy"], "Tengo"), ("Me duele … espalda.", ["la", "mi"], "la")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: me duele, me duelen", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{th}</table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>duele</b> + singular · <b>duelen</b> + plural, como <i>gusta / gustan</i>. Con el cuerpo se usa <b>el, la, los, las</b>, no <i>mi</i>.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta.", "3 min")}
<div class="wline">¿Qué te duele cuando trabajas mucho? {R("Me duele la espalda.")}</div><div class="wline">¿Qué haces cuando tienes gripa? {R("Descanso y bebo té.")}</div>""",
    32, """<ol><li>3A: Señalar una parte del cuerpo; el alumno dice <i>Le duele…</i></li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Me dole la cabeza.</td><td><b>Me duele la cabeza.</b></td></tr>
<tr><td>Me duele los pies.</td><td><b>Me duelen los pies.</b></td></tr>
<tr><td>Me duele mi espalda.</td><td><b>Me duele la espalda.</b></td></tr>
<tr><td>Estoy con fiebre.</td><td><b>Tengo fiebre.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["31.2", "31.3"])}
{sub("A", "Escucha y repite.", "2 min", "31.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "31.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>ue</b> en una sola sílaba: <i>d<b>ue</b>le, b<b>ue</b>no</i> &nbsp;·&nbsp; <b>ll</b> = «y»: <i>rodi<b>ll</b>a</i> &nbsp;·&nbsp; <b>ga</b> como en portugués: <i><b>ga</b>rganta</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li>
<li>4A/4B: Repetir dos veces. <i>Duele</i>, sin separar «u» y «e».</li></ol>""")

    # Página 5
    gs = [("Me", "la cabeza.", "duele"), ("Me", "las manos.", "duelen"), ("¿Te", "el estómago?", "duele"),
          ("A Lucía le", "los ojos.", "duelen"), ("A Pedro le", "la garganta.", "duele"), ("¿Le", "las rodillas?", "duelen")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:20mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    qa = [("¿Qué le duele?", "c"), ("¿Tiene fiebre?", "a"), ("¿Desde cuándo?", "d"), ("¿Cuánto cuestan las pastillas?", "b")]
    ans = ["a. No, pero tengo tos.", "b. Ochenta pesos.", "c. Me duele la espalda.", "d. Desde ayer."]
    fl = "".join(f'<tr><td style="width:75mm">{i+1}. {q} {A(x, "min-width:10mm")}</td><td>{ans[i]}</td></tr>' for i, (q, x) in enumerate(qa))
    od = [("duele / me / la / garganta", "Me duele la garganta."), ("pies / los / me / duelen", "Me duelen los pies."), ("tengo / y / tos / fiebre", "Tengo fiebre y tos.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: duele o duelen.", "3 min")}
{twocol(gl5, 4)}
{sub("B", "Une la pregunta con la respuesta.", "3 min")}
<table class="ck">{fl}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: decir en voz alta la frase completa.</li>
<li>B: Después, el profesor pregunta y el alumno contesta sin mirar.</li></ol>""")

    # Página 6
    rows = [("1", "cabeza y ojos", "no hay fiebre", "desde hoy"), ("2", "garganta", "tos y fiebre", "desde ayer"), ("3", "espalda", "trabaja mucho", "desde el lunes"), ("4", "pies y rodillas", "camina mucho", "desde el sábado")]
    bd = "<tr><th>Paciente</th><th>Dolor</th><th>Más información</th><th>Desde</th></tr>" + "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td><td>{z}</td></tr>" for a, x, y, z in rows)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Eres un paciente. Di qué te pasa. El profesor adivina quién eres.", "4 min")}
<table class="ck">{bd}</table>
{sub("B", "En la farmacia. El profesor es el paciente: pregunta y da un consejo.", "6 min")}
<div class="msg"><b>A:</b> Buenas tardes. ¿Qué le duele?<br><b>B:</b> Me duele …<br><b>A:</b> ¿Tiene fiebre?<br><b>B:</b> …<br><b>A:</b> Tome una pastilla y descanse.</div>
<div class="wline">{R("¿Qué le duele? · ¿Desde cuándo? · Tome una pastilla. · Beba mucha agua.")}</div>
{sub("C", "¿Qué haces cuando te duele la cabeza?", "2 min")}
<div class="wline">Cuando me duele la cabeza, {R("bebo agua y descanso.")}</div>""",
    24, """<ol><li>A: dos o tres pacientes; después, cambiar de papel.</li>
<li>B: el alumno puede usar los datos de la tabla.</li></ol>""")

    # Página 7
    pc = [("Unidad 29", "Puedo reservar una habitación."), ("Unidad 30", "Puedo comprar un boleto."),
          ("Unidad 31", "Puedo decir qué me duele."), ("Unidad 31", "Puedo pedir algo en la farmacia.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Me {A("duele", "min-width:16mm")} la garganta. · Me {A("duelen", "min-width:18mm")} los pies. · {A("Tengo", "min-width:16mm")} fiebre.</p>
<p style="margin-top:2mm"><b>2. Escribe un mensaje a tu colega: hoy no vas a la oficina. ¿Qué te pasa? ¿Qué vas a hacer?</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: Unidad 32, <b>¡Feliz cumpleaños!</b>.</p>""")

    b.extra("Transcripciones", f"""
{sub("31.1", "¿Qué te pasa? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("31.2", "El cuerpo")}
<p>{" · ".join(x.rstrip(".") for x in S192)}</p>
{sub("31.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 31 - Me duele la cabeza")
