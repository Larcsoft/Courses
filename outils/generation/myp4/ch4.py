"""Chapter 4 · Building the database in Access (tables, relationships, queries, quiz, cards).  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch4.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

def etapes(liste):
    return '<ol class="etapes-access">' + "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in liste) + "</ol>"

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "From the plan to the real database", f"""
    <p class="lead">In chapter 3, you drew the plan of your database. Today, you <strong>build</strong> it in Microsoft Access, then you use it twice: for an <strong>on-screen quiz</strong> and to print <strong>question cards</strong> (useful for a board game).</p>
    <p class="prose">📥 Your teacher gives you a <strong>model database</strong> that already contains the Theme and Character tables. You add Question and IsAbout, the relationships, the query and the quiz.</p>""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "The 4 Access objects", mode_emploi([
    ("Tables", "They keep the data. One table = one entity from your plan."),
    ("Relationships", "They link the tables through the keys and prevent mistakes (referential integrity)."),
    ("Queries", "They ask the database a question: “all the questions in the propaganda theme”."),
    ("Forms and reports", "A form is used to play or enter data on screen; a report is used to print."),
  ]))}
{section("tables", "1 · Tables", "", "", "1 · Create the tables", etapes([
    ("Create &gt; Table Design", "Type the name of each field in your plan and choose its type, using the formats from Merise step 4: <strong>AutoNumber</strong> for primary keys, <strong>Short Text</strong> (Varchar), <strong>Long Text</strong> (Text), <strong>Number</strong> (Integer), <strong>Yes/No</strong> (Boolean)."),
    ("Primary key", "Select the IdQuestion field and click <strong>Primary Key</strong> (the little key)."),
    ("Foreign key", "Ref_IdTheme in Question is a <strong>Number (Long Integer)</strong>, like the AutoNumber IdTheme it points to."),
    ("Link table", "IsAbout has two fields, Ref_IdQuestion and Ref_IdCharacter; select both, then click Primary Key."),
    ("Save", "Name the tables as in your plan: Question, IsAbout."),
]), niveau=2)}
{section("relations", "2 · Relationships", "", "", "2 · Link the tables", etapes([
    ("Database Tools &gt; Relationships", "Add the 4 tables."),
    ("Drag one key onto the other", "Drag IdTheme from Theme onto Ref_IdTheme in Question."),
    ("Referential integrity", "Tick <strong>Enforce Referential Integrity</strong>: Access will refuse a question with a theme that does not exist."),
    ("Check", "The links show “1” and “∞”: this is how the cardinalities of your CDM are shown."),
]), niveau=2)}
{section("saisie", "3 · Enter and import", "", "", "3 · Fill the database", """
    <p>You can type directly in the datasheet (double-click the table), or <strong>import</strong> your Excel sheet from chapter 2: <em>External Data &gt; New Data Source &gt; From File &gt; Excel</em>, then “Append a copy of the records to the table”.</p>
    <p class="prose">✅ Check every question: is the right answer correct and sourced? Are the two wrong answers believable? A question written with the help of AI must be <strong>checked</strong> in the novel or in a reliable source (chapter 1).</p>""", niveau=2)}
{section("requete", "4 · A query", "", "", "4 · Asking the database a question: the query", f"""
    <p><em>Create &gt; Query Design</em>, add Question and Theme, double-click the fields to display, then type a <strong>criterion</strong> under ThemeName: <code>"propaganda"</code>. Click <strong>Run</strong>.</p>
    <p>In <em>SQL View</em>, Access shows the same query written in the language of databases:</p>
    {pre('''SELECT Question.Wording, Question.RightAnswer
FROM Theme INNER JOIN Question ON Theme.IdTheme = Question.Ref_IdTheme
WHERE Theme.ThemeName = "propaganda";''')}
    <p class="prose">💡 This language, <strong>SQL</strong>, is the same everywhere: Access, SQLite, or the online database in chapter 10.</p>""", niveau=2)}
{section("quiz", "5 · The Access quiz", "", "", "5 · A quiz in Access", etapes([
    ("Create &gt; Form", "Select your query, then create a form: it shows one question at a time."),
    ("An answer box", "In Design View, add a <strong>text box</strong> named <code>txtAnswer</code> and a “Check” <strong>button</strong>."),
    ("The button's macro", "Button properties &gt; On Click &gt; Macro Builder. Add an <strong>If</strong> block: <code>[txtAnswer]=[RightAnswer]</code> → <strong>MessageBox</strong> “Well done!”; Else → MessageBox “Missed”. Then <strong>GoToRecord</strong> Next."),
    ("Test", "Switch to Form View and play. Write down what does not work: capital letters, spaces, accents…"),
]), niveau=2)}
{section("cartes", "6 · Cards", "", "", "6 · Print question cards (board game)", """
    <p><em>Create &gt; Labels</em>: choose a format (for example 2 × 4 per page), put the wording at the top and the theme at the bottom. For the back, create a second report with the right answer. You get a set of cards <strong>printed from your database</strong>: if you correct a question, you print again.</p>""", niveau=2)}
{cahier("Access", [
    "<strong>Table</strong> = keeps the data; <strong>relationship</strong> = links through keys; <strong>query</strong> = asks a question; <strong>form</strong> = screen; <strong>report</strong> = printing.",
    "A foreign key (Ref_…) is a <strong>Number</strong> when the primary key it points to is an AutoNumber.",
    "<strong>Referential integrity</strong> stops you linking to something that does not exist.",
    "<strong>SQL</strong> (SELECT … FROM … WHERE …) is the common language of databases.",
  ])}
{exercices(
    associer("Which Access object should you use?", ["Table", "Query", "Form", "Report"], [
        ("Keep the list of characters", "Table"), ("Show the questions in the “history” theme", "Query"),
        ("Play the quiz on screen", "Form"), ("Print the cards", "Report")]),
    qcm("Access refuses to save a question with Ref_IdTheme = 9. Why?", ["The table is full", "Theme 9 does not exist and referential integrity is enforced", "Keys must be written in capital letters"], 1, "That is exactly the role of referential integrity."),
    vraifaux("True or false?", [
        ("In IsAbout, the primary key is made of two fields.", True, "The pair (Ref_IdQuestion, Ref_IdCharacter) is unique."),
        ("SQL only works in Access.", False, "It is the common language of databases (SQLite, PostgreSQL…)."),
        ("A question found with AI can go straight into the database.", False, "We always check in the novel or a reliable source."),
    ]),
    ordre("Put the construction steps in order.", ["Create the tables and primary keys", "Link the tables", "Enter or import the data", "Create the query, then the form"]),
  )}
{ex_cahier("My Access database", [
    "Build the tables from your plan (chapter 3) and take a <strong>screenshot of the relationships</strong>.",
    "Enter at least <strong>12 checked questions</strong> (3 themes, at least 4 characters).",
    "Create a query with a criterion and paste its <strong>SQL</strong> into your portfolio.",
    "Create the quiz or the cards, test it with a classmate and write down <strong>two problems</strong> you met and how you solved them (criterion C).",
  ])}
{plus_loin(
    ("A random order", "<p>In the query, add a calculated field <code>Random: Rnd([IdQuestion])</code> and sort on it. Access's randomness has its limits: in chapter 9, you will program a real random draw.</p>"),
    ("Accepting capital letters and spaces", "<p>Replace the condition with <code>Trim(LCase([txtAnswer]))=Trim(LCase([RightAnswer]))</code>: we compare in lower case, with no spaces at the start or end.</p>"),
  )}
{bilan([
    "create tables with primary and foreign keys;",
    "link the tables with referential integrity;",
    "write a query and read its SQL;",
    "make a quiz or cards from my database."
  ], "a well-built database serves several products: an on-screen quiz, printed cards, and soon a game on a phone.")}
'''
chapitre(4, "04-access.html", "Access", "Building the database in <span>Access</span>", "about 2 h", contenu,
         style=""".etapes-access{list-style:none;margin:0;padding:0;display:grid;gap:10px;counter-reset:a;max-width:var(--prose)}
.etapes-access li{counter-increment:a;display:grid;grid-template-columns:2.2rem 1fr;gap:4px 12px;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.etapes-access li::before{content:counter(a);grid-row:span 2;width:2rem;height:2rem;border-radius:50%;display:grid;place-items:center;background:var(--pcb);color:#fff;font-weight:700}
.etapes-access b{font-family:var(--f-mono);font-size:.9rem}""")
