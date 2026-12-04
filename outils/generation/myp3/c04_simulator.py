import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE, prog

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">Five mBot2 robots for the whole class?</h2>
    <p class="question" style="margin:0">There are only a few robots for the whole class. If everyone waits for their turn to try their idea, we will not get far. How can you test a strategy without having the robot in your hands?</p>
    <p>Engineers have the same question: before building a car or a rocket, they make it drive or fly in a <strong>simulator</strong>. It is an <strong>innovation</strong> that changes the way things are produced. You too will program the rover in a simulator, with the same blocks as in mBlock.</p>
    <p class="fil-rouge">What does what? The program decides, the robot obeys. What can I act on? On every block.</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">Block programming</h2>
    <p>A <strong>program</strong> is a sequence of instructions that the CyberPi runs <strong>in order</strong>, from top to bottom. In mBlock, each instruction is a <strong>block</strong> that you snap together.</p>
    <div class="outil">
      <a href="simulator.html" target="_blank" rel="noopener"><b>🤖 Open the simulator</b>Blocks on the left, the field on the right. Your work is kept in this browser; “Save” puts it in a file.</a>
    </div>

    <h3>1 · The block families</h3>
    <div class="familles">
      <div style="--c:#E0A800"><b>Events</b>The start: “when ▶ Run is clicked”. Without it, nothing starts.</div>
      <div style="--c:#4C6EF5"><b>Movement</b>Move forward, backward, turn: in seconds, centimetres or degrees.</div>
      <div style="--c:#12B886"><b>Sensors</b>Ultrasonic distance, black line, colour: what the robot senses.</div>
      <div style="--c:#F08C00"><b>Control</b>Repeat, if… then, wait until: the logic of the program.</div>
      <div style="--c:#AE3EC9"><b>Light and sound</b>LEDs, screen, notes: what the robot shows the audience.</div>
    </div>

    <h3>2 · The three basic structures</h3>
    <div class="trois">
      <div><b>The sequence</b>The blocks run one after the other.""" + prog(["when ▶ Run is clicked", "move forward 30 cm", "turn right by 90 °", "move forward 30 cm"]) + """</div>
      <div><b>The loop</b>Blocks are repeated a number of times, or forever.""" + prog(["when ▶ Run is clicked", "repeat 4 times", "    move forward 30 cm", "    turn right by 90 °"]) + """</div>
      <div><b>The condition</b>The robot chooses according to what a sensor measures.""" + prog(["when ▶ Run is clicked", "forever", "    if distance (cm) &lt; 10 then", "        turn right by 90 °", "    else", "        move forward at 50 % power"]) + """</div>
    </div>
    <p class="piege"><strong>Trap no. 1</strong>: an “if” placed only once at the start is tested <strong>only once</strong>. For the robot to keep watching, the “if” must be <strong>inside a loop</strong>, or you need “wait until…”.</p>

    <h3>3 · From the idea to the program: the flowchart</h3>
    <p>Before snapping blocks together, you draw your strategy as a <strong>flowchart</strong>: a rectangle for an action, a diamond for a question (yes / no), arrows for the order.</p>
    <figure class="algo">
      <svg viewBox="0 0 520 300" role="img" aria-label="Flowchart: start, move forward, obstacle closer than 10 cm? if yes turn right, if no go back to move forward">
        <defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#52607A"/></marker></defs>
        <rect x="190" y="10" width="140" height="38" rx="19" fill="#E0A800"/><text x="260" y="34" text-anchor="middle" fill="#fff" font-weight="700">Start</text>
        <rect x="190" y="78" width="140" height="40" rx="6" fill="#4C6EF5"/><text x="260" y="103" text-anchor="middle" fill="#fff">Move forward</text>
        <polygon points="260,148 360,192 260,236 160,192" fill="#F08C00"/><text x="260" y="188" text-anchor="middle" fill="#fff" font-size="13">Obstacle closer</text><text x="260" y="204" text-anchor="middle" fill="#fff" font-size="13">than 10 cm?</text>
        <rect x="400" y="172" width="110" height="40" rx="6" fill="#4C6EF5"/><text x="455" y="197" text-anchor="middle" fill="#fff">Turn</text>
        <path d="M260 48V76M260 118V146M360 192H398" stroke="#52607A" stroke-width="2" fill="none" marker-end="url(#f)"/>
        <path d="M160 192H110V98H188" stroke="#52607A" stroke-width="2" fill="none" marker-end="url(#f)"/>
        <path d="M455 212V270H60V98H188" stroke="#52607A" stroke-width="2" fill="none"/>
        <text x="372" y="184" font-size="13" fill="#52607A">yes</text><text x="122" y="184" font-size="13" fill="#52607A">no</text>
      </svg>
    </figure>

    <h3>4 · Test, observe, correct</h3>
    <ol class="etapes-test">
      <li><b>I predict</b> what the robot should do.</li>
      <li><b>I run it</b> and observe: does the robot do what I predicted?</li>
      <li><b>I change only one thing</b> (a value, a block), then I run it again.</li>
      <li><b>I write down</b> what worked in my test log.</li>
    </ol>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 4 · Block programming in the simulator</h3>
      <p>A <strong>program</strong> is a sequence of instructions run in order. It always starts with an <strong>Event</strong> block.</p>
      <p>Three structures: the <strong>sequence</strong> (one after the other), the <strong>loop</strong> (repeat), the <strong>condition</strong> (if… then… else, according to a sensor).</p>
      <p>An “if” that must keep watching goes <strong>inside a loop</strong>.</p>
      <p>Before programming, I draw a <strong>flowchart</strong>. To test: I predict, I run, I change <strong>only one thing</strong>, I write it down.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="qcm" data-explication="4 times: moving forward 30 cm then turning 90° draws the 4 sides of a square.">
      <p class="q">1. With the program “repeat 4 times: move forward 30 cm, turn right by 90°”, the robot…</p>
      <div class="choix"><button>goes straight ahead for 120 cm</button><button data-ok>draws a square with 30 cm sides</button><button>turns on the spot 4 times</button></div>
    </div>

    <div class="exo" data-type="qcm" data-explication="Without a loop, the distance is measured only once, at the start, when the wall is still far away.">
      <p class="q">2. “move forward at 50 %; if distance &lt; 10 then stop the motors”: the robot crashes into the wall. Why?</p>
      <div class="choix"><button>The sensor is broken</button><button data-ok>The “if” is tested only once: a loop is missing</button><button>10 cm is too far for the sensor</button></div>
    </div>

    <div class="exo" data-type="associer" data-options="Events|Movement|Sensors|Control" data-explication="Each family has its colour in mBlock: this helps you read a program.">
      <p class="q">3. Which family does each block belong to?</p>
      <ol>
        <li data-reponse="Events">when ▶ Run is clicked</li>
        <li data-reponse="Movement">turn left by 90 °</li>
        <li data-reponse="Sensors">ultrasonic distance (cm)</li>
        <li data-reponse="Control">forever</li>
        <li data-reponse="Control">wait until…</li>
      </ol>
    </div>

    <div class="exo" data-type="ordre" data-explication="Start, move forward, wait until you are close to the wall, stop, then signal with the LEDs.">
      <p class="q">4. The robot must move forward, stop 10 cm from the wall, then turn its LEDs red. Put the blocks back in order.</p>
      <ol>
        <li>when ▶ Run is clicked</li>
        <li>move forward at 50 % power</li>
        <li>wait until distance &lt; 10 cm</li>
        <li>stop the motors</li>
        <li>turn the LEDs red</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercise in the simulator and the notebook</p>
    <h2 id="t-cahier2">My first three challenges</h2>
    <div class="consigne">
      <ol>
        <li>Field <strong>Training: follow a line</strong>. Make the robot draw a square, then a triangle (what angle?).</li>
        <li>Same field: the robot moves forward and stops 10 cm from the wall, then turns on its LEDs. Draw the flowchart in your notebook first.</li>
        <li>Field <strong>Rover: crossing the rock field</strong>: run the starter program several times. The rocks move: why can a program like “move forward 50 cm, turn…” not work? Draw the flowchart of a strategy that uses the <strong>ultrasonic sensor</strong>, then program it.</li>
        <li>Has your rover arrived? Add “wait until probe L1 sees colour blue” so that it stops in the base and announces it on the screen.</li>
        <li>Write in your test log: what I changed · what I observed · what I keep.</li>
      </ol>
      <p><strong>Challenge:</strong> switch to 13 rocks. Does your rover still reach the base? How many bumps? Change only one thing at a time to bring this number down.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p><strong>Variables</strong>: a variable is a box that keeps a number (a turn counter, a score). Try counting how many rocks the rover has gone around.</p>
        <p><strong>Following a line</strong>: on the training field, make the robot follow the black line with probes L1 and R1.</p>
        <p><strong>The limits of the simulator</strong>: the real floor is more or less slippery, the light changes, the battery runs down. A program that works in the simulator will have to be <strong>adjusted</strong> on the real robot: that is lesson 5.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "read a block program and say what the robot will do;",
    "use a sequence, a loop and a condition;",
    "put a sensor test inside a loop;",
    "draw a flowchart before programming."], "I draw my idea, I program it, I test it by changing only one thing at a time.")

open(sys.argv[1], "w", encoding="utf-8").write(page(4, "Programming in the simulator", "Programming <span>in the simulator</span>", "about 1 h", contenu, "", STYLE))
