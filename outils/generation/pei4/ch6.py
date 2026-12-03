"""Chapitre 6 · Les règles du jeu : mécaniques et équilibre (prototype papier).  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch6.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

MECA = tableau(["Mécanique", "Ce que fait le joueur", "Idée pour La Ferme des animaux"], [
    ["❓ Répondre", "choisir parmi 3 réponses", "le cœur de ton quiz"],
    ["⏱️ Course contre la montre", "répondre avant la fin du temps", "10 secondes par question, bonus si on répond vite"],
    ["❤️ Vies", "perdre une vie à chaque erreur", "3 vies, comme les 3 règles du mur de la grange"],
    ["🎲 Hasard", "lancer un dé, tirer une carte", "le moulin tourne et choisit le thème"],
    ["🗺️ Avancer", "déplacer un pion sur un plateau", "traverser la ferme de la grange au moulin"],
    ["🃏 Collectionner", "gagner des cartes ou des badges", "réunir les 7 commandements"],
    ["⚔️ Affronter", "jouer contre un autre joueur", "les cochons contre les autres animaux"],
])

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Un quiz, ce n'est pas qu'une liste de questions", f"""
    <p class="lead">Dix questions à la suite, c'est un contrôle, pas un jeu. Ce qui donne envie de jouer, ce sont les <strong>règles</strong> : ce qu'on peut gagner, perdre, risquer. Aujourd'hui, tu inventes les règles de ton jeu et tu les <strong>testes sur papier</strong>, avant d'écrire une seule ligne de code.</p>
    <p class="consigne large">Ton jeu peut être un <strong>jeu de plateau</strong> (avec les cartes imprimées depuis Access) ou un <strong>jeu vidéo</strong>. Dans les deux cas, les règles se conçoivent de la même façon.</p>""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Les 4 ingrédients d'un jeu", mode_emploi([
    ("Un but", "Ce qu'il faut faire pour gagner : 20 points, arriver au moulin, garder une vie."),
    ("Des mécaniques", "Les actions du joueur : répondre, lancer, avancer, collectionner."),
    ("Des règles", "Ce qui est permis, interdit, et ce qui se passe après chaque action."),
    ("Un équilibre", "Ni trop facile, ni trop dur, ni trop long : on a envie de rejouer."),
  ]))}
{section("mecaniques", "Les mécaniques", "", "", "1 · Choisir ses mécaniques", MECA + '<p class="prose">Choisis <strong>2 ou 3 mécaniques</strong>, pas plus. Chacune doit servir ton but : faire comprendre le message du roman.</p>', niveau=2)}
{section("equilibre", "L'équilibre", "", "", "2 · Équilibrer le jeu", tableau(["Réglage", "Trop peu", "Trop", "Comment régler"], [
    ["Difficulté", "on s'ennuie", "on abandonne", "commencer facile, puis augmenter (niveaux 1, 2, 3 dans ta base)"],
    ["Hasard", "le meilleur gagne toujours", "les connaissances ne servent à rien", "le hasard choisit le thème, pas la victoire"],
    ["Durée", "pas le temps de comprendre", "on décroche", "une partie de 5 minutes environ"],
    ["Récompense", "aucune envie de continuer", "les points ne veulent plus rien dire", "+1 par bonne réponse, bonus de rapidité limité"],
  ]) + '<p class="prose">💡 Ta base de données sert l\'équilibre : un champ <strong>Niveau</strong> (1, 2, 3) dans la table Question permet de tirer d\'abord les questions faciles.</p>', niveau=2)}
{section("prototype", "Le prototype papier", "", "", "3 · Le prototype papier et le test", mode_emploi([
    ("Écrire les règles", "Une page maximum : but, matériel, déroulement d'un tour, fin de partie."),
    ("Fabriquer vite", "Cartes découpées, un dé, des jetons, ou des écrans dessinés sur papier."),
    ("Faire jouer", "Un autre groupe joue sans que tu expliques : seulement avec ta page de règles."),
    ("Noter et corriger", "Ce qui bloque, ce qui ennuie, ce qui fait rire. Tu changes une règle, tu rejoues."),
  ]), niveau=2)}
{cahier("Les règles du jeu", [
    "Un jeu = <strong>un but</strong>, <strong>des mécaniques</strong>, <strong>des règles</strong>, <strong>un équilibre</strong>.",
    "Je choisis <strong>2 ou 3 mécaniques</strong> qui servent le message du roman.",
    "L'équilibre se règle : difficulté progressive, hasard limité, durée courte, récompense juste.",
    "Je teste mes règles sur <strong>papier</strong> avant de programmer.",
  ])}
{exercices(
    associer("But, mécanique ou règle ?", ["But", "Mécanique", "Règle"], [
        ("Arriver le premier au moulin", "But"), ("Lancer le dé", "Mécanique"),
        ("Une mauvaise réponse fait reculer de 2 cases", "Règle"), ("Collectionner les 7 commandements", "But")]),
    qcm("Les joueurs abandonnent au bout de 2 minutes. Que changer d'abord ?", ["Ajouter des couleurs", "Rendre les premières questions plus faciles", "Ajouter 20 questions"], 1, "Une difficulté progressive garde les joueurs."),
    vraifaux("Vrai ou faux ?", [
        ("Plus il y a de mécaniques, meilleur est le jeu.", False, "2 ou 3 mécaniques bien choisies suffisent."),
        ("Un prototype papier peut se tester en 15 minutes.", True, "C'est son intérêt : on corrige vite, sans coder."),
        ("Pendant le test, j'explique les règles à voix haute.", False, "Les testeurs n'ont que ta page de règles, comme les vrais joueurs."),
    ]),
  )}
{ex_cahier("Mon prototype papier", [
    "Écris le <strong>but</strong> et choisis <strong>2 ou 3 mécaniques</strong> en expliquant comment elles servent le message du roman.",
    "Rédige ta <strong>page de règles</strong>.",
    "Fabrique le prototype et fais-le tester par un autre groupe ; note <strong>3 observations</strong>.",
    "Change au moins <strong>une règle</strong> et explique pourquoi (tu pourras le réutiliser en B et en D).",
  ])}
{plus_loin(
    ("La boucle de jeu", "<p>Tout jeu répète une boucle : <em>le jeu montre → le joueur agit → le jeu répond → on recommence</em>. Dessine celle de ton jeu : elle deviendra ton algorithme au chapitre 9.</p>"),
  )}
{bilan([
    "décrire un jeu par son but, ses mécaniques, ses règles et son équilibre ;",
    "choisir des mécaniques qui servent le message ;",
    "tester des règles avec un prototype papier et les améliorer."
  ], "on teste les règles sur papier avant de programmer : c'est moins cher de corriger une feuille qu'un programme.")}
'''
chapitre(6, "06-regles-du-jeu.html", "Les règles du jeu", "Les règles du jeu : <span>mécaniques et équilibre</span>", "environ 2 h", contenu)
