import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE, prog

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">It worked in the simulator!</h2>
    <p class="question" style="margin:0">Your rover crossed the rock field every time in the simulator. On the real table, it scrapes a rock at the second turn and does not turn enough. What happened?</p>
    <p>The simulator is a <strong>model</strong>: it simplifies reality. The real floor is slippery, the light changes, the battery runs down, the wheels are never perfect. Going from the simulator to the robot is another <strong>production method</strong>: you <strong>adjust</strong> the program through real tests.</p>
    <p class="fil-rouge">What does what? The real robot reveals what the simulator hides. What can I act on? On the settings, one by one.</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">From the simulator to the real mBot2</h2>

    <h3>1 · Sending the program to the robot</h3>
    <ol class="etapes-test">
      <li>In <strong>mBlock</strong>, add the <strong>CyberPi</strong> device and the <strong>mBot2</strong> extension.</li>
      <li>Copy your program from the simulator: the blocks have almost the same names.</li>
      <li>Plug in the robot with USB (or use Bluetooth), switch it on, click <strong>Connect</strong>.</li>
      <li>Choose <strong>Upload</strong> mode, then click <strong>Upload</strong>: the program is copied into the CyberPi. The robot can then run without a cable.</li>
    </ol>
    <p class="piege"><strong>Before each test</strong>: battery charged, robot placed at the same starting point, facing the same direction. Otherwise, you will not know whether it is your program or the start that changed.</p>

    <h3>2 · Why the real robot does not do the same</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>What I observe</th><th>Likely cause</th><th>What I adjust</th></tr></thead>
        <tbody>
          <tr><td>It does not go as far as planned</td><td>The wheels slip, the floor slows it down, the robot is heavy</td><td>The distance in cm, or a lower speed</td></tr>
          <tr><td>It turns too much or not enough</td><td>The wheels slip during the turn</td><td>The angle (88° instead of 90°, for example)</td></tr>
          <tr><td>It does not see the line</td><td>The light in the room, the height of the sensor</td><td>Calibrate the quad RGB sensor (button on the sensor)</td></tr>
          <tr><td>It stops too late in front of a rock</td><td>It goes too fast, the sensor measures less often</td><td>A larger stopping distance or a lower speed</td></tr>
          <tr><td>It gets slower and slower</td><td>The battery is running down</td><td>Recharge, make the instrument lighter</td></tr>
        </tbody>
      </table>
    </div>

    <h3>3 · Fine-tuning with a method</h3>
    <ol class="etapes-test">
      <li><b>I do a test</b> and I measure the result (in cm, in seconds, success or not).</li>
      <li><b>I change only one value</b>: otherwise I do not know which one mattered.</li>
      <li><b>I repeat the test</b> three times: a single test can be misleading.</li>
      <li><b>I write it down</b> in my test log.</li>
    </ol>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Test</th><th>What I changed</th><th>Measured result</th><th>Keep it?</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Program from the simulator, turn by 90°</td><td>The robot turns about 80°</td><td>No</td></tr>
          <tr><td>2</td><td>Turn by 98°</td><td>The robot turns correctly (3 tests out of 3)</td><td>Yes</td></tr>
        </tbody>
      </table>
    </div>

    <h3>4 · Two production methods to compare</h3>
    <div class="trois">
      <div><b>Programming directly on the robot</b>Realistic straight away, but you have to wait for your turn, and each test takes time.</div>
      <div><b>Testing first in the simulator</b>Fast, nothing breaks, everyone at the same time, but you then have to adjust on the real robot.</div>
    </div>
    <p>Keep your measurements: at the end of the project, you will compare these two methods. This is how you explore the statement of inquiry: <em>innovations influence production methods</em>.</p>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 5 · From the simulator to the real robot</h3>
      <p>The simulator is a <strong>model</strong> that simplifies reality. On the real robot, the floor, the light, the weight and the battery change the result.</p>
      <p>To <strong>fine-tune</strong>: same start, battery charged; I change <strong>only one value</strong>; I repeat the test <strong>three times</strong>; I write it down in my <strong>test log</strong>.</p>
      <p>The simulator and the real robot are two <strong>production methods</strong>: I keep my measurements to compare them.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="ordre" data-explication="You send the program, do the test, write it down, then change only one value before starting again.">
      <p class="q">1. Put the fine-tuning back in order.</p>
      <ol>
        <li>Upload the program to the CyberPi</li>
        <li>Place the robot at the starting point and run the test</li>
        <li>Measure and write the result in the log</li>
        <li>Change only one value in the program</li>
        <li>Start again until you get the result you want</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="The floor or the wheels|The light|The battery" data-explication="Each difference has a physical cause: finding it tells you what to adjust.">
      <p class="q">2. What is the most likely cause?</p>
      <ol>
        <li data-reponse="The floor or the wheels">The robot turns 80° instead of 90°.</li>
        <li data-reponse="The light">The robot can no longer see the line near the window.</li>
        <li data-reponse="The battery">The robot is slower at the end of the lesson than at the start.</li>
        <li data-reponse="The floor or the wheels">The robot moves 26 cm instead of 30 cm.</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">3. True or false?</p>
      <ol>
        <li data-reponse="faux" data-explication="If you change several things, you do not know which one improved (or spoiled) the result.">To go faster, I change three values between two tests.</li>
        <li data-reponse="vrai" data-explication="A single test can be luck; three tests show whether the setting is reliable.">I repeat each test several times before drawing a conclusion.</li>
        <li data-reponse="vrai" data-explication="In Upload mode, the program stays in the CyberPi: the cable is no longer needed.">After uploading, the robot can run without a cable.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercise on the robot and in the notebook</p>
    <h2 id="t-cahier2">My test log</h2>
    <div class="consigne">
      <ol>
        <li>Copy the table: <strong>Test · What I changed · Measured result · Keep it?</strong></li>
        <li>Upload your “30 cm square” program. Measure the gap between the starting point and the finishing point.</li>
        <li>Adjust the angle then the distance, one value at a time, until the gap is less than 3 cm, three times in a row.</li>
        <li>Write two sentences: one advantage of the simulator, one advantage of the real robot, with a measurement for each.</li>
      </ol>
      <p><strong>Challenge:</strong> while you wait for your turn, prepare the next version of your program in the simulator.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p><strong>Live mode</strong>: the robot stays connected and obeys each click straight away. Handy for trying a block, but the robot cannot move away from the computer.</p>
        <p><strong>Encoders</strong>: “move forward 30 cm” uses the motors' encoders. “Move forward for 1 s” depends on the battery. Which one is more reliable? Measure it.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "upload a program to the mBot2;",
    "explain why the real robot does not do exactly the same as the simulator;",
    "fine-tune by changing only one value at a time;",
    "keep a test log with measurements."], "the simulator saves me time, the real robot tells me the truth: I adjust with measurements.")

open(sys.argv[1], "w", encoding="utf-8").write(page(5, "From the simulator to the real robot", "From the simulator <span>to the real robot</span>", "about 30 min", contenu, "", STYLE))
