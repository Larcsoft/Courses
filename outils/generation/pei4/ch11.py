"""Chapitre 11 · Les animaux de la ferme en 3D (Tinkercad) : pions-personnages reliés à la base, moulin du hasard.
Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch11.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

COCHON = '''<figure class="pion"><svg viewBox="0 0 640 300" role="img" aria-label="Un cochon fait de formes simples : une sphère allongée pour le corps, une sphère pour la tête, un cylindre pour le groin, deux cônes pour les oreilles, quatre cylindres pour les pattes, posé sur un socle cylindrique. Sous le socle, le texte P1 est gravé en creux." font-family="Roboto, sans-serif">
<ellipse cx="200" cy="245" rx="120" ry="22" fill="#D9DEE8" stroke="#204394" stroke-width="2"/><text x="200" y="250" text-anchor="middle" font-size="13">socle : cylindre Ø 30 mm</text>
<g fill="#F6B6C1" stroke="#8A3B4A" stroke-width="2">
<rect x="130" y="175" width="18" height="50" rx="6"/><rect x="160" y="180" width="18" height="45" rx="6"/><rect x="225" y="180" width="18" height="45" rx="6"/><rect x="255" y="175" width="18" height="50" rx="6"/>
<ellipse cx="200" cy="150" rx="95" ry="50"/><circle cx="305" cy="125" r="38"/><rect x="335" y="112" width="26" height="26" rx="8"/>
<path d="M285 92 L292 62 L308 90z"/><path d="M310 90 L326 64 L330 96z"/></g>
<circle cx="315" cy="118" r="4" fill="#222"/>
<g font-size="13" fill="#A35405" font-weight="700"><text x="10" y="85">corps : sphère étirée</text><text x="350" y="70">oreilles : 2 cônes</text><text x="370" y="130">groin : cylindre</text><text x="290" y="215">pattes : 4 cylindres</text></g>
<g transform="translate(470 150)"><circle r="70" fill="#D9DEE8" stroke="#204394" stroke-width="2"/><text y="12" text-anchor="middle" font-size="40" font-weight="800" fill="#204394" font-family="Roboto Mono, monospace">P1</text><text y="100" text-anchor="middle" font-size="13">dessous du socle : la clé gravée</text></g>
</svg><figcaption>Napoléon (P1) en formes simples. Sous le socle, sa clé de la table Personnage.</figcaption></figure>'''

IDEES = '''<div class="cartes">
  <div class="carte"><h3><b>1</b> Le pion = une ligne de la base</h3><p>Chaque pion est un personnage de ta table <strong>Personnage</strong>. Sa <strong>clé</strong> (P1, P2…) est gravée sous le socle, et les cartes questions portent la même clé : le plateau devient une base de données qu'on peut toucher.</p></div>
  <div class="carte"><h3><b>2</b> Une forme qui raconte</h3><p>Le rôle du personnage se voit dans sa forme : Napoléon plus grand que les autres, Malabar large et solide, Brille-Babil avec une bouche ouverte en porte-voix, les moutons tous <strong>identiques</strong> (copiés-collés, comme leur slogan).</p></div>
  <div class="carte"><h3><b>3</b> Le moulin du hasard</h3><p>Le moulin est au cœur du roman. Ses ailes tournent sur un axe et s'arrêtent sur un thème : c'est le <strong>hasard</strong> du chapitre 9, en objet. Il remplace le dé.</p></div>
  <div class="carte"><h3><b>4</b> Dans le jeu vidéo aussi</h3><p>Une capture de ton modèle Tinkercad, sur fond uni, devient l'<strong>image du personnage</strong> dans ton application : la même création sert au plateau et à l'écran.</p></div>
</div>'''

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Des animaux qu'on peut prendre en main", f"""
    <p class="lead">Les personnages de <em>La Ferme des animaux</em> sont des animaux, et chaque espèce représente un groupe de la société. C'est une chance pour un designer : leur <strong>forme</strong> peut raconter leur <strong>rôle</strong>. Aujourd'hui, tu modélises un personnage en 3D sur <strong>Tinkercad</strong>.</p>
    {IDEES}""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Modéliser avec des formes simples", mode_emploi([
    ("Décomposer", "Je regarde l'animal comme un assemblage de formes : sphère, cylindre, cône, boîte."),
    ("Assembler", "Je place, redimensionne et aligne chaque forme, puis je les regroupe."),
    ("Creuser", "Une forme « trou » enlève de la matière : pour graver la clé sous le socle."),
    ("Préparer l'impression", "Un socle plat, pas de partie dans le vide, une taille de pion, un fichier STL."),
  ]))}
{section("decomposer", "1 · Décomposer", "", "", "1 · Décomposer l'animal en formes", COCHON + tableau(["Personnage", "Formes de base", "Le détail qui raconte"], [
    ["Napoléon (cochon)", "sphères, cylindres, cônes", "plus haut que les autres ; à la fin, debout sur deux pattes"],
    ["Malabar (cheval)", "boîtes et cylindres", "large et massif : la force de travail"],
    ["Brille-Babil (cochon)", "comme Napoléon, plus petit", "un groin en cône ouvert, comme un porte-voix"],
    ["Les moutons", "sphères", "tous identiques : un seul modèle, copié"],
    ["Moïse (corbeau)", "cône, sphère", "perché sur un petit nuage (le paradis promis)"],
  ]), niveau=2)}
{section("tinkercad", "2 · Dans Tinkercad", "", "", "2 · Les étapes dans Tinkercad", mode_emploi([
    ("Le socle", "Cylindre Ø 30 mm, hauteur 3 mm : tous les pions ont le même, ils tiennent debout sur le plateau."),
    ("Le corps et la tête", "Sphère étirée (40 × 25 × 25 mm), sphère pour la tête. Hauteur totale du pion : 45 mm maximum."),
    ("Aligner et regrouper", "Sélectionne tout &gt; Aligner, puis Grouper (Ctrl + G)."),
    ("Graver la clé", "Forme Texte « P1 », miroir, en mode <strong>Trou</strong>, 1 mm de profondeur sous le socle, puis Grouper."),
    ("Exporter", "Exporter &gt; .STL pour l'imprimante ; capture d'écran sur fond blanc pour le jeu vidéo."),
  ]), niveau=2)}
{section("moulin", "3 · Le moulin", "", "", "3 · Défi : le moulin du hasard", """
    <p>Le moulin se fait en <strong>deux pièces</strong> : la tour (cylindre qui s'affine, avec un trou de 5 mm en haut) et les ailes (4 boîtes fines autour d'un moyeu, avec un axe de 4,6 mm). Le jeu de 0,4 mm entre l'axe et le trou permet aux ailes de <strong>tourner</strong>. Une aile peinte = un thème du quiz.</p>
    <p class="prose">⚠️ Teste d'abord l'axe et le trou avec un petit morceau imprimé : si ça frotte, agrandis le trou de 0,2 mm.</p>""", niveau=2)}
{section("impression", "4 · L'impression", "", "", "4 · Préparer l'impression", tableau(["Vérification", "Pourquoi"], [
    ["Le socle est posé à plat sur le plan de travail", "l'imprimante commence par le bas"],
    ["Aucune partie ne flotte dans le vide", "sinon il faut des supports, longs à enlever"],
    ["Hauteur 45 mm maximum", "moins de 30 minutes d'impression par pion"],
    ["1 ou 2 pièces par groupe", "l'imprimante de la classe est partagée : la file d'attente commence tôt"],
  ]), niveau=2)}
{cahier("Les animaux en 3D", [
    "Je <strong>décompose</strong> un animal en formes simples, puis je les <strong>assemble</strong> et je les <strong>groupe</strong>.",
    "La forme raconte le rôle du personnage (taille, posture, détail).",
    "La <strong>clé</strong> gravée sous le socle relie l'objet à ma base de données.",
    "Avant d'imprimer : socle à plat, rien dans le vide, petite taille, fichier STL.",
  ])}
{exercices(
    associer("Quelle forme de base ?", ["Sphère", "Cylindre", "Cône", "Boîte"], [
        ("Le corps rond du mouton", "Sphère"), ("Une patte", "Cylindre"), ("Une oreille de cochon", "Cône"), ("Une aile du moulin", "Boîte")]),
    qcm("Pourquoi graver « P1 » sous le socle de Napoléon ?", ["Pour faire joli", "Pour relier le pion à sa ligne dans la table Personnage", "Parce que l'imprimante l'exige"], 1, "La clé relie l'objet physique à la base, comme une clé étrangère relie deux tables."),
    vraifaux("Vrai ou faux ?", [
        ("Tous les moutons peuvent venir du même modèle copié.", True, "Et c'est même un message : ils répètent tous la même chose."),
        ("Un pion de 12 cm est un bon choix pour un plateau.", False, "Trop long à imprimer et trop grand : 45 mm maximum."),
        ("Une forme en mode « Trou » enlève de la matière.", True, "C'est ainsi qu'on grave la clé."),
    ]),
  )}
{ex_cahier("Mon personnage en 3D", [
    "Choisis un personnage de ta base et écris le <strong>détail de forme</strong> qui racontera son rôle.",
    "Dessine-le à main levée en <strong>formes simples</strong>, avec les cotes principales.",
    "Modélise-le dans Tinkercad, grave sa clé, et fais <strong>deux captures</strong> (vue de face, dessous du socle) pour ton portfolio.",
    "Vérifie la liste d'impression et envoie le STL à ton professeur ; note ce que tu as changé et pourquoi (critère C iii).",
  ])}
{plus_loin(
    ("Un support de téléphone « grange »", "<p>Pour le jeu sur plusieurs appareils, modélise un support de téléphone en forme de grange rouge : le téléphone-manette tient debout sur la table.</p>"),
    ("FreeCAD pour aller plus loin", "<p>Pour un moulin plus précis (engrenage, cliquet qui fait « clic » à chaque thème), passe sur FreeCAD : on y travaille avec des esquisses cotées.</p>"),
  )}
{bilan([
    "décomposer un animal en formes simples et le modéliser ;",
    "faire raconter le rôle d'un personnage par sa forme ;",
    "relier un objet à ma base de données par sa clé ;",
    "préparer un modèle pour l'impression 3D."
  ], "un objet aussi peut porter des données : la clé gravée relie le pion à la base.")}
'''
chapitre(11, "11-animaux-3d.html", "Les animaux en 3D", "Les animaux de la ferme <span>en 3D</span>", "environ 2 h", contenu,
         style=".pion{margin:0;max-width:820px}.pion svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.pion figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}")
