import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE6 = STYLE + """
.niveaux{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}
.niveaux div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 12px;border-top:5px solid #204394}
.niveaux b{display:block;color:#204394}
.chemin{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;counter-reset:c}
.chemin div{background:#204394;color:#fff;border-radius:var(--r);padding:10px 12px;font-weight:600}
.chemin div small{display:block;font-weight:400;opacity:.9}
"""

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">“My lamp gives good light.” Good how?</h2>
    <p class="question" style="margin:0">Two students test the same lamp. One says: “it gives good light”. The other: “it does not give enough light”. Who is right?</p>
    <p>Nobody can decide, because nothing has been <strong>measured</strong>. A designer turns each function into something that can be <strong>checked</strong>: a <strong>criterion</strong> and a <strong>level</strong>. This is the <strong>table of constraints and criteria</strong>, the last piece of the design specification.</p>
    <p class="fil-rouge">What can I act on? On what I wrote in my table. How will I know if I succeeded? By checking each level.</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">Functions you can check</h2>

    <h3>1 · Revision: from the need to the table</h3>
    <div class="chemin">
      <div>1. Statement of need<small>Who? What on? For what purpose? In one sentence.</small></div>
      <div>2. Interactor diagram<small>The object in the centre, the elements around, the MF and the CFs.</small></div>
      <div>3. Table of constraints<small>Each function gets a criterion and a level.</small></div>
    </div>
    <p>The three tools make up the <strong>design specification</strong>. The table takes <strong>the functions of the diagram</strong>, no more, no less.</p>

    <h3>2 · The three words of the table</h3>
    <div class="trois">
      <div><b>Function</b>What the object must do, with a verb (comes from the diagram).<br><em>Not burn the hand.</em></div>
      <div><b>Criterion</b>What you look at or measure to know whether the function is met.<br><em>The temperature of the lampshade.</em></div>
      <div><b>Level</b>The value to reach, with a unit, or a yes/no.<br><em>Less than 40 °C after 1 h.</em></div>
    </div>

    <h3>3 · The desk lamp example</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Function</th><th>Criterion</th><th>Level</th></tr></thead>
        <tbody>
          <tr><td>MF: allow the student to light up their sheet</td><td>Light received by the sheet</td><td>The whole A4 sheet is lit, 40 cm under the lamp</td></tr>
          <tr><td>CF1: plug into the socket</td><td>Length of the cable</td><td>At least 1.5 m</td></tr>
          <tr><td>CF2: stand steadily on the desk</td><td>Tipping over when the head is pushed</td><td>Does not fall, arm fully stretched</td></tr>
          <tr><td>CF4: not burn the hand</td><td>Temperature of the lampshade</td><td>Less than 40 °C after 1 h</td></tr>
        </tbody>
      </table>
    </div>
    <p class="piege"><strong>Trap:</strong> “pretty”, “strong”, “fast” are not levels. Always ask yourself: <em>how will I check it during the test?</em> If you cannot answer, your level is too vague.</p>

    <h3>4 · Option: flexibility</h3>
    <p>Some levels can be negotiated, others cannot. You can show this in a fourth column.</p>
    <div class="niveaux">
      <div><b>F0</b>Compulsory: no tolerance (safety, rules).</div>
      <div><b>F1</b>Hardly negotiable.</div>
      <div><b>F2</b>Negotiable.</div>
      <div><b>F3</b>Very negotiable: a wish.</div>
    </div>

    <h3>5 · And for the robot?</h3>
    <p>In the project, your table will have <strong>4 rows</strong>: the MF and 3 constraints from your diagram. Example row: “CF: respect the time of the event · Criterion: time of the run · Level: less than 2 min”. <strong>This is the table you will test in D</strong>, during the class challenge: write it so that you can check it.</p>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 8 · The table of constraints and criteria</h3>
      <p>The <strong>design specification</strong> brings together three tools: the statement of need, the interactor diagram and the table of constraints and criteria.</p>
      <p>In the table, each <strong>function</strong> of the diagram gets a <strong>criterion</strong> (what I measure or observe) and a <strong>level</strong> (the value to reach, with a unit).</p>
      <p>A good level can be <strong>checked during a test</strong>. Option: <strong>flexibility</strong>, from F0 (compulsory) to F3 (wish).</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="ordre" data-explication="You start from the need, spot the environment, then make each function checkable.">
      <p class="q">1. Put the tools of the design specification back in order.</p>
      <ol>
        <li>Write the statement of need</li>
        <li>Draw the interactor diagram</li>
        <li>Name the main function and the constraints</li>
        <li>Give each function a criterion and a level</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Function|Criterion|Level" data-explication="The function says what to do, the criterion what to measure, the level what value to reach.">
      <p class="q">2. Cheese robot: function, criterion or level?</p>
      <ol>
        <li data-reponse="Function">Get out of the maze</li>
        <li data-reponse="Criterion">Time taken to get out</li>
        <li data-reponse="Level">Less than 90 seconds</li>
        <li data-reponse="Level">No bumps against the walls</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="A level must be checkable during the test: a value and a unit.">
      <p class="q">3. Which level can be checked for “carry the parcel”?</p>
      <div class="choix"><button>The robot carries the parcel well.</button><button>The gripper is strong.</button><button data-ok>The parcel does not fall over a 2 m trip, 3 tests out of 3.</button></div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. True or false?</p>
      <ol>
        <li data-reponse="vrai" data-explication="The table takes the functions of the interactor diagram.">The functions in the table come from the interactor diagram.</li>
        <li data-reponse="faux" data-explication="A constraint from the rules cannot be negotiated: F0.">“Respect the dimensions in the rules” is very negotiable (F3).</li>
        <li data-reponse="vrai" data-explication="In D, you go back to each row and compare the measured result with the level.">This is the table you test at the end of the project.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Notebook exercise</p>
    <h2 id="t-cahier2">The design specification of my object</h2>
    <div class="consigne">
      <ol>
        <li>Go back to the object from your bag in lesson 7 (sentence of need and diagram). Correct them if needed.</li>
        <li>Copy the table <strong>Function · Criterion · Level</strong> with 4 rows: the MF and 3 CFs.</li>
        <li>Under each level, write how you would check it (with what instrument, how many tests).</li>
      </ol>
      <p><strong>Challenge:</strong> add the Flexibility column (F0 to F3) and justify an F0.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p><strong>Putting numbers on it with the simulator</strong>: run your program three times in the simulator and write down the time. You have a realistic basis to set the “time of the run” level.</p>
        <p><strong>An energy constraint</strong>: a heavy instrument makes the motors work harder. You can set a mass level (for example less than 50 g) for the printed instrument.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "name the three tools of the design specification;",
    "give a function a criterion and a level that can be checked;",
    "spot a level that is too vague and correct it;",
    "explain why this table is used to evaluate the robot in D."], "one function, one criterion, one level: if I cannot check it, I rewrite it.")

open(sys.argv[1], "w", encoding="utf-8").write(page(8, "The table of constraints", "The table <span>of constraints</span>", "about 30 min", contenu, "", STYLE6))
