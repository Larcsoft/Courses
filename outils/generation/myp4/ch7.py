"""Chapter 7 · Interfaces: computer and phone (UI).  Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch7.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

SCHEMA = '''<figure class="ecrans"><svg viewBox="0 0 900 380" role="img" aria-label="On the left, a wide computer screen: question at the top, three answers side by side, score on the right. On the right, a vertical phone: question at the top, three big buttons stacked at the bottom in the thumb zone." font-family="Roboto, sans-serif">
<rect x="20" y="20" width="520" height="320" rx="14" fill="#fff" stroke="#204394" stroke-width="3"/><rect x="230" y="340" width="100" height="24" fill="#204394"/>
<rect x="40" y="40" width="480" height="34" rx="6" fill="#204394"/><text x="56" y="63" fill="#fff" font-size="15" font-weight="700">Animal Farm · Quiz</text><text x="420" y="63" fill="#fff" font-size="14">Score 7 · ❤❤❤</text>
<text x="280" y="125" text-anchor="middle" font-size="18" font-weight="700">Who changes the rules on the wall?</text>
<g font-size="15"><rect x="50" y="170" width="140" height="56" rx="8" fill="#EEF3FB" stroke="#204394"/><text x="120" y="203" text-anchor="middle">Boxer</text>
<rect x="210" y="170" width="140" height="56" rx="8" fill="#EEF3FB" stroke="#204394"/><text x="280" y="203" text-anchor="middle">Squealer</text>
<rect x="370" y="170" width="140" height="56" rx="8" fill="#EEF3FB" stroke="#204394"/><text x="440" y="203" text-anchor="middle">Moses</text></g>
<text x="280" y="290" text-anchor="middle" font-size="13" fill="#555">mouse · hover · keyboard (keys 1, 2, 3)</text>
<rect x="640" y="20" width="200" height="350" rx="26" fill="#fff" stroke="#204394" stroke-width="3"/>
<rect x="650" y="190" width="180" height="170" rx="10" fill="#E5F4EA"/><text x="740" y="352" text-anchor="middle" font-size="11" fill="#1E7F46">thumb zone</text>
<text x="740" y="60" text-anchor="middle" font-size="12">Score 7 · ❤❤❤</text>
<text x="740" y="100" text-anchor="middle" font-size="15" font-weight="700">Who changes the</text><text x="740" y="120" text-anchor="middle" font-size="15" font-weight="700">rules on the wall?</text>
<g font-size="15"><rect x="660" y="200" width="160" height="40" rx="8" fill="#204394"/><text x="740" y="226" text-anchor="middle" fill="#fff">Boxer</text>
<rect x="660" y="248" width="160" height="40" rx="8" fill="#204394"/><text x="740" y="274" text-anchor="middle" fill="#fff">Squealer</text>
<rect x="660" y="296" width="160" height="40" rx="8" fill="#204394"/><text x="740" y="322" text-anchor="middle" fill="#fff">Moses</text></g>
</svg><figcaption>The same quiz screen, on a computer and on a phone.</figcaption></figure>'''

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "The same quiz, two screens", f"""
    <p class="lead">On a computer, you have a precise mouse, a big horizontal screen and a keyboard. On a phone, you have a thumb, a small vertical screen, and often only one free hand. The <strong>interface</strong> (UI, <em>user interface</em>) must adapt.</p>
    {SCHEMA}""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "5 rules of a good interface", mode_emploi([
    ("One important thing at a time", "The question is what you see first: the biggest, at the top."),
    ("Targets that are easy to tap", "On a phone, a button is at least 48 pixels wide (about 1 cm), with space around it."),
    ("Readable", "Text big enough, strong contrast between text and background, 2 fonts at most."),
    ("Consistent", "The same colours always mean the same thing (green = right)."),
    ("Responsive", "Every action gets a visible response: the button changes, a sound, an explanation."),
  ]))}
{section("comparer", "Computer or phone", "", "", "1 · Computer or phone: what changes", tableau(["", "🖥️ Computer", "📱 Phone"], [
    ["Screen", "wide, horizontal", "small, vertical"],
    ["Pointing", "precise mouse, hover possible", "finger, no hover"],
    ["Buttons", "can be side by side", "stacked, at the bottom, in the thumb zone"],
    ["Menu", "visible at the top or on the side", "bar at the bottom, or hidden behind ☰"],
    ["Shortcuts", "keyboard (1, 2, 3, Enter)", "gestures (swipe, tap)"],
    ["Situation", "sitting, in class", "standing, at break, one hand"],
  ]), niveau=2)}
{section("ferme", "The style of my quiz", "", "", "2 · A style that speaks of the novel", """
    <p>The interface can also <strong>tell a story</strong>: the colours of the barn wall (red, white), a font that recalls the painted wall for the titles, an animal pictogram for each theme. But <strong>readability</strong> always comes before decoration.</p>
    <p class="prose">♿ Think of players who have trouble seeing colours: a right answer is green <strong>and</strong> marked ✓.</p>""", niveau=2)}
{section("maquette", "Wireframing", "", "", "3 · Wireframing a screen", mode_emploi([
    ("List the screens", "Home, question, explained answer, end of game, leaderboard."),
    ("Draw a wireframe", "Grey rectangles and words, no colour: place things first."),
    ("Annotate", "Button sizes, colours, what happens when you tap."),
    ("Check at real size", "Draw the phone at real size: can your thumb reach the buttons?"),
  ]), niveau=2)}
{cahier("Interfaces", [
    "The <strong>UI</strong> is what the player sees and touches; it adapts to the device.",
    "Computer: wide screen, mouse, keyboard. Phone: vertical screen, thumb, <strong>buttons at the bottom</strong> and at least <strong>48 px</strong>.",
    "5 rules: <strong>one important thing at a time, easy targets, readable, consistent, responsive</strong>.",
    "We first draw a <strong>wireframe</strong>, then annotate it.",
  ])}
{exercices(
    associer("Computer or phone?", ["Computer", "Phone"], [
        ("A menu that opens when the mouse hovers", "Computer"), ("Three big buttons stacked at the bottom of the screen", "Phone"),
        ("Answering with keys 1, 2, 3", "Computer"), ("Swiping to go to the next question", "Phone")]),
    qcm("On a phone, where should the answer buttons go?", ["At the top, near the title", "At the bottom, in the thumb zone", "Very small, to save space"], 1, "The thumb easily reaches the bottom of the screen."),
    vraifaux("True or false?", [
        ("Colour alone is enough to show that an answer is right.", False, "Add a sign (✓) for people who have trouble telling colours apart."),
        ("A wireframe has no colours.", True, "Place things first, decorate afterwards."),
        ("On a phone, you can rely on hover.", False, "There is no mouse: no hover."),
    ]),
  )}
{ex_cahier("My screens", [
    "List the screens of your game (at least 4).",
    "Draw a wireframe of the “question” screen <strong>twice</strong>: computer version and phone version.",
    "Annotate: button sizes, colours, what happens when you tap.",
    "Check each wireframe against the <strong>5 rules</strong> and correct what is wrong.",
  ])}
{plus_loin(
    ("A game on two devices", "<p>What if the computer showed the question in large print for the whole class, while each player answered on their phone? Each device then has <strong>its own</strong> interface. Chapter 10 shows how to connect them.</p>"),
  )}
{bilan([
    "say what changes between a computer interface and a phone interface;",
    "apply the 5 rules of a good interface;",
    "draw and annotate a wireframe of a screen."
  ], "a successful interface goes unnoticed: the player thinks about the novel, not the buttons.")}
'''
chapitre(7, "07-interfaces.html", "Interfaces", "Interfaces: <span>computer and phone</span>", "about 1 h", contenu,
         style=".ecrans{margin:0;max-width:920px}.ecrans svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.ecrans figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}")
