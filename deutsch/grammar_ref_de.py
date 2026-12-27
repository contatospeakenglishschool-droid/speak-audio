# Speak! Brücke (German A2+): Grammatik-Überblick pages, one function per topic, page(b) style
# (modelled on engine/grammar_ref.py of the English line). Each function adds one SB/TB page to a Book.


def _h(t):
    return f'<h4 style="color:#0f4a5a;margin:1.4mm 0 .5mm">{t}</h4>'


def _tbl(head, rows, size="8.8pt"):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table style="table-layout:fixed;margin-top:0;font-size:{size}"><tr>{th}</tr>{tr}</table>'


def _dont(items):
    return '<div class="box sand" style="margin-top:1.5mm"><h4>NICHT SAGEN</h4>' + " · ".join(f"<s>{a}</s> → {b}" for a, b in items) + "</div>"


def possessiv_und_vergangenheit(b):
    """A2 Brücke 01: Possessivartikel (all persons, Nominativ/Akkusativ) + Perfekt and war / hatte."""
    poss = _tbl(["Person", "der Vater / das Haus", "die Mutter / die Eltern", "Akkusativ: den Vater"],
                [["ich", "<b>mein</b>", "<b>meine</b>", "meinen"], ["du", "<b>dein</b>", "<b>deine</b>", "deinen"],
                 ["er / es", "<b>sein</b>", "<b>seine</b>", "seinen"], ["sie", "<b>ihr</b>", "<b>ihre</b>", "ihren"],
                 ["wir", "<b>unser</b>", "<b>unsere</b>", "unseren"], ["ihr", "<b>euer</b>", "<b>eure</b>", "euren"],
                 ["sie / Sie", "<b>ihr / Ihr</b>", "<b>ihre / Ihre</b>", "ihren / Ihren"]], "8.4pt")
    zeit = _tbl(["", "sein → war", "haben → hatte"],
                [["ich / er / sie", "war", "hatte"], ["du", "warst", "hattest"], ["wir / sie / Sie", "waren", "hatten"], ["ihr", "wart", "hattet"]], "8.4pt")
    perf = _tbl(["Perfekt", "Beispiel", "Partizip"],
                [["<b>haben</b> + Partizip", "Er <b>hat</b> jeden Abend <b>gekocht</b>.", "arbeiten → gearbeitet · wohnen → gewohnt"],
                 ["<b>sein</b> + Partizip (Weg von A nach B)", "Wir <b>sind</b> nach Hamburg <b>gezogen</b>.", "fahren → gefahren · kommen → gekommen"]], "8.4pt")
    b.page(f"""{b.sec("+", "Grammatik-Überblick: unser, euer · früher", "")}
<div class="box" style="margin-top:0"><h4>WOZU?</h4>Mit dem <b>Possessivartikel</b> sagst du, zu wem etwas gehört. Mit <b>Perfekt</b> und <b>war / hatte</b> sprichst du über früher.</div>
{_h("1. Wem gehört es?")}{poss}
<p class="small" style="margin:.8mm 0">Die Endung ist wie bei <b>ein</b>: ein Vater → unser Vater · eine Mutter → unser<b>e</b> Mutter · einen Vater → unser<b>en</b> Vater. Bei <b>euer</b> fällt ein <b>e</b> weg: eure Mutter, euren Vater.</p>
{_h("2. Früher: war und hatte (mit sein und haben)")}{zeit}
{_h("3. Früher: Perfekt (mit den anderen Verben)")}{perf}
<p class="small" style="margin:.8mm 0">Das Partizip steht am <b>Ende</b>: Sie <b>hat</b> dreißig Jahre in einer Schule <b>gearbeitet</b>.</p>
{_dont([("euere Mutter", "eure Mutter"), ("Unser Mutter", "Unsere Mutter"), ("Ich habe nach Hamburg gezogen", "Ich bin nach Hamburg gezogen"), ("Er hat gewesen Koch", "Er war Koch")])}""",
    14, """<p>Nur zum Nachschlagen. Aktiv üben: <b>unser, euer</b>.</p>""")
