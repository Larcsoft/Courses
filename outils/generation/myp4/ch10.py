"""Chapter 10 · An online database for several devices (Supabase, Thunkable, Python).  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch10.py
Tables en anglais : voir supabase-class-en.sql (fichiers du projet, myp4-legacy/)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

SCHEMA = '''<figure class="reseau"><svg viewBox="0 0 900 260" role="img" aria-label="Access is used for design. The database is copied to Supabase, online. The phone (Thunkable) and the computer (Python) read from and write to Supabase." font-family="Roboto, sans-serif">
<rect x="20" y="90" width="170" height="80" rx="12" fill="#fff" stroke="#A4373A" stroke-width="2.5"/><text x="105" y="125" text-anchor="middle" font-weight="700">Access</text><text x="105" y="148" text-anchor="middle" font-size="13">I design and test</text>
<path d="M190 130 H320" stroke="#555" stroke-width="2.5" marker-end="url(#f)"/><text x="255" y="120" text-anchor="middle" font-size="13">CSV export</text>
<rect x="320" y="70" width="230" height="120" rx="60" fill="#E5F4EA" stroke="#1E7F46" stroke-width="2.5"/><text x="435" y="120" text-anchor="middle" font-weight="700">Supabase</text><text x="435" y="143" text-anchor="middle" font-size="13">the online database</text><text x="435" y="162" text-anchor="middle" font-size="13">(SQL language)</text>
<path d="M550 105 L690 55" stroke="#555" stroke-width="2.5" marker-end="url(#f)" marker-start="url(#f)"/><path d="M550 155 L690 205" stroke="#555" stroke-width="2.5" marker-end="url(#f)" marker-start="url(#f)"/>
<rect x="690" y="20" width="190" height="70" rx="12" fill="#fff" stroke="#204394" stroke-width="2.5"/><text x="785" y="50" text-anchor="middle" font-weight="700">📱 Phone</text><text x="785" y="72" text-anchor="middle" font-size="13">Thunkable</text>
<rect x="690" y="170" width="190" height="70" rx="12" fill="#fff" stroke="#204394" stroke-width="2.5"/><text x="785" y="200" text-anchor="middle" font-weight="700">🖥️ Computer</text><text x="785" y="222" text-anchor="middle" font-size="13">Python (or Pyto)</text>
<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#555"/></marker></defs>
</svg><figcaption>Access is for designing; Supabase serves the online database to every device.</figcaption></figure>'''

PY = '''import requests

URL = "https://YOUR-PROJECT.supabase.co/rest/v1/"     # given by the teacher
KEY = "CLASS-PUBLIC-KEY"                              # given by the teacher
HEADERS = {"apikey": KEY, "Authorization": "Bearer " + KEY}

# Read my team's questions
response = requests.get(URL + "questions?select=*&team=eq.G3", headers=HEADERS)
questions = response.json()       # a list of dictionaries
print(len(questions), "questions received")
print(questions[0]["question"])

# Save a score (username only)
requests.post(URL + "scores", headers=HEADERS, json={"username": "Boxer42", "score": 7, "team": "G3"})'''

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "Your Access database never leaves the computer", f"""
    <p class="lead">Your Access database lives in a file, on one computer. A phone cannot open it. For a phone game to use your questions, or for <strong>several devices to play together</strong>, you need an <strong>online</strong> database.</p>
    {SCHEMA}""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "How does an online database work?", mode_emploi([
    ("A server keeps the database", "Supabase hosts an online database, with the same tables as your Merise plan."),
    ("You talk to it through an address", "Each table has a web address: …/rest/v1/questions. This is an API."),
    ("Read = GET, write = POST", "GET asks for rows; POST adds one (a score, an answer)."),
    ("A key opens the door", "The class public key only allows what the teacher has permitted."),
  ]))}
{section("copier", "1 · Copy the database", "", "", "1 · From Access to Supabase", mode_emploi([
    ("Rename the fields", "In Access, with no spaces: question, right_answer, wrong1, wrong2, theme, team."),
    ("Export", "Right-click the table &gt; Export &gt; Text File, comma separator, with field names, in UTF-8."),
    ("Import", "In Supabase, your teacher (or you, if you have been given access) imports the CSV file into the <code>questions</code> table."),
    ("Check", "Are special characters correct? Is the number of rows the same?"),
  ]), niveau=2)}
{section("thunkable", "2 · In Thunkable", "", "", "2 · Reading the questions in Thunkable", tableau(["Step", "In Thunkable"], [
    ["Add the component", "<strong>Web API</strong> component (invisible), named <code>QuizBase</code>."],
    ["Set the address", "URL: <code>https://YOUR-PROJECT.supabase.co/rest/v1/questions?select=*&amp;team=eq.G3</code>"],
    ["Set the headers", "Headers: an object with <code>apikey</code> and <code>Authorization</code> = <code>Bearer</code> + the key."],
    ["Call", "“call QuizBase's Get” when the screen opens; the response is a list."],
    ["Read a question", "“get property question of object” on item no. (question number) of the list."],
    ["Send a score", "“call QuizBase's Post” with the address …/scores and an object username, score, team."],
  ]) + '<p class="prose">🛟 <strong>No network?</strong> Keep a copy of 5 questions in a Thunkable <em>Local Table</em> and use it if the call fails.</p><p class="prose">📵 <strong>No phone?</strong> Thunkable\'s web preview works on the computer.</p>', niveau=2)}
{section("python", "3 · In Python", "", "", "3 · Reading and writing in Python (computer or Pyto)", pre(PY) + '<p class="prose">Replace the hand-written list from chapter 9 with <code>questions</code>: your Python game now uses the same database as the phone.</p>', niveau=2)}
{section("multi", "4 · Several devices", "", "", "4 · Challenge: a game on several devices", f"""
    <p>How the <strong>buzzer quiz</strong> works: the computer (the <strong>main screen</strong>) shows the question in large print; each player answers on their phone (the <strong>controller</strong>). The two never talk directly: they go through the database.</p>
    {tableau(["Who", "Does what", "Table used"], [
        ["🖥️ Main screen (Python)", "writes the number of the current question, then reads the answers every second and shows the leaderboard", "<code>game</code>, <code>buzz</code>"],
        ["📱 Controller (Thunkable)", "reads the current question every second (Timer component) and sends the player's answer", "<code>game</code>, <code>buzz</code>"],
    ])}
    <p class="prose">📥 The starter program for the main screen: <a href="files/main_screen.py" download>main_screen.py</a>. Your teacher gives you the class address and key.</p>""", niveau=2)}
{section("securite", "5 · Safety", "", "", "5 · Safety and personal data", mode_emploi([
    ("Usernames, never real names", "No name, photo, age or class in the database."),
    ("The public key is not a password", "It can be seen in the app: so the database only allows reading questions and adding a score or an answer."),
    ("Nothing secret", "Only put in the database what everyone can see."),
  ]), niveau=2)}
{cahier("The online database", [
    "An <strong>online</strong> database is hosted on a server; several devices use it at the same time.",
    "We talk to it through an <strong>API</strong>: one address per table, <strong>GET</strong> to read, <strong>POST</strong> to add.",
    "Access is for <strong>designing</strong>; Supabase serves the database to the phone and the computer.",
    "<strong>Usernames only</strong>, no personal data; the public key only opens what is allowed.",
  ])}
{exercices(
    associer("GET or POST?", ["GET", "POST"], [
        ("Get team G3's questions", "GET"), ("Save the score of a game", "POST"),
        ("Show the leaderboard", "GET"), ("Send a player's answer", "POST")]),
    qcm("Why can't the phone read the Access database directly?", ["Access is too slow", "The Access file is on a computer, not online", "Thunkable doesn't like databases"], 1, "You need a database hosted online, reachable through an address."),
    vraifaux("True or false?", [
        ("I can store the players' real first names in the leaderboard.", False, "Usernames only: the database is online."),
        ("The main screen and the controllers go through the same database.", True, "The database connects them."),
        ("If the network goes down, a local copy of a few questions lets you play anyway.", True, "That is the backup plan."),
    ]),
  )}
{ex_cahier("My online database", [
    "Prepare the export of your Question table (field names with no spaces) and check the import with your teacher.",
    "Display <strong>one question</strong> from the online database in your game (Thunkable or Python). Screenshot in your portfolio.",
    "Save <strong>a score</strong> with a username and check that it appears in the database.",
    "Write down in your journal what did not work the first time and how you fixed it (criterion C iii).",
  ])}
{plus_loin(
    ("The SQL behind the address", "<p><code>questions?select=*&amp;team=eq.G3</code> means, in SQL: <code>SELECT * FROM questions WHERE team = 'G3';</code>. It is the same language as in chapter 4.</p>"),
    ("Real time", "<p>Reading the database every second works for a class. Big online games use a “real-time channel” that warns devices as soon as a row changes.</p>"),
  )}
{bilan([
    "explain why a game on several devices needs an online database;",
    "read questions (GET) and save a score (POST);",
    "protect players with usernames and a limited key."
  ], "the online database is the meeting point for all the devices.")}
'''
chapitre(10, "10-online-database.html", "An online database", "An online database for <span>several devices</span>", "about 2 h", contenu,
         style=".reseau{margin:0;max-width:920px}.reseau svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.reseau figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}")
