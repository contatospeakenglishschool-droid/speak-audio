# Speak! grammar reference pages (extra SB/TB page at the end of a unit): page(b) adds the page to a Book.

_TIMELINE = """<svg viewBox="0 0 520 70" width="100%" height="17mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<line x1="20" y1="38" x2="500" y2="38" stroke="#77acb5" stroke-width="2"/>
<polygon points="500,38 490,33 490,43" fill="#77acb5"/>
<text x="20" y="62" font-size="11" fill="#7d858a">PAST</text><text x="440" y="62" font-size="11" fill="#7d858a">NOW</text>
<line x1="450" y1="22" x2="450" y2="54" stroke="#176074" stroke-width="2"/>
<circle cx="230" cy="38" r="7" fill="#176074"/><text x="200" y="18" font-size="11" fill="#176074" font-weight="700">action / experience</text>
<path d="M237 32 Q340 0 446 30" fill="none" stroke="#cbbca0" stroke-width="2.5" stroke-dasharray="5 4"/>
<text x="300" y="62" font-size="11" fill="#9a7b4f" font-weight="700">connection to now</text></svg>"""


def present_perfect(b):
    """One-page reference for the present perfect at A2 (units 07-09)."""
    b.page(f"""{b.sec("+", "Grammar reference: the present perfect", "")}
<div class="box" style="margin-top:0"><h4>WHAT IS IT?</h4>The present perfect is a <b>bridge between the past and now</b>. Something happened in the past, but we are thinking about it <b>now</b>: the result is important now, or it's part of our life experience. We don't say <i>when</i> it happened.
{_TIMELINE}</div>
<h4 style="color:#0f4a5a;margin:1.5mm 0 .5mm">1. FORM: have / has + past participle</h4>
<table style="table-layout:fixed;margin-top:0;font-size:8.8pt"><tr><th style="width:24mm"></th><th>I / you / we / they</th><th>he / she / it</th></tr>
<tr><td><b>positive</b></td><td>I <b>have</b> (I<b>'ve</b>) cut my finger.</td><td>She <b>has</b> (she<b>'s</b>) cut her finger.</td></tr>
<tr><td><b>negative</b></td><td>I <b>haven't</b> been to Florida.</td><td>He <b>hasn't</b> been to Florida.</td></tr>
<tr><td><b>question</b></td><td><b>Have</b> you ever ridden a horse?</td><td><b>Has</b> she ever ridden a horse?</td></tr>
<tr><td><b>short answers</b></td><td>Yes, I <b>have</b>. / No, I <b>haven't</b>.</td><td>Yes, she <b>has</b>. / No, she <b>hasn't</b>.</td></tr></table>
<p class="small" style="margin:.8mm 0"><b>Past participle:</b> regular verbs = <b>-ed</b>, like the past (climb → climbed → climbed). Irregular verbs have a third form: go → went → <b>gone</b> · see → saw → <b>seen</b> · do → did → <b>done</b> · break → broke → <b>broken</b>. Learn the three forms together!</p>
<h4 style="color:#0f4a5a;margin:1.5mm 0 .5mm">2. TWO USES AT THIS LEVEL</h4>
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.8pt"><b>A. Recent news with a result now</b> (Unit 07)<br>with <b>just</b> = a short time ago<br><i>I've just cut my finger.</i> (it's bleeding now)<br><i>She's just fallen off her bike.</i><br><i>What's happened?</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.8pt"><b>B. Life experiences</b> (Unit 08)<br>with <b>ever</b> (questions), <b>never</b>, <b>before</b>, <b>twice</b>, <b>many times</b><br><i>Have you ever swum with manatees?</i><br><i>I've never camped. I've been to Orlando twice.</i></div></div>
<h4 style="color:#0f4a5a;margin:1.5mm 0 .5mm">3. PRESENT PERFECT OR PAST SIMPLE?</h4>
<table style="table-layout:fixed;margin-top:0;font-size:8.8pt"><tr><th>present perfect: no finished time</th><th>past simple: a finished time</th></tr>
<tr><td>ever · never · just · before · twice · many times</td><td>yesterday · last year · in 2023 · two days ago · when I was twenty</td></tr>
<tr><td><i>I've ridden a horse.</i> (sometime in my life)</td><td><i>I rode a horse in Minas last summer.</i> (when? last summer)</td></tr></table>
<p class="small" style="margin:.8mm 0">A typical conversation <b>starts</b> with the present perfect and <b>continues</b> with the past simple: <i>Have you ever been to New York? — Yes, I have. — When did you go? — I went in 2022. It was amazing!</i></p>
<div class="two"><div class="box sand" style="margin-top:1mm"><h4>BEEN OR GONE?</h4><i>Carol has <b>been</b> to Miami.</i> (she went and came back)<br><i>Carol has <b>gone</b> to Miami.</i> (she's in Miami now)</div>
<div class="box sand" style="margin-top:1mm"><h4>DON'T SAY</h4><s>I have been in Florida last year.</s> → I <b>went</b> to Florida last year.<br><s>Have you ever went…?</s> → been · <s>Yes, I did.</s> → Yes, I <b>have</b>.</div></div>""",
    16, """<p>Use this page whenever the student hesitates between the present perfect and the past simple. Draw the timeline: the dot is the action, the dotted line connects it to now. The next units add more uses (<i>for / since, already / yet</i>). In American English the past simple is common with <i>just</i> (<i>I just ate</i>); both are correct.</p>""")


_TIMELINE2 = """<svg viewBox="0 0 520 70" width="100%" height="17mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<line x1="20" y1="38" x2="500" y2="38" stroke="#77acb5" stroke-width="2"/>
<polygon points="500,38 490,33 490,43" fill="#77acb5"/>
<text x="20" y="62" font-size="11" fill="#7d858a">PAST</text><text x="440" y="62" font-size="11" fill="#7d858a">NOW</text>
<line x1="450" y1="22" x2="450" y2="54" stroke="#176074" stroke-width="2"/>
<rect x="150" y="31" width="300" height="14" rx="3" fill="#cbbca0" opacity=".75"/>
<line x1="150" y1="20" x2="150" y2="54" stroke="#9a7b4f" stroke-width="2"/>
<text x="112" y="16" font-size="11" fill="#9a7b4f" font-weight="700">since 2015 (start)</text>
<text x="230" y="16" font-size="11" fill="#176074" font-weight="700">for eleven years (length) →</text>
<text x="168" y="62" font-size="11" fill="#9a7b4f">I've lived in Seattle… and I still live there</text></svg>"""


def present_perfect_for_since(b):
    """One-page reference: present perfect for unfinished situations + for / since + How long, with a recap of the three uses."""
    b.page(f"""{b.sec("+", "Grammar reference: present perfect with for and since", "")}
<div class="box" style="margin-top:0"><h4>A NEW USE: SITUATIONS THAT ARE NOT FINISHED</h4>We use the present perfect for something that <b>started in the past and is still true now</b>. Portuguese uses the present here, but English uses the present perfect.
{_TIMELINE2}</div>
<div class="two"><div><table style="table-layout:fixed;margin-top:0;font-size:8.8pt"><tr><th>finished (past simple)</th><th>not finished (present perfect)</th></tr>
<tr><td>I <b>lived</b> in Chicago for five years. (I don't live there now.)</td><td>I<b>'ve lived</b> in Seattle for eleven years. (I live there now.)</td></tr>
<tr><td>She <b>worked</b> at a bank. (not now)</td><td>She<b>'s worked</b> at the hospital since 2015. (still there)</td></tr></table></div>
<div><table style="table-layout:fixed;margin-top:0;font-size:8.8pt"><tr><th>for + a length of time</th><th>since + the start</th></tr>
<tr><td>for ten minutes · for two days · for six months · for eleven years · for ages · for a long time</td><td>since 9 o'clock · since Tuesday · since March · since 2015 · since I was a child · since college</td></tr></table></div></div>
<h4 style="color:#0f4a5a;margin:1.5mm 0 .5mm">QUESTIONS AND ANSWERS</h4>
<table style="table-layout:fixed;margin-top:0;font-size:8.8pt"><tr><td><b>How long have you</b> lived here? — I've lived here <b>for</b> three years. / <b>since</b> 2023.</td><td><b>How long has she</b> had her dog? — She's had him <b>for</b> two years.</td></tr>
<tr><td><b>How long have you known</b> Megan? — I've known her <b>since</b> college.</td><td>I <b>haven't seen</b> you <b>for</b> ages! (negative = the time without it)</td></tr></table>
<p class="small" style="margin:.8mm 0">State verbs (be, have, know, live, work) are very common in this use: <i>We've been married for eight years. I've known her since 2010.</i></p>
<h4 style="color:#0f4a5a;margin:1.5mm 0 .5mm">THE PRESENT PERFECT SO FAR: THREE USES</h4>
<table style="table-layout:fixed;margin-top:0;font-size:8.6pt"><tr><th>use</th><th>key words</th><th>example</th></tr>
<tr><td>A. recent news, result now (Unit 07)</td><td>just</td><td>I've just cut my finger.</td></tr>
<tr><td>B. life experiences (Unit 08)</td><td>ever · never · before · twice</td><td>Have you ever swum with manatees?</td></tr>
<tr><td>C. not finished: started in the past, true now (Unit 09)</td><td>for · since · How long…?</td><td>I've lived in Seattle for eleven years.</td></tr></table>
<div class="box sand" style="margin-top:1.5mm"><h4>DON'T SAY</h4><s>I live here since 2015.</s> → I<b>'ve lived</b> here since 2015. · <s>I know her for ten years.</s> → I<b>'ve known</b> her for ten years. · <s>since ten years</s> → <b>for</b> ten years · <s>for 2020</s> → <b>since</b> 2020 · <s>How long do you live here?</s> → How long <b>have you lived</b> here?</div>""",
    16, """<p>The most common Brazilian mistake: <i>I live here since…</i>. Draw the bar: it starts at <b>since</b>; its length is <b>for</b>. Convert: <i>since 2015 → for eleven years</i>.</p>""")


def present_perfect_already_yet(b):
    """One-page reference: already, yet, still (and just) with the present perfect, plus a recap of the four uses."""
    b.page(f"""{b.sec("+", "Grammar reference: already, yet, still and just", "")}
<div class="box" style="margin-top:0"><h4>WHAT ARE THEY FOR?</h4>When we check a list of things to do (a party, a trip, work), we use the present perfect with <b>already</b>, <b>yet</b>, <b>still</b> and <b>just</b>. They tell us if something is <b>done</b> or <b>not done</b>, and how we feel about it.</div>
<table style="table-layout:fixed;margin-top:1mm;font-size:8.8pt"><tr><th style="width:22mm">word</th><th>meaning</th><th>sentence type</th><th>position</th><th>example</th></tr>
<tr><td><b>already</b></td><td>done, maybe sooner than expected</td><td>positive (and surprised questions)</td><td>between <i>have</i> and the participle</td><td>We've <b>already</b> ordered the pizzas.</td></tr>
<tr><td><b>yet</b></td><td>not done, but we expect it</td><td>questions and negatives</td><td>at the end</td><td>Have you made the cake <b>yet</b>? · The pizzas haven't arrived <b>yet</b>.</td></tr>
<tr><td><b>still</b></td><td>not done, and it's a problem / a surprise</td><td>negatives</td><td>before <i>haven't / hasn't</i></td><td>I <b>still</b> haven't made the cake!</td></tr>
<tr><td><b>just</b></td><td>done a very short time ago</td><td>positive</td><td>between <i>have</i> and the participle</td><td>I've <b>just</b> cleaned the tables.</td></tr></table>
<h4 style="color:#0f4a5a;margin:1.5mm 0 .5mm">A TYPICAL CHECKLIST CONVERSATION</h4>
<div class="msg" style="max-width:none;padding:1.5mm 4mm;font-size:8.8pt;line-height:1.5"><b>A:</b> Have you invited the guests <b>yet</b>? <b>B:</b> Yes, I've <b>already</b> invited them. I sent the messages last week.<br><b>A:</b> And the cake? <b>B:</b> No, I haven't made it <b>yet</b>. / Oh no, I <b>still</b> haven't made it! <b>A:</b> Don't worry. I've <b>just</b> bought the eggs.</div>
<p class="small" style="margin:.8mm 0">Remember: with a finished time, use the past simple: <i>I invited them <b>two weeks ago</b>.</i> In American English you will also hear the past simple with these words (<i>Did you eat yet? I already ate.</i>); both are correct, but learn the present perfect first.</p>
<h4 style="color:#0f4a5a;margin:1.5mm 0 .5mm">THE PRESENT PERFECT: FOUR USES</h4>
<table style="table-layout:fixed;margin-top:0;font-size:8.6pt"><tr><th>use</th><th>key words</th><th>example</th></tr>
<tr><td>A. recent news, result now (Unit 07)</td><td>just</td><td>I've just cut my finger.</td></tr>
<tr><td>B. life experiences (Unit 08)</td><td>ever · never · before</td><td>Have you ever swum with manatees?</td></tr>
<tr><td>C. not finished, true now (Unit 09)</td><td>for · since · How long…?</td><td>I've lived here for eleven years.</td></tr>
<tr><td>D. checking what's done (Unit 11)</td><td>already · yet · still</td><td>Have you bought the present yet?</td></tr></table>
<div class="box sand" style="margin-top:1.5mm"><h4>DON'T SAY</h4><s>I haven't yet finished.</s> → I haven't finished <b>yet</b>. · <s>I already have done it.</s> → I'<b>ve already done</b> it. · <s>I still not have called.</s> → I <b>still haven't</b> called. · <s>Have you made it still?</s> → … <b>yet</b>? · <s>I've already sent it last week.</s> → I <b>sent</b> it last week.</div>""",
    16, """<p>Make a real checklist with the student (their week, a trip, a party) and ask <i>Have you… yet?</i> The student answers with <i>already / not… yet / still haven't</i>. Correct the word position first; meaning comes easily.</p>""")


# ---------- shared helpers for the A2 reference pages ----------
def _h(t):
    return f'<h4 style="color:#0f4a5a;margin:1.5mm 0 .5mm">{t}</h4>'


def _tbl(head, rows, size="8.8pt"):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table style="table-layout:fixed;margin-top:0;font-size:{size}"><tr>{th}</tr>{tr}</table>'


def _dont(items):
    return '<div class="box sand" style="margin-top:1.5mm"><h4>DON\'T SAY</h4>' + " · ".join(f"<s>{a}</s> → {b}" for a, b in items) + "</div>"


def questions_with_like(b):
    """Unit 01: four questions with like."""
    b.page(f"""{b.sec("+", "Grammar reference: four questions with like", "")}
<div class="box" style="margin-top:0"><h4>ONE WORD, FOUR QUESTIONS</h4><b>Like</b> can be a <b>preposition</b> (= similar to) or a <b>verb</b> (= enjoy). That's why English has four different questions with <i>like</i>. Each one asks for different information.</div>
{_tbl(["question", "it asks about…", "answer"], [
    ["<b>What's he like?</b>", "personality / character (preposition <i>like</i>)", "He's friendly, calm and a little lazy."],
    ["<b>What does he look like?</b>", "appearance (look + like)", "He's tall, with short brown hair. / He looks like his dad."],
    ["<b>What does he like (doing)?</b>", "preferences, hobbies (verb <i>like</i>)", "He likes playing ball. / He likes pizza."],
    ["<b>Would he like…?</b>", "a wish or an offer (would like = want, polite)", "Yes, he would. / He'd like a nap!"]])}
{_h("FORM")}
{_tbl(["", "personality", "appearance", "likes", "wishes"], [
    ["he / she / it", "What's she like?", "What does she look like?", "What does she like doing?", "Would she like a coffee?"],
    ["I / you / we / they", "What are they like?", "What do they look like?", "What do they like doing?", "Would you like to come?"]], "8.4pt")}
<p class="small" style="margin:.8mm 0">In the first two questions, <i>like</i> is a preposition, so it never changes: <i>What does she look <b>like</b>?</i> (not <i>likes</i>). After the verb <i>like</i>: <b>-ing</b> or <b>to</b> (<i>He likes playing / to play</i>). After <i>would like</i>: <b>to</b> + verb or a noun (<i>I'd like to go / I'd like a coffee</i>).</p>
{_h("DESCRIBING PEOPLE AND ANIMALS")}
{_tbl(["personality", "appearance", "colors and patterns"], [["friendly · calm · lazy · playful · shy · sociable · funny", "tall · short · slim · big · curly / straight hair · beard", "light / dark / bright / pale + color · spotted · striped · shiny"]])}
<div class="box" style="margin-top:1.5mm"><h4>SHORT ANSWERS</h4><i>Would you like a coffee?</i> → <b>Yes, I would. / Yes, please.</b> (not <i>Yes, I like</i>) · <i>Do you like coffee?</i> → <b>Yes, I do.</b></div>
{_dont([("How is he? (personality)", "<b>What's he like?</b>"), ("What does she looks like?", "What does she <b>look</b> like?"), ("He likes play.", "He likes <b>playing</b> / <b>to play</b>."), ("Would you like? — Yes, I like.", "<b>Yes, I would.</b>"), ("brown hairs", "brown <b>hair</b>")])}""",
    16, """<p><i>How is he?</i> asks about health. Practice the four questions with a real person or pet the student knows: you ask all four, then the student asks you.</p>""")


def verb_patterns(b):
    """Unit 02: verb + to, verb + -ing, verb + person + to."""
    b.page(f"""{b.sec("+", "Grammar reference: verb patterns", "")}
<div class="box" style="margin-top:0"><h4>WHAT COMES AFTER THE VERB?</h4>When two verbs are together, the <b>first verb</b> decides the form of the second: <b>to + verb</b>, <b>verb + -ing</b>, or <b>a person + to + verb</b>. There is no easy rule: learn the verb with its pattern, like a phrase.</div>
{_tbl(["verb + to", "verb + -ing", "verb + person + to"], [
    ["agree · decide · hope · learn · need · plan · promise · refuse · want · would like", "avoid · consider · dislike · don't mind · enjoy · finish · give up · keep · practice · recommend · stop · suggest · can't stand", "advise · allow · ask · invite · remind · teach · tell · want · warn"],
    ["<i>I need <b>to change</b> my password.</i>", "<i>Avoid <b>using</b> the same password.</i>", "<i>They warned <b>us to be</b> careful.</i>"]])}
{_h("BOTH ARE POSSIBLE")}
<p class="small" style="margin:.5mm 0"><b>like · love · hate · prefer · start · begin</b> + to or -ing, same meaning: <i>I like to cook / I like cooking.</i></p>
{_h("NEGATIVES AND PREPOSITIONS")}
{_tbl(["form", "example"], [
    ["verb + <b>not to</b>", "<i>Experts warn people <b>not to keep</b> the default password.</i>"],
    ["preposition + <b>-ing</b>", "<i>I'm interested <b>in learning</b>. Thanks <b>for helping</b>.</i>"],
    ["make / let + person + verb (no to)", "<i>My boss <b>let me leave</b> early. It <b>made me laugh</b>.</i>"]])}
<div class="box" style="margin-top:1.5mm"><h4>CAREFUL: SAME VERB, DIFFERENT MEANING</h4><b>stop + -ing</b> = not continue: <i>He stopped smoking.</i> · <b>stop + to</b> = stop in order to do something: <i>He stopped to buy coffee.</i><br><b>remember / forget + to</b> = a future duty: <i>Remember to call Mom!</i> · <b>remember + -ing</b> = a past memory: <i>I remember meeting her.</i></div>
{_dont([("I want that you help me.", "I want <b>you to help</b> me."), ("Avoid to use…", "Avoid <b>using</b>…"), ("I enjoy to cook.", "I enjoy <b>cooking</b>."), ("She suggested me to go.", "She suggested <b>going</b>."), ("I need change it.", "I need <b>to change</b> it.")])}""",
    16, """<p>Students should write new verbs in their notebook with the pattern: <i>avoid + -ing, want + (person) + to</i>. Quick drill: you say a verb, the student makes a true sentence.</p>""")


def action_state_verbs(b):
    """Unit 03: action and state verbs, sense verbs, simple vs continuous."""
    b.page(f"""{b.sec("+", "Grammar reference: action verbs and state verbs", "")}
<div class="box" style="margin-top:0"><h4>TWO KINDS OF VERBS</h4><b>Action verbs</b> describe things we <b>do</b> (walk, look at, touch): they can be continuous. <b>State verbs</b> describe things that just <b>are</b>: feelings, thoughts, senses, possession (love, know, hear, have). They are <b>not usually continuous</b>.</div>
{_tbl(["action verbs (simple or continuous)", "state verbs (usually simple)"], [
    ["walk · run · listen to · look at · touch · smell (a leaf) · taste (the soup) · take · talk", "<b>feelings:</b> love · like · hate · want · need · prefer<br><b>thinking:</b> know · understand · believe · remember · think (= opinion)<br><b>senses:</b> see · hear · smell / taste / feel / look / sound + adjective<br><b>possession:</b> have (= own) · belong"],
    ["<i>Right now we<b>'re walking</b> in the park.</i>", "<i>I <b>love</b> this place. I <b>hear</b> birds. I <b>understand</b>.</i>"]])}
{_h("SENSE VERBS: ACTION OR DESCRIPTION?")}
{_tbl(["action (continuous possible)", "description (simple + adjective)"], [
    ["I'm looking at the tree.", "It <b>looks</b> enormous."], ["I'm smelling the leaf.", "It <b>smells</b> fresh."],
    ["I'm tasting the soup.", "It <b>tastes</b> delicious."], ["I'm touching the bark.", "It <b>feels</b> rough."], ["I'm listening to the music.", "It <b>sounds</b> beautiful. · I <b>hear</b> it."]])}
<p class="small" style="margin:.8mm 0">After a sense verb, use an <b>adjective</b>, not an adverb: <i>It smells <b>good</b></i> (not <i>well</i>). With a noun, use <b>like</b>: <i>It smells <b>like</b> rain. She looks <b>like</b> her mother.</i></p>
{_h("PRESENT SIMPLE OR CONTINUOUS? (ACTION VERBS)")}
{_tbl(["present simple: routines, always true", "present continuous: now, around now"], [["<i>He <b>takes</b> visitors to the park every Saturday.</i>", "<i>Today we<b>'re walking</b> slowly.</i>"]])}
<div class="box" style="margin-top:1.5mm"><h4>TWO MEANINGS</h4><b>think</b>: <i>I think it's beautiful</i> (opinion) · <i>What are you thinking about?</i> (action). <b>have</b>: <i>She has a dog</i> (own) · <i>We're having lunch</i> (action: eat).</div>
{_dont([("I'm hearing a noise.", "I <b>hear</b> / <b>can hear</b> a noise."), ("The soup is tasting good.", "The soup <b>tastes</b> good."), ("It smells well.", "It smells <b>good</b>."), ("I'm understanding.", "I <b>understand</b>."), ("I feel the smell of coffee.", "I <b>can smell</b> coffee.")])}""",
    16, """<p>Test: can you say it with "right now, I am…" and it's something you choose to do? Then it's an action. Bring real objects (a lemon, a mug of coffee) and practice both forms.</p>""")


def word_prepositions(b):
    """Unit 04: adjective + preposition, noun + preposition."""
    b.page(f"""{b.sec("+", "Grammar reference: words + prepositions", "")}
<div class="box" style="margin-top:0"><h4>FIXED PAIRS</h4>Many adjectives and nouns are followed by a <b>fixed preposition</b>. The preposition is often different from Portuguese, so learn the word and the preposition together, like one phrase. After the preposition: a <b>noun</b>, a <b>pronoun</b> or <b>verb + -ing</b>.</div>
{_tbl(["adjective + preposition", "example"], [
    ["afraid <b>of</b> · scared <b>of</b> · tired <b>of</b> · proud <b>of</b>", "<i>I'm afraid of losing my phone.</i>"],
    ["worried <b>about</b> · excited <b>about</b> · happy <b>about</b>", "<i>She's worried about the test.</i>"],
    ["interested <b>in</b> · good <b>at</b> · bad <b>at</b>", "<i>He's interested in art. I'm good at cooking.</i>"],
    ["familiar <b>with</b> · bored <b>with</b> · in contact <b>with</b>", "<i>Are you familiar with this app?</i>"],
    ["responsible <b>for</b> · famous <b>for</b> · married <b>to</b> · different <b>from</b>", "<i>Who's responsible for the money?</i>"]])}
{_tbl(["noun + preposition", "example"], [
    ["the fear <b>of</b> · a photo <b>of</b>", "<i>the fear of being without your phone</i>"],
    ["an increase <b>in</b> · interest <b>in</b>", "<i>an increase in online shopping</i>"],
    ["a reason <b>for</b> · a need <b>for</b>", "<i>the reasons for the problem</i>"],
    ["a solution <b>to</b> · an answer <b>to</b>", "<i>a solution to the problem</i>"],
    ["separation <b>from</b> · a message <b>from</b>", "<i>separation from your phone</i>"]])}
{_h("VERBS + PREPOSITIONS (USEFUL TOO)")}
<p class="small" style="margin:.5mm 0">depend <b>on</b> · listen <b>to</b> · wait <b>for</b> · look <b>for</b> · think <b>about</b> · talk <b>to</b> someone <b>about</b> something · belong <b>to</b></p>
<div class="box" style="margin-top:1.5mm"><h4>STUDY TIP</h4>Make a diagram: one circle for each preposition (<b>of</b>, <b>about</b>, <b>in</b>, <b>with</b>, <b>for</b>, <b>to</b>), and write the words inside. Add new words when you find them in a text.</div>
{_dont([("worried with", "worried <b>about</b>"), ("married with", "married <b>to</b>"), ("different of", "different <b>from</b>"), ("good in", "good <b>at</b>"), ("depend of", "depend <b>on</b>"), ("tired of wait", "tired of <b>waiting</b>")])}""",
    16, """<p>Quick game: you say the word, the student says the preposition and a true sentence (<i>proud… of: I'm proud of my son</i>). Correct the Portuguese-style prepositions immediately.</p>""")


def parts_of_speech(b):
    """Unit 05: parts of speech, word families, classroom questions."""
    b.page(f"""{b.sec("+", "Grammar reference: parts of speech and word families", "")}
<div class="box" style="margin-top:0"><h4>WHY IT MATTERS</h4>Knowing the <b>part of speech</b> of a word tells you <b>where it goes</b> in a sentence and <b>how it changes</b>. A good dictionary always shows it: <b>humid</b> <i>adj.</i>, <b>humidity</b> <i>n.</i></div>
{_tbl(["part of speech", "job", "examples", "what to learn"], [
    ["<b>noun</b> <i>n.</i>", "a person, thing, place, idea", "cousin, receipt, beach, humidity", "countable or uncountable? plural?"],
    ["<b>verb</b> <i>v.</i>", "an action or a state", "spell, mean, go, know", "regular or irregular? (go – went – gone)"],
    ["<b>adjective</b> <i>adj.</i>", "describes a noun", "humid, terrible, silent", "comparative? (hotter, more humid)"],
    ["<b>adverb</b> <i>adv.</i>", "describes a verb or adjective", "slowly, really, always", "how? how often? position"],
    ["<b>pronoun</b> <i>pron.</i>", "replaces a noun", "she, her, it, them", "subject or object?"],
    ["<b>preposition</b> <i>prep.</i>", "connects a word to a noun", "at, on, from, next to", "time or place?"]], "8.5pt")}
{_h("WORD FAMILIES: USEFUL ENDINGS")}
{_tbl(["change", "endings", "examples"], [
    ["adjective → noun", "-ity · -ness", "humid → humidity · electric → electricity · happy → happiness"],
    ["verb → noun", "-tion · -sion · -ment", "inform → information · decide → decision · pronounce → pronunciation · move → movement"],
    ["adjective → adverb", "-ly", "careful → carefully · easy → easily (good → <b>well</b>!)"]], "8.4pt")}
{_h("CLASSROOM QUESTIONS")}
{_tbl(["you want to know…", "ask"], [
    ["a word / the meaning", "<b>How do you say</b> this in English? · <b>What does</b> humid <b>mean</b>?"], ["if it's correct / the part of speech", "<b>Can we say</b> this? · <b>What kind of word is it?</b>"],
    ["spelling, pronunciation, names", "<b>How do you spell / pronounce</b> it? · <b>What do you call</b> this?"]], "8.4pt")}
{_dont([("How do you call this?", "<b>What do you call</b> this?"), ("What means humid?", "What <b>does</b> humid <b>mean</b>?"), ("How you spell it?", "How <b>do you</b> spell it?"), ("I have a doubt.", "I have a <b>question</b>.")])}""",
    16, """<p>Encourage the student to write every new word with its part of speech and one example. Use the classroom questions in every class: don't answer questions asked in Portuguese structure; ask the student to rephrase.</p>""")


def being_nice(b):
    """Unit 06: functional language: praising, complimenting, congratulating."""
    b.page(f"""{b.sec("+", "Language reference: being nice in English", "")}
<div class="box" style="margin-top:0"><h4>FUNCTIONS</h4>Some phrases do a <b>job</b> in a conversation. The fixed part never changes; you only change the adjective or noun. Say them with <b>energy</b>: a flat <i>Well done</i> can sound sarcastic.</div>
{_tbl(["function", "when?", "phrases"], [
    ["<b>praising</b>", "someone's work, actions or choices", "Well done! · Good job! · Great work! · Keep up the good work! · I know you're good at… · I really like the… you chose."],
    ["<b>complimenting</b>", "how someone looks or what they have", "You look great today! · That color really suits you. · What a beautiful dress! · I love your… · Where did you get it?"],
    ["<b>congratulating</b>", "good news, achievements", "Congratulations on your new job! · Glad to hear it! · Good luck! · That's wonderful news!"]], "8.6pt")}
{_h("PATTERNS")}
{_tbl(["pattern", "example"], [
    ["What a + adjective + singular noun!", "<i>What a cute baby! What a nice boss!</i>"],
    ["What + adjective + plural / uncountable noun!", "<i>What beautiful eyes! What great hair!</i>"],
    ["Congratulations on + noun / -ing", "<i>Congratulations on the baby / on passing the test!</i>"],
    ], "8.4pt")}
{_h("RESPONDING POLITELY")}
{_tbl(["response", "use it to…"], [
    ["Thanks! · You're too kind.", "accept praise or a compliment"], ["It was a team effort.", "share the praise (modest)"],
    ["You too! · I'm glad you like it.", "return it / react to their feelings"], ["Actually, my sister gave it to me.", "explain where you got something"]], "8.4pt")}
{_dont([("Congratulations! (birthday)", "<b>Happy birthday!</b>"), ("Congratulations for…", "Congratulations <b>on</b>…"), ("That dress suits to you.", "That dress <b>suits you</b>."), ("You made a great job.", "You <b>did</b> a great job."), ("You're too much kind.", "You're <b>too kind</b>."), ("What a beautiful!", "What a beautiful <b>dress</b>!")])}""",
    16, """<p>Brazilians often reject compliments ("Oh, this old thing?"). In English, accepting with <i>Thanks!</i> is polite. Practice: compliment the student on something real and wait for a natural response.</p>""")


def friendly_emails(b):
    """Unit 12: informal email structure, phrases, informal vs formal."""
    b.page(f"""{b.sec("+", "Language reference: writing a friendly email", "")}
<div class="box" style="margin-top:0"><h4>SEVEN PARTS, ALWAYS IN THIS ORDER</h4>A friendly email to a friend, a cousin or a colleague you know well is <b>informal</b>: first names, contractions (<i>I'm, it's</i>) and set phrases. The set phrases must be exact: one small mistake changes the impression.</div>
{_tbl(["part", "job", "phrases"], [
    ["1 greeting", "say hello (first name + comma)", "Hi Paulo, · Hello Paulo, · Dear Paulo,"],
    ["2 opening", "connect with the last contact", "It's great to hear from you! · I hope you're doing well. · Thanks a lot for writing! · I'm sorry to hear that…"],
    ["3 reason for writing", "the main point (most important)", "I'm writing to tell you that… · I just wanted to ask you… · I wanted to let you know that…"],
    ["4 details / news", "plans, suggestions, news", "We could… · How about…? · Did I tell you that…? · Guess what?"],
    ["5 call to action", "what the reader should do next", "Let me know what you think. · Call me later. · Send me the details. · Tell me what you'd like to do."],
    ["6 closing", "finish the email", "Anyway, I have to go now. · I'm looking forward to seeing you. · I hope to hear from you soon."],
    ["7 sign-off", "say goodbye + your first name", "Love, Carol (family, close friends) · Take care, · Best wishes, · Cheers,"]], "8.4pt")}
{_h("INFORMAL OR FORMAL?")}
{_tbl(["", "friendly email", "formal email"], [
    ["greeting", "Hi Paulo,", "Dear Mr. Silva, / Dear Ms. Clark, (last name!)"],
    ["style", "contractions: I'm, it's, don't", "full forms: I am, it is, do not"],
    ["closing", "I'm looking forward to seeing you!", "I look forward to hearing from you."],
    ["sign-off", "Love, / Take care, / Cheers,", "Best regards, / Sincerely, + full name"]], "8.4pt")}
<p class="small" style="margin:.8mm 0"><b>Punctuation:</b> a comma after the greeting and the sign-off; start the first sentence with a capital letter. <b>looking forward to + -ing</b> (to is a preposition): <i>looking forward to <b>seeing</b> you</i>.</p>
{_dont([("Dear Mr. Paulo,", "Dear Paulo, / Dear Mr. Silva,"), ("Hello to David,", "Hello David,"), ("I'm writing to say about…", "I'm writing to <b>tell you about</b>…"), ("Waiting for your answer.", "I'm looking forward to hearing from you."), ("Kisses, / Att.", "Love, / Best regards,"), ("looking forward to see you", "looking forward to <b>seeing</b> you")])}""",
    16, """<p>Many Brazilians translate their Portuguese email habits (the abbreviation for "regards", "kisses", "waiting for your answer"). Show the seven parts as a checklist: the student checks their own email part by part before sending it.</p>""")


def zero_first_conditional(b):
    """Unit 13: zero and first conditionals (cause and effect, facts and predictions)."""
    b.page(f"""{b.sec("+", "Grammar reference: zero and first conditionals", "")}
<div class="box" style="margin-top:0"><h4>CAUSE AND EFFECT</h4>Conditional sentences have <b>two clauses</b> (a clause = a subject + a verb): a <b>cause / condition</b> and an <b>effect / result</b>. The <b>zero conditional</b> talks about facts that are always true. The <b>first conditional</b> talks about a <b>possible future</b> and its result.</div>
{_tbl(["", "zero conditional", "first conditional"], [
    ["use", "facts, science, things that always happen", "predictions: a real possibility in the future"],
    ["form", "<b>When / If</b> + present simple, present simple", "<b>If</b> + present simple, <b>will / won't</b> + verb"],
    ["examples", "<i>When ice <b>melts</b>, sea levels <b>rise</b>.</i><br><i>If you <b>heat</b> water to 100 °C, it <b>boils</b>.</i>", "<i>If we <b>protect</b> forests, the trees <b>will help</b> us.</i><br><i>If it <b>rains</b> tomorrow, I<b>'ll stay</b> home.</i>"]])}
{_h("CLAUSE ORDER AND COMMAS")}
{_tbl(["condition first: use a comma", "result first: no comma"], [["<i>If we don't change<b>,</b> temperatures will keep rising.</i>", "<i>Temperatures will keep rising if we don't change.</i>"], ["<i>When you turn off the lights<b>,</b> you use less energy.</i>", "<i>You use less energy when you turn off the lights.</i>"]])}
{_h("WHEN OR IF?")}
<p class="small" style="margin:.5mm 0"><b>when</b> = it will happen / it always happens: <i>When I get home, I'll call you.</i> · <b>if</b> = maybe it happens: <i>If I get the job, I'll call you.</i> Also <b>as</b> (= when, while something changes): <i>As the Earth gets hotter, storms get stronger.</i></p>
{_h("NEGATIVES AND QUESTIONS")}
{_tbl(["form", "example"], [
    ["if + don't / doesn't", "<i>If we <b>don't stop</b> burning coal, the problem <b>will get</b> worse.</i>"],
    ["won't in the result", "<i>If you take the bus, you <b>won't need</b> to park.</i>"],
    ["questions", "<i>What <b>will happen</b> if sea levels rise? · <b>Will</b> you come if it rains?</i>"],
    ["unless (= if not)", "<i>Things won't change <b>unless</b> we act.</i>"]])}
<div class="box" style="margin-top:1.5mm"><h4>NO WILL IN THE IF CLAUSE</h4>The <b>if</b> part uses the present simple even when we talk about the future: <i>If it <b>rains</b> tomorrow…</i> (not <i>If it will rain</i>).</div>
{_dont([("If it will rain, I'll stay home.", "If it <b>rains</b>, I'll stay home."), ("If we protect forests, the trees help us tomorrow.", "… the trees <b>will help</b> us."), ("When ice melt, sea levels rises.", "When ice <b>melts</b>, sea levels <b>rise</b>."), ("If I will have time, I call you.", "If I <b>have</b> time, I<b>'ll call</b> you.")])}""",
    16, """<p>Portuguese uses a special future form after "if" and "when", so students put <i>will</i> in the if clause. Drill the "hump" intonation: the condition goes up, the result comes down.</p>""")


def conjunctions(b):
    """Unit 14: conjunctions that join two clauses (and, but, so, because, although, while, if) and commas."""
    b.page(f"""{b.sec("+", "Grammar reference: conjunctions and commas", "")}
<div class="box" style="margin-top:0"><h4>JOINING TWO IDEAS</h4>A <b>clause</b> is a part of a sentence with a <b>subject + verb</b>. A <b>conjunction</b> joins two clauses and shows the relationship between the ideas: <b>adding</b> information, <b>contrast</b> (a different idea), or <b>cause and effect</b> (reason and result).</div>
{_tbl(["relationship", "conjunctions", "examples"], [
    ["adding", "<b>and</b>", "<i>Solar power works in many places<b>, and</b> it's much cheaper now.</i>"],
    ["contrast", "<b>but · although · while</b>", "<i>Fossil fuels will run out<b>, but</b> the sun's energy won't.</i><br><i>Wind turbines are cheap to operate <b>although</b> they can be noisy.</i><br><i>Fossil fuels cause climate change <b>while</b> renewable energy is cleaner.</i>"],
    ["cause → effect", "<b>because</b> (cause) · <b>so</b> (result) · <b>if</b> (condition)", "<i>Heat pumps are reliable <b>because</b> they rarely break down.</i><br><i>Solar panels are cheaper now<b>, so</b> many people install them.</i><br><i><b>If</b> the rivers get low<b>,</b> there isn't enough water.</i>"]])}
{_h("BECAUSE OR SO?")}
<p class="small" style="margin:.5mm 0"><b>because</b> + the reason: <i>I take the bus <b>because</b> it's cheaper.</i> · <b>so</b> + the result: <i>The bus is cheaper<b>, so</b> I take it.</i> Use one or the other, never both in the same sentence.</p>
{_h("COMMAS: A SIMPLE GUIDE")}
{_tbl(["conjunction", "in the middle", "at the start"], [
    ["<b>and · but · so</b>", "comma before it (usual): <i>It's an old idea<b>, but</b> it's reliable.</i>", "not at the start of a sentence in writing"],
    ["<b>because · although · while · if</b>", "no comma: <i>We need a mix <b>because</b> every type has problems.</i>", "comma after the first clause: <i><b>Because</b> every type has problems<b>,</b> we need a mix.</i>"]])}
<p class="small" style="margin:.8mm 0"><b>One subject, two verbs = one clause, no comma:</b> <i>Solar panels don't work at night and take up a lot of space.</i> · <b>Two subjects = two clauses:</b> <i>Solar panels don't work at night<b>, and</b> they take up a lot of space.</i></p>
<div class="box" style="margin-top:1.5mm"><h4>EVERY CLAUSE NEEDS A SUBJECT</h4>In English, the second clause needs its own subject: <i>Although solar power works in most places, <b>it</b> takes up a lot of space.</i> (not <i>…, takes up a lot of space</i>)</div>
{_dont([("Because it's cheap, so I use it.", "<b>Because</b> it's cheap, I use it. / It's cheap, <b>so</b> I use it."), ("Although they're noisy, but they're cheap.", "<b>Although</b> they're noisy, they're cheap."), ("Hydropower is reliable, because is old.", "Hydropower is reliable because <b>it</b> is old."), ("I like wind turbines. Because they're beautiful.", "I like wind turbines <b>because</b> they're beautiful.")])}""",
    16, """<p>Portuguese often drops the subject and can use two connectors together (a cause word plus a result word, or a contrast word plus "but"), so students write <i>Because… so…</i> and <i>Although… but…</i>. Show the three relationships with colors on the board: green = adding, red = contrast, blue = cause and effect.</p>""")


def sequencers(b):
    """Unit 15: sequencing words (first, second, then, next, finally, last) and at first / but then / at last."""
    b.page(f"""{b.sec("+", "Grammar reference: first, then, at first, at last", "")}
<div class="box" style="margin-top:0"><h4>ORGANIZING WHAT YOU SAY</h4><b>Sequencers</b> put ideas in order. They help the listener follow a list, a story, a recipe or an opinion. We usually put them at the <b>start</b> of the sentence, with a <b>comma</b>.</div>
{_tbl(["position", "words", "examples"], [
    ["start", "<b>First, · Firstly,</b>", "<i><b>First,</b> there's no meat in any of the burgers.</i>"],
    ["middle", "<b>Second, · Secondly, · Then, · Next, · After that,</b>", "<i><b>Second,</b> the buns are made with cricket flour. <b>Then,</b> there are no potato fries.</i>"],
    ["end", "<b>Finally, · Lastly, · The last thing is…</b>", "<i><b>Finally,</b> the shake is made with oat milk.</i>"]])}
<p class="small" style="margin:.8mm 0"><b>first, second, third, last</b> can also go before a noun: <i>the <b>first</b> burger · the <b>third</b> thing we ordered · the <b>last</b> strange thing</i>. Don't use <i>firstly / secondly / thirdly</i> before a noun.</p>
{_h("A CHANGE OF FEELING: AT FIRST … BUT THEN …")}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.8pt"><b>at first</b> = in the beginning (my first feeling)<br><b>but then</b> = my feeling changed<br><i><b>At first,</b> you didn't want to try it, <b>but then</b> you tasted mine and loved it!</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.8pt"><b>at last</b> = finally, after a long wait (happy!)<br><i><b>At last,</b> something different!</i><br><i>The pizza is here. <b>At last!</b></i></div></div>
{_tbl(["don't mix them up", "meaning", "example"], [
    ["<b>first</b> vs <b>at first</b>", "number 1 in a list · my feeling in the beginning", "<i>First, we ordered burgers.</i> · <i>At first, I didn't like it.</i>"],
    ["<b>finally / lastly</b> vs <b>at last</b>", "the last item · after a long wait", "<i>Finally, we had a shake.</i> · <i>We waited an hour. At last!</i>"],
    ["<b>then</b> vs <b>than</b>", "next (time) · in comparisons", "<i>Then we had fries.</i> · <i>The fries were better than the burger.</i>"]])}
{_h("DESCRIBING FOOD: MADE WITH / FROM / OF")}
<p class="small" style="margin:.5mm 0"><b>made with</b> + an ingredient: <i>The shake is made with oat milk.</i> · <b>made from</b> + what it was before: <i>The fries are made from sweet potatoes.</i> · <b>made of</b> + a material: <i>The bags are made of recycled paper.</i></p>
{_dont([("Firstly burger was dry.", "<b>The first</b> burger was dry. / <b>First,</b> the burger was dry."), ("At first, we ordered fries. Second, …", "<b>First,</b> we ordered fries."), ("We waited an hour. Finally!", "… <b>At last!</b>"), ("It's bigger then the other one.", "bigger <b>than</b>")])}""",
    16, """<p>Students mix up <i>first / at first</i> and <i>finally / at last</i>. Mime it: count on your fingers for <i>first, second, then</i>; an unhappy face that turns happy for <i>at first … but then</i>; look at your watch and sigh for <i>at last</i>.</p>""")


def defining_relative_clauses(b):
    """Unit 16: defining relative clauses with who, which, that, where; leaving out the object pronoun."""
    b.page(f"""{b.sec("+", "Grammar reference: who, which, that, where", "")}
<div class="box" style="margin-top:0"><h4>WHAT IS A RELATIVE CLAUSE?</h4>A <b>defining relative clause</b> gives information that we <b>need</b> to know which person, thing or place we mean. It starts with <b>who, which, that</b> or <b>where</b> and has a verb. We use it a lot to <b>define</b> or explain things: <i>A thrift store is a store <b>where you can buy second-hand clothes</b>.</i></div>
{_tbl(["pronoun", "for…", "examples"], [
    ["<b>who</b> (or <b>that</b>)", "people", "<i>Grace is a designer <b>who</b> makes jackets out of old jeans.</i>"],
    ["<b>that</b> (or <b>which</b>)", "things, animals", "<i>Denim is a material <b>that</b> lasts for years.</i> (<i>that</i> is more common in American English)"],
    ["<b>where</b>", "places (= in that place)", "<i>She has a studio <b>where</b> she makes bags.</i>"]])}
{_h("TWO SENTENCES → ONE")}
{_tbl(["two sentences", "one sentence"], [
    ["Grace is a designer. <s>She</s> makes jackets.", "Grace is a designer <b>who</b> makes jackets."],
    ["She uses materials. <s>The materials</s> don't damage the environment.", "She uses materials <b>that</b> don't damage the environment."],
    ["She has a studio in Chicago. She makes bags <s>there</s>.", "She has a studio in Chicago <b>where</b> she makes bags."]])}
<p class="small" style="margin:.8mm 0">The pronoun <b>replaces</b> a word: don't repeat it. <i>The jeans that people throw away <s>them</s></i>. No comma before a defining relative clause.</p>
{_h("WHEN CAN WE LEAVE OUT WHO / WHICH / THAT?")}
<div class="two"><div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.8pt"><b>Subject: keep it</b> (a verb comes next)<br><i>Grace is a designer <b>who makes</b> jackets.</i><br><i>It's something <b>that keeps</b> you warm.</i></div>
<div class="msg" style="max-width:none;padding:1.5mm 3mm;font-size:8.8pt"><b>Object: you can leave it out</b> (a person/subject comes next)<br><i>the clothes (<b>that</b>) <b>we</b> don't wear</i><br><i>It's something (<b>that</b>) <b>you</b> wear on your feet.</i></div></div>
<div class="box" style="margin-top:1.5mm"><h4>DEFINITIONS GAME</h4><i>It's a person who… · It's something that / something you… · It's a place where…</i> → <i>It's a place where you buy clothes.</i> (a store)</div>
{_dont([("The dress that I bought it is small.", "The dress (that) I bought is small."), ("She's the designer which makes bags.", "… the designer <b>who</b> makes bags."), ("It's the store what I buy jeans.", "It's the store <b>where</b> I buy jeans."), ("A thrift store is a place that you can buy cheap clothes.", "… a place <b>where</b> you can buy…")])}""",
    16, """<p>Portuguese uses one word for all of these, so students say <i>the person which</i> or <i>the store what</i>, and they repeat the object (<i>the dress that I bought it</i>). Practice the definitions game: it uses all three pronouns naturally.</p>""")


def phone_calls(b):
    """Unit 17 (functional): phone call routines, informal and formal, phrasal verbs, voicemail, numbers."""
    b.page(f"""{b.sec("+", "Language reference: phone calls", "")}
<div class="box" style="margin-top:0"><h4>PHONE ROUTINES</h4>Phone calls follow the same steps every time. Choose the <b>style</b>: <b>informal</b> with friends and family, <b>formal</b> with businesses and people you don't know. Phrases with ↔ work in both.</div>
{_tbl(["step", "informal", "formal"], [
    ["answer the phone", "Hello? · Hi! · Tom's phone.", "Hello, Lakeview Hotel. Linda speaking. How can I help you?"],
    ["ask for someone", "Is Tom there?", "Could I speak to Mr. Bennett, please?"],
    ["say who you are", "It's Kate. · This is Kate.", "It's Kate Miller, from Sweet Kate Bakery. ↔"],
    ["ask who is calling", "Who's this?", "Who's calling, please?"],
    ["ask someone to wait", "Hang on a minute.", "Please hold on a moment."],
    ["connect the call", "I'll get him.", "I'll put you through."],
    ["the person isn't there", "Sorry, he can't come to the phone. · He isn't here.", "I'm afraid Mr. Bennett isn't available."],
    ["messages", "Can you tell him (that) I called? · I'll pass that on.", "I'd like to leave a message, please. · I'll make sure he gets the message."],
    ["check and repeat", "Did you get that? · Sorry, can you speak up?", "Would you like me to say that again? · Could you say that again, please?"]], "8.4pt")}
{_h("PHRASAL VERBS FOR PHONES")}
<p class="small" style="margin:.5mm 0"><b>pick up</b> = answer · <b>hang up</b> = end the call · <b>hang up on someone</b> = end the call angrily · <b>speak up</b> = speak more loudly · <b>break up</b> = your voice is on and off · <b>get through (to)</b> = make contact · <b>put through</b> = connect · <b>hang on / hold on</b> = wait · <b>call back</b> = call again later</p>
<div class="two"><div class="box" style="margin-top:1mm"><h4>A VOICEMAIL IN 5 STEPS</h4>1 <i>Hi, Tom! It's Paulo here.</i> 2 <i>I'm calling to tell you that…</i> 3 details (time, place, number) 4 <i>Can you text me to confirm?</i> 5 <i>See you later! / Talk soon!</i></div>
<div class="box" style="margin-top:1mm"><h4>SAYING NUMBERS</h4>Say phone and order numbers one digit at a time: <i>4-7-2-9-1</i> = four, seven, two, nine, one. 0 = <i>oh</i> or <i>zero</i>. Repeat the number to check.</div></div>
{_dont([("Who is speaking?", "Who's <b>calling</b>, please? / Who's this?"), ("I'm Kate. (on the phone)", "<b>It's</b> Kate. / <b>This is</b> Kate."), ("Wait a moment. (formal)", "Please <b>hold on</b> a moment."), ("Can you talk more high?", "Can you <b>speak up</b>?")])}""",
    16, """<p>Brazilian students translate the Portuguese question word for word as <i>Who is speaking?</i> and say <i>I'm Kate</i> on the phone; in English we say <i>It's Kate / This is Kate</i>. Practice the calls back to back, like a real call.</p>""")


def so_neither(b):
    """Unit 18: agreeing and disagreeing with so / neither + auxiliary, me too / me neither."""
    b.page(f"""{b.sec("+", "Grammar reference: so am I, neither do I", "")}
<div class="box" style="margin-top:0"><h4>SAYING YOU HAVE SOMETHING IN COMMON</h4>To agree, we <b>don't repeat the main verb</b>. We use <b>so</b> (after a positive sentence) or <b>neither</b> (after a negative sentence) + the <b>auxiliary</b> + the subject. Informal and easy: <b>Me too · Me neither</b>.</div>
{_tbl(["the first sentence", "agree: positive", "agree: negative"], [
    ["be (am / is / are)", "<i>I'm hungry.</i> → <b>So am I.</b>", "<i>I'm not tired.</i> → <b>Neither am I.</b>"],
    ["present simple", "<i>I like comedies.</i> → <b>So do I.</b><br><i>Tom likes pizza.</i> → <b>So does Paulo.</b>", "<i>I don't like fast food.</i> → <b>Neither do I.</b>"],
    ["past simple", "<i>I loved it.</i> → <b>So did I.</b>", "<i>I didn't like the movie.</i> → <b>Neither did I.</b>"],
    ["can / will / should", "<i>I can swim.</i> → <b>So can I.</b>", "<i>I won't go.</i> → <b>Neither will I.</b>"],
    ["present perfect", "<i>I've been to Miami.</i> → <b>So have I.</b>", "<i>I haven't tried it.</i> → <b>Neither have I.</b>"],
    ["any sentence (informal)", "<b>Me too.</b>", "<b>Me neither.</b>"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>Word order:</b> so / neither + <b>auxiliary + subject</b>: <i>So <b>do I</b></i> (not <s>So I do</s>) · <i>Neither <b>did Kate</b></i>. <b>Same tense</b> as the first sentence: <i>I went</i> → <i>So <b>did</b> I</i>.</p>
{_h("DISAGREEING")}
{_tbl(["the first sentence", "disagree", "polite"], [
    ["<i>I like that actor.</i>", "<b>I don't.</b>", "<i>Really? Sorry, but I don't.</i>"],
    ["<i>I'm not hungry.</i>", "<b>I am.</b>", "<i>Oh, I am!</i>"],
    ["<i>I haven't been to New York.</i>", "<b>I have.</b>", "<i>I have! It's amazing.</i>"],
    ["<i>I can't cook.</i>", "<b>I can.</b>", "<i>Really? I can.</i>"]])}
<div class="box" style="margin-top:1.5mm"><h4>NEITHER: TWO PRONUNCIATIONS</h4><b>neither</b> = /ˈniːðər/ (NEE-ther) or /ˈnaɪðər/ (NIGH-ther). Both are correct in American English. In very informal American English you'll also hear <i>Me either</i>.</div>
{_dont([("I don't like fast food. – Me too.", "<b>Me neither.</b> / <b>Neither do I.</b>"), ("I like pizza. – So I do.", "<b>So do I.</b>"), ("I'm hungry. – So do I.", "<b>So am I.</b> (be → am)"), ("I didn't go. – Neither I.", "<b>Neither did I.</b>")])}""",
    16, """<p>Portuguese has no auxiliary in short answers, so students say <i>Me too</i> after negative sentences. Quick drill: say true sentences about yourself; the student answers fast (<i>So do I · Neither am I · I don't</i>).</p>""")


def past_simple_review(b):
    """Unit 19: past simple review: regular -ed (spelling and three sounds), irregular verbs, did questions and negatives."""
    b.page(f"""{b.sec("+", "Grammar reference: the past simple (review)", "")}
<div class="box" style="margin-top:0"><h4>FINISHED ACTIONS IN THE PAST</h4>We use the past simple for finished actions and events, often with a <b>time reference</b>: <i>in 1956 · last year · two days ago · when she was 16 · after high school</i>. It's the tense of biographies and stories.</div>
{_tbl(["", "form", "examples"], [
    ["positive", "verb + <b>-ed</b> or irregular form (all persons)", "<i>Grace <b>moved</b> to New York. She <b>met</b> the prince in 1955.</i>"],
    ["negative", "<b>didn't</b> + base verb", "<i>She <b>didn't make</b> any more movies.</i> (not <s>didn't made</s>)"],
    ["question", "<b>Did</b> + subject + base verb", "<i><b>Did</b> she <b>win</b> an Oscar? When <b>did</b> they <b>get</b> married?</i>"],
    ["short answer", "Yes, … did. / No, … didn't.", "<i>Yes, she <b>did</b>. / No, she <b>didn't</b>.</i>"],
    ["be", "was / were · wasn't / weren't", "<i>Her family <b>was</b> rich. They <b>were</b> happy. <b>Was</b> she American?</i>"]], "8.6pt")}
{_h("REGULAR VERBS: SPELLING")}
<p class="small" style="margin:.5mm 0">most verbs + <b>-ed</b>: work → worked · ends in <b>-e</b> + <b>-d</b>: move → moved · consonant + <b>y</b> → <b>-ied</b>: study → studied (but play → played) · short verb, one vowel + one consonant → double: stop → stopped, plan → planned</p>
{_h("REGULAR VERBS: THREE SOUNDS")}
{_tbl(["/t/", "/d/", "/ɪd/ (an extra syllable)"], [
    ["after p, k, s, sh, ch, f: <i>helped, worked, announced, watched</i>", "after other sounds: <i>moved, followed, called, studied, married</i>", "only after <b>t</b> or <b>d</b>: <i>wanted, started, visited, decided</i>"]])}
{_h("COMMON IRREGULAR VERBS")}
<p class="small" style="margin:.5mm 0">be → was/were · become → became · begin → began · feel → felt · get → got · give → gave · go → went · have → had · make → made · meet → met · speak → spoke · take → took · win → won · write → wrote</p>
{_dont([("Did she won an Oscar?", "Did she <b>win</b>…?"), ("She didn't made movies.", "She didn't <b>make</b>…"), ("They work-ED together. (2 syllables)", "worked = one syllable /wɜːrkt/"), ("When they got married?", "When <b>did</b> they <b>get</b> married?")])}""",
    16, """<p>Brazilian students often pronounce every <i>-ed</i> as an extra syllable (<i>work-ed, watch-ed</i>). The extra syllable is only after <b>t</b> or <b>d</b>. In questions with <i>did</i>, the main verb goes back to the base form.</p>""")


_TIMELINE_PC = """<svg viewBox="0 0 520 64" width="100%" height="15mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<line x1="20" y1="34" x2="500" y2="34" stroke="#77acb5" stroke-width="2"/>
<polygon points="500,34 490,29 490,39" fill="#77acb5"/>
<text x="20" y="58" font-size="11" fill="#7d858a">PAST</text><text x="460" y="58" font-size="11" fill="#7d858a">NOW</text>
<path d="M110 34 Q170 14 230 34 Q290 54 350 34" fill="none" stroke="#cbbca0" stroke-width="3" stroke-dasharray="6 4"/>
<text x="120" y="12" font-size="11" fill="#9a7b4f" font-weight="700">was sleeping (long action, in progress)</text>
<line x1="245" y1="20" x2="245" y2="48" stroke="#176074" stroke-width="3"/>
<text x="252" y="58" font-size="11" fill="#176074" font-weight="700">passed (short action)</text></svg>"""


def past_continuous(b):
    """Unit 21: past continuous, and past continuous + past simple (while / when)."""
    b.page(f"""{b.sec("+", "Grammar reference: the past continuous", "")}
<div class="box" style="margin-top:0"><h4>AN ACTION IN PROGRESS IN THE PAST</h4>The past continuous describes an action that was <b>in progress</b> at a moment in the past. It often sets the scene at the start of a story; the past simple tells the events, one after the other.
{_TIMELINE_PC}
<p class="small" style="margin:0"><i>While the hare <b>was sleeping</b>, the tortoise <b>passed</b> him.</i></p></div>
{_h("1. FORM: was / were + verb-ing")}
{_tbl(["", "I / he / she / it", "you / we / they"], [
    ["<b>positive</b>", "The hare <b>was watching</b> the tortoise.", "The ants <b>were working</b>."],
    ["<b>negative</b>", "He <b>wasn't listening</b>.", "They <b>weren't playing</b>."],
    ["<b>question</b>", "<b>Was</b> he <b>sleeping</b>?", "What <b>were</b> you <b>doing</b>?"],
    ["<b>short answers</b>", "Yes, he <b>was</b>. / No, he <b>wasn't</b>.", "Yes, they <b>were</b>. / No, they <b>weren't</b>."]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>-ing spelling:</b> work → working · take → taking (no <b>e</b>) · run → running, sit → sitting (double) · lie → lying</p>
{_h("2. PAST SIMPLE OR PAST CONTINUOUS?")}
{_tbl(["past simple: finished actions, events in order", "past continuous: a longer action in progress, the background"], [
    ["<i>The hare <b>looked</b> back. He <b>didn't see</b> the tortoise, so he <b>decided</b> to rest.</i>", "<i>One day, a hare <b>was watching</b> a tortoise. He <b>was laughing</b>.</i>"],
    ["<b>when</b> + short action: <i>I was cooking <b>when</b> the phone rang.</i>", "<b>while</b> + long action: <i><b>While</b> I was cooking, the phone rang.</i>"]], "8.6pt")}
{_h("3. STATE VERBS: NO -ING")}
<p class="small" style="margin:.5mm 0">Verbs for thoughts, feelings and senses don't usually take <b>-ing</b>: <b>know, think</b> (= believe), <b>believe, want, like, love, see, hear, need</b>. <i>The hare <b>thought</b> it was funny.</i> (not <s>was thinking</s>) · <i>He <b>didn't see</b> the tortoise.</i> (not <s>wasn't seeing</s>)</p>
{_dont([("I was knowing the answer.", "I <b>knew</b> the answer."), ("I was cooking when the phone was ringing.", "…when the phone <b>rang</b>."), ("They was working.", "They <b>were</b> working."), ("What you were doing?", "What <b>were you</b> doing?")])}""",
    16, """<p>Draw the timeline: the wavy line is the long action, the short line is the event that interrupts it. In natural speech <i>was</i> and <i>were</i> are weak (/wəz/, /wər/), but strong in short answers: <i>Yes, I was.</i></p>""")


_TIMELINE_UT = """<svg viewBox="0 0 520 64" width="100%" height="15mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<line x1="20" y1="34" x2="500" y2="34" stroke="#77acb5" stroke-width="2"/>
<polygon points="500,34 490,29 490,39" fill="#77acb5"/>
<text x="20" y="58" font-size="11" fill="#7d858a">PAST</text><text x="460" y="58" font-size="11" fill="#7d858a">NOW</text>
<g fill="#cbbca0"><circle cx="70" cy="34" r="5"/><circle cx="110" cy="34" r="5"/><circle cx="150" cy="34" r="5"/><circle cx="190" cy="34" r="5"/><circle cx="230" cy="34" r="5"/><circle cx="270" cy="34" r="5"/></g>
<text x="60" y="14" font-size="11" fill="#9a7b4f" font-weight="700">used to watch TV every evening (a habit then)</text>
<line x1="320" y1="20" x2="320" y2="48" stroke="#176074" stroke-width="2" stroke-dasharray="3 3"/>
<text x="330" y="58" font-size="11" fill="#7d858a">Pepper arrives</text>
<text x="360" y="14" font-size="11" fill="#176074" font-weight="700">now: walks every day</text></svg>"""


def used_to(b):
    """A2 Unit 22: used to / didn't use to for past habits and states."""
    b.page(f"""{b.sec("+", "Grammar reference: used to", "")}
<div class="box" style="margin-top:0"><h4>THINGS THAT WERE TRUE BEFORE, BUT NOT NOW</h4><b>used to + verb</b> talks about <b>habits</b> (repeated actions) and <b>states</b> in the past that are different now. It is great for comparing <b>then</b> and <b>now</b>.
{_TIMELINE_UT}
<p class="small" style="margin:0"><i>I <b>used to watch</b> TV every evening. Now I go out for walks with Pepper.</i></p></div>
{_h("1. FORM: the same for all persons")}
{_tbl(["", "example", "remember"], [
    ["<b>positive</b>", "I / She / They <b>used to</b> work all day.", "<b>used</b> with <b>-d</b>"],
    ["<b>negative</b>", "I <b>didn't use to</b> know my neighbors.", "<b>didn't</b> + <b>use</b> (no -d)"],
    ["<b>yes/no question</b>", "<b>Did</b> you <b>use to</b> have a pet?", "<b>did</b> + <b>use</b> (no -d)"],
    ["<b>short answers</b>", "Yes, I <b>did</b>. / No, I <b>didn't</b>.", "not <s>Yes, I used.</s>"],
    ["<b>wh- question</b>", "What kind of dogs <b>did</b> she <b>use to</b> have?", "wh- + did + subject + use to"]], "8.6pt")}
{_h("2. HABITS AND STATES")}
{_tbl(["habits: repeated actions", "states: be, have, know, like, live, think"], [
    ["<i>She <b>used to</b> walk her dogs twice a day.</i>", "<i>I <b>used to</b> be so stressed.</i>"],
    ["<i>We <b>used to</b> go to the beach every summer.</i>", "<i>They <b>used to</b> have a cat.</i>"]], "8.6pt")}
{_h("3. USED TO OR PAST SIMPLE?")}
{_tbl(["used to: repeated or for a long time, and different now", "past simple: one time, or a fixed number of times"], [
    ["<i>I <b>used to</b> visit my grandmother on Sundays.</i>", "<i>I <b>visited</b> my grandmother last Sunday.</i>"],
    ["<i>He <b>used to</b> live in Recife.</i>", "<i>He <b>lived</b> in Recife for ten years.</i> (also OK)"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>Now = present simple + usually:</b> <i>I <b>usually</b> get up at six.</i> (not <s>I use to get up at six</s>). <b>used to</b> is only for the past.<br><b>Pronunciation:</b> <i>used to</i> = /ˈjuːstə/ (like <i>yoost-tuh</i>). <i>I <b>used</b> a map</i> (= utilized) = /juːzd/.</p>
{_dont([("I use to live in Recife.", "I <b>used</b> to live in Recife."), ("I didn't used to like coffee.", "I didn't <b>use</b> to like coffee."), ("I use to get up at six. (now)", "I <b>usually</b> get up at six."), ("I used to go to Paris last year.", "I <b>went</b> to Paris last year.")])}""",
    22, """<p>In Portuguese, one verb works for past and present habits, so Brazilians often use <i>use to</i> for the present too. Contrast: <i>I used to drink soda. Now I usually drink water.</i> In fast speech the <i>-d</i> of <i>used</i> disappears, which is why students write <i>use to</i> in positive sentences.</p>""")


def second_conditional(b):
    """A2 Unit 23: second conditional (unreal or unlikely present/future), compared with zero and first."""
    b.page(f"""{b.sec("+", "Grammar reference: the second conditional", "")}
<div class="box" style="margin-top:0"><h4>IMAGINING A DIFFERENT REALITY</h4>The <b>second conditional</b> talks about situations in the <b>present or future</b> that are <b>not real</b> or <b>not likely</b>. We use a past form after <b>if</b>, but the meaning is <b>not past</b>.<br>
<span class="small"><b>Reality:</b> <i>I don't have much free time, so I don't go to many games.</i> → <b>Imagined:</b> <i>If I <b>had</b> more free time, I<b>'d go</b> to every home game.</i></span></div>
{_h("1. FORM")}
{_tbl(["condition (if clause)", "result"], [
    ["<b>If</b> + past simple<br><i>If the tickets <b>were</b> cheaper,</i>", "<b>would / wouldn't</b> + verb<br><i>more families <b>would go</b>.</i>"],
    ["<i>If I <b>had</b> more money,</i>", "<i>I<b>'d buy</b> a season ticket.</i> ('d = would)"],
    ["<i>If they <b>didn't train</b>,</i>", "<i>they <b>wouldn't win</b>.</i>"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>Question:</b> <i>What <b>would</b> you <b>do</b> if you <b>won</b> the lottery?</i> · <b>Short answers:</b> <i>Yes, I <b>would</b>. / No, I <b>wouldn't</b>.</i><br>
<b>Order:</b> <i>If I had time, I'd go.</i> = <i>I'd go if I had time.</i> (comma only when <b>if</b> comes first)<br>
<b>be:</b> <i>If I / he / she / it <b>were</b>…</i> is correct in all English; <i>was</i> is common in conversation. Advice: <i>If I <b>were</b> you, I'd…</i></p>
{_h("2. ZERO, FIRST OR SECOND?")}
{_tbl(["", "form", "example", "meaning"], [
    ["<b>zero</b>", "if + present, present", "<i>If you heat ice, it melts.</i>", "always true"],
    ["<b>first</b>", "if + present, will", "<i>If we win on Sunday, we'll celebrate.</i>", "real, possible"],
    ["<b>second</b>", "if + past, would", "<i>If we won every game, it wouldn't be special.</i>", "imagined, unlikely"]], "8.4pt")}
{_h("3. FROM REALITY TO IMAGINATION")}
<p class="small" style="margin:.5mm 0">Change the tense and, very often, positive ↔ negative: <i>He <b>doesn't like</b> training, so he <b>isn't</b> fit.</i> → <i>If he <b>liked</b> training, he<b>'d be</b> fit.</i></p>
{_dont([("If I would have money, I would travel.", "If I <b>had</b> money, I'd travel."), ("If I had time, I will go.", "…I <b>would</b> go."), ("If I won, I travel the world.", "…I <b>would travel</b>…"), ("I would be happy if they would win.", "…if they <b>won</b>.")])}""",
    20, """<p>The key Brazilian error is <i>would</i> in the if clause. Use the hump intonation: rising on the condition, falling on the result. In speech, <i>I'd</i> /aɪd/ and <i>I'll</i> /aɪl/ are easy to confuse; drill both.</p>""")


def story_writing(b):
    """A2 Unit 24 (writing lesson): language reference for writing a story: four areas, direct speech, linkers, A2 checklist."""
    b.page(f"""{b.sec("+", "Language reference: writing a story", "")}
<div class="box" style="margin-top:0"><h4>WHAT MAKES A GOOD STORY?</h4>Teachers and exams (for example, Cambridge B1 Preliminary) look at <b>four areas</b>: <b>1. the task</b> (follow the instructions: first sentence, topic, number of words), <b>2. the reader</b> (keep them interested until the end), <b>3. organization</b> (a clear order and paragraphs) and <b>4. language</b> (a good range of grammar and vocabulary, few mistakes with easy language).</div>
{_h("1. DIRECT SPEECH: American punctuation")}
{_tbl(["rule", "example"], [
    ["double quotation marks \" \" around the exact words", "<i><b>\"</b>Don't go in there,<b>\"</b> he shouted.</i>"],
    ["the comma, ? or ! goes <b>inside</b> the quotation marks", "<i>\"It's too dangerous<b>,</b>\" he said. · \"Are you OK<b>?</b>\" she asked.</i>"],
    ["a new sentence inside the speech starts with a capital letter", "<i>\"Don't go in there,\" he shouted. \"<b>I</b>t's too dangerous.\"</i>"],
    ["reporting verbs make speech more alive", "<b>said · asked · shouted · whispered · laughed · answered · explained · cried</b>"]], "8.6pt")}
{_h("2. LINKERS FOR A STORY")}
{_tbl(["start / set the scene", "events in order", "surprise or change", "contrast and end"], [
    ["<i>Last Sunday, … · One morning, … · When I was a child, …</i>", "<i>First, … · Then, … · After that, … · Later, …</i>", "<i>Suddenly, … · At first, … but then … · To my surprise, …</i>", "<i>Although … · In the end, … · Finally, …</i>"]], "8.4pt")}
{_h("3. YOUR A2 CHECKLIST: show what you know")}
{_tbl(["language", "example", "unit"], [
    ["past continuous to set the scene", "<i>I <b>was playing</b> in a soccer game.</i>", "21"],
    ["past simple for the events", "<i>Pepper <b>ran</b> onto the field.</i>", "19"],
    ["used to for past habits", "<i>We <b>used to</b> practice every weekend.</i>", "22"],
    ["state verbs without -ing", "<i>She <b>knew</b> how to play.</i> (not <s>was knowing</s>)", "03"],
    ["relative clauses", "<i>students <b>who</b> go to a different college · the cave <b>where</b> the ball was</i>", "16"],
    ["conjunctions", "<i>and · but · so · although</i>", "14"],
    ["second conditional", "<i>If Pepper <b>weren't</b> a dog, we <b>would</b> count that goal!</i>", "23"]], "8.4pt")}
<p class="small" style="margin:.8mm 0"><b>Before you finish:</b> plan for one minute (10–12 key words) · use two or three paragraphs · count your words · check your verbs, punctuation and spelling.</p>
{_dont([("Don't go in there, he shouted.", "<b>\"</b>Don't go in there,<b>\"</b> he shouted."), ("\"It's dangerous\", he said.", "\"It's dangerous<b>,</b>\" he said."), ("Firstly, I thought she…", "<b>At first,</b> I thought she…"), ("Although we lost, but she was a hero.", "<b>Although</b> we lost, she was a hero.")])}""",
    16, """<p>A story doesn't need to be true; personal experience is a great starting point. <i>Firstly</i> lists points in an essay; <i>At first … but then</i> shows a change in a story.</p>""")


def ed_ing_adjectives(b):
    """A2 Unit 25: -ed and -ing adjectives (feelings vs things that cause them), be/get/feel, prepositions."""
    b.page(f"""{b.sec("+", "Grammar reference: -ed and -ing adjectives", "")}
<div class="box" style="margin-top:0"><h4>HOW I FEEL OR WHAT MAKES ME FEEL?</h4>Many adjectives come from verbs (<i>bore, interest, excite</i>) and have two forms.<br>
<b>-ed</b> = the <b>feeling</b> (usually a person): <i>I was <b>bored</b>.</i> · <b>-ing</b> = the <b>thing or person that causes</b> the feeling: <i>The show was <b>boring</b>.</i><br>
<span class="small">Careful: <i>I'm <b>boring</b></i> means other people feel bored with you!</span></div>
{_h("1. FORM AND VERBS")}
{_tbl(["", "-ed: feelings", "-ing: the cause"], [
    ["<b>verbs</b>", "<b>be</b> (a state) · <b>get</b> (a change) · <b>feel</b>: <i>I <b>got</b> annoyed after five minutes. I often <b>feel</b> shocked.</i>", "<b>be</b>, with subjects like <b>it, that, what</b> or a thing: <i><b>That</b> was surprising. <b>What</b>'s confusing is…</i>"],
    ["<b>spelling</b>", "bore → bored · worry → worried · shock → shocked", "bore → boring (no <b>e</b>) · surprise → surprising · confuse → confusing"],
    ["<b>pronunciation</b>", "/d/ amazed, bored · /t/ shocked, relaxed · /ɪd/ excited, interested", "-ing /ɪŋ/: don't add an extra sound: <i>boring</i>, not <i>boringue</i>"]], "8.6pt")}
{_h("2. -ED ADJECTIVE + PREPOSITION")}
{_tbl(["about", "by", "in", "of", "with"], [
    ["annoyed · confused · excited · worried", "amazed · shocked · surprised", "interested", "bored · frightened · scared", "bored"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><i>I'm <b>interested in</b> history. · She was <b>shocked by</b> the price. · Are you <b>scared of</b> snakes? · I'm <b>bored with / of</b> this show.</i><br>
<b>Special form:</b> <i>scared</i> → <b>scary</b> (not <s>scaring</s>): <i>That was a <b>scary</b> movie.</i></p>
{_h("3. COMMON PAIRS")}
{_tbl(["feeling (-ed)", "cause (-ing)", "feeling (-ed)", "cause (-ing)"], [
    ["amazed", "amazing", "excited", "exciting"], ["annoyed", "annoying", "frightened", "frightening"], ["confused", "confusing", "interested", "interesting"],
    ["depressed", "depressing", "surprised", "surprising"]], "8.4pt")}
{_dont([("I'm boring. Let's go out!", "I'm <b>bored</b>. Let's go out!"), ("I'm interesting in music.", "I'm <b>interested in</b> music."), ("The trip was excited.", "The trip was <b>exciting</b>."), ("It was a scaring movie.", "It was a <b>scary</b> movie.")])}""",
    16, """<p>Brazilian students very often say <i>I'm boring</i> when they mean they feel bored, and they laugh when they discover what it means. Quick test: if you can add <i>very</i> and it describes how a person feels, use -ed.</p>""")


_SCALE_MOD = """<svg viewBox="0 0 520 64" width="100%" height="15mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<defs><linearGradient id="gm" x1="0" x2="1"><stop offset="0" stop-color="#d9ecef"/><stop offset="1" stop-color="#176074"/></linearGradient></defs>
<rect x="20" y="26" width="360" height="12" rx="6" fill="url(#gm)"/>
<text x="20" y="18" font-size="11" fill="#7d858a">weaker</text><text x="330" y="18" font-size="11" fill="#7d858a">stronger</text>
<text x="22" y="56" font-size="11.5" fill="#176074" font-weight="700">a bit / a little</text>
<text x="150" y="56" font-size="11.5" fill="#176074" font-weight="700">(no word)</text>
<text x="250" y="56" font-size="11.5" fill="#176074" font-weight="700">really / very · so</text>
<rect x="400" y="22" width="104" height="20" rx="4" fill="#f6efe2" stroke="#cbbca0"/>
<text x="413" y="36" font-size="11.5" fill="#9a4b2f" font-weight="700">too = a problem</text></svg>"""


def adjective_modifiers(b):
    """A2 Unit 26: personality adjectives with modifiers (a bit, a little, really, very, so, too) and seem / sound."""
    b.page(f"""{b.sec("+", "Grammar reference: modifiers · seem and sound", "")}
<div class="box" style="margin-top:0"><h4>WHAT ARE MODIFIERS?</h4>Modifiers are small words that go <b>before an adjective</b> and make it stronger or weaker: <i>She's <b>really</b> smart. He's <b>a bit</b> shy.</i>
{_SCALE_MOD}</div>
{_h("1. FORM AND USE")}
{_tbl(["modifier", "use", "examples"], [
    ["<b>really · very</b>", "make the adjective stronger; positive or negative adjectives", "<i>She's <b>really</b> smart. That's <b>very</b> rude.</i>"],
    ["<b>so</b>", "stronger, often with emotion; usually about information we already have", "<i>She says thank you. She's <b>so</b> polite!</i>"],
    ["<b>a bit · a little</b>", "make a <b>negative</b> adjective softer and more polite", "<i>He's <b>a bit</b> dishonest. He's <b>a little</b> miserable.</i>"],
    ["<b>too</b>", "more than we want: there is a <b>problem</b>", "<i>He's <b>too</b> shy to share an apartment.</i>"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>Very or too?</b> <i>The coffee is <b>very</b> hot.</i> (but I can drink it) · <i>The coffee is <b>too</b> hot.</i> (I can't drink it!)</p>
{_h("2. SEEM AND SOUND: WHEN WE AREN'T SURE")}
{_tbl(["", "+ adjective", "+ like + noun", "when?"], [
    ["<b>be</b>", "<i>She <b>is</b> cheerful.</i>", "<i>She<b>'s</b> a cheerful person.</i>", "we know the person"],
    ["<b>seem</b>", "<i>She <b>seems</b> cheerful.</i>", "<i>She <b>seems like</b> a nice person.</i>", "from what we see or know"],
    ["<b>sound</b>", "<i>She <b>sounds</b> great!</i>", "<i>He <b>sounds like</b> trouble.</i>", "from what we hear or read"]], "8.6pt")}
{_h("3. OPPOSITES")}
{_tbl(["positive", "negative", "positive", "negative"], [
    ["confident", "shy", "honest", "<b>dis</b>honest"], ["polite", "rude", "friendly", "<b>un</b>friendly"], ["smart", "not very smart", "interesting", "boring"],
    ["cheerful", "miserable", "relaxed", "stressed"]], "8.4pt")}
{_dont([("He is too nice. I like him!", "He's <b>really / very</b> nice. I like him!"), ("She's a bit friendly.", "She's <b>really</b> friendly."), ("He seems a nice person.", "He <b>seems like</b> a nice person."), ("She sounds greatly.", "She <b>sounds great</b>.")])}""",
    16, """<p>The key problem is <i>too</i>: Brazilians translate <i>muito</i> as <i>too</i> (<i>too beautiful</i> ✗). Check with: <i>Is it a problem?</i> If not, use <i>really</i> or <i>very</i>. Before a noun, use <i>really</i> or <i>very</i> (<i>a really nice guy</i>), not <i>so</i> or <i>too</i>.</p>""")


def comparatives_superlatives(b):
    """A2 Unit 27: comparatives and superlatives, with modifiers (slightly, a bit, a little, much, a lot)."""
    b.page(f"""{b.sec("+", "Grammar reference: comparatives and superlatives", "")}
<div class="box" style="margin-top:0"><h4>TWO THINGS OR THE WHOLE GROUP?</h4><b>Comparative</b> = we compare <b>two</b> people or things, usually with <b>than</b>: <i>Black coffee drinkers are <b>moodier than</b> latte drinkers.</i><br>
<b>Superlative</b> = we compare one with <b>all the others</b> in a group, with <b>the</b>: <i>Latte drinkers are <b>the most generous</b>.</i></div>
{_h("1. FORM")}
{_tbl(["adjective", "comparative", "superlative", "spelling"], [
    ["<b>one syllable</b><br>rude · strong · big", "rud<b>er</b> than · strong<b>er</b> than · bi<b>gger</b> than", "<b>the</b> rud<b>est</b> · <b>the</b> strong<b>est</b> · <b>the</b> bi<b>ggest</b>", "-e → -r / -st · one vowel + one consonant: double it (big → bigger)"],
    ["<b>two syllables ending in -y</b><br>moody · happy · easy", "mood<b>ier</b> than · happ<b>ier</b> than", "<b>the</b> mood<b>iest</b> · <b>the</b> happ<b>iest</b>", "y → i"],
    ["<b>two or more syllables</b><br>(also -ed / -ing adjectives)", "<b>more</b> anxious than · <b>more</b> relaxed than", "<b>the most</b> anxious · <b>the most</b> relaxed", "no -er / -est"],
    ["<b>irregular</b><br>good · bad · far", "<b>better</b> · <b>worse</b> · <b>farther</b> than", "<b>the best</b> · <b>the worst</b> · <b>the farthest</b>", "learn them!"]], "8.4pt")}
{_h("2. HOW BIG IS THE DIFFERENCE?")}
{_tbl(["small difference", "big difference"], [
    ["<b>slightly · a bit · a little</b> + comparative<br><i>Lattes are <b>slightly</b> more bitter than cappuccinos.</i><br><i>I'm <b>a bit</b> more patient than my brother.</i>",
     "<b>much · a lot</b> + comparative<br><i>Black coffee is <b>much</b> stronger than a latte.</i><br><i>They're <b>a lot</b> more relaxed about their health.</i>"]], "8.6pt")}
<p class="small" style="margin:.8mm 0">Modifiers go <b>before</b> the comparative. We don't use <i>very</i> with comparatives: <s>very stronger</s> → <b>much</b> stronger.<br>
<b>Superlative + group:</b> <i>the most creative <b>in</b> my family · the best coffee <b>of</b> all · the worst coffee I've <b>ever</b> had</i></p>
{_dont([("It's more better.", "It's <b>better</b>."), ("He's more rude than me.", "He's <b>ruder than</b> me."), ("She's the most happiest.", "She's <b>the happiest</b>."), ("Lattes are sweeter then black coffee.", "sweeter <b>than</b>"), ("It's very stronger.", "It's <b>much</b> stronger.")])}""",
    16, """<p>In fast speech, <i>than</i> is weak /ðən/ and <i>the</i> is weak /ðə/; stress the adjectives. Brazilians often say <i>more better</i>, a direct translation from Portuguese, and confuse <i>than</i> and <i>then</i> in writing. <i>Further</i> is also correct for distance.</p>""")


_ADV_POS = """<svg viewBox="0 0 520 58" width="100%" height="14mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<rect x="10" y="8" width="110" height="26" rx="5" fill="#d9ecef"/><text x="65" y="25" font-size="12" fill="#176074" font-weight="700" text-anchor="middle">FRONT</text>
<rect x="130" y="8" width="70" height="26" rx="5" fill="#eef1f2"/><text x="165" y="25" font-size="12" fill="#43494d" text-anchor="middle">I'm</text>
<rect x="210" y="8" width="110" height="26" rx="5" fill="#d9ecef"/><text x="265" y="25" font-size="12" fill="#176074" font-weight="700" text-anchor="middle">MID</text>
<rect x="330" y="8" width="70" height="26" rx="5" fill="#eef1f2"/><text x="365" y="25" font-size="12" fill="#43494d" text-anchor="middle">going…</text>
<rect x="410" y="8" width="100" height="26" rx="5" fill="#d9ecef"/><text x="460" y="25" font-size="12" fill="#176074" font-weight="700" text-anchor="middle">END</text>
<text x="65" y="50" font-size="10.5" fill="#7d858a" text-anchor="middle">Today,</text><text x="265" y="50" font-size="10.5" fill="#7d858a" text-anchor="middle">probably / usually</text>
<text x="460" y="50" font-size="10.5" fill="#7d858a" text-anchor="middle">carefully · outside · today</text></svg>"""


def adverb_position(b):
    """A2 Unit 28: types of adverbs and their position in the sentence (front, mid, end, before an adjective)."""
    b.page(f"""{b.sec("+", "Grammar reference: adverbs and word order", "")}
<div class="box" style="margin-top:0"><h4>WHERE DOES THE ADVERB GO?</h4>Adverbs add information: <b>when, how often, how sure, how, where</b> or <b>how much</b>. Different types go in different positions.
{_ADV_POS}</div>
{_h("1. TYPES AND POSITIONS")}
{_tbl(["type", "examples", "position", "example sentence"], [
    ["<b>time</b> (when?)", "today · last year · yesterday · next week", "end or front", "<i>I started making ice cream <b>last year</b>. / <b>Today</b> I'm making strawberry.</i>"],
    ["<b>frequency</b> (how often?)", "always · usually · often · sometimes · never", "mid", "<i>People <b>usually</b> want to try something new.</i>"],
    ["<b>certainty</b> (how sure?)", "probably · definitely", "mid", "<i>I'm <b>probably</b> going to try seaweed. I'll <b>definitely</b> call you.</i>"],
    ["<b>manner</b> (how?)", "carefully · quickly · well · better · hard", "end", "<i>Research your recipe <b>carefully</b>. He plays the piano <b>well</b>.</i>"],
    ["<b>place</b> (where?)", "here · there · outside · inside · home", "end", "<i>People want to spend time <b>outside</b>.</i>"],
    ["<b>degree</b> (how much?)", "really · very · too · so", "before the adjective", "<i>That's <b>really</b> interesting. It's <b>too</b> spicy.</i>"]], "8.4pt")}
{_h("2. MID POSITION: BEFORE THE MAIN VERB, AFTER BE")}
{_tbl(["main verb", "be", "auxiliary (will, have, can…) + verb"], [
    ["<i>I <b>usually get</b> coffee on my way to work.</i>", "<i>It<b>'s always</b> time for ice cream! She<b>'s never</b> late.</i>", "<i>They<b>'ll definitely be</b> happy. I've <b>often fallen</b> asleep.</i>"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>Irregular adverbs:</b> good → <b>well</b> (not <s>goodly</s>) · fast → <b>fast</b> · hard → <b>hard</b> · comparative: well → <b>better</b>. Most others: adjective + <b>-ly</b> (careful → carefully, quick → quickly).<br>
<b>End position order:</b> how → where → when: <i>I worked <b>hard</b> <b>at home</b> <b>yesterday</b>.</i></p>
{_dont([("I get usually coffee.", "I <b>usually get</b> coffee."), ("I like very much ice cream.", "I like ice cream <b>very much</b>."), ("She speaks English good.", "She speaks English <b>well</b>."), ("I'm going to probably buy it.", "I'm <b>probably</b> going to buy it.")])}""",
    22, """<p>The biggest problem for Brazilians is putting the adverb between the verb and the object (<i>I like very much pizza</i>, <i>I drink always coffee</i>). Rule of thumb: never separate a verb from its object. Exceptions exist; at A2, the table is enough.</p>""")


def service_language(b):
    """A2 Unit 29: language in service situations (air travel): questions, requests, instructions, announcements; intonation."""
    b.page(f"""{b.sec("+", "Language reference: questions, requests and instructions", "")}
<div class="box" style="margin-top:0"><h4>WHAT KIND OF SENTENCE IS IT?</h4>At an airport, in a hotel or in a store, you hear four kinds of sentences. If you know which kind it is, you know how to respond: <b>answer</b>, <b>do something</b>, or <b>just listen</b>.</div>
{_h("1. FOUR KINDS OF SENTENCES")}
{_tbl(["kind", "what it does", "examples", "you…"], [
    ["<b>question</b>", "asks for information", "<i>Where are you flying to today? Are you checking any bags?</i>", "answer: <i>To São Paulo. Just this one.</i>"],
    ["<b>request</b>", "asks you to do something, politely", "<i>May I see your passport, please? Can you open your bag, please?</i>", "do it and say <i>Here you are. / Sure. / Of course.</i>"],
    ["<b>instruction</b>", "tells you what you need to do", "<i>Place your bag on the scale. Step this way, please.</i>", "do it (you can say <i>OK</i>)"],
    ["<b>announcement</b>", "information or instructions for many people", "<i>We are about to take off. Please fasten your seat belt.</i>", "listen and do it"]], "8.4pt")}
<p class="small" style="margin:.8mm 0">Requests with <b>may, can, could</b> sound polite, but at check-in or security you can't say no! <i>Could</i> is a little more polite than <i>can</i>. Passengers use requests too: <i>Could I have some water, please? Do you have any napkins?</i></p>
{_h("2. INTONATION")}
{_tbl(["", "examples", "intonation"], [
    ["<b>yes/no questions and requests</b>", "<i>Are you checking any bags? Can you open your bag?</i>", "rising ↗"],
    ["<b>wh- questions</b> (where, what, how many…)", "<i>Where are you flying to? Which gate is it?</i>", "falling ↘"]], "8.6pt")}
{_h("3. USEFUL WORDS AND PHRASES")}
{_tbl(["at the airport", "meaning"], [
    ["<b>step</b> this way · <b>place</b> your bag", "walk this way · put your bag (formal)"],
    ["<b>take off</b> your belt / the plane <b>takes off</b>", "remove (opposite: <b>put on</b>) / leave the ground (opposite: <b>land</b>)"],
    ["we're <b>about to</b> take off · we'll <b>shortly</b> be passing through the cabin", "very soon (about to = the next thing)"],
    ["<b>Sorry, which gate? / Could you repeat that, please?</b>", "ask for repetition when you don't understand"]], "8.4pt")}
{_dont([("Give me some water.", "<b>Could I have</b> some water, please?"), ("I need to take off my belt?", "<b>Do I need to</b> take off my belt?"), ("What?", "<b>Sorry?</b> / <b>Could you repeat that, please?</b>"), ("Here is.", "<b>Here you are.</b>")])}""",
    24, """<p>Brazilians often use imperatives as requests (<i>Give me a coffee</i>), which sounds rude in English. Practice <i>Could I have…, please?</i> with rising intonation. In the US, people say <i>flight attendant</i> more than <i>cabin crew</i>, and a <i>bin</i> at security.</p>""")


_PHOTO_POS = """<svg viewBox="0 0 300 150" width="58mm" height="29mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<rect x="2" y="2" width="296" height="146" rx="6" fill="#f4f8f9" stroke="#77acb5" stroke-width="2"/>
<rect x="2" y="2" width="296" height="38" rx="6" fill="#e3eff1"/>
<text x="150" y="26" font-size="12" fill="#176074" font-weight="700" text-anchor="middle">in the background / at the top</text>
<text x="40" y="84" font-size="12" fill="#176074" font-weight="700" text-anchor="middle">on the left</text>
<text x="150" y="84" font-size="12" fill="#176074" font-weight="700" text-anchor="middle">in the middle</text>
<text x="258" y="84" font-size="12" fill="#176074" font-weight="700" text-anchor="middle">on the right</text>
<text x="150" y="135" font-size="12" fill="#176074" font-weight="700" text-anchor="middle">in the foreground / at the bottom</text></svg>"""


def describing_photos(b):
    """A2 Unit 31: describing a photo: there is/are, present continuous, look / look like / it looks like, maybe / perhaps, positions."""
    b.page(f"""{b.sec("+", "Language reference: describing a photo", "")}
<div class="box" style="margin-top:0;display:flex;gap:4mm;align-items:center"><div style="flex:1"><h4>FIVE TOOLS FOR ANY PHOTO</h4>Say <b>what</b> is in the photo, <b>where</b> it is, what people <b>are doing</b>, how they <b>look</b>, and what you <b>guess</b>. You don't need to describe everything. Native speakers use simple language, so you can too.</div>{_PHOTO_POS}</div>
{_h("1. WHAT AND WHERE: THERE IS / THERE ARE + POSITION")}
{_tbl(["", "examples", "careful"], [
    ["<b>there is</b> + singular", "<i><b>There's</b> a woman on the left. <b>There's</b> a window in the background.</i>", "<i>There's</i> = there is"],
    ["<b>there are</b> + plural", "<i><b>There are</b> two people in this photo. <b>There are</b> some tomatoes at the bottom.</i>", "not <s>There is two people</s>"],
    ["<b>positions</b>", "<b>in</b> the middle · <b>on</b> the left / right · <b>at</b> the top / bottom · <b>in</b> the background / foreground", "a photo <b>of</b> two people"]], "8.4pt")}
{_h("2. ACTIONS: PRESENT CONTINUOUS (BUT NOT WITH STATE VERBS)")}
{_tbl(["actions now", "states (no -ing)"], [
    ["<i>The man <b>is cutting</b> vegetables. They<b>'re cooking</b>.</i><br>am / is / are + verb-ing", "<i>I think they <b>live</b> together. They <b>look</b> happy. She <b>has</b> a phone.</i><br>live, look (= seem), like, know, have (= own)"]], "8.6pt")}
{_h("3. LOOK, LOOK LIKE, IT LOOKS LIKE")}
{_tbl(["form", "followed by", "example"], [
    ["<b>look</b>", "an adjective", "<i>They <b>look</b> very happy.</i>"],
    ["<b>look like</b>", "a noun", "<i>He <b>looks like</b> a chef.</i>"],
    ["<b>it looks like</b>", "a clause (subject + verb)", "<i><b>It looks like</b> they have a lot of time.</i>"]], "8.6pt")}
{_h("4. GUESSING: MAYBE, PERHAPS, I THINK")}
<p class="small" style="margin:.5mm 0"><b>Maybe</b> and <b>perhaps</b> go at the <b>beginning</b> of the sentence or clause: <i><b>Maybe</b> they're friends. <b>Perhaps</b> it's the weekend.</i> Also: <i>I think… · They might be…</i><br>
<b>Their / there / they're</b> sound the same /ðer/: <i><b>Their</b> kitchen</i> (possessive) · <i>over <b>there</b></i> (place) · <i><b>They're</b> cooking</i> (they are).</p>
{_dont([("There is two people.", "There <b>are</b> two people."), ("They look like happy.", "They <b>look</b> happy."), ("Can be she's his mother.", "<b>Maybe</b> she's his mother."), ("In the photo I can see a man.", "<b>There's</b> a man in the photo.")])}""",
    16, """<p>Brazilians often say <i>Can be…</i> (a direct translation) for guesses: practice <i>Maybe…</i> and <i>Perhaps…</i> at the start of the sentence. Exam tip: avoid repeating <i>I can see</i>; use <i>there is / there are</i> and positions.</p>""")


def present_for_future(b):
    """A2 Unit 32: present simple (timetables) and present continuous (arrangements) for the future."""
    b.page(f"""{b.sec("+", "Grammar reference: present tenses for the future", "")}
<div class="box" style="margin-top:0"><h4>TWO PRESENT TENSES, ONE FUTURE</h4>English often uses <b>present</b> tenses to talk about the <b>future</b>. The time expression (<i>on Monday, at seven, tomorrow</i>) shows that it's the future.<br>
<b>Present simple</b> = a fixed schedule or timetable (tours, transportation, classes, events). · <b>Present continuous</b> = a personal plan you have already arranged, often with other people.</div>
{_h("1. FORM AND USE")}
{_tbl(["", "present simple: timetables", "present continuous: arrangements"], [
    ["<b>positive</b>", "<i>The flight <b>lands</b> at two. The bus <b>leaves</b> at seven.</i>", "<i>We<b>'re having</b> dinner at six. I<b>'m going</b> on the photo tour.</i>"],
    ["<b>negative</b>", "<i>The bus <b>doesn't leave</b> until after lunch.</i>", "<i>I<b>'m not coming</b> on the boat trip.</i>"],
    ["<b>questions</b>", "<i>What time <b>does</b> the boat trip <b>start</b>?</i><br>(question word) + do / does + subject + verb", "<i><b>Are</b> you and Maya <b>coming</b>? What <b>are</b> you <b>doing</b> on Thursday?</i><br>(question word) + am / is / are + subject + verb-ing"],
    ["<b>typical verbs</b>", "start, finish, open, close, leave, arrive, land, take off", "meet, have dinner, see, go, come, stay, fly, visit"],
    ["<b>who decided?</b>", "a company, a school, a timetable", "you (and other people): it's in your calendar"]], "8.4pt")}
{_h("2. COMPARE")}
{_tbl(["sentence", "why?"], [
    ["<i>The museum <b>opens</b> at nine tomorrow.</i>", "official schedule"],
    ["<i>We<b>'re visiting</b> the museum tomorrow morning.</i>", "our arrangement"],
    ["<i>The movie <b>starts</b> at 8:30, so we<b>'re meeting</b> at eight.</i>", "both: the timetable + our plan"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>Remember the -s:</b> <i>the bus leave<b>s</b>, the flight land<b>s</b>, the tour start<b>s</b></i>. Linking helps you hear and say it: <i>leaves‿at seven, lands‿at two</i>.<br>
Later you will add <b>going to</b> (intentions) and <b>will</b> (decisions now, predictions). For fixed plans, the present continuous is the most natural choice.</p>
{_dont([("Tomorrow I meet my brother for coffee.", "Tomorrow I<b>'m meeting</b> my brother."), ("The bus is leaving at 7:00 every day.", "The bus <b>leaves</b> at 7:00 every day."), ("What time the tour starts?", "What time <b>does</b> the tour <b>start</b>?"), ("You are coming with us?", "<b>Are you</b> coming with us?")])}""",
    16, """<p>Brazilians often use the present simple for personal plans (<i>Tomorrow I go to the doctor</i>), because Portuguese allows it. Ask: <i>Is it a timetable or your plan?</i> Keep <i>going to / will</i> for later units; don't overload the student now.</p>""")


_SCALE_PRED = """<svg viewBox="0 0 520 60" width="100%" height="14mm" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<defs><linearGradient id="gp" x1="0" x2="1"><stop offset="0" stop-color="#d9ecef"/><stop offset="1" stop-color="#176074"/></linearGradient></defs>
<rect x="10" y="22" width="500" height="12" rx="6" fill="url(#gp)"/>
<text x="10" y="14" font-size="11" fill="#7d858a">0% sure</text><text x="455" y="14" font-size="11" fill="#7d858a">100% sure</text>
<text x="12" y="52" font-size="10.5" fill="#176074" font-weight="700">won't · certainly won't</text>
<text x="150" y="52" font-size="10.5" fill="#176074" font-weight="700">unlikely to · probably won't</text>
<text x="300" y="52" font-size="10.5" fill="#176074" font-weight="700">may · might · could</text>
<text x="420" y="52" font-size="10.5" fill="#176074" font-weight="700">likely to · will</text></svg>"""


def predictions(b):
    """A2 Unit 33: making predictions: will / won't (+ probably, definitely), may / might / could, be likely / unlikely to."""
    b.page(f"""{b.sec("+", "Grammar reference: making predictions", "")}
<div class="box" style="margin-top:0"><h4>HOW SURE ARE YOU?</h4>When we talk about the future, we show how sure we are. Choose the words that match your opinion.
{_SCALE_PRED}</div>
{_h("1. FORM")}
{_tbl(["structure", "form", "examples"], [
    ["<b>will / won't</b>", "will + base form", "<i>The technology <b>will be</b> ready soon. It <b>won't be</b> cheap.</i>"],
    ["<b>will + adverb</b>", "will + <b>probably / definitely / certainly / possibly</b> + base form<br><b>probably / definitely</b> + won't", "<i>It<b>'ll probably be</b> better for the environment.</i><br><i>They <b>probably won't</b> be ready this year.</i>"],
    ["<b>may / might / could</b>", "+ base form (no <i>to</i>, no -s)", "<i>They <b>might prevent</b> accidents. We <b>could see</b> big changes.</i>"],
    ["<b>be likely / unlikely to</b>", "am / is / are + (un)likely + <b>to</b> + base form", "<i>Older people <b>are likely to</b> love them. It<b>'s unlikely to</b> happen soon.</i>"]], "8.4pt")}
{_h("2. USE")}
{_tbl(["", "meaning", "notes"], [
    ["<b>will / won't</b>", "we feel sure", "<i>'ll</i> in speech: <i>It'll be…</i> · <i>won't</i> /woʊnt/ ≠ <i>want</i> /wɑːnt/"],
    ["<b>may / might / could</b>", "maybe; we're less sure", "<i>may</i> is a little more formal, common in writing; negative: <i>may not, might not</i> (not <s>couldn't</s> for predictions)"],
    ["<b>if + present, … might / may</b>", "a real situation, but an uncertain result", "<i>If robotaxis <b>become</b> popular, this <b>might result</b> in big changes.</i>"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>Adverb position:</b> after <i>will</i>, before <i>won't</i>: <i>It will <b>probably</b> rain. · It <b>probably</b> won't rain.</i> (Unit 28: adverbs of certainty go in mid position.)<br>
<b>Likely</b> is an adjective, so it needs <b>be</b>: <i>It's likely to…</i>, not <s>It likely to…</s>. Opposite: <b>unlikely</b>.</p>
{_dont([("It will to be cheaper.", "It <b>will be</b> cheaper."), ("They might are safer.", "They <b>might be</b> safer."), ("It's likely be popular.", "It's likely <b>to be</b> popular."), ("I want go by car tomorrow. (= won't)", "I <b>won't</b> go by car tomorrow.")])}""",
    16, """<p>Brazilians often add <i>to</i> after modals (<i>might to</i>), confuse <i>want</i> and <i>won't</i> in speaking and listening, and use <i>will</i> for every prediction. Practice the scale: ask the student to rate each prediction from 0% to 100%.</p>""")


def future_forms(b):
    """A2 Unit 34: four future forms compared: present continuous, be going to, will, present simple."""
    b.page(f"""{b.sec("+", "Grammar reference: four ways to talk about the future", "")}
<div class="box" style="margin-top:0"><h4>WHICH FUTURE?</h4>English has no single "future tense". We choose the form that shows <b>what kind of future</b> it is: an arrangement, a plan, a prediction or a timetable. Sometimes two forms are possible; the meaning changes a little.</div>
{_h("1. THE FOUR FORMS")}
{_tbl(["form", "use", "examples"], [
    ["<b>present continuous</b><br>am / is / are + verb-ing", "<b>arrangements</b>: fixed plans, often with other people, with a time", "<i>I<b>'m starting</b> at the shelter next week. We<b>'re meeting</b> Danny tomorrow.</i>"],
    ["<b>be going to</b> + base form", "<b>plans and intentions</b>: you have decided", "<i>I<b>'m going to take</b> a year off. They<b>'re going to learn</b> Portuguese.</i>"],
    ["", "<b>predictions with evidence</b>: you can see it now", "<i>Look at those clouds. It<b>'s going to rain</b>. Look at the line: we<b>'re going to be</b> busy.</i>"],
    ["<b>will</b> + base form", "<b>predictions with opinion</b> (I think, I'm sure, probably)", "<i>I think he<b>'ll have</b> a great time. You<b>'ll love</b> it.</i>"],
    ["", "<b>decisions at the moment of speaking</b>, offers, promises", "<i>The phone's ringing. I<b>'ll get</b> it! I<b>'ll help</b> you.</i>"],
    ["<b>present simple</b>", "<b>timetables</b> and schedules (Unit 32)", "<i>The class <b>starts</b> in a few weeks. My lesson <b>is</b> on Friday.</i>"]], "8.3pt")}
{_h("2. GOING TO OR WILL?")}
{_tbl(["going to", "will"], [
    ["decided before: <i>I'm going to visit my parents this weekend.</i>", "decided now: <i>Oh, you're not busy? I'll visit you, then!</i>"],
    ["evidence: <i>He's driving too fast. He's going to have an accident!</i>", "opinion: <i>I think he'll have an accident one day.</i>"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>going to</b> in the first conditional: <i>If I get the internship, I<b>'m going to go</b> with the vets.</i> (also <i>will</i>)<br>
<b>gonna</b>: in fast, informal speech, <i>going to</i> often sounds like <i>gonna</i> /ˈɡʌnə/. Understand it and use it in speech if you like, but <b>never write it</b>.</p>
{_dont([("I will meet Danny tomorrow at six. (arranged)", "I<b>'m meeting</b> Danny tomorrow at six."), ("Look at the clouds! It will rain.", "It<b>'s going to</b> rain."), ("I think you're having a great time in Paris.", "I think you<b>'ll have</b> a great time."), ("I'm going to study tomorrow. I gonna study.", "I<b>'m going to</b> study.")])}""",
    16, """<p>This page brings together Units 32, 33 and 34. Brazilians tend to use <i>will</i> for everything, or the present simple for plans (<i>Tomorrow I travel</i>). Ask two questions: <i>Did you decide before? Do you have evidence?</i></p>""")


def suggestions_offers(b):
    """A2 Unit 35: making plans together: suggestions (let's / why don't we / how about), offers (I'll / why don't I), plans and predictions."""
    b.page(f"""{b.sec("+", "Grammar reference: making plans together", "")}
<div class="box" style="margin-top:0"><h4>PLANNING WITH FRIENDS</h4>When we plan a day out, we do four things: we <b>suggest</b> ideas, we <b>offer</b> to help, we say what we have <b>already decided</b>, and we <b>predict</b> what will happen.</div>
{_h("1. SUGGESTIONS")}
{_tbl(["form", "grammar", "examples"], [
    ["<b>Let's</b>", "Let's + base form", "<i><b>Let's leave</b> early. <b>Let's not go</b> by car.</i>"],
    ["<b>Why don't we</b>", "Why don't we + base form?", "<i><b>Why don't we bring</b> our own drinks?</i>"],
    ["<b>How about / What about</b>", "How about + verb-ing / noun?", "<i><b>How about stopping</b> at the bakery? <b>What about</b> a picnic?</i>"]], "8.5pt")}
<p class="small" style="margin:.8mm 0"><b>Let's</b> = let us: don't forget the apostrophe. <b>Shall we…?</b> is possible but sounds formal or British in the US.<br>
<b>Answer a suggestion:</b> <i>Good idea! · That sounds great. · Sure, why not? · I'm not sure. How about…? · Sorry, I can't on Saturday.</i></p>
{_h("2. OFFERS AND PLANS")}
{_tbl(["", "form", "examples"], [
    ["<b>offer</b> (you decide now)", "I'll + base form · Why don't I + base form?", "<i>I<b>'ll bring</b> the sunscreen. <b>Why don't I get</b> some fruit?</i>"],
    ["<b>plan</b> (decided before)", "be going to + base form", "<i>I<b>'m going to plan</b> the hike tonight. (I decided this yesterday.)</i>"]], "8.5pt")}
{_h("3. PREDICTIONS")}
{_tbl(["", "form", "examples"], [
    ["<b>evidence</b> (a forecast, the sky)", "be going to", "<i>The forecast says it<b>'s going to be</b> hot.</i>"],
    ["<b>opinion</b>", "will", "<i>We<b>'ll need</b> hats. I think you<b>'ll love</b> the beach.</i>"]], "8.5pt")}
{_dont([("How about stop at the bakery?", "How about <b>stopping</b> at the bakery?"), ("Let's to go to the beach.", "Let's <b>go</b> to the beach."), ("Why we don't take the train?", "Why <b>don't we</b> take the train?"), ("Lets bring towels.", "<b>Let's</b> bring towels."), ("I bring the drinks! (offer)", "I<b>'ll</b> bring the drinks!")])}""",
    21, """<p>This page reviews Unit 34 (going to / will) in a new function: planning together. Brazilians often add <i>to</i> after <i>Let's</i>, use the base form after <i>How about</i>, and say <i>Why we don't…?</i> Drill the three suggestion forms with rising, friendly intonation.</p>""")


def work_emails(b):
    """A2 Unit 36: the six parts of a work email, semi-formal vs formal, useful phrases."""
    b.page(f"""{b.sec("+", "Language reference: writing work emails", "")}
<div class="box" style="margin-top:0"><h4>SIX PARTS OF A WORK EMAIL</h4>People are busy: make your email <b>clear</b> (one topic per paragraph), <b>polite</b> and <b>easy to answer</b> (say what you need). Choose the style for the reader: <b>semi-formal</b> for colleagues, <b>formal</b> for customers and people you have never met.</div>
{_h("1. USEFUL PHRASES")}
{_tbl(["part", "semi-formal (colleagues)", "formal (customers, new contacts)"], [
    ["<b>1 greeting</b>", "<i>Hi Paulo, · Hello Maya,</i>", "<i>Dear Ms. Brooks, · Dear Mr. Jones,</i>"],
    ["<b>2 opening</b>", "<i>Thanks for your email. · It was good to talk to you yesterday.</i>", "<i>Thank you for your email. · Following our meeting on March 5, …</i>"],
    ["<b>3 reason for writing</b>", "<i>I'm writing to let you know about… · I just wanted to check…</i>", "<i>I am writing to ask about… · I would like to confirm…</i>"],
    ["<b>4 call to action</b>", "<i>Let me know if that's OK. · Can you send me the details?</i>", "<i>Please let me know if you are happy with this. · Could you confirm…?</i>"],
    ["<b>5 closing</b>", "<i>See you on Tuesday! · Looking forward to it.</i>", "<i>I look forward to hearing from you. · I am looking forward to meeting you.</i>"],
    ["<b>6 signing</b>", "<i>Best, · Thanks, · All the best, + first name</i>", "<i>Kind regards, · Best regards, · Sincerely, + full name</i>"]], "8.2pt")}
{_h("2. STYLE TIPS")}
<ul class="small" style="margin:.5mm 0;line-height:1.5"><li><b>Commas:</b> put a comma after the greeting and after the sign-off: <i>Hi Paulo, … Kind regards, Maya</i>. In very formal American business letters, the greeting can end with a colon: <i>Dear Ms. Webster:</i></li>
<li><b>Contractions</b> (<i>I'm, don't</i>) make an email more informal. Formal emails use full forms: <i>I am, do not</i>.</li>
<li><b>Titles:</b> <i>Mr.</i> (man), <i>Ms.</i> (woman, married or not) + <b>last name</b>: <i>Dear Ms. Brooks</i>, never <i>Dear Ms. Linda</i>.</li>
<li><b>look forward to + noun / verb-ing:</b> <i>I look forward to <b>hearing</b> from you.</i> (to is a preposition here)</li>
<li><b>just</b> makes a request softer and more polite: <i>I just wanted to check the time.</i></li></ul>
{_dont([("Dear Ms. Linda,", "Dear Ms. <b>Brooks</b>,"), ("I look forward to hear from you.", "I look forward to <b>hearing</b> from you."), ("Hi dear Maya,", "Hi Maya, / Dear Maya,"), ("Kisses, Paulo", "Best, Paulo"), ("I write to inform about the meeting.", "I<b>'m writing</b> to let you know about the meeting.")])}""",
    23, """<p>Brazilians often bring Portuguese email habits into English: <i>Dear</i> + first name with a title, very long openings, and friendly sign-offs that are too personal for work. In the US, work emails are short and direct but polite; the call to action is essential.</p>""")


def gerunds(b):
    """A2 Unit 37: verb + -ing as a noun (gerund): subject, object, after prepositions, after certain verbs; other -ing uses; spelling."""
    b.page(f"""{b.sec("+", "Grammar reference: -ing forms (gerunds)", "")}
<div class="box" style="margin-top:0"><h4>A VERB THAT WORKS LIKE A NOUN</h4>When we use verb + <b>-ing</b> as a noun, it is called a <b>gerund</b>. It can go in the same places as a noun: <i><b>Yoga</b> is relaxing.</i> → <i><b>Swimming</b> is relaxing.</i></div>
{_h("1. WHERE GERUNDS GO")}
{_tbl(["position", "examples"], [
    ["<b>subject</b> of the sentence", "<i><b>Running</b> is an activity you can do in the park. <b>Walking</b> is great exercise.</i>"],
    ["<b>object</b> of the sentence", "<i>Today we're going to discuss <b>well-being</b>. My friends and I discuss <b>running</b> a lot.</i>"],
    ["after a <b>preposition</b> (about, for, at, of, before, after…)", "<i>Thanks for <b>joining</b> us. He's good at <b>swimming</b>. I'm thinking about <b>joining</b> a gym.</i>"]], "8.5pt")}
{_h("2. VERBS FOLLOWED BY A GERUND")}
{_tbl(["verbs", "examples"], [
    ["<b>enjoy · dislike · don't mind · miss</b>", "<i>I enjoy <b>running</b>. I miss <b>cycling</b> to work. I don't mind <b>getting</b> up early.</i>"],
    ["<b>avoid · keep · finish · stop</b>", "<i>I avoid <b>going</b> to the gym. You can keep <b>cycling</b> in bad weather.</i>"],
    ["<b>consider · suggest · think about</b>", "<i>You should consider <b>changing</b> activities.</i>"],
    ["<b>look forward to</b> (to = preposition)", "<i>I look forward to <b>running</b> in the snow.</i> ✗ <i>look forward to run</i>"]], "8.5pt")}
<p class="small" style="margin:.8mm 0">Compare: <b>want, would like, decide, plan, hope, need</b> + <b>to</b> + base form: <i>I want <b>to start</b> running.</i> <b>like, love, hate, start</b> can take both: <i>I love <b>swimming</b> / <b>to swim</b>.</i></p>
{_h("3. OTHER -ING FORMS (NOT GERUNDS) AND SPELLING")}
<p class="small" style="margin:.5mm 0"><b>continuous verb</b>: <i>It's <b>raining</b>.</i> · <b>adjective</b>: <i>Exercise can be <b>boring</b>. <b>swimming</b> goggles, <b>running</b> shoes</i> · <b>go + -ing</b> for activities: <i>go <b>running</b>, go <b>swimming</b>, go <b>hiking</b></i><br>
<b>Spelling:</b> most verbs + -ing (<i>walk → walking</i>) · final <b>-e</b> → drop it (<i>dance → dancing</i>) · one vowel + one consonant → double it (<i>run → running, swim → swimming</i>)</p>
{_dont([("To walk is the best exercise.", "<b>Walking</b> is the best exercise."), ("I enjoy to run.", "I enjoy <b>running</b>."), ("Thanks for help me.", "Thanks for <b>helping</b> me."), ("You should consider to walk to work.", "You should consider <b>walking</b> to work."), ("Let's go to swim.", "Let's go <b>swimming</b>.")])}""",
    20, """<p>Portuguese uses the infinitive in most of these places (subject, after prepositions), so Brazilians say <i>To walk is good</i> or <i>Thanks for help me</i>. Drill the verbs in section 2 with personal examples. Earlier units practiced verb + to + base form; here the focus is the gerund.</p>""")


def articles(b):
    """A2 Unit 38: a/an, the and zero article."""
    b.page(f"""{b.sec("+", "Grammar reference: articles (a/an, the, no article)", "")}
<div class="box" style="margin-top:0"><h4>WHICH THING?</h4><b>a/an</b> = one of many, or new information. <b>the</b> = we know exactly which one. <b>no article</b> = things in general, names, meals. Use <b>an</b> before a vowel <i>sound</i>: <i>an hour, an old house</i>, but <i>a university</i> (/juː/).</div>
{_h("1. A / AN")}
{_tbl(["use", "examples"], [
    ["the <b>first time</b> we mention something", "<i>There's <b>a</b> white fence outside the house.</i>"],
    ["<b>one of many</b> similar things", "<i>You'll have <b>a</b> great day. It's <b>a</b> big house on <b>a</b> hill.</i>"],
    ["<b>jobs</b>", "<i>Paulo is <b>a</b> travel agent. She's <b>an</b> engineer.</i>"],
    ["<b>how often</b>, prices and speed", "<i>three times <b>a</b> day · once <b>a</b> week · $20 <b>an</b> hour</i>"]], "8.5pt")}
{_h("2. THE")}
{_tbl(["use", "examples"], [
    ["the <b>second time</b> we mention something", "<i>There's a white fence… Everyone takes a photo at <b>the</b> fence.</i>"],
    ["we <b>know which one</b> (from the situation)", "<i>The museum is next to the house. Close <b>the</b> door, please.</i>"],
    ["there is <b>only one</b>", "<i><b>the</b> world, <b>the</b> sun, <b>the</b> internet</i>"],
    ["<b>superlatives</b> and ordinals", "<i><b>the</b> oldest cave, <b>the</b> best place, <b>the</b> first house</i>"],
    ["<b>rivers, oceans</b>, some countries, places in town", "<i><b>the</b> Mississippi, <b>the</b> Atlantic, <b>the</b> United States, go to <b>the</b> theater</i>"]], "8.5pt")}
{_h("3. NO ARTICLE")}
{_tbl(["use", "examples"], [
    ["plural and uncountable nouns <b>in general</b>", "<i>Kids love caves. I like history. Visitors love the town.</i>"],
    ["<b>names</b> of people, most cities, states, countries, continents", "<i>Mark Twain, Hannibal, Missouri, Brazil, South America</i>"],
    ["<b>meals</b>, days, months; go <b>to school / to work / home</b>", "<i>have dinner on Saturday · in April · go to work</i>"]], "8.5pt")}
{_dont([("The visitors love Hannibal. (in general)", "Visitors love Hannibal."), ("He is engineer.", "He's <b>an</b> engineer."), ("Mississippi is a long river.", "<b>The</b> Mississippi is a long river."), ("I live in the Brazil.", "I live in Brazil."), ("It's oldest cave in Missouri.", "It's <b>the</b> oldest cave in Missouri.")])}""",
    24, """<p>Portuguese uses the definite article for things in general (<i>the life is short</i> ✗), with names and countries (<i>the Brazil</i> ✗), and drops <i>a</i> with jobs. Ask the student: one of many, or exactly which one? Articles need regular review at every level.</p>""")


def noun_phrases(b):
    """A2 Unit 39: noun + noun, noun + preposition phrase, possessive 's / s', of for things."""
    b.page(f"""{b.sec("+", "Grammar reference: putting nouns together", "")}
<div class="box" style="margin-top:0"><h4>FOUR WAYS</h4>English joins nouns in four main ways: <b>noun + noun</b> (<i>a coffee cup</i>), <b>noun + preposition + noun</b> (<i>a story about a dog</i>), <b>'s</b> for people and animals (<i>Marcos's laptop</i>) and <b>of</b> for parts of things (<i>the back of the picture</i>).</div>
{_h("1. NOUN + NOUN: EVERYDAY THINGS")}
{_tbl(["rule", "examples"], [
    ["the <b>second</b> noun is the main thing; the first works like an <b>adjective</b>", "<i>milk chocolate</i> = a kind of chocolate · <i>chocolate milk</i> = a kind of milk"],
    ["the first noun is <b>singular</b>", "<i>a <b>shoe</b> store</i> (✗ shoes store) · <i>a <b>pencil</b> holder</i> · <i>a ten-<b>dollar</b> bill</i>"],
    ["<b>stress</b> the first noun", "<i>a KITchen table · a BUS stop · a BIRTHday cake</i>"]], "8.5pt")}
{_h("2. NOUN + PREPOSITION + NOUN: LESS USUAL THINGS")}
{_tbl(["", "examples"], [
    ["about · with · on · in · of (containers)", "<i>a story <b>about</b> a dog · the woman <b>with</b> the knife · the cake <b>on</b> the counter · a box <b>of</b> books</i>"]], "8.5pt")}
{_h("3. 'S AND OF: WHO OR WHAT IT BELONGS TO")}
{_tbl(["use", "examples"], [
    ["<b>'s</b>: people, animals, countries, organizations", "<i>Leo's ideas · Kate's dog · Brazil's coast · the company's website</i>"],
    ["plural owners ending in -s: <b>s'</b>", "<i>my parents' bedroom · the teachers' office</i> (irregular: <i>the children's school</i>)"],
    ["name ending in -s: <b>s's</b> or <b>s'</b>", "<i>Marcos's laptop</i> (also <i>Marcos' laptop</i>)"],
    ["<b>of</b>: things, places, parts", "<i>the back <b>of</b> the picture · the end <b>of</b> the story · the roof <b>of</b> the house</i>"]], "8.5pt")}
{_dont([("the laptop of Marcos", "Marcos's laptop"), ("the house's roof", "the roof of the house"), ("a shoes store", "a shoe store"), ("the kitchen's door", "the kitchen door"), ("a bike boy", "a boy with a bike")])}""",
    25, """<p>Portuguese puts the main noun first and links with <i>de</i>, so Brazilians say <i>the laptop of Marcos</i>, <i>a cup of coffee</i> when they mean the object (a <i>coffee cup</i> can be empty; a <i>cup of coffee</i> has coffee in it), or mix the order (<i>chocolate milk</i> vs <i>milk chocolate</i>). Ask: which is the main thing? It goes last.</p>""")


def quantifiers(b):
    """A2 Unit 41: countable/uncountable nouns; some, any, a few, a little, much, many, a lot of, too much/many, enough, plenty of."""
    b.page(f"""{b.sec("+", "Grammar reference: countable and uncountable nouns, quantifiers", "")}
<div class="box" style="margin-top:0"><h4>CAN YOU COUNT IT?</h4><b>Countable</b> nouns have a singular and a plural: <i>a chili, two chilies, an onion, onions</i>. <b>Uncountable</b> nouns have no plural and no <i>a/an</i>: <i>rice, milk, spinach, chicken</i> (the meat), <i>money, time, advice, bread</i>. To count them, use a container or unit: <i>a bag of spinach, a can of tomatoes, two pounds of chicken, a piece of advice</i>.</div>
{_h("1. QUANTIFIERS")}
{_tbl(["", "plural countable (onions)", "uncountable (rice)", "use"], [
    ["<b>some</b>", "<i>some onions</i>", "<i>some rice</i>", "positive sentences, offers and requests (<i>Would you like some…?</i>)"],
    ["<b>any</b>", "<i>any onions</i>", "<i>any rice</i>", "negatives and questions"],
    ["<b>a few / a little</b>", "<i>a few onions</i>", "<i>a little rice</i>", "a small amount (but enough)"],
    ["<b>many / much</b>", "<i>many onions</i>", "<i>much rice</i>", "mostly negatives and questions: <i>How many…? How much…?</i>"],
    ["<b>a lot of / lots of</b>", "<i>a lot of onions</i>", "<i>a lot of rice</i>", "positive sentences (more natural than <i>many / much</i>)"],
    ["<b>too many / too much</b>", "<i>too many onions</i>", "<i>too much rice</i>", "more than we want: a problem"],
    ["<b>enough</b>", "<i>enough onions</i>", "<i>enough rice</i>", "the amount we need"],
    ["<b>plenty of</b>", "<i>plenty of onions</i>", "<i>plenty of rice</i>", "more than enough, with extra: no problem"]], "8.2pt")}
{_h("2. FOOD: COUNTABLE OR UNCOUNTABLE?")}
<p class="small" style="margin:.5mm 0"><b>a chicken</b> (the animal) / <b>chicken</b> (the meat) · <b>a coffee, a juice, a cake</b> (one, for one person) / <b>coffee, juice, cake</b> (in general, or to share): <i>I'll have <b>a</b> coffee, please. · Do you want some cake?</i></p>
{_dont([("I need an advice.", "I need some advice. / a piece of advice"), ("How many money do you have?", "How <b>much</b> money do you have?"), ("I have many time.", "I have <b>a lot of</b> time."), ("We have plenty rice.", "We have plenty <b>of</b> rice."), ("There are too much people here.", "There are too <b>many</b> people here.")])}""",
    25, """<p>Some nouns are countable in Portuguese but uncountable in English: <i>advice, information, news, furniture, bread, money</i>. Brazilians also say <i>many money</i> and forget <i>of</i> after <i>plenty</i>. <i>A few / a little</i> sound positive; <i>few / little</i> (without <i>a</i>) mean "not enough".</p>""")


def advice_instructions(b):
    """A2 Unit 42: advice vs instructions: should, it's a good idea to, I recommend; must, have to, need to, can't, it's important that."""
    b.page(f"""{b.sec("+", "Grammar reference: advice and instructions", "")}
<div class="box" style="margin-top:0"><h4>A GOOD IDEA OR NECESSARY?</h4><b>Advice</b> = a good idea (you can choose). <b>Instructions</b> = necessary (you don't have a choice). Pharmacists, doctors and nurses use both, so listen carefully!</div>
{_h("1. ADVICE")}
{_tbl(["form", "grammar", "examples"], [
    ["<b>should / shouldn't</b>", "+ base form", "<i>You should check his temperature regularly. You shouldn't stay in the sun.</i>"],
    ["<b>it's a good idea to</b>", "+ base form", "<i>It's a good idea to do some eye exercises every day.</i>"],
    ["<b>I recommend</b>", "+ noun · + (that) you + base form", "<i>I recommend this sunscreen. I recommend (that) you buy two bottles.</i>"]], "8.5pt")}
{_h("2. INSTRUCTIONS")}
{_tbl(["form", "grammar", "examples"], [
    ["<b>must / have to / need to</b>", "must + base form · have to / need to + base form", "<i>You must take this before meals. You have to put more on every two hours. You need to call the doctor.</i>"],
    ["<b>can't / must not</b>", "+ base form", "<i>You can't drive while you're taking this medicine.</i>"],
    ["<b>it's important that</b>", "+ subject + verb (a clause)", "<i>It's important that you limit your time on the computer.</i>"]], "8.5pt")}
<p class="small" style="margin:.8mm 0"><b>Modal verbs</b> (<i>should, must, can't</i>) have no <i>to</i> after them and no <i>-s</i>: <i>She <b>must take</b></i> ✗ <i>She musts to take</i>. In everyday American English, <i>have to</i> is more common than <i>must</i>.<br>
<b>Check you understand:</b> <i>Sorry, could you repeat that? · So, let me check: I have to take two pills now and two before bed?</i></p>
{_dont([("You must to take one pill.", "You must <b>take</b> one pill."), ("She can't to drive.", "She can't <b>drive</b>."), ("I recommend you this.", "I recommend <b>this</b>. / I recommend (that) you try this."), ("It's important you must rest.", "It's important that you rest."), ("You should to drink water.", "You should <b>drink</b> water.")])}""",
    20, """<p>Brazilians often put <i>to</i> after modals (<i>must to, should to</i>) and say <i>I recommend you this</i>. Drill with a build-up chain: <i>should → should check → You should check → You should check his temperature → … regularly.</i></p>""")


def rules_modals(b):
    """A2 Unit 43: rules and choice: have to, must, can't, don't have to, can, should, be allowed to, be supposed to."""
    b.page(f"""{b.sec("+", "Grammar reference: talking about rules", "")}
<div class="box" style="margin-top:0"><h4>NECESSARY, NOT ALLOWED OR YOUR CHOICE?</h4>When we explain a game, a job or a school, we say what is <b>necessary</b>, what is <b>not allowed</b>, what is <b>not necessary</b> (your choice) and what is a <b>good idea</b>.</div>
{_h("1. THE FORMS")}
{_tbl(["meaning", "forms", "examples"], [
    ["<b>necessary</b>", "have to / has to · must", "<i>We have to take turns. It must be a real word.</i>"],
    ["<b>not allowed</b>", "can't · not allowed to · not supposed to", "<i>You can't say that. You're not allowed to give a clue. You're not supposed to tell me the word.</i>"],
    ["<b>not necessary</b> (you can choose)", "don't have to / doesn't have to", "<i>You don't have to wait to make a guess.</i>"],
    ["<b>allowed / possible</b>", "can · be allowed to", "<i>Can I say that? You're allowed to ask for a little help.</i>"],
    ["<b>a good idea</b> (advice)", "should / shouldn't", "<i>You should explain that rule at the beginning.</i>"]], "8.5pt")}
{_h("2. GRAMMAR")}
<ul class="small" style="margin:.5mm 0;line-height:1.5"><li><b>must, can, can't, should</b> + base form (no <i>to</i>, no <i>-s</i>): <i>He must say a letter.</i></li>
<li><b>have to, be allowed to, be supposed to</b> + <b>to</b> + base form, and they change: <i>She <b>has</b> to… · You'<b>re</b> not allowed to… · They <b>were</b> supposed to…</i></li>
<li><b>be supposed to</b> = the rule or what people expect (but people don't always follow it): <i>You're supposed to keep the word secret.</i></li></ul>
{_h("3. BIG DIFFERENCE: MUSTN'T vs DON'T HAVE TO")}
{_tbl(["can't / mustn't", "don't have to"], [["= it's not allowed: <i>You can't use your phone.</i>", "= it's not necessary, but you can if you want: <i>You don't have to start with A.</i>"]], "8.6pt")}
<p class="small" style="margin:.5mm 0"><b>Pronunciation:</b> <i>have to</i> /ˈhæftə/, <i>has to</i> /ˈhæstə/, <i>supposed to</i> /səˈpoʊstə/ (the d is silent), <i>allowed</i> /əˈlaʊd/.</p>
{_dont([("You must to wait.", "You must <b>wait</b>."), ("She have to choose a word.", "She <b>has</b> to choose a word."), ("You don't have to cheat! (not allowed)", "You <b>can't</b> cheat!"), ("You're not allow to look.", "You're not <b>allowed</b> to look."), ("You're suppose to listen.", "You're suppos<b>ed</b> to listen.")])}""",
    25, """<p>The key confusion: <i>don't have to</i> looks like "not allowed" to Brazilians (the direct translation into Portuguese can mean both). Make the student say the meaning out loud: necessary? not allowed? your choice? Also watch <i>allow / allowed</i> and <i>suppose / supposed</i> (the -ed is written but hard to hear).</p>""")


def purpose_method(b):
    """A2 Unit 44: purpose and method: to / in order to + base form, for + noun, by + verb-ing, because + clause."""
    b.page(f"""{b.sec("+", "Grammar reference: explaining how and why", "")}
<div class="box" style="margin-top:0"><h4>THE RESULT YOU WANT, HOW TO GET IT, AND WHY</h4>A life hack has two parts: the <b>result</b> you want (<i>white sneakers</i>) and <b>how</b> to get it (<i>use toothpaste</i>). Sometimes we also say <b>why</b> it works (<i>because…</i>).</div>
{_h("1. THE RESULT YOU WANT (PURPOSE)")}
{_tbl(["form", "grammar", "examples"], [
    ["<b>to</b>", "to + base form", "<i>Paint your sneakers with beeswax <b>to make</b> them waterproof.</i>"],
    ["<b>in order to</b>", "in order to + base form (more formal)", "<i><b>In order to remove</b> bad smells, put tea bags in your shoes.</i>"],
    ["<b>for</b>", "for + noun phrase", "<i><b>For super white sneakers</b>, use toothpaste.</i>"]], "8.5pt")}
{_h("2. HOW TO GET IT (METHOD)")}
{_tbl(["form", "grammar", "examples"], [
    ["<b>by</b>", "by + verb-ing", "<i>Keep your socks together <b>by putting</b> them in a mesh bag.</i>"]], "8.5pt")}
{_h("3. WHY (REASON)")}
{_tbl(["form", "grammar", "examples"], [
    ["<b>because</b>", "because + subject + verb", "<i>This works <b>because the ice melts</b> and turns into steam.</i>"]], "8.5pt")}
<p class="small" style="margin:.8mm 0"><b>Word order and commas:</b> result first → comma: <i>To fix a zipper, use a pencil.</i> · how first → no comma: <i>Use a pencil to fix a zipper.</i><br>
<b>for</b> + noun, never for + verb: <i>I came here <b>to learn</b> English.</i> ✗ <i>for learn</i> · <b>to</b> answers "Why?": <i>Why did you go to the store? <b>To buy</b> tea bags.</i></p>
{_dont([("I came here for learn English.", "I came here <b>to learn</b> English."), ("Clean it by use a toothbrush.", "Clean it by <b>using</b> a toothbrush."), ("For to fix a zipper, use a candle.", "<b>To</b> fix a zipper, use a candle."), ("I study English for get a better job.", "I study English <b>to get</b> a better job."), ("It works because of the ice melts.", "It works <b>because</b> the ice melts.")])}""",
    20, """<p>The most common Brazilian mistake in this area is <i>for</i> + verb (<i>for learn, for get</i>), because Portuguese uses one word for both purpose and benefit. Drill: <i>Why are you studying English? To…</i></p>""")


def passive_present(b):
    """A2 Unit 45: present simple passive: am/is/are + past participle; by + agent; active vs passive; irregular participles."""
    b.page(f"""{b.sec("+", "Grammar reference: the passive (present simple)", "")}
<div class="box" style="margin-top:0"><h4>ACTIVE OR PASSIVE?</h4><b>Active:</b> the subject does the action: <i><b>Marlon</b> creates the models.</i> <b>Passive:</b> the subject receives the action: <i><b>The models</b> are created.</i> We use the passive when the action is more important than who does it, or when we don't know or don't care who does it.</div>
{_h("1. FORM: AM / IS / ARE + PAST PARTICIPLE")}
{_tbl(["", "singular", "plural"], [
    ["<b>positive</b>", "<i>The game <b>is tested</b>.</i>", "<i>The videos <b>are made</b>.</i>"],
    ["<b>negative</b>", "<i>The budget <b>isn't agreed</b> yet.</i>", "<i>The bugs <b>aren't found</b> easily.</i>"],
    ["<b>question</b>", "<i><b>Is</b> the game <b>tested</b> by players?</i>", "<i>How <b>are</b> the videos <b>made</b>?</i>"]], "8.5pt")}
{_h("2. ACTIVE → PASSIVE")}
{_tbl(["active", "passive"], [
    ["<i>Annie <b>produces</b> the artwork.</i>", "<i>The artwork <b>is produced</b> (by Annie).</i>"],
    ["<i>Lots of people <b>test</b> the game.</i>", "<i>The game <b>is tested</b> by lots of people.</i>"]], "8.5pt")}
<p class="small" style="margin:.8mm 0">The object of the active sentence becomes the subject of the passive. Use <b>by</b> + person only when it's important or interesting.<br>
<b>Processes</b> and <b>formal texts</b> often use the passive: <i>First the coffee beans <b>are picked</b>. Then they <b>are dried</b> in the sun…</i></p>
{_h("3. PAST PARTICIPLES")}
<p class="small" style="margin:.5mm 0"><b>regular:</b> agree → agreed, test → tested, record → recorded · <b>irregular:</b> choose → <b>chosen</b>, find → <b>found</b>, make → <b>made</b>, put → <b>put</b>, write → <b>written</b>, build → <b>built</b>, send → <b>sent</b>, take → <b>taken</b></p>
{_dont([("The game is test by players.", "The game is <b>tested</b> by players."), ("The videos is made.", "The videos <b>are</b> made."), ("The budget agreed first.", "The budget <b>is</b> agreed first."), ("The artwork is produced for Annie.", "The artwork is produced <b>by</b> Annie."), ("The target audience is choosed.", "The target audience is <b>chosen</b>.")])}""",
    20, """<p>Brazilians often forget <i>be</i> (<i>The budget agreed</i>), use the base form instead of the participle (<i>is test</i>), or use <i>for</i> instead of <i>by</i>. Only the present simple passive is practiced here; other tenses come at B1.</p>""")


def phrasal_verbs(b):
    """A2 Unit 46: phrasal verbs: form, meaning, grammar; four types; separable with pronouns."""
    b.page(f"""{b.sec("+", "Grammar reference: phrasal verbs", "")}
<div class="box" style="margin-top:0"><h4>VERB + PARTICLE</h4>A <b>phrasal verb</b> is a verb + a <b>particle</b> (a small word like <i>up, out, at, in, down, on</i>). The meaning is often different from the verb alone: <i>pick</i> (choose) → <i>pick up</i> (go and get) → <i>pick at</i> (eat very little). Learn three things: the <b>form</b>, the <b>meaning</b> and the <b>grammar</b>.</div>
{_h("1. FOOD PHRASAL VERBS FROM THIS UNIT")}
{_tbl(["phrasal verb", "meaning", "example"], [
    ["<b>eat out</b>", "have a meal in a restaurant", "<i>We eat out on special occasions.</i>"],
    ["<b>pick up</b>", "go and get something quickly", "<i>I'll pick up some takeout.</i>"],
    ["<b>pig out</b> (informal)", "eat a lot", "<i>We always pig out at Grandma's.</i>"],
    ["<b>pick at</b>", "eat very little, without enjoying it", "<i>She picked at her salad.</i>"],
    ["<b>cut down on</b> / <b>give up</b>", "use less of / stop completely", "<i>I'm cutting down on sugar. He gave up meat.</i>"],
    ["<b>heat up</b> / <b>turn up</b>", "make hot / make stronger", "<i>Heat up the soup. Turn up the heat.</i>"],
    ["<b>cut up</b> / <b>mix in</b>", "cut into small pieces / add and mix", "<i>Cut up the strawberries and mix them in.</i>"]], "8.2pt")}
{_h("2. FOUR TYPES")}
{_tbl(["type", "grammar", "examples"], [
    ["1 no object", "verb + particle", "<i>Let's eat out. We pigged out.</i>"],
    ["2 object, can't separate", "verb + particle + object", "<i>Don't pick at your food.</i> ✗ <i>pick your food at</i>"],
    ["3 object, can separate", "verb + object + particle / verb + particle + object", "<i>Cut up the onions. / Cut the onions up.</i>"],
    ["4 three parts", "verb + 2 particles + object", "<i>I'm cutting down on snacks.</i>"]], "8.2pt")}
<p class="small" style="margin:.8mm 0"><b>Pronouns with type 3:</b> you <b>must</b> separate: <i>Cut <b>them</b> up.</i> ✗ <i>Cut up them.</i> · <i>Heat <b>it</b> up.</i> ✗ <i>Heat up it.</i><br>
Not sure if it separates? Put the noun <b>after</b> the particle: <i>I gave up chocolate.</i> That order is always safe with a noun.</p>
{_dont([("Heat up it, please.", "Heat <b>it</b> up, please."), ("Mix in them.", "Mix <b>them</b> in."), ("Let's eat up tonight.", "Let's eat <b>out</b> tonight."), ("I'm cutting down sugar.", "I'm cutting down <b>on</b> sugar."), ("Stop picking your food at.", "Stop picking <b>at</b> your food.")])}""",
    25, """<p>Phrasal verbs are very common in spoken and informal written American English. Encourage the student to keep a phrasal verb notebook with three columns: form, meaning, example sentence. A good learner's dictionary shows if a phrasal verb separates.</p>""")


def question_forms(b):
    """A2 Unit 47: questions in all tenses: do/does/did in simple forms, inversion with be/have/will/would/going to, subject questions, intonation."""
    b.page(f"""{b.sec("+", "Grammar reference: making questions", "")}
<div class="box" style="margin-top:0"><h4>QUESTION WORD + AUXILIARY + SUBJECT + VERB</h4>Most English questions follow this order: <b>(question word) + auxiliary + subject + main verb</b>. The auxiliary changes with the tense.</div>
{_h("1. SIMPLE FORMS: ADD DO / DOES / DID")}
{_tbl(["tense", "question", "auxiliary"], [
    ["present simple", "<i>How many rings <b>does</b> Saturn <b>have</b>?</i>", "do / does + base form"],
    ["past simple", "<i>When <b>did</b> the last dodo <b>die</b>?</i>", "did + base form"],
    ["used to", "<i>What <b>did</b> people <b>use to</b> believe?</i>", "did + use to (no -d)"]], "8.5pt")}
{_h("2. MULTI-WORD FORMS: CHANGE THE ORDER")}
{_tbl(["tense", "statement", "question"], [
    ["present continuous", "<i>The Earth <b>is</b> moving.</i>", "<i>How fast <b>is</b> the Earth moving?</i>"],
    ["present perfect", "<i>They <b>have</b> sent robots.</i>", "<i>Where <b>have</b> they sent robots?</i>"],
    ["will (prediction)", "<i>It <b>will</b> approach Earth.</i>", "<i>When <b>will</b> it approach Earth?</i>"],
    ["going to (plan)", "<i>It<b>'s</b> going to travel to Titan.</i>", "<i>Where <b>is</b> it going to travel?</i>"],
    ["second conditional", "<i>They <b>would</b> weigh 20 pounds.</i>", "<i>What <b>would</b> they weigh?</i>"]], "8.5pt")}
{_h("3. SUBJECT QUESTIONS: NO AUXILIARY")}
<p class="small" style="margin:.5mm 0">When <b>who, what</b> or <b>which</b> is the subject, use statement word order: <i><b>Who discovered</b> the galaxies?</i> (Hubble discovered them.) · <i><b>Which country is going to send</b> people to Mars?</i> Compare: <i>Who <b>did</b> Hubble <b>work</b> with?</i> (object question)</p>
<p class="small" style="margin:.5mm 0"><b>Intonation:</b> yes/no questions usually go <b>up</b> ↗ (<i>Are you ready?</i>); wh- questions usually go <b>down</b> ↘ (<i>Where do you live?</i>).</p>
{_dont([("How many rings Saturn has?", "How many rings <b>does</b> Saturn <b>have</b>?"), ("Who did discover the galaxies?", "Who <b>discovered</b> the galaxies?"), ("Where you are going?", "Where <b>are you</b> going?"), ("Did you used to play?", "Did you <b>use</b> to play?"), ("What will it to do?", "What will it <b>do</b>?")])}""",
    20, """<p>Portuguese makes many questions with intonation only, so Brazilians often keep statement order (<i>Where you live?</i>) or add <i>did</i> to subject questions. Drill a few questions in each tense and keep the intonation rule.</p>""")


def opinion_essay(b):
    """A2 Unit 48: writing an opinion essay: structure, opinion phrases, linking words, checklist."""
    b.page(f"""{b.sec("+", "Language reference: writing an opinion essay", "")}
<div class="box" style="margin-top:0"><h4>WHAT IS AN ESSAY?</h4>An essay (or composition) looks at the <b>positive and negative sides</b> of an issue and gives your <b>opinion</b>. Exams like the TOEIC Writing test, Cambridge and IELTS ask for this kind of text.</div>
{_h("1. STRUCTURE")}
{_tbl(["paragraph", "what to do", "example"], [
    ["<b>1 introduction</b>", "the general topic + why it matters; one question can focus the point", "<i>Organic food is becoming more popular… Do we really need to eat organic food?</i>"],
    ["<b>2 one side</b>", "reasons and examples for", "<i>Organic food has several benefits. First of all, …</i>"],
    ["<b>3 the other side</b>", "reasons and examples against", "<i>However, finding organic food can be difficult…</i>"],
    ["<b>4 conclusion</b>", "your opinion; a suggestion or advice", "<i>In conclusion, you should buy organic food if…</i>"]], "8.2pt")}
{_h("2. USEFUL LANGUAGE")}
{_tbl(["function", "phrases"], [
    ["<b>opinion</b>", "<i>In my opinion, · From my point of view, · As far as I'm concerned, · Personally, I think… · If you ask me, (informal)</i>"],
    ["<b>adding</b>", "<i>In addition, · Also, · First of all, · Secondly, · Another problem is…</i>"],
    ["<b>contrast</b>", "<i>However, · On the other hand, · but</i>"],
    ["<b>reason / example</b>", "<i>because · This is because… · For example, · For instance,</i>"],
    ["<b>concluding</b>", "<i>In conclusion, · To conclude, · All in all,</i>"]], "8.2pt")}
<p class="small" style="margin:.8mm 0"><b>Checklist:</b> one topic per paragraph · reasons + examples for each point · only <b>one</b> question (in the introduction) · a clear opinion at the end · a range of grammar from Units 37–47 (gerunds, articles, passives, quantifiers, phrasal verbs) · no contractions in formal essays · check spelling and punctuation at the end.</p>
{_dont([("In my opinion I think organic food is good.", "In my opinion, organic food is good."), ("However organic food is expensive.", "However, organic food is expensive."), ("For example the apples.", "For example, some apples travel very far."), ("I don't agree. Why? Because…", "(one question only, in the introduction)"), ("It's gonna be better.", "It is going to be better.")])}""",
    20, """<p>Brazilian students often write very long sentences, use <i>In my opinion I think</i> (repetition), forget commas after linking words, and ask many rhetorical questions. Focus on structure first, then language.</p>""")


def passive_past(b):
    """A2 Unit 49: past simple passive: was/were + past participle; by; questions; present vs past passive."""
    b.page(f"""{b.sec("+", "Grammar reference: the passive (past simple)", "")}
<div class="box" style="margin-top:0"><h4>WHAT HAPPENED (NOT WHO DID IT)</h4>Unit 45 used the present passive for processes (<i>The game <b>is tested</b></i>). We use the <b>past passive</b> for history: buildings, inventions, events. The focus is on the thing, not the person: <i>Brasília <b>was built</b> in less than four years.</i></div>
{_h("1. FORM: WAS / WERE + PAST PARTICIPLE")}
{_tbl(["", "singular", "plural"], [
    ["<b>positive</b>", "<i>The statue <b>was inaugurated</b> in 1931.</i>", "<i>The buildings <b>were designed</b> by Niemeyer.</i>"],
    ["<b>negative</b>", "<i>It <b>wasn't built</b> in Rio.</i>", "<i>They <b>weren't finished</b> on time.</i>"],
    ["<b>question</b>", "<i>When <b>was</b> the stadium <b>opened</b>?</i>", "<i><b>Were</b> the plans <b>drawn</b> by Costa?</i>"]], "8.5pt")}
{_h("2. PRESENT OR PAST PASSIVE?")}
{_tbl(["present: is / are + participle", "past: was / were + participle"], [
    ["<i>Portuguese <b>is spoken</b> in Brazil.</i> (now, in general)", "<i>The 14-bis <b>was flown</b> in Paris in 1906.</i> (finished, in the past)"],
    ["<i>Coffee <b>is grown</b> in Minas Gerais.</i>", "<i>The Maracanã <b>was opened</b> in 1950.</i>"]], "8.5pt")}
{_h("3. BY + PERSON, AND QUESTIONS WITH WHO")}
<p class="small" style="margin:.5mm 0">Add <b>by</b> when the person is important: <i>The city was planned <b>by Lúcio Costa</b>.</i> · Ask: <i><b>Who was</b> it designed <b>by</b>?</i> (informal) · <i><b>By whom was</b> it designed?</i> (very formal) · Active: <i>Who designed it?</i><br>
<b>Irregular participles:</b> build → <b>built</b>, choose → <b>chosen</b>, fly → <b>flown</b>, draw → <b>drawn</b>, write → <b>written</b>, steal → <b>stolen</b>, paint → painted, invent → invented, discover → discovered</p>
{_dont([("The statue built in 1931.", "The statue <b>was</b> built in 1931."), ("The buildings was designed by Niemeyer.", "The buildings <b>were</b> designed…"), ("It was flied in Paris.", "It was <b>flown</b> in Paris."), ("When was opened the stadium?", "When <b>was the stadium opened</b>?"), ("It was invented for Santos-Dumont.", "…invented <b>by</b> Santos-Dumont.")])}""",
    20, """<p>This unit extends Unit 45 (present passive) into the past and leads into B1. Typical errors: no <i>was/were</i>, wrong agreement (<i>the buildings was</i>), regular endings on irregular verbs (<i>flied, builded</i>) and question word order.</p>""")


def getting_to_know(b):
    """B1 Unit 01: getting-to-know-you questions across tenses; showing interest; reply questions."""
    b.page(f"""{b.sec("+", "Grammar reference: getting to know someone", "")}
<div class="box" style="margin-top:0"><h4>THE RIGHT QUESTION FOR THE RIGHT TIME</h4>When we meet someone new, we ask about facts, experiences, the present and the past. Each kind of question uses a different tense.</div>
{_h("1. QUESTIONS AND TENSES")}
{_tbl(["we ask about…", "tense", "examples"], [
    ["<b>general facts</b>", "present simple", "<i>Where do you come from? What do you do (for a living)? Do you travel much?</i>"],
    ["<b>experiences</b> (any time in your life)", "present perfect", "<i>Have you ever been to Peru? Have you been to Brazil before?</i>"],
    ["<b>duration</b> up to now", "present perfect continuous", "<i>How long have you been learning English?</i> → <i>For ten years.</i>"],
    ["<b>temporary situations</b> and plans", "present continuous", "<i>Where are you staying? How long are you here for?</i>"],
    ["<b>a finished past event</b>", "past simple", "<i>When did you arrive? Where did you grow up?</i>"],
    ["<b>first time</b>", "is this your first…?", "<i>Is this your first time in Chicago?</i>"]], "8.2pt")}
{_h("2. SHOWING INTEREST")}
{_tbl(["technique", "examples"], [
    ["<b>expressions</b>", "<i>Really? · Wow! · That sounds interesting. · That's a shame. · It's a small world!</i>"],
    ["<b>echo</b> (repeat a key word with rising intonation ↗)", "<i>An English teacher? · On Monday? · Korea?</i>"],
    ["<b>reply questions</b> (auxiliary + pronoun ↗)", "<i>I work at a hospital. → Do you? · I've been to Japan. → Have you? · I went last year. → Did you?</i>"],
    ["<b>follow-up questions</b>", "<i>Whereabouts? · Do you enjoy it? · Are you any good?</i>"]], "8.2pt")}
<p class="small" style="margin:.8mm 0"><b>Since or for?</b> <i>for</i> + a period (<i>for ten years</i>) · <i>since</i> + a starting point (<i>since 2016</i>). <b>Ever</b> goes before the past participle: <i>Have you <b>ever</b> been…?</i> If you say <i>when</i>, use the past simple: <i>I went there <b>two years ago</b>.</i></p>
{_dont([("How long are you learning English?", "How long <b>have you been learning</b> English?"), ("Did you ever go to Italy?", "<b>Have you ever been</b> to Italy?"), ("I have been to Peru in 2024.", "I <b>went</b> to Peru in 2024."), ("Where you come from?", "Where <b>do you</b> come from?"), ("What do you do? I'm working as a doctor. (permanent)", "I <b>work</b> as a doctor.")])}""",
    25, """<p>B1 opens with a tense review in a social context. Brazilians often use the present simple or continuous for duration (<i>How long are you studying…?</i>) and use the present perfect with past time words. Reply questions are new and very natural in American English.</p>""")


def describing_character(b):
    """B1 Unit 02: describing personality: frequency adverbs, can be, tend to, seem, softening."""
    b.page(f"""{b.sec("+", "Grammar reference: describing character", "")}
<div class="box" style="margin-top:0"><h4>WHAT'S SHE LIKE?</h4><i>What's she like?</i> asks about personality. <i>What does she look like?</i> asks about appearance. <i>What does she like?</i> asks about her interests.</div>
{_h("1. HOW OFTEN? ADVERBS OF FREQUENCY")}
{_tbl(["position", "examples"], [
    ["<b>after</b> the verb <i>be</i>", "<i>She's <b>usually</b> cheerful. He's <b>never</b> boring. They're <b>often</b> late.</i>"],
    ["<b>before</b> the main verb", "<i>He <b>always</b> leaves his clothes on the floor. She <b>rarely</b> gets angry.</i>"],
    ["<b>after</b> the first auxiliary", "<i>She has <b>always</b> been generous. He can <b>sometimes</b> be moody.</i>"],
    ["<i>sometimes / usually</i> can also start a sentence", "<i><b>Sometimes</b> he can be a bit moody.</i>"]], "8.2pt")}
{_h("2. TYPICAL BEHAVIOR AND FIRST IMPRESSIONS")}
{_tbl(["structure", "meaning", "examples"], [
    ["<b>can be</b> + adjective", "this is sometimes true of the person", "<i>He can be a bit moody in the morning.</i>"],
    ["<b>tend to</b> + infinitive", "this usually happens", "<i>She tends to honk a lot. He tends to be late.</i>"],
    ["<b>seem</b> + adjective", "a first impression; maybe not true", "<i>She seems a bit cold at first.</i>"],
    ["<b>deep down</b>", "the real personality inside", "<i>Deep down, she's really kind.</i>"]], "8.2pt")}
{_h("3. SOFTENING: SOUNDING POLITE")}
{_tbl(["structure", "examples"], [
    ["<b>a bit / a little</b> + negative adjective", "<i>He's a bit lazy. She can be a little impatient.</i>"],
    ["<b>not very</b> + positive adjective", "<i>He's not very tidy.</i> (softer than <i>He's messy.</i>) <i>She isn't very patient.</i>"],
    ["<b>…, though</b> (at the end, spoken)", "<i>She's really generous. She's a bit impatient, though.</i>"]], "8.2pt")}
{_dont([("She is a bit friendly.", "She's <b>very / really</b> friendly. (<i>a bit</i> + negative only)"), ("Always she is late.", "She is <b>always</b> late."), ("He tends to being late.", "He tends <b>to be</b> late."), ("He is a person very kind.", "He's a <b>very kind person</b>."), ("What is she like? – She likes pizza.", "– She's friendly and funny.")])}""",
    25, """<p>Brazilians often put adverbs of frequency at the start of the sentence (<i>Always she…</i>), use <i>a bit</i> with positive adjectives, and confuse <i>What's she like?</i> with <i>What does she like?</i> Softening is very important in American English: direct negative adjectives (<i>He's lazy.</i>) can sound rude.</p>""")


def past_present_review(b):
    """B1 Unit 03: tense review: present simple, past simple, present perfect, used to."""
    b.page(f"""{b.sec("+", "Grammar reference: past and present", "")}
<div class="box" style="margin-top:0"><h4>FOUR TENSES TO TELL A LIFE STORY</h4>When we talk about someone's life, we mix the present (what is true now), the past (finished events and old habits) and the present perfect (experiences and results up to now).</div>
{_h("1. THE FOUR TENSES")}
{_tbl(["tense", "use", "examples"], [
    ["<b>present simple</b>", "routines and states now", "<i>He lives in Brazil. I don't eat out very often these days.</i>"],
    ["<b>past simple</b>", "finished events at a known time", "<i>He became a grandmaster in 1972. I went to the movies last night.</i>"],
    ["<b>present perfect</b>", "experiences (no time given), recent events, results now", "<i>Brazil has produced great players. I've just finished. Have you ever met him?</i>"],
    ["<b>used to</b> + infinitive", "past habits and states that are not true now", "<i>People used to compare him to Fischer. I used to smoke.</i>"]], "8.2pt")}
{_h("2. PAST SIMPLE OR PRESENT PERFECT? TIME EXPRESSIONS")}
{_tbl(["past simple", "present perfect"], [
    ["<i>yesterday · last week · in 1979 · two years ago · when I was a child</i>", "<i>ever · never · just · already · yet · so far · since 2020 · for three years</i>"],
    ["<i>I <b>saw</b> her last week.</i>", "<i>I <b>haven't seen</b> her for a long time.</i>"]], "8.2pt")}
{_h("3. USED TO: FORMS")}
{_tbl(["form", "examples"], [
    ["affirmative", "<i>I <b>used to</b> play chess every day.</i>"],
    ["negative", "<i>I <b>didn't use to</b> like soccer.</i> (or <i>I never used to…</i>)"],
    ["question", "<i><b>Did</b> you <b>use to</b> play an instrument?</i>"],
    ["now: present simple", "<i>I used to live in Rio. Now I <b>live</b> in São Paulo.</i>"]], "8.2pt")}
<p class="small" style="margin:.8mm 0"><b>Used to</b> is only for the past. For present habits, use the present simple (<i>I usually…</i>). For a single past event, use the past simple, not <i>used to</i>: <i>In 1970, he <b>drew</b> a game against Fischer.</i> Don't confuse it with <b>be used to</b> + -ing (= be accustomed to): <i>I'm used to waking up early.</i></p>
{_dont([("I have been to Rio last year.", "I <b>went</b> to Rio last year."), ("I use to play soccer when I was a kid.", "I <b>used to</b> play…"), ("Did you used to play?", "Did you <b>use to</b> play?"), ("I'm used to play chess on Sundays.", "I <b>used to play</b> (past) / I <b>usually play</b> (now)…"), ("I know him since 2015.", "I<b>'ve known</b> him since 2015.")])}""",
    25, """<p>Brazilians often use the present perfect with finished time (<i>I have been… last year</i>), write <i>use to</i> in affirmative sentences, and confuse <i>used to</i> with <i>be used to</i>. Remind students that <i>used to</i> and <i>use to</i> sound the same: /ˈjuːstə/.</p>""")


def describing_appearance(b):
    """B1 Unit 04: describing appearance: look / look like, be / have, modifiers, word order."""
    b.page(f"""{b.sec("+", "Grammar reference: describing appearance", "")}
<div class="box" style="margin-top:0"><h4>FOUR DIFFERENT QUESTIONS</h4><i>What does she <b>look like</b>?</i> → appearance (<i>She's tall, with red hair.</i>) · <i>What's she <b>like</b>?</i> → personality (<i>She's friendly.</i>) · <i>How is she?</i> → health and mood now (<i>She's fine, thanks.</i>) · <i>What does she <b>like</b>?</i> → interests (<i>She likes the beach.</i>)</div>
{_h("1. BE, HAVE OR WITH?")}
{_tbl(["structure", "use", "examples"], [
    ["<b>be</b> + adjective", "age, height, build, skin", "<i>She's tall and slim. He's in his early forties. She's tanned.</i>"],
    ["<b>have / have got</b> + noun", "hair, eyes, face, beard, glasses", "<i>She has (she's got) curly hair. He has a beard.</i>"],
    ["noun + <b>with</b>", "to identify a person", "<i>the woman <b>with</b> red hair · a man <b>with</b> a mustache</i>"],
    ["<b>wear</b>", "glasses, makeup, clothes", "<i>She wears glasses. He's wearing a blue jacket.</i>"]], "8.2pt")}
{_h("2. LOOK, LOOK LIKE, SEEM")}
{_tbl(["structure", "examples"], [
    ["<b>look</b> + adjective", "<i>She looks tired. He looks younger than he is.</i>"],
    ["<b>look like</b> + noun", "<i>She looks like a college professor. He looks like his father.</i>"],
    ["<b>seem</b> + adjective (impression)", "<i>He seems a little nervous.</i>"]], "8.2pt")}
{_h("3. HOW MUCH? MODIFIERS AND APPROXIMATION")}
{_tbl(["strong", "medium", "soft (for negative ideas)", "approximate"], [
    ["<i>extremely · really · very</i>", "<i>quite · fairly · pretty</i>", "<i>a bit · a little · slightly</i>", "<i>in her early / mid / late forties · thirtyish · tallish</i>"]], "8.2pt")}
<p class="small" style="margin:.8mm 0"><b>Word order for hair:</b> length → style → color + <i>hair</i>: <i>long straight dark hair · short curly gray hair</i>. <b>Hair</b> is uncountable: <i>Her hair <b>is</b> red.</i> (A <i>hair</i> = one single hair.) In American English, <i>rather</i> is less common than <i>quite</i>, <i>pretty</i> or <i>a bit</i>.</p>
{_dont([("She has forty years.", "She's forty. / She's in her forties."), ("He has a long hair. Her hairs are red.", "He has long hair. Her hair is red."), ("He is with a beard.", "He has a beard."), ("She looks like tired.", "She looks tired. / She looks like her mom."), ("He's moreno.", "He has dark hair / brown skin. / He's tanned."), ("She's a bit pretty.", "She's quite / really pretty.")])}""",
    25, """<p>Brazilians translate <i>ter</i> for age, use <i>hairs</i> as a plural, add <i>like</i> after <i>look</i> before an adjective, and look for one word for <i>moreno/moreninho</i>: in English we need to say if it is the hair, the skin or a tan. Remind the student that comments on weight and age need polite language.</p>""")


def verb_patterns(b):
    """B1 Unit 05: verb patterns: infinitive or -ing."""
    b.page(f"""{b.sec("+", "Grammar reference: infinitive or -ing?", "")}
<div class="box" style="margin-top:0"><h4>VERB + VERB</h4>When one verb follows another, the second verb is an <b>infinitive</b> (<i>to run</i>), an <b>-ing form</b> (<i>running</i>) or a <b>bare infinitive</b> (<i>run</i>). It depends on the <b>first</b> verb, so learn the patterns as chunks: <i>decide to do · enjoy doing · help someone do</i>.</div>
{_h("1. THE FOUR MAIN PATTERNS")}
{_tbl(["pattern", "common verbs", "examples"], [
    ["verb + <b>to</b> + infinitive", "<i>agree, decide, hope, learn, manage, need, plan, promise, refuse, want</i>", "<i>He <b>managed to set</b> a world record. I <b>hope to finish</b>.</i>"],
    ["verb + <b>-ing</b>", "<i>avoid, can't stand, consider, enjoy, finish, give up, keep, mind, miss, practice, suggest</i>", "<i>He <b>kept competing</b>. I <b>gave up smoking</b>.</i>"],
    ["verb + <b>object</b> + <b>to</b> + infinitive", "<i>advise, allow, ask, encourage, expect, invite, persuade, remind, teach, tell, want</i>", "<i>He <b>encouraged her to start</b>. I <b>want you to come</b>.</i>"],
    ["verb + infinitive or -ing, <b>same meaning</b>", "<i>begin, continue, hate, like, love, prefer, start</i>", "<i>It <b>started to rain</b>. / It <b>started raining</b>.</i>"]], "8.2pt")}
{_h("2. DIFFERENT MEANING: STOP, REMEMBER, FORGET, TRY")}
{_tbl(["verb", "+ -ing", "+ to + infinitive"], [
    ["<b>stop</b>", "<i>He stopped running.</i> (he didn't run anymore)", "<i>He stopped to drink.</i> (he stopped running in order to drink)"],
    ["<b>remember</b>", "<i>I remember running my first race.</i> (a memory)", "<i>Remember to drink water.</i> (don't forget to do it)"],
    ["<b>forget</b>", "<i>I'll never forget finishing.</i> (a memory)", "<i>I forgot to set my alarm.</i> (I didn't do it)"],
    ["<b>try</b>", "<i>Try running in the morning.</i> (an experiment)", "<i>I tried to finish, but I couldn't.</i> (make an effort)"]], "8.2pt")}
{_h("3. OTHER RULES")}
{_tbl(["rule", "examples"], [
    ["purpose (why?) → <b>to</b> + infinitive", "<i>I run <b>to stay</b> fit.</i> (not <s>for stay</s>)"],
    ["after a preposition → <b>-ing</b>", "<i>I'm interested <b>in running</b>. She's good <b>at swimming</b>. Thanks <b>for helping</b>.</i>"],
    ["<b>make, let, help</b> + object + bare infinitive", "<i>My coach makes me <b>run</b> hills. It helps him (to) <b>avoid</b> injuries.</i>"]], "8.2pt")}
{_dont([("I'm thinking to run a marathon.", "I'm thinking <b>of running</b> a marathon."), ("I want that you come.", "I want <b>you to come</b>."), ("I go to the park for run.", "I go to the park <b>to run</b>."), ("I look forward to see you.", "I look forward to <b>seeing</b> you.")])}""",
    25, """<p>Brazilians often use <i>for</i> + infinitive for purpose (<i>I run for stay fit</i>), say <i>I want that you come</i>, and use the infinitive after prepositions (<i>look forward to see</i>). The verb patterns must be learned with each verb; encourage the student to keep a list in their notebook.</p>""")


def talking_about_work(b):
    """B1 Unit 06: talking about work: job phrases, obligation and necessity."""
    b.page(f"""{b.sec("+", "Grammar reference: talking about work", "")}
<div class="box" style="margin-top:0"><h4>IMPERSONAL YOU</h4>When we describe a job in general, we often use <b>you</b> for "any person": <i>For this job, <b>you</b> need a degree. <b>You</b> have to be patient.</i> It doesn't mean the listener.</div>
{_h("1. JOB PHRASES AND THE FORM THAT FOLLOWS")}
{_tbl(["phrase", "followed by", "examples"], [
    ["<b>I work as</b> …", "a / an + job", "<i>I work as <b>a</b> doctor. She works as <b>an</b> engineer.</i>"],
    ["<b>I work for / in / from</b> …", "company / place / home", "<i>I work <b>for</b> a bank. He works <b>in</b> marketing. I work <b>from</b> home.</i>"],
    ["<b>I'm responsible for</b> … · <b>I'm good at</b> …", "-ing (after a preposition)", "<i>I'm responsible for <b>training</b> new staff.</i>"],
    ["<b>It's my job to</b> … · <b>I need to</b> …", "infinitive", "<i>It's my job <b>to fix</b> problems.</i>"],
    ["<b>It can get</b> … · <b>I find it</b> …", "adjective", "<i>It can get <b>hectic</b>. I find it <b>rewarding</b>.</i>"],
    ["<b>He'd make a good</b> …", "job (= he has the right qualities)", "<i>She'd make a good teacher. She's so patient.</i>"]], "8.2pt")}
{_h("2. OBLIGATION AND NECESSITY")}
{_tbl(["form", "meaning", "examples"], [
    ["<b>have to / need to</b>", "it's necessary (a rule or a fact of the job)", "<i>You have to work shifts. I need to wear a uniform.</i>"],
    ["<b>must</b>", "it's necessary (strong, often written rules or personal feeling)", "<i>Staff must wash their hands. I must call my mom.</i>"],
    ["<b>don't have to / don't need to</b>", "it isn't necessary (you can choose)", "<i>I don't have to wear a suit.</i>"],
    ["<b>mustn't</b>", "it's not allowed / a bad idea", "<i>You mustn't panic. You mustn't use your phone here.</i>"],
    ["<b>can / be allowed to</b>", "permission", "<i>I can work from home. We're allowed to leave early on Fridays.</i>"],
    ["<b>had to / didn't have to</b>", "past (there is no past of <i>must</i>)", "<i>I had to work last Sunday.</i>"]], "8.2pt")}
<p class="small" style="margin:.8mm 0"><b>Questions:</b> <i>Do you have to work on weekends?</i> (not <s>Have you to…?</s>). In American English, <i>have to</i> is much more common than <i>must</i> in conversation.</p>
{_dont([("I work as doctor.", "I work as <b>a</b> doctor."), ("I'm responsible to answer the phone.", "I'm responsible <b>for answering</b>…"), ("You don't must wear a tie.", "You <b>don't have to</b> wear a tie."), ("I work in a company of software.", "I work <b>for a software company</b>."), ("I'm formed in law.", "I <b>have a degree</b> in law. / I <b>studied</b> law.")])}""",
    25, """<p>Brazilians often drop the article (<i>I'm engineer</i>), use the infinitive after <i>responsible for</i>, and confuse <i>don't have to</i> (not necessary) with <i>mustn't</i> (not allowed): the two have very different meanings. Also check <i>work for</i> (a company) and <i>work in</i> (a place or department).</p>""")


def present_perfect_continuous(b):
    """B1 Unit 07: present perfect continuous with for / since; vs present perfect simple."""
    b.page(f"""{b.sec("+", "Grammar reference: the present perfect continuous", "")}
<div class="box" style="margin-top:0"><h4>WHAT IS IT?</h4>We use the present perfect continuous for an activity that <b>started in the past and continues now</b> (or has just stopped), especially to say <b>how long</b>: <i>I've been living in São Paulo for three months.</i> (I started three months ago, and I still live here.)</div>
{_h("1. FORM: have / has + been + -ing")}
{_tbl(["", "examples"], [
    ["<b>positive</b>", "<i>I<b>'ve been taking</b> classes since July. She<b>'s been working</b> here for two years.</i>"],
    ["<b>negative</b>", "<i>I <b>haven't been sleeping</b> well. He <b>hasn't been feeling</b> well this week.</i>"],
    ["<b>question</b>", "<i>How long <b>have</b> you <b>been living</b> here? What <b>has</b> she <b>been doing</b>?</i>"]], "8.2pt")}
{_h("2. FOR OR SINCE?")}
{_tbl(["for + a period of time", "since + a point in time"], [
    ["<i>for three months · for two years · for a long time · for ages</i>", "<i>since July · since 2022 · since I arrived · since Monday</i>"]], "8.2pt")}
{_h("3. CONTINUOUS OR SIMPLE?")}
{_tbl(["present perfect continuous", "present perfect simple"], [
    ["the activity and how long: <i>I've been writing emails all morning.</i>", "the result and how many: <i>I've written ten emails.</i>"],
    ["a recent activity with a result you can see: <i>Your eyes are red. Have you been crying?</i>", "a finished action: <i>I've finished the report.</i>"],
    ["", "<b>state verbs</b> (know, like, have, be, want): <i>I've known her for years.</i> (not <s>been knowing</s>)"]], "8.2pt")}
<p class="small" style="margin:.8mm 0">With <i>live</i> and <i>work</i>, both forms are possible with almost the same meaning: <i>I've lived / I've been living here for three months.</i> For a finished time, use the past simple: <i>I <b>worked</b> at a supermarket last year.</i></p>
{_dont([("I'm living here since July.", "I<b>'ve been living</b> here since July."), ("I've been working here since two years.", "…<b>for</b> two years."), ("How long are you studying English?", "How long <b>have you been studying</b> English?"), ("I've been knowing him for years.", "I<b>'ve known</b> him for years.")])}""",
    25, """<p>Portuguese uses the present tense for this idea, so Brazilians say <i>I live here for three months</i> or <i>I'm living here since July</i>. Practice <i>How long have you been…?</i> as a fixed chunk, and remind students that <i>since</i> needs a point in time.</p>""")


def phrasal_verbs_word_order(b):
    """B1 Unit 08: phrasal verbs at work: separable, inseparable, three-part; object position."""
    b.page(f"""{b.sec("+", "Grammar reference: phrasal verbs and word order", "")}
<div class="box" style="margin-top:0"><h4>WHAT ARE PHRASAL VERBS?</h4>A phrasal verb is a verb + a particle (<i>up, down, out, off, on, in…</i>). The meaning is often different from the verb alone: <i>work</i> = do a job, but <i>work out</i> = find a solution. Learn them as one word, with an example.</div>
{_h("1. THREE TYPES")}
{_tbl(["type", "word order", "examples"], [
    ["<b>no object</b>", "verb + particle", "<i>Things are working out. He retired and moved away.</i>"],
    ["<b>separable</b> (+ object)", "noun: before or after the particle<br><b>pronoun: always in the middle</b>", "<i>She took on a temp. / She took a temp on.</i><br><i>She took <b>him</b> on.</i> (not <s>took on him</s>)"],
    ["<b>inseparable</b> (+ object)", "the object always goes after", "<i>Can you fill in for me? I'll look after the kids.</i>"],
    ["<b>three-part</b>", "verb + two particles + object", "<i>Let's get down to work. I'm looking forward to it.</i>"]], "8.2pt")}
{_h("2. USEFUL PHRASAL VERBS FOR WORK")}
{_tbl(["phrasal verb", "meaning", "type", "example"], [
    ["work out", "find a solution, calculate", "separable", "<i>Work out a budget. / Work it out.</i>"],
    ["take on", "hire; accept work", "separable", "<i>We took on two guides. / We took them on.</i>"],
    ["lay off", "end someone's job (no fault of theirs)", "separable", "<i>They laid off 50 workers. / They laid them off.</i>"],
    ["turn down", "say no to an offer", "separable", "<i>I turned down the offer. / I turned it down.</i>"],
    ["fill in for", "do someone's work while they're away", "three-part", "<i>A temp is filling in for Jen.</i>"],
    ["get down to", "start doing something seriously", "three-part", "<i>Let's get down to business.</i>"],
    ["work your way up", "get a better position, step by step", "fixed phrase", "<i>She worked her way up to manager.</i>"]], "8pt")}
<p class="small" style="margin:.8mm 0"><b>Stress:</b> in spoken English the particle is usually stressed: <i>work OUT, lay OFF, take ON</i>. In formal writing, a one-word verb is often better: <i>hire</i> (take on), <i>reject</i> (turn down), <i>solve</i> (work out).</p>
{_dont([("They laid off him.", "They laid <b>him off</b>."), ("I turned down it.", "I turned <b>it down</b>."), ("Can you fill for me?", "Can you fill <b>in for</b> me?"), ("We need to work out it.", "We need to work <b>it out</b>.")])}""",
    25, """<p>The most common mistake is the pronoun after the particle (<i>turn down it</i>). Practice by asking questions that need a pronoun in the answer: <i>Did you take the job? — No, I turned it down.</i> Encourage the student to keep a phrasal-verb page in their notebook with one personal example each.</p>""")


def describing_trends(b):
    """B1 Unit 09: describing trends and change: past simple, present perfect, present continuous; trend verbs."""
    b.page(f"""{b.sec("+", "Grammar reference: describing trends", "")}
<div class="box" style="margin-top:0"><h4>THREE KINDS OF CHANGE</h4>When we talk about how the world is changing, the tense shows <b>when</b> the change happens: a finished change in the past, a change from the past up to now, or a change that is happening now.</div>
{_h("1. THE TENSES")}
{_tbl(["tense", "use", "examples"], [
    ["<b>past simple</b>", "a finished change at a time in the past", "<i>Smartphones <b>became</b> popular after 2007. The internet <b>changed</b> dating in the 1990s.</i>"],
    ["<b>present perfect</b>", "a change from the past up to now (the result is important now)", "<i>Online dating <b>has become</b> the most common way to meet. Prices <b>have gone up</b>.</i>"],
    ["<b>present perfect continuous</b>", "a change that started in the past and is still continuing", "<i>Traditional ways of meeting <b>have been declining</b> for decades.</i>"],
    ["<b>present continuous</b>", "a change in progress now", "<i>People <b>are getting</b> married later. More people <b>are working</b> from home.</i>"]], "8.2pt")}
{_h("2. USEFUL WORDS FOR TRENDS")}
{_tbl(["going up", "going down", "other", "describing the speed"], [
    ["<i>rise · increase · grow · go up · double</i>", "<i>fall · decrease · decline · drop · go down</i>", "<i>overtake · stay the same · reach a peak</i>", "<i>sharply · rapidly · steadily · slowly · slightly</i>"]], "8.2pt")}
{_h("3. COMPARATIVES FOR CHANGE")}
{_tbl(["structure", "examples"], [
    ["<b>more and more</b> + noun / adjective", "<i>More and more couples meet online. Apps are becoming more and more popular.</i>"],
    ["<b>comparative + and + comparative</b>", "<i>It's getting easier and easier to meet people online.</i>"],
    ["<b>get / become</b> + comparative", "<i>Phones are getting cheaper. Dating has become faster.</i>"],
    ["<b>fewer</b> (countable) / <b>less</b> (uncountable)", "<i>People are having fewer children. They spend less time with friends.</i>"]], "8.2pt")}
{_dont([("The number of online couples has risen in 2017.", "…<b>rose</b> in 2017. (finished time)"), ("More and more people meets online.", "More and more people <b>meet</b> online."), ("People are having less children.", "…<b>fewer</b> children."), ("It's getting more easy.", "It's getting <b>easier</b>.")])}""",
    25, """<p>Students often use the present perfect with a finished year (<i>has risen in 2017</i>) and <i>less</i> with countable nouns. In speaking, encourage <i>more and more</i> and <i>getting</i> + comparative: they make the student sound natural when talking about change.</p>""")


def past_perfect(b):
    """B1 Unit 11: past perfect simple vs past simple; by the time, already, just, never... before."""
    b.page(f"""{b.sec("+", "Grammar reference: the past perfect", "")}
<div class="box" style="margin-top:0"><h4>THE PAST BEFORE THE PAST</h4>When we tell a story in the past, we use the <b>past perfect</b> to go back to an <b>earlier</b> moment: <i>When I met him, he <b>had just moved</b> from Recife.</i> (First he moved, then I met him.)</div>
{_h("1. FORM: HAD + PAST PARTICIPLE")}
{_tbl(["", "examples", "short forms"], [
    ["<b>affirmative</b>", "<i>She <b>had decided</b> to marry him. They <b>had been</b> together for years.</i>", "<i>I'd, you'd, he'd, she'd, we'd, they'd</i>"],
    ["<b>negative</b>", "<i>He <b>hadn't written</b> for two months.</i>", "<i>hadn't</i> = had not"],
    ["<b>question</b>", "<i><b>Had</b> you <b>met</b> him before? — Yes, I had. / No, I hadn't.</i>", "same form for all persons"]], "8.2pt")}
{_h("2. USE")}
{_tbl(["use", "examples"], [
    ["an action <b>before</b> another past action", "<i>When the children <b>had left</b> home, they opened the hostel.</i>"],
    ["the <b>reason</b> for a past situation", "<i>She was angry because he <b>hadn't written</b>.</i>"],
    ["with <b>by the time</b>", "<i>By the time he asked her out, he <b>had bought</b> 200 rolls.</i>"],
    ["with <b>already, just, never… before</b>", "<i>I <b>had already</b> decided. He <b>had never</b> been so nervous <b>before</b>.</i>"],
    ["after <b>thought, knew, realized, found out</b>", "<i>I thought he <b>had found</b> another girl.</i>"]], "8.2pt")}
{_h("3. PAST SIMPLE OR PAST PERFECT?")}
{_tbl(["sentence", "meaning"], [
    ["<i>When I arrived, the party <b>started</b>.</i>", "I arrived, then the party started."],
    ["<i>When I arrived, the party <b>had started</b>.</i>", "The party started, then I arrived (I was late)."],
    ["<i>He proposed, and she said yes.</i>", "Events in order: the past simple is enough. Don't use the past perfect for every past action."]], "8.2pt")}
{_dont([("When I got there, they already left.", "…they <b>had already left</b>."), ("I had met her yesterday.", "I <b>met</b> her yesterday. (one finished action)"), ("Before I came here, I never saw snow.", "…I <b>had never seen</b> snow."), ("He had went home.", "He had <b>gone</b> home.")])}""",
    25, """<p>Many students either avoid the past perfect or overuse it for any past action (<i>I had gone to the beach last weekend</i>). Show a timeline and ask: <i>Which happened first? Do we need to show it?</i> In speaking, encourage the contraction <i>'d</i> (<i>she'd already left</i>).</p>""")


def modals_deduction(b):
    """B1 Unit 12: modals of deduction in the present: must, might, may, could, can't (+ be + -ing)."""
    b.page(f"""{b.sec("+", "Grammar reference: must, might, can't (deduction)", "")}
<div class="box" style="margin-top:0"><h4>HOW SURE ARE YOU?</h4>When we don't know something for sure, we use a modal verb to show how certain we are. We make a <b>deduction</b> from what we can see or hear: <i>He's wearing a suit. He <b>must</b> work in an office.</i></div>
{_h("1. FROM SURE TO IMPOSSIBLE")}
{_tbl(["how sure?", "modal", "examples"], [
    ["about 100% sure it's true", "<b>must</b>", "<i>She <b>must</b> be at work. Her car isn't here.</i>"],
    ["possible (maybe)", "<b>might · may · could</b>", "<i>He <b>might</b> be a manager. It <b>could</b> be his sister.</i>"],
    ["possible that it's not true", "<b>might not · may not</b>", "<i>They <b>might not</b> be married.</i> (not <s>couldn't</s>)"],
    ["about 100% sure it's NOT true", "<b>can't</b>", "<i>It <b>can't</b> be Frank. Frank is on vacation.</i>"]], "8.2pt")}
{_h("2. FORM")}
{_tbl(["structure", "examples"], [
    ["modal + <b>be</b>", "<i>She must be tired. That can't be true.</i>"],
    ["modal + <b>verb</b>", "<i>He must live nearby. She might know him.</i>"],
    ["modal + <b>be + -ing</b> (now)", "<i>They must be waiting for the bus. He might be looking for a job.</i>"],
    ["questions", "<i>Who <b>could</b> it be? What <b>might</b> they be doing?</i> (<i>must</i> and <i>can't</i> are rare in questions)"]], "8.2pt")}
{_h("3. OTHER WAYS TO SPECULATE")}
<p class="small" style="margin:.5mm 0"><i>He looks like a businessman. · She seems tired. · I bet they're on a first date. · Maybe / Perhaps he's late. · He's probably a manager. · I wonder what they're up to.</i></p>
{_dont([("He must to be a manager.", "He must <b>be</b> a manager. (no <i>to</i>)"), ("She mustn't be at home. Her car is here.", "She <b>can't</b> be at home… (<i>mustn't</i> = it's forbidden)"), ("It can be Frank, but I'm not sure.", "It <b>could / might</b> be Frank."), ("They must are waiting.", "They must <b>be</b> waiting.")])}""",
    25, """<p>The two typical problems are <i>mustn't</i> for an impossible deduction (use <i>can't</i>) and <i>can</i> for a possibility about a specific situation (use <i>could / might</i>). Practice with photos or with people outside the window: the student says what they see, then what they think.</p>""")


def advice_strong_soft(b):
    """B1 Unit 13: giving advice: should, ought to, had better, If I were you, Why don't you, You might want to."""
    b.page(f"""{b.sec("+", "Grammar reference: giving advice", "")}
<div class="box" style="margin-top:0"><h4>HOW STRONG IS YOUR ADVICE?</h4>In A2 you learned <i>should</i> and <i>It's a good idea to</i>. At B1, choose how strong or how polite you want to sound. <i>Had better</i> is the strongest: it means "do it, or there will be a problem".</div>
{_h("1. FROM SOFT TO STRONG")}
{_tbl(["strength", "form", "examples"], [
    ["soft, polite", "<b>You might want to</b> + base form", "<i>You might want to see a doctor.</i>"],
    ["a suggestion", "<b>Why don't you</b> + base form?", "<i>Why don't you ask Mrs. Lima for some tea?</i>"],
    ["personal advice", "<b>If I were you, I'd</b> + base form", "<i>If I were you, I'd stay in bed.</i>"],
    ["normal advice", "<b>should / ought to</b> + base form", "<i>You should rest. You ought to eat something.</i>"],
    ["strong (warning)", "<b>had better ('d better)</b> + base form", "<i>You'd better call Carla today. You'd better not run.</i>"]], "8.4pt")}
{_h("2. FORM")}
{_tbl(["", "positive", "negative", "question"], [
    ["<b>should</b>", "<i>You should go.</i>", "<i>You shouldn't go.</i>", "<i>Should I go?</i>"],
    ["<b>ought to</b>", "<i>You ought to go.</i>", "<i>You shouldn't go.</i> (<i>ought not to</i> is rare)", "<i>Should I go?</i> (not <i>Ought I…</i>)"],
    ["<b>had better</b>", "<i>You'd better go.</i>", "<i>You'd better <b>not</b> go.</i>", "(rare in questions)"]], "8.4pt")}
<p class="small" style="margin:.8mm 0"><i>Had better</i> is about <b>now or the near future</b>, not the past, even though it uses <i>had</i>. In speaking, the <i>'d</i> is very short: <i>You'd better…</i> sometimes sounds like <i>You better…</i>. <i>If I were you</i> uses <i>were</i> for all persons.<br>
<b>Asking for advice:</b> <i>What should I do? · What would you do? · Do you think I should…? · Any ideas?</i></p>
{_dont([("You had better to rest.", "You'd better <b>rest</b>. (no <i>to</i>)"), ("You don't had better go.", "You'd better <b>not</b> go."), ("You ought rest.", "You ought <b>to</b> rest."), ("If I was you, I will stay home.", "If I <b>were</b> you, I<b>'d</b> stay home."), ("Why you don't take a break?", "Why <b>don't you</b> take a break?")])}""",
    22, """<p>Brazilians often use <i>had better</i> for gentle advice to a stranger or a boss, where it can sound like a threat. Practice the scale: give the same advice in five ways, from soft to strong, and talk about who you would say each one to. Typical mistakes: <i>had better to</i>, <i>ought</i> without <i>to</i>, and <i>Why you don't…?</i></p>""")


def indirect_questions(b):
    """B1 Unit 14: indirect questions: Could you tell me…, Do you know if…, I was wondering if…; word order."""
    b.page(f"""{b.sec("+", "Grammar reference: indirect questions", "")}
<div class="box" style="margin-top:0"><h4>WHY USE INDIRECT QUESTIONS?</h4>Direct questions (<i>What's in it?</i>) are fine with friends. With waiters, receptionists, strangers or at work, an <b>indirect question</b> sounds more polite: <i>Could you tell me what's in it?</i></div>
{_h("1. HOW TO START")}
<p class="small" style="margin:.5mm 0"><i>Could you tell me… · Can you tell me… · Do you know… · Do you have any idea… · I was wondering… (very polite) · I'd like to know…</i></p>
{_h("2. WORD ORDER: NO QUESTION ORDER AFTER THE START")}
{_tbl(["direct question", "indirect question", "what changes"], [
    ["<i>What <b>is</b> the special?</i>", "<i>Could you tell me what the special <b>is</b>?</i>", "subject + verb: <i>the special is</i>"],
    ["<i>Where <b>are</b> the restrooms?</i>", "<i>Can you tell me where the restrooms <b>are</b>?</i>", "the verb goes after the subject"],
    ["<i>What time <b>do</b> you close?</i>", "<i>Do you know what time you close?</i>", "no <i>do / does / did</i>"],
    ["<i>How much <b>did</b> it cost?</i>", "<i>Do you know how much it <b>cost</b>?</i>", "no <i>did</i>; the main verb takes the past"]], "8.3pt")}
{_h("3. YES/NO QUESTIONS: IF OR WHETHER")}
{_tbl(["direct question", "indirect question"], [
    ["<i>Is it spicy?</i>", "<i>Do you know <b>if</b> it's spicy?</i>"],
    ["<i>Do you have a table for two?</i>", "<i>I was wondering <b>if / whether</b> you have a table for two.</i>"],
    ["<i>Can I pay by card?</i>", "<i>Could you tell me <b>if</b> I can pay by card?</i>"]], "8.3pt")}
<p class="small" style="margin:.8mm 0">When the question word is the subject, nothing moves: <i>What's in it?</i> → <i>Could you tell me what's in it?</i> &nbsp;The question mark depends on the start: <i>Could you tell me…<b>?</b></i> but <i>I was wondering if you have a table<b>.</b></i> &nbsp;Other polite requests: <i>Could we have the check, please? · Would you mind bringing some water? · Do you mind if I sit here?</i></p>
{_dont([("Could you tell me what is the special?", "Could you tell me what the special <b>is</b>?"), ("Do you know where is the restroom?", "Do you know where the restroom <b>is</b>?"), ("Can you tell me what time does it open?", "Can you tell me what time it <b>opens</b>?"), ("Do you know is it spicy?", "Do you know <b>if</b> it's spicy?")])}""",
    22, """<p>Brazilians keep question order after <i>Do you know…</i> (<i>where is the restroom</i>) and forget <i>if</i> in yes/no questions, because Portuguese uses the same word order in both. Drill: you say a direct question; the student makes it indirect with a different start each time.</p>""")


def preferences(b):
    """B1 Unit 15: preferences: prefer X to Y, prefer + -ing / to, would prefer to, would rather (than), would rather not."""
    b.page(f"""{b.sec("+", "Grammar reference: talking about preferences", "")}
<div class="box" style="margin-top:0"><h4>GENERAL OR SPECIFIC?</h4>Use <b>prefer</b> for preferences in general (always, usually): <i>I prefer tea to coffee.</i> Use <b>would prefer</b> and <b>would rather</b> for a specific situation (now, tonight, on this trip): <i>I'd rather have tea tonight.</i></div>
{_h("1. PREFER: IN GENERAL")}
{_tbl(["form", "example", "note"], [
    ["<b>prefer</b> + noun + <b>to</b> + noun", "<i>I prefer markets <b>to</b> museums.</i>", "not <i>than</i>"],
    ["<b>prefer</b> + -ing + <b>to</b> + -ing", "<i>I prefer cooking <b>to</b> eating out.</i>", "both verbs in -ing"],
    ["<b>prefer</b> + to + verb", "<i>She prefers to eat early.</i>", "no comparison"]], "8.3pt")}
{_h("2. WOULD PREFER AND WOULD RATHER: NOW, IN THIS SITUATION")}
{_tbl(["form", "example", "negative"], [
    ["<b>'d prefer</b> + to + verb", "<i>I'd prefer <b>to</b> keep walking.</i>", "<i>I'd prefer <b>not to</b> eat octopus.</i>"],
    ["<b>'d prefer</b> + noun", "<i>I'd prefer a table by the window.</i>", "–"],
    ["<b>'d rather</b> + verb (no <i>to</i>)", "<i>I'd rather <b>eat</b> where the locals eat.</i>", "<i>I'd rather <b>not</b> try it.</i>"],
    ["<b>'d rather</b> + verb + <b>than</b> + verb", "<i>I'd rather cook <b>than</b> order a pizza.</i>", "–"]], "8.3pt")}
{_h("3. QUESTIONS AND SHORT ANSWERS")}
<p class="small" style="margin:.5mm 0"><i>Which do you prefer, fish or meat?</i> (in general) · <i>Would you prefer tea or coffee?</i> · <i>Would you rather try something new or order something safe?</i> (now / imagine) · <i>Do you mind if we eat in? – <b>I'd rather not</b>, if that's OK.</i> &nbsp;<b>'d</b> = <i>would</i> in both: <i>I'd rather</i> = <i>I would rather</i> (not <i>I had rather</i>).</p>
{_dont([("I prefer coffee than tea.", "I prefer coffee <b>to</b> tea."), ("I'd rather to eat at home.", "I'd rather <b>eat</b> at home."), ("I'd prefer eat at home.", "I'd prefer <b>to eat</b> at home."), ("I'd rather don't go.", "I'd rather <b>not</b> go."), ("I prefer more fish.", "I prefer fish. / I like fish more.")])}""",
    22, """<p>Brazilians translate the Portuguese structure word for word and say <i>prefer… than</i>, add <i>to</i> after <i>would rather</i>, and make the negative with <i>don't</i>. Remember the pair: <b>prefer + to</b> (verb) / <b>rather + base form</b>. Drill: give two options (<i>sushi / pizza</i>); the student answers with <i>I prefer…to…</i> (in general) and <i>Tonight, I'd rather…</i>.</p>""")


def quantity_expressions(b):
    """B1 Unit 16: quantity expressions for groups and statistics: most / most of, all of, none of, half of, fractions, one in five, the majority of; verb agreement."""
    b.page(f"""{b.sec("+", "Grammar reference: talking about amounts and statistics", "")}
<div class="box" style="margin-top:0"><h4>PEOPLE IN GENERAL OR A SPECIFIC GROUP?</h4>Without <i>of</i>, we talk about people or things <b>in general</b>: <i>Most people like chocolate.</i> With <b>of the / of my / of us / of them</b>, we talk about <b>a specific group</b>: <i>Most of the participants were students. Most of us cook at home.</i></div>
{_h("1. ALL, MOST, SOME, NONE")}
{_tbl(["in general", "a specific group", "note"], [
    ["<i><b>All</b> people need to eat.</i>", "<i><b>All of</b> the participants wrote about a fight.</i>", "<i>all the participants</i> is also correct"],
    ["<i><b>Most</b> people eat out sometimes.</i>", "<i><b>Most of</b> my friends love pasta.</i>", "never <i>the most of</i>"],
    ["<i><b>Some</b> people never cook.</i>", "<i><b>Some of</b> the participants ate soup.</i>", "–"],
    ["<i><b>No</b> food is perfect.</i>", "<i><b>None of</b> them liked the soup.</i>", "<i>none of</i> + a positive verb"]], "8.3pt")}
{_h("2. NUMBERS, FRACTIONS AND PERCENTAGES")}
{_tbl(["expression", "example"], [
    ["<b>half of / a quarter of / a third of / two-thirds of / three-quarters of</b>", "<i>About <b>a third of</b> us cook every day.</i>"],
    ["<b>one in five / one in four</b>", "<i><b>One in five</b> people never cook.</i>"],
    ["<b>the majority of / a minority of</b>", "<i><b>The majority of</b> people prefer something sweet.</i>"],
    ["<b>60 percent of</b>", "<i><b>Sixty percent of</b> the students said yes.</i>"],
    ["<b>about, around, nearly, almost, just over, only</b>", "<i><b>Only about</b> a quarter of them said yes.</i>"]], "8.3pt")}
{_h("3. SINGULAR OR PLURAL VERB?")}
<p class="small" style="margin:.5mm 0">After <i>half of, most of, a third of, 60 percent of</i>, the verb agrees with the noun: <i>Half of the <b>students are</b> vegetarian.</i> · <i>Half of the <b>soup is</b> for you.</i> &nbsp;With <i>one in five</i>, a plural verb is more natural in everyday English: <i>One in five people <b>never cook</b>.</i></p>
{_dont([("The most of people like pizza.", "<b>Most</b> people like pizza."), ("Most of people cook at home.", "Most people / Most <b>of the</b> people I know cook at home."), ("None of them didn't like it.", "None of them <b>liked</b> it."), ("The half of the class was late.", "<b>Half of</b> the class was late."), ("Two-third of the students…", "Two-<b>thirds</b> of the students…")])}""",
    22, """<p>Brazilians translate the Portuguese article word for word: <i>the most of people</i>, <i>the half of</i>. They also add a double negative with <i>none of</i>. Drill: say a number (<i>8 out of 24</i>); the student answers with an expression (<i>a third of…</i>).</p>""")


def time_clauses(b):
    """B1 Unit 17: time clauses for instructions and the future: when, as soon as, once, until, while, before, after + present."""
    b.page(f"""{b.sec("+", "Grammar reference: time clauses (when, as soon as, until…)", "")}
<div class="box" style="margin-top:0"><h4>TWO ACTIONS, ONE ORDER</h4>A <b>time clause</b> says <b>when</b> the main action happens: <i><b>As soon as</b> the bubbles pop, flip it.</i> In instructions and when we talk about the future, the verb in the time clause is in the <b>present</b>, not <i>will</i>: <i>Send me a photo when they <b>are</b> ready.</i></div>
{_h("1. THE WORDS")}
{_tbl(["word", "meaning", "example"], [
    ["<b>when</b>", "at the time that", "<i>When the butter isn't too hot, add it to the milk.</i>"],
    ["<b>as soon as / once</b>", "immediately after", "<i>As soon as the water boils, add the pasta. Once it's hot, pour in the batter.</i>"],
    ["<b>until</b>", "up to the moment that (and then stop)", "<i>Cook it until it's golden. Wait until you see bubbles.</i>"],
    ["<b>while</b>", "during the same time (a longer action)", "<i>While the butter is cooling down, beat the eggs.</i>"],
    ["<b>before / after</b>", "earlier / later than", "<i>Leave it for five minutes before you start. After it boils, turn the heat down.</i>"]], "8.3pt")}
{_h("2. TENSES AND WORD ORDER")}
{_tbl(["time clause (present)", "main clause"], [
    ["<i>As soon as the bubbles <b>pop</b>,</i>", "imperative: <i><b>flip</b> it.</i>"],
    ["<i>When they <b>are</b> ready,</i>", "future: <i>I<b>'ll send</b> you a photo.</i>"],
    ["<i>After you <b>have added</b> the eggs,</i>", "present perfect = first one action is complete"]], "8.3pt")}
<p class="small" style="margin:.8mm 0">The time clause can come first (with a comma) or second (no comma): <i>Stir it <b>until</b> it's smooth.</i> &nbsp;<i>Until</i> + a noun or time: <i>Cook it until lunch. Wait until 6 p.m.</i> &nbsp;<i>Before / after</i> + -ing: <i>Wash your hands before cooking.</i> &nbsp;Don't confuse <b>until</b> (a time limit) and <b>by</b> (no later than): <i>Finish it by 6.</i></p>
{_dont([("As soon as the water will boil, add the pasta.", "As soon as the water <b>boils</b>, add the pasta."), ("I'll call you when I will arrive.", "I'll call you when I <b>arrive</b>."), ("Cook it until it will be golden.", "Cook it until it<b>'s</b> golden."), ("Before to cook, wash your hands.", "Before <b>cooking</b> / Before you <b>cook</b>, wash your hands."), ("Wait until the bubbles don't appear.", "Wait until the bubbles <b>appear</b>.")])}""",
    22, """<p>Brazilians use <i>will</i> after <i>when / as soon as</i> because Portuguese uses the future subjunctive there. They also add a negative after <i>until</i>, translating word for word. Drill: give an instruction (<i>The oven is hot. Put the cake in.</i>); the student joins the two parts with <i>as soon as, once</i> or <i>when</i>.</p>""")


def passive_tenses_modals(b):
    """B1 Unit 18: the passive in other tenses (present continuous, present perfect, future) and with modals (can, should, must, have to)."""
    b.page(f"""{b.sec("+", "Grammar reference: the passive (other tenses and modals)", "")}
<div class="box" style="margin-top:0"><h4>THE SAME IDEA IN EVERY TENSE</h4>The passive is always <b>be + past participle</b>. Only <b>be</b> changes with the tense. We use it when the action or the object is more important than the person who does it, typical of news, reports and processes: <i>Millions of garments <b>are thrown away</b> every year.</i></div>
{_h("1. TENSES")}
{_tbl(["tense", "form", "example"], [
    ["present simple", "<b>am / is / are</b> + participle", "<i>Polyester <b>is made</b> from oil.</i>"],
    ["present continuous", "<b>am / is / are being</b> + participle", "<i>New clothes <b>are being produced</b> all the time.</i>"],
    ["past simple", "<b>was / were</b> + participle", "<i>The building <b>was built</b> without permission.</i>"],
    ["present perfect", "<b>has / have been</b> + participle", "<i>Many factories <b>have been inspected</b>.</i>"],
    ["future", "<b>will be</b> + participle", "<i>Will it <b>be worn</b> thirty times?</i>"]], "8.3pt")}
{_h("2. MODALS")}
{_tbl(["modal", "meaning", "example"], [
    ["<b>can be</b> + participle", "it's possible", "<i>Clothes <b>can be repaired</b> or swapped.</i>"],
    ["<b>should be</b> + participle", "it's a good idea", "<i>Workers <b>should be paid</b> fairly.</i>"],
    ["<b>must / have to be</b> + participle", "it's necessary", "<i>More <b>has to be done</b>.</i>"],
    ["<b>might / may be</b> + participle", "it's possible in the future", "<i>A new tax <b>might be introduced</b>.</i>"]], "8.3pt")}
<p class="small" style="margin:.8mm 0">Questions: put the first auxiliary before the subject: <i><b>Has</b> it <b>been</b> washed? <b>Can</b> it <b>be</b> recycled?</i> &nbsp;Negatives: <i>It <b>hasn't been</b> paid. It <b>shouldn't be</b> thrown away.</i> &nbsp;Use <b>by</b> only when the agent is important: <i>It was signed <b>by</b> many brands.</i></p>
{_dont([("The clothes are been made in Asia.", "The clothes are <b>being</b> made in Asia."), ("It can recycled.", "It can <b>be</b> recycled."), ("The factory has inspected.", "The factory has <b>been</b> inspected."), ("This shirt was maked in Brazil.", "This shirt was <b>made</b> in Brazil."), ("More things must to be done.", "More things must be done.")])}""",
    22, """<p>Brazilians confuse <i>been</i> and <i>being</i>, and forget <i>be</i> after a modal (<i>it can recycled</i>). Remind them: the last two words are always <b>be/been/being + participle</b>. Drill: say an active sentence (<i>They're building a new factory</i>); the student makes it passive (<i>A new factory is being built</i>).</p>""")


def too_enough_one(b):
    """B1 Unit 19: too / not enough / enough with adjectives, nouns and to-infinitive; one / ones to avoid repetition."""
    b.page(f"""{b.sec("+", "Grammar reference: too, enough, one / ones", "")}
<div class="box" style="margin-top:0"><h4>A PROBLEM OR JUST RIGHT?</h4><b>too</b> = more than we want or need (a problem): <i>It's <b>too</b> tight.</i> <b>enough</b> = the right amount: <i>It's long <b>enough</b>.</i> <b>not … enough</b> = less than we need (a problem): <i>My coat <b>isn't</b> warm <b>enough</b>.</i></div>
{_h("1. WORD ORDER")}
{_tbl(["structure", "example", "note"], [
    ["<b>too</b> + adjective", "<i>These jeans are <b>too long</b>.</i>", "<i>too</i> goes before the adjective"],
    ["adjective + <b>enough</b>", "<i>Is it <b>big enough</b>?</i>", "<i>enough</i> goes after the adjective"],
    ["<b>enough</b> + noun", "<i>I don't have <b>enough money</b>.</i>", "<i>enough</i> goes before the noun"],
    ["<b>too much / too many</b> + noun", "<i>It costs <b>too much</b>. There are <b>too many</b> people.</i>", "uncountable / plural"],
    ["<b>too</b> / <b>enough</b> + (for someone) + to + verb", "<i>It's <b>too</b> expensive <b>for me to buy</b>. He's old <b>enough to</b> drive.</i>", "the result"]], "8.2pt")}
<p class="small" style="margin:.5mm 0">Make <i>too</i> softer: <i>It's <b>a bit too</b> tight.</i> Make it stronger: <i>It's <b>much too</b> big / <b>way too</b> big</i> (informal). Don't use <i>very</i> for a problem: <i>very expensive</i> = a lot, but you might buy it; <i>too expensive</i> = you won't buy it.</p>
{_h("2. ONE / ONES")}
{_tbl(["", "example"], [
    ["<b>one</b> = a singular countable noun", "<i>I like this jacket. Do you have a bigger <b>one</b>?</i>"],
    ["<b>ones</b> = a plural noun", "<i>We've sold out of the black <b>ones</b>. These wool <b>ones</b> are on sale.</i>"],
    ["<b>which one(s)? · this one · the one on the left</b>", "<i>Which <b>one</b> do you prefer? The <b>one</b> in the window.</i>"]], "8.3pt")}
<p class="small" style="margin:.5mm 0">Don't use <i>one</i> for uncountable nouns: <i>I don't like this cotton. Do you have any other <b>fabric</b>?</i> (not <i>other one</i>).</p>
{_dont([("It's enough big.", "It's <b>big enough</b>."), ("It's too much expensive.", "It's <b>much too</b> expensive. / It's <b>too</b> expensive."), ("I don't have money enough.", "I don't have <b>enough money</b>."), ("Do you have a bigger?", "Do you have a bigger <b>one</b>?"), ("I like the reds.", "I like the red <b>ones</b>.")])}""",
    20, """<p>Brazilians often put <i>enough</i> before adjectives (<i>enough big</i>), and say <i>too much expensive</i>. They also leave out <i>one</i> (<i>a bigger</i>). Drill: show two objects and ask <i>Which one do you prefer? Why not the other one?</i></p>""")


def adjective_order(b):
    """B1 Unit 21: order of adjectives before a noun: opinion, size, age, shape, color, origin, material, purpose."""
    b.page(f"""{b.sec("+", "Grammar reference: the order of adjectives", "")}
<div class="box" style="margin-top:0"><h4>MORE THAN ONE ADJECTIVE</h4>In English, adjectives go <b>before</b> the noun, and when there are two or more, they follow a fixed order. We usually use <b>two or three</b>, not more: <i>a <b>long black waterproof</b> jacket</i>. The general rule: <b>opinion</b> first, then <b>facts</b>.</div>
{_h("1. THE ORDER")}
{_tbl(["1 opinion", "2 size", "3 age", "4 shape", "5 color", "6 origin", "7 material", "8 purpose", "noun"], [
    ["ugly", "", "old", "", "green", "", "wool", "", "sweater"],
    ["classic", "", "", "", "brown", "", "leather", "", "belt"],
    ["", "long", "", "", "black", "", "", "waterproof", "jacket"],
    ["beautiful", "", "", "", "", "Italian", "silk", "", "tie"],
    ["", "", "", "", "brown", "", "leather", "hiking", "boots"],
    ["nice", "big", "", "round", "", "", "", "", "sunglasses"]], "7.8pt")}
<p class="small" style="margin:.8mm 0">An easy way to remember: <b>OSASCOMP</b> (Opinion, Size, Age, Shape, Color, Origin, Material, Purpose). The <b>purpose</b> word is often a noun used like an adjective: <i>hiking boots, running shoes, a sleeping bag</i>. It always goes next to the main noun.</p>
{_h("2. COMMAS AND AND")}
<p class="small" style="margin:.5mm 0">Before the noun, we usually don't use <i>and</i> or commas between adjectives of different types: <i>a lovely old house</i>. After the verb, use <b>and</b>: <i>The jacket is long and warm.</i> With two colors: <i>a black and white shirt</i>. Shades of color go before the color: <i>light blue, dark green</i>.</p>
{_dont([("a jacket black", "a <b>black</b> jacket"), ("a leather brown belt", "a <b>brown leather</b> belt"), ("a cotton beautiful dress", "a <b>beautiful cotton</b> dress"), ("old nice shoes", "<b>nice old</b> shoes"), ("hiking leather boots", "<b>leather hiking</b> boots")])}""",
    22, """<p>In Portuguese, most adjectives come after the noun, so Brazilians say <i>a jacket black</i> or put material before color. Drill: show a photo of a piece of clothing; the student describes it with three adjectives in the right order. Don't insist on long chains: two or three adjectives sound natural.</p>""")


def reported_statements(b):
    """B1 Unit 22: reported statements: say / tell, tense backshift, pronouns and time words."""
    b.page(f"""{b.sec("+", "Grammar reference: reported speech (statements)", "")}
<div class="box" style="margin-top:0"><h4>TELLING SOMEONE WHAT ANOTHER PERSON SAID</h4><b>Direct speech</b> repeats the exact words: <i>She said, "It's no problem."</i> <b>Reported speech</b> tells the message: <i>She said (that) it <b>was</b> no problem.</i> After a past reporting verb (<i>said, told</i>), the tense usually goes one step back.</div>
{_h("1. TENSES GO ONE STEP BACK")}
{_tbl(["direct speech", "reported speech"], [
    ["present simple: <i>&quot;I <b>want</b> a refund.&quot;</i>", "past simple: <i>I told her I <b>wanted</b> a refund.</i>"],
    ["present continuous: <i>&quot;We<b>'re checking</b>.&quot;</i>", "past continuous: <i>They said they <b>were checking</b>.</i>"],
    ["past simple / present perfect: <i>&quot;I <b>lost</b> it.&quot; &quot;It<b>'s arrived</b>.&quot;</i>", "past perfect: <i>She said she <b>had lost</b> it. He said it <b>had arrived</b>.</i>"],
    ["<b>will</b>: <i>&quot;The money <b>will</b> go back to your card.&quot;</i>", "<b>would</b>: <i>She told me the money <b>would</b> go back to my card.</i>"],
    ["<b>can</b>: <i>&quot;I <b>can</b> find it in the system.&quot;</i>", "<b>could</b>: <i>She said she <b>could</b> find it.</i>"]], "8.2pt")}
{_h("2. SAY OR TELL?")}
{_tbl(["verb", "pattern", "example"], [
    ["<b>say</b>", "say (that) + clause · say something <b>to</b> someone", "<i>She <b>said</b> it was fine. She <b>said to me</b> that…</i>"],
    ["<b>tell</b>", "tell + <b>person</b> + (that) + clause", "<i>She <b>told me</b> it was fine.</i> (not <i>told that</i>)"]], "8.3pt")}
<p class="small" style="margin:.8mm 0">Change pronouns and time words when the situation changes: <i>"I'll call <b>you tomorrow</b>." → He said <b>he</b>'d call <b>me the next day</b>.</i> (today → that day, here → there, this → that). If the information is still true now, the tense can stay the same: <i>She said the store <b>opens</b> at 9.</i> <i>That</i> is optional and is usually dropped in speech.</p>
{_dont([("She said me that it was broken.", "She <b>told</b> me / <b>said</b> that it was broken."), ("He told that he would call.", "He <b>told me</b> / He <b>said</b> that he would call."), ("She said she can help me.", "She said she <b>could</b> help me."), ("They said it will arrive on Friday.", "They said it <b>would</b> arrive on Friday."), ("He told to me the price.", "He <b>told me</b> the price.")])}""",
    22, """<p>Brazilians say <i>said me</i> and <i>told that</i> because Portuguese uses the same verb for both. They also keep <i>will / can</i>. Drill: say a sentence in the role of a clerk (<i>"I can't find your order."</i>); the student reports it (<i>She said she couldn't find my order.</i>).</p>""")


def unless_in_case(b):
    """B1 Unit 23: conditional linkers: unless, as long as / provided (that), in case, otherwise; present for the future."""
    b.page(f"""{b.sec("+", "Grammar reference: unless, as long as, in case, otherwise", "")}
<div class="box" style="margin-top:0"><h4>MORE THAN IF</h4>These words connect a condition and a result, like <i>if</i>. As with <i>if</i> and <i>when</i>, use the <b>present</b> after them to talk about the future: <i>We'll send it <b>as long as</b> you <b>give</b> us an address.</i> (not <i>will give</i>)</div>
{_h("1. THE WORDS")}
{_tbl(["word", "meaning", "example"], [
    ["<b>unless</b>", "if … not / except if", "<i><b>Unless</b> they give it back today, order a new card.</i> = <i>If they don't give it back…</i>"],
    ["<b>as long as / provided (that)</b>", "only if (a condition)", "<i>We can send it <b>as long as</b> you give us a full address.</i>"],
    ["<b>in case</b>", "because it's possible that… (to be prepared)", "<i>Take some cash <b>in case</b> the ATM doesn't work.</i>"],
    ["<b>otherwise</b>", "if not (at the start of a new sentence)", "<i>Add your travel dates. <b>Otherwise</b>, the bank might block your card.</i>"]], "8.3pt")}
{_h("2. IN CASE OR IF?")}
{_tbl(["", "example", "meaning"], [
    ["<b>if</b>", "<i>I'll call the bank <b>if</b> my card doesn't work.</i>", "I'll call only when there is a problem."],
    ["<b>in case</b>", "<i>I'll take two cards <b>in case</b> one doesn't work.</i>", "I'll take them now, to be safe."]], "8.3pt")}
<p class="small" style="margin:.8mm 0"><i>Unless</i> already has a negative meaning, so the verb after it is usually positive: <i>Unless you <b>call</b> them…</i> (not <i>unless you don't call</i>). <i>Provided (that)</i> is more formal than <i>as long as</i>. <i>Otherwise</i> usually starts a new sentence and is followed by a comma.</p>
{_dont([("Unless you don't pay, they'll charge a fee.", "<b>Unless</b> you <b>pay</b>, … / <b>If</b> you <b>don't pay</b>, …"), ("As long as you will give me the address…", "As long as you <b>give</b> me the address…"), ("Take some cash in case of the card doesn't work.", "…in case <b>the card</b> doesn't work. / in case <b>of</b> problems."), ("I'll take an umbrella if it rains.", "I'll take an umbrella <b>in case</b> it rains. (to be prepared)"), ("Write it down, otherwise you forget.", "Write it down. Otherwise, you<b>'ll</b> forget.")])}""",
    22, """<p>Brazilians often add <i>don't</i> after <i>unless</i> (a double negative) and confuse <i>in case</i> with <i>if</i>, because both can be translated with one Portuguese structure. <i>In case of</i> + noun (<i>in case of fire</i>) is formal. Drill: give a travel tip (<i>Take a photo of your passport.</i>); the student completes it with <i>in case…</i>.</p>""")


def contrast_linkers(b):
    """B1 Unit 24: contrast and addition: although / even though, however, despite / in spite of, on the other hand, whereas; on top of that, what's more."""
    b.page(f"""{b.sec("+", "Grammar reference: although, however, despite", "")}
<div class="box" style="margin-top:0"><h4>SAME IDEA, DIFFERENT GRAMMAR</h4>These words all show a <b>contrast</b>, but they need different structures after them: a <b>clause</b> (subject + verb), a <b>noun / -ing</b>, or a <b>new sentence</b>. <i>Although it was beautiful, it didn't feel real.</i> = <i>Despite its beauty, it didn't feel real.</i> = <i>It was beautiful. However, it didn't feel real.</i></div>
{_h("1. CONTRAST")}
{_tbl(["word", "followed by", "example"], [
    ["<b>although / even though</b>", "subject + verb", "<i><b>Although</b> it was beautiful, the center was full of tourist traps.</i>"],
    ["<b>despite / in spite of</b>", "a noun or -ing (no subject + verb)", "<i><b>Despite</b> the crowds, … · <b>In spite of</b> paying the fee, I'd still go.</i>"],
    ["<b>However,</b>", "a new sentence (with a comma)", "<i>I don't know. <b>However,</b> it shows that the problem is real.</i>"],
    ["<b>On the other hand,</b>", "a new sentence: the other side", "<i>It's great for tourists. <b>On the other hand,</b> locals can't sleep.</i>"],
    ["<b>whereas</b>", "subject + verb: a direct comparison", "<i>Tourists love the nightlife, <b>whereas</b> locals hate the noise.</i>"]], "8.1pt")}
{_h("2. ADDING A POINT")}
<p class="small" style="margin:.5mm 0"><b>On top of that, · What's more, · Also, · Besides,</b> (new sentence): <i>The streets are cleaner. <b>On top of that,</b> they're safer.</i> · <b>as well as</b> + noun / -ing: <i><b>As well as</b> creating jobs, tourism brings money.</i></p>
<p class="small" style="margin:.5mm 0"><b>despite the fact that</b> + subject + verb: <i>Despite the fact that it was expensive, we went.</i> <i>Even though</i> is stronger than <i>although</i>.</p>
{_dont([("Despite of the crowds, …", "<b>Despite</b> the crowds / <b>In spite of</b> the crowds"), ("Despite it was expensive, …", "<b>Although</b> it was expensive / <b>Despite</b> the price"), ("Although it was cheap, but it was bad.", "<b>Although</b> it was cheap, it was bad. (not both)"), ("It's nice, however it's crowded.", "It's nice. <b>However,</b> it's crowded. / It's nice, <b>but</b> it's crowded."), ("In the other hand…", "<b>On</b> the other hand…")])}""",
    22, """<p>Brazilians often say <i>despite of</i>, translating word for word, use <i>despite</i> + subject + verb, and put <i>although</i> and <i>but</i> in the same sentence. Drill: give two ideas (<i>It rained. We had fun.</i>); the student joins them in three ways: <i>although, despite, however</i>.</p>""")


def non_defining_relative_clauses(b):
    """B1 Unit 25: non-defining relative clauses (who, which, where, whose) vs defining."""
    b.page(f"""{b.sec("+", "Grammar reference: non-defining relative clauses", "")}
<div class="box" style="margin-top:0"><h4>EXTRA INFORMATION, BETWEEN COMMAS</h4>A <b>non-defining relative clause</b> adds <b>extra information</b> about a person, thing or place we already know. Without it, the sentence still makes sense. <i>São Paulo Cathedral<b>, which is Neo-Gothic,</b> has a beautiful dome.</i> → <i>São Paulo Cathedral has a beautiful dome.</i></div>
{_h("1. FORM")}
{_tbl(["pronoun", "for…", "example"], [
    ["<b>who</b>", "people", "<i>Danny<b>, who is from Chicago,</b> works as a guide.</i>"],
    ["<b>which</b>", "things, places, animals", "<i>The Theatro Municipal<b>, which opened in 1911,</b> looks like the Paris Opera.</i>"],
    ["<b>where</b>", "places (= in / at which)", "<i>Pátio do Colégio<b>, where the city was founded,</b> is a museum now.</i>"],
    ["<b>whose</b>", "possession", "<i>Paulo<b>, whose photos are amazing,</b> has been to 40 countries.</i>"],
    ["<b>, which</b> (end)", "the whole idea before it", "<i>The market was crowded<b>, which</b> was a bit stressful.</i>"]], "8.1pt")}
{_h("2. DEFINING OR NON-DEFINING?")}
{_tbl(["defining (no commas)", "non-defining (commas)"], [
    ["tells us <b>which one</b>: <i>The guide <b>who</b> showed us the market was funny.</i>", "adds <b>extra</b> information: <i>Our guide, <b>who</b> was very funny, was from Chicago.</i>"],
    ["<b>that</b> is OK: <i>the market <b>that</b> sells sandwiches</i>", "<b>never that</b>: <i>the Mercadão, <b>which</b> sells sandwiches</i>"],
    ["you can drop the pronoun if it's the object: <i>the city (that) I visited</i>", "you can <b>never</b> drop the pronoun"]], "8.2pt")}
<p class="small" style="margin:.8mm 0">In speech, make a short <b>pause</b> before and after the extra information, and lower your voice a little. They are common in writing, guidebooks and tours.</p>
{_dont([("The cathedral, that is Neo-Gothic, …", "The cathedral, <b>which</b> is Neo-Gothic, …"), ("My brother, which lives in Rio, …", "My brother, <b>who</b> lives in Rio, …"), ("Lisbon, where I lived there, …", "Lisbon, <b>where</b> I lived, … (no <i>there</i>)"), ("The museum, which I visited it, …", "The museum, <b>which</b> I visited, … (no <i>it</i>)"), ("Paulo, who his photos are…", "Paulo, <b>whose</b> photos are…")])}""",
    22, """<p>Brazilians often use <i>that</i> after a comma (from Portuguese <i>que</i>) and repeat the object (<i>which I visited it</i>). Drill: say two facts about a place (<i>Rio is in Brazil. It has a famous statue.</i>); the student joins them with a pronoun and commas, and says it with pauses.</p>""")


def be_get_used_to(b):
    """B1 Unit 26: used to + verb vs be used to / get used to + noun / -ing."""
    b.page(f"""{b.sec("+", "Grammar reference: be used to, get used to", "")}
<div class="box" style="margin-top:0"><h4>THREE DIFFERENT MEANINGS</h4><b>used to + verb</b> = a past habit (it isn't true now). <b>be used to + noun / -ing</b> = something is normal for you, not strange. <b>get used to + noun / -ing</b> = the process of it becoming normal. <i>I <b>used to live</b> in Rio. Now I live in Yakutsk. I'm <b>getting used to</b> the cold, but I'm not <b>used to wearing</b> so many clothes yet.</i></div>
{_h("1. FORM")}
{_tbl(["structure", "meaning", "example"], [
    ["<b>used to + verb</b>", "past habit or state", "<i>I <b>used to wear</b> glasses. · Did you <b>use to</b> live there?</i>"],
    ["<b>be used to + noun / -ing</b>", "it's normal for me (now)", "<i>The locals <b>are used to</b> the cold. · I'm <b>used to working</b> at night.</i>"],
    ["<b>get used to + noun / -ing</b>", "it's becoming normal (a change)", "<i>Visitors take a while to <b>get used to</b> it. · You'll <b>get used to living</b> underground.</i>"]], "8.2pt")}
{_h("2. ALL TENSES")}
<p class="small" style="margin:.5mm 0"><i>be</i> and <i>get</i> change tense; <i>used to</i> stays the same: <i>I <b>was</b> used to it. · I'<b>m getting</b> used to it. · I <b>got</b> used to it. · I'<b>ve</b> never <b>got</b> used to it. · You'<b>ll get</b> used to it. · I <b>can't get</b> used to it.</i></p>
<p class="small" style="margin:.5mm 0">Negative and questions: <i>I'm <b>not</b> used to the food. · <b>Are</b> you used to the time difference? · Did you <b>get</b> used to it?</i></p>
{_h("3. PRONUNCIATION")}
<p class="small" style="margin:.5mm 0">In all three, <i>used to</i> sounds like <b>/ˈjuːstə/</b> (<i>yoosta</i>), with an <b>s</b> sound, not z: <i>I'm yoosta it.</i></p>
<div class="box" style="margin-top:1.5mm"><h4>PRESENT HABITS</h4>For present habits, use <b>usually</b>, not <i>use to</i>: <i>I <b>usually</b> get up at 6.</i> (not <i>I use to get up at 6</i>).</div>
{_dont([("I'm used to wake up early.", "I'm used to <b>waking</b> up early."), ("I use to drink coffee every day.", "I <b>usually</b> drink coffee every day."), ("As a child, I was used to play outside.", "As a child, I <b>used to play</b> outside."), ("I'm not used with the heat.", "I'm not used <b>to</b> the heat."), ("I didn't used to…", "I didn't <b>use</b> to…")])}""",
    22, """<p>Brazilians translate <i>costumar</i> as <i>use to</i> for present habits and put the infinitive after <i>be used to</i> (<i>to</i> here is a preposition, so -ing follows). Drill: give a change (<i>a new job with night shifts</i>); the student says one sentence with each structure.</p>""")


def extreme_adjectives(b):
    """B1 Unit 27: ordinary vs extreme adjectives, intensifiers (very / absolutely / really), so... that, such... that."""
    b.page(f"""{b.sec("+", "Grammar reference: extreme adjectives, so and such", "")}
<div class="box" style="margin-top:0"><h4>VERY COLD OR FREEZING?</h4>An <b>extreme adjective</b> already means <i>very</i> + an ordinary adjective: <i>freezing</i> = very cold, <i>exhausted</i> = very tired. So we use different words to make them stronger: <i><b>very</b> cold</i> but <i><b>absolutely</b> freezing</i>.</div>
{_h("1. ORDINARY AND EXTREME")}
{_tbl(["ordinary", "extreme", "ordinary", "extreme"], [
    ["cold", "<b>freezing</b>", "tired", "<b>exhausted</b>"], ["hot", "<b>boiling</b>", "hungry", "<b>starving</b>"],
    ["big", "<b>huge</b>", "small", "<b>tiny</b>"], ["crowded", "<b>packed</b>", "dirty", "<b>filthy</b>"],
    ["angry", "<b>furious</b>", "tasty", "<b>delicious</b>"], ["good", "<b>fantastic, wonderful, terrific</b>", "bad", "<b>awful, terrible, horrible, appalling</b>"]], "8.2pt")}
{_h("2. WORDS THAT MAKE THEM STRONGER")}
{_tbl(["with ordinary adjectives", "with extreme adjectives", "with both"], [
    ["<b>very, extremely, a bit, quite</b><br><i>It's very cold. · I'm a bit tired.</i>", "<b>absolutely, completely, totally</b><br><i>It's absolutely freezing. · I'm completely exhausted.</i>", "<b>really, so</b><br><i>It's really cold. · It's really freezing!</i>"]], "8.2pt")}
{_h("3. SO… THAT, SUCH… THAT")}
<p class="small" style="margin:.5mm 0"><b>so + adjective (+ that…)</b>: <i>The wind was <b>so</b> strong <b>that</b> I couldn't hold the camera.</i> · <b>such + (a / an) + adjective + noun (+ that…)</b>: <i>It was <b>such a</b> long drive <b>that</b> I almost fell asleep.</i> · <i>They're <b>such</b> nice people!</i> (plural: no <i>a</i>)</p>
{_dont([("It's very freezing.", "It's <b>absolutely</b> / <b>really</b> freezing."), ("It's absolutely cold.", "It's <b>very</b> / <b>really</b> cold."), ("It was a so long drive.", "It was <b>such a</b> long drive."), ("It was such long.", "It was <b>so</b> long."), ("I'm very starving.", "I'm <b>absolutely</b> starving.")])}""",
    22, """<p>Brazilians say <i>very + extreme adjective</i> and mix up <i>so</i> and <i>such</i>. Drill: say an ordinary sentence (<i>The room was very small.</i>); the student upgrades it (<i>The room was absolutely tiny!</i>) and then adds a result with <i>so… that</i>.</p>""")


def polite_requests(b):
    """B1 Unit 28: polite requests and permission: Could you…?, Would you mind + -ing?, Do you mind if I…?, Would it be possible to…?, I was wondering if…"""
    b.page(f"""{b.sec("+", "Grammar reference: polite requests", "")}
<div class="box" style="margin-top:0"><h4>THE LONGER, THE MORE POLITE</h4>In English, a direct request (<i>Give me the bill.</i>) can sound rude. We use longer structures with strangers, at work and in hotels. Compare: <i>Can you help me?</i> → <i>Could you help me?</i> → <i>Would you mind helping me?</i> → <i>I was wondering if you could help me.</i></div>
{_h("1. ASKING SOMEONE TO DO SOMETHING")}
{_tbl(["structure", "example"], [
    ["<b>Can / Could you</b> + verb…?", "<i>Could you tell me what this charge is for?</i>"],
    ["<b>Would you mind</b> + -ing…?", "<i>Would you mind telling me what time breakfast is served?</i>"],
    ["<b>Would it be possible to</b> + verb…?", "<i>Would it be possible to leave my bags here until six?</i>"],
    ["<b>I was wondering if you could</b> + verb…", "<i>I was wondering if you could call me a taxi.</i>"]], "8.3pt")}
{_h("2. ASKING FOR PERMISSION")}
{_tbl(["structure", "example"], [
    ["<b>Can / Could / May I</b> + verb…?", "<i>Can I pay by card? · May I leave my bags here?</i>"],
    ["<b>Do you mind if I</b> + present…?", "<i>Do you mind if I leave my backpack here?</i>"],
    ["<b>Is it OK if I</b> + present…?", "<i>Is it OK if I check out a bit later?</i>"],
    ["<b>I was wondering if I could</b> + verb…", "<i>I was wondering if I could check in early.</i>"]], "8.3pt")}
<div class="box" style="margin-top:1.5mm"><h4>CAREFUL WITH MIND</h4><i>Would you mind…? / Do you mind if…?</i> = <i>Is it a problem for you?</i> So the answer <b>yes</b> is <b>Not at all. / Of course not. / No, go ahead.</b> If you answer <i>Yes</i>, you are saying no! To say no politely: <i>I'm sorry, but… / I'm afraid…</i></div>
{_dont([("Would you mind to help me?", "Would you mind <b>helping</b> me?"), ("Do you mind if I would open the window?", "Do you mind if I <b>open</b> the window?"), ("Can you to call a taxi?", "Can you <b>call</b> a taxi?"), ("I want the bill.", "<b>Could I have</b> the bill, please?"), ("Would you mind…? — Yes, sure!", "<b>Not at all.</b> / <b>Of course not.</b>")])}""",
    22, """<p>Brazilians often sound too direct in English (<i>I want…, Give me…</i>) because Portuguese uses tone and diminutives for politeness. They also answer <i>Yes</i> to <i>Would you mind…?</i> when they mean <i>OK</i>. Drill: say a direct request (<i>Open the window.</i>); the student makes it polite in three ways.</p>""")


def past_tenses_contrast(b):
    """B1 Unit 29: past simple vs present perfect vs past perfect."""
    b.page(f"""{b.sec("+", "Grammar reference: past simple, present perfect, past perfect", "")}
<div class="box" style="margin-top:0"><h4>THREE TIMES, THREE TENSES</h4>Ask yourself: <b>when?</b> A finished time in the past → <b>past simple</b>. From the past <b>up to now</b> (or no time given) → <b>present perfect</b>. <b>Before</b> another past moment → <b>past perfect</b>. <i>Tomás <b>moved</b> there in 2001. He <b>has lived</b> there for 25 years. Before that, he <b>had worked</b> in an office.</i></div>
{_h("1. FORM AND USE")}
{_tbl(["tense", "form", "use", "example"], [
    ["<b>past simple</b>", "worked · moved · didn't have", "finished actions at a finished time (yesterday, in 2001, ago, when…)", "<i>When he <b>moved</b> in, the house <b>had</b> no windows.</i>"],
    ["<b>present perfect</b>", "have / has + past participle", "from the past up to now (for, since); experiences (ever, never); recent results (just, already)", "<i>He <b>has lived</b> alone for 25 years. · He'<b>s never used</b> a smartphone.</i>"],
    ["<b>past perfect</b>", "had + past participle", "an action <b>before</b> another past action or time", "<i>Nobody <b>had lived</b> there for years. · I realized I <b>had never met</b> anyone so calm.</i>"]], "8pt")}
{_h("2. TIME EXPRESSIONS")}
{_tbl(["past simple", "present perfect", "past perfect"], [
    ["yesterday · last year · in 2001 · two days ago · when I was…", "for · since · ever · never · just · already · yet · so far", "before · already · by the time · when · never… before"]], "8.2pt")}
<p class="small" style="margin:.8mm 0">With <b>ago</b>, <b>yesterday</b> or <b>in + year</b>, never use the present perfect: <i>I <b>saw</b> him two days ago</i> (not <i>I've seen him two days ago</i>). If the order is clear (<i>before, after</i>), the past simple is also OK: <i>He worked in an office before he moved.</i></p>
{_dont([("I've met him last year.", "I <b>met</b> him last year."), ("I live here since 2020.", "I'<b>ve lived</b> here since 2020."), ("When I arrived, she already left.", "When I arrived, she <b>had already left</b>."), ("He lives there for 25 years.", "He <b>has lived</b> there for 25 years."), ("Did you ever been to Chile?", "<b>Have</b> you ever <b>been</b> to Chile?")])}""",
    22, """<p>Brazilians use the present simple with <i>for / since</i> (<i>I live here for five years</i>) and the present perfect with finished times. Drill: draw a timeline of Tomás's life (office → moved → now) and ask questions: <i>How long has he lived there? What had he done before?</i></p>""")


def have_something_done(b):
    """B1 Unit 31: causative have / get something done."""
    b.page(f"""{b.sec("+", "Grammar reference: have something done", "")}
<div class="box" style="margin-top:0"><h4>WHO DID IT?</h4>When <b>you</b> do the work: <i>I painted the kitchen.</i> When you <b>pay or ask someone else</b> to do it: <i>I <b>had</b> the kitchen <b>painted</b>.</i> The person who does the job is not important, so we usually don't say it. If we do, we use <b>by</b>: <i>We had the pipes checked <b>by a plumber</b>.</i></div>
{_h("1. FORM: have + object + past participle")}
{_tbl(["tense", "example"], [
    ["present simple", "<i>I <b>have</b> my hair <b>cut</b> every month.</i>"],
    ["present continuous", "<i>We'<b>re having</b> the kitchen <b>remodeled</b>.</i>"],
    ["past simple", "<i>We <b>had</b> the pipes <b>checked</b> last month.</i>"],
    ["present perfect", "<i>Have you <b>had</b> your eyes <b>tested</b> this year?</i>"],
    ["going to / will", "<i>We'<b>re going to have</b> the walls <b>painted</b>. · I'<b>ll have</b> it <b>fixed</b>.</i>"],
    ["modals / infinitive", "<i>You <b>need to have</b> the lock <b>changed</b>. · I <b>must get</b> my phone <b>repaired</b>.</i>"]], "8.3pt")}
{_h("2. GET SOMETHING DONE")}
<p class="small" style="margin:.5mm 0">In informal English, <b>get</b> = <b>have</b>: <i>She <b>got</b> her car <b>fixed</b>.</i> · <i>I need to <b>get</b> my phone <b>repaired</b>.</i></p>
{_h("3. SOMETHING BAD HAPPENED")}
<p class="small" style="margin:.5mm 0">The same structure can describe something bad that someone did to you: <i>I <b>had</b> my wallet <b>stolen</b> on the bus.</i> (= someone stole it)</p>
<div class="box" style="margin-top:1.5mm"><h4>WORD ORDER</h4>The <b>object</b> comes <b>before</b> the participle: <i>I had <b>my hair</b> cut</i> (= a hairdresser cut it). <i>I had cut my hair</i> is the past perfect (= I cut it myself, before).</div>
{_dont([("I cut my hair yesterday. (at the hairdresser)", "I <b>had my hair cut</b> yesterday."), ("We had painted the walls. (by a painter)", "We <b>had the walls painted</b>."), ("I'm going to fix my car. (at a garage)", "I'm going to <b>have / get my car fixed</b>."), ("She had her car fix.", "She had her car <b>fixed</b>."), ("I had stolen my phone.", "I <b>had my phone stolen</b>.")])}""",
    22, """<p>Brazilians say <i>I cut my hair</i> and <i>I'm going to fix my car</i> for jobs other people do, because Portuguese uses the same form. Drill: ask <i>Do you do it yourself or do you have it done?</i> for haircut, car wash, nails, ironing, painting the house.</p>""")


def geography_the_superlatives(b):
    """B1 Unit 32: the with geographical names; superlatives with in / of / ever / one of / second."""
    b.page(f"""{b.sec("+", "Grammar reference: the with place names, superlatives", "")}
<div class="box" style="margin-top:0"><h4>THE AMAZON, BUT MOUNT EVEREST</h4>With geographical names, the choice of <b>the</b> depends on the <b>type of place</b>. Big &ldquo;long or wide&rdquo; things (rivers, oceans, deserts, mountain ranges) take <b>the</b>; single mountains, lakes, continents and most countries don't.</div>
{_h("1. THE OR NO ARTICLE?")}
{_tbl(["the", "no article"], [
    ["rivers: <i>the Amazon, the Nile</i>", "single mountains: <i>Mount Everest, Aconcagua, Pico da Neblina</i>"],
    ["oceans and seas: <i>the Atlantic, the Caribbean</i>", "lakes: <i>Lake Titicaca, Lake Michigan</i>"],
    ["deserts: <i>the Sahara, the Atacama</i>", "continents: <i>South America, Africa</i>"],
    ["mountain ranges: <i>the Andes, the Alps</i>", "most countries and cities: <i>Brazil, Chile, São Paulo</i>"],
    ["plural or &ldquo;union&rdquo; names: <i>the United States, the Philippines, the UK</i>", "waterfalls (usually): <i>Angel Falls, Niagara Falls</i>"],
    ["regions: <i>the Pantanal, the Amazon rainforest</i>", "single islands: <i>Florianópolis, Easter Island</i>"]], "8.2pt")}
{_h("2. SUPERLATIVES")}
{_tbl(["pattern", "example"], [
    ["the + superlative + <b>in</b> + place", "<i>the highest mountain <b>in</b> Brazil · the driest desert <b>in</b> the world</i>"],
    ["the + superlative + <b>of</b> + group", "<i>the longest <b>of</b> the three rivers</i>"],
    ["<b>one of the</b> + superlative + <b>plural</b>", "<i>one of the largest wetland<b>s</b> in the world</i>"],
    ["the <b>second / third</b> + superlative", "<i>the second highest mountain</i>"],
    ["the + superlative + <b>I've ever</b> + participle", "<i>the most beautiful waterfall <b>I've ever seen</b></i>"]], "8.2pt")}
{_dont([("the Brazil · the Mount Everest", "<b>Brazil</b> · <b>Mount Everest</b>"), ("Amazon is a long river.", "<b>The</b> Amazon is…"), ("the highest mountain of Brazil", "the highest mountain <b>in</b> Brazil"), ("one of the biggest city", "one of the biggest <b>cities</b>"), ("the most beautiful place I ever saw", "… <b>I've ever seen</b>")])}""",
    22, """<p>Brazilians often add <i>the</i> to countries and mountains and use <i>of</i> after superlatives. Drill: say a place type (<i>river / mountain / lake / desert</i>); the student gives a real name with or without <i>the</i>, then a superlative sentence.</p>""")


def passive_reporting(b):
    """B1 Unit 33: impersonal passive: It is said that… / X is said to…; be expected / believed / thought / found / estimated to."""
    b.page(f"""{b.sec("+", "Grammar reference: it is said that, is said to", "")}
<div class="box" style="margin-top:0"><h4>WHO SAYS SO? NOBODY IN PARTICULAR</h4>When we report what people or experts in general say, think or expect, we often use the passive. It sounds more neutral and formal, and it's very common in the news and in articles. <i>People say commuting is stressful.</i> → <i><b>It is said that</b> commuting is stressful.</i> → <i>Commuting <b>is said to be</b> stressful.</i></div>
{_h("1. TWO STRUCTURES")}
{_tbl(["structure", "example"], [
    ["<b>It is / was + participle + that</b> + clause", "<i><b>It is believed that</b> working from home helps. · <b>It was estimated that</b> 60,000 people took part.</i>"],
    ["<b>subject + is / was + participle + to</b> + verb", "<i>Working from home <b>is believed to help</b>. · Commuting <b>was found to be</b> the least enjoyable activity.</i>"]], "8.3pt")}
<p class="small" style="margin:.5mm 0">Common verbs: <b>say, think, believe, expect, know, report, estimate, consider, find</b>.</p>
{_h("2. TIME")}
{_tbl(["meaning", "form", "example"], [
    ["the same time / the future", "<b>to + verb</b>", "<i>Prices <b>are expected to rise</b> next year.</i>"],
    ["an action in progress now", "<b>to be + -ing</b>", "<i>More people <b>are thought to be working</b> from home.</i>"],
    ["an earlier action", "<b>to have + participle</b>", "<i>The metro <b>is said to have cost</b> billions.</i>"]], "8.3pt")}
<div class="box" style="margin-top:1.5mm"><h4>NEGATIVE</h4><i>Prices are expected <b>not to</b> rise.</i> or <i>Prices <b>aren't</b> expected to rise.</i> Both are correct; the second is more common in speech.</div>
{_dont([("Commuting is said that it is stressful.", "<b>It is said that</b> commuting is stressful. / Commuting <b>is said to be</b> stressful."), ("It is believed to working from home helps.", "<b>It is believed that</b> working from home helps."), ("Prices are expected rise.", "Prices are expected <b>to</b> rise."), ("Is said that…", "<b>It</b> is said that…"), ("They are thought use the time.", "They are thought <b>to use</b> the time.")])}""",
    22, """<p>Brazilians often drop <i>it</i> (<i>Is said that…</i>) because Portuguese doesn't need a subject there, and mix the two structures. Drill: read a headline in the active (<i>Experts expect more rain.</i>); the student says it in both passive forms.</p>""")


def future_in_past(b):
    """B1 Unit 34: future in the past: was going to, was supposed to, was about to, would."""
    b.page(f"""{b.sec("+", "Grammar reference: was going to, was supposed to, was about to", "")}
<div class="box" style="margin-top:0"><h4>LOOKING FORWARD FROM THE PAST</h4>When we tell a story, we often talk about the future <b>as it looked at that moment in the past</b>: plans, schedules and things that nearly happened. Very often, the plan changed. <i>I <b>was going to</b> take the bus, but I got up late. · My flight <b>was supposed to</b> leave at eleven. · The driver <b>was about to</b> call a friend.</i></div>
{_h("1. THREE FORMS")}
{_tbl(["form", "meaning", "example"], [
    ["<b>was / were going to</b> + verb", "a plan or intention in the past (often it didn't happen)", "<i>I <b>was going to</b> take the subway, but I called a ride instead.</i>"],
    ["<b>was / were supposed to</b> + verb", "something arranged, scheduled or expected (often it didn't happen)", "<i>I <b>was supposed to</b> land at noon. · You <b>were supposed to</b> call me!</i>"],
    ["<b>was / were about to</b> + verb", "something that was going to happen very soon", "<i>The doors <b>were about to</b> close when I got to the gate.</i>"]], "8.2pt")}
{_h("2. WOULD AND THE PAST CONTINUOUS")}
{_tbl(["form", "example"], [
    ["<b>would</b> + verb (after <i>think, know, be sure, hope</i>)", "<i>I thought I <b>would</b> be on time. · I knew it <b>would</b> be a long day.</i>"],
    ["<b>past continuous</b> for a fixed arrangement", "<i>I <b>was flying</b> to Porto Alegre that Saturday.</i>"]], "8.2pt")}
<div class="box" style="margin-top:1.5mm"><h4>ADD WHAT HAPPENED</h4>These forms usually come with <b>but</b>, <b>when</b> or <b>so</b>: <i>I was going to drive, <b>but</b> the car broke down. · I was about to leave <b>when</b> the phone rang.</i></div>
{_dont([("I was going to took a taxi.", "I was going to <b>take</b> a taxi."), ("I was suppose to arrive at noon.", "I was <b>supposed</b> to arrive at noon."), ("It was for me to arrive at noon.", "I <b>was supposed to</b> arrive at noon."), ("I was about calling you.", "I was about <b>to call</b> you."), ("I thought I will be late.", "I thought I <b>would</b> be late.")])}""",
    22, """<p>Brazilians often translate the Portuguese structure word for word (<i>It was for me to arrive…</i>) and drop the <i>-d</i> in <i>supposed</i>, because it is silent in speech. Drill: give a plan (<i>take the bus</i>) and a problem (<i>it didn't come</i>); the student joins them: <i>I was going to take the bus, but it didn't come.</i></p>""")


def cause_result(b):
    """B1 Unit 35: cause and result: because / because of / due to; so / as a result / which means; cause sb to, lead to, make sb do, result in."""
    b.page(f"""{b.sec("+", "Grammar reference: cause and result", "")}
<div class="box" style="margin-top:0"><h4>WHY? AND WHAT HAPPENS NEXT?</h4>To explain problems and opinions, we connect <b>causes</b> and <b>results</b>. <i>Animals relax with tourists, <b>so</b> they may relax with predators too. · Urban birds are bold <b>because of</b> regular contact with people. · Feeding wild animals can <b>cause</b> them <b>to</b> depend on humans.</i></div>
{_h("1. GIVING THE CAUSE")}
{_tbl(["linker", "+ what?", "example"], [
    ["<b>because</b> / <b>as</b> / <b>since</b>", "a clause (subject + verb)", "<i>The trail closed <b>because</b> it rained all week.</i>"],
    ["<b>because of</b> / <b>due to</b>", "a noun or a noun phrase", "<i>The trail closed <b>because of</b> the rain. · The delay was <b>due to</b> the weather.</i>"]], "8.2pt")}
{_h("2. GIVING THE RESULT")}
{_tbl(["linker", "position", "example"], [
    ["<b>so</b>", "in the middle, after a comma", "<i>It was crowded, <b>so</b> we left early.</i>"],
    ["<b>As a result,</b> / <b>Because of this,</b> / <b>Therefore,</b> (formal)", "at the start of a new sentence", "<i>Visitors spend billions. <b>As a result,</b> parks can pay for conservation.</i>"],
    ["<b>which means (that)</b>", "after a comma, about the whole idea", "<i>The fish aren't afraid, <b>which means</b> they're used to people.</i>"]], "8.2pt")}
{_h("3. VERBS OF CAUSE AND RESULT")}
{_tbl(["verb", "example"], [
    ["<b>cause</b> + noun / <b>cause</b> sb <b>to</b> + verb", "<i>Noise can <b>cause</b> stress. · It <b>caused</b> the dolphins <b>to</b> leave.</i>"],
    ["<b>lead to</b> / <b>result in</b> + noun or -ing", "<i>Too many visitors can <b>lead to</b> pollution.</i>"],
    ["<b>make</b> sb + verb (no <i>to</i>)", "<i>Tourists <b>make</b> the animals <b>relax</b>.</i>"]], "8.2pt")}
{_dont([("Because of animals relax with people…", "<b>Because</b> animals relax with people… / <b>Because of</b> people…"), ("It caused that the animals left.", "It caused the animals <b>to leave</b>."), ("It can lead to increase pollution.", "It can lead to <b>an increase in</b> pollution."), ("It makes them to relax.", "It makes them <b>relax</b>."), ("The park closed due the rain.", "The park closed <b>due to</b> the rain.")])}""",
    22, """<p>Brazilians often use <i>because of</i> before a clause and put a <i>that</i> clause after <i>cause</i> (<i>It caused that…</i>), a word-for-word translation. Drill: give a cause (<i>heavy rain</i>) and a result (<i>the trail closed</i>); the student connects them in three ways: <i>because of / so / As a result,</i>.</p>""")


def suggestion_patterns(b):
    """B1 Unit 36: verb patterns after suggestion phrases: how about + -ing; why don't we / let's / shall we + verb; suggest + -ing / suggest (that) we + verb; it's worth + -ing."""
    b.page(f"""{b.sec("+", "Grammar reference: suggestions and verb patterns", "")}
<div class="box" style="margin-top:0"><h4>WHICH FORM COMES NEXT?</h4>Each suggestion phrase is followed by a fixed form: the <b>base form</b> (<i>go</i>), the <b>-ing form</b> (<i>going</i>) or a <b>noun</b> (<i>a hostel</i>). <i><b>Why don't we go</b> to Rio? · <b>How about taking</b> the bus? · <b>What about</b> Paraty? · <b>I suggest we stay</b> at a hostel.</i></div>
{_h("1. BASE FORM, -ING FORM OR NOUN")}
{_tbl(["+ base form (no <i>to</i>)", "+ -ing or a noun"], [
    ["<b>Why don't we / you</b> go…?", "<b>How about</b> going…? · <b>How about</b> a hostel?"],
    ["<b>Let's</b> go… · <b>Let's not</b> go…", "<b>What about</b> taking the bus? · <b>What about</b> Paraty?"],
    ["<b>Shall we</b> go…? (asking for agreement)", "<b>It's worth</b> booking early. · <b>It might be worth</b> trying."],
    ["<b>We could / You could</b> go…", "<b>I'd recommend</b> booking early."]], "8.3pt")}
{_h("2. THE VERB SUGGEST")}
{_tbl(["pattern", "example"], [
    ["<b>suggest + -ing</b> (the speaker is included)", "<i>Bruno <b>suggested renting</b> a house.</i>"],
    ["<b>suggest (that) + subject + base form</b>", "<i>I <b>suggest we book</b> early. · She <b>suggested (that) I take</b> a day off.</i>"],
    ["<b>suggest + noun</b>", "<i>Can you <b>suggest a good hotel</b>?</i>"]], "8.3pt")}
<div class="box" style="margin-top:1.5mm"><h4>SOFTER OR STRONGER?</h4>Softer: <i>Maybe we could… · I was thinking about… · What do you think about…?</i> · Stronger: <i>I really think we should… · Let's just…</i></div>
{_dont([("I suggest to go to Paraty.", "I suggest <b>going</b> to Paraty. / I suggest <b>we go</b> to Paraty."), ("How about to take the bus?", "How about <b>taking</b> the bus?"), ("Why we don't go to Rio?", "Why <b>don't we</b> go to Rio?"), ("Let's to meet at eight.", "Let's <b>meet</b> at eight."), ("It's worth to book early.", "It's worth <b>booking</b> early.")])}""",
    22, """<p>Brazilians often use <i>to</i> after <i>suggest</i>, <i>how about</i> and <i>it's worth</i>, and change the word order in <i>Why don't we…?</i>. Drill: say a plan (<i>take the bus</i>); the student makes four suggestions with it: <i>Why don't we take…? / How about taking…? / I suggest we take… / It's worth taking…</i>.</p>""")


def needs_doing(b):
    """B1 Unit 37: need to + verb; need + -ing / need to be + participle (passive meaning); don't need to / didn't need to."""
    b.page(f"""{b.sec("+", "Grammar reference: need to, needs changing, needs to be replaced", "")}
<div class="box" style="margin-top:0"><h4>WHO NEEDS TO DO IT? OR WHAT NEEDS TO BE DONE?</h4>With <b>need</b>, we can talk about a person (<i>You <b>need to bring</b> it in.</i>) or about the thing that someone must fix, clean or change (<i>The wipers <b>need changing</b>. · A part <b>needs to be replaced</b>.</i>).</div>
{_h("1. ACTIVE AND PASSIVE MEANING")}
{_tbl(["form", "meaning", "example"], [
    ["<b>person + need to</b> + verb", "the person must do it", "<i>You <b>need to bring</b> the car in on Thursday.</i>"],
    ["<b>thing + needs to be</b> + participle", "someone must do something to it (very common in American English)", "<i>The battery <b>needs to be replaced</b>.</i>"],
    ["<b>thing + needs</b> + -ing", "the same meaning, a little less formal", "<i>The wipers <b>need changing</b>. · My car <b>needs servicing</b>.</i>"]], "8.2pt")}
{_h("2. NO OBLIGATION")}
{_tbl(["form", "example"], [
    ["<b>don't / doesn't need to</b> + verb (= <b>don't have to</b>)", "<i>You <b>don't need to pay</b> extra for that.</i>"],
    ["<b>didn't need to</b> + verb (past)", "<i>The battery <b>didn't need to be replaced</b>; it only <b>needed recharging</b>.</i>"],
    ["<b>Do I need to…?</b> (question)", "<i><b>Do I need to</b> book an appointment?</i>"]], "8.2pt")}
<div class="box" style="margin-top:1.5mm"><h4>REMEMBER</h4><b>need</b> is a normal verb here: <i>it need<b>s</b>, does it need…?, it doesn't need…</i> Compare with Unit 31: <i>I'm <b>having</b> the brakes <b>checked</b>.</i> (someone does it for me).</div>
{_dont([("The battery needs to change.", "The battery needs <b>changing</b>. / needs <b>to be changed</b>."), ("It needs be replaced.", "It needs <b>to be</b> replaced."), ("You don't need pay extra.", "You don't need <b>to</b> pay extra."), ("The car need servicing.", "The car <b>needs</b> servicing."), ("You need not to pay.", "You <b>don't need to</b> pay.")])}""",
    22, """<p>Brazilians often say <i>The battery needs to change</i>, which means the battery must change itself. Ask: <i>Who changes it?</i> Drill: point at things in the room or on the screen (<i>the window, my phone, the plant</i>); the student says what each one needs (<i>The window needs cleaning. The plant needs to be watered.</i>).</p>""")


def wish_present(b):
    """B1 Unit 38: wishes about the present: wish + past simple, wish + could, wish + would(n't), If only."""
    b.page(f"""{b.sec("+", "Grammar reference: I wish, If only", "")}
<div class="box" style="margin-top:0"><h4>WISHING THINGS WERE DIFFERENT</h4>We use <b>wish</b> to say that we want a present situation to be different. The verb goes <b>one step back</b> into the past, but the meaning is <b>now</b>. <i>My family lives far away. → I <b>wish</b> my family <b>lived</b> closer. · I can't see my mom. → I <b>wish</b> I <b>could</b> see her.</i></div>
{_h("1. THREE PATTERNS")}
{_tbl(["pattern", "use", "example"], [
    ["<b>wish + past simple</b>", "a situation now", "<i>I wish I <b>spoke</b> better Portuguese. · I wish I <b>didn't have</b> so much paperwork.</i>"],
    ["<b>wish + could</b> + verb", "an ability or a possibility now", "<i>I wish I <b>could</b> have dinner with my mom on Sundays.</i>"],
    ["<b>wish + someone / something + would(n't)</b> + verb", "a complaint: we want another person (or the weather) to change", "<i>I wish people <b>wouldn't</b> switch to English. · I wish it <b>would</b> stop raining.</i>"]], "8.1pt")}
{_h("2. MORE DETAILS")}
{_tbl(["point", "example"], [
    ["<b>be</b>: <i>were</i> for all persons (more formal), <i>was</i> in speech", "<i>I wish I <b>were</b> / <b>was</b> at home right now.</i>"],
    ["<b>If only</b> = a stronger wish", "<i><b>If only</b> I had more time!</i>"],
    ["not <b>wish + would</b> about yourself", "<i>I wish I <b>could</b> stop worrying.</i> (not <i>I wish I would</i>)"],
    ["for a future you think is possible, use <b>hope</b>", "<i>I <b>hope</b> my mom visits next year.</i>"]], "8.1pt")}
{_dont([("I wish I speak better Portuguese.", "I wish I <b>spoke</b> better Portuguese."), ("I wish I can see my mom.", "I wish I <b>could</b> see my mom."), ("I wish I would have more time.", "I wish I <b>had</b> more time."), ("I wish you have a great trip!", "I <b>hope</b> you have a great trip!"), ("I wish my family live closer.", "I wish my family <b>lived</b> closer.")])}""",
    22, """<p>Brazilians often use the present after <i>wish</i> (<i>I wish I speak…</i>) and use <i>wish</i> for good wishes about the future (<i>I wish you have a great trip</i>), where English uses <i>hope</i>. Drill: say a fact (<i>I don't have a car.</i>); the student turns it into a wish (<i>I wish I had a car.</i>).</p>""")


def future_continuous(b):
    """B1 Unit 39: future continuous (will be + -ing): in progress at a future time, plans that will happen anyway, polite questions about plans."""
    b.page(f"""{b.sec("+", "Grammar reference: the future continuous", "")}
<div class="box" style="margin-top:0"><h4>WILL BE + -ING</h4>We use the <b>future continuous</b> for an action that will be <b>in progress</b> at a time in the future. <i>Don't call at nine. We'<b>ll be having</b> dinner. · This time tomorrow I'<b>ll be flying</b> to Porto Alegre.</i></div>
{_h("1. FORM")}
{_tbl(["", "form", "example"], [
    ["<b>+</b>", "<b>will ('ll) be</b> + verb-<b>ing</b>", "<i>I'<b>ll be working</b> all day on Saturday.</i>"],
    ["<b>−</b>", "<b>won't be</b> + verb-<b>ing</b>", "<i>She <b>won't be coming</b> to the party.</i>"],
    ["<b>?</b>", "<b>Will</b> + subject + <b>be</b> + verb-<b>ing</b>?", "<i><b>Will</b> you <b>be using</b> the car tonight?</i>"]], "8.1pt")}
{_h("2. USES")}
{_tbl(["use", "example"], [
    ["an action in progress at a future time (<i>at eight tonight, this time tomorrow, all afternoon</i>)", "<i>I'<b>ll be cooking</b> all afternoon, so come hungry!</i>"],
    ["a reason why you are not free (common when you make plans)", "<i>Saturday isn't good for me. I'<b>ll be working</b> a twelve-hour shift.</i>"],
    ["a polite question about someone's plans (softer than <i>Will you…?</i>)", "<i><b>Will</b> you <b>be using</b> the car tonight?</i> (I'd like to borrow it.)"],
    ["compare: <b>present continuous</b> = an arrangement; <b>will</b> = a promise or a quick decision", "<i>I'<b>m having</b> a get-together on Friday. · OK, I'<b>ll call</b> you tomorrow.</i>"],
    ["state verbs (<i>have</i> = possess, <i>know, like, be</i>) are not used in the continuous", "<i>I <b>have</b> an appointment. · I'<b>ll know</b> tomorrow.</i>"]], "8.1pt")}
{_dont([("I will working on Saturday.", "I'<b>ll be working</b> on Saturday."), ("I'll be sending you the report. (a promise)", "I'<b>ll send</b> you the report."), ("I'm having an appointment on Friday.", "I <b>have</b> an appointment on Friday."), ("I'll be knowing the answer tomorrow.", "I'<b>ll know</b> the answer tomorrow."), ("Tomorrow at eight I'll have dinner, so don't call.", "Tomorrow at eight I'<b>ll be having</b> dinner.")])}""",
    22, """<p>Many Brazilians overuse <i>will be + -ing</i> in emails and on the phone for promises and simple future actions (<i>I'll be sending…, I'll be checking…</i>). In English this sounds strange: use <i>I'll send…</i>. Keep the future continuous for actions in progress at a future time. Drill: say a time (<i>tomorrow at 10</i>); the student says what they'll be doing.</p>""")


def probability_chance(b):
    """B1 Unit 41: expressing probability: be bound / certain to, be likely / unlikely to, tend to, might / could, expressions with chance."""
    b.page(f"""{b.sec("+", "Grammar reference: expressing probability", "")}
<div class="box" style="margin-top:0"><h4>HOW PROBABLE IS IT?</h4>We use these structures to say how sure we are that something will happen, or that something usually happens. After <b>bound, certain, likely, unlikely</b> and <b>tend</b>, use <b>to + base form</b>. <i>Clinics <b>are bound to be</b> packed on Mondays.</i></div>
{_h("1. FROM 100% TO 0%")}
{_tbl(["how sure?", "structure", "example"], [
    ["<b>certain</b>", "<b>be bound to</b> · <b>be certain / sure to</b> + base form", "<i>The traffic <b>is certain to be</b> terrible. · We<b>'re bound to see</b> accidents.</i>"],
    ["<b>very likely / likely</b>", "<b>be likely to</b> + base form · <b>should</b> + base form", "<i>The interviewers <b>are likely to be</b> tired. · The bus <b>should be</b> here soon.</i>"],
    ["<b>usually true</b>", "<b>tend to</b> + base form (a habit or a general pattern)", "<i>People <b>tend to be</b> more relaxed later in the week.</i>"],
    ["<b>possible</b>", "<b>might / could / may</b> + base form", "<i>Rafa <b>might want</b> to leave early.</i>"],
    ["<b>unlikely</b>", "<b>be unlikely to</b> + base form", "<i>You<b>'re unlikely to have</b> any distractions.</i>"],
    ["<b>certain not</b>", "<b>be certain not to</b> + base form · <b>there's no chance</b> (that)…", "<i>He<b>'s certain not to come</b>. · <b>There's no chance</b> you'll skip it!</i>"]], "8.1pt")}
{_h("2. EXPRESSIONS WITH CHANCE")}
{_tbl(["structure", "example"], [
    ["there's a <b>good / fair / slight / little / no</b> chance (that) + clause", "<i><b>There's a good chance</b> they'll meet again on the weekend.</i>"],
    ["(subject) <b>has a good chance of</b> + verb-<b>ing</b>", "<i>You <b>have a good chance of getting</b> the job.</i>"],
    ["<b>Is there any chance</b> you could…? (a very polite request)", "<i><b>Is there any chance</b> you could call me at lunchtime?</i>"]], "8.1pt")}
{_dont([("He is bound to won the job.", "He's bound <b>to win</b> the job."), ("It's probable that he comes.", "He's <b>likely to come</b>. / He'll <b>probably</b> come."), ("There's a big chance of rain.", "There's a <b>good</b> chance of rain."), ("You have a good chance to get the job.", "You have a good chance <b>of getting</b> the job."), ("She tends to arriving late.", "She tends <b>to arrive</b> late.")])}""",
    30, """<p>Brazilians often translate word for word from Portuguese: <i>It's probable that…</i> (correct but formal and rare in speech) and <i>a big chance</i>. Teach <i>be likely to</i> and <i>a good chance</i>. <i>Bound to</i> is very common in speech for things we are sure about, often negative or ironic: <i>It's bound to rain on my day off!</i> Drill: say a situation; the student answers with a structure from each line of the scale.</p>""")


def exclamations(b):
    """B1 Unit 42: exclamations: What (a/an)…! How…! so / such (a)…! and ready-made reactions."""
    b.page(f"""{b.sec("+", "Grammar reference: exclamations", "")}
<div class="box" style="margin-top:0"><h4>SHOWING HOW YOU FEEL</h4>We use exclamations to react to news, people and situations: surprise, happiness, sympathy or annoyance. Choose <b>what</b> or <b>how</b> by the word that comes next: a <b>noun</b> needs <b>what</b>, an <b>adjective</b> alone needs <b>how</b>. <i><b>What a week!</b> · <b>How embarrassing!</b></i></div>
{_h("1. WHAT AND HOW")}
{_tbl(["structure", "example"], [
    ["<b>What a / an</b> (+ adjective) + <b>singular countable noun</b>", "<i><b>What a</b> week! · <b>What a</b> beautiful day! · <b>What an</b> amazing view!</i>"],
    ["<b>What</b> (+ adjective) + <b>plural</b> or <b>uncountable noun</b> (no <i>a</i>)", "<i><b>What</b> lovely people! · <b>What</b> terrible weather! · <b>What</b> good news!</i>"],
    ["<b>How</b> + adjective", "<i><b>How</b> embarrassing! · <b>How</b> rude! · <b>How</b> kind <b>of you</b>!</i>"],
    ["<b>How</b> + adjective / adverb + subject + verb", "<i><b>How</b> fast she speaks! · <b>How</b> lucky you are!</i>"]], "8.1pt")}
{_h("2. SO AND SUCH")}
{_tbl(["structure", "example"], [
    ["<b>so</b> + adjective / adverb", "<i>You're <b>so</b> lucky! · I was <b>so</b> nervous! · She talks <b>so</b> fast!</i>"],
    ["<b>such a / an</b> + (adjective) + singular noun", "<i>It's <b>such a</b> nice surprise! · You're going to be <b>such a</b> good teacher.</i>"],
    ["<b>such</b> + (adjective) + plural / uncountable noun", "<i>They're <b>such</b> good friends! · It was <b>such</b> great news!</i>"]], "8.1pt")}
{_h("3. READY-MADE REACTIONS")}
{_tbl(["the news is…", "say"], [
    ["good", "<i>What great news! · Good for you! · How exciting!</i>"],
    ["a small problem", "<i>What a shame! · What a pity! · Never mind.</i>"],
    ["a problem that ended well", "<i>What a relief!</i>"],
    ["a surprise", "<i>What a coincidence! · What a small world!</i>"]], "8.1pt")}
{_dont([("What a terrible weather!", "<b>What</b> terrible weather!"), ("What a good news!", "<b>What</b> good news!"), ("How beautiful day!", "<b>What a</b> beautiful day!"), ("What beautiful!", "<b>How</b> beautiful!"), ("It's so a nice surprise!", "It's <b>such a</b> nice surprise!"), ("How kind from you!", "How kind <b>of</b> you!")])}""",
    30, """<p>Portuguese uses the same word for most exclamations, so Brazilians often choose <i>what</i> or <i>how</i> at random. Teach the test: noun → <i>what</i>; adjective alone → <i>how</i>. <i>News, weather, advice</i> and <i>information</i> are uncountable: no <i>a</i>. Intonation: start high and fall (<i>What a reLIEF!</i>). Drill: say a situation (<i>I lost my phone. · I found it in the fridge.</i>); the student reacts with a different structure each time.</p>""")


def reflexive_pronouns(b):
    """B1 Unit 43: reflexive pronouns (myself…themselves), by + reflexive, fixed expressions, each other; verbs that are not reflexive in English."""
    b.page(f"""{b.sec("+", "Grammar reference: myself, yourself, each other", "")}
<div class="box" style="margin-top:0"><h4>WHEN THE SUBJECT AND THE OBJECT ARE THE SAME PERSON</h4>We use a <b>reflexive pronoun</b> when the person who does the action also receives it. <i>I've been teaching <b>myself</b> Portuguese.</i> (I teach me.) English uses reflexive pronouns <b>much less</b> than Portuguese.</div>
{_h("1. THE FORMS")}
{_tbl(["I", "you (one)", "he / she / it", "we", "you (two or more)", "they"], [
    ["<b>myself</b>", "<b>yourself</b>", "<b>himself / herself / itself</b>", "<b>ourselves</b>", "<b>yourselves</b>", "<b>themselves</b>"]], "8.3pt")}
{_h("2. HOW WE USE THEM")}
{_tbl(["use", "example"], [
    ["the same person does and receives the action", "<i>Did you hurt <b>yourself</b>? · She looked at <b>herself</b> in the mirror.</i>"],
    ["emphasis: nobody else did it", "<i>We painted the kitchen <b>ourselves</b>. · I made it <b>myself</b>!</i>"],
    ["<b>by</b> + reflexive = alone, or without help", "<i>She lives <b>by herself</b>. · I went to the museum <b>by myself</b>.</i>"],
    ["fixed expressions (hosts love them)", "<i><b>Make yourself at home.</b> · <b>Help yourself</b> (to some coffee). · <b>Enjoy yourselves!</b></i>"]], "8.1pt")}
{_h("3. THEMSELVES OR EACH OTHER?")}
{_tbl(["structure", "meaning", "example"], [
    ["<b>themselves / ourselves</b>", "each person → the same person", "<i>They took photos of <b>themselves</b>.</i> (selfies)"],
    ["<b>each other</b>", "A → B and B → A", "<i>They took photos of <b>each other</b>. · You can teach <b>each other</b>!</i>"]], "8.1pt")}
<div class="box" style="margin-top:1.5mm"><h4>NOT REFLEXIVE IN ENGLISH</h4>These verbs have <b>no</b> reflexive pronoun: <b>relax · feel · wake up · get up · get dressed · shower · sit down · worry · remember · complain · meet</b>. <i>Go and <b>relax</b>. · I <b>feel</b> tired. · We <b>met</b> in 2019.</i></div>
{_dont([("I relaxed myself on the sofa.", "I <b>relaxed</b> on the sofa."), ("I feel myself tired.", "I <b>feel</b> tired."), ("They love themselves. (= A loves B)", "They love <b>each other</b>."), ("I did it by me.", "I did it <b>by myself</b>."), ("Help you!", "<b>Help yourself!</b>"), ("Enjoy! (to two people)", "<b>Enjoy yourselves!</b> / Have fun!")])}""",
    30, """<p>Portuguese uses a reflexive pronoun with many everyday verbs, so Brazilians add <i>myself</i> to <i>relax, feel, worry, remember</i> and <i>sit down</i>. Teach the short list in the box. <i>Each other</i> is often confused with <i>themselves</i>: draw two arrows (A → B, B → A). Drill: say a sentence in the third person (<i>Ana and Carol hugged…</i>); the student finishes it with <i>each other</i>, a reflexive or nothing.</p>""")


def ability(b):
    """B1 Unit 44: ability: can / could / be able to in all tenses; could vs was able to / managed to for one specific success."""
    b.page(f"""{b.sec("+", "Grammar reference: could, be able to, manage to", "")}
<div class="box" style="margin-top:0"><h4>TALKING ABOUT ABILITY</h4><b>can</b> has only two forms: <b>can</b> (present) and <b>could</b> (past). For every other tense, and after another verb, use <b>be able to</b>. <i>I hope I'll <b>be able to</b> help someone one day.</i></div>
{_h("1. ABILITY IN DIFFERENT TIMES")}
{_tbl(["time", "form", "example"], [
    ["present", "<b>can</b> · <b>am / is / are able to</b>", "<i>I <b>can</b> carry it by myself. · Are you <b>able to</b> come?</i>"],
    ["past (general)", "<b>could</b> · <b>couldn't</b>", "<i>When I was a kid, I <b>could</b> do everything by myself.</i>"],
    ["future", "<b>will be able to</b> · <b>won't be able to</b>", "<i>Sorry, I <b>won't be able to</b> come on Saturday.</i>"],
    ["present perfect", "<b>have / has been able to</b>", "<i>I<b>'ve been able to</b> save some money since I started work.</i>"],
    ["after a modal or <i>to</i>", "<b>might / should be able to</b> · <b>want / hope to be able to</b>", "<i>I <b>might be able to</b> help you next week.</i>"]], "8.1pt")}
{_h("2. ONE SPECIFIC SUCCESS IN THE PAST")}
{_tbl(["meaning", "form", "example"], [
    ["a general ability (many times)", "<b>could</b>", "<i>She <b>could</b> swim when she was five.</i>"],
    ["one specific situation, it worked", "<b>was / were able to</b> · <b>managed to</b> (not <i>could</i>)", "<i>We <b>managed to</b> carry it up three floors. · He <b>was able to</b> get a new card.</i>"],
    ["it didn't work (general or specific)", "<b>couldn't</b> = <b>wasn't able to</b> = <b>didn't manage to</b>", "<i>I <b>couldn't</b> sleep. · I <b>wasn't able to</b> get any money.</i>"]], "8.1pt")}
<div class="box" style="margin-top:1.5mm"><h4>MANAGE</h4><b>managed to</b> = it was difficult, but I did it. <i>I <b>managed to</b> get the job!</i> · <b>I can manage.</b> = I don't need help, thanks.</div>
{_dont([("Yesterday I could finish the report.", "Yesterday I <b>managed to / was able to</b> finish the report."), ("I will can help you.", "I'll <b>be able to</b> help you."), ("I didn't can sleep.", "I <b>couldn't</b> sleep."), ("I have could save money.", "I<b>'ve been able to</b> save money."), ("We managed carrying it.", "We managed <b>to carry</b> it."), ("I can to swim.", "I can <b>swim</b>.")])}""",
    30, """<p>Portuguese uses the same verb for <i>could</i> and <i>managed to</i>, so Brazilians say <i>Yesterday I could finish it</i> for one success. In the negative, <i>couldn't</i> is always fine. Other typical mistakes: <i>will can</i> and <i>have could</i>. Drill: ask about last week (<i>Did you finish everything? Did you find a parking space?</i>); the student answers with <i>managed to / was able to / couldn't</i>.</p>""")


def question_tags(b):
    """B1 Unit 45: question tags: form (positive → negative tag, same auxiliary), special tags, intonation and answers."""
    b.page(f"""{b.sec("+", "Grammar reference: question tags", "")}
<div class="box" style="margin-top:0"><h4>CHECKING AND MAKING CONVERSATION</h4>A <b>question tag</b> is a short question at the end of a sentence. We use it to check something we think is true, or just to keep the conversation going. A <b>positive</b> sentence takes a <b>negative</b> tag, and a <b>negative</b> sentence takes a <b>positive</b> tag, with the <b>same auxiliary</b> and a <b>pronoun</b>. <i>It's a long flight, <b>isn't it</b>?</i></div>
{_h("1. THE TAG FOLLOWS THE VERB")}
{_tbl(["verb in the sentence", "positive → negative tag", "negative → positive tag"], [
    ["<b>be</b>", "<i>These sandwiches are huge, <b>aren't they</b>?</i>", "<i>You aren't tired, <b>are you</b>?</i>"],
    ["present simple", "<i>You live near here, <b>don't you</b>?</i>", "<i>You don't work on Wednesdays, <b>do you</b>?</i>"],
    ["past simple", "<i>You put it in your jacket, <b>didn't you</b>?</i>", "<i>She didn't call, <b>did she</b>?</i>"],
    ["present perfect", "<i>You've been to Paraty, <b>haven't you</b>?</i>", "<i>He hasn't finished, <b>has he</b>?</i>"],
    ["modal verbs", "<i>You can swim, <b>can't you</b>? · It'll be fun, <b>won't it</b>?</i>", "<i>It won't rain, <b>will it</b>?</i>"]], "8.1pt")}
{_h("2. SPECIAL TAGS")}
{_tbl(["sentence", "tag", "example"], [
    ["<b>I'm…</b>", "<b>aren't I?</b>", "<i>I'm late again, <b>aren't I</b>?</i>"],
    ["<b>Let's…</b>", "<b>shall we?</b>", "<i>Let's get a coffee, <b>shall we</b>?</i>"],
    ["an order or a request", "<b>will you? / could you?</b>", "<i>Close the door, <b>will you</b>?</i>"],
    ["<b>nobody, nothing, never</b> (negative meaning)", "a positive tag", "<i>Nobody called, <b>did they</b>? · You never cook, <b>do you</b>?</i>"]], "8.1pt")}
<div class="box" style="margin-top:1.5mm"><h4>INTONATION AND ANSWERS</h4><b>Falling ↘</b>: you're sure, you want agreement (<i>Lovely day, isn't it? ↘</i>). <b>Rising ↗</b>: a real question, you aren't sure (<i>You're from Recife, aren't you? ↗</i>). Answer about the <b>facts</b>: <i>You don't eat meat, do you? → <b>No, I don't.</b></i> (= I don't eat meat) · <i><b>Yes, I do.</b></i> (= I eat meat)</div>
{_dont([("You're Brazilian, no?", "You're Brazilian, <b>aren't you</b>?"), ("It's hot, isn't?", "It's hot, <b>isn't it</b>?"), ("You went there, don't you?", "You went there, <b>didn't you</b>?"), ("You don't like coffee, don't you?", "You don't like coffee, <b>do you</b>?"), ("I'm right, am not I?", "I'm right, <b>aren't I</b>?")])}""",
    30, """<p>Portuguese uses one fixed tag for every sentence, so Brazilians often say <i>…, no?</i> or <i>…, right?</i> all the time. <i>Right?</i> is fine in informal American English, but students need real tags to understand native speakers. Practice the falling tune first: most tags in conversation are not real questions. Answers are a classic problem: after a negative sentence, students say <i>Yes</i> to agree. Drill: say true and false sentences about the student with a tag; they answer with the facts.</p>""")


def apologies_promises(b):
    """B1 Unit 46: sorry about / for / to / (that); apologize (to sb) for; verb + person + for + -ing (blame, forgive, thank); regret + -ing; promises with will."""
    b.page(f"""{b.sec("+", "Grammar reference: sorry for, apologize for, I'll…", "")}
<div class="box" style="margin-top:0"><h4>APOLOGIZING AND PROMISING</h4>After <b>sorry</b> and <b>apologize</b>, the preposition or form depends on what comes next. A preposition (<b>about, for</b>) is followed by a <b>noun</b> or a verb in <b>-ing</b>. We usually promise with <b>will / won't</b>: <i>It <b>won't</b> happen again.</i></div>
{_h("1. SORRY AND APOLOGIZE")}
{_tbl(["structure", "example"], [
    ["<b>sorry about</b> + noun", "<i>Sorry <b>about</b> the mess. · I'm sorry <b>about</b> that.</i>"],
    ["<b>sorry for</b> + noun / verb-<b>ing</b>", "<i>I'm sorry <b>for</b> my mistake. · Sorry <b>for eating</b> your sandwich.</i>"],
    ["<b>sorry (that)</b> + subject + verb", "<i>I'm so sorry <b>I'm</b> late. · Sorry <b>I forgot</b> your birthday.</i>"],
    ["<b>sorry to</b> + base form (now, or bad news)", "<i>Sorry <b>to keep</b> you waiting. · I'm sorry <b>to hear</b> that.</i>"],
    ["<b>apologize (to</b> somebody) <b>for</b> + noun / -ing (more formal)", "<i>We sincerely <b>apologize for</b> the delay. · I want to <b>apologize to</b> you <b>for</b> my behavior.</i>"]], "8.1pt")}
{_h("2. BLAME, FORGIVE, THANK, REGRET")}
{_tbl(["structure", "example"], [
    ["<b>blame / forgive / thank</b> + somebody + <b>for</b> + noun / -ing", "<i>Don't <b>blame</b> the driver <b>for</b> the mistake. · <b>Forgive</b> me <b>for forgetting</b> your name.</i>"],
    ["<b>regret</b> + -ing (something in the past)", "<i>I <b>regret not taking</b> the train.</i>"],
    ["<b>explain</b> + something + <b>to</b> somebody", "<i>Can you <b>explain</b> the problem <b>to me</b>?</i>"]], "8.1pt")}
{_h("3. PROMISES")}
{_tbl(["structure", "example"], [
    ["<b>will / won't</b> + base form", "<i>I<b>'ll buy</b> you lunch. · It <b>won't happen</b> again.</i>"],
    ["<b>I promise (that)</b> I'll… · <b>I promise to</b> + base form", "<i><b>I promise</b> I'll call you tomorrow. · <b>I promise to</b> be on time.</i>"],
    ["fixed phrase", "<i><b>I'll make it up to you.</b></i> (I'll do something nice to fix it.)"]], "8.1pt")}
{_dont([("I apologize you.", "I apologize <b>to</b> you."), ("Sorry for to be late.", "Sorry <b>for being</b> late. / Sorry <b>I'm</b> late."), ("Explain me the problem.", "Explain the problem <b>to me</b>."), ("I promise I call you.", "I promise I<b>'ll</b> call you."), ("Forgive me to forget.", "Forgive me <b>for forgetting</b>."), ("Excuse me, I'm late.", "<b>Sorry</b> I'm late.")])}""",
    30, """<p>Brazilians often use <i>Excuse me</i> to apologize because Portuguese uses one word for both. In English, <i>Excuse me</i> comes <b>before</b> (to get attention or pass), <i>Sorry</i> comes <b>after</b> a mistake. Other typical mistakes: <i>apologize you</i> (no <i>to</i>), <i>explain me</i>, <i>sorry for to</i>. Drill: say a small problem (<i>You stepped on my foot. · You're late again.</i>); the student apologizes with a different structure each time and adds a promise.</p>""")


def both_either_neither(b):
    """B1 Unit 47: both … and, either … or, neither … nor; both / either / neither (of us); verb agreement; not … either."""
    b.page(f"""{b.sec("+", "Grammar reference: both, either, neither", "")}
<div class="box" style="margin-top:0"><h4>TALKING ABOUT TWO THINGS OR TWO PEOPLE</h4><b>both</b> = this one <b>and</b> that one (+) · <b>either</b> = this one <b>or</b> that one (one of two) · <b>neither</b> = <b>not</b> this one <b>and not</b> that one (–). <i><b>Both of us</b> listen to music all day, but <b>neither of us</b> likes the music at the gym.</i></div>
{_h("1. PAIRED STRUCTURES")}
{_tbl(["structure", "meaning", "example"], [
    ["<b>both</b> A <b>and</b> B", "A + B", "<i>I listen to <b>both</b> jazz <b>and</b> classical.</i>"],
    ["<b>either</b> A <b>or</b> B", "A or B (a choice)", "<i>I listen <b>either</b> on my phone <b>or</b> on my laptop.</i>"],
    ["<b>neither</b> A <b>nor</b> B", "not A and not B", "<i>I can play <b>neither</b> the piano <b>nor</b> the guitar.</i>"]], "8.1pt")}
{_h("2. BOTH / EITHER / NEITHER (OF) + NOUN OR PRONOUN")}
{_tbl(["structure", "verb", "example"], [
    ["<b>both</b> (+ <b>of</b>) + plural noun · <b>both of us / them</b>", "plural", "<i><b>Both</b> (of) my brothers <b>play</b> the guitar. · <b>Both of us are</b> going.</i>"],
    ["<b>either / neither</b> + singular noun", "singular", "<i><b>Neither</b> song <b>is</b> good. · You can sit in <b>either</b> chair.</i>"],
    ["<b>either of / neither of</b> + the / my… + plural noun · <b>neither of us</b>", "singular (plural is common in speech)", "<i><b>Neither of us has</b> a record player.</i>"],
    ["<b>Neither A nor B</b> as subject", "agrees with B", "<i><b>Neither</b> Danny <b>nor</b> Bruno <b>plays</b> the piano.</i>"]], "8.1pt")}
<div class="box" style="margin-top:1.5mm"><h4>NEGATIVE VERB? USE EITHER</h4>English has only <b>one</b> negative in a sentence. With a negative verb, use <b>either</b>, not <i>neither</i>: <i>I <b>don't</b> like <b>either</b> of them.</i> = <i>I like <b>neither</b> of them.</i> · Short answers: <i>Which one? — <b>Either</b>. (I don't mind.) · <b>Neither</b>. (I don't like them.) · <b>Both</b>!</i></div>
{_dont([("I don't like neither of them.", "I don't like <b>either</b> of them."), ("Neither of us don't play.", "<b>Neither</b> of us <b>plays</b>."), ("I like both of rock and jazz.", "I like <b>both</b> rock <b>and</b> jazz."), ("Neither Danny or Bruno…", "Neither Danny <b>nor</b> Bruno…"), ("The both songs are good.", "<b>Both</b> songs / <b>Both</b> the songs are good.")])}""",
    30, """<p>Portuguese allows two negatives (<i>don't … neither</i>), so Brazilians produce <i>I don't like neither</i>. Teach: one negative only, so a negative verb takes <i>either</i>. Pronunciation: <i>either</i> and <i>neither</i> are said /ˈiːðər/ or /ˈaɪðər/ in American English; /iː/ is more common. Drill: compare yourself and the student (<i>Do you play an instrument? Do you like samba?</i>) and say true sentences with <i>both of us / neither of us</i>.</p>""")


def reported_questions(b):
    """B1 Unit 48: reported questions (if / whether, wh- + statement word order) and reported requests and orders (ask / tell + person + (not) to)."""
    b.page(f"""{b.sec("+", "Grammar reference: he asked me what I wanted", "")}
<div class="box" style="margin-top:0"><h4>REPORTING QUESTIONS AND REQUESTS</h4>A reported question is <b>not a question</b> any more: use <b>statement word order</b> (subject + verb), no <i>do / does / did</i> and no question mark. After a past reporting verb, the tense usually moves back, like reported statements (Unit 22). <i>"What do you really want?" → He asked me <b>what I really wanted</b>.</i></div>
{_h("1. REPORTED QUESTIONS")}
{_tbl(["direct question", "reported question", "rule"], [
    ["<i>\"Do you want to go alone?\"</i>", "<i>He asked <b>if / whether I wanted</b> to go alone.</i>", "yes / no question → <b>if</b> or <b>whether</b>"],
    ["<i>\"What do you really want?\"</i>", "<i>He asked me <b>what I really wanted</b>.</i>", "wh- word + subject + verb"],
    ["<i>\"Where are you going?\"</i>", "<i>She asked <b>where I was going</b>.</i>", "present → past"],
    ["<i>\"When will you come back?\"</i>", "<i>My sister asked <b>when I would come</b> back.</i>", "will → would"],
    ["<i>\"Are you breaking up?\"</i>", "<i>My friends keep asking <b>whether we're breaking up</b>.</i>", "present reporting verb: no change"]], "8.1pt")}
{_h("2. REPORTED REQUESTS AND ORDERS")}
{_tbl(["direct speech", "reported", "structure"], [
    ["<i>\"Please tell me honestly how you feel.\"</i>", "<i>She <b>asked him to tell</b> her honestly how he felt.</i>", "<b>ask</b> + person + <b>to</b> + base form"],
    ["<i>\"Don't pretend you're happy.\"</i>", "<i>She <b>told him not to pretend</b> he was happy.</i>", "<b>tell</b> + person + <b>not to</b> + base form"],
    ["<i>\"Could you call me every night?\"</i>", "<i>He <b>asked her to call</b> him every night.</i>", "a polite question can be a request"]], "8.1pt")}
<div class="box" style="margin-top:1.5mm"><h4>OTHER VERBS</h4><b>want to know</b> / <b>wonder</b> + if / wh-: <i>I <b>wonder whether</b> it will work.</i> · <b>tell</b> always has a person: <i>He <b>told me</b> to wait</i> (not <i>told to me</i>). <b>say</b> has no person: <i>He <b>said</b> to wait.</i></div>
{_dont([("He asked me what did I want.", "He asked me what <b>I wanted</b>."), ("She asked where was the station.", "She asked where <b>the station was</b>."), ("He asked me that I go.", "He asked me <b>to go</b>."), ("She said me to wait.", "She <b>told me</b> to wait."), ("He told me don't worry.", "He told me <b>not to worry</b>."), ("She asked me if I want coffee.", "She asked me if I <b>wanted</b> coffee.")])}""",
    30, """<p>The biggest problem is word order: Brazilians keep the question form (<i>He asked me where do I live</i>) because Portuguese does not change it. Second problem: <i>say me / told to me</i>. Drill: ask the student three questions and give one instruction; then the student reports them to an imaginary friend (<i>My teacher asked me if…, told me to…</i>).</p>""")


def third_conditional(b):
    """B1 Unit 49: third conditional (imagined past) + regrets; contrast with the second conditional; mixed preview."""
    b.page(f"""{b.sec("+", "Grammar reference: the third conditional", "")}
<div class="box" style="margin-top:0"><h4>IMAGINING A DIFFERENT PAST</h4>The <b>third conditional</b> talks about the <b>past</b>: something that did <b>not</b> happen and its imagined result. We often use it for <b>regrets</b> and to say <b>why</b> things happened.<br>
<span class="small"><b>Reality:</b> <i>She left school at twelve, so she didn't become a teacher.</i> → <b>Imagined:</b> <i>If she <b>had stayed</b> in school, she <b>would have become</b> a teacher.</i></span></div>
{_h("1. FORM")}
{_tbl(["condition (if clause)", "result"], [
    ["<b>If</b> + had + past participle<br><i>If he <b>had quit</b> earlier,</i>", "<b>would have</b> + past participle<br><i>he <b>would have felt</b> better.</i>"],
    ["<i>If I<b>'d known</b> about the party,</i> ('d = had)", "<i>I<b>'d have come</b>.</i> ('d = would)"],
    ["<i>If he <b>hadn't quit</b> smoking,</i>", "<i>he <b>wouldn't have lived</b> so long.</i>"]], "8.6pt")}
<p class="small" style="margin:.8mm 0"><b>Question:</b> <i>What <b>would</b> you <b>have done</b> if you <b>had lost</b> your passport?</i> · <b>Short answers:</b> <i>Yes, I <b>would have</b>. / No, I <b>wouldn't have</b>.</i><br>
<b>Order:</b> <i>If I'd known, I'd have called.</i> = <i>I'd have called if I'd known.</i> (comma only when <b>if</b> comes first)<br>
<b>Other modals:</b> <i>could have / might have</i> + past participle: <i>If we'd left earlier, we <b>could have</b> caught the bus.</i></p>
{_h("2. SECOND OR THIRD?")}
{_tbl(["", "form", "example", "time"], [
    ["<b>second</b>", "if + past, would + verb", "<i>If I had more time, I'd exercise more.</i>", "present / future (imagined)"],
    ["<b>third</b>", "if + had done, would have done", "<i>If I'd had more time, I'd have exercised more.</i>", "past (imagined)"]], "8.4pt")}
{_h("3. FROM REALITY TO IMAGINATION")}
<p class="small" style="margin:.5mm 0">Go back one step in time and, very often, change positive ↔ negative: <i>I <b>didn't study</b>, so I <b>failed</b>.</i> → <i>If I <b>had studied</b>, I <b>wouldn't have failed</b>.</i><br>
<b>Pronunciation:</b> <i>would have</i> = /ˈwʊdəv/ (<i>would've</i>); <i>wouldn't have</i> = /ˈwʊdntəv/. Write <i>would have</i>, never <i>would of</i>.</p>
{_dont([("If I would have known, I would have called.", "If I <b>had known</b>, I would have called."), ("If I had studied, I would pass.", "…I <b>would have passed</b>."), ("If he hadn't quit, he wouldn't live so long.", "…he <b>wouldn't have lived</b> so long."), ("I would of helped you.", "I would <b>have</b> helped you."), ("If I had know, …", "If I had <b>known</b>, …")])}""",
    30, """<p>The key Brazilian error is <i>would</i> in the if clause (<i>If I would have known</i>), and mixing the second and third conditionals in the result. Remind the student that <i>'d</i> means <i>had</i> in the if clause and <i>would</i> in the result. Drill: say a past fact (<i>I missed the bus, so I was late.</i>); the student makes a third conditional (<i>If I hadn't missed the bus, I wouldn't have been late.</i>).</p>""")


def past_modals(b):
    """B1 Unit 51: modals in the past: must have / might have / can't have (deduction); should have / shouldn't have (criticism, regret); could have."""
    b.page(f"""{b.sec("+", "Grammar reference: must have, should have", "")}
<div class="box" style="margin-top:0"><h4>LOOKING BACK AT THE PAST</h4>Modal + <b>have</b> + <b>past participle</b> talks about the <b>past</b>. We use it to <b>guess</b> what happened (we don't know for sure) and to <b>criticize</b> or <b>regret</b> what happened.<br>
<span class="small"><i>Pipoca was very thin. → He <b>must have lived</b> on the street.</i> (a guess) · <i>We didn't check the gate. → We <b>should have checked</b> it.</i> (a regret)</span></div>
{_h("1. GUESSING ABOUT THE PAST (DEDUCTION)")}
{_tbl(["modal + have + past participle", "how sure?", "example"], [
    ["<b>must have</b> done", "almost sure it happened", "<i>The gate was open. Someone <b>must have left</b> it open.</i>"],
    ["<b>might have / may have / could have</b> done", "maybe, perhaps", "<i>He <b>might have gone</b> to the bakery.</i>"],
    ["<b>can't have / couldn't have</b> done", "almost sure it didn't happen", "<i>He <b>can't have been</b> more than two years old.</i>"]], "8.3pt")}
{_h("2. CRITICISM AND REGRET")}
{_tbl(["modal + have + past participle", "meaning", "example"], [
    ["<b>should have</b> done", "it was a good idea, but we didn't do it", "<i>We <b>should have checked</b> the gate.</i>"],
    ["<b>shouldn't have</b> done", "it was a bad idea, but we did it", "<i>You <b>shouldn't have given</b> him chocolate.</i>"],
    ["<b>could have</b> done", "it was possible, but it didn't happen", "<i>He <b>could have been</b> hit by a car!</i>"]], "8.3pt")}
<p class="small" style="margin:.8mm 0"><b>Present or past?</b> <i>He <b>must be</b> hungry.</i> (now) · <i>He <b>must have been</b> hungry.</i> (then) · <b>Continuous:</b> <i>She <b>must have been sleeping</b>.</i><br>
<b>Pronunciation:</b> <i>must've</i> /ˈmʌstəv/, <i>should've</i> /ˈʃʊdəv/, <i>might've</i> /ˈmaɪtəv/, <i>can't have</i> /ˈkæntəv/. Write <i>have</i>, never <i>of</i>.<br>
<b>Opposite of <i>must have</i>:</b> <i>can't have</i>, not <i>mustn't have</i>.</p>
{_dont([("He must lived on the street.", "He must <b>have lived</b> on the street."), ("You should checked the gate.", "You should <b>have checked</b> the gate."), ("She mustn't have seen it. (= impossible)", "She <b>can't have</b> seen it."), ("We should of called.", "We should <b>have</b> called."), ("He must have went out.", "He must have <b>gone</b> out.")])}""",
    30, """<p>Portuguese builds these with an infinitive, so Brazilians drop <i>have</i> or use the past simple after it (<i>must have went</i>). Insist on the past participle. Drill: describe a scene (<i>The kitchen floor is wet and the dog is hiding.</i>); the student guesses with <i>must have / might have / can't have</i>, then criticizes with <i>should have / shouldn't have</i>.</p>""")


def perception_verbs(b):
    """B1 Unit 52: verbs of perception + object + base form (whole action) or -ing (action in progress); hear vs listen to, see vs watch vs look at."""
    b.page(f"""{b.sec("+", "Grammar reference: I saw it cross / I saw it crossing", "")}
<div class="box" style="margin-top:0"><h4>WHAT YOU SAW, HEARD AND FELT</h4>After <b>see, hear, watch, notice, feel</b> and <b>smell</b>, we put an <b>object</b> + a <b>verb</b>. The verb can be the <b>base form</b> or the <b>-ing form</b>, with a small difference in meaning. There is no <b>to</b>.<br>
<span class="small"><i>We watched the capybaras <b>swim</b> across the river.</i> (the whole action) · <i>I saw a jaguar <b>drinking</b> from the river.</i> (in progress)</span></div>
{_h("1. FORM AND MEANING")}
{_tbl(["structure", "meaning", "example"], [
    ["verb + object + <b>base form</b>", "you saw / heard the <b>whole</b> action, from start to end (often short)", "<i>I felt something <b>land</b> on my head. · We saw two macaws <b>fly</b> over the boat.</i>"],
    ["verb + object + <b>-ing</b>", "you saw / heard <b>part</b> of the action, while it was happening", "<i>We heard something <b>screaming</b> outside. · We saw caimans <b>lying</b> in the sun.</i>"]], "8.3pt")}
<p class="small" style="margin:.8mm 0">Often both are possible: <i>I heard the dog <b>bark</b> / <b>barking</b>.</i> Use <b>-ing</b> for long or repeated actions (<i>I heard the monkeys calling all morning.</i>) and the <b>base form</b> for one short, complete action (<i>I heard the door close.</i>).</p>
{_h("2. SEE, WATCH, LOOK AT · HEAR, LISTEN TO")}
{_tbl(["verb", "use", "example"], [
    ["<b>see / hear</b>", "it happens; you don't need to try", "<i>Did you <b>hear</b> that noise? · I <b>saw</b> a snake!</i>"],
    ["<b>watch / look at</b>", "you pay attention (watch = something that moves or changes)", "<i>We <b>watched</b> the sunset. · <b>Look at</b> that bird!</i>"],
    ["<b>listen to</b>", "you pay attention to a sound", "<i>We <b>listened to</b> the birds for an hour.</i>"]], "8.3pt")}
<p class="small" style="margin:.8mm 0"><b>Passive:</b> here <i>to</i> comes back: <i>He <b>was seen to leave</b>.</i> (formal) · More common: <i>Someone <b>saw</b> him <b>leave</b>.</i><br>
<b>Pronouns:</b> use object pronouns: <i>I saw <b>him</b> run</i>, not <i>I saw he run</i>.</p>
{_dont([("I saw the monkeys to jump.", "I saw the monkeys <b>jump</b>."), ("I listened a strange noise.", "I <b>heard</b> a strange noise."), ("I heard she sing.", "I heard <b>her</b> sing / singing."), ("We watched the jaguar drinks.", "We watched the jaguar <b>drink / drinking</b>."), ("Look the bird!", "<b>Look at</b> the bird!")])}""",
    30, """<p>Brazilians often add <i>to</i> after <i>see</i> and <i>hear</i>, use a subject pronoun (<i>I saw he run</i>) or a third-person -s (<i>I saw him runs</i>). They also mix up <i>hear</i> and <i>listen</i>. Drill: describe a scene (a park, a beach, a busy street); the student says three things they saw or heard, one with the base form and two with -ing.</p>""")


def future_perfect(b):
    """B1 Unit 53: future perfect (will have + past participle) with by / by the time / before; contrast with future continuous; questions and negatives."""
    b.page(f"""{b.sec("+", "Grammar reference: the future perfect", "")}
<div class="box" style="margin-top:0"><h4>LOOKING BACK FROM THE FUTURE</h4>The <b>future perfect</b> talks about an action that will be <b>finished before</b> a time in the future. Imagine you are in the future and you look back.<br>
<span class="small"><i>By the time Leo is my age, the city <b>will have grown</b> even more.</i> · <i>By 2050, I<b>'ll have celebrated</b> my ninetieth birthday.</i></span></div>
{_h("1. FORM")}
{_tbl(["", "form", "example"], [
    ["positive", "<b>will have</b> + past participle ('ll have)", "<i>We<b>'ll have found</b> better ways to share water.</i>"],
    ["negative", "<b>won't have</b> + past participle", "<i>They <b>won't have arrived</b> yet.</i>"],
    ["question", "<b>Will</b> + subject + <b>have</b> + past participle?", "<i><b>Will</b> you <b>have finished</b> by six? — Yes, I will. / No, I won't.</i>"]], "8.5pt")}
{_h("2. TIME EXPRESSIONS")}
{_tbl(["expression", "meaning", "example"], [
    ["<b>by</b> + time", "at or before that time (not later)", "<i>I'll have finished the report <b>by</b> Friday.</i>"],
    ["<b>by the time</b> + present simple", "before another future moment", "<i><b>By the time</b> you <b>arrive</b>, we'll have eaten.</i> (not <i>will arrive</i>)"],
    ["<b>by then / by the end of…</b>", "before that moment", "<i><b>By the end of</b> the year, I'll have saved enough.</i>"],
    ["<b>in</b> + period", "after that time from now", "<i><b>In</b> ten years, the city will have changed.</i>"]], "8.3pt")}
{_h("3. FUTURE PERFECT OR FUTURE CONTINUOUS?")}
<p class="small" style="margin:.5mm 0"><b>will have done</b> = finished before that time: <i>At nine, I<b>'ll have had</b> dinner.</i> (dinner is over) · <b>will be doing</b> = in progress at that time: <i>At nine, I<b>'ll be having</b> dinner.</i> (I'm eating)<br>
<b>by</b> vs <b>until</b>: <i>Finish it <b>by</b> Friday</i> (a deadline) · <i>I'll stay <b>until</b> Friday</i> (it continues up to then).</p>
{_dont([("By 2050, the population will grow.", "By 2050, the population <b>will have grown</b>."), ("By the time you will arrive, …", "By the time you <b>arrive</b>, …"), ("I'll have finished until Friday.", "I'll have finished <b>by</b> Friday."), ("I will have finish it.", "I will have <b>finished</b> it."), ("Will you have finish by six?", "Will you have <b>finished</b> by six?")])}""",
    30, """<p>Portuguese has a future perfect too, but it sounds formal in speech, so Brazilians often use the simple future with <i>by 2050</i>. They also confuse <i>by</i> and <i>until</i>, because Portuguese can use one word for both. Drill: say a time (<i>by Friday, by the end of the year, by 2040</i>); the student says one thing they will have done and one thing they won't have done.</p>""")


def comparisons_advanced(b):
    """B1 Unit 54: double comparatives (the more…, the better), comparative and comparative (faster and faster), as … as with twice / half / nearly / not nearly / just, and modifiers."""
    b.page(f"""{b.sec("+", "Grammar reference: the more…, the better", "")}
<div class="box" style="margin-top:0"><h4>COMPARING: ONE STEP FURTHER</h4>At A2 you learned <i>faster than</i> and <i>the fastest</i>. At B1 we use comparatives to show that <b>two things change together</b>, that something <b>keeps changing</b>, and <b>how big</b> a difference is.<br>
<span class="small"><i><b>The more</b> our team wins, <b>the louder</b> the fans sing.</i> · <i>The game got <b>faster and faster</b>.</i> · <i>It's <b>twice as loud as</b> baseball.</i></span></div>
{_h("1. THE + COMPARATIVE, THE + COMPARATIVE")}
{_tbl(["structure", "example"], [
    ["<b>the</b> + comparative (+ subject + verb), <b>the</b> + comparative (+ subject + verb)", "<i><b>The more</b> you train, <b>the fitter</b> you get. · <b>The more nervous</b> I got, <b>the more popcorn</b> I ate.</i>"],
    ["short fixed phrases (no verb)", "<i><b>The sooner, the better.</b> · <b>The more, the merrier.</b> · <b>The bigger, the better.</b></i>"]], "8.4pt")}
{_h("2. COMPARATIVE AND COMPARATIVE (A CHANGE THAT CONTINUES)")}
<p class="small" style="margin:.5mm 0"><i>The game got <b>faster and faster</b>. · Tickets are getting <b>more and more expensive</b>. · I'm running <b>less and less</b>.</i> With long adjectives, repeat only <b>more</b>: <i>more and more exciting</i> (not <i>more exciting and more exciting</i>).</p>
{_h("3. AS … AS: HOW BIG IS THE DIFFERENCE?")}
{_tbl(["structure", "meaning", "example"], [
    ["<b>just as</b> … <b>as</b>", "the same", "<i>The second half was <b>just as</b> exciting <b>as</b> the first.</i>"],
    ["<b>twice / three times / half as</b> … <b>as</b>", "multiplied or divided", "<i>It's <b>twice as loud as</b> baseball. · It's <b>half as expensive as</b> a concert.</i>"],
    ["<b>not quite as</b> … <b>as</b>", "a small difference", "<i>He's <b>not quite as fast as</b> his brother.</i>"],
    ["<b>not nearly / nowhere near as</b> … <b>as</b>", "a big difference", "<i>They <b>weren't nearly as strong</b> in the second half.</i>"],
    ["<b>much / far / a lot / a bit / slightly</b> + comparative", "big or small difference", "<i>Soccer is <b>much more exciting</b> than American football for me.</i>"]], "8.1pt")}
{_dont([("More you train, more fit you get.", "<b>The</b> more you train, <b>the fitter</b> you get."), ("The more you train, the more you get fit.", "…<b>the fitter</b> you get."), ("It's two times louder than…", "It's <b>twice as loud as</b>…"), ("It's very more exciting.", "It's <b>much / far</b> more exciting."), ("more exciting and more exciting", "<b>more and more</b> exciting")])}""",
    30, """<p>Brazilians often leave out <i>the</i> in double comparatives, or split <i>the fitter</i> into <i>the more … fit</i>, translating word for word. They also say <i>very more</i>. Drill: say a cause (<i>sleep more</i>); the student makes a double comparative (<i>The more you sleep, the better you feel.</i>). Then compare two sports with <i>twice as / not nearly as / much more</i>.</p>""")


def participle_clauses(b):
    """B1 Unit 55: participle clauses: reduced relative clauses with -ing (active) and past participle (passive); participle clauses at the start of a sentence (Inspired by…, …)."""
    b.page(f"""{b.sec("+", "Grammar reference: participle clauses", "")}
<div class="box" style="margin-top:0"><h4>SHORTER SENTENCES WITH -ING AND -ED</h4>In writing and in descriptions, we often make a <b>relative clause</b> shorter: we take out <b>who / which / that</b> + <b>be</b> and keep the <b>-ing form</b> or the <b>past participle</b>.<br>
<span class="small"><i>Competitors <s>who are</s> <b>carrying</b> heavy suitcases run through an obstacle course.</i> · <i>A game <s>which is</s> <b>played</b> without words.</i></span></div>
{_h("1. -ING = ACTIVE (THE NOUN DOES THE ACTION)")}
{_tbl(["full relative clause", "participle clause"], [
    ["<i>The referee, <b>who was wearing</b> headphones, …</i>", "<i>The referee, <b>wearing</b> headphones, …</i>"],
    ["<i>Teams <b>that lie</b> in hammocks pass a watermelon.</i>", "<i>Teams <b>lying</b> in hammocks pass a watermelon.</i>"],
    ["<i>People <b>who live</b> in the town love the festival.</i>", "<i>People <b>living</b> in the town love the festival.</i>"]], "8.4pt")}
{_h("2. PAST PARTICIPLE = PASSIVE (SOMETHING IS DONE TO THE NOUN)")}
{_tbl(["full relative clause", "participle clause"], [
    ["<i>an obstacle course <b>that was built</b> to look like an airport</i>", "<i>an obstacle course <b>built</b> to look like an airport</i>"],
    ["<i>hammocks <b>which are tied</b> between trees</i>", "<i>hammocks <b>tied</b> between trees</i>"],
    ["<i>a sport <b>that was invented</b> fifteen years ago</i>", "<i>a sport <b>invented</b> fifteen years ago</i>"]], "8.4pt")}
{_h("3. AT THE START OF A SENTENCE")}
<p class="small" style="margin:.5mm 0">A participle clause can also give the <b>reason</b> or the <b>time</b>. The subject of both parts must be the same person: <i><b>Inspired by</b> her students, Dora invented the games.</i> (= Because she was inspired…) · <i><b>Running</b> down the stairs, Bruno dropped his suitcase.</i> (= While he was running…)<br>
<b>Careful:</b> <i>Running down the stairs, the suitcase fell.</i> ✗ (the suitcase wasn't running!)</p>
{_dont([("A game playing without words.", "A game <b>played</b> without words. (passive)"), ("Players wear helmets must…", "Players <b>wearing</b> helmets must… / Players <b>who wear</b>…"), ("The man was carrying the suitcase won.", "The man <b>carrying</b> the suitcase won."), ("Inspiring by her students, …", "<b>Inspired</b> by her students, …"), ("a sport invent in Brazil", "a sport <b>invented</b> in Brazil")])}""",
    30, """<p>Brazilians often mix up the active and passive participles (<i>a game playing</i> vs <i>a game played</i>), or keep <i>was</i> without <i>who</i>. Ask: <i>Does the noun do the action, or is it done to it?</i> Drill: give a full relative clause (<i>the woman who is holding the umbrella</i>); the student makes it shorter. Then describe a photo with three participle clauses.</p>""")


def get_uses(b):
    """B1 Unit 56: the main uses of get: get + noun (receive, buy, fetch), get + adjective / comparative (become), get + past participle (get dressed, get married), get + place (arrive / move), get + object + adjective / to-infinitive; common get phrases."""
    b.page(f"""{b.sec("+", "Grammar reference: the many uses of get", "")}
<div class="box" style="margin-top:0"><h4>ONE VERB, MANY MEANINGS</h4><b>Get</b> is one of the most common verbs in spoken English. Its meaning depends on <b>what comes after it</b>. Look at the structure, and the meaning becomes clear.<br>
<span class="small"><i>I <b>get up</b> at six. · Your brain <b>gets</b> too <b>excited</b>. · <b>Get</b> a real alarm clock. · <b>Get</b> your clothes <b>ready</b>.</i></span></div>
{_h("1. STRUCTURE → MEANING")}
{_tbl(["get + …", "meaning", "example"], [
    ["<b>a noun</b>", "receive, buy, bring", "<i>I <b>got</b> a message. · <b>Get</b> a real alarm clock. · Can you <b>get</b> me some water?</i>"],
    ["<b>an adjective / a comparative</b>", "become (a change)", "<i>It's <b>getting dark</b>. · Your brain <b>gets excited</b>. · I'm <b>getting better</b>.</i>"],
    ["<b>a past participle</b>", "an action you do to yourself, or a change of state", "<i><b>get dressed</b>, <b>get married</b>, <b>get lost</b>, <b>get tired</b>, <b>get hurt</b></i>"],
    ["<b>to / home / here / there</b>", "arrive", "<i>What time did you <b>get home</b>? · I <b>got to</b> school at seven.</i>"],
    ["<b>an object + adjective</b>", "make something be in a state", "<i><b>Get</b> your clothes <b>ready</b>. · I can't <b>get</b> my hands <b>warm</b>.</i>"],
    ["<b>an object + to + verb</b>", "persuade someone to do something", "<i>Ana <b>got</b> Danny <b>to</b> buy an alarm clock.</i>"]], "8.1pt")}
{_h("2. COMMON PHRASES WITH GET")}
<p class="small" style="margin:.5mm 0"><b>get up</b> (rise after sleeping) · <b>get out of bed</b> · <b>get going</b> (start, leave) · <b>get off to a good start</b> · <b>get to sleep</b> (fall asleep) · <b>get a good night's sleep</b> · <b>get back to</b> (continue) · <b>get ready</b> · <b>get along with</b> (have a good relationship).<br>
<b>Formal or informal?</b> In formal writing, use <i>become, receive, arrive, obtain</i> instead: <i>It <b>became</b> dark. · We <b>received</b> your email.</i></p>
{_dont([("I got up at 6, but I woke up at 7. (= opened my eyes later)", "I <b>woke up</b> at 6, but I <b>got up</b> at 7."), ("I'm getting more tired and tired.", "I'm <b>getting more and more tired</b>."), ("He got that I buy a clock.", "He <b>got me to buy</b> a clock."), ("I got in home at nine.", "I <b>got home</b> at nine. (no <i>to</i> or <i>in</i>)"), ("We got marry in 2020.", "We <b>got married</b> in 2020.")])}""",
    30, """<p>Brazilians often avoid <i>get</i> and use more formal verbs (<i>become, arrive</i>), which can sound stiff in conversation. They also mix up <i>wake up</i> (open your eyes) and <i>get up</i> (leave the bed), and add <i>to</i> before <i>home</i>. Drill: say a meaning (<i>become cold, arrive at work, receive a message</i>); the student answers with a <i>get</i> sentence about their day.</p>""")


def there_be(b):
    """B1 Unit 57: there + be in all tenses and with modals (there's been, there was, there'll be, there might be, there must have been), there seems to be, there + be + someone/something + -ing/past participle."""
    b.page(f"""{b.sec("+", "Grammar reference: there's been, there might be", "")}
<div class="box" style="margin-top:0"><h4>THERE + BE: NOT ONLY "THERE IS"</h4>In A1 you learned <i>there is / there are</i>. In emergencies, news and stories we use <b>there + be</b> in <b>every tense</b> and with <b>modals</b>. The verb agrees with the noun after it.<br>
<span class="small"><i><b>There's been</b> an accident on the highway. · <b>There might be</b> someone trapped. · <b>There'll be</b> someone there in twenty minutes.</i></span></div>
{_h("1. TENSES")}
{_tbl(["tense", "form", "example"], [
    ["present perfect (fresh news)", "<b>there has been / there have been</b>", "<i><b>There's been</b> an accident. · <b>There have been</b> three break-ins this month.</i>"],
    ["past simple", "<b>there was / there were</b>", "<i><b>There was</b> a lot of smoke. · <b>There weren't</b> any people inside.</i>"],
    ["future", "<b>there will be / there's going to be</b>", "<i><b>There'll be</b> an officer there soon. · <b>There's going to be</b> a storm.</i>"],
    ["past perfect", "<b>there had been</b>", "<i>When we arrived, <b>there had been</b> a fire.</i>"]], "8.3pt")}
{_h("2. MODALS AND SEEM")}
{_tbl(["structure", "meaning", "example"], [
    ["<b>there might / may / could be</b>", "possible now", "<i><b>There might be</b> a dog inside.</i>"],
    ["<b>there must be / there can't be</b>", "almost sure (yes / no)", "<i><b>There must be</b> a problem. · <b>There can't be</b> anyone inside.</i>"],
    ["<b>there must have been / there might have been</b>", "a guess about the past", "<i><b>There must have been</b> a problem with the engine.</i>"],
    ["<b>there seems to be / there appears to be</b>", "it looks like (not sure)", "<i><b>There seems to be</b> a fire in the park.</i>"],
    ["<b>there + be + someone + -ing / past participle</b>", "describe a situation", "<i><b>There's</b> smoke <b>coming</b> from the garage. · <b>There's</b> someone <b>trapped</b>.</i>"]], "8.1pt")}
<p class="small" style="margin:.8mm 0"><b>Questions:</b> <i><b>Has there been</b> an accident? · <b>Will there be</b> an ambulance? · <b>Is there</b> anyone hurt?</i> · <b>Short answers:</b> <i>Yes, there has. / No, there won't.</i></p>
{_dont([("Has an accident on the highway.", "<b>There's been</b> an accident on the highway."), ("Had a lot of smoke.", "<b>There was</b> a lot of smoke."), ("There will have someone there.", "There <b>will be</b> someone there."), ("There might to be a dog inside.", "There might <b>be</b> a dog inside."), ("There was many people.", "There <b>were</b> many people.")])}""",
    30, """<p>Portuguese uses a verb with no subject here, so Brazilians say <i>Has an accident</i> or <i>Had a lot of smoke</i>, and <i>There will have</i>. Insist on <i>there</i> + the right form of <i>be</i>. Drill: say a short headline (<i>accident, highway, now</i>); the student reports it with <i>There's been…</i>; then add a guess with <i>There might be… / There must have been…</i>.</p>""")


def reporting_verbs(b):
    """B1 Unit 58: reporting verbs and their patterns: verb + to (offer, promise, refuse, agree), verb + object + to (warn, advise, remind, encourage), verb + -ing (admit, deny, suggest, recommend), verb + preposition + -ing (apologize for, insist on, accuse sb of, blame sb for), verb + that."""
    b.page(f"""{b.sec("+", "Grammar reference: reporting verbs", "")}
<div class="box" style="margin-top:0"><h4>MORE THAN SAY AND TELL</h4>In news and stories, <b>reporting verbs</b> tell us not only <b>what</b> someone said, but <b>how</b> or <b>why</b>: they denied it, admitted it, promised it, warned us. Each verb has its own <b>pattern</b>.<br>
<span class="small"><i>"I didn't close the bakery." → He <b>denied closing</b> the bakery. · "Check the source." → She <b>advised us to check</b> the source.</i></span></div>
{_h("1. THE PATTERNS")}
{_tbl(["pattern", "verbs", "example"], [
    ["verb + <b>to</b> + verb", "agree · offer · promise · refuse · threaten · claim", "<i>Bruno <b>offered to go</b> with her. · Rafa <b>promised to check</b> things.</i>"],
    ["verb + <b>person + to</b> + verb", "advise · ask · encourage · remind · tell · warn", "<i>She <b>advised us to check</b> the source. · He <b>warned me not to share</b> it.</i>"],
    ["verb + <b>-ing</b>", "admit · deny · recommend · suggest", "<i>He <b>denied closing</b> the bakery. · Rafa <b>admitted sharing</b> the message.</i>"],
    ["verb + <b>preposition + -ing</b>", "apologize for · insist on · accuse someone of · blame someone for", "<i>Rafa <b>apologized for causing</b> confusion. · He <b>accused him of lying</b>.</i>"],
    ["verb + <b>(that)</b> + clause", "admit · claim · deny · explain · insist · promise · suggest · warn", "<i>He <b>explained that</b> the photo was old. · She <b>suggested that we ask</b> a question.</i>"]], "8.0pt")}
{_h("2. NEGATIVES AND THE PAST")}
<p class="small" style="margin:.5mm 0"><b>not</b> goes before <b>to</b> or <b>-ing</b>: <i>She warned us <b>not to believe</b> it. · He admitted <b>not reading</b> it.</i><br>
For an earlier action, you can use <b>having + past participle</b>: <i>Rafa admitted <b>having shared</b> the message.</i> (= sharing, same meaning)<br>
<b>Explain</b> and <b>suggest</b> never take a person directly: <i>explain <b>to</b> me · suggest <b>to</b> him / suggest that he…</i></p>
{_dont([("She suggested me to check the source.", "She suggested <b>checking</b> / suggested <b>that I check</b> the source."), ("He denied to close the bakery.", "He denied <b>closing</b> the bakery."), ("A man accused him to lie.", "A man accused him <b>of lying</b>."), ("Rafa apologized to cause confusion.", "Rafa apologized <b>for causing</b> confusion."), ("He explained me the problem.", "He explained the problem <b>to me</b>.")])}""",
    30, """<p>Brazilians transfer the pattern of the Portuguese verb, so they say <i>suggested me to</i>, <i>explained me</i> and <i>denied to</i>. Learn each verb as a chunk with its pattern (<i>deny + -ing, warn someone not to, accuse someone of + -ing</i>). Drill: say a direct sentence (<i>"I'll help you."</i>); the student reports it with the right verb (<i>She offered to help me.</i>).</p>""")


def past_perfect_continuous(b):
    """B1 Unit 59: past perfect continuous (had been + -ing): duration up to a past moment, the cause of a past situation, expectations (I'd been expecting / hoping); vs past perfect simple; state verbs."""
    b.page(f"""{b.sec("+", "Grammar reference: the past perfect continuous", "")}
<div class="box" style="margin-top:0"><h4>AN ACTIVITY IN PROGRESS BEFORE A MOMENT IN THE PAST</h4>The <b>past perfect continuous</b> is the past version of the present perfect continuous: it shows an activity that <b>continued up to</b> (or until just before) a moment in the past. It is common in stories, films and news.<br>
<span class="small"><i>At the start of the film, the two sides <b>had been fighting</b> for six years. · Lena <b>had been working</b> there for twenty years when the war came.</i></span></div>
{_h("1. FORM: HAD BEEN + -ING")}
{_tbl(["", "example", "short forms"], [
    ["<b>affirmative</b>", "<i>They <b>had been fighting</b> for six years.</i>", "<i>I'd been, she'd been, they'd been</i>"],
    ["<b>negative</b>", "<i>We <b>hadn't been waiting</b> long.</i>", "<i>hadn't been</i>"],
    ["<b>question</b>", "<i>How long <b>had</b> they <b>been fighting</b>? — Six years.</i>", "same form for all persons"]], "8.3pt")}
{_h("2. USE")}
{_tbl(["use", "example"], [
    ["how long, up to a past moment (<b>for / since</b>)", "<i>When the truce was signed, they <b>had been negotiating</b> for three weeks.</i>"],
    ["the <b>visible result</b> or cause of a past situation", "<i>His clothes were dirty. He <b>had been hiding</b> in the mountains.</i>"],
    ["plans and expectations that didn't happen", "<i>I<b>'d been expecting</b> a big battle. · I<b>'d been hoping</b> for more action.</i>"]], "8.3pt")}
{_h("3. CONTINUOUS OR SIMPLE?")}
{_tbl(["past perfect continuous", "past perfect simple"], [
    ["the <b>activity</b> and its duration (<b>how long?</b>)", "the <b>result</b> or a number (<b>how many? finished?</b>)"],
    ["<i>She'd been treating soldiers <b>all day</b>.</i>", "<i>She'd treated <b>forty</b> soldiers by the evening.</i>"],
    ["<i>The rebels had been attacking the bridge for weeks.</i>", "<i>The rebels had captured the bridge.</i> (finished)"]], "8.3pt")}
<p class="small" style="margin:.6mm 0"><b>State verbs</b> (<i>know, be, have</i> = own, <i>believe, want</i>) don't use the continuous: <i>They <b>had known</b> each other for years.</i> (not <i>had been knowing</i>)</p>
{_dont([("They were fighting for six years when the film starts.", "They <b>had been fighting</b> for six years when the film started."), ("She had been work there for years.", "She had been <b>working</b> there for years."), ("I had been knowing him since school.", "I <b>had known</b> him since school."), ("How long they had been waiting?", "How long <b>had they been</b> waiting?")])}""",
    30, """<p>Portuguese often uses a simple past or a past continuous here, so Brazilians say <i>They were fighting for six years when…</i>. Show a timeline: the activity runs up to a past moment. Drill: give a past situation (<i>Danny was exhausted.</i>); the student explains it with <i>He'd been…</i> (<i>He'd been working all night.</i>). Encourage the weak form <i>/əd bɪn/</i>.</p>""")


def habits_will_would(b):
    """B1 Unit 61: talking about habits: present simple + adverbs, tend to, will / won't for typical behavior; be always / constantly + -ing and keep + -ing for annoying or repeated habits; used to vs would for past habits (would: actions only, not states)."""
    b.page(f"""{b.sec("+", "Grammar reference: habits with will, would, always and keep", "")}
<div class="box" style="margin-top:0"><h4>MORE WAYS TO TALK ABOUT HABITS</h4>The present simple and <i>used to</i> are not the only ways. Native speakers often use <b>will</b> and <b>would</b> for typical behavior, and <b>always + -ing</b> or <b>keep + -ing</b> when a habit is very frequent or annoying.<br>
<span class="small"><i>She<b>'ll always ask</b> the same question. · Back home, I<b>'d buy</b> things I didn't need. · I <b>keep checking</b> my phone.</i></span></div>
{_h("1. PRESENT HABITS")}
{_tbl(["form", "use", "example"], [
    ["present simple + <b>always / usually / never</b>", "a normal habit", "<i>I <b>usually get up</b> at six.</i>"],
    ["<b>tend to</b> + verb", "a general habit or pattern", "<i>I <b>tend to eat</b> too fast.</i>"],
    ["<b>will / won't</b> + verb", "typical, predictable behavior", "<i>Mrs. Lima <b>will put</b> rice and beans on the table every day. She <b>won't accept</b> no.</i>"],
    ["<b>be always / constantly</b> + -ing", "a very frequent habit, often annoying", "<i>Bruno <b>is always telling</b> me to go out. You<b>'re constantly checking</b> your phone!</i>"],
    ["<b>keep (on)</b> + -ing", "something that happens again and again", "<i>I <b>keep forgetting</b> my keys.</i>"]], "8.1pt")}
{_h("2. PAST HABITS: USED TO OR WOULD?")}
{_tbl(["used to", "would ('d)"], [
    ["habits <b>and</b> states", "habits (repeated actions) <b>only</b>"],
    ["<i>I <b>used to buy</b> things on sale. · I <b>used to have</b> a dog.</i>", "<i>I<b>'d buy</b> things on sale. · <s>I would have a dog.</s></i> ✗ (state)"],
    ["can start a story", "common after the context is clear: <i>When I was a kid, we<b>'d spend</b> every Sunday at the beach.</i>"]], "8.3pt")}
{_dont([("I would live in Chicago.", "I <b>used to live</b> in Chicago. (a state)"), ("He always is complaining.", "He <b>is always</b> complaining."), ("I use to wake up at six. (now)", "I <b>usually</b> wake up at six."), ("She keeps to call me.", "She <b>keeps calling</b> me."), ("I'm used to drink coffee at night. (a habit)", "I <b>usually drink</b> / I <b>tend to drink</b> coffee at night.")])}""",
    30, """<p>Brazilians often say <i>I use to</i> for present habits and confuse it with <i>I'm used to</i> (accustomed to). Insist: present habits = <i>usually / tend to</i>; past habits = <i>used to / would</i>. Drill: the student describes a family member with <i>He'll always… / She's always… -ing / He keeps… -ing</i>, then a childhood Sunday with <i>We'd…</i>.</p>""")


def dreams_ambitions(b):
    """B1 Unit 62: talking about dreams and ambitions: hope to / hope (that) + present, I hope I get to + verb, would love to, have always dreamed of + -ing, one of my dreams is to, can't wait to, be dying to, be determined to, look forward to + -ing; hope vs wish (review)."""
    b.page(f"""{b.sec("+", "Grammar reference: dreams and ambitions", "")}
<div class="box" style="margin-top:0"><h4>TALKING ABOUT WHAT YOU WANT TO DO</h4>For dreams and plans, English has many phrases stronger and more natural than <i>I want</i>. Each one has its own <b>pattern</b>: <b>to</b> + verb, <b>-ing</b>, or a full sentence.<br>
<span class="small"><i>I<b>'ve always dreamed of running</b> a marathon. · I <b>hope I get to play</b> at a festival. · I<b>'m dying to sleep</b> in a hammock.</i></span></div>
{_h("1. THE PHRASES AND THEIR PATTERNS")}
{_tbl(["phrase", "pattern", "example"], [
    ["<b>would love to / would like to</b>", "+ verb", "<i>I<b>'d love to go</b> up in a hot air balloon.</i>"],
    ["<b>hope to</b> · <b>be determined to</b> · <b>plan to</b>", "+ verb", "<i>I'm <b>determined to go</b> before I leave Brazil.</i>"],
    ["<b>can't wait to</b> · <b>be dying to</b> (informal)", "+ verb (strong, excited)", "<i>I <b>can't wait to hear</b> it! · I'm <b>dying to see</b> it.</i>"],
    ["<b>one of my dreams is to</b> · <b>my goal is to</b>", "+ verb", "<i><b>One of my dreams is to record</b> an album.</i>"],
    ["<b>dream of</b> · <b>think of</b> · <b>look forward to</b>", "preposition + <b>-ing</b>", "<i>I've always <b>dreamed of running</b> a marathon. · I <b>look forward to seeing</b> you.</i>"],
    ["<b>I hope I get to</b>", "+ verb (= have the chance to)", "<i>I <b>hope I get to swim</b> with dolphins.</i>"],
    ["<b>I hope (that)</b>", "+ a sentence (present or will)", "<i>I <b>hope</b> the band <b>plays</b> / <b>will play</b> at a festival.</i>"]], "8.0pt")}
{_h("2. HOPE OR WISH?")}
<p class="small" style="margin:.5mm 0"><b>hope</b> = something <b>possible</b>: <i>I hope I get to go to the Amazon.</i> (I'm saving for it.) · <b>wish + could / past</b> = something <b>unlikely or impossible now</b>: <i>I wish I could cook like Mrs. Lima.</i> (I don't have the talent.) · Good wishes for someone: <i>I <b>hope</b> you have a great trip!</i></p>
{_dont([("I dream to travel around the world.", "I dream <b>of traveling</b> around the world."), ("I hope to can go.", "I hope <b>to be able to</b> go. / I hope <b>I can</b> go."), ("I wish you have a great trip!", "I <b>hope</b> you have a great trip!"), ("I can't wait for see it.", "I can't wait <b>to see</b> it."), ("I'm looking forward to go.", "I'm looking forward to <b>going</b>.")])}""",
    30, """<p>Brazilians often say <i>I dream to</i> and <i>I hope to can</i>, translating word for word, and use <i>wish</i> for good wishes. Drill: say a dream (<i>see the Northern Lights</i>) and a phrase (<i>dying to</i>); the student makes a true or invented sentence. Then ask: <i>Is it possible?</i> → <i>hope</i> or <i>wish</i>.</p>""")


def generic_articles(b):
    """B1 Unit 63: articles for talking in general: zero article with plural and uncountable nouns in general; the + noun for specific things; the + singular countable noun for a type (inventions, animals, instruments); the + adjective for groups of people (the rich, the young, the elderly, the British); the for unique things; pronunciation of the."""
    b.page(f"""{b.sec("+", "Grammar reference: talking in general (the or no article?)", "")}
<div class="box" style="margin-top:0"><h4>GENERAL OR SPECIFIC?</h4>In Portuguese, general ideas usually take an article. In English, they usually <b>don't</b>, except in a few special cases with <b>the</b>.<br>
<span class="small"><i><b>People</b> will always make predictions. · <b>The telephone</b> belongs on the wall. · Only <b>the rich</b> will travel by plane.</i></span></div>
{_h("1. NO ARTICLE OR THE?")}
{_tbl(["use", "rule", "example"], [
    ["things or people <b>in general</b>", "plural or uncountable noun, <b>no article</b>", "<i><b>Robots</b> will do the cooking. · <b>Music</b> helps me relax. · <b>Life</b> is short.</i>"],
    ["<b>specific</b> things or people", "<b>the</b> (we know which ones)", "<i><b>The robots</b> in that factory are new. · <b>The music</b> at Rafa's gig was great.</i>"],
    ["a <b>type</b> of machine, invention, animal or instrument", "<b>the</b> + singular noun (general meaning)", "<i><b>The television</b> didn't replace <b>the radio</b>. · <b>The cheetah</b> is very fast. · Rafa plays <b>the saxophone</b>.</i>"],
    ["a <b>group</b> of people", "<b>the</b> + adjective (plural meaning)", "<i><b>the rich</b>, <b>the poor</b>, <b>the young</b>, <b>the elderly</b>, <b>the unemployed</b></i>"],
    ["<b>nationalities</b>", "<b>the</b> + -sh / -ch / -ese / -ss adjectives; other nationalities: plural noun", "<i><b>the British</b>, <b>the French</b>, <b>the Japanese</b>, <b>the Swiss</b> · <b>Brazilians</b>, <b>Americans</b></i>"],
    ["something <b>unique</b>", "<b>the</b>", "<i><b>the</b> sun, <b>the</b> internet, <b>the</b> future, <b>the</b> world</i>"]], "7.9pt")}
<p class="small" style="margin:.6mm 0"><b>Pronunciation:</b> <i>the</i> = /ðə/ before a consonant sound (<i>the radio</i>) and /ði/ before a vowel sound (<i>the elderly, the internet, the airplane</i>).</p>
{_dont([("The life is short.", "<b>Life</b> is short."), ("The technology changes very fast.", "<b>Technology</b> changes very fast."), ("I love the music. (in general)", "I love <b>music</b>."), ("The elderlies use tablets.", "<b>The elderly</b> use tablets. (no -s)"), ("The Brazilians love soccer. (in general)", "<b>Brazilians</b> love soccer.")])}""",
    30, """<p>Portuguese puts an article before general nouns, so Brazilians say <i>The life is short</i> or <i>The people are strange</i>. Ask: <i>In general, or which ones?</i> Drill: say a noun (<i>coffee, the coffee in this café, the piano, the young</i>); the student makes a true sentence. With instruments, American English often drops <i>the</i> in a band context (<i>He plays saxophone</i>); <i>the</i> is always safe.</p>""")


def make_do(b):
    """B1 Unit 64: make or do: do for work, jobs and housework (do the dishes, do the laundry, do a load); make for creating or producing something (make coffee, make a noise, make the bed, make a mistake, make a decision); common fixed phrases; do = general activity (do something, do everything)."""
    b.page(f"""{b.sec("+", "Grammar reference: make or do?", "")}
<div class="box" style="margin-top:0"><h4>ONE VERB IN PORTUGUESE, TWO IN ENGLISH</h4>Portuguese uses one verb for both. In English, <b>do</b> is usually about <b>work, tasks and activities</b>; <b>make</b> is usually about <b>creating or producing</b> something new. Many phrases are fixed: learn them as chunks.<br>
<span class="small"><i>It <b>does</b> a full load in forty minutes. · <b>Doing the laundry</b> takes forever. · My vacuum cleaner <b>makes</b> a terrible noise. · You're <b>making</b> the coffee tonight.</i></span></div>
{_h("1. THE GENERAL IDEA")}
{_tbl(["", "do", "make"], [
    ["idea", "an action, a job, a task (often repeated)", "a result: something exists that didn't exist before"],
    ["housework", "<i><b>do</b> the dishes · the laundry · the ironing · the cleaning · the shopping · housework</i>", "<i><b>make</b> the bed · dinner · coffee · a cake · a mess</i>"],
    ["work and study", "<i><b>do</b> your homework · an exercise · a course · a good job · business</i>", "<i><b>make</b> money · a plan · a list · progress · an appointment</i>"],
    ["general", "<i><b>do</b> something / nothing / everything · <b>What do you do?</b></i>", "<i><b>make</b> a phone call · a noise · a mistake · a decision · a complaint · friends</i>"]], "8.1pt")}
{_h("2. USEFUL PHRASES")}
<p class="small" style="margin:.5mm 0"><b>do</b> someone a favor · do your best · do exercise · do damage · do without (= live without) · <b>make</b> sure · make sense · make a difference · make an effort · make up your mind · make room<br>
<b>Careful:</b> <i>make</i> + person + verb/adjective = cause: <i>The noise <b>makes</b> Pipoca <b>run</b> away. · Coffee <b>makes</b> me nervous.</i></p>
{_dont([("I need to make my homework.", "I need to <b>do</b> my homework."), ("I did a mistake.", "I <b>made</b> a mistake."), ("Can you make me a favor?", "Can you <b>do</b> me a favor?"), ("Who makes the dishes at your house?", "Who <b>does</b> the dishes?"), ("Don't do noise, please.", "Don't <b>make</b> (any) noise, please.")])}""",
    30, """<p>Portuguese uses one verb for both, so this is a classic Brazilian mistake. Give the general idea (task vs result), but insist on chunks: the student should learn <i>do the dishes</i> and <i>make a mistake</i> as whole phrases. Drill: say a noun (<i>the bed, a favor, a decision, the ironing</i>); the student answers with <i>make</i> or <i>do</i> in a true sentence.</p>""")


def time_effort_patterns(b):
    """B1 Unit 65: patterns for time and effort: spend / waste + time + -ing; have trouble / difficulty / problems + -ing; it takes (someone) + time + to; be busy + -ing; there's no point + -ing; can't help + -ing."""
    b.page(f"""{b.sec("+", "Grammar reference: spend time -ing, have trouble -ing", "")}
<div class="box" style="margin-top:0"><h4>TALKING ABOUT TIME AND EFFORT</h4>English has fixed patterns to say how we use our time and how hard something is. Most of them are followed by <b>-ing</b>; <b>it takes</b> is followed by <b>to</b> + verb.<br>
<span class="small"><i>We <b>spent hours waiting</b> for the mail. · She <b>has trouble understanding</b> it. · <b>It took weeks</b> for an answer <b>to arrive</b>.</i></span></div>
{_h("1. THE PATTERNS")}
{_tbl(["pattern", "meaning", "example"], [
    ["<b>spend</b> + time + -ing", "use time doing something", "<i>Leo <b>spent twenty minutes teaching</b> Lourdes.</i>"],
    ["<b>waste</b> + time + -ing", "use time badly", "<i>He <b>wastes too much time playing</b> games.</i>"],
    ["<b>have trouble / difficulty / problems</b> + -ing", "find something difficult", "<i>Rosa <b>has trouble understanding</b> young people.</i>"],
    ["<b>be busy</b> + -ing", "be occupied with an activity", "<i>I'm <b>too busy reading</b> messages to answer them.</i>"],
    ["<b>there's no point</b> + -ing", "it's useless", "<i><b>There's no point arguing</b> about it.</i>"],
    ["<b>can't help</b> + -ing", "can't stop yourself", "<i>I <b>couldn't help taking</b> a photo.</i>"],
    ["<b>it takes</b> (+ person) + time + <b>to</b> + verb", "how long something needs", "<i><b>It took</b> Lourdes <b>twenty minutes to learn</b> video calls. · <b>It takes</b> weeks <b>to</b> arrive.</i>"]], "8.0pt")}
{_h("2. QUESTIONS AND NEGATIVES")}
<p class="small" style="margin:.5mm 0"><i><b>How long does it take</b> to get there? · <b>How much time do you spend</b> on your phone? · <b>Do you have trouble</b> sleeping? · I <b>don't spend</b> much time cooking.</i><br>
Remember: <b>spend money on</b> something, but <b>spend time -ing</b>: <i>I spend a lot <b>on</b> books. · I spend a lot of time <b>reading</b>.</i></p>
{_dont([("I spend two hours to study every day.", "I spend two hours <b>studying</b> every day."), ("I have difficulty to understand him.", "I have difficulty <b>understanding</b> him."), ("It takes me two hours for arrive.", "It takes me two hours <b>to arrive</b>."), ("Lose time playing games", "<b>Waste</b> time playing games."), ("I can't help to laugh.", "I can't help <b>laughing</b>.")])}""",
    30, """<p>Brazilians translate word for word and use <i>to</i> after <i>spend</i> or <i>have difficulty</i>, and say <i>lose time</i> for <i>waste time</i>. Drill: ask personal questions (<i>How much time do you spend…? What do you have trouble…? How long does it take you to…?</i>); the student answers with the full pattern.</p>""")


def so_not_substitution(b):
    """B1 Unit 66: so and not to avoid repeating a clause: I think so / I don't think so, I hope so / I hope not, I'm afraid so / I'm afraid not, I guess / suppose / expect so; if so / if not."""
    b.page(f"""{b.sec("+", "Grammar reference: I think so, I hope not", "")}
<div class="box" style="margin-top:0"><h4>SHORT ANSWERS WITHOUT REPEATING</h4>In conversation, we don't repeat the whole idea. We replace it with <b>so</b> (positive) or <b>not</b> (negative). Portuguese uses <i>yes</i> or <i>no</i> here, but English <b>never</b> says <i>I think yes</i> or <i>I hope no</i>.<br>
<span class="small"><i>"Are you free tonight?" "I <b>think so</b>." (= I think I'm free) · "Is it going to be busy?" "I'm <b>afraid so</b>." · "Can you hear me now?" "I'm <b>afraid not</b>."</i></span></div>
{_h("1. POSITIVE AND NEGATIVE")}
{_tbl(["verb", "positive", "negative", "meaning"], [
    ["<b>think</b>", "<i>I think so.</i>", "<i>I <b>don't</b> think so.</i> (not <i>I think not</i>, very formal)", "my opinion"],
    ["<b>hope</b>", "<i>I hope so.</i>", "<i>I hope <b>not</b>.</i>", "I want it to be true / not true"],
    ["<b>be afraid</b>", "<i>I'm afraid so.</i>", "<i>I'm afraid <b>not</b>.</i>", "bad news, politely"],
    ["<b>guess · suppose · expect</b>", "<i>I guess so. · I suppose so. · I expect so.</i>", "<i>I don't suppose so. · I guess not. · I don't expect so.</i>", "probably (<i>guess</i> is very common in American English)"]], "8.0pt")}
{_h("2. IF SO / IF NOT")}
<p class="small" style="margin:.5mm 0"><i>Is the bar open on Mondays? <b>If so</b>, let's go. <b>If not</b>, let's watch the game at the hostel.</i> (= if it is / if it isn't)<br>
<b>Intonation:</b> <i>I think so</i> with a falling voice = fairly sure; with a rising, slow voice = not very sure. <i>I'm afraid not</i> sounds kind and polite.</p>
{_dont([("\"Are you coming?\" \"I think yes.\"", "\"I think <b>so</b>.\""), ("\"Will it rain?\" \"I hope no.\"", "\"I hope <b>not</b>.\""), ("\"Is it free?\" \"I'm afraid no.\"", "\"I'm afraid <b>not</b>.\""), ("\"Is he home?\" \"I think not so.\"", "\"I <b>don't think so</b>.\""), ("\"Did you call?\" \"I hope.\"", "\"I hope <b>so</b>.\" (hope needs so / not)")])}""",
    30, """<p>Brazilians translate directly and say <i>I think yes, I hope no, I'm afraid no</i>, or answer only <i>I hope</i>. Drill: ask quick yes / no questions about the future (<i>Will you travel this year? Is it going to rain tomorrow? Will your team win?</i>); the student answers only with these short forms, then adds a reason.</p>""")


def almost_hardly(b):
    """B1 Unit 67: almost / nearly (= not completely) and hardly / barely (= almost not): position, hardly any / anyone / ever, almost no / never / everyone; no double negatives; hard vs hardly."""
    b.page(f"""{b.sec("+", "Grammar reference: almost, nearly, hardly, barely", "")}
<div class="box" style="margin-top:0"><h4>ALMOST YES, ALMOST NO</h4><b>Almost</b> and <b>nearly</b> mean <i>not completely</i>: the thing is very close to happening. <b>Hardly</b> and <b>barely</b> mean <i>almost not</i>: they already have a negative meaning.<br>
<span class="small"><i>My battery is <b>almost</b> dead. (= it still has a little power) · I can <b>hardly</b> hear you. (= I almost can't hear you) · I've <b>barely</b> had time to look at my phone.</i></span></div>
{_h("1. ALMOST / NEARLY")}
{_tbl(["use", "example", "note"], [
    ["+ adjective / number", "<i>It's <b>nearly</b> midnight. · The bus was <b>almost</b> empty. · <b>Nearly</b> two hours!</i>", "same meaning"],
    ["+ verb (before the main verb)", "<i>I <b>almost</b> missed the train. · We've <b>nearly</b> finished.</i>", "it didn't happen / not finished yet"],
    ["+ all / every / everyone", "<i><b>Almost all</b> my friends text. · <b>Nearly everyone</b> came.</i>", "never <i>almost people</i>"],
    ["+ no / nobody / never / nothing", "<i><b>Almost nobody</b> calls me. · I <b>almost never</b> answer unknown numbers.</i>", "only <b>almost</b>, not <i>nearly</i>"]], "8.0pt")}
{_h("2. HARDLY / BARELY")}
{_tbl(["use", "example", "meaning"], [
    ["after <b>can / be / have</b>, before the main verb", "<i>I can <b>hardly</b> hear you. · She's <b>barely</b> awake. · I <b>barely</b> slept.</i>", "almost not"],
    ["<b>hardly any</b> + noun", "<i>I've got <b>hardly any</b> credit left.</i>", "= almost no"],
    ["<b>hardly anyone / anything</b>", "<i><b>Hardly anyone</b> uses a landline now.</i>", "= almost nobody / nothing"],
    ["<b>hardly ever</b>", "<i>I <b>hardly ever</b> check my voicemail.</i>", "= almost never"]], "8.0pt")}
{_dont([("I can't hardly hear you.", "I can <b>hardly</b> hear you. (hardly is already negative)"), ("Almost people have a smartphone.", "<b>Almost everyone</b> / <b>Most people</b> have a smartphone."), ("I worked hardly all day.", "I worked <b>hard</b> all day. (hardly = almost not)"), ("I hardly have no credit.", "I have <b>hardly any</b> credit."), ("I almost always don't answer.", "I <b>almost never</b> answer.")])}""",
    30, """<p>Brazilians translate <i>quase</i> word for word and say <i>almost people</i> or <i>almost don't</i>; they also add a second negative (<i>I can't hardly</i>) and confuse <i>hard</i> (= a lot of effort) with <i>hardly</i> (= almost not). Drill: ask <i>How often do you…?</i> questions (<i>check your voicemail, call your bank, use a landline</i>); the student answers with <i>almost never / hardly ever / almost always</i>, then with <i>hardly any / almost all</i>.</p>""")


def on_at_over(b):
    """B1 Unit 68: prepositions on / at / over: media and surfaces (on the phone, on the website, on hold), exact points (at the bottom of the page, at an address), whole periods and areas (over the last week, all over the country), on the phone vs over the phone."""
    b.page(f"""{b.sec("+", "Grammar reference: on, at, over", "")}
<div class="box" style="margin-top:0"><h4>ONE PORTUGUESE WORD, THREE ENGLISH ONES</h4>Portuguese often uses <i>em / no / na</i> where English needs <b>on</b>, <b>at</b> or <b>over</b>. Think of the picture: <b>on</b> = a surface or a medium, <b>at</b> = one exact point, <b>over</b> = the whole of a period or an area.<br>
<span class="small"><i>Mrs. Lima spent hours <b>on</b> the phone. · <b>At</b> the bottom of the page there's a chat. · <b>Over</b> the last week, the list has saved us a lot of time.</i></span></div>
{_h("1. ON / AT / OVER")}
{_tbl(["", "use", "examples"], [
    ["<b>on</b>", "media and screens; surfaces; days", "<i>on the phone · on the website · on TV · on the radio · on the app · on page 5 · on the menu · on hold · on the fridge · on Thursday</i>"],
    ["<b>at</b>", "an exact point: a place, an address, a time", "<i>at the bottom / top of the page · at the end of the street · at www.example.com · at 42 Palm Street · at eight a.m.</i>"],
    ["<b>over</b>", "the whole of a period; every part of an area", "<i>over the last week · over the next forty minutes · over the weekend · all over the country · over three menu levels</i>"]], "8.0pt")}
{_h("2. ON THE PHONE OR OVER THE PHONE?")}
<p class="small" style="margin:.5mm 0"><b>on the phone</b> = talking now, or using the phone: <i>She's <b>on the phone</b> with the bank. · He's always <b>on the phone</b>.</i><br>
<b>over the phone</b> = by phone (not in person): <i>I paid <b>over the phone</b>. · We sorted it out <b>over the phone</b>.</i><br>
<b>Websites:</b> the information is <b>on</b> a website, but you find the website <b>at</b> an address: <i>Visit us <b>at</b> www.example.com. The prices are <b>on</b> our website.</i></p>
{_dont([("I saw it in the website.", "I saw it <b>on</b> the website."), ("She's in the phone.", "She's <b>on</b> the phone."), ("The number is in the bottom of the page.", "The number is <b>at</b> the bottom of the page."), ("They have fans in all the country.", "They have fans <b>all over</b> the country."), ("They left me waiting in hold.", "They put me <b>on</b> hold.")])}""",
    30, """<p>Brazilians use <i>in</i> for everything because Portuguese uses <i>em / no / na</i>: <i>in the website, in the phone, in the bottom of the page</i>. Note: <i>in the last five years</i> is also correct; <i>over</i> stresses the whole period. Drill: say a noun (<i>the app, the end of the street, the last month, the radio</i>); the student says the preposition and makes a sentence.</p>""")


def it_adjective_to(b):
    """B1 Unit 69: introductory it: it's + adjective + to; for + person; of + person (behavior adjectives); find it + adjective + to; it's (not) worth + -ing."""
    b.page(f"""{b.sec("+", "Grammar reference: it's hard to, it's nice of you", "")}
<div class="box" style="margin-top:0"><h4>START WITH IT</h4>When the subject is a long idea (<i>to take a good selfie</i>), English usually puts <b>it</b> first and the idea at the end. An English sentence always needs a subject: <b>It's</b> difficult…, never <i>Is difficult…</i><br>
<span class="small"><i><b>It's</b> hard not to like a photo of Pipoca. · <b>It's</b> nice <b>of him</b> to say it's beautiful. · He finds <b>it</b> important to show his progress.</i></span></div>
{_h("1. PATTERNS")}
{_tbl(["pattern", "example", "note"], [
    ["<b>it's</b> + adjective + <b>to</b>", "<i>It's hard to take a good selfie. · Is it OK to airbrush a photo?</i>", "more natural than <i>To take… is hard</i>"],
    ["<b>it's</b> + adjective + <b>for</b> + person + <b>to</b>", "<i>It's easier <b>for me</b> to send a selfie.</i>", "who finds it easy / hard / important"],
    ["<b>it's</b> + adjective + <b>of</b> + person + <b>to</b>", "<i>It's nice <b>of you</b> to say that. · It was silly <b>of her</b> to post it.</i>", "an opinion about someone's behavior: <i>nice, kind, silly, rude, generous, smart</i>"],
    ["<b>find it</b> + adjective + <b>to</b>", "<i>I <b>find it</b> strange to take selfies in museums.</i>", "my opinion or experience"],
    ["<b>it's (not) worth</b> + -ing", "<i>It's not worth posting a photo if I look tired.</i>", "-ing, not <i>to</i>"]], "8.0pt")}
<p class="small" style="margin:.8mm 0"><b>-ing subject:</b> <i>Taking selfies is fun.</i> is also correct, but <i>It's fun to take selfies.</i> sounds more natural in conversation. <b>Other uses:</b> <i>It's time to go. · It was a pleasure to meet you.</i></p>
{_dont([("Is difficult to take a good photo.", "<b>It's</b> difficult to take a good photo."), ("It's easy for me take photos.", "It's easy for me <b>to</b> take photos."), ("It's nice for you to help me.", "It's nice <b>of</b> you to help me."), ("I find strange to post every day.", "I find <b>it</b> strange to post every day."), ("It's not worth to post it.", "It's not worth <b>posting</b> it.")])}""",
    30, """<p>The biggest problem for Brazilians is the missing subject (<i>Is difficult, Is important to…</i>), because Portuguese doesn't need one. They also use <i>for</i> after <i>nice / kind</i> and leave out <i>it</i> after <i>find</i>. Drill: give an adjective (<i>easy, kind, strange, worth</i>) and a topic (<i>selfies, learning English, my city</i>); the student makes a sentence starting with <i>It's…</i> or <i>I find it…</i>.</p>""")


def to_or_ing_meaning(b):
    """B1 Unit 71: verbs that change meaning with to or -ing: stop, remember, forget, try (+ regret)."""
    b.page(f"""{b.sec("+", "Grammar reference: stop to / stop -ing, remember, forget, try", "")}
<div class="box" style="margin-top:0"><h4>SAME VERB, DIFFERENT MEANING</h4>Most verbs take <b>to</b> or <b>-ing</b>, and that's it. But with <b>stop, remember, forget</b> and <b>try</b>, the choice changes the meaning. A simple trick: <b>-ing</b> usually looks back at an action that is happening or already happened; <b>to</b> usually looks forward to an action that comes next.<br>
<span class="small"><i>I <b>stopped to look</b> at an ad. · The videos <b>stopped loading</b>. · <b>Remember to check</b> the reviews. · I <b>remember reading</b> the name. · I'll <b>try setting</b> a timer.</i></span></div>
{_h("1. THE FOUR VERBS")}
{_tbl(["verb", "+ to (an action that comes next)", "+ -ing (an action already happening or done)"], [
    ["<b>stop</b>", "stop one thing <b>in order to</b> do another: <i>I stopped <b>to look</b> at the ad.</i>", "not continue: <i>The videos stopped <b>loading</b>. · Stop <b>reading</b> reviews!</i>"],
    ["<b>remember</b>", "don't forget a job (before you do it): <i><b>Remember to check</b> the reviews.</i>", "have a memory of the past: <i>I <b>remember reading</b> the name.</i>"],
    ["<b>forget</b>", "not do a job: <i>I <b>forgot to take</b> notes.</i>", "(usually <i>I'll never forget</i>) a strong memory: <i>I'll never forget <b>seeing</b> that dessert.</i>"],
    ["<b>try</b>", "make an effort, it's difficult: <i>I <b>tried to call</b> Bruno, but he was busy.</i>", "do it as an experiment, to see if it works: <i><b>Try restarting</b> the router.</i>"]], "8.0pt")}
<p class="small" style="margin:.8mm 0"><b>Also:</b> <i>regret</i> + -ing = be sorry about the past: <i>I regret <b>clicking</b> on that ad.</i> · <b>Don't forget</b> + to = <b>Remember</b> + to: <i>Don't forget to book the table.</i></p>
{_dont([("I stopped to smoke last year.", "I stopped <b>smoking</b> last year. (I don't smoke now)"), ("Remember checking the reviews tomorrow.", "Remember <b>to check</b> the reviews tomorrow."), ("I remember to read it last week.", "I remember <b>reading</b> it last week."), ("Try to restart the router. (a tip)", "Try <b>restarting</b> the router. (see if it works)"), ("I forgot of sending the link.", "I forgot <b>to send</b> the link.")])}""",
    28, """<p>In Portuguese the same verb changes only its preposition, so <i>stop to</i> vs <i>stop -ing</i> is a classic trap: <i>I stopped to smoke</i> means the opposite of what Brazilians want to say. With <i>remember</i>, ask <i>Before or after?</i>: a job still to do = <i>to</i>; a memory = <i>-ing</i>. Drill: say a situation (<i>you walked past a bakery and went in</i>; <i>you don't drink coffee now</i>; <i>the Wi-Fi is down, give me a tip</i>); the student answers with the right verb and form.</p>""")


def ever_words(b):
    """B1 Unit 72: -ever words (whatever, whenever, wherever, whoever, however + adjective/adverb) = it doesn't matter what/when...; keep + -ing for repeated annoying actions."""
    b.page(f"""{b.sec("+", "Grammar reference: whatever, whenever, wherever, whoever, however", "")}
<div class="box" style="margin-top:0"><h4>IT DOESN'T MATTER WHAT…</h4>Add <b>-ever</b> to a question word and it means <b>any… / it doesn't matter which…</b>. The result is always the same. We use these words a lot to complain about problems that don't go away.<br>
<span class="small"><i><b>Whatever</b> I press, nothing happens. · <b>Whenever</b> I try to make a video call, it asks for a password. · <b>However long</b> it takes, I want to see your face.</i></span></div>
{_h("1. THE -EVER WORDS")}
{_tbl(["word", "meaning", "example"], [
    ["<b>whatever</b>", "any thing / it doesn't matter what", "<i>Whatever I do, the screen stays black. · Take whatever you need.</i>"],
    ["<b>whenever</b>", "every time / at any time", "<i>Whenever I open the app, it crashes. · Call me whenever you want.</i>"],
    ["<b>wherever</b>", "any place / it doesn't matter where", "<i>You can charge it wherever you like.</i>"],
    ["<b>whoever</b>", "any person / the person who (we don't know who)", "<i>Whoever set up the phone wrote the password down.</i>"],
    ["<b>however</b> + adjective / adverb", "it doesn't matter how (long, hard, much…)", "<i>However long it takes… · However hard I try, it doesn't work.</i>"]], "8.0pt")}
{_h("2. KEEP + -ING: IT HAPPENS AGAIN AND AGAIN")}
<p class="small" style="margin:.5mm 0"><i>The screen <b>keeps going</b> black. · The app <b>keeps asking</b> for a password. · We <b>keep getting</b> cut off.</i> Often annoying. Not <i>keep to go</i>.</p>
<p class="small" style="margin:.8mm 0"><b>Careful:</b> <i>However,</i> + comma at the start of a sentence = <i>but</i> (<i>However, it didn't help.</i>). <i>Whatever!</i> alone is informal and can sound rude (= I don't care).</p>
{_dont([("What I press, nothing happens.", "<b>Whatever</b> I press, nothing happens."), ("Whenever I will call, it crashes.", "Whenever I <b>call</b>, it crashes. (present, not will)"), ("However it takes long, I'll wait.", "<b>However long</b> it takes, I'll wait."), ("Who set it up wrote it down.", "<b>Whoever</b> set it up wrote it down."), ("The screen keeps to go black.", "The screen keeps <b>going</b> black.")])}""",
    28, """<p>Brazilians usually translate this structure word by word and end up with <i>What I press…</i> or <i>Any thing I press…</i>; the -ever word is shorter and more natural. Also check the present after <i>whenever / however long</i> when talking about the future (<i>whenever you arrive</i>, not <i>will arrive</i>). Drill: give a complaint (<i>my laptop, the printer, my neighbor's dog</i>); the student makes a sentence with an -ever word or <i>keep -ing</i>.</p>""")


def cleft_sentences(b):
    """B1 Unit 73: cleft sentences for emphasis: What I love is…, It's/It was … that/who…, All (that) happens is…, The thing (that) I…"""
    b.page(f"""{b.sec("+", "Grammar reference: what I love is… · it's the… that…", "")}
<div class="box" style="margin-top:0"><h4>PUTTING THE FOCUS ON ONE PART</h4>A cleft sentence takes a simple sentence and splits it in two, so the listener notices the <b>important part</b>. We use it to give opinions, to correct people and to sound more emphatic.<br>
<span class="small"><i>Viewers love the pace. → <b>What viewers love is</b> the pace. · The road was the star. → <b>It was the road that</b> was the star.</i></span></div>
{_h("1. WHAT + CLAUSE + BE + FOCUS")}
{_tbl(["simple sentence", "cleft sentence", "note"], [
    ["<i>I liked the rain most.</i>", "<i><b>What I liked most was</b> the rain.</i>", "<i>be</i> follows the tense of the first verb"],
    ["<i>I can't understand why.</i>", "<i><b>What I can't understand is</b> why anyone watches it.</i>", "the focus can be a whole clause"],
    ["<i>I'm going to record a podcast.</i>", "<i><b>What I'm going to do is</b> (to) record a podcast.</i>", "<i>What … do is</i> + infinitive (with or without <i>to</i>)"],
    ["<i>Only the bus stops for coffee.</i>", "<i><b>All that happens is that</b> the bus stops.</i>", "<i>All</i> = the only thing"],
    ["<i>I hate the music.</i>", "<i><b>The thing I hate is</b> the music.</i>", "also: <i>The reason… · The place… · The person…</i>"]], "8.0pt")}
{_h("2. IT + BE + FOCUS + THAT / WHO")}
{_tbl(["simple sentence", "cleft sentence", "use"], [
    ["<i>The small things matter.</i>", "<i><b>It's</b> the small things <b>that</b> matter.</i>", "focus on a thing: <i>that</i>"],
    ["<i>The guests didn't want to change the channel.</i>", "<i><b>It was</b> the guests <b>who</b> didn't want to change it.</i>", "focus on people: <i>who</i> or <i>that</i>"],
    ["<i>I met him in Curitiba.</i>", "<i><b>It was</b> in Curitiba <b>that</b> I met him (not in São Paulo).</i>", "very useful to correct someone"]], "8.0pt")}
<p class="small" style="margin:.8mm 0"><b>Say it:</b> put strong stress on the focus: <i>What I LOVE is the PACE. · It was the ROAD that was the star.</i></p>
{_dont([("What I love it is the pace.", "What I love <b>is</b> the pace. (no extra <i>it</i>)"), ("Was the road that was the star.", "<b>It</b> was the road that was the star."), ("The thing what I hate is the music.", "The thing <b>(that)</b> I hate is the music."), ("It were the guests who…", "It <b>was</b> the guests who… (always <i>it is / it was</i>)"), ("What I'm going to do is a podcast record.", "What I'm going to do is <b>record a podcast</b>.")])}""",
    28, """<p>Brazilian learners often add a second subject (<i>What I love it is…</i>) or drop <i>it</i> at the start (<i>Was the road that…</i>), because the subject can be left out in their first language. Point out that <i>it is / it was</i> never changes to <i>they are / were</i>, even with a plural focus. Drill: say a simple opinion (<i>I like the beach. · Bruno hates slow TV.</i>); the student says it again as a cleft with strong stress, first with <i>What…</i>, then with <i>It's… that…</i>.</p>""")


def rather_time_past(b):
    """B1 Unit 74: would rather + subject + past (wishes about other people's actions), it's (about / high) time + subject + past, it's time to."""
    b.page(f"""{b.sec("+", "Grammar reference: I'd rather you didn't · it's time you…", "")}
<div class="box" style="margin-top:0"><h4>PAST FORM, PRESENT MEANING</h4>After <b>would rather + another person</b> and after <b>it's time + a person</b>, we use the <b>past simple</b>, but we are talking about <b>now or the future</b>. The past form makes the request softer and more polite.<br>
<span class="small"><i>I'd rather you <b>didn't post</b> Pipoca's photos. (now / from now on) · It's time he <b>learned</b> how this works.</i></span></div>
{_h("1. WOULD RATHER: ME OR SOMEONE ELSE?")}
{_tbl(["structure", "example", "note"], [
    ["<b>'d rather</b> + base form (same person)", "<i>I'd rather <b>stay</b> home tonight. · I'd rather <b>not</b> share my location.</i>", "Unit 15: no <i>to</i>"],
    ["<b>'d rather</b> + other person + <b>past</b>", "<i>I'd rather he <b>sent</b> me private messages.</i>", "a wish about someone else's action"],
    ["<b>'d rather</b> + other person + <b>didn't</b>", "<i>I'd rather you <b>didn't tag</b> me in old photos.</i>", "a polite way to say <i>please don't</i>"],
    ["question", "<i><b>Would you rather I called</b> you later?</i>", "offering a choice"]], "8.0pt")}
{_h("2. IT'S TIME… · IT'S ABOUT TIME… · IT'S HIGH TIME…")}
{_tbl(["structure", "example", "meaning"], [
    ["<b>it's time to</b> + base form", "<i>It's time <b>to log</b> off and go to bed.</i>", "the right moment (general)"],
    ["<b>it's time</b> + person + <b>past</b>", "<i>It's time you <b>called</b> your old uncle!</i>", "this should happen now"],
    ["<b>it's about time / it's high time</b> + person + past", "<i>It's about time this band <b>played</b> in Porto Alegre!</i>", "it's late: it should happen soon (often a complaint)"]], "8.0pt")}
<p class="small" style="margin:.8mm 0"><b>Remember:</b> the verb looks past, but the time is <b>now</b>: <i>It's time we left</i> = we should leave now. With <i>be</i>, people say <i>I'd rather it was…</i> in conversation (<i>were</i> is more formal).</p>
{_dont([("I'd rather you don't post it.", "I'd rather you <b>didn't post</b> it."), ("I'd rather that he send me messages.", "I'd rather he <b>sent</b> me messages."), ("It's time to you go.", "It's time <b>you went</b>. / It's time <b>for you to go</b>."), ("It's time we leave.", "It's time we <b>left</b>."), ("I'd rather to stay home.", "I'd rather <b>stay</b> home.")])}""",
    28, """<p>Brazilian learners expect a present or a subjunctive after these expressions and say <i>I'd rather you don't…</i> or <i>It's time we leave</i>. Show that the past form here does not mean past time: it makes the sentence softer (with <i>would rather</i>) or stronger (with <i>it's about time</i>). Drill: give a situation (<i>your neighbor plays loud music · your friend is always late</i>); the student answers with <i>I'd rather he/she didn't…</i> and <i>It's time he/she…</i>.</p>""")


def mixed_conditionals(b):
    """B1 Unit 75: mixed conditionals: past condition → present result (If I had…, I would… now); present condition → past result (If I were…, I would have…)."""
    b.page(f"""{b.sec("+", "Grammar reference: mixed conditionals", "")}
<div class="box" style="margin-top:0"><h4>WHEN THE PAST AND THE PRESENT MEET</h4>In Unit 49 we used the third conditional for an imagined past with a past result. Sometimes the condition and the result are in <b>different times</b>. Then we <b>mix</b> the second and the third conditional.<br>
<span class="small"><b>Reality:</b> <i>Carol didn't practice with real people (past), so she isn't fluent (now).</i> → <i>If she <b>had practiced</b> with real people, she <b>would be</b> more fluent now.</i></span></div>
{_h("1. PAST CONDITION → PRESENT RESULT")}
{_tbl(["if clause (past)", "result (now)", "the reality"], [
    ["<b>If</b> + had + past participle<br><i>If I <b>hadn't moved</b> into a hostel,</i>", "<b>would</b> + base form<br><i>I <b>wouldn't speak</b> half as well.</i>", "<i>I moved there, so I speak well now.</i>"],
    ["<i>If I <b>had started</b> earlier,</i>", "<i>I'<b>d be</b> fluent now.</i>", "<i>I started late, so I'm not fluent.</i>"]], "8.0pt")}
{_h("2. PRESENT CONDITION → PAST RESULT")}
{_tbl(["if clause (always / in general)", "result (past)", "the reality"], [
    ["<b>If</b> + past simple<br><i>If he <b>weren't</b> so patient,</i>", "<b>would have</b> + past participle<br><i>I <b>would have given up</b> months ago.</i>", "<i>He is patient, so I didn't give up.</i>"],
    ["<i>If I <b>weren't</b> so shy,</i>", "<i>I'<b>d have joined</b> the club months ago.</i>", "<i>I'm shy, so I didn't join.</i>"]], "8.0pt")}
<p class="small" style="margin:.8mm 0"><b>Careful with 'd:</b> <i>If I<b>'d</b> started</i> = <i>had</i> (after <i>if</i>) · <i>I<b>'d</b> be</i> = <i>would</i> (in the result). Time words help: <i>now, today, still</i> (present result) · <i>yesterday, months ago, last year</i> (past result). <i>If I were you, I'd…</i> stays a second conditional (advice).</p>
{_dont([("If I would have studied, I would speak.", "If I <b>had studied</b>, I would speak."), ("If I had started earlier, I would have been fluent now.", "…, I <b>would be</b> fluent now."), ("If she wasn't shy, she would join yesterday.", "…, she <b>would have joined</b> yesterday."), ("If I didn't move to Brazil, I wouldn't speak Portuguese now.", "If I <b>hadn't moved</b>…, I wouldn't speak… now.")])}""",
    28, """<p>The usual mistake is to put <i>would</i> in the if clause (<i>If I would have…</i>), or to keep the whole sentence in one time when the meaning changes. Always ask two questions: <i>When is the condition? When is the result?</i> Drill: give a true fact about the student's life (<i>You took English classes at school. · You live in…</i>); the student makes a mixed conditional: <i>If I hadn't…, I wouldn't… now.</i></p>""")


def vague_language(b):
    """B1 Unit 76: vague language in conversation: kind of / sort of, -ish, or so / about / around, and stuff like that / or something."""
    b.page(f"""{b.sec("+", "Grammar reference: kind of, -ish, or so, and stuff like that", "")}
<div class="box" style="margin-top:0"><h4>WHEN EXACT IS TOO EXACT</h4>In conversation, people are often <b>not exact on purpose</b>: they don't remember, the detail isn't important, or they want to sound softer and more relaxed. This "vague language" is very common in spoken English and sounds natural, not lazy.<br>
<span class="small"><i>It was twenty years ago <b>or so</b>. Bruno was eight<b>-ish</b>. Fishing rods, mosquito spray <b>and stuff like that</b>.</i></span></div>
{_h("1. NUMBERS, TIMES AND AGES")}
{_tbl(["form", "example", "note"], [
    ["<b>about / around</b> + number", "<i>for <b>about</b> an hour · <b>around</b> fifty people</i>", "before the number"],
    ["number + <b>or so</b>", "<i>twenty years ago <b>or so</b> · three hours <b>or so</b> later</i>", "after the number"],
    ["number + <b>-ish</b>", "<i>eight<b>-ish</b> · Let's meet at seven<b>-ish</b>.</i>", "ages and times; also colors: <i>greenish</i>"]], "8.0pt")}
{_h("2. SOFTENING AND ENDING LISTS")}
{_tbl(["form", "example", "meaning"], [
    ["<b>kind of / sort of</b> + adjective or verb", "<i>He's <b>kind of</b> serious about meat. · I <b>sort of</b> understand.</i>", "a little, not completely"],
    ["<b>a kind of / sort of a</b> + noun", "<i>It was <b>sort of a</b> new job every week.</i>", "something similar to"],
    ["list + <b>and stuff like that / and things like that</b>", "<i>rods, spray <b>and stuff like that</b></i>", "and other similar things"],
    ["<b>or something (like that)</b>", "<i>Tell him a joke <b>or something</b>.</i>", "or a similar thing"]], "8.0pt")}
<p class="small" style="margin:.8mm 0"><b>Listen for it:</b> in fast speech <i>kind of</i> sounds like "kinda" and <i>sort of</i> like "sorta". Understand them, but write <i>kind of / sort of</i>. Don't use vague language in formal writing or when exact facts matter (prices, times of flights, medicine).</p>
{_dont([("He's kind of a tired.", "He's <b>kind of tired</b>. (no <i>a</i> before an adjective)"), ("It cost fifty reais or something like it.", "…fifty reais <b>or something like that</b>."), ("We bought snacks, drinks and stuffs.", "…drinks <b>and stuff (like that)</b>. (<i>stuff</i>, no s)"), ("Let's meet at seven-ish o'clock.", "Let's meet at <b>seven-ish</b>.")])}""",
    28, """<p>Brazilian learners often sound too exact in English (<i>It was 2004, at 3:15 p.m.</i>) or translate their own fillers word for word. Show that a few vague expressions make the student sound more fluent and relaxed. Drill: ask quick questions (<i>How old is your oldest friend? How long does it take you to get to work? What do you keep in your bag?</i>); the student must answer with one vague expression each time.</p>""")


def need_not_necessary(b):
    """B1 Unit 77: need to / don't need to / didn't need to (+ did it anyway), need + noun; British needn't / needn't have (recognize only)."""
    b.page(f"""{b.sec("+", "Grammar reference: you don't need to · I didn't need to", "")}
<div class="box" style="margin-top:0"><h4>NECESSARY OR NOT?</h4>We use <b>need to</b> for things that are necessary, and <b>don't need to</b> for things that are <b>not necessary</b> (you can do them if you want). In the past, <b>didn't need to</b> says it wasn't necessary; the context tells us if the person did it or not.<br>
<span class="small"><i>You <b>don't need to</b> bring a coat. It's summer here. · You <b>didn't need to</b> do that! (but Carol bought the presents)</i></span></div>
{_h("1. PRESENT AND FUTURE")}
{_tbl(["form", "example", "note"], [
    ["<b>need to</b> + base form", "<i>I <b>need to</b> buy some sneakers.</i>", "necessary"],
    ["<b>don't / doesn't need to</b> + base form", "<i>You <b>don't need to</b> take the elevator.</i>", "= <i>don't have to</i> (Unit 43, A2)"],
    ["<b>Do I need to…?</b>", "<i><b>Do I need to</b> bring cash?</i>", "question"],
    ["<b>need</b> + noun", "<i>I didn't <b>need</b> my sweater at all.</i>", "no <i>to</i> before a noun"]], "8.0pt")}
{_h("2. PAST: DIDN'T NEED TO")}
{_tbl(["situation", "example"], [
    ["it wasn't necessary, so I didn't do it", "<i>It was sunny, so I <b>didn't need to</b> take an umbrella.</i>"],
    ["it wasn't necessary, but I did it anyway", "<i>I <b>didn't need to</b> go to the airport, but I went anyway.</i> · <i>You <b>didn't need to</b> buy presents!</i>"]], "8.0pt")}
<p class="small" style="margin:.8mm 0"><b>British English (to recognize):</b> <i>You <b>needn't</b> worry.</i> = You don't need to worry. · <i>I <b>needn't have gone</b> to the airport.</i> = I went, but it wasn't necessary. Americans rarely say <i>needn't</i>: use <i>don't need to</i> and <i>didn't need to… but I did it anyway</i>. Don't confuse with <b>mustn't</b> (= it's not allowed).</p>
{_dont([("You don't need bring a coat.", "You don't need <b>to</b> bring a coat."), ("I didn't needed it.", "I didn't <b>need</b> it."), ("You mustn't bring cash. (= it isn't necessary)", "You <b>don't need to</b> bring cash."), ("Do I need bring my passport?", "Do I need <b>to</b> bring my passport?")])}""",
    28, """<p>Brazilian learners drop <i>to</i> after <i>need</i> and use <i>mustn't</i> for "not necessary". Contrast clearly: <i>You mustn't smoke here</i> (not allowed) vs <i>You don't need to bring towels</i> (not necessary). For <i>didn't need to</i>, ask: <i>Did she do it or not?</i> The rest of the sentence gives the answer. Drill: give a travel situation (<i>a trip to the beach in January · a business trip to Chicago in winter</i>); the student says what you need to and don't need to pack.</p>""")


def contrast_whereas_unlike(b):
    """B1 Unit 78: contrast with whereas / while (two clauses), unlike + noun, compared with / to + noun."""
    b.page(f"""{b.sec("+", "Grammar reference: whereas · while · unlike · compared with", "")}
<div class="box" style="margin-top:0"><h4>TWO THINGS, TWO DIFFERENT FACTS</h4>We use these words to show a <b>contrast</b> between two people, places or things. <b>Whereas</b> and <b>while</b> join two full sentences (subject + verb). <b>Unlike</b> and <b>compared with</b> are followed by a <b>noun or pronoun</b>.<br>
<span class="small"><i>Florida is warm in December, <b>whereas</b> São Paulo is on fire! · <b>Unlike</b> you, I love winter.</i></span></div>
{_h("1. WHEREAS / WHILE + SENTENCE")}
{_tbl(["position", "example", "note"], [
    ["in the middle (with a comma)", "<i>Her English was perfect, <b>whereas</b> my Portuguese is a work in progress.</i>", "<i>whereas</i> is a little formal"],
    ["at the start (comma after the first part)", "<i><b>Whereas</b> you're drinking hot chocolate, I'm drinking coconut water.</i>", ""],
    ["<b>while</b> = whereas", "<i>In Chicago it's dark at five, <b>while</b> here the sun goes down at seven.</i>", "more common in speaking"]], "8.0pt")}
{_h("2. UNLIKE / COMPARED WITH + NOUN")}
{_tbl(["word", "example", "meaning"], [
    ["<b>unlike</b> + noun / pronoun", "<i><b>Unlike</b> your mom, I've never seen real snow.</i>", "different from"],
    ["<b>compared with / to</b> + noun", "<i><b>Compared with</b> Orlando, this is a sauna.</i>", "when we compare the two"],
    ["<b>like</b> (opposite)", "<i><b>Like</b> Carol, Leo has never seen snow.</i>", "similar to"]], "8.0pt")}
<p class="small" style="margin:.8mm 0"><b>Remember:</b> <i>while</i> also means "at the same time" (<i>I read <b>while</b> I wait</i>); the context tells you which. After <i>unlike</i> and <i>compared with</i>, use a noun, not a sentence: <i>Unlike <b>Chicago</b>…</i>, not <i>Unlike it is cold…</i>. <i>Compared with</i> and <i>compared to</i> are both correct.</p>
{_dont([("Unlike in Chicago is cold, here is hot.", "<b>Unlike</b> Chicago, São Paulo is hot. / Chicago is cold, <b>whereas</b> São Paulo is hot."), ("Whereas I love winter.", "I love winter, <b>whereas</b> Danny loves summer. (two parts)"), ("Compared Orlando, it's hot.", "<b>Compared with</b> Orlando, it's hot."), ("Different of you, I like snow.", "<b>Unlike</b> you, I like snow.")])}""",
    28, """<p>Brazilian learners often say <i>different of</i> and know <i>while</i> only for time. Show the two families: <i>whereas / while</i> + two sentences; <i>unlike / compared with</i> + a noun. Drill: give two places (<i>Chicago and São Paulo in December · your city and the beach</i>); the student makes one sentence with each word. Accept <i>while</i> and <i>whereas</i> both; <i>whereas</i> sounds more written.</p>""")


def three_part_phrasal(b):
    """B1 Unit 79: three-part phrasal verbs (verb + particle + preposition): inseparable, object after the preposition, -ing after it."""
    b.page(f"""{b.sec("+", "Grammar reference: three-part phrasal verbs", "")}
<div class="box" style="margin-top:0"><h4>VERB + PARTICLE + PREPOSITION</h4>Some phrasal verbs have <b>three parts</b>. The three parts always stay <b>together</b>, and the object goes <b>after</b> the last word. After the preposition, use a <b>noun, a pronoun</b> or a <b>verb + -ing</b>.<br>
<span class="small"><i>I <b>ran out of</b> time. · I couldn't <b>keep up with</b> her. · I'm <b>looking forward to</b> seeing you.</i></span></div>
{_h("1. COMMON THREE-PART PHRASAL VERBS")}
{_tbl(["phrasal verb", "meaning", "example"], [
    ["<b>run out of</b>", "have no more of something", "<i>I <b>ran out of</b> time, so I bought a pie.</i>"],
    ["<b>catch up on</b> / <b>catch up with</b>", "get the latest news / meet someone again", "<i>I want to <b>catch up on</b> your news. · Let's <b>catch up with</b> Rafa.</i>"],
    ["<b>get along with</b>", "have a good relationship", "<i>Danny <b>gets along with</b> everyone.</i>"],
    ["<b>come up with</b>", "think of (an idea, a plan)", "<i>He <b>came up with</b> a great idea.</i>"],
    ["<b>keep up with</b>", "go at the same speed as", "<i>I can't <b>keep up with</b> her Portuguese.</i>"],
    ["<b>put up with</b>", "accept something unpleasant", "<i>How do you <b>put up with</b> this heat?</i>"],
    ["<b>cut down on</b>", "eat, drink or do less of", "<i>I'm going to <b>cut down on</b> dessert.</i>"],
    ["<b>look forward to</b>", "feel happy about a future event", "<i>I'm <b>looking forward to</b> New Year's Eve.</i>"]], "7.9pt")}
{_h("2. GRAMMAR")}
{_tbl(["rule", "example"], [
    ["the object goes at the end (never in the middle)", "<i>I <b>came up with</b> it.</i> ✗ <i>I came it up with.</i>"],
    ["after the preposition: verb + <b>-ing</b>", "<i>I'm looking forward to <b>seeing</b> you.</i> ✗ <i>to see you</i>"],
    ["questions: the preposition often goes at the end", "<i>What did he <b>come up with</b>? · Who do you <b>get along with</b>?</i>"]], "8.0pt")}
{_dont([("I'm looking forward to see you.", "I'm looking forward to <b>seeing</b> you."), ("We ran out the milk.", "We ran out <b>of</b> milk."), ("I can't put up this heat.", "I can't put up <b>with</b> this heat."), ("She came an idea up with.", "She <b>came up with</b> an idea.")])}""",
    28, """<p>Review two-part phrasal verbs first (A2 Unit 46: <i>take off, put out, come in</i>). Then show that three-part verbs never separate. Brazilian learners often drop the last preposition (<i>run out the milk, put up this</i>) and use the base form after <i>look forward to</i>. Drill: ask quick questions with each verb (<i>What do you often run out of? · Who do you get along with at work?</i>); the student answers with the full verb.</p>""")


def negative_subject_questions(b):
    """B2 Unit 01: negative questions (surprise, checking, suggestions; yes/no answers) and subject vs object questions."""
    b.page(f"""{b.sec("+", "Grammar reference: negative questions · subject and object questions", "")}
<div class="box" style="margin-top:0"><h4>TWO KINDS OF QUESTIONS FOR REAL CONVERSATION</h4><b>Negative questions</b> (<i>Haven't we met before?</i>) show what we expect or how we feel. In <b>subject questions</b> (<i>Who told you?</i>) the question word is the subject, so there is no <i>do / does / did</i>.<br>
<span class="small"><i>Didn't you make a podcast about Paulista Avenue? · Who drank all the coffee?</i></span></div>
{_h("1. NEGATIVE QUESTIONS")}
{_tbl(["use", "example", "intonation"], [
    ["checking something you think is true", "<i>Haven't we met before?</i> (I think we have.)", "falling ↘"],
    ["surprise or annoyance", "<i>Isn't there any coffee left?</i> (I expected some!)", "rising ↗"],
    ["polite suggestions and offers", "<i>Why don't we meet next week? · Wouldn't you like to sit down?</i>", "falling ↘"],
    ["opinions (you want agreement)", "<i>Isn't that a lot of work? · Don't you think it's late?</i>", "falling ↘"]], "8.0pt")}
<p class="small" style="margin:.6mm 0"><b>Answers:</b> answer the facts, not the question. <i>“Didn't you make a podcast?” “<b>Yes</b> (I did).”</i> = I made it. <i>“<b>No</b>, I didn't.”</i> = I didn't make it. Formal: <i>Have we not met before?</i></p>
{_h("2. SUBJECT AND OBJECT QUESTIONS")}
{_tbl(["type", "example", "answer"], [
    ["<b>subject</b> question (no auxiliary)", "<i><b>Who told</b> you about me?</i>", "<i>Mrs. Lima told me.</i>"],
    ["<b>object</b> question (do / does / did)", "<i><b>Who did</b> you <b>tell</b>?</i>", "<i>I told Bruno.</i>"],
    ["with which / what / how many", "<i><b>Which tour sells</b> best? · <b>Which tour do</b> guests <b>ask</b> for?</i>", "<i>The food tour.</i>"]], "8.0pt")}
{_dont([("Who did tell you about me?", "Who <b>told</b> you about me?"), ("What did happen?", "What <b>happened</b>?"), ("“Isn't she Canadian?” “No, she is.”", "“<b>Yes</b>, she is.”"), ("Who you met at the party?", "Who <b>did you meet</b> at the party?")])}""",
    28, """<p>Brazilian learners answer negative questions as in Portuguese (<i>“Didn't you go?” “No, I went.”</i>), which confuses listeners: drill <i>Yes, I did / No, I didn't</i> with true facts. For subject questions, ask: <i>Is the question word the person who does the action?</i> If yes, no <i>did</i>. Drill: read a short story about the hostel and ask both types (<i>Who called Danny? / Who did Danny call?</i>).</p>""")


def relative_prepositions_whose(b):
    """B2 Unit 02: relative clauses with prepositions (informal: preposition at the end; formal: preposition + whom / which), whom, whose (people and things)."""
    b.page(f"""{b.sec("+", "Grammar reference: relative clauses with prepositions · whom · whose", "")}
<div class="box" style="margin-top:0"><h4>WHERE DOES THE PREPOSITION GO?</h4>When the verb in a relative clause has a preposition (<i>grow up with, rely on, talk to</i>), we can put it <b>at the end</b> (informal, normal in conversation) or <b>before whom / which</b> (formal, in writing and speeches).<br>
<span class="small"><i>the friends we grew up with · the people on whom we used to rely</i></span></div>
{_h("1. INFORMAL AND FORMAL")}
{_tbl(["informal (preposition at the end)", "formal (preposition first)", "note"], [
    ["<i>the friends (who / that) we grew up <b>with</b></i>", "<i>the friends <b>with whom</b> we grew up</i>", "after a preposition: <b>whom</b>, never <i>who</i> or <i>that</i>"],
    ["<i>the app (that) I told you <b>about</b></i>", "<i>the app <b>about which</b> I told you</i>", "after a preposition: <b>which</b>, never <i>that</i>"],
    ["<i>the city (where) I live <b>in</b></i>", "<i>the city <b>in which</b> I live</i> = <i>where</i> I live", "<i>where</i> = in / at which"],
    ["<i>someone (who) I can talk <b>to</b></i>", "<i>someone <b>to whom</b> I can talk</i>", "informal: you can leave out <i>who / that</i>"]], "7.9pt")}
{_h("2. WHOSE")}
{_tbl(["use", "example"], [
    ["<b>whose</b> + noun = possession (people)", "<i>a tour guide <b>whose podcast</b> I had been listening to</i> (= his podcast)"],
    ["<b>whose</b> + noun for things and places too", "<i>an app <b>whose</b> whole purpose is to connect people</i> · <i>a city <b>whose</b> streets never sleep</i>"],
    ["<b>whom</b> = object (formal)", "<i>Lucía, <b>whom</b> I met in Lima</i> · everyday English: <i>Lucía, <b>who</b> I met in Lima</i>"]], "8.0pt")}
{_dont([("the people on who we rely", "the people on <b>whom</b> we rely"), ("the app about that I told you", "the app <b>about which</b> I told you / the app I told you <b>about</b>"), ("a woman who her kitchen is never empty", "a woman <b>whose</b> kitchen is never empty"), ("the friends with whom we grew up with", "the friends with whom we grew up (one preposition only)")])}""",
    28, """<p>In Portuguese the preposition always comes first, so Brazilian learners produce formal sentences in conversation or forget the preposition at the end (<i>the friends we grew up</i>). Practice both: informal for speaking, formal for the writing homework. <i>Whose</i> is often replaced by <i>who + his / her</i>: drill with people in the story (<i>Danny is the guide whose podcast…</i>).</p>""")


def perfect_aspect(b):
    """B2 Unit 03: the perfect aspect across tenses (present, past, future perfect; simple and continuous): looking back from a point in time."""
    b.page(f"""{b.sec("+", "Grammar reference: the perfect aspect across tenses", "")}
<div class="box" style="margin-top:0"><h4>ONE IDEA, THREE POINTS IN TIME</h4>Every perfect form (<b>have / had / will have + past participle</b>) looks <b>back</b> from a point in time: now, a moment in the past, or a moment in the future. The action happened (or started) <b>before</b> that point and is connected to it.<br>
<span class="small"><i>Cash <b>has become</b> a thing of the past. (before now) · He <b>had</b> already <b>had</b> his first shock. (before the plane landed) · He <b>will have spent</b> ten days here. (before he flies home)</i></span></div>
{_h("1. SIMPLE AND CONTINUOUS")}
{_tbl(["point in time", "perfect simple (result, how many)", "perfect continuous (duration, activity)"], [
    ["<b>now</b>", "<i>He <b>has lived</b> by the lake for 25 years.</i> · <i>I've <b>written</b> three posts.</i>", "<i>He<b>'s been staying</b> at the hostel since Monday.</i>"],
    ["<b>a past moment</b>", "<i>By 2 p.m. he <b>had learned</b> to make a video call.</i>", "<i>He <b>had been working</b> in an office for 20 years when he left.</i>"],
    ["<b>a future moment</b>", "<i>By Friday he <b>will have seen</b> the whole city.</i>", "<i>Next month I<b>'ll have been living</b> here for a year.</i>"]], "7.9pt")}
{_h("2. TIME WORDS")}
{_tbl(["form", "typical time words"], [
    ["present perfect", "<i>for · since · already · yet · just · ever · never · so far · this week</i>"],
    ["past perfect", "<i>by the time · when · before · after · already · until then</i>"],
    ["future perfect", "<i>by · by the time · by the end of · in (two years' time)</i>"]], "8.0pt")}
{_dont([("He lives by the lake for 25 years.", "He <b>has lived</b> by the lake for 25 years."), ("When the plane landed, he already had his first shock.", "When the plane landed, he <b>had</b> already <b>had</b> his first shock."), ("By next week, he will spend ten days here.", "By next week, he <b>will have spent</b> ten days here."), ("I've been writing three posts.", "I've <b>written</b> three posts. (a number = simple)")])}""",
    28, """<p>Brazilian learners often use the present simple for duration up to now (<i>I live here for two years</i>), because Portuguese does it this way. Draw a timeline with three points (past moment, now, future moment) and an arrow looking back from each one. The future perfect is rare in conversation: focus on recognizing it and using it with <i>by</i>.</p>""")


def future_perfect_continuous(b):
    """B2 Unit 04: future perfect continuous (will have been + -ing) for duration up to a future point; contrast with future perfect simple; questions and negatives."""
    b.page(f"""{b.sec("+", "Grammar reference: the future perfect continuous", "")}
<div class="box" style="margin-top:0"><h4>HOW LONG, UP TO A POINT IN THE FUTURE</h4>Use the <b>future perfect continuous</b> (<b>will have been + -ing</b>) to say <b>how long</b> an activity will have continued when we reach a future moment. The activity may continue after that moment.<br>
<span class="small"><i>In May, I<b>'ll have been guiding</b> visitors for twenty years.</i> · <i>By Sunday, we<b>'ll have been sailing</b> for ten days.</i></span></div>
{_h("1. FORM")}
{_tbl(["", "form", "example"], [
    ["affirmative", "subject + <b>will have been</b> + verb-ing", "<i>She<b>'ll have been working</b> here for a year by June.</i>"],
    ["negative", "subject + <b>won't have been</b> + verb-ing", "<i>They <b>won't have been waiting</b> long.</i>"],
    ["question", "(How long) + <b>will</b> + subject + <b>have been</b> + verb-ing?", "<i>How long <b>will</b> you <b>have been living</b> here by December?</i>"]], "8.0pt")}
{_h("2. CONTINUOUS OR SIMPLE?")}
{_tbl(["future perfect continuous: duration, activity", "future perfect simple: result, number, completion"], [
    ["<i>By 10 p.m., we<b>'ll have been watching</b> the dolphins for an hour.</i>", "<i>By the end of the trip, I<b>'ll have taken</b> 2,000 photos.</i>"],
    ["<i>I<b>'ll have been sleeping</b> in a hammock for ten nights.</i>", "<i>By Sunday, Danny <b>will have seen</b> a lot of new animals.</i>"],
    ["with <i>for</i> + a period: <i>for ten days, for twenty years</i>", "with numbers and <i>already</i>: <i>three books, already finished</i>"]], "7.9pt")}
<p class="small" style="margin:.8mm 0">State verbs (<i>know, be, have</i> = own, <i>believe</i>) use the simple form: <i>By May, I<b>'ll have known</b> him for ten years</i> (not <i>will have been knowing</i>). Also useful to explain a future state: <i>I'll be exhausted. I<b>'ll have been driving</b> all day.</i></p>
{_dont([("By May I'll be working here for twenty years.", "By May I<b>'ll have been working</b> here for twenty years."), ("By June we will have been knowing each other for a year.", "By June we <b>will have known</b> each other for a year."), ("By Friday, I'll have been reading three books.", "By Friday, I<b>'ll have read</b> three books. (a number)"), ("How long you will have been studying?", "How long <b>will you have been</b> studying?")])}""",
    28, """<p>Brazilian learners tend to use <i>I'll be working here for twenty years</i> (a translation of the Portuguese future + gerund) or avoid the form completely. Draw a timeline: a line starting in the past and an arrow ending at a future point with <i>by…</i>. Pronunciation: in speech, <i>will have been</i> becomes <i>'ll've been</i> (/ləv bɪn/). Practice it with track 04.2.</p>""")


def passive_infinitive_gerund(b):
    """B2 Unit 05: passive infinitives (to be done), passive gerunds (being done) and perfect passive infinitives (to have been done)."""
    b.page(f"""{b.sec("+", "Grammar reference: passive infinitives and gerunds", "")}
<div class="box" style="margin-top:0"><h4>WHEN THE SUBJECT RECEIVES THE ACTION</h4>After verbs, adjectives and prepositions that take an infinitive or an <i>-ing</i> form, we can use a <b>passive</b> form when the subject doesn't do the action but receives it.<br>
<span class="small"><i>Nobody likes <b>being rushed</b>. (someone rushes us) · The steps deserve <b>to be photographed</b>. (we photograph them) · The town seems <b>to have been frozen</b> in time.</i></span></div>
{_h("1. FORMS")}
{_tbl(["", "active", "passive", "example"], [
    ["infinitive", "to show", "<b>to be</b> shown", "<i>Our guests want <b>to be picked up</b> at the hotel.</i>"],
    ["gerund (-ing)", "showing", "<b>being</b> shown", "<i>I remember <b>being shown</b> the old town.</i>"],
    ["perfect infinitive", "to have shown", "<b>to have been</b> shown", "<i>The road seems <b>to have been repaired</b>.</i>"],
    ["after modals", "can plan", "can <b>be</b> planned", "<i>The best moments can't <b>be planned</b>.</i>"]], "7.9pt")}
{_h("2. WHERE THEY ARE COMMON")}
{_tbl(["after…", "examples"], [
    ["verbs + infinitive: <i>want, expect, hope, need, deserve, seem, be meant</i>", "<i>She expects <b>to be invited</b>. · It's meant <b>to be explored</b> on foot.</i>"],
    ["verbs + -ing: <i>like, enjoy, hate, mind, remember, avoid, can't stand</i>", "<i>I can't stand <b>being told</b> what to do. · He avoided <b>being seen</b>.</i>"],
    ["prepositions: <i>without, after, before, of, about</i>", "<i>He left without <b>being noticed</b>. · She's afraid of <b>being bitten</b>.</i>"],
    ["adjectives: <i>happy, glad, sorry, lucky</i> + infinitive", "<i>We were lucky <b>to be given</b> a room with a view.</i>"]], "7.9pt")}
{_dont([("I don't like to be rushing.", "I don't like <b>being rushed</b>."), ("The steps deserve to photograph.", "The steps deserve <b>to be photographed</b>."), ("It seems to be built a long time ago.", "It seems <b>to have been built</b> a long time ago."), ("I hate be interrupted.", "I hate <b>being</b> (or <b>to be</b>) interrupted.")])}""",
    28, """<p>Ask: <i>Who does the action?</i> If the subject doesn't, use the passive form. Brazilian learners often produce the active form with a passive meaning (<i>The car needs to clean</i>). Note that <i>need</i> + -ing also has a passive meaning in informal English (<i>The car needs cleaning</i>). Perfect passive infinitives are common in travel writing and news (<i>is said to have been built</i>).</p>""")


def advanced_quantifiers(b):
    """B2 Unit 06: few / a few, little / a little (negative vs positive meaning), quite a few, very little; each / every; whole / all; plenty of."""
    b.page(f"""{b.sec("+", "Grammar reference: advanced quantifiers", "")}
<div class="box" style="margin-top:0"><h4>NOT ENOUGH OR SOME? THE SMALL WORD A CHANGES THE MESSAGE</h4><b>few</b> and <b>little</b> (without <i>a</i>) are <b>negative</b>: not many, not much, less than we expected. <b>a few</b> and <b>a little</b> are <b>positive</b>: some, enough.<br>
<span class="small"><i>There were <b>very few</b> tourists.</i> (good, it was quiet) · <i>There were <b>a few</b> local families.</i> (some) · <i>There's <b>little</b> we can do about the weather.</i> (almost nothing)</span></div>
{_h("1. FEW, A FEW, LITTLE, A LITTLE")}
{_tbl(["", "countable (trails, tourists)", "uncountable (time, rain)"], [
    ["negative: not many / not much", "<b>(very) few</b>: <i>Very few people swim there.</i>", "<b>(very) little</b>: <i>I saw very little of the sea.</i>"],
    ["positive: some", "<b>a few</b>: <i>I have a few weeks to decide.</i>", "<b>a little</b>: <i>Give people a little more time.</i>"],
    ["a large number or amount", "<b>quite a few</b> = a lot: <i>quite a few trails</i>", "<b>quite a lot of</b>: <i>quite a lot of rain</i>"],
    ["more than enough", "<b>plenty of</b> + plural: <i>plenty of butterflies</i>", "<b>plenty of</b> + uncountable: <i>plenty of water</i>"]], "7.9pt")}
{_h("2. EACH / EVERY · WHOLE / ALL")}
{_tbl(["", "use", "example"], [
    ["<b>every</b> + singular noun", "all the members of a group, seen together; <i>every single</i> = emphatic", "<i><b>Every</b> visitor can make a difference.</i>"],
    ["<b>each</b> + singular noun", "the members one by one (often two or a small group); also <i>each of the</i> + plural", "<i><b>Each</b> neighbor helped the next one.</i>"],
    ["<b>the whole</b> + singular noun", "complete, every part of one thing", "<i><b>the whole</b> morning · <b>the whole</b> street</i>"],
    ["<b>all (of) the</b> + plural / uncountable", "100% of a group or an amount", "<i>She lost <b>all of her</b> stock.</i>"]], "7.9pt")}
<p class="small" style="margin:.8mm 0">With time words: <i>all day = the whole day</i>, <i>all morning = the whole morning</i> (no <i>the</i> after <i>all</i>). <i>Every</i> and <i>each</i> take a singular verb: <i>Every trail <b>is</b> different.</i> Use <i>each</i>, not <i>every</i>, for two things: <i>She had a bag in <b>each</b> hand.</i></p>
{_dont([("There were a little people at the beach.", "There were <b>a few</b> people at the beach. (countable)"), ("I have few money, so I can't go.", "I have <b>little</b> money / <b>very little</b> money."), ("Every tourists take photos here.", "<b>Every tourist takes</b> photos here."), ("I walked the all day.", "I walked <b>all day</b> / <b>the whole day</b>."), ("There are plenty trails.", "There are <b>plenty of</b> trails.")])}""",
    28, """<p>Brazilian learners often use <i>a little</i> for everything, because Portuguese uses one word for both ideas; check the countable/uncountable difference first, then the negative/positive meaning. Quick test: <i>Few people came</i> (disappointing) vs <i>A few people came</i> (some). Model the stress with track 06.2: <i>VERy FEW</i>, <i>a FEW</i>. Note <i>the all day</i> and <i>all the day</i>: both are typical mistakes.</p>""")


def compound_adjectives_affixes(b):
    """B2 Unit 07: compound adjectives for personality (adjective + noun-ed, self-, -going) and word building with negative prefixes (un-, in-, im-, ir-, il-, dis-) and suffixes (-ful, -less, -ive, -ous, -able; nouns in -ness, -ity, -ence)."""
    b.page(f"""{b.sec("+", "Grammar reference: compound adjectives and word building", "")}
<div class="box" style="margin-top:0"><h4>BUILD YOUR OWN WORDS</h4>English makes new adjectives by joining two words (<b>compound adjectives</b>, usually with a hyphen) and by adding <b>prefixes</b> (at the start) and <b>suffixes</b> (at the end).<br>
<span class="small"><i>the most <b>warm-hearted</b> person · <b>easygoing</b>, enthusiastic, completely <b>fear<u>less</u></b> · Bruno decided she was <b><u>un</u>friendly</b>.</i></span></div>
{_h("1. COMPOUND ADJECTIVES")}
{_tbl(["pattern", "examples", "note"], [
    ["adjective + noun<b>-ed</b>", "<i>absent-minded, big-headed, level-headed, narrow-minded, thick-skinned, warm-hearted, hot-tempered</i>", "the second part looks like a past participle: <i>head → headed</i>"],
    ["<b>self-</b> + adjective", "<i>self-confident, self-conscious, self-centered</i>", "about your attitude to yourself"],
    ["number + noun", "<i>two-faced, a three-week course</i>", "no plural <i>-s</i>: <i>a three-week<b>s</b> course</i> is wrong"],
    ["adverb or adjective + <b>-ing</b>", "<i>outgoing, easygoing, good-looking, hardworking</i>", "some are written as one word"]], "7.8pt")}
{_h("2. PREFIXES AND SUFFIXES")}
{_tbl(["", "form", "examples"], [
    ["negative prefixes", "<b>un-</b> · <b>dis-</b> · <b>in-</b> · <b>im-</b> (before p, m) · <b>ir-</b> (before r) · <b>il-</b> (before l)", "<i>unfriendly, dishonest, insensitive, impatient, immature, irresponsible, illogical</i>"],
    ["adjective suffixes", "<b>-ful</b> (with) / <b>-less</b> (without) · <b>-ive</b> · <b>-ous</b> · <b>-able</b>", "<i>thoughtful, careless, fearless · creative · ambitious, generous · reliable</i>"],
    ["noun suffixes", "<b>-ness</b> · <b>-ity</b> · <b>-ence / -ance</b>", "<i>kindness, laziness · generosity, curiosity · confidence, patience, tolerance</i>"]], "7.8pt")}
<p class="small" style="margin:.8mm 0">Stress: in compound adjectives the main stress usually falls on the <b>second</b> part: <i>warm-<b>HEART</b>ed, absent-<b>MIND</b>ed</i> (track 07.2). Spelling: <i>lazy → laziness</i> (y → i), <i>generous → generosity</i>, <i>curious → curiosity</i>.</p>
{_dont([("She is very warm-heart.", "She is very <b>warm-hearted</b>."), ("He's so unpatient.", "He's so <b>impatient</b>."), ("I have a lot of confident.", "I have a lot of <b>confidence</b>. (noun)"), ("She's a very self-confidence person.", "She's a very <b>self-confident</b> person."), ("a two-weeks course", "a <b>two-week</b> course")])}""",
    28, """<p>Brazilian learners often drop the <i>-ed</i> (<i>warm-heart, narrow-mind</i>) and mix up the negative prefixes (<i>unpatient, inresponsible</i>); point out the spelling rules for <i>im-, ir-, il-</i>. False friends to check: <i>sensible</i> (= reasonable, not <i>sensitive</i>) and <i>pretentious</i> (= trying to seem more important). Ask the student to find the compound adjectives and the words with prefixes and suffixes in the blog.</p>""")


def wish_past_regrets(b):
    """B2 Unit 08: wish / if only + past perfect for regrets about the past; wish + would for complaints and annoying habits; contrast with wish + past simple and could (present)."""
    b.page(f"""{b.sec("+", "Grammar reference: wish and if only (regrets and complaints)", "")}
<div class="box" style="margin-top:0"><h4>ONE STEP BACK IN TIME</h4>After <b>wish</b> and <b>if only</b>, the verb goes one step back. For the <b>present</b> we use the past simple; for a <b>regret about the past</b> we use the <b>past perfect</b>. <b>If only</b> is stronger and more emotional than <i>I wish</i>.<br>
<span class="small"><i>I wish I <b>had called</b> you on Sunday.</i> (I didn't call) · <i>I wish I <b>hadn't promised</b>.</i> (I promised) · <i>I wish you <b>weren't</b> so far away.</i> (you are far away now)</span></div>
{_h("1. PRESENT, PAST OR SOMEONE ELSE'S BEHAVIOR?")}
{_tbl(["meaning", "form", "example"], [
    ["a present situation", "wish / if only + <b>past simple</b> (<i>were</i> for all persons)", "<i>I wish you <b>weren't</b> so far away.</i>"],
    ["a present ability", "wish / if only + <b>could</b> + verb", "<i>If only you <b>could</b> meet them all.</i>"],
    ["a regret about the past", "wish / if only + <b>past perfect</b>", "<i>I wish I <b>had called</b>. · If only I <b>hadn't said</b> that.</i>"],
    ["a complaint: you want someone or something to change", "wish + person/thing + <b>would</b> + verb", "<i>I wish you <b>would call</b> more often. · I wish it <b>would</b> stop raining.</i>"]], "7.9pt")}
{_h("2. WOULD OR PAST SIMPLE?")}
{_tbl(["wish + would: behavior that annoys us (we want change)", "wish + past simple: a state or a fact"], [
    ["<i>I wish your uncle <b>would stop</b> asking me.</i>", "<i>I wish my uncle <b>lived</b> closer.</i>"],
    ["<i>I wish you <b>wouldn't</b> leave your shoes there.</i>", "<i>I wish I <b>had</b> more free time.</i>"],
    ["not about yourself: <i>I wish I would…</i> is wrong", "use <i>could</i> for yourself: <i>I wish I <b>could</b> stay longer.</i>"]], "7.9pt")}
<p class="small" style="margin:.8mm 0">Spoken forms: <i>I wish I'd called</i> = I wish I <b>had</b> called. Other ways to express regret: <i>I regret not calling you.</i> · <i>I should have called you.</i></p>
{_dont([("I wish I didn't promise.", "I wish I <b>hadn't promised</b>. (past regret)"), ("I wish I would have more time.", "I wish I <b>had</b> more time."), ("If only I would have listened!", "If only I <b>had listened</b>!"), ("I wish you call me more.", "I wish you <b>would call</b> me more."), ("I wish I would be taller.", "I wish I <b>were</b> taller.")])}""",
    28, """<p>Brazilian learners often use the present (<i>I wish you call</i>) or <i>would have</i> after <i>wish</i>, because the Portuguese structures are different. Draw a timeline: present wish (one step back = past), past regret (one step back = past perfect). Contrast with the B1 page on present wishes. Pronunciation: <i>I wish I'd</i> /aɪd/ is hard to hear; practice it with track 08.2.</p>""")


def perfect_participle_clauses(b):
    """B2 Unit 09: perfect participle clauses (Having + past participle), passive (Having been + pp), negative (Not having + pp); same subject; contrast with simple -ing clauses."""
    b.page(f"""{b.sec("+", "Grammar reference: perfect participle clauses", "")}
<div class="box" style="margin-top:0"><h4>HAVING + PAST PARTICIPLE</h4>We use it to say that one action was <b>finished before</b> another, often with the idea of <b>cause</b> (<i>because</i>). It is more common in writing and careful speech.<br>
<span class="small"><i><b>Having returned</b> from the Amazon, he was confident.</i> = After he had returned… · <i><b>Having spent</b> forty years in newspapers, he knows a good picture.</i> = Because he has spent…</span></div>
{_h("1. THE FORMS")}
{_tbl(["form", "structure", "example"], [
    ["active", "<b>having</b> + past participle", "<i><b>Having asked</b> her name, I took the picture.</i>"],
    ["passive", "<b>having been</b> + past participle", "<i><b>Having been told</b> to wait, we waited.</i>"],
    ["negative", "<b>not having</b> + past participle", "<i><b>Not having read</b> the instructions, he opened the camera.</i>"],
    ["with <i>after</i>", "after + <b>having</b> + pp = after + <b>-ing</b>", "<i>After <b>having seen</b> / After <b>seeing</b> the photos, she laughed.</i>"]], "7.9pt")}
{_h("2. ONE SUBJECT FOR BOTH PARTS")}
{_tbl(["correct", "wrong (dangling participle)"], [
    ["<i>Having taken the photo, <b>I</b> checked the light.</i> (I took it, I checked)", "<i>Having taken the photo, <b>the light</b> was checked.</i>"],
    ["<i>Having been edited, <b>the picture</b> looked better.</i>", "<i>Having edited the picture, <b>it</b> looked better.</i>"]], "7.9pt")}
<p class="small" style="margin:.8mm 0">Simple <b>-ing</b> is for actions at the same time or one right after the other: <i><b>Opening</b> the door, she saw him.</i> Use <b>having</b> + pp when the first action is clearly complete or took some time. Put a comma after the clause when it comes first.</p>
{_dont([("Having took the photo, I left.", "Having <b>taken</b> the photo, I left."), ("After to have finished, we went home.", "<b>Having finished</b>, we went home."), ("Having not seen it, I can't say.", "<b>Not having seen</b> it, I can't say."), ("Having finished the walk, the camera was broken.", "Having finished the walk, <b>I found</b> the camera was broken."), ("Been told the price, she left.", "<b>Having been</b> told the price, she left.")])}""",
    28, """<p>In Portuguese, <i>Tendo terminado…</i> sounds very formal, so students avoid the structure; show that in English it is normal in articles, reports and formal emails. Ask the student to turn <i>After I had… / Because I had…</i> sentences into participle clauses, then check that both parts have the same subject. Pronunciation: <i>having been</i> /ˈhævɪŋ bɪn/; practice with track 09.2.</p>""")


def advanced_future_forms(b):
    """B2 Unit 11: be about to, be due to, be set to, be on the verge of; was about to."""
    b.page(f"""{b.sec("+", "Grammar reference: about to, due to, set to, on the verge of", "")}
<div class="box" style="margin-top:0"><h4>MORE THAN WILL AND GOING TO</h4>These forms say <b>how soon</b> or <b>how sure</b> a future event is.<br>
<span class="small"><i>You're <b>about to have</b> a busy month. · The tour is <b>due to start</b> in June. · Numbers are <b>set to rise</b>.</i></span></div>
{_h("1. FORM AND MEANING")}
{_tbl(["form", "meaning", "example"], [
    ["be <b>about to</b> + verb", "in a very short time", "<i>It's <b>about to rain</b>.</i>"],
    ["be <b>due to</b> + verb", "planned or expected at a certain time", "<i>The plane is <b>due to land</b> at six.</i>"],
    ["be <b>set to</b> + verb", "very likely; ready to happen (common in the news)", "<i>Prices are <b>set to go up</b>.</i>"],
    ["be <b>on the verge of</b> + -ing / noun", "very close to a big change", "<i>They're <b>on the verge of signing</b>. · on the verge of tears</i>"]], "7.9pt")}
{_h("2. THE PAST")}
{_tbl(["was / were + form", "what it tells us"], [
    ["<i>I <b>was about to call</b> you.</i>", "I hadn't called yet when something happened."],
    ["<i>The tour <b>was due to start</b> in August.</i>", "That was the plan, but it changed."]], "7.9pt")}
<p class="small" style="margin:.8mm 0">With <i>about to</i> we don't usually give a time (<s>about to leave next week</s>). <b>Not about to</b> can mean <i>not willing to</i>: <i>I'm not about to resign!</i></p>
{_dont([("I'm about to leaving.", "I'm about to <b>leave</b>."), ("She's on the verge of to cry.", "She's on the verge of <b>crying</b>."), ("The meeting is due start at two.", "The meeting is due <b>to</b> start at two."), ("I'm about to travel next year.", "I'm <b>going to</b> travel next year."), ("Sales set to grow.", "Sales <b>are</b> set to grow.")])}""",
    28, """<p>Portuguese <i>estar prestes a</i> covers most of these, so students use one form for everything. Ask: seconds away, on the timetable, or very likely? Note that <i>due to</i> also means <i>because of</i> (<i>late due to traffic</i>). Practice the weak <i>to</i> with track 11.2.</p>""")


def ellipsis_echo_questions(b):
    """B2 Unit 12: ellipsis and substitution in short responses (So do I, Neither do I, I'd love to, I hope so/not) and echo questions."""
    b.page(f"""{b.sec("+", "Grammar reference: short responses and echo questions", "")}
<div class="box" style="margin-top:0"><h4>DON'T REPEAT EVERYTHING</h4>In conversation we leave words out or replace them. The <b>auxiliary</b> (do, be, have, can, will…) does the work.<br>
<span class="small"><i>“I love this city.” “So <b>do</b> I.” · “Would you like to come?” “I'd love <b>to</b>.”</i></span></div>
{_h("1. AGREEING: SO AND NEITHER")}
{_tbl(["statement", "agree", "disagree"], [
    ["positive: <i>I've been to Rio.</i>", "<b>So</b> have I.", "<i>Oh, I haven't.</i>"],
    ["negative: <i>I can't dance.</i>", "<b>Neither / Nor</b> can I.", "<i>Really? I can.</i>"]], "7.9pt")}
{_h("2. LEAVING OUT AND REPLACING")}
{_tbl(["use", "example"], [
    ["<b>to</b> instead of the verb phrase", "<i>I'd love <b>to</b>. · I meant <b>to</b>. · I don't want <b>to</b>.</i>"],
    ["<b>so / not</b> after hope, think, expect, be afraid", "<i>I think <b>so</b>. · I hope <b>not</b>. · I'm afraid <b>so</b>.</i>"],
    ["auxiliary only", "<i>“Have you finished?” “I <b>have</b>.”</i>"]], "7.9pt")}
{_h("3. ECHO QUESTIONS: SHOWING INTEREST OR SURPRISE")}
{_tbl(["you hear", "you say"], [
    ["<i>I'm from Canada.</i>", "<i><b>Are you?</b></i> (same auxiliary, same tense)"],
    ["<i>She lives on a boat.</i>", "<i><b>Does she?</b></i>"],
    ["<i>I've never seen snow.</i>", "<i><b>Haven't you?</b></i> (negative stays negative)"]], "7.9pt")}
{_dont([("“I don't smoke.” “So do I.”", "“<b>Neither</b> do I.”"), ("I'd love.", "I'd love <b>to</b>."), ("I think yes.", "I think <b>so</b>."), ("“I was late.” “Did you?”", "“<b>Were</b> you?”")])}""",
    28, """<p>Brazilians often answer <i>Me too</i> to negatives and repeat the main verb in echo questions. Drill quickly: you say a sentence, the student reacts. A rising voice shows interest; a flat, falling voice can sound bored.</p>""")


def intensifiers_softeners(b):
    """B2 Unit 13: intensifiers and softeners (quite, rather, fairly, pretty, a bit, slightly; absolutely; wide awake, fast asleep)."""
    b.page(f"""{b.sec("+", "Grammar reference: intensifiers and softeners", "")}
<div class="box" style="margin-top:0"><h4>TURN THE VOLUME UP OR DOWN</h4>Softeners make us sound polite and less direct; intensifiers add force.<br>
<span class="small"><i>My body is <b>rather</b> confused. · I'm <b>wide</b> awake. · I woke up <b>absolutely</b> exhausted.</i></span></div>
{_h("1. FROM SOFT TO STRONG")}
{_tbl(["strength", "words", "example"], [
    ["a little", "<b>a bit, slightly, somewhat</b>", "<i>I'm <b>a bit</b> tired. · Things are <b>somewhat</b> better.</i>"],
    ["medium", "<b>fairly, quite, pretty, rather</b>", "<i>He gets up <b>fairly</b> cheerfully. · It's <b>pretty</b> hard.</i>"],
    ["strong", "<b>very, really, extremely</b>", "<i>It was <b>extremely</b> difficult.</i>"],
    ["total (extreme adjectives)", "<b>absolutely, completely, totally</b>", "<i>I'm <b>completely</b> useless.</i>"]], "7.9pt")}
{_h("2. WATCH THE DETAILS")}
{_tbl(["point", "example"], [
    ["<b>quite a / an</b>, <b>rather a</b> + adjective + noun", "<i>That was <b>quite a</b> relief. · <b>quite a</b> long day</i>"],
    ["<b>quite</b> + extreme or absolute word = completely", "<i>You're <b>quite</b> right. · <b>quite</b> impossible</i>"],
    ["<b>rather</b> often shows surprise or criticism", "<i>It's <b>rather</b> late, isn't it?</i>"],
    ["<b>a bit</b> is used with negative ideas", "<i>a bit noisy</i> (not <i>a bit nice</i>)"],
    ["fixed partners", "<i><b>wide</b> awake · <b>fast / sound</b> asleep</i>"],
    ["<b>not very / not entirely</b> + positive word", "<i>I'm <b>not entirely</b> happy.</i>"]], "7.9pt")}
{_dont([("I was very exhausted.", "I was <b>absolutely</b> exhausted."), ("It was a quite long day.", "It was <b>quite a</b> long day."), ("She's strongly asleep.", "She's <b>fast</b> asleep."), ("I'm absolutely tired.", "I'm <b>very</b> tired."), ("I'm a bit of tired.", "I'm <b>a bit</b> tired.")])}""",
    28, """<p><i>Quite</i> is usually moderate in British English and can be stronger in American English; stress changes the meaning (<i>quite GOOD</i> vs <i>QUITE good</i>). Brazilians tend to be direct in English or to use <i>very</i> for everything: practise softening a complaint.</p>""")


def perfect_infinitive_gerund(b):
    """B2 Unit 14: perfect infinitive (to have done) and perfect gerund (having done)."""
    b.page(f"""{b.sec("+", "Grammar reference: perfect infinitive and perfect gerund", "")}
<div class="box" style="margin-top:0"><h4>LOOKING BACK</h4>Both forms show that an action happened <b>before</b> the main verb.<br>
<span class="small"><i>I seem <b>to have forgotten</b>. · He admits to <b>having hidden</b>.</i></span></div>
{_h("1. PERFECT INFINITIVE: TO HAVE + PAST PARTICIPLE")}
{_tbl(["after", "example"], [
    ["<b>seem, appear</b>", "<i>You seem <b>to have lost</b> it.</i>"],
    ["<b>claim, pretend</b>", "<i>He claims <b>to have read</b> it.</i>"],
    ["<b>would like</b> (by a future time, or an unreal past)", "<i>I'd like <b>to have finished</b> by Friday.</i>"],
    ["adjectives: <b>happy, sorry, lucky</b>", "<i>I'm sorry <b>not to have told</b> you.</i>"]], "7.9pt")}
{_h("2. PERFECT GERUND: HAVING + PAST PARTICIPLE")}
{_tbl(["after", "example"], [
    ["<b>deny, admit (to), regret, remember</b>", "<i>I deny <b>having said</b> that.</i>"],
    ["prepositions: <b>after, for, of, about</b>", "<i>He apologized for <b>having arrived</b> late.</i>"],
    ["negative: <b>not having</b>", "<i>I regret <b>not having started</b> earlier.</i>"]], "7.9pt")}
<p class="small" style="margin:.8mm 0">With <i>deny, admit, regret, remember</i> the simple <b>-ing</b> form often means the same: <i>He denied saying it.</i> But <i>I regret <b>to say</b></i> is about now (formal bad news).</p>
{_dont([("I seem to forgot.", "I seem <b>to have forgotten</b>."), ("She denied to have done it.", "She denied <b>having done</b> it."), ("I regret to have not called.", "I regret <b>not having called</b>."), ("He claims having seen it.", "He claims <b>to have seen</b> it.")])}""",
    28, """<p>Ask which verb takes which form; make a two-column list with the student. In speech <i>to have</i> sounds like /təv/, which leads to the spelling mistake <i>to of</i>. Practice with track 14.2.</p>""")


def time_words(b):
    """B2 Unit 15: by / until, during / for / while, in time / on time."""
    b.page(f"""{b.sec("+", "Grammar reference: time words", "")}
<div class="box" style="margin-top:0"><h4>WHEN? HOW LONG?</h4>Choose the word by the question you are answering.<br>
<span class="small"><i>I'll call you <b>by</b> six. · I'll be here <b>until</b> six.</i></span></div>
{_h("1. BY AND UNTIL")}
{_tbl(["word", "meaning", "example"], [
    ["<b>by</b>", "at or before this time (one action)", "<i>Reply <b>by</b> Friday.</i>"],
    ["<b>until / till</b>", "continuing up to this time", "<i>I waited <b>until</b> noon.</i>"],
    ["<b>not … until</b>", "not before", "<i>She didn't call <b>until</b> Monday.</i>"],
    ["<b>by the time</b>", "+ clause", "<i><b>By the time</b> we arrived, it had closed.</i>"]], "7.9pt")}
{_h("2. FOR, DURING AND WHILE")}
{_tbl(["word", "followed by", "example"], [
    ["<b>for</b> (how long)", "a length of time", "<i>We queued <b>for</b> an hour.</i>"],
    ["<b>during</b> (when)", "a noun", "<i>He fell asleep <b>during</b> the film.</i>"],
    ["<b>while</b> (when)", "subject + verb, or -ing", "<i><b>While</b> we waited, we talked.</i>"]], "7.9pt")}
{_h("3. IN TIME AND ON TIME")}
{_tbl(["expression", "meaning", "example"], [
    ["<b>on time</b>", "at the planned time; punctual", "<i>The train left <b>on time</b>.</i>"],
    ["<b>in time</b> (for / to)", "early enough", "<i>We got there <b>in time</b> to eat.</i>"],
    ["<b>just in time</b>", "almost too late", "<i>You're <b>just in time</b>.</i>"]], "7.9pt")}
{_dont([("Send it until Monday.", "Send it <b>by</b> Monday."), ("I waited during two hours.", "I waited <b>for</b> two hours."), ("During I was there, it rained.", "<b>While</b> I was there, it rained."), ("The bus is never in time.", "The bus is never <b>on time</b>.")])}""",
    28, """<p>Draw a timeline: a single point before a deadline (<i>by</i>) and a line up to a point (<i>until</i>). Ask the student for one true sentence with each word. <i>For</i> is usually weak: /fə/. Practice with track 15.2.</p>""")


def inverted_conditionals(b):
    """B2 Unit 16: inverted conditionals (should, were, had) and alternatives to if."""
    b.page(f"""{b.sec("+", "Grammar reference: conditions without if", "")}
<div class="box" style="margin-top:0"><h4>INVERSION</h4>Leave out <b>if</b> and put the auxiliary first. It sounds more formal.<br>
<span class="small"><i><b>If you should</b> need help → <b>Should you</b> need help…</i></span></div>
{_h("1. INVERTED CONDITIONALS")}
{_tbl(["form", "use", "example"], [
    ["<b>Should</b> + subject + verb", "possible, less likely", "<i><b>Should</b> you move, call us.</i>"],
    ["<b>Were</b> + subject (+ to)", "imaginary present or future", "<i><b>Were</b> I to sell it, I'd lose money.</i>"],
    ["<b>Had</b> + subject + past participle", "unreal past", "<i><b>Had</b> I known, I'd have waited.</i>"],
    ["negative: <b>not</b> after the subject", "no contraction", "<i><b>Had we not</b> saved, we'd be in debt.</i>"]], "7.9pt")}
{_h("2. ALTERNATIVES TO IF")}
{_tbl(["word", "meaning", "example"], [
    ["<b>provided / providing (that)</b>", "only if", "<i>Fine, <b>provided</b> you pay.</i>"],
    ["<b>as long as</b>", "only if", "<i>Use it <b>as long as</b> you're careful.</i>"],
    ["<b>unless</b>", "if … not", "<i>Don't buy it <b>unless</b> you need it.</i>"],
    ["<b>supposing</b>", "imagine that", "<i><b>Supposing</b> you lost your job?</i>"],
    ["<b>otherwise</b>", "if not", "<i>Save now; <b>otherwise</b> you'll borrow.</i>"]], "7.9pt")}
{_dont([("If had I known, I'd go.", "<b>Had I known</b>, I'd have gone."), ("Hadn't we saved…", "<b>Had we not</b> saved…"), ("Unless you don't ask.", "<b>Unless</b> you ask."), ("Provided you will pay.", "<b>Provided</b> you pay.")])}""",
    28, """<p>Start from a normal <i>if</i> sentence and ask the student to move the auxiliary. Spoken English prefers <i>if</i>; inversion is common in formal emails and notices. Practice with track 16.2.</p>""")


def relative_adverbs_reduced(b):
    """B2 Unit 17: relative adverbs (where, when, why, whereby) and reduced relative clauses."""
    b.page(f"""{b.sec("+", "Grammar reference: relative adverbs and reduced relatives", "")}
<div class="box" style="margin-top:0"><h4>SAY MORE IN ONE SENTENCE</h4>A relative clause describes a noun. Sometimes we can make it shorter.<br>
<span class="small"><i>the man <b>who is selling</b> it → the man <b>selling</b> it</i></span></div>
{_h("1. RELATIVE ADVERBS")}
{_tbl(["word", "for", "example"], [
    ["<b>where</b>", "places", "<i>the room <b>where</b> we slept</i>"],
    ["<b>when</b>", "times", "<i>the year <b>when</b> we moved</i>"],
    ["<b>why</b>", "after <b>reason</b>", "<i>the reason <b>why</b> we stayed</i>"],
    ["<b>whereby</b> (formal)", "a system or agreement: by which", "<i>a plan <b>whereby</b> you pay monthly</i>"]], "7.9pt")}
{_h("2. REDUCED RELATIVES")}
{_tbl(["full clause", "reduced", "example"], [
    ["who / which + active verb", "<b>-ing</b>", "<i>students <b>arriving</b> late</i>"],
    ["which + be + participle", "<b>past participle</b>", "<i>the house <b>advertised</b> online</i>"],
    ["who + be + adjective", "<b>adjective</b>", "<i>tenants <b>unable</b> to pay</i>"],
    ["who + be + place", "<b>preposition</b>", "<i>the woman <b>at</b> the door</i>"]], "7.9pt")}
<p class="small" style="margin:.8mm 0">After <b>the</b> + time or reason, <i>when</i> and <i>why</i> are often left out: <i>the day we moved, the reason we stayed.</i></p>
{_dont([("the city where I live in", "the city <b>where I live</b>"), ("the reason because he left", "the reason <b>why</b> he left"), ("the man is standing there is…", "the man <b>standing</b> there is…"), ("a flat locating downtown", "a flat <b>located</b> downtown")])}""",
    28, """<p>Say a full clause and ask the student to cut it. Point out the choice between <i>-ing</i> (active) and past participle (passive). Practice with track 17.2.</p>""")


def emphatic_do(b):
    """B2 Unit 18: emphatic do / does / did and auxiliary emphasis."""
    b.page(f"""{b.sec("+", "Grammar reference: emphatic do, does, did", "")}
<div class="box" style="margin-top:0"><h4>ADDING FORCE</h4>Use <b>do, does, did</b> + base verb in a positive sentence to insist, contradict or show feeling. Stress it.<br>
<span class="small"><i>You didn't call. → I <b>DID</b> call!</i></span></div>
{_h("1. FORM")}
{_tbl(["tense", "form", "example"], [
    ["present", "<b>do / does</b> + base verb", "<i>She <b>does</b> know.</i>"],
    ["past", "<b>did</b> + base verb", "<i>I <b>did</b> lock it.</i>"],
    ["imperative (warm)", "<b>do</b> + base verb", "<i><b>Do</b> come in!</i>"],
    ["be, have got, modals", "stress the auxiliary itself", "<i>I <b>AM</b> listening. · We <b>HAVE</b> paid.</i>"]], "7.9pt")}
{_h("2. WHY WE USE IT")}
{_tbl(["use", "example"], [
    ["contradict", "<i>\"You don't care.\" \"I <b>do</b> care.\"</i>"],
    ["contrast", "<i>I can't cook, but I <b>do</b> wash up.</i>"],
    ["strong feeling", "<i>I <b>do</b> love this street.</i>"]], "7.9pt")}
{_dont([("I did saw it.", "I <b>did see</b> it."), ("He does works hard.", "He <b>does work</b> hard."), ("I do can swim.", "I <b>CAN</b> swim."), ("Did come in!", "<b>Do</b> come in!")])}""",
    28, """<p>Make a false statement about the student (<i>You never study</i>) and let them correct it with stress. Practice with track 18.2.</p>""")


def advanced_comparisons(b):
    """B2 Unit 19: advanced comparisons (modifiers, nowhere near, nothing like, the..., the...)."""
    b.page(f"""{b.sec("+", "Grammar reference: advanced comparisons", "")}
<div class="box" style="margin-top:0"><h4>HOW BIG IS THE DIFFERENCE?</h4>Add a word before the comparison to show its size.<br>
<span class="small"><i>It's quieter. → It's <b>considerably</b> quieter.</i></span></div>
{_h("1. BIG AND SMALL DIFFERENCES")}
{_tbl(["difference", "words", "example"], [
    ["big", "<b>far, much, considerably, a great deal</b>", "<i>It's <b>a great deal</b> bigger.</i>"],
    ["small", "<b>slightly, a little, a bit</b>", "<i>It's <b>slightly</b> colder.</i>"],
    ["big (not equal)", "<b>nowhere near as … as</b>", "<i>It's <b>nowhere near as</b> big <b>as</b> that.</i>"],
    ["completely different", "<b>nothing like</b> (+ noun)", "<i>It's <b>nothing like</b> home.</i>"],
    ["equal", "<b>every bit as … as</b>", "<i><b>Every bit as</b> good <b>as</b> hers.</i>"]], "7.9pt")}
{_h("2. OTHER PATTERNS")}
{_tbl(["pattern", "example"], [
    ["<b>by far</b> + superlative", "<i><b>By far the</b> best.</i>"],
    ["<b>twice / three times as … as</b>", "<i><b>Twice as</b> big <b>as</b> mine.</i>"],
    ["<b>the</b> + comparative, <b>the</b> + comparative", "<i><b>The more</b>, <b>the better</b>.</i>"]], "7.9pt")}
{_dont([("It's more cheaper.", "It's <b>much cheaper</b>."), ("It's very bigger.", "It's <b>much bigger</b>."), ("The more I read, more I learn.", "The more I read, <b>the</b> more I learn."), ("nowhere near as big than", "nowhere near as big <b>as</b>")])}""",
    28, """<p>Give two things and ask the student to compare them three times, with a bigger or smaller difference each time. Practice with track 19.2.</p>""")


def comment_adverbs(b):
    """B2 Unit 21: comment adverbs and attitude markers."""
    b.page(f"""{b.sec("+", "Grammar reference: comment adverbs", "")}
<div class="box" style="margin-top:0"><h4>SHOW WHAT YOU THINK</h4>A comment adverb tells us the speaker's <b>attitude</b> to the whole sentence, not how an action happens.<br>
<span class="small"><i>He spoke <b>frankly</b>.</i> (how he spoke) · <i><b>Frankly</b>, he's wrong.</i> (my honest opinion)</span></div>
{_h("1. WHAT THEY MEAN")}
{_tbl(["attitude", "words", "example"], [
    ["I heard or read it", "<b>apparently, supposedly</b>", "<i><b>Apparently</b>, it starts in May.</i>"],
    ["I'm being honest", "<b>frankly, honestly, to be honest</b>", "<i><b>Frankly</b>, I don't care.</i>"],
    ["I accept the other side", "<b>admittedly, granted</b>", "<i><b>Admittedly</b>, it's noisy.</i>"],
    ["it's clear to me", "<b>clearly, obviously</b>", "<i><b>Obviously</b>, we need a vote.</i>"],
    ["I suppose so", "<b>presumably</b>", "<i><b>Presumably</b>, someone will pay.</i>"],
    ["my feeling", "<b>surprisingly, unfortunately, hopefully</b>", "<i><b>Surprisingly</b>, she agreed.</i>"],
    ["the real truth", "<b>actually, in fact</b>", "<i>I <b>actually</b> like it.</i>"],
    ["only my view", "<b>personally, as far as I'm concerned</b>", "<i><b>Personally</b>, I'd say no.</i>"]], "7.7pt")}
{_h("2. POSITION")}
{_tbl(["position", "example"], [
    ["start + comma", "<i><b>Admittedly</b>, I haven't asked.</i>"],
    ["before the main verb", "<i>She <b>apparently</b> knows.</i>"],
    ["after <i>be</i> or first auxiliary", "<i>It's <b>clearly</b> unfair. · They've <b>obviously</b> left.</i>"],
    ["end + comma", "<i>It's a good idea, <b>actually</b>.</i>"]], "7.7pt")}
{_dont([("Actually I live in Rio. (= now)", "<b>Currently</b>, I live in Rio."), ("Of course, you're wrong!", "<b>Actually</b>, I'm not sure that's right."), ("For me, I think it's bad.", "<b>Personally</b>, I think it's bad."), ("Apparently he is tall (I can see him).", "<b>Clearly</b>, he's tall.")])}""",
    28, """<p><i>Actually</i> never means <i>now</i>. Give any opinion and ask the student to react starting with three different adverbs. Practice with track 21.2.</p>""")


def nominalization(b):
    """B2 Unit 22: nominalization and word formation for formal register."""
    b.page(f"""{b.sec("+", "Grammar reference: nominalization", "")}
<div class="box" style="margin-top:0"><h4>FROM ACTIONS TO THINGS</h4>Formal writing often turns a verb or adjective into a <b>noun</b>. It sounds more objective and packs more information into one sentence.<br>
<span class="small"><i>The members <b>decided</b> quickly. → The members' <b>decision</b> was quick.</i></span></div>
{_h("1. NOUN ENDINGS")}
{_tbl(["ending", "verb or adjective", "noun"], [
    ["<b>-tion / -sion</b>", "elect · participate · decide", "<i>election · participation · decision</i>"],
    ["<b>-ment</b>", "improve · announce · agree", "<i>improvement · announcement · agreement</i>"],
    ["<b>-ance / -ence</b>", "attend · important · absent", "<i>attendance · importance · absence</i>"],
    ["<b>-al</b>", "propose · approve", "<i>proposal · approval</i>"],
    ["<b>-ity / -ness</b>", "secure · able · fair", "<i>security · ability · fairness</i>"],
    ["no change", "vote · increase · support · debate", "<i>a vote · an increase · support · a debate</i>"]], "7.8pt")}
{_h("2. HOW THE SENTENCE CHANGES")}
{_tbl(["spoken", "formal"], [
    ["Prices <b>rose</b>, so people complained.", "<i>The <b>rise</b> in prices led to complaints.</i>"],
    ["We <b>will announce</b> the result on Monday.", "<i>The <b>announcement</b> of the result will be on Monday.</i>"],
    ["He <b>refused</b>. That surprised us.", "<i>His <b>refusal</b> surprised us.</i>"],
    ["The street is <b>safe</b>. That matters.", "<i>The <b>safety</b> of the street matters.</i>"]], "7.8pt")}
{_dont([("the decide", "the <b>decision</b>"), ("an increase of prices", "an increase <b>in</b> prices"), ("do a decision", "<b>make</b> a decision"), ("the participation on the vote", "participation <b>in</b> the vote")])}""",
    28, """<p>Say a simple spoken sentence and ask the student to make it formal with a noun. Point out that too much nominalization makes writing heavy. Practice with track 22.2.</p>""")


def headlines_be_to(b):
    """B2 Unit 23: headline English and be to + infinitive."""
    b.page(f"""{b.sec("+", "Grammar reference: headlines and be to", "")}
<div class="box" style="margin-top:0"><h4>NEWS ENGLISH</h4>Headlines are short: they drop small words and change tenses. News reports often use <b>be to</b> + base verb for official plans.<br>
<span class="small"><i>MAYOR TO OPEN PARK → The mayor <b>is to open</b> the park.</i></span></div>
{_h("1. HEADLINE RULES")}
{_tbl(["rule", "headline", "full sentence"], [
    ["no <i>a, an, the</i>", "<i>BAKER WINS PRIZE</i>", "<i><b>A</b> baker has won <b>a</b> prize.</i>"],
    ["present = recent past", "<i>FIRE CLOSES SCHOOL</i>", "<i>A fire <b>has closed</b> a school.</i>"],
    ["<b>to</b> + verb = future", "<i>CITY TO CUT FEES</i>", "<i>The city <b>is going to cut</b> fees.</i>"],
    ["no <i>be</i> in the passive", "<i>THREE ARRESTED</i>", "<i>Three people <b>have been</b> arrested.</i>"],
    ["<b>-ing</b> = happening now", "<i>PRICES RISING</i>", "<i>Prices <b>are</b> rising.</i>"]], "7.8pt")}
{_h("2. BE TO + BASE VERB")}
{_tbl(["form", "example"], [
    ["official plan", "<i>Residents <b>are to vote</b> on Saturday.</i>"],
    ["passive", "<i>The result <b>is to be announced</b> at eight.</i>"],
    ["negative", "<i>The fee <b>is not to rise</b> this year.</i>"],
    ["past plan", "<i>She <b>was to speak</b>, but she was ill.</i>"]], "7.8pt")}
{_h("3. SHORT HEADLINE WORDS")}
<p class="small" style="margin:.4mm 0"><b>ban</b> = forbid · <b>back</b> = support · <b>bid</b> = attempt · <b>axe</b> = cut · <b>row</b> = argument · <b>vow</b> = promise</p>
{_dont([("The mayor is to visits.", "The mayor is to <b>visit</b>."), ("The result is to announce.", "The result is to <b>be announced</b>."), ("I am to the gym later. (my own plan)", "I<b>'m going to</b> the gym later.")])}""",
    28, """<p><i>Be to</i> is formal: news and instructions, not everyday plans. Write a headline on the spot and ask the student to say the full sentence. Practice with track 23.2.</p>""")


def unreal_past(b):
    """B2 Unit 24: unreal past - as if / as though, suppose, what if."""
    b.page(f"""{b.sec("+", "Grammar reference: as if, suppose, what if", "")}
<div class="box" style="margin-top:0"><h4>PAST FORM, NOT PAST TIME</h4>To imagine something that is <b>not true</b> or not likely, we move the verb one step back.<br>
<span class="small"><i>He talks as if he <b>knew</b> everything.</i> (now, but he doesn't)</span></div>
{_h("1. AS IF / AS THOUGH")}
{_tbl(["meaning", "form", "example"], [
    ["probably true", "present", "<i>It looks <b>as if</b> it<b>'s</b> going to rain.</i>"],
    ["not true now", "past simple / <b>were</b>", "<i>She acts <b>as though</b> she <b>were</b> the mayor.</i>"],
    ["not true before", "past perfect", "<i>He looked <b>as if</b> he <b>had seen</b> a ghost.</i>"]], "7.9pt")}
{_h("2. SUPPOSE, SUPPOSING, WHAT IF")}
{_tbl(["time", "form", "example"], [
    ["possible future", "present or past", "<i><b>What if</b> she <b>finds</b> out?</i>"],
    ["imaginary now / future", "past simple", "<i><b>Suppose</b> you <b>found</b> a wallet. <b>Would</b> you keep it?</i>"],
    ["imaginary past", "past perfect", "<i><b>Supposing</b> he <b>had lied</b>, what would you have done?</i>"]], "7.9pt")}
{_h("3. ALSO")}
<p class="small" style="margin:.4mm 0"><i>It's time we <b>left</b>.</i> · <i>I'd rather you <b>didn't</b> tell anyone.</i></p>
{_dont([("He talks like if he knew.", "He talks <b>as if</b> he knew."), ("Suppose you would win.", "Suppose you <b>won</b>."), ("I'd rather you don't say.", "I'd rather you <b>didn't</b> say."), ("It's time we go.", "It's time we <b>went</b>.")])}""",
    28, """<p>Compare <i>What if she finds out?</i> (possible) with <i>What if she found out?</i> (less likely). Start a dilemma and ask the student to answer with <i>would</i>. Practice with track 24.2.</p>""")


def relative_quantifiers(b):
    """B2 Unit 25: relative clauses with quantifiers."""
    b.page(f"""{b.sec("+", "Grammar reference: some of whom, all of which", "")}
<div class="box" style="margin-top:0"><h4>TWO SENTENCES IN ONE</h4>To say <b>how many</b> of a group, put a quantifier + <b>of</b> + <b>whom</b> (people) or <b>which</b> (things).<br>
<span class="small"><i>I asked three neighbors. None of them saw anything. → I asked three neighbors, <b>none of whom</b> saw anything.</i></span></div>
{_h("1. FORM")}
{_tbl(["quantifier", "people", "things"], [
    ["all", "<i>all of whom</i>", "<i>all of which</i>"],
    ["most / many", "<i>most of whom</i>", "<i>many of which</i>"],
    ["some / a few", "<i>some of whom</i>", "<i>a few of which</i>"],
    ["none", "<i>none of whom</i>", "<i>none of which</i>"],
    ["two options", "<i>both / neither of whom</i>", "<i>both / neither of which</i>"],
    ["numbers, fractions", "<i>two of whom · half of whom</i>", "<i>one of which</i>"]], "7.8pt")}
{_h("2. RULES")}
{_tbl(["rule", "example"], [
    ["a comma before the clause", "<i>We have five rules<b>,</b> two of which are new.</i>"],
    ["<b>not</b> <i>them</i> or <i>that</i>", "<i>… , two of <b>which</b> …</i>"],
    ["formal: <i>the</i> + noun + <i>of which</i>", "<i>a law, <b>the aim of which</b> is safety</i>"]], "7.8pt")}
{_dont([("I have two brothers, both of them are lawyers.", "I have two brothers, <b>both of whom</b> are lawyers."), ("three bikes, one of that was new", "three bikes, <b>one of which</b> was new"), ("many people, most of who agreed", "many people, <b>most of whom</b> agreed")])}""",
    28, """<p>Ask about groups the student knows (classes, relatives, apps) and let them add a clause: <i>I have four colleagues, one of whom…</i>. Practice with track 25.2.</p>""")


def adjective_noun_patterns(b):
    """B2 Unit 26: patterns after adjectives and nouns."""
    b.page(f"""{b.sec("+", "Grammar reference: worth watching, no point in", "")}
<div class="box" style="margin-top:0"><h4>WHAT COMES NEXT?</h4>Some adjectives and nouns are followed by <b>-ing</b>, others by <b>to</b> + verb or a preposition. Learn them as a unit.<br>
<span class="small"><i>It's <b>worth watching</b>. · We had the <b>chance to see</b> it. · There's <b>no point in arguing</b>.</i></span></div>
{_h("1. + -ING")}
{_tbl(["pattern", "example"], [
    ["<b>worth</b> + -ing", "<i>The last episode is <b>worth seeing</b>.</i>"],
    ["<b>no point (in)</b> + -ing", "<i>There's <b>no point in waiting</b>.</i>"],
    ["<b>no use / no good</b> + -ing", "<i>It's <b>no use complaining</b>.</i>"],
    ["<b>difficulty / trouble</b> + -ing", "<i>I have <b>trouble following</b> the plot.</i>"],
    ["<b>busy</b> + -ing", "<i>She's <b>busy cooking</b>.</i>"]], "7.8pt")}
{_h("2. + TO + VERB")}
{_tbl(["pattern", "example"], [
    ["noun: <b>chance, decision, ability, attempt</b>", "<i>a <b>chance to choose</b></i>"],
    ["adjective: <b>likely, able, willing, bound</b>", "<i>He's <b>likely to fall</b> asleep.</i>"],
    ["<b>easy / hard / impossible</b>", "<i>It's <b>hard to stop</b> watching.</i>"]], "7.8pt")}
{_h("3. + PREPOSITION + -ING")}
<p class="small" style="margin:.4mm 0"><i><b>interested in</b> watching · <b>tired of</b> hearing · <b>keen on</b> trying · the <b>idea of</b> paying</i></p>
{_dont([("It's worth to watch.", "It's worth <b>watching</b>."), ("It's worth it watching.", "It's <b>worth watching</b>."), ("There's no point to argue.", "There's no point <b>in arguing</b>."), ("I had the chance of to go.", "I had the chance <b>to go</b>.")])}""",
    28, """<p>Name a show, a film or an app and ask the student to react with <i>worth</i>, <i>no point</i> and <i>likely</i>. Practice with track 26.2.</p>""")


def plot_present_tenses(b):
    """B2 Unit 27: present tenses for plots and reviews (historic present)."""
    b.page(f"""{b.sec("+", "Grammar reference: telling a plot", "")}
<div class="box" style="margin-top:0"><h4>STORIES IN THE PRESENT</h4>We tell the <b>plot</b> of a film or book in the <b>present</b>, as if it were happening now. Use the past for facts about <b>making</b> it and about <b>your visit</b>.<br>
<span class="small"><i>A woman <b>finds</b> a ticket.</i> (plot) · <i>They <b>shot</b> it in winter. I <b>saw</b> it on Friday.</i> (real past)</span></div>
{_h("1. WHICH PRESENT?")}
{_tbl(["tense", "use in a plot", "example"], [
    ["<b>present simple</b>", "the main events", "<i>He <b>opens</b> the door and <b>leaves</b>.</i>"],
    ["<b>present continuous</b>", "the scene in progress", "<i>When it starts, she <b>is waiting</b> for a ferry.</i>"],
    ["<b>present perfect</b>", "before that moment", "<i>She <b>has lost</b> her job.</i>"],
    ["<b>will / going to</b>", "what comes later", "<i>He doesn't know it <b>will</b> change everything.</i>"]], "7.8pt")}
{_h("2. REVIEW LANGUAGE")}
{_tbl(["purpose", "example"], [
    ["set the scene", "<i>The film <b>is set in</b> a small port.</i>"],
    ["the story", "<i>It <b>tells the story of</b> a night clerk.</i>"],
    ["the cast", "<i>She <b>is played by</b> a newcomer. · He <b>plays</b> the captain.</i>"],
    ["opinion", "<i>What <b>works</b> is the music; what doesn't is the ending.</i>"]], "7.8pt")}
{_dont([("The film passes in Rio.", "The film <b>takes place</b> / <b>is set</b> in Rio."), ("He is the actor who makes the captain.", "He <b>plays</b> the captain."), ("In the end she was going home. (plot)", "In the end she <b>goes</b> home."), ("The history of the film is good.", "The <b>story / plot</b> is good.")])}""",
    28, """<p>Ask for the plot of any film in five present-tense sentences, without giving away the ending. Practice with track 27.2.</p>""")


def formal_markers(b):
    """B2 Unit 28: formal discourse markers."""
    b.page(f"""{b.sec("+", "Grammar reference: formal linkers", "")}
<div class="box" style="margin-top:0"><h4>JOINING IDEAS IN FORMAL ENGLISH</h4>Linkers show how one idea connects to the next. In essays and reports they replace <i>also, but</i> and <i>so</i>.<br>
<span class="small"><i>It's cheap, but it's slow. → It is cheap. <b>Nevertheless</b>, it is slow.</i></span></div>
{_h("1. WHAT THEY DO")}
{_tbl(["job", "formal", "everyday"], [
    ["add", "<b>furthermore, moreover, in addition</b>", "also, and"],
    ["contrast", "<b>nevertheless, however, nonetheless</b>", "but, still"],
    ["result", "<b>consequently, therefore, as a result</b>", "so"],
    ["concede", "<b>although, despite, in spite of</b>", "even though"],
    ["compare", "<b>whereas, while</b>", "but"],
    ["sum up", "<b>in conclusion, overall</b>", "so, anyway"]], "7.8pt")}
{_h("2. PUNCTUATION AND GRAMMAR")}
{_tbl(["type", "example"], [
    ["new sentence + comma", "<i>Sales fell. <b>Consequently,</b> the shop closed.</i>"],
    ["joins two clauses", "<i><b>Although</b> it rained, we walked.</i>"],
    ["+ noun or -ing", "<i><b>Despite</b> the rain, we walked. · <b>Despite</b> being tired…</i>"],
    ["<b>In addition to</b> + -ing", "<i><b>In addition to</b> teaching, he writes.</i>"]], "7.8pt")}
{_dont([("Despite of the rain…", "<b>Despite</b> the rain…"), ("Despite it was late…", "<b>Although</b> it was late…"), ("Although it's cheap, but it's slow.", "<b>Although</b> it's cheap, it's slow."), ("In other hand…", "<b>On the other hand</b>…")])}""",
    28, """<p>Give two short sentences and ask the student to join them in three ways: addition, contrast, result. Practice with track 28.2.</p>""")


def spoken_grammar(b):
    """B2 Unit 29: fronting, tails and vague language in spoken English."""
    b.page(f"""{b.sec("+", "Grammar reference: the way people talk", "")}
<div class="box" style="margin-top:0"><h4>SPOKEN, NOT WRITTEN</h4>In friendly conversation speakers move words around and add bits at the end. It is correct in speech, but <b>not</b> in a formal email or essay.<br>
<span class="small"><i>This view is great. → <b>Great view, this.</b></i></span></div>
{_h("1. PATTERNS")}
{_tbl(["pattern", "what happens", "example"], [
    ["<b>fronting</b>", "the important part goes first", "<i><b>That film</b>, I loved. · <b>Crazy</b>, that was.</i>"],
    ["<b>heads</b>", "name the topic, then comment", "<i><b>My neighbor</b>, he never sleeps.</i>"],
    ["<b>tails</b>", "add the subject at the end", "<i>He's funny, <b>your friend</b>. · It's hot, <b>this is</b>.</i>"],
    ["<b>ellipsis</b>", "drop easy words", "<i>Nice place. · Want one? · Been there.</i>"]], "7.8pt")}
{_h("2. VAGUE LANGUAGE")}
{_tbl(["words", "meaning", "example"], [
    ["<b>kind of / sort of</b>", "more or less", "<i>I'm <b>kind of</b> tired.</i>"],
    ["<b>-ish</b>", "approximately", "<i>Come at eight<b>ish</b>.</i>"],
    ["<b>or so</b>", "about that number", "<i>Twenty minutes <b>or so</b>.</i>"],
    ["<b>stuff / and things</b>", "other similar things", "<i>Shoes <b>and stuff</b>.</i>"]], "7.8pt")}
{_dont([("(in an essay) Great idea, this.", "This is a great idea."), ("I have a stuff to do.", "I have <b>some stuff</b> to do."), ("It's funny, he.", "It's funny, <b>that</b>. / He's funny, <b>he is</b>."), ("I'm kind of like very tired.", "I'm <b>kind of</b> tired.")])}""",
    28, """<p>Say a neutral sentence and ask the student to make it sound spoken. Point out that a little is natural, a lot sounds odd. Practice with track 29.2.</p>""")


def seem_appear_look(b):
    """B2 Unit 31: seem / appear (+ perfect infinitive), look as if."""
    b.page(f"""{b.sec("+", "Grammar reference: seem, appear, look", "")}
<div class="box" style="margin-top:0"><h4>SAYING HOW THINGS LOOK</h4>We use <b>seem, appear</b> and <b>look</b> when we are judging from what we see or hear and are not completely sure.<br>
<span class="small"><i>He is bored. → He <b>seems to be</b> bored.</i></span></div>
{_h("1. SEEM AND APPEAR + INFINITIVE")}
{_tbl(["time", "form", "example"], [
    ["now", "<b>to</b> + verb", "<i>She seems <b>to know</b> him.</i>"],
    ["in progress", "<b>to be</b> + -ing", "<i>They appear <b>to be waiting</b>.</i>"],
    ["before now", "<b>to have</b> + past participle", "<i>He appears <b>to have left</b>.</i>"],
    ["activity before now", "<b>to have been</b> + -ing", "<i>You seem <b>to have been crying</b>.</i>"],
    ["negative", "<b>don't seem to</b> / <b>seem not to</b>", "<i>He doesn't seem <b>to have noticed</b>.</i>"]], "7.8pt")}
{_h("2. LOOK, AS IF AND IT")}
{_tbl(["pattern", "example"], [
    ["<b>look</b> + adjective", "<i>You look tired.</i>"],
    ["<b>look like</b> + noun", "<i>He looks like a tourist.</i>"],
    ["<b>look as if / as though</b> + clause", "<i>You look as if you haven't slept.</i>"],
    ["<b>It seems / appears that</b> + clause", "<i>It appears that the bus has left.</i>"]], "7.8pt")}
<div class="box sand"><h4>SEEM OR APPEAR?</h4><b>appear</b> is a little more formal and more about what we can observe. <b>seem</b> also works with an adjective or noun alone: <i>It seems a good idea.</i></div>
{_dont([("He seems that he is tired.", "He <b>seems to be</b> tired."), ("She looks like tired.", "She <b>looks tired</b>."), ("He appears to left.", "He appears <b>to have left</b>.")])}""",
    28, """<p>Make a face or change your posture on camera. The student makes one sentence with seem, one with a perfect infinitive and one with look as if. Then drill with track 31.2.</p>""")


def but_for_conditionals(b):
    """B2 Unit 32: if it weren't for / but for; conditionals review."""
    b.page(f"""{b.sec("+", "Grammar reference: if it weren't for, but for", "")}
<div class="box" style="margin-top:0"><h4>THE ONE THING THAT CHANGES EVERYTHING</h4>We use these phrases to name the only thing that stops, or stopped, a different result.<br>
<span class="small"><i>The heat stops me. → <b>If it weren't for</b> the heat, I'd run.</i></span></div>
{_h("1. NEW FORMS")}
{_tbl(["time", "form", "example"], [
    ["present", "<b>if it weren't for</b> + noun, <b>would</b> + verb", "<i><b>If it weren't for</b> my job, I'd travel.</i>"],
    ["past", "<b>if it hadn't been for</b> + noun, <b>would have</b> + past participle", "<i><b>If it hadn't been for</b> her, I'd have given up.</i>"],
    ["either (more formal)", "<b>but for</b> + noun", "<i><b>But for</b> the rain, we'd have gone.</i>"]], "7.8pt")}
{_h("2. CONDITIONALS YOU ALREADY KNOW")}
{_tbl(["meaning", "if clause", "main clause", "example"], [
    ["unreal now", "past simple", "would + verb", "<i>If I slept more, I'd feel better.</i>"],
    ["unreal past", "past perfect", "would have + p.p.", "<i>If I'd rested, I wouldn't have fallen.</i>"],
    ["past → now", "past perfect", "would + verb", "<i>If I'd rested, I wouldn't be limping.</i>"],
    ["now → past", "past simple", "would have + p.p.", "<i>If I were careful, I'd have stopped.</i>"]], "7.8pt")}
{_dont([("If it wouldn't be for you…", "<b>If it weren't for</b> you…"), ("But for I was tired…", "<b>But for</b> my tiredness…"), ("If I would have known…", "<b>If I had known</b>…")])}""",
    28, """<p>Ask: What would your life be like but for one person, job or decision? Then drill with track 32.2.</p>""")


def negative_inversion(b):
    """B2 Unit 33: inversion after negative and limiting adverbials."""
    b.page(f"""{b.sec("+", "Grammar reference: inversion for emphasis", "")}
<div class="box" style="margin-top:0"><h4>WHAT CHANGES</h4>When a negative or limiting expression <b>starts</b> the sentence, the word order after it is like a <b>question</b>. It sounds emphatic and fairly formal.<br>
<span class="small"><i>I have never been so tired. → <b>Never have I been</b> so tired.</i></span></div>
{_h("1. NEVER, RARELY, SELDOM, UNDER NO CIRCUMSTANCES")}
{_tbl(["normal order", "with inversion"], [
    ["I <b>have never</b> seen it.", "<i><b>Never have I</b> seen it.</i>"],
    ["We <b>rarely think</b> about it.", "<i><b>Rarely do we</b> think about it.</i>"],
    ["He <b>seldom complained</b>.", "<i><b>Seldom did he</b> complain.</i>"],
    ["You <b>should not</b> open it.", "<i><b>Under no circumstances should you</b> open it.</i>"]], "7.8pt")}
{_h("2. TWO-PART AND DELAYED PATTERNS")}
{_tbl(["pattern", "example"], [
    ["<b>Not only</b> + inversion, <b>but</b> … <b>also</b>", "<i>Not only is it cheap, but it is also safe.</i>"],
    ["<b>No sooner</b> had … <b>than</b>", "<i>No sooner had I sat down than the phone rang.</i>"],
    ["<b>Hardly</b> had … <b>when</b>", "<i>Hardly had we left when it rained.</i>"],
    ["<b>Only then / Only now</b> + inversion", "<i>Only then did I understand.</i>"],
    ["<b>Only when / Not until</b> + clause, inversion in the <b>second</b> part", "<i>Not until I retired <b>did I sleep</b> well.</i>"]], "7.8pt")}
<div class="box sand"><h4>WHEN TO USE IT</h4>In speeches, articles and stories. In everyday conversation, normal order is more natural: <i>I've never seen anything like it.</i></div>
{_dont([("Never I have seen it.", "Never <b>have I</b> seen it."), ("No sooner I arrived than he left.", "No sooner <b>had I arrived</b> than he left."), ("Not until did I retire I slept well.", "Not until I retired <b>did I sleep</b> well.")])}""",
    28, """<p>Say a normal sentence; the student restarts it with Never, Rarely or Not only. Then drill with track 33.2.</p>""")


def purpose_clauses(b):
    """B2 Unit 34: purpose clauses (so that, so as to, in order not to)."""
    b.page(f"""{b.sec("+", "Grammar reference: saying why", "")}
<div class="box" style="margin-top:0"><h4>PURPOSE</h4>These forms answer the question <b>What for?</b><br>
<span class="small"><i>Why do you stretch? → <b>So that</b> I don't get hurt.</i></span></div>
{_h("1. SAME SUBJECT: INFINITIVE")}
{_tbl(["form", "note", "example"], [
    ["<b>to</b> + verb", "the most common", "<i>I joined <b>to get</b> fit.</i>"],
    ["<b>in order to / so as to</b> + verb", "more formal", "<i>We warm up <b>in order to</b> avoid injuries.</i>"],
    ["<b>in order not to / so as not to</b>", "negative (not just <i>not to</i>)", "<i>Start light <b>so as not to</b> strain your back.</i>"]], "7.8pt")}
{_h("2. SO THAT + SUBJECT + VERB")}
{_tbl(["time", "form", "example"], [
    ["present / future", "<b>so that</b> + can / will / present", "<i>Rest <b>so that</b> your muscles <b>can</b> recover.</i>"],
    ["past", "<b>so that</b> + could / would", "<i>I wrote it down <b>so that</b> I <b>wouldn't</b> forget.</i>"],
    ["new subject", "use <b>so that</b>", "<i>Speak up <b>so that</b> everyone can hear.</i>"]], "7.8pt")}
{_h("3. ALSO USEFUL")}
{_tbl(["form", "use", "example"], [
    ["<b>for</b> + -ing", "what a thing is used for", "<i>a machine <b>for rowing</b></i>"],
    ["<b>for</b> + noun", "what you want", "<i>I went <b>for</b> a swim.</i>"],
    ["<b>in case</b> + present", "be ready for something possible", "<i>Take water <b>in case</b> you get thirsty.</i>"]], "7.8pt")}
{_dont([("I came for to train.", "I came <b>to train</b>."), ("I joined for losing weight.", "I joined <b>to lose</b> weight."), ("I left early for not be late.", "I left early <b>so as not to</b> be late.")])}""",
    28, """<p>Ask What for? about three objects near the student. Then drill with track 34.2.</p>""")


def apologies_past_modals(b):
    """B1 Unit 46 (2026-12): must have / should have / could have inside the apologies unit (moved into the B1 base), with a short sorry / apologize review."""
    b.page(f"""{b.sec("+", "Grammar reference: I should have…, you must have…", "")}
<div class="box" style="margin-top:0"><h4>LOOKING BACK AT THE PAST</h4>Modal + <b>have</b> + <b>past participle</b> talks about the <b>past</b>. We use it to <b>regret</b> or <b>criticize</b> what happened, to talk about a <b>lost chance</b>, and to <b>guess</b> what happened.<br>
<span class="small"><i>I'm so sorry. I <b>should have called</b> you.</i> (a regret) · <i>You <b>must have been</b> worried.</i> (a guess)</span></div>
{_h("1. REGRET, CRITICISM AND LOST CHANCES")}
{_tbl(["modal + have + past participle", "meaning", "example"], [
    ["<b>should have</b> done", "it was a good idea, but we didn't do it", "<i>I <b>should have taken</b> the subway.</i>"],
    ["<b>shouldn't have</b> done", "it was a bad idea, but we did it", "<i>I <b>shouldn't have eaten</b> your sandwich.</i>"],
    ["<b>could have</b> done", "it was possible, but we didn't do it", "<i>I <b>could have sent</b> you a message.</i>"]], "8.2pt")}
{_h("2. GUESSING ABOUT THE PAST")}
{_tbl(["modal + have + past participle", "how sure?", "example"], [
    ["<b>must have</b> done", "almost sure it happened", "<i>The driver <b>must have gone</b> to the wrong street.</i>"],
    ["<b>might have</b> done", "maybe, perhaps", "<i>He <b>might have read</b> the address wrong.</i>"],
    ["<b>can't have</b> done", "almost sure it didn't happen", "<i>He <b>can't have rung</b> the bell. I was home all day.</i>"]], "8.2pt")}
{_h("3. REMEMBER: SORRY AND APOLOGIZE")}
<p class="small" style="margin:.5mm 0"><b>sorry about</b> + noun · <b>sorry for</b> + -ing · <b>sorry to</b> + base form (now) · <b>apologize (to</b> somebody) <b>for</b> + noun / -ing · promises: <b>I'll / It won't</b> + base form.<br>
<b>Pronunciation:</b> <i>should've</i> /ˈʃʊdəv/, <i>could've</i> /ˈkʊdəv/, <i>must've</i> /ˈmʌstəv/. Write <i>have</i>, never <i>of</i>.</p>
{_dont([("I should called you.", "I should <b>have called</b> you."), ("I should of called.", "I should <b>have</b> called."), ("You must waited a long time.", "You must <b>have waited</b> a long time."), ("I apologize you.", "I apologize <b>to</b> you."), ("Sorry for to be late.", "Sorry <b>for being</b> late.")])}""",
    30, """<p>Portuguese builds these with an infinitive (<i>deveria ter ligado</i>), so Brazilians drop <i>have</i> or write <i>of</i>. Insist on <i>have</i> + past participle. Start from the four scenes on page 2: <i>What should Danny have done? What could he have done on the bus? What must the driver have done?</i> Section 3 is a quick review: check it in one minute.</p>""")


def reported_questions_verbs(b):
    """B1 Unit 48 (2026-12): reported questions and requests + reporting verbs (moved into the B1 base)."""
    b.page(f"""{b.sec("+", "Grammar reference: asked, told, advised, warned", "")}
<div class="box" style="margin-top:0"><h4>REPORTING WHAT PEOPLE SAY</h4>A reported question is <b>not a question</b> any more: use <b>subject + verb</b>, no <i>do / does / did</i>, no question mark. After a past verb, the tense usually moves back (Unit 22).</div>
{_h("1. QUESTIONS AND REQUESTS")}
{_tbl(["direct speech", "reported", "structure"], [
    ["<i>\"Do you want to go alone?\"</i>", "<i>He asked <b>if I wanted</b> to go alone.</i>", "yes / no → <b>if / whether</b>"],
    ["<i>\"What do you really want?\"</i>", "<i>He asked me <b>what I really wanted</b>.</i>", "wh- word + subject + verb"],
    ["<i>\"Please tell me how you feel.\"</i>", "<i>She <b>asked him to tell</b> her how he felt.</i>", "<b>ask</b> + person + <b>to</b>"],
    ["<i>\"Don't pretend you're happy.\"</i>", "<i>She <b>told him not to pretend</b>.</i>", "<b>tell</b> + person + <b>not to</b>"]], "8.1pt")}
{_h("2. REPORTING VERBS: HOW OR WHY SOMEONE SAID IT")}
{_tbl(["pattern", "verbs", "example"], [
    ["verb + <b>to</b>", "agree · offer · promise · refuse", "<i>She <b>promised to call</b> often.</i>"],
    ["verb + <b>person + (not) to</b>", "advise · encourage · remind · warn", "<i>Jo <b>advised her to go</b>. · He <b>warned me not to</b> wait.</i>"],
    ["verb + <b>-ing</b>", "admit · deny · recommend · suggest", "<i>Jo <b>suggested agreeing</b> on an end date.</i>"],
    ["verb + <b>preposition + -ing</b>", "apologize for · insist on · accuse sb of", "<i>He <b>insisted on paying</b> half.</i>"],
    ["verb + <b>(that)</b> + clause", "admit · explain · insist · warn", "<i>She <b>explained that</b> she felt stuck.</i>"]], "8.1pt")}
{_dont([("He asked me what did I want.", "He asked me what <b>I wanted</b>."), ("She said me to wait.", "She <b>told me</b> to wait."), ("She suggested me to go.", "She suggested <b>that I go</b> / suggested <b>going</b>."), ("He explained me the problem.", "He explained the problem <b>to me</b>.")])}""",
    30, """<p>Two big problems for Brazilians: question word order in reported questions, and copying the Portuguese pattern of the verb (<i>suggested me to, explained me</i>). Teach each verb as a chunk with its pattern. Use Jo's answer on page 2: <i>What did Jo advise her to do? What did Jo suggest?</i></p>""")

def compound_noun_phrases(b):
    """B2 Unit 35: compound noun phrases (a two-hour match, a day's rest)."""
    b.page(f"""{b.sec("+", "Grammar reference: compound noun phrases", "")}
<div class="box" style="margin-top:0"><h4>SAYING MORE WITH FEWER WORDS</h4>English often puts the description <b>before</b> the noun.<br>
<span class="small"><i>a match that lasts two hours → <b>a two-hour match</b></i></span></div>
{_h("1. NUMBER + NOUN AS AN ADJECTIVE")}
{_tbl(["rule", "example"], [
    ["hyphen between number and noun", "<i>a <b>ten-minute</b> break</i>"],
    ["the noun stays <b>singular</b>", "<i>a <b>five-set</b> final</i>"],
    ["age and size work the same way", "<i>a <b>five-year-old</b> boy</i>"],
    ["after <b>be</b>, use the plural, no hyphen", "<i>The break is <b>ten minutes</b>.</i>"]], "7.8pt")}
{_h("2. TIME WITH AN APOSTROPHE")}
{_tbl(["how much", "form", "example"], [
    ["one", "<b>noun's</b>", "<i>a <b>day's</b> rest</i>"],
    ["more than one", "<b>nouns'</b>", "<i>two <b>weeks'</b> training</i>"],
    ["same idea, other form", "number-noun, no apostrophe", "<i>a <b>two-week</b> vacation</i>"]], "7.8pt")}
{_h("3. NOUN + NOUN")}
{_tbl(["meaning", "example"], [
    ["what it is for", "<i><b>running shoes</b>, a <b>tennis court</b></i>"],
    ["what it is about or where", "<i>a <b>sports page</b>, the <b>kitchen table</b></i>"],
    ["parts of things and people's things: <b>of</b> or <b>'s</b>", "<i>the end <b>of</b> the game, the coach<b>'s</b> plan</i>"]], "7.8pt")}
{_dont([("a two-hours match", "a <b>two-hour</b> match"), ("two weeks vacation", "two <b>weeks'</b> vacation"), ("shoes of running", "<b>running shoes</b>")])}""",
    28, """<p>Say a long description (a class that lasts one hour); the student shortens it. Then drill with track 35.2.</p>""")


def concession_ever(b):
    """B2 Unit 36: advanced concession and -ever words."""
    b.page(f"""{b.sec("+", "Grammar reference: even so, however hard", "")}
<div class="box" style="margin-top:0"><h4>CONCESSION</h4>We admit that something is true, but it <b>does not change</b> the result.<br>
<span class="small"><i>It's very hard. I'll do it. → <b>However hard it is</b>, I'll do it.</i></span></div>
{_h("1. -EVER WORDS: IT DOESN'T MATTER WHAT / WHO / WHICH / WHERE")}
{_tbl(["form", "meaning", "example"], [
    ["<b>whatever</b>", "no matter what", "<i><b>Whatever</b> I do, the start is horrible.</i>"],
    ["<b>whoever</b>", "no matter who / the person who", "<i><b>Whoever</b> disagrees helps me prepare.</i>"],
    ["<b>whichever</b>", "no matter which (limited choice)", "<i><b>Whichever</b> date I choose, someone can't come.</i>"],
    ["<b>wherever</b>", "no matter where", "<i><b>Wherever</b> you are, start small.</i>"]], "7.8pt")}
{_h("2. HOW MUCH? HOW HARD?")}
{_tbl(["form", "word order", "example"], [
    ["<b>however</b> + adjective / adverb", "+ subject + verb", "<i><b>However tired I am</b>, I go.</i>"],
    ["<b>however much / many</b>", "+ (noun) + subject + verb", "<i><b>However much I explain</b>, he asks.</i>"],
    ["<b>no matter how / what</b>", "+ subject + verb", "<i><b>No matter how close</b> it is, I'll stop.</i>"]], "7.8pt")}
{_h("3. MORE FORMAL OR EMPHATIC")}
{_tbl(["form", "note", "example"], [
    ["<b>much as</b> + clause", "= although I very much…", "<i><b>Much as I love</b> it, it hurts.</i>"],
    ["adjective + <b>though / as</b> + subject + be", "adjective comes first", "<i><b>Small as it was</b>, it helped.</i>"],
    ["<b>even so</b>", "new sentence: despite that", "<i>It was hot. <b>Even so</b>, he finished.</i>"]], "7.8pt")}
{_dont([("However I am tired, I go.", "<b>However tired</b> I am, I go."), ("No matter it is difficult.", "No matter <b>how difficult</b> it is."), ("Whatever will happen, I'll go.", "Whatever <b>happens</b>, I'll go.")])}""",
    28, """<p>Say a challenge; the student answers with However…, Whatever… or Much as…. Then drill with track 36.2.</p>""")


def dependent_prep_ing(b):
    """B2 Unit 37: verbs, adjectives and nouns with a dependent preposition + -ing."""
    b.page(f"""{b.sec("+", "Grammar reference: succeed in, insist on, object to", "")}
<div class="box" style="margin-top:0"><h4>THE RULE</h4>Many verbs, adjectives and nouns always take the same preposition. After a preposition, the verb ends in <b>-ing</b>.<br>
<span class="small"><i>She succeeded <b>in passing</b>. (not: in pass / to pass)</i></span></div>
{_h("1. VERB + PREPOSITION + -ING")}
{_tbl(["preposition", "verbs", "example"], [
    ["<b>in</b>", "succeed, believe", "<i>We never <b>succeeded in explaining</b>.</i>"],
    ["<b>on</b>", "insist, depend, concentrate, plan", "<i>She <b>insisted on trying</b> again.</i>"],
    ["<b>to</b>", "object, look forward, be used", "<i>I was <b>looking forward to celebrating</b>.</i>"]], "7.8pt")}
{_h("2. VERB + PERSON + PREPOSITION + -ING")}
{_tbl(["verb", "pattern", "example"], [
    ["<b>blame / thank / apologize to</b>", "someone <b>for</b> -ing", "<i>I <b>blamed</b> him <b>for frightening</b> people.</i>"],
    ["<b>accuse</b>", "someone <b>of</b> -ing", "<i>They <b>accused</b> her <b>of being</b> stubborn.</i>"],
    ["<b>prevent / stop</b>", "someone <b>from</b> -ing", "<i>Rain <b>prevented</b> us <b>from playing</b>.</i>"],
    ["<b>congratulate</b>", "someone <b>on</b> -ing", "<i>I <b>congratulated</b> him <b>on winning</b>.</i>"]], "7.8pt")}
{_h("3. ADJECTIVES AND NOUNS")}
{_tbl(["type", "examples", "example"], [
    ["adjective", "good at · capable of · interested in · proud of · worried about", "<i>He's <b>proud of being</b> mentioned.</i>"],
    ["noun", "chance of · difficulty in · reason for · hope of", "<i>We had no <b>chance of winning</b>.</i>"],
    ["negative", "preposition + <b>not</b> + -ing", "<i>She apologized <b>for not preparing</b> them.</i>"]], "7.8pt")}
{_dont([("I look forward to hear from you.", "I look forward to <b>hearing</b> from you."), ("He insisted to pay.", "He insisted <b>on paying</b>."), ("She succeeded to pass.", "She succeeded <b>in passing</b>.")])}""",
    28, """<p>Say a verb; the student gives the preposition and a sentence about their life. Then drill with track 37.2.</p>""")


def probability_expressions(b):
    """B2 Unit 38: probability expressions (chances are, there's bound to be, may well)."""
    b.page(f"""{b.sec("+", "Grammar reference: how likely is it?", "")}
<div class="box" style="margin-top:0"><h4>FROM SURE TO IMPOSSIBLE</h4>English often shows <b>how sure</b> we are instead of just saying <i>will</i> or <i>maybe</i>.<br>
<span class="small"><i>It will rain. → It's <b>bound to</b> rain. · It <b>may well</b> rain. · It's <b>unlikely to</b> rain.</i></span></div>
{_h("1. ALMOST CERTAIN")}
{_tbl(["form", "pattern", "example"], [
    ["<b>be bound to</b>", "+ verb", "<i>You're <b>bound to</b> be running.</i>"],
    ["<b>there's bound to be</b>", "+ noun", "<i><b>There's bound to be</b> a soccer game.</i>"]], "7.8pt")}
{_h("2. PROBABLE OR POSSIBLE")}
{_tbl(["form", "pattern", "example"], [
    ["<b>chances are / odds are</b>", "+ (that) clause", "<i><b>Chances are</b> we'll be alone.</i>"],
    ["<b>there's every chance</b>", "+ (that) clause", "<i><b>There's every chance</b> people will come.</i>"],
    ["<b>be likely to</b>", "+ verb", "<i>He's <b>likely to</b> bring bread.</i>"],
    ["<b>may well / might well</b>", "+ verb (quite probable)", "<i>It <b>may well</b> stay dry.</i>"],
    ["<b>may / might even</b>", "+ verb (surprising but possible)", "<i>He <b>might even</b> enjoy it.</i>"]], "7.8pt")}
{_h("3. IMPROBABLE OR IMPOSSIBLE")}
{_tbl(["form", "pattern", "example"], [
    ["<b>be (highly) unlikely to</b>", "+ verb", "<i>I'm <b>highly unlikely to</b> miss lunch.</i>"],
    ["<b>the chances of ... are slim</b>", "noun / -ing", "<i><b>The chances of</b> that <b>are slim</b>.</i>"],
    ["<b>I doubt (if / whether / it)</b>", "+ clause", "<i><b>I doubt</b> he'll come.</i>"],
    ["<b>there's no way</b>", "+ clause (informal)", "<i><b>There's no way</b> he'll enjoy it.</i>"]], "7.8pt")}
{_dont([("It's probable that he comes.", "He's <b>likely to</b> come."), ("It may well to rain.", "It <b>may well rain</b>."), ("I doubt that he won't come.", "I <b>doubt he'll</b> come.")])}""",
    28, """<p>Ask about tomorrow, next month and ten years from now. The student answers with a different expression each time. Then drill with track 38.2.</p>""")


def get_particles(b):
    """B2 Unit 39: phrasal verbs with get and what the particles mean."""
    b.page(f"""{b.sec("+", "Grammar reference: what do the particles mean?", "")}
<div class="box" style="margin-top:0"><h4>A CLUE, NOT A RULE</h4><b>Get</b> often means <i>move</i> or <i>become</i>. The <b>particle</b> gives the direction.<br>
<span class="small"><i>get <b>out</b> (leave) · get <b>over</b> (go past a problem) · get <b>through</b> (reach the other side)</i></span></div>
{_h("1. PARTICLES AND THEIR IDEAS")}
{_tbl(["particle", "idea", "with get and other verbs"], [
    ["<b>up</b>", "rise · completion", "<i>get up · use up · finish up</i>"],
    ["<b>out</b>", "leave · remove", "<i>get out · get out of (avoid)</i>"],
    ["<b>over</b>", "cross · recover · explain", "<i>get over a cold · get an idea over</i>"],
    ["<b>through</b>", "from start to end · survive", "<i>get through the morning</i>"],
    ["<b>on</b>", "continue · progress", "<i>get on with a job · get on with someone</i>"],
    ["<b>away / off</b>", "leave · escape", "<i>get away · get away with · get off</i>"],
    ["<b>across</b>", "from one side to another", "<i>get a message across</i>"]], "7.8pt")}
{_h("2. WORD ORDER")}
{_tbl(["type", "rule", "example"], [
    ["no object", "stays together", "<i>I <b>got up</b> at six.</i>"],
    ["separable", "a pronoun goes in the middle", "<i>They couldn't <b>get it out</b>.</i>"],
    ["inseparable", "object after the particle", "<i>He <b>got over it</b>.</i>"],
    ["three parts", "object at the end", "<i>She <b>got away with it</b>.</i>"]], "7.8pt")}
{_dont([("I couldn't get over of it.", "I couldn't <b>get over</b> it."), ("They couldn't get out it.", "They couldn't <b>get it out</b>."), ("I get on well my boss.", "I <b>get on well with</b> my boss.")])}""",
    28, """<p>Give a particle; the student gives a phrasal verb and a true sentence. Then drill with track 39.2.</p>""")


def reduced_time_clauses(b):
    """B2 Unit 41: reduced time clauses (once boiled, after mixing, having drained)."""
    b.page(f"""{b.sec("+", "Grammar reference: shorter time clauses", "")}
<div class="box" style="margin-top:0"><h4>SAY IT WITH FEWER WORDS</h4>After words like <i>once, when, after, before, while</i>, we can leave out the subject and the verb <i>be</i> or change the verb.<br>
<span class="small"><i>Once the potatoes are peeled, slice them. → <b>Once peeled</b>, slice the potatoes.</i></span></div>
{_h("1. PAST PARTICIPLE: SOMETHING IS DONE TO IT")}
{_tbl(["form", "meaning", "example"], [
    ["<b>once</b> + past participle", "as soon as it is ...", "<i><b>Once boiled</b>, the eggs can be peeled.</i>"],
    ["<b>when</b> + past participle / adjective", "when it is ...", "<i><b>When cooked</b>, they break easily.</i>"],
    ["<b>until</b> + past participle / adjective", "up to that point", "<i>Fry <b>until golden</b>.</i>"]], "7.8pt")}
{_h("2. -ING: SOMEBODY DOES IT")}
{_tbl(["form", "meaning", "example"], [
    ["<b>before</b> + -ing", "first this, then that", "<i><b>Before adding</b> them, test the oil.</i>"],
    ["<b>after</b> + -ing", "when you have finished", "<i><b>After slicing</b> them, dry them.</i>"],
    ["<b>while</b> + -ing", "at the same time", "<i><b>While cooking</b>, shake the pan.</i>"],
    ["<b>having</b> + past participle", "after finishing (more formal)", "<i><b>Having drained</b> them, add the egg.</i>"]], "7.8pt")}
{_h("3. THE SAME SUBJECT")}
<p style="margin:.5mm 0;font-size:8.2pt">The hidden subject must be the subject of the main clause. In instructions it is usually <i>you</i> or the food you are talking about.</p>
{_dont([("Once peel, slice them.", "Once <b>peeled</b>, slice them."), ("After to mix, add salt.", "<b>After mixing</b>, add salt."), ("While frying, the phone rang.", "<b>While I was frying</b>, the phone rang.")])}""",
    28, """<p>Say a full sentence (<i>After you wash them, cut them</i>); the student shortens it. Then drill with track 41.2.</p>""")
