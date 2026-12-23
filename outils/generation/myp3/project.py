"""Builds the MYP 3 Project pages (Cinema and heroes, mBot2 robots), English version of outils/generation/pei3/projet.py:
project.html (home) + project-a/b/c/d.html. Run from en/myp3/robots: python3 ../../../outils/generation/myp3/project.py
Same structure as the French pages (one page per criterion, split by strand, checkpoint at the end of each criterion).
Strand wording: MYP design guide, year 3. The course follows the rover mission (training challenge); the project is the REAL
challenge, revealed at the start of the project. Times as in the French version: A 2 h 30, B 4 h, C 4 h 30, class tournament 2 h + D 1 h.
The common thread (Edem's team, the fun-fair cup-carrying robot) is deliberately in ANOTHER context than the tournament.
When a French project page changes, make the same change here."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from projet_criteres import Unite, tableau, vf, organigramme, exemple_ouvert, plan_rempli, taches_du_plan

src = open("conceptual-activity.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

CH = {1:("01-rover-mission.html","Rover mission"),2:("02-rules-up-close.html","The rules up close"),3:("03-mission-macgyver.html","Mission MacGyver"),
      4:("04-simulator.html","The simulator"),5:("05-real-robot.html","The real robot"),6:("06-remote-control-signal.html","Remote control and signal"),
      7:("07-need-interactors.html","Need and interactors"),8:("08-requirements.html","The table of constraints"),9:("09-useful-object.html","An object useful to another")}

PAGES = [("project.html","","The project","the letter, the steps"),
         ("project-a.html","A","Inquiring and analysing","2 h 30"),
         ("project-b.html","B","Developing ideas","4 h"),
         ("project-c.html","C","Creating the solution","4 h 30"),
         ("project-d.html","D","Tournament and evaluating","2 h + 1 h")]

DECO = '<svg class="calage" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="#F7F3EA" stroke-width="1.5"/><path d="M20 2v36M2 20h36" stroke="#F7F3EA" stroke-width="1.5"/></svg>'

U = Unite(niveau=3, titre_unite="Cinema and heroes", deco=DECO,
          css=["base.css","themes/atelier-graphique.css","exercices.css","menus.css"],
          integre=integre, chapitres=CH, pages=PAGES, fil_nom="Edem's team example", lang="en")

def ch(n): return f'<a class="hors-sites" href="{CH[n][0]}">lesson {n}</a><span class="dans-sites">lesson {n} · {CH[n][1]}</span>'
def page(f, t, nom): return f'<a class="hors-sites" href="{f}">{t}</a><span class="dans-sites">“{nom}” page</span>'
SIMU = page("simulator.html?defi", "simulator (challenge version)", "Simulator")
RETRO = page("reverse-engineering.html", "3D page of the mBot2", "Reverse engineering the mBot2")

OFF = {"A.i":"Explain and justify the need for a solution to a problem.",
 "A.ii":"Construct a research plan, which states and prioritizes the primary and secondary research needed to develop a solution to the problem.",
 "A.iii":"Analyse a group of similar products that inspire a solution to the problem.",
 "A.iv":"Develop a design brief, which presents the analysis of relevant research.",
 "B.i":"Develop a design specification, which outlines the success criteria for the design of a solution based on the data collected.",
 "B.ii":"Present a range of feasible design ideas, which can be correctly interpreted by others.",
 "B.iii":"Present the chosen design and outline the reasons for its selection.",
 "B.iv":"Develop accurate planning drawings/diagrams and outline requirements for the creation of the chosen solution.",
 "C.i":"Construct a logical plan, which outlines the efficient use of time and resources, sufficient for peers to be able to follow to create the solution.",
 "C.ii":"Demonstrate excellent technical skills when making the solution.",
 "C.iii":"Follow the plan to create the solution, which functions as intended.",
 "C.iv":"Explain changes made to the chosen design and plan when making the solution.",
 "D.i":"Describe detailed and relevant testing methods, which generate accurate data, to measure the success of the solution.",
 "D.ii":"Explain the success of the solution against the design specification.",
 "D.iii":"Describe how the solution could be improved.",
 "D.iv":"Describe the impact of the solution on the client/target audience."}
MOTS = {"A.i":"explain why our robot is not ready, why we must act, and for whom.",
 "A.ii":"read the rules up close, sort my questions (core + options) and answer them with my sources.",
 "A.iii":"use my MacGyver card again (what the mBot2 can do, what it lacks) and analyse instruments that already exist.",
 "A.iv":"sum up in a few sentences what we are going to program and make, for which event, for whom.",
 "B.i":"write the statement of need, the interactor diagram and the table of constraints (4 rows).",
 "B.ii":"present at least 2 ideas: a strategy tested in the simulator and an instrument as an annotated sketch.",
 "B.iii":"choose a strategy and an instrument, and say why using my table of constraints.",
 "B.iv":"draw the creation flowchart (services, tasks, links), then the instrument with dimensions in mm and what is needed to make it.",
 "C.i":"write the team's action plan: bring in my services and tasks, then add who, how long and with what.",
 "C.ii":"print and fit the instrument, fine-tune the program on the real robot.",
 "C.iii":"follow the plan and arrive at the tournament with an equipped robot that works.",
 "C.iv":"explain what has changed since B, and why.",
 "D.i":"describe my tests during the class tournament: what, how, how many times.",
 "D.ii":"say, with measurements, which rows of the table of constraints are met.",
 "D.iii":"suggest precise improvements for the tournament.",
 "D.iv":"describe the effect of our robot on the audience, and what the innovation changed in the way we produce."}

def T(code, titre, html, modele=None, piege=None, exemple=None):
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple)

# ---------------------------------------------------------------- home
accueil = dict(
 fichier="project.html",
 h1="The project: <span>ready for the arena</span>",
 lead="<strong>Your mission:</strong> our class is organising a robot tournament, and nothing is ready. With your <strong>team</strong> of 4 or 5, you <strong>program</strong> an mBot2 and <strong>fit it</strong> with an instrument to succeed in an event, following its rules.",
 lettre="""<p class="de">From: the games agency · To: the robot teams of the class</p>
<p>Hello teams,</p>
<p>Our agency is looking for the <strong>best programmed and best equipped</strong> robots to conquer its arena. Before choosing, we will attend <strong>your class tournament</strong>, with a jury.</p>
<p>Each team chooses a <strong>main event</strong>:</p>
<ul><li>🧀 <strong>Cheese seeker</strong>: get out of a maze on its own and find the cheese;</li>
<li>📦 <strong>Postman</strong>: deliver coloured parcels to the house of the same colour, with a remote control and pre-programmed actions.</li></ul>
<p>The <strong>dance</strong> and the <strong>beautiful robot</strong> are bonuses. Our requirements:</p>
<ul><li>you do not build the robot: you <strong>program</strong> it (mBlock) and you <strong>equip</strong> it;</li>
<li>one <strong>3D-printed</strong> instrument (2 h of printing at most, outside lessons) and one accessory <strong>made by hand</strong>;</li>
<li>the instrument hides <strong>no sensor</strong> and follows the rules of the event.</li></ul>
<p>Also tell us what the simulator and 3D printing changed in the way you work. Good luck with your preparation!</p>""",
 defis='<p><strong>Statement of inquiry:</strong> Innovations influence production methods.</p><p>In the course, you prepared the <strong>Mars base rover</strong>. Here is the <strong>real challenge</strong>: you follow the same process again, on your own. Your 4 sets of rules are given to you at the start of the project; the fields are in the simulator, challenge version.</p><p>The <strong>class tournament</strong> in step D gives you your test data.</p>',
 cours=f"""<p>The lessons are not part of the project: they are your tools. You use them when a strand asks you to.</p>
<ul><li><strong>Understanding a mission</strong>: {ch(1)}, {ch(2)}.</li>
<li><strong>The robot</strong>: {ch(3)} and the {RETRO}.</li>
<li><strong>Programming</strong>: {ch(4)}, {ch(5)}, {ch(6)} and the {SIMU}.</li>
<li><strong>The design specification</strong>: {ch(7)}, {ch(8)}.</li>
<li><strong>Designing an instrument</strong>: {ch(9)}.</li></ul>""",
 etapes=[("project-a.html","A","Inquiring and analysing · 2 h 30","The problem, the rules up close, the mBot2 and instruments analysed, my design brief."),
         ("project-b.html","B","Developing ideas · 4 h","My design specification, a strategy and an instrument, my choice, the creation flowchart, the dimensioned drawing."),
         ("project-c.html","C","Creating the solution · 4 h 30","The team's action plan, the instrument (printed outside lessons), the fine-tuned program, my changes."),
         ("project-d.html","D","Tournament and evaluating · 2 h + 1 h","The class tournament, my measurements, my success, my improvements, the impact.")],
 taches=[dict(code=k, officiel=OFF[k], mots=MOTS[k]) for k in OFF],
 evaluation="""<p>The team works together, but each student is assessed <strong>individually</strong>, on their own portfolio. Each page ends with a <strong>checkpoint</strong>: you go through your checklist before moving on to the next criterion.</p>
<div class="sommative"><h3>🎯 The summative assessment (1 h, on paper)</h3><p>At the end of the project, a written test, without a computer, on criteria A and D. Keep your portfolio and your measurements: they will help you prepare for it.</p></div>""",
 portfolio="""<p><strong>Everyone keeps their own portfolio</strong>, even if the team works together. It is a presentation (Google Slides recommended, PowerPoint accepted) with <strong>one slide per aspect</strong>. You fill in a few at each checkpoint. Your teacher gives you the <strong>template to copy</strong> and where to hand it in.</p>
<p>This website <strong>saves nothing</strong>: the checkboxes are only there to guide you.</p>""",
 fil_rouge=("Edem's team and the fun-fair robot", """<p>To help you, each strand shows an example <strong>in another context</strong> than yours. Edem's team is preparing an mBot2 for a primary school <strong>fun fair</strong>: the robot follows a line on the floor and brings cups of water to the tables. It stops in front of each table thanks to the ultrasonic sensor. Their instrument: a 3D-printed <strong>cup holder</strong>.</p>
<p>Their event is not yours: look at <strong>how</strong> they do it, then do it for your event.</p>"""),
)

# ---------------------------------------------------------------- A
A = dict(fichier="project-a.html", lettre="A", titre="Inquiring and analysing", icone="🔎", etiquette="A. Inquiring and analysing · 2 h 30",
 intro="Before programming anything, your team chooses its event and gathers what it needs to know. The four strands follow on from each other: each one uses the one before.",
 taches=[
  T("A.i","The problem and why it must be solved",
    """<p>Watch the video of the real challenge, read the agency's letter again and look through the 4 sets of rules. With your team, choose the <strong>main event</strong> (cheese or postman). The topic is set: <em>our class is organising a robot tournament, and nothing is ready</em>. Then write a text in <strong>three parts</strong>.</p>
<ol><li><strong>The problem.</strong> What is missing for your event (the program, the instrument, the design, the settings). Base it on <strong>a fact, a figure or an observation</strong>: a rule from the rules, a first test in the simulator…</li>
<li><strong>My client.</strong> Describe <strong>a specific client</strong> (the games agency, the jury or the class): who they are, what they expect, and <strong>how the problem affects them</strong>.</li>
<li><strong>The need, explained and justified.</strong> <em>Explain</em>: “My client needs…”. <em>Justify</em>: “It is important, because if nothing changes…”.</li></ol>""",
    modele="<p><strong>The problem:</strong> our class is organising a robot tournament, and nothing is ready: … (fact, figure or observation). We have chosen the … event. <strong>My client:</strong> … The problem affects them, because … <strong>The need:</strong> my client needs … It is important, because if nothing changes, …</p>",
    piege="The problem alone is not enough. Without a <strong>described client</strong> and a <strong>need that is explained and justified</strong>, A.i is not complete.",
    exemple="""<p><strong>The problem:</strong> the fun fair is in 3 weeks and our robot cannot follow the line, stop at the tables or carry a cup. In the first test in the simulator, it left the line after 40 cm.</p>
<p><strong>My client:</strong> the fun-fair volunteers, who are pupils' parents. They have to serve 20 tables at once and run around all day.</p>
<p><strong>The need:</strong> they need a robot that brings water to the tables on its own. It is important, because if nothing changes, the guests will wait for their water in the hot sun.</p>"""),
  T("A.ii","What exactly is my mission?",
    f"""<p>Do as you did for the rover in {ch(2)}: read the rules <strong>up close</strong> and write your <strong>sorted</strong> questions. Your list contains the <strong>core</strong> and <strong>at least 2 options</strong>. For each question: primary or secondary, where to look, and in what order.</p>
<p><strong>The core</strong>: the <strong>rules</strong> of the event (field, time, points); the <strong>mBot2</strong> (what it can do, its limits); the <strong>audience</strong> (what the agency, the class and the jury expect).</p>
<p><strong>Options</strong>: programming strategies for my event; fixing an instrument without blocking the sensors; using as little energy as possible on a run (P = U × I, energy counter in the {SIMU}); materials and printing time; making the robot beautiful and recognisable.</p>""",
    modele=tableau(["My question","Primary or secondary","Where to look","Order","What I found + source"], 5),
    piege="“Are we going to win?” has no answer. “How long does our robot take to get out of the maze in the simulator?” has one."),
  T("A.iii","I analyse the robot and what exists",
    f"""<p>Two analyses, quick and precise:</p>
<ol><li><strong>The mBot2</strong>, with your card from {ch(3)} and the {RETRO}: what does what (sensors, CyberPi, motors, battery), where an instrument can be fixed, what must not be hidden.</li>
<li><strong>Two or three existing instruments or robots</strong> that do a job close to yours (challenge videos, delivery robots, robot-arm grippers…): what I take from them, what I avoid.</li></ol>""",
    exemple="<p>“Restaurant waiter robots have trays with high edges: I take the idea of a rim. But they are heavy and slow: our cup holder must stay light, otherwise the mBot2 drains its battery faster.”</p>"),
  T("A.iv","My design brief",
    """<p>Sum up your research in 3 or 4 sentences: what you are going to <strong>program</strong> and <strong>make</strong>, for <strong>which event</strong>, for <strong>whom</strong>, and the <strong>2 or 3 findings</strong> from your research that guide what comes next.</p>""",
    exemple="<p>“Our team will program the mBot2 so that it follows the line and stops at each table, and make it a printed cup holder, for the fun-fair guests. The fun-fair rules forbid running near the tables: the robot will go at 30 % of its speed. The ultrasonic sensor must stay free. We will test in the simulator first.”</p>"),
 ],
 exo_titre="Check your A with this short quiz, then your checklist.",
 exo=vf("Good practice or not?", [
   ("I note where I found each answer (rules, simulator, robot, website, person).", "vrai", "Each answer has its source."),
   ("My list of questions only contains the core.", "faux", "You also need at least 2 options."),
   ("I fix the instrument in front of the ultrasonic sensor, it is easier.", "faux", "A hidden sensor no longer measures anything."),
   ("My design brief mentions findings from my research.", "vrai", "That is what links it to the analysis.")]),
 diapos=["Slide “The challenge and my event”","Slide “The problem and why it must be solved”","Slide “My sorted questions”","Slide “What I found” (rules, robot, audience, sources)","Slide “The mBot2 and existing products”","Slide “My design brief”"],
 check=["I wrote the problem, <strong>for whom</strong>, and why we must act.","My list contains the <strong>core</strong> and <strong>at least 2 options</strong>, ranked, with where to look.","I noted my <strong>sources</strong>.","I analysed the mBot2 and <strong>at least 2</strong> existing products.","My brief says <strong>what, for which event, for whom</strong>."],
 rappels=(2, 3))

# Même découpage en B.iv (organigramme) et en C.i (plan d'action)
SERVICES = [
 ('Strategy', 'Choose the route and the stops ; Set the limits of the instrument', '', 'Strategy sheet, the shared rules'),
 ('Movement', 'Follow the line ; Start again after a stop', '1', '“follow” block, the robot stays on the line'),
 ('Sensors', 'Find the table ; Stop in front of the table', '1', '“stop” block, the robot finds the right table'),
 ('Cup holder', 'Draw the part in 3D ; Print the part', '1', 'cup-holder.stl, the instrument that carries'),
 ('Accessory', 'Choose the fabric ; Make the tablecloth', '1', 'The tablecloth, the mood of the fun fair'),
 ('Full program', 'Bring the blocks together ; Test a full round in the simulator', '2, 3', 'funfair.json, a full round'),
 ('Equipped robot', 'Upload the program ; Fix the instrument and the tablecloth', '4, 5, 6', 'The assembled robot, ready to run'),
 ('Tests and settings', 'Measure three tests ; Change one value at a time', '7', 'A fine-tuned robot that reaches its level'),
]
PLAN = [
 ('1', 'Strategy', 'Choose the route and the stops', 'Whole team', '10 min', 'Map of the field', 'The route and the stops are drawn.'),
 ('1', 'Strategy', 'Set the limits of the instrument', 'Whole team', '10 min', 'Specification, robot', 'The size, the mass and the areas to leave free are written down.'),
 ('2', 'Movement', 'Follow the line', 'Afi', '30 min', 'Simulator', 'The robot never leaves the line over 3 runs.'),
 ('2', 'Movement', 'Start again after a stop', 'Afi', '20 min', 'Simulator', 'The robot starts again by itself 5 times out of 5.'),
 ('2', 'Sensors', 'Find the table', 'Kodjo', '30 min', 'Simulator', 'The right table is found 5 times out of 5.'),
 ('2', 'Sensors', 'Stop in front of the table', 'Kodjo', '20 min', 'Simulator', 'The robot stops without touching the table.'),
 ('2', 'Cup holder', 'Draw the part in 3D', 'Edem', '50 min', 'FreeCAD, dimensioned drawing', 'The dimensions match the drawing.'),
 ('2', 'Cup holder', 'Print the part', 'Edem', '1 h 40, outside lessons', '3D printer', 'A cup fits in each slot.'),
 ('2', 'Accessory', 'Choose the fabric', 'Mawuena', '10 min', 'Fabric scraps', 'The fabric covers the top of the robot.'),
 ('2', 'Accessory', 'Make the tablecloth', 'Mawuena', '30 min', 'Scissors, needle, thread', 'The tablecloth does not hide any sensor.'),
 ('3', 'Full program', 'Bring the blocks together', 'Afi and Kodjo', '20 min', 'mBlock', 'One single program contains both blocks.'),
 ('3', 'Full program', 'Test a full round in the simulator', 'Afi and Kodjo', '20 min', 'Simulator', 'All 10 tables are served.'),
 ('4', 'Equipped robot', 'Upload the program', 'Kodjo', '10 min', 'Real robot, cable', 'The program starts on the robot.'),
 ('4', 'Equipped robot', 'Fix the instrument and the tablecloth', 'Edem and Mawuena', '15 min', 'Screws or clips', 'Nothing moves when the robot runs.'),
 ('5', 'Tests and settings', 'Measure three tests', 'Whole team', '30 min', 'Field, stopwatch, cups', 'Three results are written in the test log.'),
 ('5', 'Tests and settings', 'Change one value at a time', 'Whole team', '40 min', 'Field, test log', '9 cups out of 10 arrive without spilling.'),
]

# ---------------------------------------------------------------- B
B = dict(fichier="project-b.html", lettre="B", titre="Developing ideas", icone="✏️", etiquette="B. Developing ideas · 4 h",
 intro="You write what the equipped robot must achieve, then look for several ways to get there: in the simulator for the program, on paper for the instrument.",
 taches=[
  T("B.i","My design specification",
    f"""<p>Three tools, in this order ({ch(7)}, {ch(8)}):</p>
<ol><li><strong>The statement of need</strong>: “The equipped robot helps … by acting on … so that …”</li>
<li><strong>The interactor diagram</strong>: the robot in the centre, at most 4 elements around it (field, parcels or cheese, driver, rules, battery…), the main function and the constraint functions.</li>
<li><strong>The table of constraints</strong>: 4 rows, the MF and 3 constraints, each with a <strong>criterion</strong> and a <strong>level</strong>. This is the table you will test at the class tournament.</li></ol>""",
    modele=tableau(["Function","Criterion","Level","Flexibility (option)"], 4),
    exemple="""<table><thead><tr><th>Function</th><th>Criterion</th><th>Level</th></tr></thead><tbody>
<tr><td>MF: bring a cup of water to each table</td><td>Cups delivered without spilling</td><td>9 out of 10</td></tr>
<tr><td>CF1: follow the line on the floor</td><td>Times it leaves the line</td><td>0 over the run</td></tr>
<tr><td>CF2: leave the ultrasonic sensor free</td><td>Area in front of the sensor</td><td>yes / no (F0)</td></tr>
<tr><td>CF3: save the battery</td><td>Battery used for 10 tables</td><td>less than 5 %</td></tr></tbody></table>""",
    piege="“Fast”, “strong”, “pretty” are not levels. Ask yourself: how will I check it during the tournament?"),
  T("B.ii","My ideas: a strategy and an instrument",
    f"""<p>At least <strong>two ideas</strong>, that someone else can understand without you:</p>
<ul><li>a <strong>strategy</strong> programmed and tried in the {SIMU} (program saved as .json, screenshot of the blocks);</li>
<li>an <strong>instrument</strong> as an annotated sketch, with the method from {ch(9)}: adaptability (how it is fixed), working principle (how it works), harmony (it goes with the robot).</li></ul>
<p>A very useful option: a second strategy or a second instrument, so that you can really compare.</p>"""),
  T("B.iii","My choice and my reasons",
    """<p>Compare your ideas <strong>row by row</strong> with your table of constraints, then choose. Give at least <strong>two reasons</strong> taken from the table, and measurements from the simulator if you have them.</p>""",
    exemple="<p>“We keep stopping with the ultrasonic sensor rather than counting the turns: in the simulator, it stops at the right table 10 times out of 10, against 7 out of 10 (MF). The cup holder with 2 slots weighs less than the one with 4 (CF3).”</p>"),
  T("B.iv","The creation flowchart and the dimensioned drawing",
    """<h3>1. The creation flowchart</h3>
<p>You split a creation the way a team shares its work. Each part is called a <strong>system</strong>, or a <strong>service</strong>. A service does its tasks in order, then <strong>gives</strong> its result to the others.</p>
<ol><li><strong>Name your services</strong>: strategy, movement, sensors, instrument, accessory, full program…</li>
<li><strong>Write the tasks</strong> of each service, in order.</li>
<li><strong>Link the services.</strong> Ask yourself: “Which services do I need before I can start this one?” If it waits for another service, it comes after it: they work <strong>in sequence</strong>. If two services do not wait for each other, they work <strong>in parallel</strong>.</li>
<li><strong>Note what each service gives</strong>: the name of the file, block or part, <strong>and</strong> what it represents.</li></ol>
<p>Do not write times or people here: they belong in the action plan, in C.i.</p>""" + exemple_ouvert("The flowchart of Edem's team", organigramme(SERVICES) + """<p>Services 2, 3, 4 and 5 move forward in parallel: nobody waits for the printer to start programming. Service 7 waits for services 4, 5 and 6: you cannot assemble a robot without a program or an instrument.</p>""")
    + """<h3>Your turn: your flowchart</h3><p>Fill in the five columns: your flowchart is drawn for you. Then copy it into your portfolio.</p><div class="orga-moi"></div>
<h3>2. The dimensioned drawing of the instrument</h3>
<p>This is the plan for the service that makes the instrument. Draw the chosen instrument: 2D orthographic views or a dimensioned perspective, in mm, in FreeCAD (drawing sheet) or by hand. Then list the <strong>requirements</strong> to make it: material, dimensions, screws or clips, tools, hand-made accessory.</p>""",
    modele=tableau(["What is needed","Quantity or value","For which service?"], 3),
    piege="Leave a little clearance for 3D printing: a 3.2 mm slot for a 3 mm part."),
 ],
 exo_titre="Check your B with this short quiz, then your checklist.",
 exo=vf("Can this level be checked?", [
   ("The robot goes fast.", "faux", "Give a value: “less than 2 min for the run”."),
   ("At least 3 parcels delivered out of 4.", "vrai", "You count during the run."),
   ("The colour sensor stays visible: yes / no.", "vrai", "A yes/no is a level."),
   ("The instrument is strong.", "faux", "Be precise: “does not come off after 3 runs”." )]),
 diapos=["Slide “My design specification” (need, interactors, table)","Slide “My ideas” (screenshot of the program, sketch)","Slide “My choice and my reasons”","Slide “My creation flowchart”","Slide “The dimensioned drawing and the requirements”"],
 check=["My table has <strong>4 rows</strong> with levels that can be checked.","My program is <strong>saved</strong> (.json) and tested in the simulator.","My sketch shows how the instrument is fixed <strong>without blocking the sensors</strong>.","My choice gives at least <strong>2 reasons</strong> linked to the table.","My flowchart shows the <strong>services</strong>, their tasks and what is done <strong>in parallel</strong>.","My drawing has <strong>dimensions in mm</strong> and I have listed the requirements."],
 rappels=(7, 8, 9, 4))

# ---------------------------------------------------------------- C
C = dict(fichier="project-c.html", lettre="C", titre="Creating the solution", icone="🛠️", etiquette="C. Creating the solution · 4 h 30",
 intro="The robots rotate between the teams: without a plan, you miss your turn. You organise, you make, you adjust, and you write down what changes.",
 taches=[
  T("C.i","The team's action plan",
    """<p>Go back to your <strong>creation flowchart</strong> (B.iv): the same services and the same tasks. Now add the time, the people and the resources. Another team must be able to follow your plan.</p>
<ol><li><strong>Copy</strong> each service and its tasks, one task per row.</li>
<li><strong>Number the order.</strong> Two services in parallel have the same number.</li>
<li><strong>Complete</strong>: who, how long, with what (robot, printer, tool).</li>
<li><strong>Write “Finished when…”</strong>: the result that shows the task is finished.</li></ol>
<p>Two services in parallel cannot use the same robot at the same moment. Plan your turn on the robot and the printing outside lessons.</p>""" + exemple_ouvert("The plan of Edem's team", plan_rempli(["Order","Service","Task","Who?","Planned time","Resources","Finished when… (tick)"], taches_du_plan(SERVICES, PLAN))),
    modele=tableau(["Order","Service","Task","Who?","Planned time","Resources","Finished when… (tick)"], 6)),
  T("C.ii","I make and fine-tune",
    f"""<p>Two jobs at the same time:</p>
<ul><li><strong>The instrument</strong>: 3D printed outside lessons (2 h at most, otherwise a hand-made version), fitted without damaging the robot, and one hand-made accessory.</li>
<li><strong>The program</strong>: uploaded to the real robot, then adjusted with the method from {ch(5)}: same start, battery charged, <strong>only one value changed at a time</strong>, 3 tests, a test log.</li></ul>""",
    modele=tableau(["Test","What I changed","Measured result","Keep it?"], 3)),
  T("C.iii","I follow the plan",
    """<p>At each lesson, tick what is finished in the last column and adjust what comes next. At the end, the equipped robot must be <strong>ready for the tournament</strong>: battery charged, program uploaded, instrument fixed.</p>"""),
  T("C.iv","My changes explained",
    """<p>Compare what you did with your B: each change to the <strong>design</strong> or the <strong>plan</strong>, with its reason (a measurement, a failed test, a time problem).</p>""",
    exemple="<p>“On the real table, the robot turned too short: we changed the angle from 90° to 97° (3 tests out of 3). The cup holder touched the sensor: we moved it back by 8 mm. Printing took 2 h 10: we reduced the infill.”</p>"),
 ],
 exo_titre="Check your C with this short quiz, then your checklist.",
 exo=vf("Good method or not?", [
   ("I change the speed and the angle at the same time to save time.", "faux", "One value at a time, otherwise you do not know which one mattered."),
   ("I repeat each test 3 times.", "vrai", "A single test can be misleading."),
   ("Each task in the plan has someone in charge.", "vrai", "Otherwise nobody does it."),
   ("I only write down the tests that worked.", "faux", "Failed tests explain your changes.")]),
 diapos=["Slide “Our action plan” (services, tasks and names)","Slide “Our instrument” (photos: printed and hand-made)","Slide “My test log”","Slide “My changes explained”"],
 check=["My plan contains <strong>all the services and tasks</strong> of my flowchart.","Each task in the plan has <strong>someone in charge</strong> and a planned time.","Printing takes <strong>2 h at most</strong>.","I changed <strong>only one value</strong> at a time during the tests.","I explained at least <strong>2 changes</strong>.","The equipped robot is <strong>ready</strong> (battery charged, program uploaded)."],
 rappels=(5, 6, 9))

# ---------------------------------------------------------------- D
D = dict(fichier="project-d.html", lettre="D", titre="Tournament and evaluating", icone="🧪", etiquette="D. Evaluating · tournament 2 h + evaluation 1 h",
 intro="The <strong>class tournament</strong> gives you your data: each team runs several times, in the same conditions. Then you judge your robot with these measurements.",
 taches=[
  T("D.i","My tests during the class tournament",
    """<p>Before the tournament, prepare a measurement sheet: for <strong>each row of your table of constraints</strong>, what you measure, how, how many times. During the tournament: at least <strong>2 runs</strong>, and the opinion of the class and the jury, without names.</p>
<p>If something breaks down or you are absent, do your tests in the simulator or in another lesson, and say so.</p>""",
    modele=tableau(["Row of the table","What I measure","How","Run 1","Run 2"], 4)),
  T("D.ii","Is my solution a success?",
    """<p>For each row of the table: the measured result and <strong>met, partly met or not met</strong>. Then explain why: the cause of a success, the cause of a failure.</p>""",
    exemple="<p>“MF: 8 cups delivered out of 10, below our level of 9 (partly met): the cups slipped in the turns. CF1: 0 times off the line (met). CF3: 4 % of battery for 10 tables (met).”</p>"),
  T("D.iii","My improvements",
    """<p>At least <strong>two precise improvements</strong>, each justified by a measurement, for the tournament. They are about the equipped robot, not about what you should have done.</p>""",
    modele="<p>For the tournament, I … because during the class tournament, … (measurement).</p>"),
  T("D.iv","The impact and the production methods",
    """<p>Two parts:</p>
<ol><li><strong>The impact on the audience</strong>: what did the class and the jury say? Does our equipped robot meet the agency's expectations?</li>
<li><strong>The production methods</strong>: compare the simulator and the real robot, then making by hand and 3D printing, with measurements (time, number of tests, result). Did the innovation change the way you produce? This is your answer to the statement of inquiry.</li></ol>""",
    exemple="<p>“The simulator let us do 15 tests in 20 minutes, against 4 on the real robot. But only the real robot showed that the cups slipped. The hand-made tablecloth took 10 minutes, the printed cup holder 1 h 40, but it is more precise.”</p>"),
 ],
 exo_titre="Check your D with this short quiz, then your checklist. Then read through your portfolio and hand it in.",
 exo=vf("Good evaluation or not?", [
   ("Our robot is a success because the jury clapped.", "faux", "You need a measurement linked to a row of the table."),
   ("Run 2: 4 parcels out of 4 in 1 min 55, level met.", "vrai", "A measurement, a level, a verdict."),
   ("Improvement: we should have been better organised.", "faux", "An improvement is about the equipped robot."),
   ("I compare the simulator and the real robot with figures.", "vrai", "That is how you explore the statement of inquiry.")]),
 diapos=["Slide “My tests and measurements at the tournament”","Slide “My table of constraints checked”","Slide “My improvements”","Slide “The impact and two production methods compared”"],
 check=["I did at least <strong>2 runs</strong> and one measurement for each row.","Each row of the table has a <strong>verdict</strong> and a <strong>cause</strong>.","My improvements are about the <strong>solution</strong>, with a measurement.","My comparison of the methods gives <strong>2 examples with figures</strong>.","My portfolio is <strong>read through</strong> and <strong>handed in</strong>."],
 rappels=(8, 5))

U.ecrire("project.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
