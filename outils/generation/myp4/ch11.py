"""Chapter 11 · The farm animals in 3D (Tinkercad): character game pieces linked to the database, the windmill of chance.
Depuis en/myp4/database-game : python3 ../../../outils/generation/myp4/ch11.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

COCHON = '''<figure class="pion"><svg viewBox="0 0 640 300" role="img" aria-label="A pig made of simple shapes: a stretched sphere for the body, a sphere for the head, a cylinder for the snout, two cones for the ears, four cylinders for the legs, standing on a cylindrical base. Under the base, the text P1 is engraved." font-family="Roboto, sans-serif">
<ellipse cx="200" cy="245" rx="120" ry="22" fill="#D9DEE8" stroke="#204394" stroke-width="2"/><text x="200" y="250" text-anchor="middle" font-size="13">base: cylinder Ø 30 mm</text>
<g fill="#F6B6C1" stroke="#8A3B4A" stroke-width="2">
<rect x="130" y="175" width="18" height="50" rx="6"/><rect x="160" y="180" width="18" height="45" rx="6"/><rect x="225" y="180" width="18" height="45" rx="6"/><rect x="255" y="175" width="18" height="50" rx="6"/>
<ellipse cx="200" cy="150" rx="95" ry="50"/><circle cx="305" cy="125" r="38"/><rect x="335" y="112" width="26" height="26" rx="8"/>
<path d="M285 92 L292 62 L308 90z"/><path d="M310 90 L326 64 L330 96z"/></g>
<circle cx="315" cy="118" r="4" fill="#222"/>
<g font-size="13" fill="#0B6E99" font-weight="700"><text x="10" y="85">body: stretched sphere</text><text x="350" y="70">ears: 2 cones</text><text x="370" y="130">snout: cylinder</text><text x="290" y="215">legs: 4 cylinders</text></g>
<g transform="translate(470 150)"><circle r="70" fill="#D9DEE8" stroke="#204394" stroke-width="2"/><text y="12" text-anchor="middle" font-size="40" font-weight="800" fill="#204394" font-family="Roboto Mono, monospace">P1</text><text y="100" text-anchor="middle" font-size="13">under the base: the engraved key</text></g>
</svg><figcaption>Napoleon (P1) in simple shapes. Under the base, his key from the Character table.</figcaption></figure>'''

IDEES = '''<div class="cartes">
  <div class="carte"><h3><b>1</b> The game piece = one row of the database</h3><p>Each game piece is a character from your <strong>Character</strong> table. Its <strong>key</strong> (P1, P2…) is engraved under the base, and the question cards carry the same key: the board becomes a database you can touch.</p></div>
  <div class="carte"><h3><b>2</b> A shape that tells a story</h3><p>The character's role shows in its shape: Napoleon taller than the others, Boxer wide and strong, Squealer with his mouth open like a megaphone, the sheep all <strong>identical</strong> (copy-pasted, like their slogan).</p></div>
  <div class="carte"><h3><b>3</b> The windmill of chance</h3><p>The windmill is at the heart of the novel. Its sails turn on an axle and stop on a theme: it is the <strong>chance</strong> of chapter 9, as an object. It replaces the die.</p></div>
  <div class="carte"><h3><b>4</b> In the video game too</h3><p>A screenshot of your Tinkercad model, on a plain background, becomes the <strong>character's picture</strong> in your app: the same creation is used on the board and on screen.</p></div>
</div>'''

contenu = f'''
{section("commencer", "Getting started", "Getting started", "💬", "Animals you can hold in your hand", f"""
    <p class="lead">The characters in <em>Animal Farm</em> are animals, and each species represents a group in society. This is an opportunity for a designer: their <strong>shape</strong> can tell their <strong>role</strong>. Today, you model a character in 3D in <strong>Tinkercad</strong>.</p>
    {IDEES}""")}
{section("essentiel", "Key ideas", "Key ideas", "💡", "Modelling with simple shapes", mode_emploi([
    ("Break it down", "I look at the animal as a set of shapes: sphere, cylinder, cone, box."),
    ("Assemble", "I place, resize and align each shape, then group them."),
    ("Hollow out", "A “hole” shape removes material: to engrave the key under the base."),
    ("Prepare for printing", "A flat base, no part floating in mid-air, game-piece size, an STL file."),
  ]))}
{section("decomposer", "1 · Break it down", "", "", "1 · Breaking the animal down into shapes", COCHON + tableau(["Character", "Basic shapes", "The detail that tells the story"], [
    ["Napoleon (pig)", "spheres, cylinders, cones", "taller than the others; at the end, standing on two legs"],
    ["Boxer (horse)", "boxes and cylinders", "wide and massive: the strength of labour"],
    ["Squealer (pig)", "like Napoleon, smaller", "an open cone-shaped snout, like a megaphone"],
    ["The sheep", "spheres", "all identical: one model, copied"],
    ["Moses (raven)", "cone, sphere", "perched on a little cloud (the promised paradise)"],
  ]), niveau=2)}
{section("tinkercad", "2 · In Tinkercad", "", "", "2 · The steps in Tinkercad", mode_emploi([
    ("The base", "Cylinder Ø 30 mm, height 3 mm: all game pieces have the same one, so they stand up on the board."),
    ("Body and head", "Stretched sphere (40 × 25 × 25 mm), a sphere for the head. Total height of the piece: 45 mm at most."),
    ("Align and group", "Select all &gt; Align, then Group (Ctrl + G)."),
    ("Engrave the key", "Text shape “P1”, mirrored, set to <strong>Hole</strong>, 1 mm deep under the base, then Group."),
    ("Export", "Export &gt; .STL for the printer; screenshot on a white background for the video game."),
  ]), niveau=2)}
{section("moulin", "3 · The windmill", "", "", "3 · Challenge: the windmill of chance", """
    <p>The windmill is made of <strong>two parts</strong>: the tower (a tapering cylinder, with a 5 mm hole at the top) and the sails (4 thin boxes around a hub, with a 4.6 mm axle). The 0.4 mm gap between the axle and the hole lets the sails <strong>turn</strong>. One painted sail = one quiz theme.</p>
    <p class="prose">⚠️ First test the axle and the hole with a small printed piece: if it rubs, make the hole 0.2 mm bigger.</p>""", niveau=2)}
{section("impression", "4 · Printing", "", "", "4 · Preparing for printing", tableau(["Check", "Why"], [
    ["The base lies flat on the workplane", "the printer starts from the bottom"],
    ["No part floats in mid-air", "otherwise you need supports, which take a long time to remove"],
    ["Height 45 mm at most", "less than 30 minutes of printing per piece"],
    ["1 or 2 parts per group", "the class printer is shared: the queue starts early"],
  ]), niveau=2)}
{cahier("The animals in 3D", [
    "I <strong>break down</strong> an animal into simple shapes, then <strong>assemble</strong> and <strong>group</strong> them.",
    "The shape tells the character's role (size, posture, detail).",
    "The <strong>key</strong> engraved under the base links the object to my database.",
    "Before printing: flat base, nothing in mid-air, small size, STL file.",
  ])}
{exercices(
    associer("Which basic shape?", ["Sphere", "Cylinder", "Cone", "Box"], [
        ("The sheep's round body", "Sphere"), ("A leg", "Cylinder"), ("A pig's ear", "Cone"), ("A windmill sail", "Box")]),
    qcm("Why engrave “P1” under Napoleon's base?", ["To make it look nice", "To link the game piece to its row in the Character table", "Because the printer requires it"], 1, "The key links the physical object to the database, just as a foreign key links two tables."),
    vraifaux("True or false?", [
        ("All the sheep can come from the same copied model.", True, "And it even sends a message: they all repeat the same thing."),
        ("A 12 cm game piece is a good choice for a board.", False, "Too long to print and too big: 45 mm at most."),
        ("A shape set to “Hole” removes material.", True, "That is how you engrave the key."),
    ]),
  )}
{ex_cahier("My character in 3D", [
    "Choose a character from your database and write the <strong>shape detail</strong> that will tell its role.",
    "Sketch it freehand in <strong>simple shapes</strong>, with the main dimensions.",
    "Model it in Tinkercad, engrave its key, and take <strong>two screenshots</strong> (front view, underside of the base) for your portfolio.",
    "Go through the printing checklist and send the STL to your teacher; write down what you changed and why (criterion C iii).",
  ])}
{plus_loin(
    ("A “barn” phone stand", "<p>For the game on several devices, model a phone stand shaped like a red barn: the controller phone stands up on the table.</p>"),
    ("FreeCAD to go further", "<p>For a more precise windmill (gear, ratchet that “clicks” at each theme), move to FreeCAD: there you work with dimensioned sketches.</p>"),
  )}
{bilan([
    "break an animal down into simple shapes and model it;",
    "make a character's shape tell its role;",
    "link an object to my database with its key;",
    "prepare a model for 3D printing."
  ], "an object can carry data too: the engraved key links the game piece to the database.")}
'''
chapitre(11, "11-animals-3d.html", "The animals in 3D", "The farm animals <span>in 3D</span>", "about 2 h", contenu,
         style=".pion{margin:0;max-width:820px}.pion svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.pion figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}")
