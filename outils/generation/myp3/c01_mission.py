import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE1 = STYLE + """
.message{background:#1B2440;color:#E8ECF5;border-radius:var(--r);padding:16px 18px;font-family:var(--f-mono,Consolas,monospace);font-size:.95rem;line-height:1.6}
.message b{color:#FFC98A}
.epreuves{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.epreuves div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;border-top:6px solid #E07B12}
.epreuves b{display:block;color:#204394;font-size:1.05rem}
.epreuves small{display:block;margin-top:4px;color:#5A6275}
.phrase{background:#fff;border:2px dashed #E07B12;border-radius:var(--r);padding:12px 16px;font-size:1.08rem}
.phrase b{color:#204394}
"""

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">The Mars base is calling for help</h2>
    <p class="message">📡 Message received from base Ares-3, planet Mars.<br>“This is the base. Our old rover has broken down. A new rover has just arrived, but <b>nothing is ready: it has no program, no tool and no body design</b>. The astronauts cannot go outside: a storm is coming. Can you prepare it from Earth?”</p>
    <p>The new rover is our robot. Throughout the course, you will prepare it <strong>step by step, with the class</strong>. This way you will learn a method that you will use again, on your own, later in the project.</p>
    <p class="fil-rouge">What is the problem? Who is it important for? What will we have to do?</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">Understand a problem before acting</h2>

    <h3>1 · The mission: four challenges</h3>
    <div class="epreuves">
      <div><b>🪨 Crossing the rock field</b>Reach the base on its own. The rocks move to a new place at each attempt.<small>Autonomous program, ultrasonic sensor.</small></div>
      <div><b>🧪 The sample</b>Go and fetch a sample and bring it back to the base.<small>Remote control, 3D-printed scoop.</small></div>
      <div><b>📡 The signal</b>On arrival, send a signal of lights and sounds, in rhythm.<small>LEDs, sounds, timing.</small></div>
      <div><b>🎨 The body design</b>A strong rover that people recognise and like.<small>Design, fixings, dimensioned drawing.</small></div>
    </div>

    <h3>2 · The problem, in one sentence</h3>
    <p>A design problem says <strong>what is wrong</strong> today, and <strong>for whom</strong>. It does not give the solution yet.</p>
    <p class="phrase">The Mars base <b>needs</b> a rover that crosses the rock field on its own, brings back a sample and sends a signal, <b>but</b> nothing is ready: the rover has no program, no tool and no body design.</p>
    <p class="piege"><strong>Trap:</strong> “I am going to make a super scoop” is not a problem: it is already a solution. We will look for solutions later.</p>

    <h3>3 · Why is it important, and for whom?</h3>
    <div class="trois">
      <div><b>The astronauts</b>They cannot go outside during the storm: the rover works for them.</div>
      <div><b>The base</b>Without samples, the base cannot do its research.</div>
      <div><b>Our team</b>We must deliver a rover that is ready and reliable, on time.</div>
    </div>

    <h3>4 · Two ways of producing</h3>
    <p>To prepare the rover, we will compare two <strong>production methods</strong>:</p>
    <div class="trois">
      <div><b>The program</b>Try it directly on the robot, or test it first in a <strong>simulator</strong>.</div>
      <div><b>The tool</b>Make it by hand (cardboard, wood), or model it and <strong>3D print</strong> it.</div>
    </div>
    <p>The simulator and 3D printing are <strong>innovations</strong>. Do they change the way we produce? That is the question of the whole unit.</p>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 1 · Launching the rover mission</h3>
      <p>A <strong>design problem</strong> says what is wrong today and for whom. It does not give the solution.</p>
      <p>Our problem: the Mars base needs a rover for four challenges, but <strong>nothing is ready</strong> (no program, no tool, no body design).</p>
      <p>It is important for the <strong>astronauts</strong>, the <strong>base</strong> and our <strong>team</strong>.</p>
      <p>We will compare two production methods: testing on the robot or in a simulator; making by hand or 3D printing.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="qcm" data-explication="A problem says what is missing and for whom. The other two sentences are already solutions.">
      <p class="q">1. Which of these sentences is a problem, and not a solution?</p>
      <div class="choix"><button>I am going to print a giant scoop.</button><button data-ok>The base needs a rover, but it has no program.</button><button>The rover will drive at full speed.</button></div>
    </div>

    <div class="exo" data-type="associer" data-options="Ultrasonic sensor|Remote control and scoop|LEDs and sounds|Design and fixings" data-explication="Each challenge uses a different part of the robot.">
      <p class="q">2. What is used most in each challenge?</p>
      <ol>
        <li data-reponse="Ultrasonic sensor">Crossing the rock field</li>
        <li data-reponse="Remote control and scoop">The sample</li>
        <li data-reponse="LEDs and sounds">The signal</li>
        <li data-reponse="Design and fixings">The body design</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">3. True or false?</p>
      <ol>
        <li data-reponse="vrai" data-explication="You can try quickly and often, without waiting for your turn on the robot.">The simulator is an innovation that changes the way we program.</li>
        <li data-reponse="faux" data-explication="First we understand the problem. The solution comes after.">A designer starts by making something, then looks at what it is for.</li>
        <li data-reponse="vrai" data-explication="You draw the part on the computer, then the printer makes it.">To 3D print a tool, you must model it first.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Notebook exercise</p>
    <h2 id="t-cahier2">The problem, in my own words</h2>
    <div class="consigne">
      <ol>
        <li>Rewrite the base's problem in your own words, in one or two sentences.</li>
        <li>Give two reasons why this problem is important, and for whom.</li>
        <li>For each challenge, write what seems most difficult to you.</li>
      </ol>
      <p><strong>Challenge:</strong> which of the two production methods do you think will save the team the most time? Write down your prediction: we will check it at the end of the unit.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p><strong>Real rovers</strong>: on Mars, a command sent from Earth takes between 4 and 24 minutes to arrive. Driving live is impossible: rovers must be able to move between rocks on their own. Find the name of a Mars rover and the tools it carries.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "say what the mission's problem is, without giving a solution;",
    "explain who this problem is important for;",
    "name the four challenges and what they require;",
    "name two production methods that we are going to compare."], "before looking for a solution, I state the problem clearly and who it matters to.")

open(sys.argv[1], "w").write(page(1, "Launching the rover mission", "Launching the <span>rover mission</span>", "about 30 min", contenu, "", STYLE1))
