import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE, prog

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">The rover needs a driver</h2>
    <p class="question" style="margin:0">In the sample event, you have to go and get it between the rocks and bring it back to the base. It is placed at random: it is impossible to plan everything. Who drives?</p>
    <p>This time, <strong>you</strong> do. The robot obeys the buttons of a <strong>remote control</strong> (the keyboard, a tablet or a smartphone). But a good driver does not do everything by hand: they <strong>pre-program</strong> some actions to go faster and make fewer mistakes.</p>
    <p class="fil-rouge">What does what? The driver decides, the program carries out. What can I act on? On what each button does.</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">One button = one event</h2>
    <p>Until now, your program had only one start: “when ▶ Run is clicked”. With a remote control, each button is an <strong>event</strong>: you write a small program under each button.</p>
    <div class="trois">
      <div><b>Forward and backward</b>""" + prog(["when the ↑ key is pressed", "move forward 10 cm"]) + prog(["when the ↓ key is pressed", "move backward 10 cm"]) + """</div>
      <div><b>Turning</b>""" + prog(["when the ← key is pressed", "turn left by 15 °"]) + prog(["when the → key is pressed", "turn right by 15 °"]) + """</div>
      <div><b>The scoop-gripper</b>""" + prog(["when the 1 key is pressed", "close the gripper (grab the object)"]) + prog(["when the 2 key is pressed", "open the gripper (drop the object)"]) + """</div>
    </div>
    <div class="outil">
      <a href="simulator.html" target="_blank" rel="noopener"><b>🤖 Try it on the “Rover: the sample” field</b>The arrow keys and keys 1 to 4 on the keyboard (or the buttons on the screen) are the remote control.</a>
    </div>

    <h3>1 · Drive by hand or pre-program?</h3>
    <p>A <strong>pre-programmed action</strong> is a sequence of blocks started by a single button. Example: key 3 drops the sample and turns round.</p>
    """ + prog(["when the 3 key is pressed", "open the gripper (drop the object)", "move backward 10 cm", "turn right by 180 °", "turn the LEDs green"]) + """
    <div class="trois" style="margin-top:12px">
      <div><b>By hand</b>I adapt to the unexpected (a sample near a rock), but I am slower and can make mistakes.</div>
      <div><b>Pre-programmed</b>Fast, precise and always the same, but you must have planned the situation and set the values.</div>
      <div><b>The good driver</b>Combines both: drives by hand and keeps 2 or 3 pre-programmed actions for repeated moves.</div>
    </div>

    <h3>2 · With the real robot</h3>
    <p>The mBot2 has no infrared remote control receiver. It is driven:</p>
    <ul>
      <li>from <strong>mBlock</strong>, in <strong>Live</strong> mode: a sprite receives the keyboard keys and sends a message to the robot (USB cable or Bluetooth);</li>
      <li>or from the <strong>app</strong> on a tablet or smartphone, with Bluetooth.</li>
    </ul>
    <p>Your teacher will tell you which one we use in class. In both cases, the logic is the same: <strong>one button, one small program</strong>.</p>

    <h3>3 · Setting the precision</h3>
    <p>Steps that are too big (move forward 30 cm, turn 90°) make driving rough; steps that are too small make it slow. Try several values and keep the ones that let you catch the sample first time.</p>

    <h3>4 · The signal: light, sound and rhythm</h3>
    <p>Once at the base, the rover sends a <strong>signal</strong>: a sequence of colours and notes, <strong>in rhythm</strong>. The block “wait for the next beat of the music” times each move on the beat (100 beats per minute).</p>
    """ + prog(["when ▶ Run is clicked", "repeat 3 times", "    turn the LEDs red", "    play note C for 0.25 s", "    wait for the next beat of the music", "    turn the LEDs green", "    play note G for 0.25 s", "    wait for the next beat of the music", "turn off the LEDs"]) + """
    <div class="outil">
      <a href="simulator.html" target="_blank" rel="noopener"><b>📡 Try it on the “Rover: the signal” field</b>The simulator plays the beat: check that your rover stays in rhythm.</a>
    </div>
    <p class="piege"><strong>In rhythm</strong> does not mean “fast”: each change of colour or note must fall on a beat. A note that is too long shifts everything else.</p>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 6 · The remote control and the signal</h3>
      <p>With a remote control, each button is an <strong>event</strong>: I write a small program under each button.</p>
      <p>A <strong>pre-programmed action</strong> starts a sequence of blocks with a single button: faster and more precise, but it must have been planned.</p>
      <p>Driving by hand lets you <strong>adapt</strong>; pre-programming lets you be <strong>fast and consistent</strong>. The good driver combines both.</p>
      <p>A <strong>signal</strong> is a sequence of lights and sounds. To keep it <strong>in rhythm</strong>, I wait for the next beat between two moves.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="move forward|move backward|turn left|turn right|close the gripper" data-explication="One button = one event = one small program.">
      <p class="q">1. Program the rover's remote control.</p>
      <ol>
        <li data-reponse="move forward">Key ↑</li>
        <li data-reponse="move backward">Key ↓</li>
        <li data-reponse="turn left">Key ←</li>
        <li data-reponse="turn right">Key →</li>
        <li data-reponse="close the gripper">Key 1</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="A pre-programmed action chains several blocks with a single button.">
      <p class="q">2. Which one is a pre-programmed action?</p>
      <div class="choix"><button>Key ↑: move forward 10 cm</button><button data-ok>Key 3: open the gripper, move back, turn round</button><button>Key 1: close the gripper</button></div>
    </div>

    <div class="exo" data-type="associer" data-options="By hand|Pre-programmed" data-explication="The hand adapts; pre-programmed is fast and consistent.">
      <p class="q">3. Which solution has this advantage?</p>
      <ol>
        <li data-reponse="By hand">Going round a rock near the sample</li>
        <li data-reponse="Pre-programmed">Making exactly the same U-turn every time</li>
        <li data-reponse="Pre-programmed">Saving time on a repeated move</li>
        <li data-reponse="By hand">Catching the sample after it has slipped</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercise in the simulator and the notebook</p>
    <h2 id="t-cahier2">My rover remote control</h2>
    <div class="consigne">
      <ol>
        <li>Field <strong>Rover: the sample</strong>: program the four arrow keys and keys 1 and 2 (gripper).</li>
        <li>Bring the sample back by hand and write down your time.</li>
        <li>Create a pre-programmed action (key 3 or 4) for a move you repeat often. Play again and write down your time.</li>
        <li>In the notebook: draw your remote control (one box per button, what it does) and compare your two times in one sentence.</li>
      </ol>
      <p><strong>Challenge:</strong> field <strong>Rover: the signal</strong>. Program a signal of 3 colours and 3 notes, in rhythm, lasting less than 20 seconds.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p><strong>Automatic return</strong>: create a pre-programmed action that brings the rover back to the base while watching the ultrasonic sensor. The driver only has to press one button.</p>
        <p><strong>Driver and co-driver</strong>: in pairs, one drives, the other guides and keeps an eye on the time. That is real teamwork.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "program a button with an event block;",
    "create a pre-programmed action started by a single button;",
    "compare driving by hand and pre-programmed actions;",
    "set the size of the steps to drive precisely;",
    "program a signal of lights and sounds in rhythm."], "one button, one small program: I drive by hand and pre-program the repeated moves.")

open(sys.argv[1], "w", encoding="utf-8").write(page(6, "The remote control and the signal", "The remote control <span>and the signal</span>", "about 30 min", contenu, "", STYLE))
