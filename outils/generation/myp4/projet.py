"""Génère project.html du MYP 4 (traduction de projet.html du PEI 4). Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/projet.py"""
import re, sys

src = open("conceptual-activity.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

style = """
.rail{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px;margin:0 0 6px}
.rail ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;counter-reset:r}
.rail li{counter-increment:r;position:relative;padding:8px 10px 8px 44px;border-radius:10px;background:var(--paper)}
.rail li::before{content:counter(r);position:absolute;left:8px;top:8px;width:28px;height:28px;border-radius:50%;background:#204394;color:#fff;display:grid;place-items:center;font-weight:700}
.rail li.fini{background:#E5F4EA}.rail li.fini::before{background:#1E7F46;content:"✓"}
.rail a{font-weight:700;color:inherit;text-decoration:none;display:block}
.rail small{display:block;color:var(--muted)}
.rail .prog{font-family:"Roboto Mono",monospace;font-size:.75rem}
.etape h2 small{font-weight:500;font-size:.55em;color:var(--muted);margin-left:.4em}
.produire,.diapos,.exemple-p,.liste-ctrl{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px}
.produire h3,.diapos h3,.exemple-p h3,.liste-ctrl h3{margin:0 0 6px}
.produire ol,.diapos ul{margin:0;padding-left:1.3rem;display:grid;gap:6px}
.diapos{border-left:5px solid #F2B705}
.exemple-p{background:var(--accent-soft)}
.liste-ctrl{display:grid;gap:8px}
.liste-ctrl label{display:flex;gap:8px;align-items:flex-start}
.rappel{font-size:.95rem;color:var(--muted)}
.rappel a{font-weight:600}
.sommative{background:#204394;color:#fff;border-radius:var(--r);padding:14px 18px}
.sommative h3{margin:0 0 4px;color:#fff}
#intro .defis{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:0;padding:0;list-style:none}
#intro .defis li{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 14px;font-weight:700;border-top:5px solid var(--accent)}
#intro .defis li:nth-child(3n+2){border-top-color:#0E87B5}#intro .defis li:nth-child(3n){border-top-color:#F2B705}
#e1>.etiquette{background:#204394}#e2>.etiquette{background:#0E87B5}#e3>.etiquette{background:#E07B12}#e4>.etiquette{background:#B88700}#e5>.etiquette{background:#2E8B57}
"""

CH = {1:"01-propaganda.html",2:"02-cross-referenced-tables.html",3:"03-merise.html",4:"04-access.html",5:"05-research.html",6:"06-game-rules.html",
      7:"07-interfaces.html",8:"08-design-specification.html",9:"09-game-loop.html",10:"10-online-database.html",11:"11-animals-3d.html"}
NOM = {1:"Propaganda",2:"Cross-referenced tables",3:"Merise",4:"Access",5:"Research",6:"Game rules",7:"Interfaces",8:"Design specification",9:"Game loop",10:"Online database",11:"Animals in 3D"}

def rappel(*nums):
    liens = ", ".join(f'<a class="hors-sites" href="{CH[n]}">chapter {n}</a><span class="dans-sites">chapter {n} · {NOM[n]}</span>' for n in nums)
    return f'<p class="rappel">🔁 Need a reminder? {liens}.</p>'

def cases(*items):
    return "\n".join(f'      <label><input type="checkbox"> <span>{i}</span></label>' for i in items)

def etape(n, titre, critere, produire, diapos, exemple, check, rappels, extra=""):
    p = "\n".join(f"        <li>{x}</li>" for x in produire)
    d = "\n".join(f"        <li>{x}</li>" for x in diapos)
    ex = f'    <div class="exemple-p"><h3>💡 Example</h3>{exemple}</div>\n' if exemple else ""
    rp = rappel(*rappels) if rappels else ""
    return f'''
  <section id="e{n}" data-menu="{n} · {titre}" class="bloc etape" data-etape="{n}" aria-labelledby="t-e{n}">
    <p class="etiquette"><i>{["🔎","✏️","🛠️","🧪","📣"][n-1]}</i> Step {n} · {critere}</p>
    <h2 id="t-e{n}">{titre}</h2>
    <div class="produire">
      <h3>What I must produce</h3>
      <ol>
{p}
      </ol>
    </div>
    <div class="diapos">
      <h3>🖼️ In my portfolio (one slide per aspect)</h3>
      <ul>
{d}
      </ul>
    </div>
{ex}{extra}    <div class="liste-ctrl" data-etape="{n}">
      <h3>✅ My checklist</h3>
{cases(*check)}
    </div>
    {rp}
  </section>'''

e1 = etape(1, "Inquire", "criterion A",
    ["<strong>My precise problem</strong>: I start again from my project 4.1 in the conceptual activity (a difficulty in understanding the message of the novel), backed by a fact. I describe <strong>my client</strong>: who exactly (age, class, habits) and how the difficulty affects them. I <strong>explain</strong> the need (“My audience needs…”) and <strong>justify</strong> it (“This matters because, if nothing changes…”), and why a quiz can help (A i).",
     "<strong>My research plan</strong>: questions ranked by priority, with primary sources (a short survey) and secondary sources (A ii).",
     "<strong>The analysis of an existing quiz</strong>: audience, mechanics, interface, what I keep.",
     "<strong>My user stories</strong>: 4 needs of my audience, with their acceptance criterion.",
     "<strong>My design brief</strong>: what, for whom, why, and what my research showed (A iii)."],
    ["Slide “My problem and my audience”", "Slide “My research plan and my results” (no names)", "Slide “Analysis of an existing quiz”", "Slide “My user stories”", "Slide “My design brief”"],
    "<p>“I am going to create a phone quiz for Grade 8 students in the reading club, who don't see that the novel is about the Russian Revolution. 4 students out of 5 in my survey don't know who Stalin was. Each answer will show who represents whom.”</p>",
    ["My problem says <strong>which difficulty, for whom</strong>, and it is justified by a fact.", "My research questions are <strong>ranked by priority</strong>.", "I have at least <strong>one primary source</strong> and <strong>one secondary source</strong>.", "My user stories have an <strong>acceptance criterion that can be checked</strong>.", "My design brief says <strong>what, for whom, why</strong>."],
    (5, 1))

e2 = etape(2, "Design", "criterion B",
    ["<strong>My design specification</strong>: my main function and one requirement that can be checked per category (audience, content, data, rules, interface, message, safety) (B i).",
     "<strong>The plan of my database</strong>: my CDM and my tables (Merise).",
     "<strong>My game rules</strong>, tested with a paper prototype.",
     "<strong>Three different ideas</strong>: annotated sketches, screen wireframes (computer and/or phone) or board layouts (B ii).",
     "<strong>My choice, justified</strong> by the design specification, with its limits (B iii)."],
    ["Slide “My design specification”", "Slide “The plan of my database” (CDM + tables)", "Slide “My rules and the paper prototype test”", "Slide “My three ideas”", "Slide “My justified choice”"],
    "<p>“I choose idea A: it meets 4 requirements out of 4. Testers liked idea C (computer + phones) more, but it may take too long: I am keeping it as an improvement.”</p>",
    ["Each requirement can be checked with <strong>yes or no</strong>.", "My CDM has <strong>cardinalities</strong> and my tables have their <strong>keys</strong>.", "My rules were <strong>tested on paper</strong> by another group.", "My three ideas are <strong>really different</strong>.", "My choice refers to <strong>my design specification</strong>."],
    (8, 3, 6, 7))

e3 = etape(3, "Create", "criterion C",
    ["<strong>My logical plan</strong>: the algorithm or flowchart of my game and the making steps in order, with the time planned (C ii).",
     "<strong>My database</strong>: built in Access (tables, relationships, query), with at least 12 checked questions.",
     "<strong>My game</strong>: Access quiz, Thunkable app, Python program or board game with cards printed from Access; the questions come from my database (C i).",
     "<strong>My 3D part</strong> (if my game has one): a character game piece with its engraved key, or the windmill of chance.",
     "<strong>My log of changes</strong>: each difference from my design, and why (C iii)."],
    ["Slide “My logical plan”", "Slide “My database” (screenshots of tables, relationships, SQL)", "Slide “My game” (screenshots at 2 or 3 moments)", "Slide “My justified changes”"],
    "<p>“I replaced typing the answer with three buttons: testers wrote “squeeler” instead of “Squealer” and the quiz said “Missed”.”</p>",
    ["My logical plan is <strong>written before</strong> I program.", "The questions come <strong>from my database</strong>, not from the program.", "My game <strong>works</strong> from the start to the end of a game.", "No <strong>personal data</strong>: usernames only; copyright-free images or my own.", "I have written down at least <strong>two changes</strong> with their reason."],
    (4, 9, 10, 11))

e4 = etape(4, "Evaluate", "criterion D",
    ["<strong>My tests</strong>: I prepare tests that give figures (game length, rate of right answers, number of players who want to play again), based on my acceptance criteria (D i).",
     "<strong>My results</strong>: I have at least 3 students from my audience play and I write down the results, without names.",
     "<strong>My evaluation</strong>: I compare my game with my design specification, line by line (D ii).",
     "<strong>My improvements</strong>: at least 2 precise changes, justified by my tests (D iii)."],
    ["Slide “My tests”", "Slide “My results” (table or graph)", "Slide “My evaluation against the design specification”", "Slide “My improvements”"],
    "<p>“Before playing, 1 tester out of 4 knew who Napoleon represents; after one game, 4 out of 4. But 2 testers went over 5 minutes: I would change to 8 questions.”</p>",
    ["Each test measures <strong>one requirement</strong> of my design specification.", "I tested with <strong>at least 3 players</strong> from my audience.", "I checked my design specification <strong>line by line</strong>.", "My improvements are <strong>precise</strong> and <strong>justified</strong>."],
    (8, 5))

e5 = etape(5, "Present", "community project",
    ["<strong>My portfolio, proofread</strong>: spelling, clear screenshots, one slide per aspect.",
     "<strong>My proposal to the reading club</strong>: how to reuse my quiz to help students understand the message of a Togolese or African work that makes people reflect on society.",
     "<strong>Handing in</strong> my portfolio, my database and my game, as my teacher explains."],
    ["Title slide (my game, my audience)", "Slide “My proposal to the reading club”", "Slide “My sources”"],
    "<p>“My database keeps the same structure: you only need to replace the Character table and the questions to make a quiz about another work.”</p>",
    ["I have read my portfolio <strong>out loud</strong>.", "My <strong>sources</strong> are listed.", "My proposal is based on <strong>my database and my quiz</strong>.", "My work is properly <strong>handed in</strong> (I check that it opens)."],
    ())

portfolio = """
  <section id="portfolio" data-menu="My portfolio" class="bloc" aria-labelledby="t-port">
    <p class="etiquette"><i>🗂️</i> My portfolio</p>
    <h2 id="t-port">One single document to keep everything</h2>
    <p>Your <strong>electronic portfolio</strong> is a presentation document with <strong>one slide per aspect</strong>. You fill in a few of them at the end of each step. Your teacher gives you the <strong>template to copy</strong> and where to hand it in.</p>
    <p>This website <strong>saves nothing</strong>: the checkboxes are only there to guide you. Your real work lives in your portfolio.</p>
  </section>"""

contenu = f'''
<main class="chapitre projet">
  <p class="lead"><strong>Your mission:</strong> you work for a company that designs knowledge and awareness games. You create <strong>a design specification and a quiz</strong> about <em>Animal Farm</em>, based on your own database, following the design cycle from A to D.</p>

  <section id="intro" data-menu="The challenge" class="bloc" aria-labelledby="t-intro">
    <p class="etiquette"><i>🏁</i> The challenge</p>
    <h2 id="t-intro">A game that helps people understand the novel</h2>
    <p><strong>Statement of inquiry:</strong> Artistic achievements make us reflect on our societies.</p>
    <ul class="defis">
      <li>🗄️ A database</li><li>🎮 A quiz or a game</li><li>🐖 The message of the novel</li>
    </ul>
    <p>Your game can be a <strong>video game</strong> (Access, Thunkable or Python) or a <strong>board game</strong> with cards printed from your database. The track below shows where you are: tick the boxes in each checklist to move it forward.</p>
    <nav class="rail" aria-label="The project steps" id="rail"><ol>
      <li data-e="1"><a href="#e1">Inquire<small>A · <span class="prog"></span></small></a></li>
      <li data-e="2"><a href="#e2">Design<small>B · <span class="prog"></span></small></a></li>
      <li data-e="3"><a href="#e3">Create<small>C · <span class="prog"></span></small></a></li>
      <li data-e="4"><a href="#e4">Evaluate<small>D · <span class="prog"></span></small></a></li>
      <li data-e="5"><a href="#e5">Present<small><span class="prog"></span></small></a></li>
    </ol></nav>
  </section>
{portfolio}
{e1}
{e2}
{e3}
{e4}
{e5}
</main>'''

script = """
<script>
/* Le rail avance avec les cases cochées (rien n'est enregistré) */
(function(){
  var rail = document.getElementById("rail");
  function maj(){
    document.querySelectorAll(".liste-ctrl").forEach(function(l){
      var c = l.querySelectorAll("input"), n = [].filter.call(c, function(x){ return x.checked; }).length;
      var li = rail.querySelector('li[data-e="' + l.dataset.etape + '"]');
      li.querySelector(".prog").textContent = n + "/" + c.length;
      li.classList.toggle("fini", n === c.length);
    });
  }
  document.addEventListener("change", function(e){ if(e.target.closest(".liste-ctrl")) maj(); });
  maj();
})();
</script>"""

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Project · Legacy · Design MYP 4</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="../../../commun/base.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-graphique.css">
<link rel="stylesheet" href="../../../commun/exercices.css">
<link rel="stylesheet" href="../../../commun/menus.css">
<link rel="stylesheet" href="../../../commun/themes/atelier-web.css">
{integre}
<style>{style}</style>
</head>
<body>
<header class="board">
  <div class="board-in">
    <nav class="unite" data-partie="projet"></nav>
    <span class="balise-deco" aria-hidden="true">▦</span>
    <div>
      <p class="silk">Design MYP 4 · Legacy · criteria A, B, C and D</p>
      <h1>The project: <span>my quiz</span></h1>
    </div>
  </div>
</header>
<div class="avec-sections">
<nav class="sections"></nav>
{contenu}
</div>
<script src="unite.js"></script>
<script src="../../../commun/menus.js"></script>
{script}
</body>
</html>
'''
open("project.html", "w", encoding="utf-8").write(html)
