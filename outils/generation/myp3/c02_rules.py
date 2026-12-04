import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE8 = STYLE + """
.epreuves{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.epreuves div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;border-top:6px solid #25AAE2}
.epreuves b{display:block;color:#204394;font-size:1.05rem}
.epreuves small{display:block;margin-top:4px;color:#5A6275}
.tri{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.tri div{border-radius:var(--r);padding:12px 14px;color:#fff;font-weight:600}
.tri small{display:block;font-weight:400;opacity:.92;margin-top:4px}
.revele{background:#204394;color:#fff;border-radius:var(--r);padding:16px 18px;font-size:1.08rem;line-height:1.5}
.revele b{color:#8FD3F4}
"""

contenu = """
  <section id="commencer" data-menu="Getting started" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Getting started</p>
    <h2 id="t-accroche">What exactly is my mission?</h2>
    <p class="question" style="margin:0">The base has sent us the rules of the mission. Do we read them once… and rush in? Or do we go through them with a magnifying glass?</p>
    <p>A player rushes in. A <strong>designer</strong> reads the rules closely, asks the right questions, then looks for the answers in the right place. Today, <strong>you</strong> write the questions. Nobody gives you the list.</p>
    <p class="fil-rouge">What exactly must I do in each event? What is allowed, forbidden, counted? Where can I find each answer?</p>
  </section>

  <section id="essentiel" data-menu="Key ideas" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> Key ideas</p>
    <h2 id="t-essentiel">The rules up close</h2>

    <h3>1 · The rules of the rover mission</h3>
    <div class="epreuves">
      <div><b>🪨 Rock field</b>Field of 2.4 m × 1.4 m. Start on the left, blue base on the right. 7 to 13 rocks placed at random before each run.<small>2 minutes at most. Nobody touches the rover. One point lost per bump.</small></div>
      <div><b>🧪 Sample</b>The driver drives the rover with the remote control to the sample, placed at random, and brings it back to the base.<small>3 minutes at most. Points only if the sample is put down in the base.</small></div>
      <div><b>📡 Signal</b>Once at the base, the rover sends a signal: at least 3 colours and 3 notes, in rhythm (100 beats per minute).<small>20 seconds at most.</small></div>
      <div><b>🎨 Look</b>A jury marks the strength, the look of the rover and how clean the fixings are. A dimensioned drawing of each added part is required.<small>Equipped rover: 25 cm × 25 cm × 30 cm at most.</small></div>
    </div>
    <p>Every word counts: “at most”, “only if”, “nobody touches”… This is where lost points hide.</p>
    <p>Above is a summary. <strong>The full rules</strong> are in four PDF files: these are the ones we read up close.</p>
    <div class="outil">
      <a href="regulations/rules-1-rock-field.pdf" target="_blank" rel="noopener"><b>📄 Rules 1</b>Crossing the rock field</a>
      <a href="regulations/rules-2-sample.pdf" target="_blank" rel="noopener"><b>📄 Rules 2</b>The sample</a>
      <a href="regulations/rules-3-signal.pdf" target="_blank" rel="noopener"><b>📄 Rules 3</b>The signal</a>
      <a href="regulations/rules-4-look.pdf" target="_blank" rel="noopener"><b>📄 Rules 4</b>The look of the rover</a>
    </div>
    <p><strong>Reading together</strong>: each team member becomes the <strong>expert of one event</strong>. They read the whole of their rules, underline the numbers and what is forbidden, then explain them to the others in 2 minutes.</p>

    <h3>2 · Step 1: I empty my bag of questions</h3>
    <p>For 5 minutes, everyone writes <strong>all</strong> the questions that come to mind, without sorting. To help you, think of these families:</p>
    <div class="familles">
      <div style="--c:#204394"><b>Rules and events</b>How much time? How many points? What is forbidden?</div>
      <div style="--c:#25AAE2"><b>Field</b>What size? What colours? How many rocks, what size?</div>
      <div style="--c:#2E8B57"><b>The robot and its limits</b>What does the sensor see? What speed? How long does the battery last?</div>
      <div style="--c:#7A4DB3"><b>Time and equipment</b>How many lessons? How many robots for the class? When can we print?</div>
      <div style="--c:#C0392B"><b>What I can act on</b>The program? An instrument? The settings? The driving?</div>
      <div style="--c:#1A8FA8"><b>The audience</b>What do the base, the jury, the astronauts expect?</div>
    </div>

    <h3>3 · Step 2: I sort</h3>
    <div class="tri">
      <div style="background:#204394">Essential<small>Without the answer, I cannot take part. I look for it first.</small></div>
      <div style="background:#25AAE2">Useful<small>The answer helps me do better.</small></div>
      <div style="background:#7F8A9E">Bonus<small>To go further if I have time.</small></div>
    </div>

    <h3>4 · Step 3: where and how can I find each answer?</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Source</th><th>What you find there</th><th>Example question</th></tr></thead>
        <tbody>
          <tr><td>The rules</td><td>Events, dimensions, time, points, what is forbidden</td><td>What is the maximum size of the equipped robot?</td></tr>
          <tr><td>The simulator</td><td>Quick tests of programs and strategies</td><td>Which strategy crosses the rock field fastest?</td></tr>
          <tr><td>The robot (and the 3D page)</td><td>Parts, sensors, real measurements</td><td>Where can I fix an instrument?</td></tr>
          <tr><td>The internet</td><td>Videos of rovers, ideas for instruments</td><td>What scoops have engineers invented?</td></tr>
          <tr><td>Classmates and teacher</td><td>Experience, how the class is organised</td><td>When will we be able to print?</td></tr>
        </tbody>
      </table>
    </div>
    <p class="piege"><strong>A good question</strong> has an answer you can find. “Will our rover be the best?” has no answer. “How long does our rover take to cross the rock field in the simulator?” has one.</p>
  </section>

  <section id="a-ecrire" data-menu="Notebook" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> Write in your notebook</p>
    <div class="cahier">
      <h3 id="t-cahier">Lesson 2 · What exactly is my mission? The rules up close</h3>
      <p>Before acting, a designer <strong>reads the rules up close</strong> and <strong>writes their questions</strong> (rules, field, robot, time and equipment, what they can act on, audience).</p>
      <p>They <strong>sort</strong> them: essential, useful, bonus.</p>
      <p>For each one, they note <strong>where</strong> to look for the answer (rules, simulator, robot, internet, classmates, teacher) and in what order.</p>
      <p>A good question has an answer you can find.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Online exercises" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Online exercises</p>
    <h2 id="t-exos">Your turn</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Rules and events|Field|The robot and its limits|What I can act on" data-explication="Sorting your questions by family helps you not to forget any topic.">
      <p class="q">1. Put each question in its family.</p>
      <ol>
        <li data-reponse="Rules and events">How many points do you lose for each bump against a rock?</li>
        <li data-reponse="Field">How many rocks are there on the field?</li>
        <li data-reponse="The robot and its limits">At what distance does the ultrasonic sensor see a rock?</li>
        <li data-reponse="What I can act on">Can I add a scoop to the front of the rover?</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="The rules|The simulator|The robot|The teacher" data-explication="Each question has its best source: that is where you look first.">
      <p class="q">2. Where should you look for the answer first?</p>
      <ol>
        <li data-reponse="The rules">Does the equipped robot have a maximum size?</li>
        <li data-reponse="The simulator">Is going round the rocks on the left faster than on the right?</li>
        <li data-reponse="The robot">Does my program work on the real table?</li>
        <li data-reponse="The teacher">How many robots will the class have during the tests?</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="A good question has an answer you can look for and check.">
      <p class="q">3. Which one is a good research question?</p>
      <div class="choix"><button>Will our rover be the best?</button><button data-ok>How much time do we have to bring back the sample?</button><button>Is the robot good?</button></div>
    </div>

    <div class="exo" data-type="ordre" data-explication="First you write without holding back, then you sort, then you find where to look for the answers.">
      <p class="q">4. Put the process back in order.</p>
      <ol>
        <li>Write all your questions, without sorting</li>
        <li>Put them in families</li>
        <li>Sort them: essential, useful, bonus</li>
        <li>Note where to find each answer</li>
        <li>Search, starting with the essential ones</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Notebook exercise" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Notebook exercise, in teams</p>
    <h2 id="t-cahier2">Our list before the mission</h2>
    <div class="consigne">
      <ol>
        <li>As a team, write at least <strong>10 questions</strong> in 5 minutes, without sorting.</li>
        <li>Cross out the ones that cannot be answered, and rewrite them better.</li>
        <li>Copy the table: <strong>Question · Family · Essential / useful / bonus · Where to look</strong>.</li>
        <li>Circle the 3 essential questions: these are the ones you will research first.</li>
      </ol>
      <p><strong>Challenge:</strong> look for the answer to one question right now with the simulator, and write it down.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Going further" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Going further</summary>
      <div class="dedans">
        <p class="revele">You have just prepared <b>your sorted list of questions</b>, with, for each one, where to look for the answer. In the project, you will do the same thing again, on your own, for another challenge.</p>
        <p><strong>A trap in the rules</strong>: read the signal event again. What happens if the rover plays 3 notes but only 2 colours?</p>
      </div>
    </details>
  </section>
""" + bilan([
    "write useful questions before starting a project;",
    "put them in families and sort them by importance;",
    "choose, for each question, the source where to look for the answer;",
    "recognise a question that can really be answered."], "before acting, I go through the rules up close: I know what I need to know and where to find it.")

open(sys.argv[1], "w", encoding="utf-8").write(page(2, "The rules up close", "What exactly <span>is my mission?</span>", "about 2 h", contenu, "", STYLE8))
