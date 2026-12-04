"""Chapter 8 · The design specification and design ideas (criterion B).  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch8.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

CDC = tableau(["Category", "Example of a requirement that can be checked", "Where it comes from"], [
    ["👥 Audience", "No question is longer than 20 words.", "user story “student who doesn't like reading”"],
    ["📖 Content", "At least 12 questions on 3 themes, each with a checked source.", "chapters 1 and 4"],
    ["🗄️ Data", "All the questions come from my database (none written in the program).", "chapters 3 and 4"],
    ["🎮 Rules", "A game lasts less than 5 minutes.", "paper prototype, chapter 6"],
    ["📱 Interface", "Buttons are at least 48 px and at the bottom of the screen.", "chapter 7"],
    ["💡 Message", "Each answer shows what the character represents.", "design brief"],
    ["🔒 Safety", "The leaderboard only shows usernames.", "online database, chapter 10"],
])

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "A list you can check", f"""
    <p class="lead">Your final task includes a <strong>design specification</strong>. It is the list of what your game must do and respect, written <strong>before</strong> you make it. At the end, you will go back over each line to say “yes, it is met” or “no” (criterion D).</p>""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "From the design specification to the choice", mode_emploi([
    ("The main function", "One sentence: “My game must help [audience] understand [message] by [playing how].”"),
    ("The requirements", "One per category, always checkable with yes or no."),
    ("The ideas", "At least three really different ideas, that someone else can understand."),
    ("The justified choice", "I compare the ideas with the design specification and explain my choice."),
  ]))}
{section("cdc", "Design specification", "", "", "1 · The design specification (B i)", CDC + '<p class="prose">A requirement you <strong>can check</strong>: “less than 5 minutes” ✅. A requirement you <strong>cannot check</strong>: “fun” ❌ (but “4 testers out of 5 want to play again” ✅).</p>', niveau=2)}
{section("idees", "Ideas", "", "", "2 · Three really different ideas (B ii)", tableau(["Idea", "Medium", "Mechanics", "Interface"], [
    ["A · The changing wall", "phone", "answer + lives", "the rules on the wall fade with each mistake"],
    ["B · The race to the windmill", "board + Access cards", "die + move + answer", "printed board, 3D animal game pieces"],
    ["C · The farm's big screen", "computer + phones", "answer fast + compete", "the question on the board, the answers on the phones"],
  ]) + '<p class="prose">Each idea is presented with an <strong>annotated sketch</strong> and one sentence. Someone else must be able to understand it without you.</p>', niveau=2)}
{section("choix", "Justified choice", "", "", "3 · Choose and justify (B iii)", tableau(["Requirement", "Idea A", "Idea B", "Idea C"], [
    ["Game &lt; 5 min", "✅", "❌ (15 min)", "✅"],
    ["Questions from the database", "✅", "✅ (cards)", "✅"],
    ["Explained answer", "✅", "⚠️ on the back", "✅"],
    ["Feasible in 6 h", "✅", "✅", "⚠️ two devices"],
  ]) + '<div class="consigne large"><p><strong>Example:</strong> “I choose idea A: it meets all my requirements. Testers liked idea C more, but connecting two devices may take too long: I am keeping it as an improvement.”</p></div>', niveau=2)}
{cahier("The design specification", [
    "Main function: <strong>“My game must help … understand … by …”</strong>.",
    "One requirement per category: <strong>audience, content, data, rules, interface, message, safety</strong>.",
    "A requirement is checked with <strong>yes or no</strong>.",
    "Three <strong>different</strong> ideas, a comparison table, a choice <strong>justified</strong> by the design specification.",
  ])}
{exercices(
    vraifaux("Can this requirement be checked?", [
        ("The game is beautiful.", False, "Impossible to check with yes or no."),
        ("Each game has 10 questions.", True, "We count: yes or no."),
        ("The leaderboard only shows usernames.", True, "We look at the screen: yes or no."),
        ("Players learn a lot.", False, "Make it precise: “4 players out of 5 find who represents Stalin after one game”."),
    ]),
    associer("Which category?", ["Audience", "Data", "Interface", "Safety"], [
        ("Questions are shorter than 20 words", "Audience"), ("Questions come from the Question table", "Data"),
        ("Buttons are in the thumb zone", "Interface"), ("No real name is stored", "Safety")]),
    qcm("What is the best justification for a choice?", ["I like it best.", "It meets 4 out of 4 requirements in my design specification, against 2 for the others.", "It is the easiest."], 1, "We justify using the design specification."),
  )}
{ex_cahier("My design specification and my ideas", [
    "Write your <strong>main function</strong>.",
    "Write <strong>7 requirements that can be checked</strong>, one per category, linking each one to your research (user stories, prototype tests).",
    "Draw <strong>3 different ideas</strong>, with annotated sketches.",
    "Make the comparison table and write your <strong>justified choice</strong>, with its limits.",
  ])}
{plus_loin(
    ("School constraints", "<p>Add the making constraints: time available, school tools (Access, Thunkable, Python, 3D printer), copyright-free images. A brilliant idea that cannot be made in the time available is not a good choice.</p>"),
  )}
{bilan([
    "write a main function and requirements that can be checked;",
    "present three different ideas that others can understand;",
    "choose an idea and justify it using the design specification."
  ], "the design specification is written before, and it acts as the judge at the end.")}
'''
chapitre(8, "08-design-specification.html", "The design specification", "The design specification and <span>ideas</span>", "about 2 h", contenu)
