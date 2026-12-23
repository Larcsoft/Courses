"""Chapter 9 · The game algorithm: the game loop.  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch9.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *
from donnees import QUESTIONS, PERSONNAGES

REP = {p[0]: p[4] for p in PERSONNAGES}
NOMS = {p[0]: p[1] for p in PERSONNAGES}
DATA = [{"e": q[1], "b": q[2], "m": [q[3], q[4]], "x": f"{NOMS[q[6]]} represents {REP[q[6]]}."} for q in QUESTIONS]

PSEUDO = '''score ← 0
lives ← 3
shuffle the list of questions
FOR EACH question in the list
    IF lives = 0 THEN stop
    display the question and the 3 answers in a random order
    wait for the player's answer
    IF answer = right answer THEN
        score ← score + 1
    ELSE
        lives ← lives − 1
    display the explanation
END FOR
display the score'''

PY = '''import random

questions = [
    {"question": "Who changes the rules on the wall at night?", "right": "Squealer", "wrong": ["Boxer", "Moses"]},
    {"question": "Which historical figure does Napoleon represent?", "right": "Stalin", "wrong": ["Lenin", "Napoleon Bonaparte"]},
]   # in chapter 10, this list will come from the online database

score = 0
lives = 3
random.shuffle(questions)                       # chance: the order of the questions

for q in questions:
    if lives == 0:
        break
    print(q["question"])
    choices = [q["right"]] + q["wrong"]
    random.shuffle(choices)                     # chance: the order of the answers
    for number, text in enumerate(choices, start=1):
        print(number, "-", text)
    answer = input("Your answer (1, 2 or 3): ")
    if choices[int(answer) - 1] == q["right"]:  # condition
        score = score + 1
        print("Well done!")
    else:
        lives = lives - 1
        print("Missed, it was:", q["right"])

print("Final score:", score)'''

JEU = '''<div class="jeu-demo" id="jeu-demo">
  <div class="jd-ecran">
    <p class="jd-q" id="jd-q">Click “New game”.</p>
    <div class="jd-choix" id="jd-choix"></div>
    <p class="jd-msg" id="jd-msg" aria-live="polite"></p>
    <button type="button" class="jd-go" id="jd-go">New game</button>
  </div>
  <div class="jd-vars" aria-label="The program variables">
    <h4>The variables, live</h4>
    <dl><dt>score</dt><dd id="v-score">–</dd><dt>lives</dt><dd id="v-vies">–</dd><dt>question no.</dt><dd id="v-num">–</dd><dt>right answer</dt><dd id="v-bonne">–</dd></dl>
    <h4>Algorithm line</h4>
    <p id="v-ligne" class="mono">–</p>
  </div>
</div>'''

SCRIPT = "<script>window.QUIZ_DEMO = " + json.dumps(DATA, ensure_ascii=False) + r""";
(function(){
  var Q = window.QUIZ_DEMO, liste = [], i = 0, score = 0, vies = 3;
  var $ = function(id){ return document.getElementById(id); };
  function melanger(t){ for(var k = t.length - 1; k > 0; k--){ var j = Math.floor(Math.random() * (k + 1)), x = t[k]; t[k] = t[j]; t[j] = x; } return t; }
  function vars(ligne){ $("v-score").textContent = score; $("v-vies").textContent = vies; $("v-num").textContent = (i + 1) + " / " + liste.length; $("v-bonne").textContent = liste[i] ? liste[i].b : "–"; $("v-ligne").textContent = ligne; }
  function fin(){ $("jd-q").textContent = "Game over!"; $("jd-choix").innerHTML = ""; $("jd-msg").textContent = "Final score: " + score + (vies === 0 ? " (no lives left)" : ""); $("v-ligne").textContent = "display the score"; $("jd-go").hidden = false; }
  function montrer(){
    if(vies === 0 || i >= liste.length){ fin(); return; }
    var q = liste[i], choix = melanger([q.b].concat(q.m));
    $("jd-q").textContent = q.e; $("jd-msg").textContent = "";
    $("jd-choix").innerHTML = "";
    choix.forEach(function(c){
      var b = document.createElement("button"); b.type = "button"; b.textContent = c;
      b.onclick = function(){
        var ok = c === q.b;
        if(ok){ score++; } else { vies--; }
        [].forEach.call($("jd-choix").children, function(x){ x.disabled = true; if(x.textContent === q.b) x.classList.add("ok"); else if(x === b) x.classList.add("ko"); });
        $("jd-msg").textContent = (ok ? "✓ Well done! " : "✗ Missed. ") + q.x;
        vars(ok ? "score ← score + 1" : "lives ← lives − 1");
        var s = document.createElement("button"); s.type = "button"; s.className = "jd-suite"; s.textContent = "Next question →";
        s.onclick = function(){ i++; montrer(); }; $("jd-msg").appendChild(document.createElement("br")); $("jd-msg").appendChild(s);
      };
      $("jd-choix").appendChild(b);
    });
    vars("display the question and the 3 answers");
  }
  $("jd-go").onclick = function(){ liste = melanger(Q.slice()).slice(0, 6); i = 0; score = 0; vies = 3; $("jd-go").hidden = true; vars("shuffle the list of questions"); montrer(); };
})();
</script>"""

STYLE = """.jeu-demo{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:16px;max-width:980px}
@media (max-width:800px){.jeu-demo{grid-template-columns:1fr}}
.jd-ecran{background:#204394;color:#fff;border-radius:16px;padding:20px;display:grid;gap:12px;align-content:start}
.jd-q{font-size:1.25rem;font-weight:700;margin:0}
.jd-choix{display:grid;gap:8px}.jd-choix button,.jd-go,.jd-suite{font:inherit;border:0;border-radius:10px;padding:12px;background:#fff;color:#204394;font-weight:700;cursor:pointer;min-height:48px}
.jd-choix button.ok{background:#1E7F46;color:#fff}.jd-choix button.ok::before{content:"✓ "}.jd-choix button.ko{background:#B3261E;color:#fff}.jd-choix button.ko::before{content:"✗ "}
.jd-go{background:#1479AD;color:#fff;justify-self:start;padding:12px 20px}.jd-suite{margin-top:8px;background:#1479AD;color:#fff}
.jd-msg{margin:0;min-height:1.5em}
.jd-vars{background:#fff;box-shadow:var(--ombre);border-radius:16px;padding:16px 18px}
.jd-vars h4{margin:0 0 8px}.jd-vars dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:0 0 14px;font-family:var(--f-mono)}
.jd-vars dt{color:var(--muted)}.jd-vars dd{margin:0;font-weight:700;color:#0B6E99}"""

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "What the game does, step by step", f"""
    <p class="lead">Play a game below and watch the panel on the right: these are the program's <strong>variables</strong>. Each click moves the <strong>algorithm</strong> forward, the recipe the computer follows.</p>
    {JEU}""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "The 4 building blocks of every game", mode_emploi([
    ("Variables", "Named boxes that keep a value that changes: score, lives, question number."),
    ("The loop", "We repeat the same series of actions for each question, as long as the game is not over."),
    ("The condition", "IF the answer is right THEN +1 to the score ELSE −1 life."),
    ("Chance", "A randomly drawn number shuffles the questions and the order of the answers: every game is different."),
  ]))}
{section("algorithme", "The algorithm", "", "", "1 · The algorithm in pseudocode", pre(PSEUDO) + '<p class="prose">💡 This is the <strong>game loop</strong> of your paper prototype (chapter 6), written for a computer. Also draw it as a <strong>flowchart</strong>: a diamond for a condition, a rectangle for an action, an arrow going back up for the loop.</p>', niveau=2)}
{section("python", "In Python", "", "", "2 · The same algorithm in Python", pre(PY) + '<p class="prose">This program works on a computer (Thonny, IDLE) and on an iPhone or iPad with <strong>Pyto</strong>. Find the 4 building blocks: <code>score</code> and <code>lives</code> (variables), <code>for</code> (loop), <code>if … else</code> (condition), <code>random.shuffle</code> (chance).</p>', niveau=2)}
{section("thunkable", "In Thunkable", "", "", "3 · The same building blocks in Thunkable", tableau(["Building block", "Python", "Thunkable blocks"], [
    ["Variable", "<code>score = 0</code>", "“initialize app variable score to 0”"],
    ["Change", "<code>score = score + 1</code>", "“set app variable score to … + 1”"],
    ["Condition", "<code>if … else</code>", "“if … do … else” block"],
    ["Chance", "<code>random.randint(1, 8)</code>", "“random integer from 1 to 8”"],
    ["Loop", "<code>for q in questions</code>", "no loop: one screen per question, and the “Next” button refreshes the display"],
  ]) + '<p class="prose">On a phone, the loop is often made by <strong>events</strong>: “when the button is clicked” replaces “wait for the answer”.</p>', niveau=2)}
{cahier("The game loop", [
    "An <strong>algorithm</strong> is a series of precise instructions; a <strong>program</strong> writes it in a language (Python, blocks).",
    "<strong>Variable</strong>: a named box whose value changes (score, lives).",
    "<strong>Loop</strong>: repeat; <strong>condition</strong>: IF … THEN … ELSE; <strong>chance</strong>: random draw.",
    "The <strong>algorithm</strong> of my game is one of my plans (B.iv). The action plan (C.i) says who does what, and when.",
  ])}
{exercices(
    associer("Which building block?", ["Variable", "Loop", "Condition", "Chance"], [
        ("lives ← 3", "Variable"), ("FOR EACH question", "Loop"), ("IF answer = right answer", "Condition"), ("shuffle the list", "Chance")]),
    qcm("The player has 1 life and gets it wrong. What is <code>lives</code> afterwards?", ["1", "0", "−1"], 1, "lives ← lives − 1: 1 − 1 = 0, and the game stops."),
    ordre("Put one turn of the game in order.", ["Display the question and the answers", "Wait for the player's answer", "Compare with the right answer", "Update the score or the lives", "Display the explanation"]),
    vraifaux("True or false?", [
        ("Without chance, all games look the same.", True, "Chance makes every game different."),
        ("The questions must be written in the program.", False, "They come from the database: we change them without touching the code."),
    ]),
  )}
{ex_cahier("The algorithm of my game", [
    "List the <strong>variables</strong> of your game, with their starting value.",
    "Write your game's algorithm in <strong>pseudocode</strong>, then draw it as a <strong>flowchart</strong>.",
    "Find the 4 building blocks in your algorithm (variable, loop, condition, chance).",
    "Write your <strong>plan</strong>: the steps in order, with the time planned for each one (criterion C ii).",
  ])}
{plus_loin(
    ("When the player types “hello”", "<p>In the Python program, <code>int(answer)</code> crashes if the player types anything other than a number. Add a condition: <code>if answer not in (\"1\", \"2\", \"3\"):</code> to ask again.</p>"),
    ("A speed bonus", "<p>Add a variable <code>start = time.time()</code> before the question, and give +2 instead of +1 if the player answers in less than 5 seconds.</p>"),
  )}
{bilan([
    "recognise variables, the loop, the condition and chance;",
    "write my game's algorithm in pseudocode and as a flowchart;",
    "read the same algorithm in Python and in Thunkable blocks."
  ], "a game is a loop: show, wait, compare, update, start again.")}
'''
html_page = page("9. The game loop", "The game algorithm: <span>the game loop</span>", "about 2 h", contenu, partie="cours", chapitre=9,
                 css_extra=("boite-composants.css",), style=STYLE)
ecrire("09-game-loop.html", html_page.replace("</body>", SCRIPT + "\n</body>"))
