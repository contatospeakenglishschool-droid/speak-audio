# Speak! Puente A2 - Unidad 04 "Deberías probar" (todo en español latinoamericano) - shared engine + Spanish layer
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
import speak_engine as _se
import grammar_ref_es
_se.SERIES = "Puente"
setup(band="A2 · UNIDAD 04", audio_json=os.path.join(HERE, "audio_es-a2-unidad-04.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank (rule 2026-11-23)
PHOTOS = [("A", "ir al museo", "museo"), ("B", "tomar un descanso", "descanso"), ("C", "cantar canciones", "cantar"), ("D", "pasear por el centro", "centro"),
          ("E", "hacer un intercambio", "intercambio"), ("F", "viajar a Oaxaca", "oaxaca"), ("G", "probar comida típica", "comida"), ("H", "dormir más", "dormir")]
BANK = sorted((w for _, w, _ in PHOTOS), key=str.lower)

_u = json.load(open(os.path.join(HERE, "roteiro.json")))["units"]["es-a2-unidad-04"]
def lines(k): return [tuple(x.split(": ", 1)) for x in _u[k].split("\n")]
SCRIPT = lines("04.1 Diálogo")
S12 = [t for _, t in lines("04.2 Repite palabras")]
S13 = [t for _, t in lines("04.3 Repite frases")]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"
    def num(rows, w="24mm"):
        return "".join(f'<li>{a} {A(x, "min-width:" + w)} {c}</li>' for a, x, c in rows)

    # 1
    cover = cover_html(T, "NIVEL A2 · UNIDAD 04", "Deberías probar", "Pedir y dar consejos",
                       [("PUEDES", "pedir y dar consejos y reaccionar"),
                        ("LENGUA", "deberías · podrías + infinitivo"),
                        ("PRONUNCIACIÓN", "-ía · b = v · r suave")])
    b.page(f"""{sec(1, "Calentamiento: ideas para el fin de semana", "8 min")}
{sub("A", "¿Qué puedes hacer? Escribe la expresión de cada foto.", "5 min")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "¿Qué te gusta hacer el fin de semana? Di dos cosas.", "3 min")}
<div class="wline">El fin de semana me gusta {R("pasear por el centro y dormir más.")}</div>""",
    26, """<ol><li>A: comprobar y repetir. En los diálogos aparece el <i>mole</i>: salsa mexicana con chile y, a veces, chocolate.</li><li>B: repasar <i>me gusta / me encanta</i> (unidad 03).</li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 planes e ideas</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>¿Qué me recomiendas?: tres conversaciones</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td>deberías · podrías + infinitivo</td><td>3</td></tr>
<tr><td>+ Referencia gramatical</td><td>consulta</td><td>cuadro completo (también para casa)</td><td>4</td></tr>
<tr><td>4 Errores y pronunciación</td><td>5 min</td><td>-ía · b/v · r</td><td>5</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>formas, consejos y familias de palabras</td><td>6</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>Consultorio de consejos</td><td>7</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>8</td></tr></table>
<div class="box sand"><h4>LA HISTORIA</h4>Pedro quiere hablar mejor español y conocer más México. Paco, Lucía y Doña Carmen le dan consejos.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>Você deveria</i> → <b>deberías</b> (tú) o <b>debería</b> (usted). Con <b>b</b>, no <i>deverias</i>. <b>Exquisito</b> = delicioso, no «estranho».</div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En México, un consejo suave: <b>¿Por qué no…?</b> Para aceptar: <b>¡Va!</b> / <b>¡Sale!</b> (informal, solo para reconocer). Con personas mayores: <b>usted</b>.</div>
<div class="box"><h4>AUDIO</h4>Pista 04.1 Tres diálogos (lento y natural) · Pista 04.2 Expresiones · Pista 04.3 Frases</div>""")

    # 2
    gr = [("1", "Con Paco", ["hablar más", "escribir más"], "hablar más"), ("2", "Con Lucía", ["un restaurante", "comer en familia"], "comer en familia"), ("3", "Con Doña Carmen", ["trabajar", "descansar"], "descansar")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}: el consejo es …</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    tf = [("Pedro quiere hablar mejor español.", "V"), ("Paco dice que Pedro debería estudiar solo.", "F: debería hablar con más gente."), ("Sofía puede hacer un intercambio con Pedro.", "F: un estudiante de la universidad."),
          ("Pedro nunca ha probado el mole.", "V"), ("Lucía invita a Pedro a comer el domingo.", "V"),
          ("Doña Carmen dice que Pedro duerme mucho.", "F: debería dormir más."), ("Javier es guía y conoce Oaxaca.", "V")]
    tfl = "".join(f"<li>{s} <b>V / F</b> {R(a)}</li>" for s, a in tf)
    b.page(f"""{sec(2, "Escucha: ¿qué me recomiendas?", "10 min")}
<p>Pedro pide consejos a Paco, a Lucía y a Doña Carmen.</p>
{audiocard(["04.1 · SLOW", "04.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "04.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. ¿Verdadero (V) o falso (F)? Corrige las frases falsas.", "5 min", "04.1 · NATURAL")}
<ol>{tfl}</ol>
{sub("C", "¿Y tú? ¿Qué consejo le das a Pedro?", "2 min")}
<div class="wline">Pedro, deberías {R("ver series y hablar con la gente.")}</div>""",
    24, """<ol><li>A: versión lenta. Antes: <i>¿Qué le cuesta a Pedro?</i> (unidad 03).</li><li>B: versión natural, parar después de cada diálogo.</li><li>C: respuesta libre.</li></ol>""")

    # 3
    d1 = [("Paco:", "Deberías", "hablar con más gente."), ("Paco:", "Podrías", "hacer un intercambio."), ("Lucía: Deberías", "probar", "el mole.")]
    d2 = [("Lucía:", "Podrías", "venir el domingo."), ("Doña Carmen: Usted", "debería", "descansar."), ("Doña Carmen:", "Podría", "viajar a Oaxaca.")]
    b.page(f"""{sec(3, "Gramática: dar consejos", "10 min")}
{sub("A", "Completa con palabras de los diálogos.", "3 min")}
<div class="two"><div><ol>{num(d1)}</ol></div><div><ol>{num(d2)}</ol></div></div>
{sub("B", "Lee y completa.", "3 min")}
<table><tr><th>persona</th><th>deber</th><th>poder</th><th>+ infinitivo</th></tr>
<tr><td>yo</td><td>debería</td><td>{A("podría", "min-width:26mm")}</td><td rowspan="5"><b>descansar<br>probar<br>viajar</b></td></tr>
<tr><td>tú</td><td>{A("deberías", "min-width:26mm")}</td><td>{A("podrías", "min-width:26mm")}</td></tr>
<tr><td>él, ella, usted</td><td>{A("debería", "min-width:26mm")}</td><td>podría</td></tr>
<tr><td>nosotros/as</td><td>deberíamos</td><td>podríamos</td></tr>
<tr><td>ustedes, ellos/as</td><td>{A("deberían", "min-width:26mm")}</td><td>podrían</td></tr></table>
<div class="box"><h4>LA REGLA</h4><b>deberías</b> = consejo · <b>podrías</b> = idea, sugerencia. Después, siempre <b>infinitivo</b>, sin <i>de</i> ni <i>a</i>. Más: página 4.</div>
{sub("C", "Elige.", "4 min")}
<ol><li>Estás muy cansado. {ch(["Deberías", "Debería"], "Deberías")} dormir más.</li><li>Señora, usted {ch(["podrías", "podría"], "podría")} caminar en el parque.</li>
<li>Ustedes {ch(["deberían", "deberíamos"], "deberían")} visitar Coyoacán.</li><li>Tú y yo {ch(["podríamos", "podrían"], "podríamos")} ir al museo.</li></ol>""",
    28, """<ol><li>3B: la marca es <b>-ía</b> en todas las personas.</li><li>No presentar el condicional completo: solo <i>deber</i> y <i>poder</i> para aconsejar.</li></ol>""")

    # 4 referencia
    grammar_ref_es.consejos(b)

    # 5
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Deverias descansar.</td><td><b>Deberías descansar.</b></td></tr>
<tr><td>Deberías de probar el mole.</td><td><b>Deberías probar el mole.</b></td></tr>
<tr><td>Podrías a viajar.</td><td><b>Podrías viajar.</b></td></tr>
<tr><td>Usted deberías dormir.</td><td><b>Usted debería dormir.</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["04.2", "04.3"])}
{sub("A", "Escucha y repite.", "2 min", "04.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(x.rstrip(".") for x in S12)}</div>
{sub("B", "Escucha y repite.", "3 min", "04.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S13)}</div>
<div class="box"><h4>SONIDOS</h4>Acento en <b>í</b>: <i>debe<b>rí</b>a, pod<b>rí</b>as</i> &nbsp;·&nbsp; <b>b</b> = <b>v</b>: <i>de<b>b</b>ería, <b>v</b>iajar</i> &nbsp;·&nbsp; <b>r</b> suave: <i>debe<b>r</b>ías, pa<b>r</b>a</i></div>""",
    36, """<ol><li>Errores: el alumno tapa la columna «Di» y corrige.</li><li>4A/4B: repetir con entonación amable.</li></ol>""")

    # 6
    g1 = [("Tú", "deberías", "estudiar un poco cada día. (deber)"), ("Usted", "podría", "tomar un taxi. (poder)"), ("Yo", "debería", "llamar a mi madre. (deber)"),
          ("Nosotros", "podríamos", "cenar juntos. (poder)"), ("Ustedes", "deberían", "probar los tacos. (deber)"), ("Ellos", "podrían", "ir en metro. (poder)")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:28mm")} {c}</li>' for i, (a, x, c) in enumerate(g1)]
    mt = [("Me cuesta hablar.", "c"), ("Estoy muy cansado.", "a"), ("Me siento solo.", "d"), ("Me aburren los fines de semana.", "b")]
    op = ["a) Deberías dormir más.", "b) Podrías viajar o ir al museo.", "c) Podrías hacer un intercambio.", "d) Deberías llamar a un amigo."]
    mtl = "".join(f'<tr><td style="width:80mm">{i+1}. {s} {A(k, "min-width:10mm")}</td><td>{o}</td></tr>' for i, ((s, k), o) in enumerate(zip(mt, op)))
    wb = [("viajar", "el viaje"), ("descansar", "el descanso"), ("pasear", "el paseo"), ("recomendar", "la recomendación")]
    wbr = "".join(f'<td style="width:25%;text-align:center"><b>{v}</b><br>{A(n, "min-width:34mm")}</td>' for v, n in wb)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa con deber o poder.", "3 min")}
{twocol(gl, 4)}
{sub("B", "Une el problema con el consejo.", "3 min")}
<table class="ck">{mtl}</table>
{sub("C", "Constructor de palabras: verbo → nombre (con el o la).", "2 min")}
<table class="ck"><tr>{wbr}</tr></table>""",
    30, """<ol><li>A: <i>yo</i> y <i>usted</i> tienen la misma forma.</li><li>B: después, el alumno da otro consejo para cada problema.</li><li>C: <i>el viaje</i> es masculino (en portugués, <i>a viagem</i>).</li></ol>""")

    # 7
    ent = ["No duermo bien.", "Quiero hablar mejor español.", "Tengo poco tiempo para mis amigos.", "Voy a tu ciudad tres días.", "Me siento nervioso en las reuniones."]
    tr = "".join(f"<tr><td>{q}</td><td></td><td></td></tr>" for q in ent)
    b.page(f"""{sec(6, "Conversación: consultorio de consejos", "12 min")}
{sub("A", "Escribe palabras clave para dos consejos.", "3 min")}
<table class="ck"><tr><th style="width:84mm">problema</th><th>consejo 1</th><th>consejo 2</th></tr>{tr}</table>
{sub("B", "Tu profesor tiene un problema. Aconseja. Después, cambien.", "6 min")}
<div class="msg"><b>A:</b> No duermo bien. ¿Qué puedo hacer?<br><b>B:</b> Deberías tomar menos café.<br><b>A:</b> Es que me encanta el café.<br><b>B:</b> Entonces podrías tomar café solo por la mañana.<br><b>A:</b> ¡Buena idea!</div>
{sub("C", "Recomienda tres cosas de tu ciudad.", "3 min")}
<div class="box" style="margin-top:0">¿Qué me recomiendas? · Deberías probar … · Podrías visitar … · ¿Por qué no …? · ¡Buena idea! · No sé, es que …</div>""",
    26, """<ol><li>B: el alumno puede rechazar con <i>Es que…</i>; el otro propone otra idea.</li><li>C: con un profesor, practicar también <i>usted debería</i>.</li></ol>""")

    # 8
    pc = ["Puedo pedir un consejo.", "Puedo dar consejos con deberías y podrías.", "Puedo aceptar o rechazar un consejo.", "Puedo decir qué me cuesta."]
    pcr = "".join(f"<tr><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>Consejos para un viaje.</b> Sofía quiere visitar tu país. Escribe un mensaje (50–75 palabras): qué ciudad debería visitar · qué podría hacer allí · qué debería probar · un consejo práctico.</p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Modelo: <i>Hola, Sofía: deberías visitar Salvador. Me encanta esa ciudad. Podrías pasear por el centro histórico y escuchar música. Deberías probar el acarajé: es exquisito. También podrías ir a la playa. Un consejo: deberías llevar ropa ligera porque hace calor. ¡Buen viaje!</i></p>""")

    b.extra("Transcripciones", f"""
{sub("A", "Pista 04.1 · ¿Qué me recomiendas? (lento y natural)")}
<p style="line-height:1.45">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("B", "Pista 04.2 · Las expresiones")}
<p>{" · ".join(x.rstrip(".") for x in S12)}</p>
{sub("C", "Pista 04.3 · Las frases")}
<p>{" · ".join(S13)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A2 Puente 04 - Deberías probar")
