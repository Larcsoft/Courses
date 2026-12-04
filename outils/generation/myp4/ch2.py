"""Chapter 2 · Organising data: cross-referenced tables (Excel).  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch2.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *
from donnees import PERSONNAGES, QUESTIONS

MAL_RANGE = tableau(["Question", "Right answer", "Character", "Species", "Represents"], [
    ["Who changes the rules on the wall at night?", "Squealer", "Squealer", "pig", "propaganda"],
    ["Who talks to the animals to convince them?", "Squealer", "<mark>Squeeler</mark>", "pig", "propaganda"],
    ["Which figure does Squealer read out?", "…", "Squealer", "<mark>horse</mark>", "<mark>Stalin</mark>"],
])

PERSOS = tableau(["CharacterID", "Name", "Species", "Represents"], [[p[0], p[1], p[2], p[4]] for p in PERSONNAGES[:5]], classe="journal t-perso")
QUEST = tableau(["QuestionID", "Question", "Right answer", "CharacterID"], [[q[0], q[1], q[2], q[6]] for q in QUESTIONS[:5]], classe="journal t-quest")

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "One big table is simple… until when?", f"""
    <p class="lead">For your quiz, you will write down dozens of questions about the characters in the novel. The easiest way seems to be <strong>one big table</strong>: one row per question, with everything we know about the character. Look what happens after a few rows:</p>
    {MAL_RANGE}
    <p class="consigne large">Find the <strong>three mistakes</strong> highlighted. Why did they appear? What would you have to correct if you learned something new about Squealer?</p>""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "One piece of information, one place only", mode_emploi([
    ("One table per “thing”", "A Characters sheet, a Questions sheet: each one describes only one kind of thing."),
    ("One key per row", "Each row has a unique identifier (P1, Q1…) that never changes: this is the key."),
    ("Link with the key", "The question does not copy the character: it only stores its identifier (P3)."),
    ("Cross-reference", "A formula fetches the information from the other table using the key."),
  ]))}
{section("deux-tableaux", "Two linked tables", "", "", "1 · Two tables linked by a key", f"""
    <p>Click a row in the <strong>Questions</strong> table: the matching character's row lights up in the <strong>Characters</strong> table. This is exactly what the <code>XLOOKUP</code> formula does.</p>
    <div class="duo croise">
      <div><h4>“Questions” sheet</h4>{QUEST}</div>
      <div><h4>“Characters” sheet</h4>{PERSOS}</div>
    </div>
    <p class="prose" id="explique-croise" aria-live="polite">👆 Choose a question.</p>""", niveau=2)}
{section("formule", "The XLOOKUP formula", "", "", "2 · The formula that cross-references the tables", f"""
    <p>In the Questions sheet, in column E, we want to show the character's name without copying it:</p>
    {pre('=XLOOKUP(D2,Characters!A:A,Characters!B:B)')}
    {tableau(["Part", "What it means"], [
        ["<code>D2</code>", "the key I am looking for (for example P3)"],
        ["<code>Characters!A:A</code>", "where to look for it: the identifier column of the Characters sheet"],
        ["<code>Characters!B:B</code>", "what I want to get back: the name column"],
    ])}
    <p class="prose">💡 If we correct “Squealer” just once in the Characters sheet, <strong>all</strong> the questions are up to date. On an older version of Excel, use <code>VLOOKUP(D2,Characters!A:D,2,FALSE)</code>. (On a computer set to French, Excel uses semicolons: <code>;</code>.)</p>""", niveau=2)}
{section("fichier", "The starter file", "", "", "3 · The starter file", """
    <p>Download the workbook <a href="files/animal-farm-starter.xlsx" download>animal-farm-starter.xlsx</a>. The “All-in-one” sheet is badly organised on purpose: it is up to you to split it into two linked sheets.</p>""", niveau=2)}
{cahier("Cross-referenced tables", [
    "One single big table creates <strong>duplicates</strong> and <strong>contradictions</strong>.",
    "Rule: <strong>one table per kind of thing</strong>, <strong>each piece of information in one place only</strong>.",
    "The <strong>key</strong> (identifier) is unique for each row and never changes.",
    "<code>XLOOKUP(key, column to search, column to return)</code> cross-references two tables.",
  ])}
{exercices(
    qcm("Why is “Squeeler” (misspelt) a problem?", ["It is an unimportant spelling mistake", "The computer thinks it is another character", "Excel refuses to write it"], 1, "For the computer, two different texts = two different characters."),
    vraifaux("True or false?", [
        ("Two characters can have the same key.", False, "The key is unique: that is what lets you find a row without any doubt."),
        ("A character's name can safely be used as a key.", False, "A name can be misspelt or change; we prefer an identifier (P1, P2…)."),
        ("With two linked tables, a correction is made in one place only.", True, "That is the whole point."),
    ]),
    associer("Which sheet does each piece of information belong in?", ["Characters", "Questions"], [
        ("Boxer's species", "Characters"), ("The right answer to Q4", "Questions"),
        ("What Napoleon represents", "Characters"), ("The wording of a question", "Questions")]),
    qcm("In <code>=XLOOKUP(D2,Characters!A:A,Characters!B:B)</code>, what does D2 contain?", ["The character's name", "The character's key (P3…)", "The right answer"], 1, "We search using the key."),
  )}
{ex_cahier("Splitting the badly organised table", [
    "Open the starter file and find <strong>all</strong> the repeated information.",
    "Create a <strong>Characters</strong> sheet (one row per character, with its key P1, P2…) and a <strong>Questions</strong> sheet (with the CharacterID column).",
    "In Questions, add a “Character name” column calculated with <code>XLOOKUP</code>.",
    "Correct a name in Characters and check that all the questions change. Write down what you observe.",
  ])}
{plus_loin(
    ("What if a question is about two characters?", "<p>“Who drives Snowball away?” is about Napoleon <em>and</em> Snowball. One CharacterID column is no longer enough. Keep this question in mind: chapter 3 gives the solution (the link table).</p>"),
    ("Pivot tables", "<p>Insert &gt; PivotTable counts the questions by theme or by character in a few clicks: useful to check that your quiz is balanced.</p>"),
  )}
{bilan([
    "explain why one single table creates mistakes;",
    "organise data in two tables linked by a key;",
    "use XLOOKUP to cross-reference two tables."
  ], "each piece of information in one place, and keys to link the tables.")}
'''

SCRIPT = """<script>
(function(){
  var q = document.querySelectorAll('.t-quest tbody tr'), p = document.querySelectorAll('.t-perso tbody tr'), out = document.getElementById('explique-croise');
  q.forEach(function(tr){
    tr.tabIndex = 0; tr.style.cursor = 'pointer';
    function choisir(){
      var cle = tr.cells[3].textContent.trim(), trouve = null;
      q.forEach(function(x){ x.classList.toggle('allume', x === tr); });
      p.forEach(function(x){ var ok = x.cells[0].textContent.trim() === cle; x.classList.toggle('allume', ok); if(ok) trouve = x; });
      out.innerHTML = trouve ? 'Question <b>' + tr.cells[0].textContent + '</b> contains the key <b>' + cle + '</b>. In Characters, key ' + cle + ' gives <b>' + trouve.cells[1].textContent + '</b> (' + trouve.cells[2].textContent + ', represents ' + trouve.cells[3].textContent + ').'
                         : 'Key <b>' + cle + '</b> is not in this part of the Characters table.';
    }
    tr.addEventListener('click', choisir);
    tr.addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); choisir(); } });
  });
})();
</script>"""

STYLE = """.croise h4{margin:0 0 6px}.croise tr.allume td{background:#FFF3D6;font-weight:600}.croise .t-quest tr:hover td{background:#EEF3FB}
mark{background:#FFE08A;padding:0 .2em;border-radius:3px}"""

html_page = page("2. Cross-referenced tables", "Organising data: <span>cross-referenced tables</span>", "about 1 h 30", contenu, partie="cours", chapitre=2,
                 css_extra=("boite-composants.css",), style=STYLE)
ecrire("02-cross-referenced-tables.html", html_page.replace("</body>", SCRIPT + "\n</body>"))
