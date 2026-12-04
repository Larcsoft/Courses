"""MYP 3 · Cinema and heroes (robots mBot2), English version of the PEI 3 project.
Generates project.html (home) + project-a/b/c/d.html. Run from en/myp3/robots:
    python3 ../../../outils/generation/myp3/projet.py
Structure: one page per criterion, split by strand, checkpoint at the end of each criterion (model of the U3&4 project pages,
projet_criteres_en.py). Content follows the PEI 3 rover course (the real challenge is discovered in the project only).
Official strands: MYP Design guide, year 3. Worked example (Edem's team, the fun-fair cup-carrier robot) is in ANOTHER context on purpose."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from projet_criteres_en import Unite, tableau, vf

src = open("01-rover-mission.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

CH = {1:("01-rover-mission.html","Launching the rover mission"),2:("02-rules.html","The rules under the magnifying glass"),3:("03-mission-macgyver.html","Mission MacGyver"),
      4:("04-simulator.html","Programming in the simulator"),5:("05-real-robot.html","From the simulator to the real robot"),6:("06-remote-control-signal.html","The remote control and the signal"),
      7:("07-need-interactors.html","Need and interactors"),8:("08-constraints-table.html","The table of constraints"),9:("09-useful-object.html","An object useful to another")}

PAGES = [("project.html","","The project","the letter, the stages"),
         ("project-a.html","A","Inquiring and analysing","2 h 30"),
         ("project-b.html","B","Developing ideas","4 h"),
         ("project-c.html","C","Creating the solution","4 h 30"),
         ("project-d.html","D","Evaluating","tournament 2 h + 1 h")]

DECO = '<svg class="calage" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="#F7F3EA" stroke-width="1.5"/><path d="M20 2v36M2 20h36" stroke="#F7F3EA" stroke-width="1.5"/></svg>'

U = Unite(niveau=3, titre_unite="Cinema and heroes", deco=DECO,
          css=["base.css","themes/atelier-graphique.css","exercices.css","menus.css"],
          integre=integre, chapitres=CH, pages=PAGES, fil_nom="Example from Edem's team")

def ch(n): return f'<a class="hors-sites" href="{CH[n][0]}">lesson {n}</a><span class="dans-sites">lesson {n} · {CH[n][1]}</span>'
def page(f, t, nom): return f'<a class="hors-sites" href="{f}">{t}</a><span class="dans-sites">page “{nom}”</span>'
SIMU = page("simulator.html?defi", "simulator (challenge version)", "Simulator")
RETRO = page("reverse-engineering.html", "3D page of the mBot2", "Reverse engineering of the mBot2")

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
 "A.ii":"build my research plan (core + options), prioritise it and answer it with my sources.",
 "A.iii":"analyse the mBot2 (who does what) and tools or robots that already exist.",
 "A.iv":"sum up in a few sentences what we will program and make, for which challenge, for whom.",
 "B.i":"write the statement of need, the interactor diagram and the table of constraints (4 rows).",
 "B.ii":"present at least 2 ideas: a strategy tested in the simulator and a tool as an annotated sketch.",
 "B.iii":"choose a strategy and a tool, and say why using my table of constraints.",
 "B.iv":"draw the tool with dimensions in mm and list what is needed to make it.",
 "C.i":"write the team's making plan: tasks, order, who, how long, with what.",
 "C.ii":"print and fit the tool, fine-tune the program on the real robot.",
 "C.iii":"follow the plan and arrive at the tournament with an equipped robot that works.",
 "C.iv":"explain what changed since B, and why.",
 "D.i":"describe my tests during the class tournament: what, how, how many times.",
 "D.ii":"say, with measurements, which rows of the table of constraints are met.",
 "D.iii":"suggest precise improvements for the next tournament.",
 "D.iv":"describe the effect of our robot on the audience, and what the innovations changed in the way we produce."}

def T(code, titre, html, modele=None, piege=None, exemple=None):
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple)

# ---------------------------------------------------------------- home
accueil = dict(
 fichier="project.html",
 h1="The project: <span>ready for the arena</span>",
 lead="<strong>Your mission:</strong> our class is organising a robot tournament, and nothing is ready. With your <strong>team</strong> of 4 or 5, you <strong>program</strong> an mBot2 and <strong>equip</strong> it with a tool to succeed in one challenge, following its rules. In the course, you prepared the Mars base rover step by step: now you do the same method again for the real challenge.",
 lettre="""<p class="de">From: the games agency · To: the class robot teams</p>
<p>Hello teams,</p>
<p>Our agency is looking for the <strong>best programmed and best equipped</strong> robots to conquer its arena. Before choosing, we will watch <strong>your class tournament</strong>, with a jury.</p>
<p>Each team chooses a <strong>main challenge</strong>:</p>
<ul><li>🧀 <strong>Cheese-seeking robot</strong>: get out of a maze on its own and find the cheese;</li>
<li>📦 <strong>Postman robot</strong>: deliver coloured parcels to the house of the same colour, with a remote control and pre-programmed actions.</li></ul>
<p>The <strong>dance</strong> and the <strong>beautiful robot</strong> are bonuses. Our requirements:</p>
<ul><li>you do not build the robot: you <strong>program</strong> it (mBlock) and you <strong>equip</strong> it;</li>
<li>one tool <strong>3D printed</strong> (2 h of printing maximum) and one accessory <strong>made by hand</strong>;</li>
<li>the tool hides <strong>no sensor</strong> and respects the rules of the challenge;</li>
<li>the robot must use its energy wisely: the battery must last the whole challenge.</li></ul>
<p>Tell us also what the simulator and 3D printing changed in the way you work. Good luck with your preparation!</p>""",
 defis=f'<p><strong>Statement of inquiry:</strong> Innovations influence production methods.</p><p>Read the 4 rules of the real challenge under the magnifying glass, as you did for the rover ({ch(2)}). The challenge fields are in the {SIMU}. 3D printing is done outside lessons.</p><p>The final tournament takes place <strong>after</strong> the unit: it does not count in the mark. The <strong>class tournament</strong> in stage D gives you your test data.</p>',
 cours=f"""<p>The lessons are not part of the project: they are your tools. Use them when a task asks you to.</p>
<ul><li><strong>Understanding the challenge</strong>: {ch(1)}, {ch(2)}.</li>
<li><strong>The robot</strong>: {ch(3)} and the {RETRO}.</li>
<li><strong>Programming</strong>: {ch(4)}, {ch(5)}, {ch(6)} and the {SIMU}.</li>
<li><strong>The design specification</strong>: {ch(7)}, {ch(8)}.</li>
<li><strong>Designing a tool</strong>: {ch(9)}.</li></ul>""",
 etapes=[("project-a.html","A","Inquiring and analysing · 2 h 30","The problem, my research plan, the mBot2 and tools analysed, my design brief."),
         ("project-b.html","B","Developing ideas · 4 h","My design specification, a strategy and a tool, my choice, the dimensioned drawing."),
         ("project-c.html","C","Creating the solution · 4 h 30","The team plan, the printed tool, the fine-tuned program, my changes."),
         ("project-d.html","D","Evaluating · 2 h + 1 h","The class tournament, my measurements, my success, my improvements, the impact.")],
 taches=[dict(code=k, officiel=OFF[k], mots=MOTS[k]) for k in OFF],
 evaluation="""<p>The team works together, but each student is assessed <strong>individually</strong>, on their own portfolio. Each page ends with a <strong>checkpoint</strong>: you check your checklist before moving on to the next criterion.</p>
<div class="sommative"><h3>🎯 The summative assessment (on paper)</h3><p>At the end of the project, a written test, without a computer, on criteria A and D. Keep your portfolio and your measurements: they will help you prepare.</p></div>""",
 portfolio="""<p><strong>Everyone keeps their own portfolio</strong>, even if the team works together. It is a presentation (Google Slides recommended, PowerPoint accepted) with <strong>one slide per strand</strong>. You fill in a few at each checkpoint. Your teacher gives you the <strong>template to copy</strong> and where to hand it in.</p>
<p>This site <strong>saves nothing</strong>: the checkboxes are only there to guide you.</p>""",
 fil_rouge=("Edem's team and the fun-fair robot", """<p>To help you, each task shows an example <strong>in another context</strong> than yours. Edem's team is preparing an mBot2 for a primary school <strong>fun fair</strong>: the robot follows a line on the floor and brings cups of water to the tables. It stops in front of each table thanks to the ultrasonic sensor. Their tool: a 3D-printed <strong>cup holder</strong>.</p>
<p>Their challenge is not yours: look at <strong>how</strong> they do it, then do it for your challenge.</p>"""),
)

# ---------------------------------------------------------------- A
A = dict(fichier="project-a.html", lettre="A", titre="Inquiring and analysing", icone="🔎", etiquette="A. Inquiring and analysing · 2 h 30",
 intro="Before programming anything, your team chooses its challenge and gathers what it needs to know. The four strands follow on from each other: each one uses the previous one.",
 taches=[
  T("A.i","The problem and the need",
    """<p>Watch the video of the real challenge and read the agency's letter again. With your team, choose the <strong>main challenge</strong> (cheese or postman). Then explain the problem in your own words:</p>
<ol><li><strong>What is missing</strong>: the program? the tool? the design? the settings?</li>
<li><strong>Who</strong> it is a problem for: the team, the class, the jury, the agency.</li>
<li><strong>Why we must act</strong>: what happens if nothing changes.</li></ol>""",
    modele="<p>Our class is organising a robot tournament, and nothing is ready: … We have chosen the … challenge. It is a problem for … because … If nothing changes, …</p>",
    exemple="<p>“The fun fair is in 3 weeks and our robot cannot follow the line, stop at the tables or carry a cup. The volunteers cannot serve 20 tables at once: if it is not ready, the guests will wait for their water in the sun.”</p>"),
  T("A.ii","My research plan",
    f"""<p>Read the rules under the magnifying glass and write your sorted questions, as in {ch(2)} for the rover. Your plan contains the <strong>core</strong> and <strong>at least 2 options</strong>. For each question: primary or secondary, where to look, and in what order.</p>
<p><strong>The core</strong>: the <strong>rules</strong> of the challenge (field, time, points); the <strong>mBot2</strong> (what it can do, its limits: your MacGyver sheet from {ch(3)}); the <strong>audience</strong> (what the agency, the class and the jury expect).</p>
<p><strong>Options</strong>: programming strategies for my challenge; tools already invented for similar robots; fixing a tool without getting in the way of the sensors; using as little energy as possible on a route (P = U × I, energy counter in the {SIMU}); materials and printing time; making the robot beautiful and recognisable.</p>""",
    modele=tableau(["My question","Primary or secondary","Where to look","Order","What I found + source"], 5),
    piege="“Will we win?” has no answer. “How long does our robot take to get out of the maze in the simulator?” has one."),
  T("A.iii","I analyse the robot and what exists",
    f"""<p>Two analyses, quick and precise:</p>
<ol><li><strong>The mBot2</strong>, with the {RETRO}: who does what (sensors, CyberPi, motors, battery), where a tool can be fixed, what must not be hidden.</li>
<li><strong>Two or three existing tools or robots</strong> that do a job close to yours (videos of the challenge, delivery robots, robotic arm grippers…): what I take from them, what I avoid.</li></ol>""",
    exemple="<p>“Restaurant waiter robots have trays with high edges: we take the idea of a rim. But they are heavy and slow: our cup holder must stay light, otherwise the mBot2 drains its battery faster.”</p>"),
  T("A.iv","My design brief",
    """<p>Sum up your research in 3 or 4 sentences: what you are going to <strong>program</strong> and <strong>make</strong>, for <strong>which challenge</strong>, for <strong>whom</strong>, and the <strong>2 or 3 findings</strong> from your research that guide what comes next.</p>""",
    exemple="<p>“Our team will program the mBot2 to follow the line and stop at each table, and make it a printed cup holder, for the fun-fair guests. The fun-fair rules forbid running near the tables: the robot will go at 30 % of its speed. The ultrasonic sensor must stay free. We will test in the simulator first.”</p>"),
 ],
 exo_titre="Check your A with this short test, then your checklist.",
 exo=vf("Good practice or not?", [
   ("I note where I found each answer (rules, simulator, robot, website, person).", "vrai", "Each answer has its source."),
   ("My research plan contains only the core.", "faux", "You also need at least 2 options."),
   ("I fix the tool in front of the ultrasonic sensor, it is easier.", "faux", "A hidden sensor no longer measures anything."),
   ("My design brief mentions findings from my research.", "vrai", "That is what links it to the analysis.")]),
 diapos=["Slide “The challenge and my choice”","Slide “The problem and the need”","Slide “My research plan” (and my answers, with sources)","Slide “The mBot2 and existing products”","Slide “My design brief”"],
 check=["I wrote the problem, <strong>for whom</strong>, and why we must act.","My plan contains the <strong>core</strong> and <strong>at least 2 options</strong>, prioritised, with where to look.","I noted my <strong>sources</strong>.","I analysed the mBot2 and <strong>at least 2</strong> existing products.","My brief says <strong>what, for which challenge, for whom</strong>."],
 rappels=(2, 3))

# ---------------------------------------------------------------- B
B = dict(fichier="project-b.html", lettre="B", titre="Developing ideas", icone="✏️", etiquette="B. Developing ideas · 4 h",
 intro="You write what the equipped robot must achieve, then you look for several ways to get there: in the simulator for the program, on paper for the tool.",
 taches=[
  T("B.i","My design specification",
    f"""<p>Three tools, in this order ({ch(7)}, {ch(8)}):</p>
<ol><li><strong>The statement of need</strong>: “The equipped robot helps … by acting on … so that …”</li>
<li><strong>The interactor diagram</strong>: the robot in the centre, at most 4 elements around it (field, parcel or cheese, driver, rules, battery…), the main function and the constraint functions.</li>
<li><strong>The table of constraints</strong>: 4 rows, the MF and 3 constraints, each with a <strong>criterion</strong> and a <strong>level</strong>. This is the table you will test at the class tournament.</li></ol>""",
    modele=tableau(["Function","Criterion","Level","Flexibility (option)"], 4),
    exemple="""<table><thead><tr><th>Function</th><th>Criterion</th><th>Level</th></tr></thead><tbody>
<tr><td>MF: bring a cup of water to each table</td><td>Cups delivered without spilling</td><td>9 out of 10</td></tr>
<tr><td>CF1: follow the line on the floor</td><td>Times off the line</td><td>0 on the route</td></tr>
<tr><td>CF2: leave the ultrasonic sensor free</td><td>Area in front of the sensor</td><td>yes / no (F0)</td></tr>
<tr><td>CF3: save the battery</td><td>Battery used for 10 tables</td><td>less than 5 %</td></tr></tbody></table>""",
    piege="“Fast”, “strong”, “nice” are not levels. Ask yourself: how will I check it during the tournament?"),
  T("B.ii","My ideas: a strategy and a tool",
    f"""<p>At least <strong>two ideas</strong>, that someone else can understand without you:</p>
<ul><li>a <strong>strategy</strong> programmed and tried in the {SIMU} (program saved as .json, screenshot of the blocks);</li>
<li>a <strong>tool</strong> as an annotated sketch, with the method from {ch(9)}: adaptability (how it is fixed), working principle (how it works), harmony (it goes with the robot).</li></ul>
<p>A very useful option: a second strategy or a second tool, so that you can really compare.</p>"""),
  T("B.iii","My choice and my reasons",
    """<p>Compare your ideas <strong>row by row</strong> with your table of constraints, then choose. Give at least <strong>two reasons</strong> taken from the table, and measurements from the simulator if you have them.</p>""",
    exemple="<p>“We keep stopping with the ultrasonic sensor rather than counting the turns: in the simulator, it stops at the right table 10 times out of 10, against 7 out of 10 (MF). The 2-slot cup holder weighs less than the 4-slot one (CF3).”</p>"),
  T("B.iv","The dimensioned drawing and what is needed to make it",
    """<p>Draw the chosen tool: 2D orthographic views or a dimensioned perspective, in mm, in FreeCAD (drawing sheet) or by hand. Then list the <strong>requirements</strong> to make it: material, estimated printing time, screws or clips, tools, handmade accessory.</p>""",
    modele=tableau(["What is needed","Quantity or value","Where / who"], 3),
    piege="Leave a little clearance for 3D printing: a 3.2 mm slot for a 3 mm part."),
 ],
 exo_titre="Check your B with this short test, then your checklist.",
 exo=vf("Can the level be checked?", [
   ("The robot goes fast.", "faux", "Give a value: “less than 2 min for the route”."),
   ("At least 3 parcels delivered out of 4.", "vrai", "You count during the run."),
   ("The colour sensor stays visible: yes / no.", "vrai", "A yes/no is a level."),
   ("The tool is strong.", "faux", "Be precise: “does not come off after 3 runs”.")]),
 diapos=["Slide “My design specification” (need, interactors, table)","Slide “My ideas” (screenshot of the program, sketch)","Slide “My choice and my reasons”","Slide “The dimensioned drawing and the requirements”"],
 check=["My table has <strong>4 rows</strong> with levels that can be checked.","My program is <strong>saved</strong> (.json) and tested in the simulator.","My sketch shows how the tool is fixed <strong>without getting in the way of the sensors</strong>.","My choice gives at least <strong>2 reasons</strong> linked to the table.","My drawing has <strong>dimensions in mm</strong> and I listed the requirements."],
 rappels=(7, 8, 9, 4))

# ---------------------------------------------------------------- C
C = dict(fichier="project-c.html", lettre="C", titre="Creating the solution", icone="🛠️", etiquette="C. Creating the solution · 4 h 30",
 intro="The robots rotate between the teams: without a plan, you lose your turn. You organise, make, adjust, and note what changes.",
 taches=[
  T("C.i","The team plan",
    """<p>List the tasks in order, with <strong>who</strong> does them, <strong>how long</strong> and <strong>with what</strong>: program, printing, accessory, tests, design, schedule of turns on the robot. Another team must be able to follow it.</p>""",
    modele=tableau(["Task","Who","Planned time","Resource (robot, printer, tool)","Done?"], 4),
    exemple="<p>“Lesson 1: Edem starts the print (1 h 40); Afi and Kodjo adjust the line following during our turn on the robot (20 min); Mawuena makes the fabric tablecloth (accessory).”</p>"),
  T("C.ii","I make and fine-tune",
    f"""<p>Two jobs at the same time:</p>
<ul><li><strong>The tool</strong>: 3D printed (2 h maximum, otherwise a handmade version), fitted without damaging the robot, and one accessory made by hand.</li>
<li><strong>The program</strong>: uploaded to the real robot, then adjusted with the method from {ch(5)}: same start, battery charged, <strong>only one value changed at a time</strong>, 3 tests, a test log.</li></ul>""",
    modele=tableau(["Test","What I changed","Measured result","Keep it?"], 3)),
  T("C.iii","I follow the plan",
    """<p>At each lesson, tick what is done in the plan and adjust what comes next. At the end, the equipped robot must be <strong>ready for the tournament</strong>: battery charged, program uploaded, tool fixed.</p>"""),
  T("C.iv","My changes explained",
    """<p>Compare what you did with your B: each change to the <strong>design</strong> or to the <strong>plan</strong>, with its reason (a measurement, a failed test, a time problem).</p>""",
    exemple="<p>“On the real table, the robot turned too short: we adjusted the angle from 90° to 97° (3 tests out of 3). The cup holder touched the sensor: we moved it back by 8 mm. The print took 2 h 10: we reduced the infill.”</p>"),
 ],
 exo_titre="Check your C with this short test, then your checklist.",
 exo=vf("Good method or not?", [
   ("I change the speed and the angle at the same time to save time.", "faux", "Only one value at a time, otherwise you do not know which one made the difference."),
   ("I repeat each test 3 times.", "vrai", "A single test can be misleading."),
   ("Each task in the plan has someone responsible for it.", "vrai", "Otherwise nobody does it."),
   ("I only note the successful tests.", "faux", "Failed tests explain your changes.")]),
 diapos=["Slide “Our making plan” (tasks and names)","Slide “Our tool” (photos: printed and handmade)","Slide “My test log”","Slide “My changes explained”"],
 check=["Each task in the plan has someone <strong>responsible</strong> and a planned time.","The print takes <strong>2 h maximum</strong>.","I changed <strong>only one value</strong> at a time during the tests.","I explained at least <strong>2 changes</strong>.","The equipped robot is <strong>ready</strong> (battery charged, program uploaded)."],
 rappels=(5, 6, 9))

# ---------------------------------------------------------------- D
D = dict(fichier="project-d.html", lettre="D", titre="Evaluating", icone="🧪", etiquette="D. Evaluating · class tournament 2 h + evaluation 1 h",
 intro="The <strong>class tournament</strong> gives you your data: each team runs several times, in the same conditions. Then you judge your robot with these measurements.",
 taches=[
  T("D.i","My tests during the class tournament",
    """<p>Before the tournament, prepare a measurement sheet: for <strong>each row of your table of constraints</strong>, what you measure, how, how many times. During the tournament: at least <strong>2 runs</strong>, and the opinion of the class and the jury, without names.</p>
<p>If there is a breakdown or you are absent, do your tests in the simulator or in another lesson, and say so.</p>""",
    modele=tableau(["Row of the table","What I measure","How","Run 1","Run 2"], 4)),
  T("D.ii","Is my solution successful?",
    """<p>For each row of the table: the measured result and <strong>met, partly met or not met</strong>. Then explain why: the cause of a success, the cause of a failure.</p>""",
    exemple="<p>“MF: 8 cups delivered out of 10, below our level of 9 (partly met): the cups slid on the bends. CF1: 0 times off the line (met). CF3: 4 % of the battery for 10 tables (met).”</p>"),
  T("D.iii","My improvements",
    """<p>At least <strong>two precise improvements</strong>, each justified by a measurement, for the next tournament. They are about the equipped robot, not about what you should have done.</p>""",
    modele="<p>For the next tournament, I will … because during the class tournament, … (measurement).</p>"),
  T("D.iv","The impact and the production methods",
    """<p>Two parts:</p>
<ol><li><strong>The impact on the audience</strong>: what did the class and the jury say? Does our equipped robot meet what the agency expects?</li>
<li><strong>The production methods</strong>: compare the simulator and the real robot, then making by hand and 3D printing, with measurements (time, number of tests, result). Did the innovation change the way you produce? This is your answer to the statement of inquiry.</li></ol>""",
    exemple="<p>“The simulator let us do 15 tests in 20 minutes, against 4 on the real robot. But only the real robot showed that the cups were sliding. The handmade tablecloth took 10 minutes, the printed cup holder 1 h 40, but it is more precise.”</p>"),
 ],
 exo_titre="Check your D with this short test, then your checklist. Then reread and hand in your portfolio.",
 exo=vf("Good evaluation or not?", [
   ("Our robot is a success because the jury clapped.", "faux", "You need a measurement linked to a row of the table."),
   ("Run 2: 4 parcels out of 4 in 1 min 55, level met.", "vrai", "A measurement, a level, a verdict."),
   ("Improvement: we should have been better organised.", "faux", "An improvement is about the equipped robot."),
   ("I compare the simulator and the real robot with numbers.", "vrai", "That is how you explore the statement of inquiry.")]),
 diapos=["Slide “My tests and measurements at the tournament”","Slide “My table of constraints checked”","Slide “My improvements”","Slide “The impact and two production methods compared”"],
 check=["I did at least <strong>2 runs</strong> and one measurement for each row.","Each row of the table has a <strong>verdict</strong> and a <strong>cause</strong>.","My improvements are about the <strong>solution</strong>, with a measurement.","My comparison of methods gives <strong>2 examples with numbers</strong>.","My portfolio is <strong>reread</strong> and <strong>handed in</strong>."],
 rappels=(8, 5))

U.ecrire("project.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
