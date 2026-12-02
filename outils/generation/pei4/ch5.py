"""Chapitre 5 · La recherche et les user stories (critère A).  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch5.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

STORIES = tableau(["En tant que…", "je veux…", "afin de…", "Je saurai que c'est réussi si…"], [
    ["élève qui n'a pas lu l'histoire de la révolution russe", "voir qui représente qui après ma réponse", "comprendre que le roman parle de vrais événements", "chaque réponse affiche une explication de 2 lignes maximum"],
    ["élève pressé", "jouer une partie en moins de 5 minutes", "pouvoir jouer pendant la pause", "une partie compte 10 questions au plus"],
    ["élève qui n'aime pas lire", "des questions courtes avec des images", "ne pas décrocher", "aucun énoncé ne dépasse 20 mots"],
    ["membre du club lecture", "comparer mon score à celui des autres", "avoir envie de rejouer", "un classement des 5 meilleurs pseudos s'affiche"],
])

PLAN = tableau(["Ma question", "Pourquoi (partie du quiz)", "Où chercher ?", "Ce que j'ai trouvé + source"],
               [["…", "…", "…", "…"]] * 3, classe="journal plan-vide")

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Pour qui fais-tu ce quiz ?", f"""
    <p class="lead">Ta tâche finale : <strong>un cahier des charges et un quiz en lien avec <em>La Ferme des animaux</em></strong>. À la fin de l'activité conceptuelle (projet 4.1), tu as listé trois difficultés qu'un élève de ton âge peut rencontrer pour comprendre le message du roman, et tu en as choisi une : c'est ton <strong>problème</strong>.</p>
    <p class="consigne large"><strong>Que dois-je savoir sur mon public et sur les quiz pour que mon jeu l'aide vraiment à comprendre ?</strong></p>""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "De la difficulté à l'énoncé de projet", mode_emploi([
    ("Mon problème précis", "Quelle difficulté ? Pour qui ? Dans quelle situation ?"),
    ("Mon plan de recherche", "Des questions classées par priorité, des sources primaires (enquête) et secondaires (documents)."),
    ("Mes user stories", "Les besoins de mon public, écrits de son point de vue."),
    ("Mon énoncé de projet", "Ce que je vais créer, pour qui, pourquoi, et ce que ma recherche m'a appris."),
  ]))}
{section("probleme", "Un problème précis", "", "", "1 · Un problème précis (A i)", tableau(["Trop vague", "Précis"], [
    ["Le roman est difficile.", "Les élèves de 4e du club lecture ne savent pas que Napoléon représente Staline : ils lisent une simple histoire d'animaux."],
    ["Les élèves ne lisent pas.", "Les élèves qui n'ont lu que le résumé ne repèrent pas les procédés de propagande de Brille-Babil."],
  ]) + '<p class="prose">Ton problème dit <strong>quelle difficulté</strong>, <strong>pour qui</strong>, et pourquoi un <strong>quiz</strong> peut aider. Justifie-le avec un fait (une réponse d\'enquête, une observation).</p>', niveau=2)}
{section("recherche", "Primaire et secondaire", "", "", "2 · Recherche primaire et secondaire (A ii)", tableau(["Type", "Ce que c'est", "Exemples pour ton quiz"], [
    ["🗣️ <strong>Primaire</strong>", "des informations que tu obtiens toi-même", "petite enquête auprès de 5 élèves ; observer un camarade jouer à un quiz ; interroger le professeur de français"],
    ["📚 <strong>Secondaire</strong>", "des informations que d'autres ont déjà publiées", "fiche de lecture (source 1 de l'activité conceptuelle) ; articles sur la révolution russe ; analyse d'un quiz connu"],
  ]) + f"""
    <p>Classe tes questions par <strong>priorité</strong> (1 = indispensable) : sans la réponse, peux-tu quand même commencer ton quiz ?</p>
    {PLAN}""", niveau=2)}
{section("analyse", "Analyser un quiz", "", "", "3 · Analyser un quiz qui existe", mode_emploi([
    ("Le public", "À qui s'adresse-t-il ? Comment le sait-on ?"),
    ("La mécanique", "Comment on répond, comment on gagne des points, le temps, les vies."),
    ("L'interface", "Ce qui est visible tout de suite, la taille des boutons, les couleurs."),
    ("Ce que je garde, ce que j'évite", "Deux idées à reprendre, une erreur à ne pas faire."),
  ]), niveau=2)}
{section("user-stories", "Les user stories", "", "", "4 · Les user stories : les besoins vus par le joueur", f"""
    <p>Une <strong>user story</strong> (récit utilisateur) décrit un besoin en une phrase, du point de vue de celui qui jouera : <strong>« En tant que… je veux… afin de… »</strong>. On ajoute un <strong>critère d'acceptation</strong> : comment saura-t-on que le besoin est satisfait ?</p>
    {STORIES}
    <p class="prose">💡 Chaque user story vient de ta recherche (une réponse d'enquête, une observation). Les critères d'acceptation deviendront des lignes de ton <strong>cahier des charges</strong> (chapitre 8) et de tes <strong>tests</strong> (critère D).</p>""", niveau=2)}
{section("enonce", "L'énoncé de projet", "", "", "5 · L'énoncé de projet (A iii)", """
    <div class="consigne large"><p><strong>Exemple :</strong> « Je vais créer un quiz sur téléphone pour les élèves de 4e du club lecture, qui ne voient pas que le roman parle de la révolution russe. Mon enquête montre que 4 élèves sur 5 ne connaissent pas Staline. Chaque réponse affichera qui représente qui, en moins de 5 minutes de jeu. Les questions viendront de ma base de données. »</p></div>""", niveau=2)}
{cahier("La recherche et les user stories", [
    "Un problème précis dit <strong>quelle difficulté</strong>, <strong>pour qui</strong>, et pourquoi un quiz peut aider.",
    "Recherche <strong>primaire</strong> (je l'obtiens moi-même) et <strong>secondaire</strong> (déjà publiée), classée par priorité.",
    "User story : <strong>En tant que… je veux… afin de…</strong> + un critère d'acceptation vérifiable.",
    "L'énoncé de projet résume <strong>quoi, pour qui, pourquoi</strong> et ce que ma recherche a montré.",
  ])}
{exercices(
    associer("Primaire ou secondaire ?", ["Primaire", "Secondaire"], [
        ("Interroger 5 élèves du club lecture", "Primaire"), ("Lire une fiche de lecture en ligne", "Secondaire"),
        ("Observer un camarade jouer à mon prototype", "Primaire"), ("Lire un article sur Staline", "Secondaire")]),
    qcm("Quelle user story est bien écrite ?", ["Le quiz doit être bien", "En tant qu'élève pressé, je veux une partie de 5 minutes maximum afin de jouer pendant la pause", "Je veux faire un quiz sur Access"], 1, "Qui, quoi, pourquoi : et on peut le vérifier."),
    vraifaux("Vrai ou faux ?", [
        ("« Le quiz doit être joli » est un bon critère d'acceptation.", False, "Ce n'est pas vérifiable par oui ou non."),
        ("Une user story s'écrit du point de vue du joueur.", True, "« En tant que… » : c'est lui qui parle."),
        ("Les critères d'acceptation servent aussi à tester le jeu.", True, "Ils deviennent des tests au critère D."),
    ]),
    ordre("Remets la démarche dans l'ordre.", ["Préciser le problème", "Faire le plan de recherche", "Écrire les user stories", "Rédiger l'énoncé de projet"]),
  )}
{ex_cahier("Ma recherche", [
    "Écris ton problème précis et justifie-le par un fait (A i).",
    "Remplis ton plan de recherche : au moins <strong>6 questions</strong> classées par priorité, dont 2 primaires (A ii).",
    "Analyse un quiz qui existe avec les 4 rubriques.",
    "Écris <strong>4 user stories</strong> avec leur critère d'acceptation, puis ton <strong>énoncé de projet</strong> (A iii).",
  ])}
{plus_loin(
    ("Le persona", "<p>Invente un joueur type à partir de ton enquête : un prénom, un âge, ce qu'il sait du roman, ce qui l'ennuie. Toutes tes user stories doivent l'aider, lui.</p>"),
  )}
{bilan([
    "écrire un problème précis et le justifier ;",
    "faire un plan de recherche primaire et secondaire classé par priorité ;",
    "écrire des user stories avec des critères d'acceptation ;",
    "rédiger un énoncé de projet."
  ], "un bon quiz part des besoins de son public, écrits de son point de vue.")}
'''
chapitre(5, "05-recherche.html", "La recherche et les user stories", "La recherche et les <span>user stories</span>", "environ 1 h 30", contenu,
         style="table.plan-vide td{height:2.4em;color:var(--muted)}")
