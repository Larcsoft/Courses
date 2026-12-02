"""Chapitre 8 · Le cahier des charges et les idées de conception (critère B).  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch8.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

CDC = tableau(["Catégorie", "Exemple de contrainte vérifiable", "D'où elle vient"], [
    ["👥 Public", "Aucun énoncé ne dépasse 20 mots.", "user story « élève qui n'aime pas lire »"],
    ["📖 Contenu", "Au moins 12 questions sur 3 thèmes, chacune avec une source vérifiée.", "chapitres 1 et 4"],
    ["🗄️ Données", "Toutes les questions viennent de ma base (aucune écrite dans le programme).", "chapitres 3 et 4"],
    ["🎮 Règles", "Une partie dure moins de 5 minutes.", "prototype papier, chapitre 6"],
    ["📱 Interface", "Les boutons font au moins 48 px et sont en bas de l'écran.", "chapitre 7"],
    ["💡 Message", "Chaque réponse affiche ce que représente le personnage.", "énoncé de projet"],
    ["🔒 Sécurité", "Le classement n'affiche que des pseudos.", "base en ligne, chapitre 10"],
])

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Une liste qu'on peut vérifier", f"""
    <p class="lead">Ta tâche finale comporte un <strong>cahier des charges</strong>. C'est la liste de ce que ton jeu doit faire et respecter, écrite <strong>avant</strong> de le fabriquer. À la fin, tu reprendras chaque ligne pour dire « oui, c'est respecté » ou « non » (critère D).</p>""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Du cahier des charges au choix", mode_emploi([
    ("La fonction principale", "Une phrase : « Mon jeu doit permettre à [public] de comprendre [message] en [jouant comment]. »"),
    ("Les contraintes", "Une par catégorie, toujours vérifiable par oui ou non."),
    ("Les idées", "Au moins trois idées vraiment différentes, compréhensibles par quelqu'un d'autre."),
    ("Le choix justifié", "Je compare les idées au cahier des charges et j'explique mon choix."),
  ]))}
{section("cdc", "Le cahier des charges", "", "", "1 · Le cahier des charges (B i)", CDC + '<p class="prose">Une contrainte <strong>vérifiable</strong> : « moins de 5 minutes » ✅. Une contrainte <strong>non vérifiable</strong> : « amusant » ❌ (mais « 4 testeurs sur 5 veulent rejouer » ✅).</p>', niveau=2)}
{section("idees", "Les idées", "", "", "2 · Trois idées vraiment différentes (B ii)", tableau(["Idée", "Support", "Mécaniques", "Interface"], [
    ["A · Le mur qui change", "téléphone", "répondre + vies", "les règles du mur s'effacent à chaque erreur"],
    ["B · La course au moulin", "plateau + cartes Access", "dé + avancer + répondre", "plateau imprimé, pions des animaux en 3D"],
    ["C · Le grand écran de la ferme", "ordinateur + téléphones", "répondre vite + affronter", "la question au tableau, les réponses sur les téléphones"],
  ]) + '<p class="prose">Chaque idée est présentée par un <strong>croquis annoté</strong> et une phrase. Quelqu\'un d\'autre doit pouvoir la comprendre sans toi.</p>', niveau=2)}
{section("choix", "Le choix justifié", "", "", "3 · Choisir et justifier (B iii)", tableau(["Contrainte", "Idée A", "Idée B", "Idée C"], [
    ["Partie &lt; 5 min", "✅", "❌ (15 min)", "✅"],
    ["Questions venant de la base", "✅", "✅ (cartes)", "✅"],
    ["Réponse expliquée", "✅", "⚠️ au verso", "✅"],
    ["Faisable en 6 h", "✅", "✅", "⚠️ deux appareils"],
  ]) + '<div class="consigne large"><p><strong>Exemple :</strong> « Je choisis l\'idée A : elle respecte toutes mes contraintes. L\'idée C plaisait plus aux testeurs, mais relier deux appareils risque de dépasser le temps : je la garde comme amélioration. »</p></div>', niveau=2)}
{cahier("Le cahier des charges", [
    "Fonction principale : <strong>« Mon jeu doit permettre à … de comprendre … en … »</strong>.",
    "Une contrainte par catégorie : <strong>public, contenu, données, règles, interface, message, sécurité</strong>.",
    "Une contrainte se vérifie par <strong>oui ou non</strong>.",
    "Trois idées <strong>différentes</strong>, un tableau de comparaison, un choix <strong>justifié</strong> par le cahier des charges.",
  ])}
{exercices(
    vraifaux("Contrainte vérifiable ?", [
        ("Le jeu est beau.", False, "Impossible à vérifier par oui ou non."),
        ("Chaque partie compte 10 questions.", True, "On compte : oui ou non."),
        ("Le classement n'affiche que des pseudos.", True, "On regarde l'écran : oui ou non."),
        ("Les joueurs apprennent beaucoup.", False, "À préciser : « 4 joueurs sur 5 trouvent qui représente Staline après une partie »."),
    ]),
    associer("Quelle catégorie ?", ["Public", "Données", "Interface", "Sécurité"], [
        ("Les énoncés font moins de 20 mots", "Public"), ("Les questions viennent de la table Question", "Données"),
        ("Les boutons sont dans la zone du pouce", "Interface"), ("Aucun vrai nom n'est enregistré", "Sécurité")]),
    qcm("Quelle est la meilleure justification d'un choix ?", ["Je la préfère.", "Elle respecte 4 contraintes sur 4 de mon cahier des charges, contre 2 pour les autres.", "C'est la plus facile."], 1, "On justifie par le cahier des charges."),
  )}
{ex_cahier("Mon cahier des charges et mes idées", [
    "Écris ta <strong>fonction principale</strong>.",
    "Écris <strong>7 contraintes vérifiables</strong>, une par catégorie, en reliant chacune à ta recherche (user stories, tests du prototype).",
    "Dessine <strong>3 idées</strong> différentes, avec croquis annotés.",
    "Fais le tableau de comparaison et rédige ton <strong>choix justifié</strong>, avec ses limites.",
  ])}
{plus_loin(
    ("Les contraintes de l'école", "<p>Ajoute les contraintes de fabrication : temps disponible, outils de l'école (Access, Thunkable, Python, imprimante 3D), images libres de droits. Une idée géniale mais impossible à réaliser dans le temps n'est pas un bon choix.</p>"),
  )}
{bilan([
    "écrire une fonction principale et des contraintes vérifiables ;",
    "présenter trois idées différentes et compréhensibles ;",
    "choisir une idée et la justifier par le cahier des charges."
  ], "le cahier des charges est écrit avant, et il sert de juge à la fin.")}
'''
chapitre(8, "08-cahier-des-charges.html", "Le cahier des charges", "Le cahier des charges et <span>les idées</span>", "environ 2 h", contenu)
