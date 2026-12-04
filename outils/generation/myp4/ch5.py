"""Chapter 5 · Research and user stories (criterion A).  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch5.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

STORIES = tableau(["As a…", "I want…", "so that…", "I will know it works if…"], [
    ["student who doesn't know the history of the Russian Revolution", "to see who represents whom after my answer", "I understand that the novel is about real events", "each answer shows an explanation of 2 lines at most"],
    ["student in a hurry", "to play a game in less than 5 minutes", "I can play during break", "a game has 10 questions at most"],
    ["student who doesn't like reading", "short questions with pictures", "I don't lose interest", "no question is longer than 20 words"],
    ["member of the reading club", "to compare my score with others", "I want to play again", "a top 5 of usernames is displayed"],
])

PLAN = tableau(["My question", "Why (part of the quiz)", "Where to look?", "What I found + source"],
               [["…", "…", "…", "…"]] * 3, classe="journal plan-vide")

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "Who are you making this quiz for?", f"""
    <p class="lead">Your final task: <strong>a design specification and a quiz linked to <em>Animal Farm</em></strong>. At the end of the conceptual activity (project 4.1), you listed three difficulties a student your age may have in understanding the message of the novel, and you chose one: this is your <strong>problem</strong>.</p>
    <p class="consigne large"><strong>What do I need to know about my audience and about quizzes so that my game really helps them understand?</strong></p>""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "From the difficulty to the design brief", mode_emploi([
    ("My precise problem", "Which difficulty? For whom? In which situation?"),
    ("My research plan", "Questions ranked by priority, primary sources (survey) and secondary sources (documents)."),
    ("My user stories", "The needs of my audience, written from their point of view."),
    ("My design brief", "What I am going to create, for whom, why, and what my research taught me."),
  ]))}
{section("probleme", "A precise problem", "", "", "1 · A precise problem (A i)", tableau(["Too vague", "Precise"], [
    ["The novel is difficult.", "Grade 8 students in the reading club don't know that Napoleon represents Stalin: they read it as a simple story about animals."],
    ["Students don't read.", "Students who have only read the summary don't notice Squealer's propaganda techniques."],
  ]) + '<p class="prose">Your problem says <strong>which difficulty</strong>, <strong>for whom</strong>, and why a <strong>quiz</strong> can help. Justify it with a fact (a survey answer, an observation).</p>', niveau=2)}
{section("recherche", "Primary and secondary", "", "", "2 · Primary and secondary research (A ii)", tableau(["Type", "What it is", "Examples for your quiz"], [
    ["🗣️ <strong>Primary</strong>", "information you collect yourself", "a short survey of 5 students; watching a classmate play a quiz; interviewing the English teacher"],
    ["📚 <strong>Secondary</strong>", "information others have already published", "book summary (source 1 of the conceptual activity); articles about the Russian Revolution; analysis of a well-known quiz"],
  ]) + f"""
    <p>Rank your questions by <strong>priority</strong> (1 = essential): without the answer, can you still start your quiz?</p>
    {PLAN}""", niveau=2)}
{section("analyse", "Analysing a quiz", "", "", "3 · Analysing an existing quiz", mode_emploi([
    ("The audience", "Who is it for? How do we know?"),
    ("The mechanics", "How you answer, how you score points, the time, the lives."),
    ("The interface", "What you see straight away, the size of the buttons, the colours."),
    ("What I keep, what I avoid", "Two ideas to reuse, one mistake not to make."),
  ]), niveau=2)}
{section("user-stories", "User stories", "", "", "4 · User stories: needs seen by the player", f"""
    <p>A <strong>user story</strong> describes a need in one sentence, from the point of view of the person who will play: <strong>“As a… I want… so that…”</strong>. We add an <strong>acceptance criterion</strong>: how will we know the need is met?</p>
    {STORIES}
    <p class="prose">💡 Each user story comes from your research (a survey answer, an observation). The acceptance criteria will become lines in your <strong>design specification</strong> (chapter 8) and in your <strong>tests</strong> (criterion D).</p>""", niveau=2)}
{section("enonce", "The design brief", "", "", "5 · The design brief (A iii)", """
    <div class="consigne large"><p><strong>Example:</strong> “I am going to create a phone quiz for Grade 8 students in the reading club, who don't see that the novel is about the Russian Revolution. My survey shows that 4 students out of 5 don't know who Stalin was. Each answer will show who represents whom, in less than 5 minutes of play. The questions will come from my database.”</p></div>""", niveau=2)}
{cahier("Research and user stories", [
    "A precise problem says <strong>which difficulty</strong>, <strong>for whom</strong>, and why a quiz can help.",
    "<strong>Primary</strong> research (I collect it myself) and <strong>secondary</strong> research (already published), ranked by priority.",
    "User story: <strong>As a… I want… so that…</strong> + an acceptance criterion that can be checked.",
    "The design brief sums up <strong>what, for whom, why</strong> and what my research showed.",
  ])}
{exercices(
    associer("Primary or secondary?", ["Primary", "Secondary"], [
        ("Interviewing 5 students in the reading club", "Primary"), ("Reading a book summary online", "Secondary"),
        ("Watching a classmate play my prototype", "Primary"), ("Reading an article about Stalin", "Secondary")]),
    qcm("Which user story is well written?", ["The quiz must be good", "As a student in a hurry, I want a game of 5 minutes at most so that I can play during break", "I want to make a quiz in Access"], 1, "Who, what, why: and it can be checked."),
    vraifaux("True or false?", [
        ("“The quiz must look nice” is a good acceptance criterion.", False, "It cannot be checked with a yes or a no."),
        ("A user story is written from the player's point of view.", True, "“As a…”: the player is speaking."),
        ("Acceptance criteria are also used to test the game.", True, "They become tests in criterion D."),
    ]),
    ordre("Put the process in order.", ["Define the problem precisely", "Make the research plan", "Write the user stories", "Write the design brief"]),
  )}
{ex_cahier("My research", [
    "Write your precise problem and justify it with a fact (A i).",
    "Fill in your research plan: at least <strong>6 questions</strong> ranked by priority, including 2 primary ones (A ii).",
    "Analyse an existing quiz using the 4 headings.",
    "Write <strong>4 user stories</strong> with their acceptance criterion, then your <strong>design brief</strong> (A iii).",
  ])}
{plus_loin(
    ("The persona", "<p>Invent a typical player based on your survey: a first name, an age, what they know about the novel, what bores them. All your user stories must help this player.</p>"),
  )}
{bilan([
    "write a precise problem and justify it;",
    "make a primary and secondary research plan ranked by priority;",
    "write user stories with acceptance criteria;",
    "write a design brief."
  ], "a good quiz starts from the needs of its audience, written from their point of view.")}
'''
chapitre(5, "05-research.html", "Research and user stories", "Research and <span>user stories</span>", "about 1 h 30", contenu,
         style="table.plan-vide td{height:2.4em;color:var(--muted)}")
