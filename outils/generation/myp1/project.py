"""Builds the MYP 1 Project pages (Expression of emotions, infographic), English version of outils/generation/projet.py:
project.html (home) + project-a/b/c/d.html. Run from en/myp1/graphic-design: python3 ../../../outils/generation/myp1/project.py
Same structure as the teacher's U1&2 projects (one page per criterion, split by strand, checkpoint at the end of each criterion).
Short texts (11-12 year olds). The common thread (Ama, sleep infographic) is deliberately in ANOTHER context than the students' challenges."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from projet_criteres import Unite, tableau, vf

src = open("conceptual-activity.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

CH = {1:("01-elements.html","The elements"),2:("02-typography.html","Typography"),3:("03-colour.html","Colour"),
      4:("04-composition.html","Composition"),5:("05-images.html","Digital images"),6:("06-paint-net.html","Paint.net"),
      7:("07-layout.html","Canva and Word"),8:("08-infographic.html","The infographic"),9:("09-research.html","Research"),
      10:("10-design-specification.html","The design specification")}

PAGES = [("project.html","","The project","the mission, the steps"),
         ("project-a.html","A","Research","2 h"),
         ("project-b.html","B","Design","2 h"),
         ("project-c.html","C","Create","4 h"),
         ("project-d.html","D","Evaluate and hand in","1 h 30 + 30 min")]

DECO = '<svg class="calage" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="#F7F3EA" stroke-width="1.5"/><path d="M20 2v36M2 20h36" stroke="#F7F3EA" stroke-width="1.5"/></svg>'

U = Unite(niveau=1, titre_unite="Expression of emotions", deco=DECO,
          css=["base.css","themes/atelier-graphique.css","exercices.css","menus.css"],
          integre=integre, chapitres=CH, pages=PAGES, fil_nom="Ama's example", lang="en")

def ch(n): return f'<a class="hors-sites" href="{CH[n][0]}">chapter {n}</a><span class="dans-sites">chapter {n} · {CH[n][1]}</span>'

OFF = {"A.i":"Explain and justify the need for a solution to a problem.",
 "A.ii":"State and prioritize the main points of research needed to develop a solution to the problem.",
 "A.iii":"Describe the main features of one existing product that inspires a solution to the problem.",
 "A.iv":"Present the main findings of relevant research.",
 "B.i":"Develop a list of success criteria for the solution.",
 "B.ii":"Present feasible design ideas, which can be correctly interpreted by others.",
 "B.iii":"Present the chosen design.",
 "B.iv":"Create a planning drawing/diagram which outlines the main details for making the chosen solution.",
 "C.ii":"Demonstrate excellent technical skills when making the solution.",
 "C.iii":"Follow the plan to make the solution, which functions as intended.",
 "D.i":"Design testing methods to measure the success of the solution.",
 "D.ii":"Explain the success of the solution."}
MOTS = {"A.i":"describe my precise problem and my client, explain and justify their need, and choose the emotion.",
 "A.ii":"make my research plan, with 2 reliable sources, and say which question matters most.",
 "A.iii":"analyse an existing infographic with the grid from the course.",
 "A.iv":"write my design brief: what, for whom, why, with which tool.",
 "B.i":"write my design specification: my main function and constraints I can check.",
 "B.ii":"draw 3 really different, annotated sketches.",
 "B.iii":"choose one sketch and say why.",
 "B.iv":"make my annotated mock-up: colours, fonts, sizes.",
 "C.ii":"prepare my images in Paint.net and assemble my infographic in Canva or Word, with care.",
 "C.iii":"follow my work plan and write down each change with its reason.",
 "D.i":"test my infographic on real readers from my audience.",
 "D.ii":"say, with the readers' answers and my specification, whether I succeeded, and how to improve."}

def T(code, titre, html, modele=None, piege=None, exemple=None):
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple)

accueil = dict(
 fichier="project.html",
 h1="The project: <span>my infographic</span>",
 lead="<strong>Your mission:</strong> create an <strong>awareness infographic</strong> about a global challenge, for an audience of all ages, and trigger an emotion: worry, hope or the wish to act.",
 lettre="""<p class="de">From: the awareness week team · To: the designers of the class</p>
<p>Hello,</p>
<p>For our awareness week, we want to display <strong>infographics</strong> around the school. Each one is about a <strong>global challenge</strong> and must make people <strong>feel</strong> something: worry, hope or the wish to act.</p>
<p>Choose your challenge:</p>
<ul><li>💧 Water</li><li>♻️ Plastic waste</li><li>🍎 Food waste</li><li>🦋 Biodiversity</li><li>⚡ Energy</li><li>🤝 Bullying</li></ul>
<p>Portrait format, made in Canva (or Word), with copyright-free images and a source. Thank you!</p>""",
 cours=f"""<p>The lessons are your tools. Use them when a strand asks you to.</p>
<ul><li><strong>Graphic design basics</strong>: {ch(1)}, {ch(2)}, {ch(3)}, {ch(4)}.</li>
<li><strong>Images and tools</strong>: {ch(5)}, {ch(6)}, {ch(7)}.</li>
<li><strong>The project</strong>: {ch(8)}, {ch(9)}, {ch(10)}.</li></ul>""",
 etapes=[("project-a.html","A","Research · 2 h","My problem, my research plan, one infographic analysed, my design brief."),
         ("project-b.html","B","Design · 2 h","My design specification, 3 sketches, my choice, my mock-up."),
         ("project-c.html","C","Create · 4 h","My images, my infographic in Canva or Word, my changes."),
         ("project-d.html","D","Evaluate and hand in · 2 h","My tests, my success, my improvements, handing in.")],
 taches=[dict(code=k, officiel=OFF[k], mots=MOTS[k]) for k in OFF],
 evaluation="""<p>Each page ends with a <strong>checkpoint</strong>: check your checklist before you move on.</p>
<div class="sommative"><h3>🎯 The final assessment (1 h 30)</h3><p>At the end of the project, you present your infographic and your portfolio. Your teacher will give you the date.</p></div>""",
 portfolio="""<p>Your <strong>portfolio</strong> is a presentation document (Google Slides recommended, PowerPoint accepted) with <strong>one slide per aspect</strong>. You fill in a few slides at each checkpoint. Your teacher gives you the template.</p>
<p>This website <strong>saves nothing</strong>: the tick boxes are only there to guide you.</p>""",
 fil_rouge=("Ama and the sleep infographic", """<p>Each strand shows an example <strong>on another topic</strong> than the challenges in the list. Ama creates an infographic called <strong>“Sleep better, learn better”</strong> for Grade 6 students who go to bed late with their phones. She wants to give them <strong>the wish to act</strong>.</p>
<p>Her topic is not yours: look at <strong>how</strong> she works, then do the same with your challenge.</p>"""),
)

A = dict(fichier="project-a.html", lettre="A", titre="Research", icone="🔎", etiquette="Step 1 · 2 h · criterion A",
 intro="You choose your challenge, look for facts and study a real infographic. At the end, you know what you are going to create.",
 taches=[
  T("A.i","My problem, my audience, my emotion",
    """<p>Write a text in <strong>four parts</strong>.</p>
<ol><li><strong>The problem.</strong> Within your global challenge, choose <strong>one precise problem</strong>: what happens, where? Back it up with <strong>a fact, a figure or an observation</strong>.</li>
<li><strong>My client.</strong> Describe <strong>one precise audience</strong>: who (age, class), their habits, and <strong>how the problem affects them</strong>.</li>
<li><strong>The need, explained and justified.</strong> <em>Explain</em>: “My audience needs…”. <em>Justify</em>: “This matters because, if nothing changes…”.</li>
<li><strong>The emotion.</strong> Which emotion do you want to trigger (worry, hope, the wish to act), and why it can make your audience act. Link it to the statement of inquiry: <em>for effective communication, form matters as much as the message</em>.</li></ol>""",
    modele="<p><strong>The problem:</strong> … (fact, figure or observation). <strong>My client:</strong> … The problem affects them because … <strong>The need:</strong> My audience needs … This matters because, if nothing changes, … <strong>The emotion:</strong> … because …</p>",
    piege="The problem alone is not enough. Without a <strong>described client</strong> and a <strong>need that is explained and justified</strong>, A.i is not complete.",
    exemple="""<p><strong>The problem:</strong> many Grade 6 students go to bed after 11 pm with their phone. In my class, 18 students out of 25 say they look at a screen in bed.</p>
<p><strong>My client:</strong> the Grade 6 students at school (11 years old). In the morning, they fall asleep in class and forget their lessons.</p>
<p><strong>The need:</strong> they need to understand why sleep matters and to know 3 simple actions. This matters because, if nothing changes, their marks and their health will drop.</p>
<p><strong>The emotion:</strong> the wish to act, because an action that is easy to try tonight makes you want to try it.</p>"""),
  T("A.ii","My research plan",
    f"""<p>Write <strong>one question per part</strong> of your infographic: causes, consequences, a key figure, actions. Find <strong>2 reliable sources</strong> (name, title, year). Then say which question matters most. The generator in {ch(9)} helps you.</p>""",
    modele=tableau(["My question","Where to look","What I found","Source (name, year)"], 4),
    piege="A figure without a source does not count: always write down where it comes from."),
  T("A.iii","I analyse an existing infographic",
    f"""<p>Take a real infographic and fill in the grid from {ch(8)}: title, key figure, pictograms, colours, source. What do you want to reuse?</p>"""),
  T("A.iv","My design brief",
    """<p>In 2 or 3 sentences: what you will create, <strong>for whom</strong>, <strong>why</strong>, with which tool.</p>""",
    exemple="<p>“I will create a portrait infographic for Grade 6 students about sleep. It will show three simple actions to sleep more. I will make it with Canva.”</p>"),
 ],
 exo_titre="A quick test, then your checklist.",
 exo=vf("Good idea or not?", [
   ("My audience: “everybody”.", "faux", "Choose one audience."),
   ("I wrote down the name and year of my 2 sources.", "vrai", "A reliable source is cited."),
   ("My problem: “pollution”.", "faux", "Too broad: what, who, where?"),
   ("My design brief says which tool I will use.", "vrai", "What, for whom, why, with which tool.")]),
 diapos=["Slide “My problem and my audience”","Slide “My research” (facts, figures, sources)","Slide “My analysis of an example”","Slide “My design brief”"],
 check=["I have a <strong>precise problem</strong>, with a fact or a figure.","My <strong>client</strong> is described: who, how the problem affects them.","The <strong>need</strong> is <strong>explained</strong> and <strong>justified</strong> (“if nothing changes…”).","My questions look for <strong>causes</strong>, <strong>consequences</strong>, a <strong>key figure</strong> and <strong>actions</strong>.","I wrote down <strong>2 reliable sources</strong> with their year.","I filled in the grid for <strong>an existing infographic</strong>.","My design brief says <strong>what, for whom, why, with which tool</strong>."],
 rappels=(8, 9))

B = dict(fichier="project-b.html", lettre="B", titre="Design", icone="✏️", etiquette="Step 2 · 2 h · criterion B",
 intro="You write your rules, draw 3 ideas by hand, choose one, then make a neat mock-up.",
 taches=[
  T("B.i","My design specification",
    f"""<p>Your <strong>main function</strong> in one sentence, then your <strong>constraints</strong>: audience, compulsory content, graphic form, format and technique, time, emotion ({ch(10)}).</p>""",
    modele="<p>My infographic must help … understand … so that …</p>" + tableau(["Category","My constraint"], 3),
    piege="“It must be pretty” cannot be checked. “3 colours maximum” can be checked: I count."),
  T("B.ii","Three different sketches",
    """<p>Draw <strong>three sketches</strong> by hand, really different: another place for the title, another order for the blocks, other pictograms. Annotate each one: colours, fonts, blocks.</p>"""),
  T("B.iii","My choice",
    """<p>Keep one sketch and give <strong>at least 2 reasons</strong> taken from your design specification.</p>""",
    exemple="<p>“I choose sketch no. 2: the key figure is at the top, very big (hierarchy), and the three actions are left-aligned, easy to read for Grade 6 students.”</p>"),
  T("B.iv","My annotated mock-up",
    f"""<p>Redraw the chosen sketch <strong>neatly</strong>: colours (codes), fonts, sizes, place of each block. With your mock-up, you already know what to do at the computer. The checklist in {ch(10)} helps you.</p>"""),
 ],
 exo_titre="A quick test, then your checklist.",
 exo=vf("Can this constraint be checked?", [
   ("3 colours maximum.", "vrai", "I count the colours."),
   ("Nice colours.", "faux", "You cannot answer yes or no."),
   ("A source at the bottom of the infographic.", "vrai", "I look whether it is there."),
   ("People must like it.", "faux", "Who? How can you check?")]),
 diapos=["Slide “My design specification”","Slide “My three sketches” (photos)","Slide “My choice and my reasons”","Slide “My annotated mock-up”"],
 check=["My specification lists <strong>3 colours</strong> and <strong>2 fonts</strong>.","Each constraint can be checked with <strong>yes or no</strong>.","My three sketches are <strong>really different</strong> and annotated.","My choice gives <strong>2 reasons</strong> linked to the specification.","My mock-up shows colours, fonts and sizes."],
 rappels=(10, 3, 4))

C = dict(fichier="project-c.html", lettre="C", titre="Create", icone="🛠️", etiquette="Step 3 · 4 h · criterion C",
 intro="You move to the computer with your mock-up next to you. You prepare the images, assemble, export.",
 taches=[
  T("C.ii","I make my infographic",
    f"""<ol><li><strong>My images</strong> in Paint.net: cropped, cut out, in the right format ({ch(5)}, {ch(6)}).</li>
<li><strong>My infographic</strong> in Canva (or Word): blocks aligned on a grid, title, key figure, pictograms in the same style, source ({ch(7)}).</li>
<li><strong>The export</strong> as PDF and PNG.</li></ol>""",
    piege="An image with a transparent background is saved as PNG, not JPG."),
  T("C.iii","I follow my plan",
    """<p>Before you start, write your <strong>work plan</strong>: the steps in order. When you move away from your mock-up, write down <strong>what</strong> and <strong>why</strong> in your log.</p>""",
    modele=tableau(["What I changed","Why"], 2),
    exemple="<p>“I changed the title font: it was too thin on the dark blue background (contrast).”</p>"),
 ],
 exo_titre="A quick test, then your checklist.",
 exo=vf("Good practice or not?", [
   ("I use an image found online without knowing whether it is free.", "faux", "Copyright-free images, or your own."),
   ("I align my blocks on a grid.", "vrai", "That is the composition rule."),
   ("I mix pictograms in different styles.", "faux", "The same style everywhere (repetition)."),
   ("I write down why I changed a colour.", "vrai", "A change is justified.")]),
 diapos=["Slide “My work plan”","Slide “My creation” (screenshots at 2 or 3 moments)","Slide “My justified changes”"],
 check=["My work plan is written <strong>before</strong> I start.","My images are <strong>sharp</strong> and in the right format.","My blocks are <strong>aligned</strong> on a grid.","There is a <strong>title</strong>, a <strong>key figure</strong>, <strong>pictograms</strong> in the same style and a <strong>source</strong>.","I exported as <strong>PDF</strong> and <strong>PNG</strong>, and wrote down at least one change."],
 rappels=(5, 6, 7))

D = dict(fichier="project-d.html", lettre="D", titre="Evaluate and hand in", icone="🧪", etiquette="Step 4 · 1 h 30 · criterion D",
 intro="You show your infographic to real readers. Their answers tell you whether it works.",
 taches=[
  T("D.i","My tests",
    """<p>Show your infographic for <strong>5 seconds</strong> to 2 or 3 readers from your audience. Then ask 3 questions: What is it about? What do you remember? What did you feel?</p>""",
    modele=tableau(["Question","Reader 1","Reader 2","Reader 3"], 3)),
  T("D.ii","Did I succeed?",
    """<p>Go through your design specification <strong>line by line</strong>: yes or no. Then suggest <strong>2 improvements</strong> you would make with more time.</p>""",
    exemple="<p>“Two readers out of three remembered the key figure, but nobody saw the source. I would write it a bit bigger.”</p>"),
 ],
 extra="""
  <section id="hand-in" data-menu="Hand in the portfolio" class="bloc tache" aria-labelledby="t-hand-in">
    <p class="etiquette"><i>📦</i> 30 min · handing in</p>
    <h2 id="t-hand-in">Hand in the portfolio</h2>
    <p>Read your portfolio <strong>out loud</strong>. Add a title slide, your final infographic (PDF and PNG) and your sources. Hand it in with a clear name: <code>Name_Firstname_Infographic</code>. Check that it opens.</p>
  </section>""",
 exo_titre="A quick test, then your checklist.",
 exo=vf("Good evaluation or not?", [
   ("I succeeded because my infographic is beautiful.", "faux", "You need evidence: the readers' answers."),
   ("2 readers out of 3 felt the chosen emotion.", "vrai", "A figure, linked to the specification."),
   ("I write down my readers' names.", "faux", "Answers without names."),
   ("My improvements come from my tests.", "vrai", "They are justified.")]),
 diapos=["Slide “My tests” (answers, no names)","Slide “My evaluation against the specification”","Slide “My improvements”","Title slide, “My final infographic” and “My sources”"],
 check=["I tested with at least <strong>2 real readers</strong> from my audience, without their names.","I checked my specification <strong>line by line</strong>.","I wrote <strong>2 precise improvements</strong>.","My file is called <strong>Name_Firstname_Infographic</strong> and it is <strong>handed in</strong>.","I can present my infographic in <strong>2 minutes</strong>."],
 rappels=(10,))

U.ecrire("project.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
