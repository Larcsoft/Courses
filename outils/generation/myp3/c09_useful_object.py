import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE7 = STYLE + """
.methode{display:grid;gap:10px;counter-reset:m;padding:0;list-style:none}
.methode li{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px 12px 58px;position:relative}
.methode li::before{counter-increment:m;content:counter(m);position:absolute;left:14px;top:12px;width:32px;height:32px;border-radius:50%;background:#204394;color:#fff;font-weight:700;display:grid;place-items:center}
.methode b{color:#204394}
.methode .ex{display:block;margin-top:4px;color:#5A6275}
.dessin{margin:8px 0;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px}
.dessin svg{width:100%;max-width:640px;height:auto;display:block;margin:auto;font-family:inherit}
.dessin p{margin:6px 0 0;text-align:center;font-size:.9rem;color:#5A6275}
"""

# Dimensioned orthographic views of the handle (first-angle projection: top view under the front view, left view on the right)
SVG = """<svg viewBox="0 0 640 400" role="img" aria-label="Dimensioned orthographic views of the ruler handle">
  <defs>
    <marker id="fl" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#E07B12"/></marker>
    <style>
      .co{stroke:#1B2440;stroke-width:2.2;fill:none}
      .ca{stroke:#1B2440;stroke-width:1.2;fill:none;stroke-dasharray:6 4}
      .cot{stroke:#E07B12;stroke-width:1.2;fill:none;marker-start:url(#fl);marker-end:url(#fl)}
      .at{stroke:#E07B12;stroke-width:.8;fill:none}
      .v{font-size:13px;fill:#E07B12;font-weight:700;text-anchor:middle}
      .n{font-size:13px;fill:#204394;font-weight:700;text-anchor:middle}
    </style>
  </defs>
  <!-- VUE DE FACE : 100 x 30 (échelle 2,4 px/mm) origine (60,60) -->
  <text class="n" x="180" y="40">Front view</text>
  <path class="co" d="M60 132 L60 60 L300 60 L300 132 L252 132 L252 108 Q180 84 108 108 L108 132 Z"/>
  <line class="ca" x1="60" y1="122" x2="108" y2="122"/><line class="ca" x1="60" y1="129.6" x2="108" y2="129.6"/><line class="ca" x1="252" y1="122" x2="300" y2="122"/><line class="ca" x1="252" y1="129.6" x2="300" y2="129.6"/>
  <line class="at" x1="60" y1="140" x2="60" y2="160"/><line class="at" x1="300" y1="140" x2="300" y2="160"/>
  <line class="cot" x1="60" y1="154" x2="300" y2="154"/><text class="v" x="180" y="150">100</text>
  <line class="at" x1="40" y1="60" x2="54" y2="60"/><line class="at" x1="40" y1="132" x2="54" y2="132"/>
  <line class="cot" x1="44" y1="60" x2="44" y2="132"/><text class="v" x="28" y="100">30</text>
  <line class="at" x1="108" y1="140" x2="108" y2="178"/>
  <line class="cot" x1="60" y1="174" x2="108" y2="174"/><text class="v" x="84" y="170">20</text>
  <!-- VUE DE GAUCHE : 34 x 30 à droite -->
  <text class="n" x="441" y="40">Left view</text>
  <rect class="co" x="400" y="60" width="82" height="72"/>
  <rect class="co" x="404" y="122" width="74" height="7.6"/>
  <line class="at" x1="400" y1="140" x2="400" y2="160"/><line class="at" x1="482" y1="140" x2="482" y2="160"/>
  <line class="cot" x1="400" y1="154" x2="482" y2="154"/><text class="v" x="441" y="150">34</text>
  <line class="at" x1="484" y1="122" x2="530" y2="122"/><line class="at" x1="484" y1="129.6" x2="530" y2="129.6"/>
  <line class="cot" x1="524" y1="105" x2="524" y2="122"/><line class="cot" x1="524" y1="146" x2="524" y2="129.6"/>
  <text class="v" x="572" y="130">slot 3.2</text>
  <!-- VUE DE DESSUS : 100 x 34 sous la face -->
  <text class="n" x="180" y="232">Top view</text>
  <rect class="co" x="60" y="250" width="240" height="82"/>
  <line class="ca" x1="108" y1="250" x2="108" y2="332"/><line class="ca" x1="252" y1="250" x2="252" y2="332"/>
  <line class="ca" x1="60" y1="254" x2="300" y2="254"/><line class="ca" x1="60" y1="328" x2="300" y2="328"/>
  <line class="at" x1="306" y1="250" x2="340" y2="250"/><line class="at" x1="306" y1="332" x2="340" y2="332"/>
  <line class="cot" x1="334" y1="250" x2="334" y2="332"/><text class="v" x="352" y="296">34</text>
  <line class="at" x1="60" y1="338" x2="60" y2="360"/><line class="at" x1="300" y1="338" x2="300" y2="360"/>
  <line class="cot" x1="60" y1="354" x2="300" y2="354"/><text class="v" x="180" y="350">100</text>
  <text x="440" y="270" font-size="13" fill="#1B2440">Dimensions in mm</text>
  <text x="440" y="290" font-size="13" fill="#1B2440">Ruler: 300 × 30 × 3</text>
  <text x="440" y="310" font-size="13" fill="#1B2440">Dashed lines: hidden edges</text>
  <text x="440" y="330" font-size="13" fill="#1B2440">Material: PLA, 2 mm thick</text>
</svg>"""

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">Adding an object to another object</h2>
    <p class="question" style="margin:0">When you draw a line with a felt-tip pen, your ruler smudges the ink. And to lift it, you have to slide a fingernail under it. What could we <strong>add</strong> to the ruler to solve these two problems, without changing it?</p>
    <p>You will do the same thing in the project: <strong>add an instrument to the mBot2</strong> (a gripper, a scoop, a holder…) without changing the robot. Today, we learn the <strong>method</strong> on a simple object: a 30 cm ruler to which we add a <strong>removable handle</strong>.</p>
    <p class="fil-rouge">What does what? The host object already exists, the add-on gives it one more service. What can I act on? Only on the add-on.</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">The method in 7 steps</h2>
    <ol class="methode">
      <li><b>Observe the host object.</b> Its dimensions, its material, the areas that must not be covered.<span class="ex">Ruler: 300 × 30 × 3 mm, plastic; do not hide the scale or the drawing edge.</span></li>
      <li><b>State the need of the add-on</b> (lesson 7).<span class="ex">The handle helps the student by acting on the ruler so that they can lift it and hold it without smudging the ink.</span></li>
      <li><b>Adaptability: how the add-on is fixed.</b> It fits the host object without damaging it and can be removed.<span class="ex">A U-shaped clip that grips the thickness of the ruler (3.2 mm slot for 3 mm): no glue, no screws, removable.</span></li>
      <li><b>Working principle: how the add-on works.</b> The shape that provides the service.<span class="ex">An arch that lets the fingers through; its feet lift the ruler 1 mm above the sheet, so the ink does not touch the edge.</span></li>
      <li><b>Harmony: the add-on goes with the object.</b> Proportions, colours, weight, style.<span class="ex">Same width as the ruler (30 mm), one third of the ruler's length, matching colour, lighter than the ruler.</span></li>
      <li><b>Sketch and technical drawing.</b> First an annotated freehand sketch, then a dimensioned drawing: <strong>2D orthographic views</strong> (front, top, side) or a <strong>dimensioned perspective</strong>.<span class="ex">The drawing below, by hand or in FreeCAD (drawing sheet).</span></li>
      <li><b>Prototype and test.</b> You make it (by hand or by 3D printing) and check the table of constraints (lesson 8).<span class="ex">Does the handle stay on the ruler? Can you draw 10 lines with a felt-tip pen without a smudge?</span></li>
    </ol>

    <h3>The three words to remember</h3>
    <div class="trois">
      <div><b>Adaptability</b>The add-on <strong>fixes</strong> to the host object without damaging it, and can be removed.</div>
      <div><b>Working principle</b>The <strong>shape</strong> of the add-on explains how it provides its service.</div>
      <div><b>Harmony</b>The add-on <strong>goes with</strong> the object: proportions, colours, weight.</div>
    </div>

    <h3>The technical drawing of the handle</h3>
    <div class="dessin">""" + SVG + """<p>Dimensioned orthographic views (first-angle projection: the top view is under the front view, the left view on the right).</p></div>
    <p class="piege"><strong>Reminder from units 1 and 2:</strong> a dimension is read in mm, with no unit written; each dimension is given only once; hidden edges are dashed. For 3D printing, leave a little clearance (3.2 mm for a 3 mm ruler).</p>

    <h3>And for the mBot2?</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Step</th><th>On the ruler</th><th>On the mBot2 (in the project)</th></tr></thead>
        <tbody>
          <tr><td>Observe</td><td>Scale, drawing edge</td><td>Sensors, screen, switch, fixing holes</td></tr>
          <tr><td>Adaptability</td><td>U-shaped clip, removable</td><td>M4 screws in the chassis holes or a clip, without blocking the sensors</td></tr>
          <tr><td>Working principle</td><td>Arch for the fingers</td><td>Gripper, scoop, arm or holder, depending on the event</td></tr>
          <tr><td>Harmony</td><td>Colour, proportions</td><td>Suitable size and weight, your team's colours</td></tr>
          <tr><td>Make</td><td>By hand or printed</td><td>A printed instrument and an accessory made by hand</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 9 · Designing an object that is useful to another one</h3>
      <p>To add an object to a host object: 1. observe the host; 2. state the need; 3. <strong>adaptability</strong> (how the add-on is fixed); 4. <strong>working principle</strong> (how it works); 5. <strong>harmony</strong> (it goes with the object); 6. sketch then dimensioned technical drawing; 7. prototype and test.</p>
      <p>The technical drawing: <strong>dimensioned 2D orthographic views</strong> (front, top, side) or a <strong>dimensioned perspective</strong>, dimensions in mm.</p>
      <p>I copy the three views of the handle.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Adaptability|Working principle|Harmony" data-explication="Being fixed = adaptability; the shape that provides the service = working principle; going with the object = harmony.">
      <p class="q">1. A gripper for the postman robot: which word fits?</p>
      <ol>
        <li data-reponse="Adaptability">It screws into two holes in the chassis and comes off in 1 minute.</li>
        <li data-reponse="Working principle">Its two funnel-shaped arms guide the parcel to the centre.</li>
        <li data-reponse="Harmony">It is as wide as the robot and in the team's colours.</li>
        <li data-reponse="Adaptability">It leaves the ultrasonic sensor free.</li>
      </ol>
    </div>

    <div class="exo" data-type="ordre" data-explication="You understand the host and the need before looking for a shape, and you draw before making.">
      <p class="q">2. Put these steps back in order.</p>
      <ol>
        <li>Observe the host object</li>
        <li>State the need of the add-on</li>
        <li>Choose how the add-on is fixed and how it works</li>
        <li>Make the sketch then the dimensioned drawing</li>
        <li>Make the prototype and test it</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="In first-angle projection, the top view goes under the front view.">
      <p class="q">3. Where does the top view go compared with the front view?</p>
      <div class="choix"><button>Above</button><button data-ok>Below</button><button>On the left</button></div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. True or false?</p>
      <ol>
        <li data-reponse="faux" data-explication="The add-on must fit the host, not the other way round: we do not drill the robot.">To fix my instrument, I can drill the mBot2's chassis.</li>
        <li data-reponse="vrai" data-explication="The clearance avoids forcing and breaking the printed part.">You leave a little clearance between the printed part and the host object.</li>
        <li data-reponse="vrai" data-explication="A dimensioned perspective is also accepted.">The technical drawing can be orthographic views or a dimensioned perspective.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Notebook exercise</p>
    <h2 id="t-cahier2">An add-on for my water bottle, pencil case or calculator</h2>
    <div class="consigne">
      <ol>
        <li>Choose a host object and observe it: measure it with a ruler, note the areas that must not be covered.</li>
        <li>Imagine a useful add-on. Write its need in one sentence.</li>
        <li>Write one sentence for adaptability, one for the working principle, one for harmony.</li>
        <li>Make an annotated sketch, then the dimensioned drawing: three orthographic views or a dimensioned perspective.</li>
      </ol>
      <p><strong>Challenge:</strong> draw it in FreeCAD and make the drawing sheet.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p><strong>By hand or by 3D printing?</strong> Make the handle in foam board, then compare it with the printed version: time, strength, precision, look. This is the statement of inquiry of the unit: <em>innovations influence production methods</em>.</p>
        <p><strong>The mBot2's areas</strong>: open the <a href="reverse-engineering.html">3D page of the robot</a> and find the fixing holes and the sensors to leave free.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "follow the 7 steps to add an object to a host object;",
    "explain the adaptability, the working principle and the harmony of an add-on;",
    "read and make dimensioned orthographic views or a dimensioned perspective;",
    "transfer the method to an instrument for the mBot2."], "I observe the host, I state the need, I fix it, I make it work, I make it fit in, I draw it with dimensions, I test it.")

open(sys.argv[1], "w", encoding="utf-8").write(page(9, "An object useful to another", "An object useful <span>to another one</span>", "about 1 h 30", contenu, "", STYLE7))
