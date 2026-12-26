# Speak! Esencial A1 - Unidad 30 "De viaje" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (bloque 4 del A1): transporte y horarios; ¿a qué hora sale?; en autobús; salir y llegar
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 30", audio_json=os.path.join(HERE, "audio_es-a1-unidad-30.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23; articles ignored)
PHOTOS = [("A", "el tren", "tren"), ("B", "el barco", "barco"), ("C", "el taxi", "taxi"), ("D", "el aeropuerto", "aeropuerto"),
          ("E", "el avión", "avion"), ("F", "la bicicleta", "bicicleta"), ("G", "el autobús", "autobus"), ("H", "el boleto", "boleto")]
key = lambda w: w.split(" ", 1)[1]
BANK = sorted((w for _, w, _ in PHOTOS), key=key)
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a1-unidad-30"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("30.1 Diálogo")
S192 = [t for _, t in lines("30.2 Repite palabras")]
S193 = [t for _, t in lines("30.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 30", "De viaje", "Transporte y horarios",
                       [("PUEDES", "preguntar horarios y comprar un boleto"),
                        ("LENGUA", "¿a qué hora sale? · llegar a · en autobús"),
                        ("PRONUNCIACIÓN", "j · ll · b y v")])
    tr = "".join(f'<td style="width:33%;text-align:center"><b>{x}</b><br>{A("", "min-width:36mm")}<br>{A("", "min-width:36mm")}</td>' for x in ["Por la calle", "Por el aire o el agua", "Lugares y papeles"])
    b.page(f"""{sec(1, "Calentamiento: viajar", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "30.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe las palabras en su lugar.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 30.2. En México, el autobús se llama también <i>camión</i>.</li>
<li>B: Posibles respuestas: <span class="red">por la calle: el autobús, el taxi, el tren, la bicicleta · por el aire o el agua: el avión, el barco · lugares y papeles: el aeropuerto, el boleto</span>.</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 palabras de transporte con fotos</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>Pedro viaja a Oaxaca</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>salir · llegar · ir en…</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>j · ll · b y v</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>horarios y transporte</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>En la terminal</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4><b>¿A qué hora sale / llega?</b>, <b>ir en</b> + transporte y <i>de ida y vuelta</i>. Repasar antes la hora.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro quiere conocer Oaxaca. Javier le explica cómo ir. Pedro compra un boleto en la terminal y le dice a Lucía a qué hora llega.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>De ônibus</i> → <b>en autobús</b>. <i>Chegar em</i> → <b>llegar a</b>. <i>Que horas sai?</i> → <b>¿A qué hora sale?</b> <i>A viagem</i> → <b>el viaje</b>. <i>Passagem</i> → <b>boleto</b>.</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México: <b>camión, boleto, central de autobuses</b>. En Argentina: <i>colectivo, micro, pasaje</i>. En Colombia: <i>bus, tiquete</i>. En muchos países se viaja en autobús de noche.</div>
<div class="box"><h4>AUDIO</h4>Pista 30.1 Tres diálogos (lento y natural) · Pista 30.2 Palabras · Pista 30.3 Frases</div>""")

    # Página 2
    gr = [("1", "El autobús tarda … horas", ["seis", "dos"], "seis"), ("2", "El boleto es …", ["de ida", "de ida y vuelta"], "de ida y vuelta"), ("3", "Pedro llega a las …", ["dos", "tres"], "dos")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("¿Cómo puedo", "ir", " a Oaxaca?"), ("Puedes ir", "en", " avión o en autobús."), ("¿A qué hora", "sale", " el autobús?"),
          ("Quisiera un", "boleto", " para el sábado."), ("¿De ida o de ida y", "vuelta", "?"), ("¿A qué hora", "llegas", "?")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:22mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: Un viaje a Oaxaca", "10 min")}
<p>Pedro habla con Javier, con una empleada de la terminal y con Lucía.</p>
{audiocard(["30.1 · SLOW", "30.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "30.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "30.1 · NATURAL")}
<div class="bank">boleto · en · ir · llegas · sale · vuelta</div>
<ol>{"".join(gl)}</ol>
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes: <i>¿Cómo viajas normalmente?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo.</li>
<li>C: Los diálogos están en la última página.</li></ol>""")

    # Página 3
    hy = [("yo", "salgo", "llego", "voy"), ("tú", "sales", "llegas", "vas"), ("él · ella · usted", "sale", "llega", "va")]
    th = "<tr><th></th><th>salir</th><th>llegar</th><th>ir</th></tr>" + "".join(f"<tr><td><b>{p}</b></td><td>{a}</td><td>{c}</td><td>{d}</td></tr>" for p, a, c, d in hy)
    pr = [("Hora", "¿A qué hora sale el tren? · Sale a las nueve y media."), ("Lugar", "Sale de la terminal. · Llega a Oaxaca."), ("Transporte", "Voy en autobús, en avión, en taxi. · Voy a pie."), ("Tiempo", "¿Cuánto tarda? · Tarda seis horas.")]
    tp = "".join(f"<tr><td style='width:34mm'><b>{a}</b></td><td>{x}</td></tr>" for a, x in pr)
    chk = [("Voy … taxi.", ["en", "de"], "en"), ("El avión llega … Lima.", ["a", "en"], "a"), ("Yo … a las ocho.", ["salgo", "sale"], "salgo"), ("¿… hora llega?", ["A qué", "Qué"], "A qué")]
    wt = "".join(f'<td style="width:25%"><span class="small">{q}</span><br>{ch(o, a)}</td>' for q, o, a in chk)
    b.page(f"""{sec(3, "Gramática: salir, llegar, ir en…", "10 min")}
{sub("A", "Lee.", "3 min")}
<table style="margin:0">{th}</table>
<table style="margin:1.5mm 0 0">{tp}</table>
<div class="box"><h4>LA REGLA</h4><b>en</b> + transporte (pero <b>a pie</b>). <b>salir de</b> un lugar · <b>llegar a</b> un lugar. <b>A qué hora</b> pregunta el horario.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta sobre ti.", "3 min")}
<div class="wline">¿Cómo vas al trabajo? {R("Voy en autobús.")}</div><div class="wline">¿A qué hora sales de casa? {R("Salgo a las ocho.")}</div>""",
    32, """<ol><li>3A: Repasar la hora con un reloj: <i>y media, y cuarto</i>.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Voy de autobús.</td><td><b>Voy en autobús.</b></td></tr>
<tr><td>¿Qué horas sale?</td><td><b>¿A qué hora sale?</b></td></tr>
<tr><td>Llego en Oaxaca.</td><td><b>Llego a Oaxaca.</b></td></tr>
<tr><td>La viaje es larga.</td><td><b>El viaje es largo.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["30.2", "30.3"])}
{sub("A", "Escucha y repite.", "2 min", "30.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S192)}</div>
{sub("B", "Escucha y repite.", "3 min", "30.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S193)}</div>
<div class="box"><h4>SONIDOS</h4><b>j</b> sale de la garganta, como la «rr» de <i>carro</i> en portugués: <i>via<b>j</b>e</i> &nbsp;·&nbsp; <b>ll</b> = «y»: <i><b>ll</b>egar</i> &nbsp;·&nbsp; <b>b</b> y <b>v</b> suenan igual: <i><b>v</b>uelta, <b>b</b>oleto, a<b>v</b>ión</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li>
<li>4A/4B: Repetir dos veces. La <i>v</i> no suena como en portugués.</li></ol>""")

    # Página 5
    gs = [("El tren", "a las siete. (salir)", "sale"), ("Yo", "a Puebla el lunes. (llegar)", "llego"), ("¿A qué hora", "tú de casa? (salir)", "sales"),
          ("Lucía", "en metro. (ir)", "va"), ("Yo", "a pie al trabajo. (ir)", "voy"), ("¿A qué hora", "el avión? (llegar)", "llega")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:20mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    qa = [("¿A qué hora sale?", "c"), ("¿Cuánto tarda?", "a"), ("¿Cuánto cuesta el boleto?", "d"), ("¿De ida o de ida y vuelta?", "b")]
    ans = ["a. Tres horas.", "b. De ida, por favor.", "c. A las diez y cuarto.", "d. Doscientos pesos."]
    fl = "".join(f'<tr><td style="width:75mm">{i+1}. {q} {A(x, "min-width:10mm")}</td><td>{ans[i]}</td></tr>' for i, (q, x) in enumerate(qa))
    od = [("sale / ¿ / hora / a / autobús / el / qué / ?", "¿A qué hora sale el autobús?"), ("boleto / quisiera / a / un / Puebla", "Quisiera un boleto a Puebla."), ("avión / voy / Cancún / a / en", "Voy a Cancún en avión.")]
    ol = "".join(f'<div class="wline">{x} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con el verbo.", "3 min")}
{twocol(gl5, 4)}
{sub("B", "Une la pregunta con la respuesta.", "3 min")}
<table class="ck">{fl}</table>
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    28, """<ol><li>A: decir en voz alta la frase completa.</li>
<li>B: Después, el profesor pregunta y el alumno contesta sin mirar.</li></ol>""")

    # Página 6
    rows = [("Puebla", "8:00", "10:30", "210"), ("Veracruz", "9:15", "15:00", "560"), ("Guadalajara", "11:30", "18:30", "720"), ("Oaxaca", "20:00", "2:30", "450")]
    bd = "<tr><th>Destino</th><th>Sale</th><th>Llega</th><th>Precio (pesos)</th></tr>" + "".join(f"<tr><td><b>{a}</b></td><td>{x}</td><td>{y}</td><td>{z}</td></tr>" for a, x, y, z in rows)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "Mira los horarios. Pregunta y contesta con el profesor.", "4 min")}
<table class="ck">{bd}</table>
<div class="msg"><b>A:</b> ¿A qué hora sale el autobús a Puebla?<br><b>B:</b> Sale a las ocho.<br><b>A:</b> ¿A qué hora llega?<br><b>B:</b> Llega a las diez y media.</div>
{sub("B", "Compra un boleto. El profesor trabaja en la terminal.", "6 min")}
<div class="wline">{R("Quisiera un boleto a Veracruz. · ¿Cuánto cuesta? · De ida y vuelta.")}</div><div class="wline"></div>
{sub("C", "¿Cómo te gusta viajar? ¿Por qué?", "2 min")}
<div class="wline">Me gusta viajar {R("en tren, porque es tranquilo.")}</div>""",
    24, """<ol><li>A: cambiar de papel después de dos preguntas.</li>
<li>B: preguntar el día y la hora: <i>¿Para qué día? ¿A qué hora?</i></li></ol>""")

    # Página 7
    pc = [("Unidad 28", "Puedo describir mi casa."), ("Unidad 29", "Puedo reservar una habitación."),
          ("Unidad 30", "Puedo preguntar horarios."), ("Unidad 30", "Puedo comprar un boleto.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; ¿A qué hora {A("sale", "min-width:16mm")} el tren? · Voy {A("en", "min-width:12mm")} avión. · El autobús llega {A("a", "min-width:10mm")} Puebla.</p>
<p style="margin-top:2mm"><b>2. Escribe sobre un viaje: adónde vas, en qué transporte, a qué hora sales y llegas.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: Unidad 31, <b>Me duele la cabeza</b>.</p>""")

    b.extra("Transcripciones", f"""
{sub("30.1", "Un viaje a Oaxaca (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("30.2", "Las palabras")}
<p>{" · ".join(x.rstrip(".") for x in S192)}</p>
{sub("30.3", "Las frases")}
<p>{" · ".join(S193)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 30 - De viaje")
