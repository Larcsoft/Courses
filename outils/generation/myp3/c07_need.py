import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE5 = STYLE + """
.diag{margin:8px 0;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px}
.diag svg{width:100%;max-width:620px;height:auto;display:block;margin:auto;font-family:inherit}
.phrase{background:#fff;border:2px dashed #E07B12;border-radius:var(--r);padding:12px 16px;font-size:1.08rem}
.phrase b{color:#204394}
"""

# Interactor diagram of the desk lamp
SVG = """<svg viewBox="0 0 620 380" role="img" aria-label="Interactor diagram of a desk lamp">
  <defs><style>
    .el{fill:#F4F6FA;stroke:#204394;stroke-width:2}
    .pr{fill:#204394}
    .tx{font-size:15px;fill:#1B2440;text-anchor:middle}
    .tw{font-size:16px;fill:#fff;font-weight:700;text-anchor:middle}
    .fp{stroke:#E07B12;stroke-width:4;fill:none}
    .fc{stroke:#204394;stroke-width:2.5;fill:none}
    .lb{font-size:14px;font-weight:700;text-anchor:middle}
  </style></defs>
  <path class="fp" d="M135 85 Q310 265 485 85"/>
  <path class="fc" d="M310 190 L110 310"/>
  <path class="fc" d="M310 190 L310 330"/>
  <path class="fc" d="M310 190 L510 310"/>
  <path class="fc" d="M310 190 L560 190"/>
  <ellipse class="pr" cx="310" cy="190" rx="95" ry="38"/>
  <text class="tw" x="310" y="196">Desk lamp</text>
  <ellipse class="el" cx="110" cy="60" rx="70" ry="28"/><text class="tx" x="110" y="65">The student</text>
  <ellipse class="el" cx="510" cy="60" rx="80" ry="28"/><text class="tx" x="510" y="65">Their sheet</text>
  <ellipse class="el" cx="110" cy="320" rx="80" ry="28"/><text class="tx" x="110" y="325">The socket</text>
  <ellipse class="el" cx="310" cy="345" rx="70" ry="26"/><text class="tx" x="310" y="350">The desk</text>
  <ellipse class="el" cx="510" cy="320" rx="80" ry="28"/><text class="tx" x="510" y="325">The bedroom</text>
  <ellipse class="el" cx="560" cy="190" rx="55" ry="26"/><text class="tx" x="560" y="195">The hand</text>
  <rect x="168" y="118" width="44" height="24" rx="12" fill="#E07B12"/><text class="lb" x="190" y="135" fill="#fff">FP</text>
  <text class="lb" x="190" y="255" fill="#204394">FC1</text>
  <text class="lb" x="335" y="275" fill="#204394">FC2</text>
  <text class="lb" x="430" y="255" fill="#204394">FC3</text>
  <text class="lb" x="455" y="180" fill="#204394">FC4</text>
</svg>"""

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">Before making it, what is it for?</h2>
    <p class="question" style="margin:0">For the sample event, your team wants to fix “a thing” to the front of the rover. A classmate is already drawing a giant scoop. But who is it for? What does it act on? And what must it not get in the way of?</p>
    <p>A designer does not start by drawing. They start by <strong>stating the need</strong> in one sentence, then by <strong>spotting everything around</strong> the object. Two simple tools are enough: the <strong>statement of need</strong> and the <strong>interactor diagram</strong>. We learn them on a desk lamp, then apply them together to the rover. In the project, you will use them again on your own for your robot.</p>
    <p class="fil-rouge">What does what, with what? The statement of need says what the object is for. What must I be careful about? The interactor diagram shows it.</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">Two tools to understand a need</h2>

    <h3>1 · The statement of need: three questions, one sentence</h3>
    <div class="questions3">
      <div><b>Who does it help?</b>The user: the person who benefits from the object.<br><em>The student.</em></div>
      <div><b>What does it act on?</b>The thing the object changes or works on.<br><em>Their sheet of paper.</em></div>
      <div><b>For what purpose?</b>What the object makes possible, with a verb.<br><em>To read and write without tiring their eyes.</em></div>
    </div>
    <p class="phrase" style="margin-top:12px">The desk lamp <b>helps</b> the student <b>by acting on</b> their sheet of paper <b>so that</b> they can read and write without tiring their eyes.</p>
    <p class="piege"><strong>Trap:</strong> “The lamp is used to make light” describes <em>how</em> it works, not <em>why</em> we need it. The purpose is always about the user.</p>

    <h3>2 · The interactor diagram: everything around the object</h3>
    <p>In the centre, the object. Around it, all the <strong>elements</strong> it is related to while it is used: people, objects, the environment, rules.</p>
    <div class="diag">""" + SVG + """</div>
    <div class="trois">
      <div><b>Main function (MF)</b>A line that <strong>links two elements by going through the object</strong>. It is the reason the object exists.<br><em>MF: allow the student to light up their sheet.</em></div>
      <div><b>Constraint functions (CF)</b>A line between the object and <strong>a single element</strong>. The object must adapt to this element.<br><em>CF1: plug into the socket. CF2: stand steadily on the desk. CF3: match the decoration of the bedroom. CF4: not burn the hand.</em></div>
    </div>
    <p>Each function is written with a <strong>verb in the infinitive</strong>. The constraints you forget here, you discover too late, during the tests.</p>

    <h3>3 · And for the rover?</h3>
    <p>For the sample event, the object in the centre is <strong>the rover fitted with its scoop</strong>. <span class="phrase" style="display:block;margin:8px 0">The equipped rover <b>helps</b> the driver <b>by acting on</b> the sample <b>so that</b> it can be brought back to the base.</span>The elements around it can be: the driver, the sample, the rocks, the rules, the sensors that must not be hidden, the battery… In the project, it will be your robot equipped for an event. The minimum required: <strong>one sentence of need</strong> and <strong>a diagram with 4 elements at most</strong>.</p>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 7 · Statement of need and interactor diagram</h3>
      <p>The <strong>statement of need</strong> answers three questions: <strong>who</strong> does the object help? <strong>what</strong> does it act on? <strong>for what purpose</strong>? It is written in one sentence: “The object helps… by acting on… so that…”.</p>
      <p>The <strong>interactor diagram</strong> puts the object in the centre and the elements around it.</p>
      <p>A <strong>main function (MF)</strong> links two elements by going through the object. A <strong>constraint function (CF)</strong> links the object to a single element. Each function starts with a verb in the infinitive.</p>
      <p>I copy the diagram of the desk lamp.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Who?|What on?|For what purpose?" data-explication="The purpose is always about what the user can do thanks to the object.">
      <p class="q">1. A pencil case: which question does each part answer?</p>
      <ol>
        <li data-reponse="Who?">The student</li>
        <li data-reponse="What on?">Their pens and their eraser</li>
        <li data-reponse="For what purpose?">To carry them and find them quickly</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="The purpose describes the service to the user, not how the object works.">
      <p class="q">2. Which is the right statement of need for an umbrella?</p>
      <div class="choix"><button>The umbrella is used to open when it rains.</button><button data-ok>The umbrella helps the passer-by by acting on the rain so that they stay dry.</button><button>The umbrella helps the rain by acting on the passer-by.</button></div>
    </div>

    <div class="exo" data-type="associer" data-options="Main function|Constraint function" data-explication="The MF links two elements by going through the object; a CF links the object to a single element.">
      <p class="q">3. Rover fitted with a scoop: MF or CF?</p>
      <ol>
        <li data-reponse="Main function">Allow the driver to bring the sample back to the base</li>
        <li data-reponse="Constraint function">Not hide the ultrasonic sensor</li>
        <li data-reponse="Constraint function">Respect the dimensions in the rules</li>
        <li data-reponse="Constraint function">Not drain the battery too much</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. True or false?</p>
      <ol>
        <li data-reponse="faux" data-explication="You start with the need: drawing too early makes you forget constraints.">A designer starts by drawing the object, then looks for what it is for.</li>
        <li data-reponse="vrai" data-explication="A CF links the object to a single element of its environment.">“Stand steadily on the desk” is a constraint function of the lamp.</li>
        <li data-reponse="vrai" data-explication="A function is written with a verb: light, resist, respect…">Each function starts with a verb in the infinitive.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Notebook exercise</p>
    <h2 id="t-cahier2">The need of an object in my bag</h2>
    <div class="consigne">
      <ol>
        <li>Choose an object from your pencil case or your bag (water bottle, ruler, calculator…).</li>
        <li>Write its statement of need in one sentence: “… helps … by acting on … so that …”.</li>
        <li>Draw its interactor diagram with <strong>4 elements at most</strong>.</li>
        <li>Write the MF and two CFs, each with a verb in the infinitive.</li>
      </ol>
      <p><strong>Challenge:</strong> swap notebooks with your neighbour. Do they find an element you forgot?</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p><strong>Can the need disappear?</strong> A designer also asks what could make the object useless. If classrooms are very well lit, is the desk lamp still useful?</p>
        <p><strong>Several main functions</strong>: an object can have several. A lamp with a USB port also lets the student charge their phone.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "state the need of an object in one sentence (who, what on, for what purpose);",
    "place the elements around an object in an interactor diagram;",
    "tell a main function from a constraint function;",
    "write a function with a verb in the infinitive."], "before drawing, I say what the object is for and I spot everything around it.")

open(sys.argv[1], "w", encoding="utf-8").write(page(7, "Need and interactors", "The need and <span>the interactors</span>", "about 30 min", contenu, "", STYLE5))
