# Speak! Esencial A1 - Unidad 14 "¿Cómo es?" (todo en español latinoamericano, para principiantes absolutos) - built with the shared engine + Spanish layer
# Plan (Aula Internacional Plus 1, unidad 5): describir personas, físico y carácter; ser / tener / llevar.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from engine_es import *
setup(band="A1 · UNIDAD 14", audio_json=os.path.join(HERE, "audio_es-a1-unidad-14.json"), img_dir=os.path.join(HERE, "img"), lang="es-419")

# photos shuffled against the alphabetical bank, article ignored (rule 2026-11-23)
PHOTOS = [("A", "los lentes", "lentes"), ("B", "la barba", "barba"), ("C", "la sonrisa", "sonrisa"), ("D", "el pelo corto", "corto"),
          ("E", "las canas", "canas"), ("F", "el pelo rizado", "rizado"), ("G", "el bigote", "bigote"), ("H", "el pelo largo", "largo")]
BANK = sorted((w for _, w, _ in PHOTOS), key=lambda w: w.split(" ", 1)[1])
_r = [BANK.index(w) for _, w, _ in PHOTOS]
assert all(r != j for j, r in enumerate(_r)) and all(abs(_r[j + 1] - _r[j]) != 1 for j in range(7))

SCRIPT = [("Narradora", "Diálogo uno."), ("Lucía", "Pedro, mañana llega el señor Ramírez, de Bogotá."),
          ("Pedro", "¿Cómo es?"), ("Lucía", "Es alto y moreno. Tiene barba y lleva lentes."), ("Pedro", "¿Es serio?"),
          ("Lucía", "No, es muy simpático."),
          ("Narradora", "Diálogo dos."), ("Doña Carmen", "Pedro, ¿cómo es su hermana?"),
          ("Pedro", "Es baja y tiene el pelo largo y rizado."), ("Doña Carmen", "¿Y los ojos?"),
          ("Pedro", "Tiene los ojos verdes. Es muy divertida."),
          ("Narradora", "Diálogo tres."), ("Sofía", "Pedro, ¿quién es esa chica?"), ("Pedro", "¿Cuál?"),
          ("Sofía", "La chica rubia. Lleva un vestido rojo."), ("Pedro", "Es Elena, una amiga de Lucía."),
          ("Sofía", "¿Y cómo es?"), ("Pedro", "Es un poco tímida, pero muy amable.")]
S142 = [w for _, w, _ in PHOTOS] + ["alto, bajo", "moreno, rubio", "simpático, serio, tímido, divertido, amable"]
S143 = ["¿Cómo es?", "Es alto y moreno.", "Tiene barba.", "Lleva lentes.", "Tiene el pelo largo y rizado.", "Es muy simpática."]


def build(teacher):
    b = Book(teacher)
    T, A, R, sub, sec = teacher, b.A, b.R, b.sub, b.sec
    def ch(opts, ans):
        return "<b>" + " / ".join(R(f"<u>{x}</u>") if (T and x == ans) else x for x in opts) + "</b>"

    # Página 1
    cover = cover_html(T, "NIVEL A1 · UNIDAD 14", "¿Cómo es?", "Describir personas",
                       [("PUEDES", "describir el físico y el carácter de una persona"),
                        ("LENGUA", "es alto · tiene barba · lleva lentes"),
                        ("PRONUNCIACIÓN", "r / rr · la ll · la o final")])
    pairs = [("alto", "bajo"), ("largo", "corto"), ("rubio", "moreno"), ("serio", "divertido")]
    ok = ["bajo", "corto", "moreno", "divertido"]
    tr = "".join(f'<td style="width:25%;text-align:center"><b>{x}</b><br>≠ {A(y, "min-width:18mm")}</td>' for (x, _), y in zip(pairs, ok))
    b.page(f"""{sec(1, "Calentamiento: la cara y el pelo", "8 min")}
{sub("A", "Escucha y repite. Escribe.", "5 min", "14.2")}
<div class="bank">{" &nbsp;·&nbsp; ".join(BANK)}</div>
{photo_grid(T, PHOTOS)}
{sub("B", "Escribe el contrario: bajo · corto · divertido · moreno.", "3 min")}
<table class="ck"><tr>{tr}</tr></table>""",
    32, """<ol><li>A: Pista 14.2 (al final, adjetivos). Señalar la propia cara: <i>Tengo barba. No tengo barba. Llevo lentes.</i></li>
<li>B: Explicar los adjetivos con gestos. <i>rubio</i> = «loiro»; <i>moreno</i> = pelo o piel oscuros.</li>
<li>Repaso: empezar con <i>¡Hola! ¿Qué tal? ¿Cómo está tu familia?</i></li></ol>""", cover=cover)

    b.extra("Panorama de la clase · 55 min", """
<table><tr><th>Fase</th><th>Tiempo</th><th>Objetivo</th><th>Página</th></tr>
<tr><td>1 Calentamiento</td><td>8 min</td><td>8 rasgos con fotos · contrarios</td><td>1</td></tr>
<tr><td>2 Escucha</td><td>10 min</td><td>El señor Ramírez, Ana y Elena: tres diálogos</td><td>2</td></tr>
<tr><td>3 Gramática</td><td>10 min</td><td><i>ser / tener / llevar</i> · adjetivos en masculino y femenino</td><td>3</td></tr>
<tr><td>4 Laboratorio de pronunciación</td><td>5 min</td><td>r / rr · ll · o final</td><td>4</td></tr>
<tr><td>5 Práctica</td><td>8 min</td><td>elegir el verbo y describir</td><td>5</td></tr>
<tr><td>6 Conversación</td><td>12 min</td><td>¿Quién es? · describir a una persona</td><td>6</td></tr>
<tr><td>7 Cierre</td><td>2 min</td><td>Autoevaluación y tarea</td><td>7</td></tr></table>
<div class="box"><h4>CÓMO FUNCIONA ESTA GUÍA</h4>Cada página corresponde a la página del Libro del alumno con el mismo número. Tus notas están en el <b>recuadro amarillo</b>.
<span class="red">Las respuestas en rojo</span> no aparecen en el Libro del alumno. Las etiquetas <span class="time">5 min</span> indican el tiempo de cada actividad. Las transcripciones están en la última página.</div>
<div class="box"><h4>LO NUEVO</h4>Una pregunta, <i>¿Cómo es?</i>, y tres verbos para contestar: <b>ser</b> (es alto), <b>tener</b> (tiene barba) y <b>llevar</b> (lleva lentes). Vuelven la familia, la ropa y los colores.</div>
<div class="box sand"><h4>LA HISTORIA</h4>Lucía describe al señor Ramírez, un compañero de Bogotá que llega mañana. Doña Carmen pregunta por Ana, la hermana de Pedro. En una foto de la fiesta, Sofía pregunta por una chica rubia: es Elena, una amiga de Lucía.</div>
<div class="box"><h4>EL PROBLEMA PARA LOS BRASILEÑOS</h4><i>largo</i> = «comprido» («largo» = <b>ancho</b>). <i>rubio</i> = «loiro» («ruivo» = <b>pelirrojo</b>). «Cabelo» = <b>pelo</b> (o <i>cabello</i>). <i>Ella es con barba</i> ✗ → <b>tiene</b>. <i>¿Cómo ella es?</i> ✗ → <b>¿Cómo es ella?</b></div>
<div class="box"><h4>LA REALIDAD LATINOAMERICANA</h4>En Colombia y en México, <b>mono</b> (Colombia) y <b>güero</b> (México) significan «rubio». Para lentes también se oye <b>anteojos</b> (Argentina, Chile) y <b>gafas</b> (Colombia, España). Con desconocidos, es más amable decir <i>el señor de barba</i> que comentar el cuerpo.</div>
<div class="box"><h4>AUDIO</h4>Pista 14.1 Tres diálogos (lento y natural) · Pista 14.2 Rasgos y adjetivos · Pista 14.3 Frases</div>""")

    # Página 2
    gr = [("1", "El señor Ramírez es …", ["serio", "simpático"], "simpático"), ("2", "Ana tiene el pelo …", ["corto", "largo"], "largo"), ("3", "Elena lleva un vestido …", ["rojo", "negro"], "rojo")]
    wr = "".join(f'<td style="width:33%"><b>Diálogo {n}</b><br><span class="small">{p}</span><br>{ch(o, a)}</td>' for n, p, o, a in gr)
    gp = [("Es", "alto", " y moreno."), ("", "Tiene", " barba y lleva lentes."), ("Es", "baja", " y tiene el pelo largo."),
          ("Tiene los", "ojos", " verdes."), ("La chica rubia", "lleva", " un vestido rojo."), ("Es un poco", "tímida", ", pero muy amable.")]
    gl = [f'<li value="{i+1}">{a} {A(x, "min-width:18mm")}{c}</li>' for i, (a, x, c) in enumerate(gp)]
    b.page(f"""{sec(2, "Escucha: ¿Cómo es?", "10 min")}
<p>Pedro habla con Lucía, con doña Carmen y con Sofía sobre tres personas.</p>
{audiocard(["14.1 · SLOW", "14.1 · NATURAL"])}
{sub("A", "Escucha. Elige.", "3 min", "14.1 · SLOW")}
<table class="ck"><tr>{wr}</tr></table>
{sub("B", "Escucha otra vez. Completa.", "5 min", "14.1 · NATURAL")}
<div class="bank">alto · baja · lleva · ojos · Tiene · tímida</div>
{twocol(gl, 3)}
{sub("C", "Lee los diálogos con el profesor.", "2 min")}""",
    30, """<ol><li>A: versión <b>lenta</b>, dos veces. Antes, preguntar: <i>¿De quién hablan?</i></li>
<li>B: versión <b>natural</b>, parar después de cada diálogo. Preguntar: <i>¿De dónde es el señor Ramírez? ¿Quién es Elena?</i></li>
<li>C: Los diálogos están en la última página. El alumno es Pedro; después cambian.</li></ol>""")

    # Página 3
    vs = [("<b>ser</b> (es)", "alto · bajo · joven · moreno · rubio<br>simpático · serio · tímido · divertido · amable"),
          ("<b>tener</b> (tiene)", "barba · bigote · canas<br>el pelo largo / corto / rizado · los ojos verdes"),
          ("<b>llevar</b> (lleva)", "lentes · un vestido rojo · una chamarra azul")]
    tvs = "".join(f"<tr><td>{a}</td><td>{x}</td></tr>" for a, x in vs)
    chk = [("Él … alto.", ["es", "tiene"], "es"), ("Ella … canas.", ["es", "tiene"], "tiene"), ("Javier … lentes.", ["lleva", "es"], "lleva"), ("Ella es …", ["rubio", "rubia"], "rubia")]
    wt = "".join(f'<td style="width:25%"><span class="small">{s}</span><br>{ch(o, a)}</td>' for s, o, a in chk)
    b.page(f"""{sec(3, "Gramática: ser · tener · llevar", "10 min")}
{sub("A", "Lee. ¿Cómo es?", "3 min")}
<table style="margin:0"><tr><th style="width:34mm">verbo</th><th>palabras</th></tr>{tvs}</table>
<div class="box"><h4>LA REGLA</h4><b>ser</b> + adjetivo. &nbsp; <b>tener</b> + barba, pelo, ojos. &nbsp; <b>llevar</b> + ropa y lentes. &nbsp;·&nbsp; El adjetivo cambia: <i>él es alt<b>o</b>, ella es alt<b>a</b></i>. <i>joven</i> y <i>amable</i> no cambian. &nbsp;·&nbsp; <b>muy</b> simpático · <b>un poco</b> tímido.</div>
{sub("B", "Elige.", "4 min")}
<table class="ck"><tr>{wt}</tr></table>
{sub("C", "Contesta con una frase.", "3 min")}
<div class="wline">¿Cómo eres? {R("Soy alto y moreno. Soy un poco serio.")}</div><div class="wline">¿Cómo es tu mejor amigo o amiga? {R("Es simpática y tiene el pelo corto.")}</div>""",
    32, """<ol><li>3A: Explicar primero, describiéndose: <i>Soy bajo. Tengo barba. Llevo lentes.</i> Después, describir a una persona famosa.</li>
<li>3B: El alumno elige y lee la frase completa.</li>
<li>3C: Respuestas libres. Ayudar con <i>muy</i> y <i>un poco</i>.</li></ol>""")

    # Página 4
    b.page(f"""{sub("D", "Errores comunes", "2 min")}
<div class="box sand"><h4>ATENCIÓN: ERRORES COMUNES</h4>
<table style="margin:0"><tr><th>No digas</th><th>Di</th></tr>
<tr><td>Ella es con el pelo largo.</td><td><b>Ella tiene el pelo largo.</b></td></tr>
<tr><td>Mi hermana es alto.</td><td><b>Mi hermana es alta.</b></td></tr>
<tr><td>Tiene el cabelo corto.</td><td><b>Tiene el pelo corto.</b></td></tr>
<tr><td>¿Cómo tu jefe es?</td><td><b>¿Cómo es tu jefe?</b></td></tr></table></div>
<div style="height:2mm"></div>
{sec(4, "Laboratorio de pronunciación", "5 min")}
{audiocard(["14.2", "14.3"])}
{sub("A", "Escucha y repite.", "2 min", "14.2")}
<div class="bank" style="font-weight:600;background:#fff">{" &nbsp;·&nbsp; ".join(S142)}</div>
{sub("B", "Escucha y repite.", "3 min", "14.3")}
<div class="bank" style="font-weight:600">{" &nbsp;·&nbsp; ".join(S143)}</div>
<div class="box"><h4>SONIDOS</h4><b>r</b> fuerte al principio: <i><b>r</b>ubio, <b>r</b>izado</i> &nbsp;·&nbsp; <b>r</b> suave entre vocales: <i>mo<b>r</b>eno</i> &nbsp;·&nbsp; <b>ll</b> = «y» en México: <i><b>ll</b>eva</i> &nbsp;·&nbsp; La <b>o</b> final no es «u»: <i>alt<b>o</b>, baj<b>o</b></i></div>""",
    36, """<ol><li>Errores: comparar <i>es con</i> con «é de cabelo comprido»: en español, <b>tiene</b>.</li>
<li>4A/4B: Repetir dos veces. En Argentina, <i>ll</i> suena como «ch» de «chave»; aquí, como «y».</li></ol>""")

    # Página 5
    gs = [("Antonio", "bigote.", "tiene"), ("Lupe", "canas.", "tiene"), ("Rosa", "muy amable.", "es"),
          ("Lucía", "una chamarra negra.", "lleva"), ("Javier", "alto y divertido.", "es"), ("El señor Ramírez", "lentes.", "lleva")]
    gl5 = [f'<li value="{i+1}">{c} {A(x, "min-width:18mm")} {t}</li>' for i, (c, t, x) in enumerate(gs)]
    fm = [("Él es simpático. Ella es", "simpática"), ("Él es bajo. Ella es", "baja"), ("Él es tímido. Ella es", "tímida"), ("Él es joven. Ella es", "joven")]
    fl = [f'<li value="{i+1}">{a} {A(x, "min-width:20mm")}.</li>' for i, (a, x) in enumerate(fm)]
    od = [("es / ¿ / cómo / ?", "¿Cómo es?"), ("el / tiene / corto / pelo", "Tiene el pelo corto."), ("poco / es / serio / un", "Es un poco serio.")]
    ol = "".join(f'<div class="wline">{x.replace(" / ¿", "").replace(" / ?", "")} → {R(y)}</div>' for x, y in od)
    b.page(f"""{sec(5, "Práctica", "8 min")}
{sub("A", "Completa: es, tiene o lleva.", "3 min")}
{twocol(gl5, 3)}
{sub("B", "Escribe el femenino.", "3 min")}
{twocol(fl, 2)}
{sub("C", "Ordena las palabras.", "2 min")}
{ol}""",
    24, """<ol><li>A: Antes de elegir, mirar la palabra que sigue: ¿adjetivo, parte de la cara o ropa?</li>
<li>B: Frase 4: <i>joven</i> no cambia.</li>
<li>C: Recordar los signos <b>¿ ?</b>.</li></ol>""")

    # Página 6
    ct = [("Marta", "alta · rubia<br>pelo largo<br>lentes · seria"), ("Diego", "alto · moreno<br>barba<br>divertido"), ("Carla", "baja · morena<br>pelo rizado<br>lentes · tímida"), ("Bruno", "bajo · canas<br>bigote<br>amable")]
    st = "".join(f'<div class="ad" style="flex:1"><b class="t">{n}</b><span class="small">{d}</span></div>' for n, d in ct)
    b.page(f"""{sec(6, "Conversación", "12 min")}
{sub("A", "¿Quién es? Elige una persona. El profesor pregunta y adivina.", "6 min")}
<div style="display:flex;gap:2.5mm;margin:1mm 0 2mm">{st}</div>
<div class="msg"><b>A:</b> ¿Es alto o bajo?<br><b>B:</b> Es alta.<br><b>A:</b> ¿Tiene el pelo largo?<br><b>B:</b> Sí, y lleva lentes.<br><b>A:</b> ¡Es Marta!</div>
{sub("B", "Describe a una persona de tu familia. Contesta al profesor.", "6 min")}
<ol style="line-height:1.8"><li>¿Quién es? ¿Cuántos años tiene?</li><li>¿Cómo es?</li><li>¿Lleva lentes?</li><li>¿Cómo es su carácter?</li></ol>""",
    28, """<ol><li>A: Primero el profesor adivina; después el alumno. Las preguntas tienen que usar <i>es, tiene, lleva</i>.</li>
<li>B: El profesor repite la descripción con un error y el alumno corrige: <i>No, no tiene barba.</i></li></ol>""")

    # Página 7
    pc = [("Unidad 12", "Puedo elegir: este, ese, ¿cuál prefieres?"), ("Unidad 13", "Puedo presentar a mi familia."),
          ("Unidad 14", "Puedo describir el físico de una persona."), ("Unidad 14", "Puedo decir cómo es su carácter.")]
    pcr = "".join(f"<tr><td><b>{u}</b></td><td>{s}</td><td>☐</td><td>☐</td><td>☐</td></tr>" for u, s in pc)
    b.page(f"""{sec(7, "Cierre y tarea", "2 min")}
{sub("A", "Autoevaluación", "1 min")}
<table class="ck"><tr><th style="width:19mm"></th><th>En español …</th><th style="width:18mm">¡Fácil!</th><th style="width:18mm">A veces</th><th style="width:18mm">Todavía no</th></tr>{pcr}</table>
{sub("B", "Tarea", "1 min")}
<p><b>1. Completa.</b> &nbsp; Mi papá {A("es", "min-width:16mm")} alto. · Mi mamá {A("tiene", "min-width:16mm")} el pelo corto. · Mi amigo {A("lleva", "min-width:16mm")} lentes.</p>
<p style="margin-top:2mm"><b>2. Describe a una persona que conoces. Escribe cuatro frases.</b></p>
<div class="wline"></div><div class="wline"></div><div class="wline"></div><div class="wline"></div>""",
    22, """<p>Próxima clase: empezar con <i>¡Hola! ¿Qué tal? ¿Cómo eres?</i> El alumno lee la descripción del ejercicio 2. En la Unidad 15: <i>Me gusta</i>.</p>""")

    b.extra("Transcripciones", f"""
{sub("14.1", "¿Cómo es? (lento y natural)")}
<p style="line-height:1.6">{"<br>".join(f"<b>{n}:</b> {t}" for n, t in SCRIPT)}</p>
{sub("14.2", "Rasgos y adjetivos")}
<p>{" · ".join(S142)}</p>
{sub("14.3", "Las frases")}
<p>{" · ".join(S143)}</p>""")
    return b.html()


if __name__ == "__main__":
    render(build, sys.argv[1] if len(sys.argv) > 1 else "A1 Esencial 14 - Como es")
