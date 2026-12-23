"""Builds the MYP 4 Project pages (Legacy, Animal Farm), English version of outils/generation/pei4/projet.py:
project.html (home) + project-a/b/c/d.html. Run from en/myp4/database-game: python3 ../../../outils/generation/myp4/projet.py
Same structure as the teacher's U1&2 projects (one page per criterion, split by strand, checkpoint at the end of each criterion).
Strand wording: MYP design guide, year 5 (as in the teacher's U1&2 MYP 4 project); B.iv, C.i and D.iii added (to be checked by the teacher).
The common thread (Sena and Komi, the waste-sorting quiz) is deliberately in ANOTHER context than the students' project."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from projet_criteres import Unite, tableau, vf, organigramme, exemple_ouvert, plan_rempli, taches_du_plan

src = open("conceptual-activity.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

CH = {1:("01-propaganda.html","Propaganda"),2:("02-cross-referenced-tables.html","Cross-referenced tables"),3:("03-merise.html","Merise"),
      4:("04-access.html","Access"),5:("05-research.html","Research"),6:("06-game-rules.html","Game rules"),
      7:("07-interfaces.html","Interfaces"),8:("08-design-specification.html","Design specification"),9:("09-game-loop.html","Game loop"),
      10:("10-online-database.html","Online database"),11:("11-animals-3d.html","Animals in 3D")}

PAGES = [("project.html","","The project","the letter, the steps"),
         ("project-a.html","A","Inquiring and analysing","problem, research, brief"),
         ("project-b.html","B","Developing ideas","specification, ideas, choice"),
         ("project-c.html","C","Creating the solution","plan, database, game"),
         ("project-d.html","D","Evaluating","tests, success, reading club")]

U = Unite(niveau=4, titre_unite="Legacy", deco='<span class="balise-deco" aria-hidden="true">▦</span>',
          css=["base.css","themes/atelier-graphique.css","exercices.css","menus.css","themes/atelier-web.css"],
          integre=integre, chapitres=CH, pages=PAGES, fil_nom="Sena and Komi's example", lang="en")

def ch(n): return f'<a class="hors-sites" href="{CH[n][0]}">chapter {n}</a><span class="dans-sites">chapter {n} · {CH[n][1]}</span>'

OFF = {
 "A.i":"Explain and justify the need for a solution to a problem for a specified client/target audience.",
 "A.ii":"Identify and prioritize the primary and secondary research needed to develop a solution to the problem.",
 "A.iii":"Analyse a range of existing products that inspire a solution to the problem.",
 "A.iv":"Develop a detailed design brief which summarizes the analysis of relevant research.",
 "B.i":"Develop a design specification which clearly states the success criteria for the design of a solution.",
 "B.ii":"Develop a range of feasible design ideas which can be correctly interpreted by others.",
 "B.iii":"Present the final chosen design and justify its selection.",
 "B.iv":"Develop accurate and detailed planning drawings/diagrams and outline the requirements for the creation of the chosen solution.",
 "C.i":"Construct a logical plan, which describes the efficient use of time and resources, sufficient for peers to be able to follow to create the solution.",
 "C.ii":"Demonstrate excellent technical skills when making the solution.",
 "C.iii":"Follow the plan to create the solution, which functions as intended.",
 "D.i":"Design detailed and relevant testing methods, which generate data, to measure the success of the solution.",
 "D.ii":"Critically evaluate the success of the solution against the design specification.",
 "D.iii":"Explain how the solution could be improved.",
}
MOTS = {
 "A.i":"say what readers find difficult in the novel, who exactly, and why a game can help them (with a fact).",
 "A.ii":"carry out my primary and secondary research, with sources, and say which matters most.",
 "A.iii":"analyse two existing quizzes or games and say what I reuse and what I avoid.",
 "A.iv":"summarise my game in a design brief, with my user stories.",
 "B.i":"write what my game must respect: a main function and constraints that can be checked.",
 "B.ii":"present three really different game ideas, tested on paper, that others understand without me.",
 "B.iii":"choose one idea, justify it with my specification, and present it with an annotated sketch.",
 "B.iv":"draw the creation flowchart of my game (services, tasks, links), then my database plan, the screens and the algorithm.",
 "C.i":"write my action plan: bring in my services and tasks, then add who, how long and with what.",
 "C.ii":"build my database in Access and my game with care.",
 "C.iii":"follow my plan, get a game that works from start to finish, and record each change with its reason.",
 "D.i":"plan tests that give figures, taken from my specification.",
 "D.ii":"judge, with my figures, what worked or not, constraint by constraint, and explain why.",
 "D.iii":"suggest precise improvements, justified by my tests.",
}

def T(code, titre, html, modele=None, piege=None, exemple=None):
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple)

accueil = dict(
 fichier="project.html",
 h1="The project: <span>my quiz</span>",
 lead="<strong>Your mission:</strong> you work for a company that designs knowledge and awareness games. You create <strong>a design specification and a quiz</strong> about <em>Animal Farm</em>, based on your own database, following the design cycle from A to D.",
 lettre="""<p class="de">From: the company's project management · To: the design team</p>
<p>Hello everyone,</p>
<p>The school's <strong>reading club</strong> wrote to us: many students read <em>Animal Farm</em> as a simple animal story. They do not see that the novel is about power, propaganda and lies, nor that these mechanisms still exist today, with fake news and AI-generated content.</p>
<p>We need a <strong>quiz or a game</strong> that helps people understand the message of the novel. Our requirements:</p>
<ul>
<li>the questions come from a <strong>database</strong> that you design yourselves: we want to reuse it for other works;</li>
<li>each question has a <strong>checked source</strong>;</li>
<li>the game can be a <strong>video game</strong> (Access or Thunkable; Python as an option) or a <strong>board game</strong> with cards printed from the database;</li>
<li><strong>no personal data</strong>: nicknames only.</li>
</ul>
<p>At the end, present to the reading club a proposal to reuse your quiz with a Togolese or African work that makes us think about society. Thank you for your work!</p>""",
 defis='<p><strong>Statement of inquiry:</strong> Artistic achievements make us reflect on our societies.</p>',
 cours=f"""<p>The lessons are not part of the project: they are your tools. Use them when a strand asks you to, and cite them in your portfolio.</p>
<ul>
<li><strong>Understanding the novel and propaganda</strong>: {ch(1)}.</li>
<li><strong>Organising data</strong>: {ch(2)}, {ch(3)}, {ch(4)}.</li>
<li><strong>Researching and writing needs</strong>: {ch(5)}.</li>
<li><strong>Designing a game</strong>: {ch(6)}, {ch(7)}, {ch(8)}.</li>
<li><strong>Creating</strong>: {ch(9)}, {ch(10)}, {ch(11)}.</li>
</ul>""",
 etapes=[("project-a.html","A","Inquiring and analysing","The problem and the audience, my research, two quizzes analysed, my design brief."),
         ("project-b.html","B","Developing ideas","My specification, three ideas tested on paper, my choice, my creation flowchart and my database plan."),
         ("project-c.html","C","Creating the solution","My action plan, my database in Access, my game, my change log."),
         ("project-d.html","D","Evaluating","My tests with players, my success, my improvements, my proposal to the reading club.")],
 taches=[dict(code=k, officiel=OFF[k], mots=MOTS[k]) for k in OFF],
 evaluation="<p>Each student is assessed <strong>individually</strong>, on their own portfolio, even if the team shares some parts of the game. Each page ends with a <strong>checkpoint</strong>: check your checklist before moving on to the next criterion.</p>",
 portfolio="""<p>Your <strong>electronic portfolio</strong> is a presentation document with <strong>one slide per aspect</strong>. You fill in a few slides at each checkpoint. Your teacher gives you the <strong>template to copy</strong> and where to hand it in.</p>
<p>This website <strong>saves nothing</strong>: the checkboxes are only there to guide you. Your real work lives in your portfolio.</p>""",
 fil_rouge=("Sena and Komi and the sorting game", """<p>To help you, each strand shows an example <strong>in another context</strong> than yours. Sena and Komi design a <strong>quiz about sorting waste</strong> for Grade 5 pupils at the nearby primary school, who throw everything into the same bin at the canteen. Their database holds the bins, the waste items and the questions; their game runs on the class tablet, with printed cards as a back-up.</p>
<p>Their topic is not yours: look at <strong>how</strong> they work, then do it with <em>Animal Farm</em>.</p>"""),
)

A = dict(fichier="project-a.html", lettre="A", titre="Inquiring and analysing", icone="🔎", etiquette="A. Inquiring and analysing",
 intro="Before inventing your game, you need to understand <strong>who</strong> you are making it for and <strong>what they are missing</strong>. The four strands follow on: each one uses the previous one.",
 taches=[
  T("A.i","The problem, the audience, the need",
    """<p>Start again from your project 4.1 in the conceptual activity. Write your problem in three parts:</p>
<ol><li><strong>The difficulty</strong>: what do readers not understand in the novel?</li>
<li><strong>My client</strong>: who exactly (age, class, club, habits), and <strong>how the difficulty affects them</strong>? One audience, not “everybody”.</li>
<li><strong>The need, explained and justified</strong>: why a game can help, and what happens if nothing changes. Use <strong>a fact</strong>: an observation, a student's answer, a figure.</li></ol>""",
    modele="<p>The … (audience) do not understand … (difficulty). I noticed it: … (fact). They need a game that … It matters, because if nothing changes, …</p>",
    exemple="<p>“The Grade 5 pupils at the nearby school do not know which bin to use. At the canteen, I counted 14 plastic bottles out of 20 in the food-waste bin. They need a short game that teaches them the right habit. If nothing changes, the school compost remains unusable.”</p>"),
  T("A.ii","My research plan",
    f"""<p><strong>Primary</strong> research is what you collect yourself (survey, observation, interview). <strong>Secondary</strong> research has already been published by others (book, article, reading guide). Your plan contains at least these four, then you <strong>prioritise</strong> them: without which answer can you not start?</p>
<ol><li><strong>The message of the novel</strong> (secondary): who represents whom, which propaganda techniques ({ch(1)}).</li>
<li><strong>What my audience knows</strong> (primary): 3 questions asked to 5 students, answers counted.</li>
<li><strong>My questions and their sources</strong> (secondary): where each piece of information comes from, is it checked, was it produced by AI?</li>
<li><strong>What makes people want to play again</strong> (primary): watch a classmate play a quiz and note what they enjoy or dislike.</li></ol>""",
    modele=tableau(["My question","Primary or secondary","Where to look","Priority (1, 2, 3)","What I found + source"], 4),
    piege="“Will people like my game?” is not a research question: nobody can answer it before testing. Ask instead “How many students in my audience already know …?”"),
  T("A.iii","I analyse two existing quizzes",
    """<p>Choose <strong>two</strong> very different question games: a screen quiz and a card or board game, for example. For each one, look at four things:</p>
<table class="objectifs"><thead><tr><th>I look at</th><th>I ask myself</th></tr></thead><tbody>
<tr><td>The audience</td><td>Who is it for? How do we know?</td></tr>
<tr><td>The mechanics</td><td>How you answer, score points, time, lives.</td></tr>
<tr><td>The interface</td><td>What you see first, button size, colours.</td></tr>
<tr><td>For me</td><td>Two ideas to reuse, one mistake to avoid.</td></tr></tbody></table>""",
    exemple="<p>Sena analyses an online quiz about the environment: “The answers appear in 4 big colours, easy for Grade 5 pupils to tap (I keep this). But the right answer is never explained: you guess without learning (I avoid this).”</p>"),
  T("A.iv","My design brief and my user stories",
    f"""<p>Your research tells you <strong>your audience's needs</strong>. Write four of them as <strong>user stories</strong>, each with an acceptance criterion: this is what you will check in D ({ch(5)}). Then summarise everything in your <strong>design brief</strong>: what, for whom, why, and what your research showed.</p>""",
    modele="<p><strong>User story:</strong> As a … I want … so that … · I will know it works if …</p><p><strong>Brief:</strong> I will create … for … who … My research shows that … My game … The questions will come from my database.</p>",
    exemple="<p>“As a Grade 5 pupil, I want to see a picture of the waste item so that I recognise it without reading · it works if each question shows a photo.”</p><p>“We will create a tablet quiz for the Grade 5 pupils at the nearby school, who mix up the bins. 4 pupils out of 5 in our survey do not know where a can goes. Each answer will show the right bin and say why. The questions will come from our database.”</p>"),
 ],
 exo_titre="Check your A with this quick test, then your checklist.",
 exo=vf("Good practice or not?", [
   ("My audience: “young people”.", "faux", "Too broad: give the age, class or club."),
   ("I asked 5 students from my audience and counted their answers.", "vrai", "That is primary research that gives a fact."),
   ("I copy a question found online without noting where it comes from.", "faux", "Each question has a checked source."),
   ("Each user story has a criterion I can check in testing.", "vrai", "These criteria will become your tests in D.")]),
 diapos=["Slide “My problem and my audience”","Slide “My research plan and my results” (no names)","Slide “Two quizzes analysed”","Slide “My user stories”","Slide “My design brief”"],
 check=["My problem says <strong>which difficulty</strong> and is backed by a fact.","My <strong>client</strong> is described and the <strong>need</strong> is <strong>explained and justified</strong>.","My research is <strong>prioritised</strong>, with at least one primary and one secondary source.","I analysed <strong>two</strong> quizzes or games and noted what I reuse.","My 4 user stories have a <strong>checkable acceptance criterion</strong>.","My brief says <strong>what, for whom, why</strong> and what my research showed."],
 rappels=(1, 5))

# Même découpage en B.iv (organigramme) et en C.i (plan d'action)
SERVICES = [
 ('Design', 'Choose the colours and fonts ; Set the scoring rules', '', 'Design sheet, the shared rules'),
 ('Database', 'Create the tables ; Link the tables ; Enter the bins and the waste items', '1', 'sorting.accdb, the memory of the game'),
 ('Images', 'Photograph the waste items ; Note the author of each image', '1', 'Photos folder, what the player recognises'),
 ('Screens', 'Build the home screen ; Build the question screen ; Build the score screen', '1', 'Thunkable screens, what the player sees and taps'),
 ('Questions', 'Write 12 questions ; Check their sources', '2', 'Question table, what the player learns'),
 ('Game rules', 'Pick a random waste item ; Compare the answer ; Count the score', '4', 'Thunkable blocks, a playable game'),
 ('Assembly', 'Connect the game to the database ; Play a full game', '3, 5, 6', 'A first complete game to check'),
 ('Checking', 'Check the specification ; Correct', '7', 'The finished quiz, ready for testing'),
]
PLAN = [
 ('1', 'Design', 'Choose the colours and fonts', 'Sena and Komi', '20 min', 'Specification, sketches', 'Each bin has its colour on the sheet.'),
 ('1', 'Design', 'Set the scoring rules', 'Sena and Komi', '10 min', 'Paper prototype', 'The sheet says what a right answer is worth.'),
 ('2', 'Database', 'Create the tables', 'Sena', '40 min', 'Access, database plan', 'The 3 tables have their primary key.'),
 ('2', 'Database', 'Link the tables', 'Sena', '15 min', 'Access', 'Each Ref_ is linked to its table.'),
 ('2', 'Database', 'Enter the bins and the waste items', 'Sena', '25 min', 'Access', 'Each waste item has its bin.'),
 ('2', 'Images', 'Photograph the waste items', 'Komi', '20 min', 'Phone, clean waste items', 'Each waste item has a sharp photo.'),
 ('2', 'Images', 'Note the author of each image', 'Komi', '10 min', 'Spreadsheet', 'No image is without an author.'),
 ('2', 'Screens', 'Build the home screen', 'Komi', '15 min', 'Thunkable, sketches', 'The “Play” button opens the question.'),
 ('2', 'Screens', 'Build the question screen', 'Komi', '25 min', 'Thunkable', 'The photo and the buttons can be seen without scrolling.'),
 ('2', 'Screens', 'Build the score screen', 'Komi', '10 min', 'Thunkable', 'The “Play again” button goes back to the home screen.'),
 ('3', 'Questions', 'Write 12 questions', 'Sena', '50 min', 'Access, research', '12 questions have an explanation.'),
 ('3', 'Questions', 'Check their sources', 'Sena', '20 min', 'Websites and books noted in A', '12 questions out of 12 are marked as checked.'),
 ('3', 'Game rules', 'Pick a random waste item', 'Komi', '20 min', 'Thunkable, algorithm', 'No waste item comes back twice.'),
 ('3', 'Game rules', 'Compare the answer', 'Komi', '25 min', 'Thunkable', 'Right and wrong answers each give their own message.'),
 ('3', 'Game rules', 'Count the score', 'Komi', '15 min', 'Thunkable', 'The score is right after 10 answers.'),
 ('4', 'Assembly', 'Connect the game to the database', 'Sena and Komi', '40 min', 'Online database, Thunkable', 'A question changed in the database changes in the game.'),
 ('4', 'Assembly', 'Play a full game', 'Sena and Komi', '15 min', 'Tablet', 'The game runs from the home screen to the score without stopping.'),
 ('5', 'Checking', 'Check the specification', 'Sena and Komi', '20 min', 'Specification', 'Each constraint has an answer: yes or no.'),
 ('5', 'Checking', 'Correct', 'Sena and Komi', '40 min', 'List of “no” answers', 'Each “no” is corrected or explained.'),
]

B = dict(fichier="project-b.html", lettre="B", titre="Developing ideas", icone="✏️", etiquette="B. Developing ideas",
 intro="You turn your needs into <strong>checkable rules</strong>, then explore several possible games before choosing one. No coding here: you draw, play on paper and compare.",
 taches=[
  T("B.i","My design specification",
    f"""<p>Start with your <strong>main function</strong> in one sentence. Then write <strong>one checkable constraint per category</strong>: audience, content, data, rules, interface, message, safety. Each constraint comes from a user story or from research, and you must already know <strong>how you will test it</strong> ({ch(8)}).</p>""",
    modele="<p>Main function: My game must help … understand … by …</p>" + tableau(["Category","Checkable constraint","Where it comes from","How I will test it"], 3),
    piege="“The game is fun” cannot be checked. “4 testers out of 5 want to play again” can."),
  T("B.ii","Three really different ideas",
    f"""<p>Really change something from one idea to the next: the <strong>medium</strong> (computer, phone, board), the <strong>mechanics</strong> (answer fast, move forward, eliminate) or the <strong>interface</strong>. Each idea = an annotated sketch or a screen mock-up, and one sentence ({ch(7)}).</p>
<p>Before choosing, play your rules with a <strong>paper prototype</strong>: cut-out cards, a dice, a classmate from another group ({ch(6)}). Note what goes wrong.</p>""",
    exemple="<p>Idea 1: tablet quiz, 10 photos of waste, you tap the right bin. Idea 2: “Sorting battle” card game printed from the database. Idea 3: a race on a board, each square asks a question. In the paper test, idea 3 lasted 20 minutes: too long for break time.</p>"),
  T("B.iii","My final chosen design",
    """<p>Compare your three ideas with your specification, in a table. Choose, then <strong>justify</strong>: which constraints your idea meets, and what its <strong>limit</strong> is.</p>
<p>Then present the chosen idea with an <strong>annotated sketch</strong>: its parts, the name of each one and its role. You will use these names again in your flowchart.</p>""",
    modele=tableau(["Constraint","Idea 1","Idea 2","Idea 3"], 3) + "<p>I choose idea … because … Its limit: …</p>" + tableau(["Part of my game","Its name (file, table, screen)","Its role"], 3),
    exemple="<p>“We choose idea 1, the tablet quiz: a game lasts less than 5 minutes and each question shows a photo. Its limit: it needs a charged tablet.” Its parts: <strong>sorting.accdb</strong>, the database that keeps the bins, the waste items and the questions; the <strong>photos folder</strong>, to recognise the waste item; <strong>three Thunkable screens</strong> (home, question, score).</p>"),
  T("B.iv","My creation flowchart and my plans",
    """<h3>1. The creation flowchart</h3>
<p>You split a creation the way a team shares its work. Each part is called a <strong>system</strong>, or a <strong>service</strong>. A service does its tasks in order, then <strong>gives</strong> its result to the others.</p>
<ol><li><strong>Name your services</strong>: design, database, questions, images, screens, game rules…</li>
<li><strong>Write the tasks</strong> of each service, in order.</li>
<li><strong>Link the services.</strong> Ask yourself: “Which services do I need before I can start this one?” If it waits for another service, it comes after it: they work <strong>in sequence</strong>. If two services do not wait for each other, they work <strong>in parallel</strong>.</li>
<li><strong>Note what each service gives</strong>: the name of the file, table or screen, <strong>and</strong> what it represents.</li></ol>
<p>Do not write times or people here: they belong in the action plan, in C.i.</p>""" + exemple_ouvert("Sena and Komi's flowchart", organigramme(SERVICES) + """<p>The database, the images and the screens move forward in parallel: none of them waits for another. The questions wait for the database, because they are written in its tables. The assembly waits for services 3, 5 and 6.</p>""")
    + """<h3>Your turn: your flowchart</h3><p>Fill in the five columns: your flowchart is drawn for you. Then copy it into your portfolio.</p><div class="orga-moi"></div>"""
    + f"""<h3>2. The plans for my services</h3>
<ul><li><strong>Your database plan</strong>: list of information, entities, conceptual data model, attributes with their format, tables with primary keys and Ref_ foreign keys ({ch(3)}).</li>
<li><strong>The main screens</strong> (home, question, answer, score) or the board and the cards, annotated ({ch(7)}).</li>
<li><strong>Your game's algorithm</strong>, as pseudo-code: variables, loop, condition, randomness ({ch(9)}).</li></ul>""",
    exemple="""<p>Sena and Komi's tables: <strong>Bin</strong> (IdBin, Colour Varchar, Instruction Text); <strong>Waste</strong> (IdWaste, Name Varchar, Photo Blob, Ref_IdBin); <strong>Question</strong> (IdQuestion, Wording Text, Explanation Text, Source Varchar, Checked Boolean, Ref_IdWaste). One bin receives several waste items; one waste item can have several questions.</p>
<p>Their algorithm:</p><pre>score ← 0
repeat 10 times
    item ← a random waste item from the database
    show the photo of the item
    wait for the bin tapped
    if bin tapped = right bin
        score ← score + 1
    show the explanation
show the score</pre>"""),
 ],
 exo_titre="Check your B with this quick test, then your checklist.",
 exo=vf("Can this constraint be checked?", [
   ("The game is beautiful.", "faux", "Impossible to check with yes or no."),
   ("A game lasts less than 5 minutes.", "vrai", "You time it."),
   ("All the questions come from the database.", "vrai", "You check that no question is written in the program."),
   ("Players learn a lot.", "faux", "Be precise, e.g. “4 players out of 5 answer correctly after one game”.")]),
 diapos=["Slide “My design specification”","Slide “My three ideas” (sketches, mock-ups)","Slide “The paper prototype test”","Slide “My justified choice”","Slide “My creation flowchart”","Slide “My database plan” (data model + tables)","Slide “My screens and my algorithm”"],
 check=["Each constraint can be checked with <strong>yes or no</strong> and says how I will test it.","My three ideas are <strong>really different</strong> and understandable without me.","My rules were <strong>tested on paper</strong> by another group.","My choice cites <strong>my specification</strong> and one limit.","My flowchart shows the <strong>services</strong>, their tasks and what is done <strong>in parallel</strong>.","My data model has <strong>cardinalities</strong> and my tables have their <strong>keys</strong>."],
 rappels=(8, 3, 6, 7, 9))

C = dict(fichier="project-c.html", lettre="C", titre="Creating the solution", icone="🛠️", etiquette="C. Creating the solution",
 intro="You build your database, then your game, <strong>following your plan</strong>. When reality forces you to change something, you write it down: an explained change counts as much as a successful game.",
 taches=[
  T("C.i","My action plan",
    """<p>Write your plan <strong>before</strong> programming. Go back to your <strong>creation flowchart</strong> (B.iv): the same services and the same tasks. Now add the time, the people and the resources. Someone else must be able to follow your plan.</p>
<ol><li><strong>Copy</strong> each service and its tasks, one task per row.</li>
<li><strong>Number the order.</strong> Two services in parallel have the same number.</li>
<li><strong>Complete</strong>: who, how long, with what.</li>
<li><strong>Write “Finished when…”</strong>: the result that shows the task is finished.</li>
<li>While you create, <strong>write down the actual time</strong>.</li></ol>""" + exemple_ouvert("Sena and Komi's plan", plan_rempli(["Order","Service","Task","Who?","Planned time","Resources","Finished when…"], taches_du_plan(SERVICES, PLAN)) + """<p>Three services have number 2, but there are only two people: Sena takes the database, Komi takes the images, then the screens.</p>"""),
    modele=tableau(["Order","Service","Task","Who?","Planned time","Resources","Finished when…","Actual time"], 6)),
  T("C.ii","I build my database and my game",
    f"""<p>Work in this order: the database first, then the game. A game without a database does not meet the client's request.</p>
<table class="objectifs"><thead><tr><th>Part</th><th>What is expected</th></tr></thead><tbody>
<tr><td>The database</td><td>Tables, keys, relationships in Access; at least <strong>12 questions</strong> with their source, marked as checked; a query that selects the questions ({ch(4)}).</td></tr>
<tr><td>The game</td><td>Access quiz, Thunkable app, Python program or board game with cards printed from Access; the questions come <strong>from the database</strong> ({ch(10)}).</td></tr>
<tr><td>3D (if your game has some)</td><td>A character pawn with its key engraved, or the wheel of chance ({ch(11)}).</td></tr></tbody></table>""",
    piege="Personal data has no place in your game: nicknames only, free or own images, with their author."),
  T("C.iii","I follow my plan",
    """<p>At the end of each lesson, compare what you did with your plan and record each <strong>difference from your design</strong>: what changed and why. Your game must work <strong>from the start to the end of a game</strong>.</p>""",
    modele=tableau(["Date","What changed","Why","Constraint concerned"], 2),
    exemple="<p>“I replaced typing the bin name with four coloured buttons: the pupils typed “plastik” and the quiz said “Wrong” (audience constraint).”</p>"),
 ],
 exo_titre="Check your C with this quick test, then your checklist.",
 exo=vf("Good practice or not?", [
   ("I write my questions directly in the program, it's faster.", "faux", "The questions must come from your database."),
   ("My plan says how much time I plan for each step.", "vrai", "That is what lets you follow and adjust the plan."),
   ("I changed the button colours and wrote down why.", "vrai", "A justified change is evidence for C."),
   ("My leaderboard shows the players' first and last names.", "faux", "Nicknames only.")]),
 diapos=["Slide “My action plan” (services, tasks, times)","Slide “My database” (screenshots of tables, relationships, query)","Slide “My game” (screenshots at 2 or 3 moments)","Slide “My justified changes”"],
 check=["My action plan is <strong>written before</strong> programming, with planned times.","It contains <strong>all the services and tasks</strong> of my flowchart.","My database has at least <strong>12 questions</strong> with a source, and the game's questions come <strong>from the database</strong>.","My game <strong>works</strong> from the start to the end of a game.","No <strong>personal data</strong>; free or own images.","I recorded at least <strong>two changes</strong> with their reason."],
 rappels=(4, 9, 10, 11))

D = dict(fichier="project-d.html", lettre="D", titre="Evaluating", icone="🧪", etiquette="D. Evaluating",
 intro="Does your game work <strong>for your audience</strong>? You let them play, you measure, then you judge honestly, with figures. You finish with your proposal to the reading club.",
 taches=[
  T("D.i","My testing methods",
    """<p>Take each constraint of your specification and plan <strong>a test that gives a figure</strong>: a time, a number of right answers, a number of players who want to play again. Add a <strong>before / after</strong> test: do players understand the novel better after one game? Let at least <strong>3 students from your audience</strong> (or from another class) play.</p>""",
    modele=tableau(["Constraint","My test","With whom, how many times","What I measure"], 3)),
  T("D.ii","Is my solution a success?",
    """<p>For each constraint: <strong>yes, partly or no</strong>, with the evidence (the figure). Then explain the <strong>causes</strong>: why it worked, why it did not. A critical evaluation also talks about weaknesses.</p>""",
    exemple="<p>“Before playing, 2 pupils out of 5 knew where to throw a can; after one game, 5 out of 5 (met). But 3 players out of 5 went over 5 minutes (not met): the explanations took too long to read.”</p>"),
  T("D.iii","My improvements",
    """<p>Suggest at least <strong>two precise improvements</strong>, each justified by a test result. Talk about your game, not about what you should have done.</p>""",
    modele="<p>If I had more time, I would … because my tests showed that …</p>"),
 ],
 extra="""
  <section id="reading-club" data-menu="Present to the reading club" class="bloc tache" aria-labelledby="t-club">
    <p class="etiquette"><i>📣</i> Community project</p>
    <h2 id="t-club">My proposal to the reading club</h2>
    <p>Present to the reading club how to reuse your quiz to help people understand the message of a <strong>Togolese or African work</strong> that makes us think about society. Use your database: what stays, what changes?</p>
    <details class="ailleurs"><summary>💡 Sena and Komi's example</summary><p>“Our database keeps the same structure: we only need to replace the Waste table and the questions to make a quiz about actions against malaria.”</p></details>
  </section>""",
 exo_titre="Check your D with this quick test, then your checklist. Then read through and hand in your portfolio.",
 exo=vf("Good evaluation or not?", [
   ("My game is a success because the testers liked it.", "faux", "A figure and a link to a constraint are missing."),
   ("4 players out of 5 finished a game in less than 5 minutes.", "vrai", "A figure, linked to a constraint."),
   ("Improvement: I should have started earlier.", "faux", "An improvement is about the game, not your organisation."),
   ("I also say what did not work, and why.", "vrai", "That is what makes the evaluation critical.")]),
 diapos=["Slide “My tests”","Slide “My results” (table or chart, no names)","Slide “My evaluation against the specification”","Slide “My improvements”","Slide “My proposal to the reading club”","Slide “My sources”"],
 check=["Each test measures <strong>one constraint</strong> of my specification.","I tested with <strong>at least 3 players</strong> from my audience, without their names.","Each constraint has a verdict and <strong>figure-based evidence</strong>.","My 2 improvements are <strong>precise and justified</strong> by my tests.","My proposal to the reading club is based on <strong>my database and my quiz</strong>.","My portfolio is read <strong>out loud</strong> and <strong>handed in</strong> (I check that it opens)."],
 rappels=(8, 5))

U.ecrire("project.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
