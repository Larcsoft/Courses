"""Chapter 3 · Designing a database: simplified Merise method (MYP 4), aligned with the teacher's course
(information, formats, principles, 5 steps, glossary), with the Animal Farm example.
Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch3.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

def entite(x, y, nom, attrs, cle, couleur="#204394", w=200):
    h = 34 + 22 * len(attrs)
    t = f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{couleur}" stroke-width="2.5"/>'
    t += f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="10" fill="{couleur}"/><rect x="{x}" y="{y+20}" width="{w}" height="10" fill="{couleur}"/>'
    t += f'<text x="{x+w/2}" y="{y+21}" text-anchor="middle" fill="#fff" font-weight="700" font-size="15">{nom}</text>'
    for i, a in enumerate(attrs):
        deco = ' text-decoration="underline" font-weight="700"' if a == cle else (' font-style="italic" fill="#A35405"' if a.startswith("Ref_") else '')
        t += f'<text x="{x+12}" y="{y+52+22*i}" font-size="14"{deco}>{a}</text>'
    return t + '</g>'

def asso(x, y, nom):
    return f'<g><ellipse cx="{x}" cy="{y}" rx="62" ry="26" fill="#FFF3E2" stroke="#E07B12" stroke-width="2.5"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="14" font-weight="700">{nom}</text></g>'

def card(x, y, t):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="14" font-weight="700" fill="#A35405">{t}</text>'

MCD = f'''<figure class="schema"><svg viewBox="0 0 980 300" role="img" aria-label="CDM: THEME (0,n) CONTAINS (1,1) QUESTION (1,n) IS ABOUT (0,n) CHARACTER" font-family="Roboto, sans-serif">
<line x1="200" y1="80" x2="238" y2="80" stroke="#555" stroke-width="2"/><line x1="362" y1="80" x2="460" y2="80" stroke="#555" stroke-width="2"/>
<polyline points="555,174 555,235 578,235" fill="none" stroke="#555" stroke-width="2"/><line x1="702" y1="235" x2="770" y2="235" stroke="#555" stroke-width="2"/>
{entite(10, 40, "THEME", ["IdTheme", "ThemeName"], "IdTheme", "#0E87B5", 190)}
{asso(300, 80, "CONTAINS")}
{entite(460, 30, "QUESTION", ["IdQuestion", "Wording", "RightAnswer", "Wrong1", "Wrong2"], "IdQuestion", w=190)}
{asso(640, 235, "IS ABOUT")}
{entite(770, 160, "CHARACTER", ["IdCharacter", "Name", "Species", "Represents"], "IdCharacter", "#2E8B57", 190)}
{card(219, 70, "0,n")}{card(440, 70, "1,1")}{card(578, 200, "1,n")}{card(745, 225, "0,n")}
</svg><figcaption>Step 3: the quiz CDM. The entities, their identifiers (underlined) and their links.</figcaption></figure>'''

MLD = f'''<figure class="schema"><svg viewBox="0 0 980 260" role="img" aria-label="LDM: tables Theme, Question with Ref_IdTheme, IsAbout with Ref_IdQuestion and Ref_IdCharacter, Character. Arrows link each foreign key to the primary key it points to." font-family="Roboto, sans-serif">
<defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#A35405"/></marker></defs>
{entite(10, 20, "Theme", ["IdTheme", "ThemeName"], "IdTheme", "#0E87B5", 170)}
{entite(250, 20, "Question", ["IdQuestion", "Wording", "RightAnswer", "Wrong1", "Wrong2", "Ref_IdTheme"], "IdQuestion", w=190)}
{entite(520, 60, "IsAbout", ["Ref_IdQuestion", "Ref_IdCharacter"], "", "#E07B12", 190)}
{entite(780, 20, "Character", ["IdCharacter", "Name", "Species", "Represents"], "IdCharacter", "#2E8B57", 190)}
<path d="M262 177 C 220 200, 200 120, 180 72" fill="none" stroke="#A35405" stroke-width="2" marker-end="url(#fl)"/>
<path d="M532 112 C 480 112, 470 72, 440 72" fill="none" stroke="#A35405" stroke-width="2" marker-end="url(#fl)"/>
<path d="M710 134 C 750 134, 750 72, 780 72" fill="none" stroke="#A35405" stroke-width="2" marker-end="url(#fl)"/>
</svg><figcaption>Step 5: the LDM. Each arrow starts from a foreign key (Ref_…) and shows the primary key it points to.</figcaption></figure>'''

FORMATS = tableau(["Kind of information", "Format", "In Access", "Example in the quiz"], [
    ["Short text", "<code>Varchar(n)</code> (n ≤ 255)", "Short Text", "Character's name, right answer"],
    ["Long text", "<code>Text</code>", "Long Text", "Summary of a chapter, explanation"],
    ["Whole number", "<code>Integer</code>", "Number (Long Integer)", "Difficulty level (1, 2, 3)"],
    ["Decimal number", "<code>Float</code>", "Number (Double)", "Average answer time (4.5 s)"],
    ["Date", "<code>DateTime</code>", "Date/Time", "Publication date of the novel (1945)"],
    ["Yes / No", "<code>Boolean</code> (1/0)", "Yes/No", "Question checked?"],
    ["Image, sound, video", "<code>Blob</code> (binary)", "Attachment", "Picture of the character"],
    ["Identifier", "Auto number", "AutoNumber", "IdCharacter (1, 2, 3…)"],
])

LISTE = tableau(["Information", "Why is it important?"], [
    ["Wording of the question", "it is what the player reads"],
    ["Right answer", "check the player's answer"],
    ["Two wrong answers", "offer a choice (multiple choice)"],
    ["Theme (propaganda, history, society)", "pick questions by theme, balance the quiz"],
    ["Character's name", "link the question to the novel"],
    ["Character's species", "show the animal, the 3D game piece"],
    ["What the character represents", "show the explanation after the answer"],
])

ATTR_P = tableau(["Attribute", "Format"], [["<u><strong>IdCharacter</strong></u>", "Auto number (primary key)"], ["Name", "Varchar(40)"], ["Species", "Varchar(20)"], ["Represents", "Varchar(80)"]])
ATTR_Q = tableau(["Attribute", "Format"], [["<u><strong>IdQuestion</strong></u>", "Auto number (primary key)"], ["Wording", "Varchar(150)"], ["RightAnswer", "Varchar(60)"], ["Wrong1, Wrong2", "Varchar(60)"], ["Ref_IdTheme", "Number (foreign key)"]])
EX_P = tableau(["IdCharacter", "Name", "Species", "Represents"], [["1", "Napoleon", "pig", "Stalin"], ["2", "Snowball", "pig", "Trotsky"], ["3", "Squealer", "pig", "the regime's propaganda"]])
EX_Q = tableau(["IdQuestion", "Wording", "RightAnswer", "Ref_IdTheme"], [["1", "Who changes the rules on the wall at night?", "Squealer", "1"], ["2", "Who is blamed for every misfortune?", "Snowball", "1"]])
EX_T = tableau(["IdTheme", "ThemeName"], [["1", "propaganda"], ["2", "history"], ["3", "society"]])

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "Draw before you build", f"""
    <p class="lead">An architect does not lay bricks before drawing a plan. A database is the same: the <strong>Merise</strong> method, created in France in the 1970s, is used to draw the plan of a database before building it. We use a simplified version, in 5 steps.</p>
    <p class="consigne large">In chapter 2, you saw that one single big table creates duplicates and mistakes. Merise gives a <strong>method</strong> to avoid them every time.</p>""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "Simplified Merise in 5 steps", mode_emploi([
    ("1. List of information", "All the information to keep, and why each piece is useful."),
    ("2. The entities", "Group the information by the “thing” it describes: QUESTION, CHARACTER, THEME."),
    ("3. The CDM", "The conceptual data model: the entities and their links, drawn."),
    ("4. Attributes and their format", "For each entity, its attributes and their format (Varchar, Integer…)."),
    ("5. The LDM", "The logical data model: the tables, with their primary and foreign keys."),
  ]))}

{section("information", "A. Information", "", "", "A · What is a piece of information?", """
    <p>The dictionary says: “facts provided or learned about something or someone”. A piece of information contains:</p>
    <ul class="prose">
      <li>a <strong>subject</strong>: the person, object or event we are talking about;</li>
      <li>one or more <strong>qualifiers</strong>: the details given about that subject.</li>
    </ul>
    <div class="consigne large"><p><strong>Example:</strong> “Boxer is a horse who represents the workers.” Subject: <strong>Boxer</strong>. Qualifiers: <strong>horse</strong>, <strong>represents the workers</strong>.</p></div>
    <p>In computing, the <strong>subject</strong> becomes an <strong>entity</strong> and the <strong>qualifiers</strong> become <strong>attributes</strong>.</p>
    <p class="prose">📁 <strong>Analogy:</strong> a ring binder. Each tab is an entity (Character, Question…). In each tab, you write down the attributes (Name, Species…).</p>""", niveau=2)}
{section("formats", "Formats", "", "", "A · The formats of digital information", FORMATS + """
    <p class="prose">❓ <strong>Think about it:</strong> why can't we store a photo in a <code>Varchar</code> attribute?</p>""", niveau=2)}

{section("bdd", "B. Databases", "", "", "B · What is a database?", """
    <p>A <strong>database</strong> lets you <strong>store</strong> information, <strong>search</strong> it quickly, and <strong>modify</strong> or <strong>delete</strong> it. It covers one specific field: here, knowledge about <em>Animal Farm</em>. The software that manages it is called an <strong>RDBMS</strong> (Access, MySQL, SQLite…).</p>""", niveau=2)}
{section("principes", "The two principles", "", "", "B · The two design principles", mode_emploi([
    ("Identification principle", "“Every piece of information must have a unique identifier.” This is the primary key, like your student number: two characters cannot have the same IdCharacter."),
    ("Uniqueness principle", "“Information must not be repeated.” We don't write “Squealer, pig, propaganda” in every question: we write it once in the Character table."),
  ]) + """
    <div class="cartes">
      <div class="carte"><h3>🔑 Primary key</h3><p>A unique number for each row. Example: each character has a different IdCharacter.</p></div>
      <div class="carte"><h3>🔗 Foreign key</h3><p>A link to another table. We name it <strong>Ref_</strong> + the key it points to: <code>Ref_IdTheme = 1</code> means “propaganda” (see the Theme table).</p></div>
    </div>
    <p class="prose">⚠️ If you have a Theme table, never write “propaganda” directly in the Question table: you would break the uniqueness principle.</p>""", niveau=2)}

{section("etape1", "Step 1 · List", "", "", "Step 1 · The complete list of information", """
    <p>Which information do you want to keep for your quiz? And which will be used to find a question?</p>
""" + LISTE, niveau=2)}
{section("etape2", "Step 2 · Entities", "", "", "Step 2 · Identify the entities", """
    <p>Look for the <strong>subjects</strong> in the list. Main entity: <strong>QUESTION</strong>. Secondary entities: <strong>CHARACTER</strong> and <strong>THEME</strong>.</p>
    <ul class="prose"><li><strong>Theme</strong>: IdTheme (primary key), ThemeName</li><li><strong>Character</strong>: IdCharacter (primary key), Name, Species, Represents</li></ul>""", niveau=2)}
{section("etape3", "Step 3 · CDM", "", "", "Step 3 · The conceptual data model (CDM)", """
    <p>We show the entities and their links: a <strong>QUESTION</strong> belongs to a <strong>THEME</strong>; a <strong>QUESTION</strong> is about one or more <strong>CHARACTERS</strong>.</p>
""" + MCD + """
    <p class="prose">The small numbers are the <strong>cardinalities</strong>: how many times, at least and at most, an entity takes part in the link. “A question belongs to <strong>1 and only 1</strong> theme (1,1)”; “a theme contains <strong>0 to n</strong> questions (0,n)”.</p>""", niveau=2)}
{section("etape4", "Step 4 · Attributes", "", "", "Step 4 · The attributes and their format", f"""
    <div class="duo"><div><h4>Character table</h4>{ATTR_P}</div><div><h4>Question table</h4>{ATTR_Q}</div></div>
    <p><strong>A concrete example:</strong></p>
    <div class="duo"><div><h4>Question</h4>{EX_Q}</div><div><h4>Theme</h4>{EX_T}<h4 style="margin-top:12px">Character</h4>{EX_P}</div></div>
    <p class="prose">In question 1, <code>Ref_IdTheme = 1</code> points to row 1 of the Theme table: “propaganda”. The word is written only <strong>once</strong>.</p>""", niveau=2)}
{section("etape5", "Step 5 · LDM", "", "", "Step 5 · The logical data model (LDM)", MLD + tableau(["Link in the CDM", "Rule", "In the LDM"], [
    ["one side is <strong>1,1</strong> (QUESTION — THEME)", "the other entity's key becomes a foreign key in the table on the 1,1 side", "Question(…, Ref_IdTheme)"],
    ["<strong>n</strong> on both sides (QUESTION — CHARACTER)", "the link becomes a <strong>link table</strong> with both foreign keys", "IsAbout(Ref_IdQuestion, Ref_IdCharacter)"],
  ]) + '<p class="prose">✅ The question “Who drives Snowball away?” is about Napoleon <em>and</em> Snowball: it has two rows in IsAbout, (9, 1) and (9, 2).</p>', niveau=2)}

{cahier("Simplified Merise", [
    "A piece of information = a <strong>subject</strong> (→ entity) + <strong>qualifiers</strong> (→ attributes).",
    "Formats: <strong>Varchar, Text, Integer, Float, DateTime, Boolean, Blob</strong>.",
    "<strong>Identification</strong> principle: a unique identifier (primary key). <strong>Uniqueness</strong> principle: no repeated information.",
    "Foreign key = <strong>Ref_</strong> + the key it points to (Ref_IdTheme).",
    "5 steps: <strong>list of information → entities → CDM → attributes with format → LDM</strong>.",
  ])}
{exercices(
    associer("Subject or qualifier? “Moses is a raven who promises a paradise.”", ["Subject", "Qualifier"], [
        ("Moses", "Subject"), ("raven", "Qualifier"), ("promises a paradise", "Qualifier")], "The subject becomes the entity; the qualifiers become its attributes."),
    associer("Which format?", ["Varchar", "Integer", "Boolean", "Blob"], [
        ("A character's name", "Varchar"), ("The difficulty level (1 to 3)", "Integer"),
        ("Question checked: yes or no", "Boolean"), ("A character's picture", "Blob")]),
    qcm("“Propaganda” is written in 30 questions. Which principle is broken?", ["The identification principle", "The uniqueness principle", "None"], 1, "The information is repeated: you need a Theme table and a foreign key Ref_IdTheme."),
    ordre("Put the 5 steps in order.", ["Complete list of information", "Identify the entities", "Draw the CDM", "Give the attributes and their format", "Write the LDM"]),
  )}
{ex_cahier("The plan of MY database", [
    "Make the <strong>complete list</strong> of the information in your quiz (at least 10), with “why it is important”.",
    "Find the subjects: write your <strong>entities</strong> (3 or 4) with their identifier.",
    "Draw your <strong>CDM</strong> with the links and their cardinalities.",
    "For each entity, write the <strong>attributes and their format</strong>, then your <strong>LDM</strong> with the Ref_… foreign keys. This plan goes into your portfolio (criterion C) and will be built in Access in chapter 4.",
  ])}
{section("glossaire", "Glossary", "Glossary", "📖", "Glossary", tableau(["Word", "Definition"], [
    ["Entity", "a “thing” to describe (Character, Question)"],
    ["Attribute", "a characteristic of an entity (Name, Species)"],
    ["Format", "the type of a piece of information (Varchar, Integer, Boolean…)"],
    ["Primary key", "unique identifier of a row (IdCharacter)"],
    ["Foreign key", "link to another table (Ref_IdTheme → IdTheme)"],
    ["Cardinality", "how many times, at least and at most, an entity takes part in a link (0,n; 1,1)"],
    ["Table", "the representation of an entity with all its attributes"],
    ["CDM / LDM", "conceptual model (entities and links) / logical model (tables and keys)"],
    ["RDBMS", "relational database management system (Access, MySQL, SQLite)"],
  ]))}
{bilan([
    "tell the difference between subject and qualifiers, entity and attributes;",
    "choose the format of each attribute;",
    "apply the identification and uniqueness principles;",
    "follow the 5 steps of simplified Merise up to the LDM."
  ], "each piece of information in one place, a unique identifier for each row, and Ref_ keys to link the tables.")}
'''
chapitre(3, "03-merise.html", "Simplified Merise", "Designing a database: <span>simplified Merise</span>", "about 2 h", contenu,
         style=".schema{margin:0;max-width:980px}.schema svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.schema figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}.duo h4{margin:0 0 6px}")
