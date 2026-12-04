import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.fil-rouge{background:#204394;color:#fff;border-radius:var(--r);padding:14px 18px;font-weight:700;font-size:1.1rem;line-height:1.45;margin:0}
.chaine{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;margin:8px 0 4px}
.chaine div{flex:1 1 140px;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 12px;border-top:5px solid var(--c,#204394)}
.chaine b{display:block;color:var(--c,#204394);text-transform:uppercase;font-size:.82rem;letter-spacing:.06em}
.chaine .fl{flex:0 0 auto;align-self:center;background:none;box-shadow:none;border:0;padding:0;font-size:1.4rem;color:#8A90A6}
.energie div{--c:#E07B12}.info div{--c:#0E87B5}
.tableau-wrap{overflow-x:auto}
table.pieces{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
table.pieces th,table.pieces td{padding:9px 12px;text-align:left;border-bottom:1px solid #E6E9F0;vertical-align:top}
table.pieces thead th{background:#204394;color:#fff;font-weight:600}
table.pieces td:first-child{font-weight:700}
.outil{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.outil a,.outil div{display:block;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 16px;text-decoration:none;color:inherit;border-left:5px solid #E07B12}
.outil b{display:block;color:#204394;font-size:1.05rem;margin-bottom:4px}
.questions3{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.questions3 div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.questions3 b{display:block;color:#E07B12;font-size:1.05rem}
.piege{background:#FFF4E5;border-left:5px solid #E07B12;border-radius:0 var(--r) var(--r) 0;padding:12px 16px}
.trois{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.trois>div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;min-width:0}
.trois>div>b{display:block;color:#204394;font-size:1.05rem;margin-bottom:4px}
"""

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">Two robots on the table… and nothing is ready</h2>
    <p class="question" style="margin:0">The base's rover will be one of our robots. We have two kinds: the <strong>mBot2</strong> and the <strong>ELEGOO Smart Robot Car</strong>. What can each one do? What can I do with it? And what do they lack for the mission?</p>
    <p>MacGyver, the TV hero, gets out of any situation with whatever is at hand. But he always starts by <strong>looking carefully</strong> at what he has.</p>
    <p>A designer never starts by making. They start by <strong>understanding the object</strong>: what it is made of, what each part is for, what can be changed and what must not be damaged. This is called <strong>reverse engineering</strong>: you “take apart” an existing object to understand how it works.</p>
    <p>A single question guides the whole lesson, and all the lessons of the unit:</p>
    <p class="fil-rouge">What can the robot do? What can I do with it? What needs to be added or improved?</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">Our robots are technical objects</h2>
    <p>A <strong>technical object</strong> is an object made by humans to meet a <strong>need</strong>. The mBot2 meets the need to move on its own or driven, to sense its environment and to act on it. To understand it, we divide it into <strong>sub-systems</strong>: each one performs a <strong>function</strong>.</p>

    <h3>1 · The three questions of reverse engineering</h3>
    <div class="questions3">
      <div><b>What does what?</b>Which part performs which function: measuring, deciding, turning, powering…</div>
      <div><b>With what?</b>What energy or information does the part need, and where does it come from?</div>
      <div><b>What can I act on?</b>What I can change (program, settings, instrument) and what I must be careful about.</div>
    </div>

    <h3>2 · Exploding the object into sub-systems</h3>
    <p>Open the 3D model of the mBot2: turn it, explode it with the slider and click on each part to read its card. You can also open the STEP file in <strong>eDrawings</strong>: its parts are already grouped by function in the tree on the left.</p>
    <div class="outil">
      <a href="reverse-engineering.html" target="_blank" rel="noopener"><b>🧩 The mBot2 in 3D</b>Exploded view, “what does what” card for each part.</a>
      <a href="files/mBot2-par-fonctions.step" download><b>📐 File for eDrawings</b>The assembled robot, 6 sub-systems grouped by function (STEP).</a>
      <a href="files/mBot2-eclate.step" download><b>💥 Exploded version</b>The same model, parts spread out (STEP).</a>
    </div>
    <p><small>Simplified model: only the CyberPi dimensions (84 × 35 × 13 mm) come from the manufacturer. The others are approximate: measure them on the real robot.</small></p>

    <h3>3 · What does what in the mBot2?</h3>
    <div class="tableau-wrap">
      <table class="pieces">
        <thead><tr><th>Part</th><th>Its function (what does what?)</th><th>Sub-system</th></tr></thead>
        <tbody>
          <tr><td>Chassis and caster ball</td><td>Carry all the parts, support the front of the robot</td><td>Structure</td></tr>
          <tr><td>Battery (in the shield)</td><td>Store and supply electrical energy</td><td>Energy chain</td></tr>
          <tr><td>Encoder motors</td><td>Turn electrical energy into rotation, measure the angle turned</td><td>Energy chain</td></tr>
          <tr><td>Wheels</td><td>Pass the movement on to the ground</td><td>Energy chain</td></tr>
          <tr><td>Ultrasonic sensor</td><td>Measure the distance of an obstacle</td><td>Information chain</td></tr>
          <tr><td>Quad RGB sensor</td><td>Detect the black line and the colours on the ground</td><td>Information chain</td></tr>
          <tr><td>CyberPi</td><td>Run the program: decide, display, make a sound</td><td>Information chain</td></tr>
        </tbody>
      </table>
    </div>

    <h3>4 · And the ELEGOO? Comparing two robots</h3>
    <p>Both robots perform the same functions, but not with the same parts. Comparing them shows what each one can do, and what it lacks.</p>
    <!-- ELEGOO Smart Robot Car V4.0 card: to be checked on the robot bought (version, sensors, block software). -->
    <div class="tableau-wrap">
      <table class="pieces">
        <thead><tr><th>Function</th><th>mBot2</th><th>ELEGOO Smart Robot Car</th></tr></thead>
        <tbody>
          <tr><td>Process (decide)</td><td>CyberPi</td><td>Arduino Uno board</td></tr>
          <tr><td>See obstacles</td><td>Fixed ultrasonic sensor</td><td>Ultrasonic sensor on a servo motor: it can turn its head</td></tr>
          <tr><td>See the ground</td><td>Quad RGB sensor: the line and the colours</td><td>Three line sensors: black or white, no colours</td></tr>
          <tr><td>Move</td><td>2 encoder motors: they measure the angle turned</td><td>4 motors without encoders: 4-wheel drive</td></tr>
          <tr><td>Be driven</td><td>From the computer, with mBlock</td><td>Infrared remote control or app</td></tr>
          <tr><td>Show, signal</td><td>Colour screen, 5 LEDs, speaker</td><td>A few LEDs, no screen</td></tr>
          <tr><td>Assembly</td><td>Delivered assembled</td><td>Kit to build yourself</td></tr>
        </tbody>
      </table>
    </div>
    <p class="piege"><strong>Comparing is not ranking.</strong> The ELEGOO turns its head to look around; the mBot2 moves more precisely thanks to its encoders. Each robot has its strengths: you choose according to the mission.</p>

    <h3>5 · The two chains of the robot</h3>
    <p>In a robot, two chains work together. The <strong>information chain</strong> decides; the <strong>energy chain</strong> acts.</p>
    <p><strong>Information chain</strong> (what the robot decides with)</p>
    <div class="chaine info">
      <div><b>Acquire</b>Ultrasonic sensor, quad RGB sensor</div><div class="fl">→</div>
      <div><b>Process</b>CyberPi (the program)</div><div class="fl">→</div>
      <div><b>Communicate</b>Orders to the motors, screen, LEDs, sound</div>
    </div>
    <p><strong>Energy chain</strong> (what the robot acts with)</p>
    <div class="chaine energie">
      <div><b>Supply</b>2,500 mAh battery</div><div class="fl">→</div>
      <div><b>Distribute</b>Shield board</div><div class="fl">→</div>
      <div><b>Convert</b>Motors</div><div class="fl">→</div>
      <div><b>Transmit</b>Wheels</div>
    </div>
    <p>Example: the robot stops in front of a wall. The ultrasonic sensor <strong>measures</strong> 9 cm, the CyberPi <strong>compares</strong> it with 10 cm and <strong>decides</strong> to stop, the shield <strong>cuts</strong> the energy to the motors, the wheels <strong>stop</strong>.</p>

    <h3>6 · What can I act on? What is missing for the mission?</h3>
    <div class="questions3">
      <div><b>I can change</b>The program (strategy, speed, distances), the LEDs, the screen, the sounds; add an instrument fixed on the chassis.</div>
      <div><b>I must be careful</b>Do not hide the sensors or the screen, do not press on the CyberPi, keep the switch and the USB socket free.</div>
      <div><b>I must keep an eye on</b>The added weight (it slows the robot down and drains the battery), the battery charge before each test.</div>
    </div>
    <div class="trois" style="margin-top:12px">
      <div><b>To add: an instrument</b>Neither robot can pick up a sample. We will have to add a <strong>scoop</strong>, and a <strong>covering</strong>.</div>
      <div><b>To improve: the program</b>The sensors are there, but the robot cannot yet avoid rocks or send a signal: the <strong>program</strong> will teach it.</div>
    </div>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 3 · Mission MacGyver</h3>
      <p>A <strong>technical object</strong> meets a need. To understand it, I do <strong>reverse engineering</strong>: I explode it into <strong>sub-systems</strong> and I ask myself <strong>what does what, with what, and what I can act on</strong>.</p>
      <p>Comparing two robots shows what each one <strong>can do</strong> and what it <strong>lacks</strong>: what must be <strong>added</strong> (an instrument) or <strong>improved</strong> (the program).</p>
      <p><strong>Information chain</strong>: acquire (sensors) → process (CyberPi) → communicate (orders, screen, sound).</p>
      <p><strong>Energy chain</strong>: supply (battery) → distribute (shield) → convert (motors) → transmit (wheels).</p>
      <p>I can act on the <strong>program</strong> and on the <strong>instruments</strong>, without hiding the sensors or damaging the CyberPi.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Measure a distance|Detect the line and colours|Run the program|Turn a wheel|Store energy" data-explication="Each part performs one main function: this is what we call “what does what”.">
      <p class="q">1. What does what?</p>
      <ol>
        <li data-reponse="Measure a distance">Ultrasonic sensor</li>
        <li data-reponse="Detect the line and colours">Quad RGB sensor</li>
        <li data-reponse="Run the program">CyberPi</li>
        <li data-reponse="Turn a wheel">Encoder motor</li>
        <li data-reponse="Store energy">Battery</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Information chain|Energy chain|Structure" data-explication="Information is used to decide, energy is used to act, the structure carries everything.">
      <p class="q">2. In which sub-system?</p>
      <ol>
        <li data-reponse="Information chain">Ultrasonic sensor</li>
        <li data-reponse="Energy chain">Wheels</li>
        <li data-reponse="Information chain">CyberPi</li>
        <li data-reponse="Energy chain">Battery</li>
        <li data-reponse="Structure">Chassis</li>
      </ol>
    </div>

    <div class="exo" data-type="ordre" data-explication="The information goes from the sensor to the CyberPi; the order then goes through the shield to the motors, then to the wheels.">
      <p class="q">3. The robot stops in front of a wall. Put the steps back in order.</p>
      <ol>
        <li>The ultrasonic sensor measures the distance to the wall</li>
        <li>The CyberPi compares the distance with 10 cm</li>
        <li>The CyberPi sends the stop order</li>
        <li>The shield cuts the energy to the motors</li>
        <li>The wheels stop</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. True or false?</p>
      <ol>
        <li data-reponse="faux" data-explication="The quad RGB sensor looks at the ground: if it is hidden, the robot can no longer see the line or the colours.">An instrument can hide the quad RGB sensor without any problem.</li>
        <li data-reponse="vrai" data-explication="The motors have to work harder: the battery drains faster and the robot slows down.">The heavier the robot, the more energy it uses.</li>
        <li data-reponse="faux" data-explication="The ultrasonic sensor only measures a distance. Colours are for the quad RGB sensor.">The ultrasonic sensor recognises colours.</li>
        <li data-reponse="vrai" data-explication="The program is the first lever: strategy, speed, distances, sounds and lights.">I can improve the robot without taking it apart, by changing its program.</li>
        <li data-reponse="faux" data-explication="Its three line sensors only see black and white. Colours are for the mBot2's quad RGB sensor.">The ELEGOO recognises colours on the ground.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Notebook exercise</p>
    <h2 id="t-cahier2">My MacGyver card</h2>
    <div class="consigne">
      <ol>
        <li>Copy the table: <strong>Part · What it does · What I can do (program or instrument) · Watch out for…</strong></li>
        <li>Fill in one row for 5 parts of the mBot2: CyberPi, ultrasonic sensor, quad RGB sensor, motors, battery. Use the 3D model and the real robot.</li>
        <li>Look at the ELEGOO: for each function in table 4, write one thing it does <strong>better</strong> or <strong>less well</strong> than the mBot2.</li>
        <li>Draw the <strong>information chain</strong> of the robot following a black line (acquire → process → communicate), with the names of the parts.</li>
        <li>Write a sentence that answers the guiding question: “For the rover mission, we mainly need to add … and improve … because …”.</li>
      </ol>
      <p><strong>Challenge:</strong> measure the width of the robot and the diameter of a wheel with a calliper. Compare with the 3D model: which dimension is the most wrong?</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p><strong>Energy option</strong>: the battery stores about 2.5 Ah at 3.7 V, which is roughly 33,000 J. The power of a device is calculated with <strong>P = U × I</strong> (in watts). Look up the current of a running motor and calculate its power. The simulator shows the energy used on a run: try two speeds and compare.</p>
        <p><strong>eDrawings</strong>: in the tree, hide a whole sub-system (right-click, Hide) to see what it covers. Use the measuring tool to compare the dimensions of the model.</p>
        <p><strong>Encoders</strong>: each motor knows how many degrees it has turned. This is what lets the robot move exactly 30 cm. How would it do it without them?</p>
      </div>
    </details>
  </section>
""" + bilan([
    "explain what a technical object and reverse engineering are;",
    "say what does what for each part of the mBot2;",
    "place the parts in the information chain or the energy chain;",
    "compare two robots and say what needs to be added or improved for a mission."], "before acting, I look at what I have: what can the robot do, what can I do with it, what does it lack?")

open(sys.argv[1], "w", encoding="utf-8").write(page(3, "Mission MacGyver", "Mission <span>MacGyver</span>", "about 2 h", contenu, "", style))
