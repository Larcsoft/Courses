"""Chapitre 7 · Interfaces : ordinateur et téléphone (UI).  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch7.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

SCHEMA = '''<figure class="ecrans"><svg viewBox="0 0 900 380" role="img" aria-label="À gauche, un écran d'ordinateur large : question en haut, trois réponses côte à côte, score à droite. À droite, un téléphone vertical : question en haut, trois gros boutons empilés en bas dans la zone du pouce." font-family="Roboto, sans-serif">
<rect x="20" y="20" width="520" height="320" rx="14" fill="#fff" stroke="#204394" stroke-width="3"/><rect x="230" y="340" width="100" height="24" fill="#204394"/>
<rect x="40" y="40" width="480" height="34" rx="6" fill="#204394"/><text x="56" y="63" fill="#fff" font-size="15" font-weight="700">La Ferme des animaux · Quiz</text><text x="420" y="63" fill="#fff" font-size="14">Score 7 · ❤❤❤</text>
<text x="280" y="125" text-anchor="middle" font-size="18" font-weight="700">Qui modifie les règles du mur ?</text>
<g font-size="15"><rect x="50" y="170" width="140" height="56" rx="8" fill="#EEF3FB" stroke="#204394"/><text x="120" y="203" text-anchor="middle">Malabar</text>
<rect x="210" y="170" width="140" height="56" rx="8" fill="#EEF3FB" stroke="#204394"/><text x="280" y="203" text-anchor="middle">Brille-Babil</text>
<rect x="370" y="170" width="140" height="56" rx="8" fill="#EEF3FB" stroke="#204394"/><text x="440" y="203" text-anchor="middle">Moïse</text></g>
<text x="280" y="290" text-anchor="middle" font-size="13" fill="#555">souris · survol · clavier (touches 1, 2, 3)</text>
<rect x="640" y="20" width="200" height="350" rx="26" fill="#fff" stroke="#204394" stroke-width="3"/>
<rect x="650" y="190" width="180" height="170" rx="10" fill="#E5F4EA"/><text x="740" y="352" text-anchor="middle" font-size="11" fill="#1E7F46">zone du pouce</text>
<text x="740" y="60" text-anchor="middle" font-size="12">Score 7 · ❤❤❤</text>
<text x="740" y="100" text-anchor="middle" font-size="15" font-weight="700">Qui modifie</text><text x="740" y="120" text-anchor="middle" font-size="15" font-weight="700">les règles du mur ?</text>
<g font-size="15"><rect x="660" y="200" width="160" height="40" rx="8" fill="#204394"/><text x="740" y="226" text-anchor="middle" fill="#fff">Malabar</text>
<rect x="660" y="248" width="160" height="40" rx="8" fill="#204394"/><text x="740" y="274" text-anchor="middle" fill="#fff">Brille-Babil</text>
<rect x="660" y="296" width="160" height="40" rx="8" fill="#204394"/><text x="740" y="322" text-anchor="middle" fill="#fff">Moïse</text></g>
</svg><figcaption>Le même écran de quiz, sur ordinateur et sur téléphone.</figcaption></figure>'''

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Le même quiz, deux écrans", f"""
    <p class="lead">Sur ordinateur, on a une souris précise, un grand écran horizontal et un clavier. Sur téléphone, on a un pouce, un petit écran vertical, et souvent une seule main libre. L'<strong>interface</strong> (UI, pour <em>user interface</em>) doit s'adapter.</p>
    {SCHEMA}""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "5 règles d'une bonne interface", mode_emploi([
    ("Une chose importante à la fois", "La question est ce qu'on voit en premier : la plus grande, en haut."),
    ("Des cibles faciles à toucher", "Sur téléphone, un bouton fait au moins 48 pixels de côté (environ 1 cm), avec de l'espace autour."),
    ("Lisible", "Texte assez grand, contraste fort entre texte et fond, 2 polices au maximum."),
    ("Cohérente", "Les mêmes couleurs veulent toujours dire la même chose (vert = juste)."),
    ("Qui répond", "Chaque action a une réponse visible : le bouton change, un son, une explication."),
  ]))}
{section("comparer", "Ordinateur ou téléphone", "", "", "1 · Ordinateur ou téléphone : ce qui change", tableau(["", "🖥️ Ordinateur", "📱 Téléphone"], [
    ["Écran", "large, horizontal", "petit, vertical"],
    ["Pointer", "souris précise, survol possible", "doigt, pas de survol"],
    ["Boutons", "peuvent être côte à côte", "empilés, en bas, dans la zone du pouce"],
    ["Menu", "visible en haut ou sur le côté", "barre en bas, ou caché derrière ☰"],
    ["Raccourcis", "clavier (1, 2, 3, Entrée)", "gestes (glisser, toucher)"],
    ["Situation", "assis, en classe", "debout, en récréation, une main"],
  ]), niveau=2)}
{section("ferme", "Le style de mon quiz", "", "", "2 · Un style qui parle du roman", """
    <p>L'interface peut aussi <strong>raconter</strong> : les couleurs du mur de la grange (rouge, blanc), une police qui rappelle la peinture du mur pour les titres, un pictogramme d'animal pour chaque thème. Mais la <strong>lisibilité</strong> passe toujours avant la décoration.</p>
    <p class="prose">♿ Pense aux joueurs qui voient mal les couleurs : une bonne réponse est en vert <strong>et</strong> marquée ✓.</p>""", niveau=2)}
{section("maquette", "Maquetter", "", "", "3 · Maquetter un écran", mode_emploi([
    ("Lister les écrans", "Accueil, question, réponse expliquée, fin de partie, classement."),
    ("Dessiner en fil de fer", "Des rectangles gris et des mots, sans couleur : on place d'abord."),
    ("Annoter", "Taille des boutons, couleurs, ce qui se passe quand on touche."),
    ("Vérifier sur le vrai format", "Dessine le téléphone à taille réelle : ton pouce atteint-il les boutons ?"),
  ]), niveau=2)}
{cahier("Interfaces", [
    "L'<strong>UI</strong> est ce que le joueur voit et touche ; elle s'adapte à l'appareil.",
    "Ordinateur : écran large, souris, clavier. Téléphone : écran vertical, pouce, <strong>boutons en bas</strong> et d'au moins <strong>48 px</strong>.",
    "5 règles : <strong>une chose importante à la fois, cibles faciles, lisible, cohérente, qui répond</strong>.",
    "On maquette d'abord en <strong>fil de fer</strong>, puis on annote.",
  ])}
{exercices(
    associer("Ordinateur ou téléphone ?", ["Ordinateur", "Téléphone"], [
        ("Un menu qui s'ouvre au survol de la souris", "Ordinateur"), ("Trois gros boutons empilés en bas de l'écran", "Téléphone"),
        ("Répondre avec les touches 1, 2, 3", "Ordinateur"), ("Glisser pour passer à la question suivante", "Téléphone")]),
    qcm("Sur téléphone, où placer les boutons de réponse ?", ["En haut, près du titre", "En bas, dans la zone du pouce", "Tout petits, pour gagner de la place"], 1, "Le pouce atteint facilement le bas de l'écran."),
    vraifaux("Vrai ou faux ?", [
        ("La couleur seule suffit pour dire qu'une réponse est juste.", False, "Ajoute un signe (✓) pour les personnes qui distinguent mal les couleurs."),
        ("Une maquette en fil de fer n'a pas de couleurs.", True, "On place d'abord, on décore ensuite."),
        ("Sur téléphone, on peut compter sur le survol.", False, "Il n'y a pas de souris : pas de survol."),
    ]),
  )}
{ex_cahier("Mes écrans", [
    "Liste les écrans de ton jeu (au moins 4).",
    "Dessine en fil de fer l'écran « question » <strong>deux fois</strong> : version ordinateur et version téléphone.",
    "Annote : taille des boutons, couleurs, ce qui se passe au toucher.",
    "Vérifie chaque maquette avec les <strong>5 règles</strong> et corrige ce qui ne va pas.",
  ])}
{plus_loin(
    ("Un jeu sur deux appareils", "<p>Et si l'ordinateur affichait la question en grand pour toute la classe, pendant que chaque joueur répond sur son téléphone ? Chaque appareil a alors <strong>son</strong> interface. Le chapitre 10 montre comment les relier.</p>"),
  )}
{bilan([
    "dire ce qui change entre une interface d'ordinateur et de téléphone ;",
    "appliquer les 5 règles d'une bonne interface ;",
    "maquetter un écran en fil de fer et l'annoter."
  ], "une interface réussie se fait oublier : le joueur pense au roman, pas aux boutons.")}
'''
chapitre(7, "07-interfaces.html", "Interfaces", "Interfaces : <span>ordinateur et téléphone</span>", "environ 1 h", contenu,
         style=".ecrans{margin:0;max-width:920px}.ecrans svg{width:100%;height:auto;background:#fff;border-radius:12px;box-shadow:var(--ombre)}.ecrans figcaption{font-size:.9rem;color:var(--muted);margin-top:6px}")
