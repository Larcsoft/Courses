"""Chapitre 1 · Propagande d'hier, fausses informations d'aujourd'hui.  Depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/ch1.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import *

PROCEDES = tableau(["Procédé", "Dans le roman", "Aujourd'hui"], [
    ["🔁 <strong>Répéter</strong> un slogan", "Les moutons bêlent « Quatre pattes, oui ! Deux pattes, non ! » pour couvrir les débats.", "Le même message copié des milliers de fois par des faux comptes."],
    ["✏️ <strong>Réécrire</strong> le passé", "Brille-Babil modifie la nuit les règles du mur de la grange (document 1).", "Une photo ou une citation retouchée, une vidéo coupée pour changer son sens."],
    ["🎯 Désigner un <strong>bouc émissaire</strong>", "Tout ce qui va mal est la faute de Boule de Neige, chassé de la ferme.", "Accuser un groupe entier d'être responsable d'un problème."],
    ["📊 Noyer sous les <strong>chiffres</strong>", "Brille-Babil lit des listes de chiffres qui prouvent que tout va mieux.", "Un « chiffre choc » sans source, ou un graphique trompeur."],
    ["😨 Faire <strong>peur</strong>", "« Voulez-vous que Jones revienne ? » fait taire toute critique.", "Un titre alarmant qui pousse à partager avant de vérifier."],
])

INDICES = tableau(["Où regarder", "Indice possible d'une image générée ou retouchée"], [
    ["✋ Mains, dents, oreilles", "doigts en trop ou fondus, bijoux qui se mélangent à la peau"],
    ["🔤 Textes dans l'image", "lettres déformées, panneaux qui ne veulent rien dire"],
    ["💡 Lumière et ombres", "ombres dans des sens différents, reflets impossibles"],
    ["🧱 Arrière-plan", "objets qui fondent, lignes droites qui ondulent, foule « copiée-collée »"],
    ["✨ Aspect général", "peau trop lisse, tout est parfait, style « trop beau pour être vrai »"],
])

contenu = f'''
{section("commencer", "Pour commencer", "Pour commencer", "💬", "Qui a changé le mur de la grange ?", f"""
    <p class="lead">Dans l'activité conceptuelle, tu as vu que les règles du mur de la grange changent pendant la nuit, et que Brille-Babil « modifie le passé à son avantage ». Orwell écrit en 1945, mais le dessin de Bonil (2017) montre le même danger sur les réseaux sociaux.</p>
    <p class="consigne large"><strong>Ton quiz devra aider des élèves à comprendre ce message.</strong> Pour écrire de bonnes questions, il faut d'abord savoir reconnaître une information manipulée, dans le roman et aujourd'hui.</p>""")}
{section("essentiel", "L'essentiel", "L'essentiel", "💡", "Propagande, fausse information, contenu généré", mode_emploi([
    ("La propagande", "Un message organisé pour faire penser ou agir les gens dans un sens, au profit de celui qui le diffuse."),
    ("Une fausse information", "Une information fausse ou trompeuse, partagée volontairement ou par erreur."),
    ("Un contenu généré par IA", "Un texte, une image, une voix ou une vidéo fabriqués par un programme, qui peuvent imiter le réel."),
    ("Mon réflexe", "Avant de croire ou de partager : qui ? quand ? d'où ? une autre source le confirme-t-elle ?"),
  ]))}
{section("procedes", "Les procédés", "", "", "1 · Les procédés de propagande, d'hier à aujourd'hui", PROCEDES, niveau=2)}
{section("indices", "Repérer l'IA", "", "", "2 · Repérer une image générée par IA", INDICES + """
    <p class="prose">⚠️ Ces indices <strong>disparaissent</strong> à mesure que les outils progressent. Une image sans défaut n'est donc pas une preuve. Ce qui marche toujours, c'est la <strong>méthode</strong> ci-dessous.</p>""", niveau=2)}
{section("methode", "La méthode", "", "", "3 · La méthode en 5 questions", mode_emploi([
    ("Qui publie ?", "Un compte connu, un média, un inconnu ? Depuis quand le compte existe-t-il ?"),
    ("Quand et où ?", "La date et le lieu correspondent-ils à ce qui est montré ?"),
    ("D'où vient l'image ?", "Une recherche d'image inversée retrouve la première publication."),
    ("Qui d'autre le dit ?", "Deux sources sérieuses et indépendantes confirment-elles ?"),
    ("Que me fait-il ressentir ?", "Colère ou peur très fortes : c'est le moment de ralentir."),
  ]), niveau=2)}
{cahier("Propagande et fausses informations", [
    "La <strong>propagande</strong> : un message organisé pour faire penser ou agir dans un sens.",
    "Cinq procédés : <strong>répéter, réécrire le passé, accuser un bouc émissaire, noyer sous les chiffres, faire peur</strong>.",
    "Une image générée par IA peut avoir des défauts (mains, textes, ombres), mais <strong>l'absence de défaut ne prouve rien</strong>.",
    "Ma méthode : <strong>qui ? quand et où ? d'où vient l'image ? qui d'autre le dit ? que me fait-il ressentir ?</strong>",
  ])}
{exercices(
    associer("Quel procédé de propagande ?", ["Répéter", "Réécrire le passé", "Bouc émissaire", "Faire peur"], [
        ("« Quatre pattes, oui ! Deux pattes, non ! »", "Répéter"),
        ("« Aucun animal ne dormira dans un lit… avec des draps »", "Réécrire le passé"),
        ("« C'est encore la faute de Boule de Neige ! »", "Bouc émissaire"),
        ("« Voulez-vous que Jones revienne ? »", "Faire peur")]),
    vraifaux("Vrai ou faux ?", [
        ("Une image sans aucun défaut est forcément une vraie photo.", False, "Les outils récents produisent des images sans défaut visible : il faut vérifier la source."),
        ("Une recherche d'image inversée peut retrouver la première publication d'une image.", True, "C'est l'un des meilleurs réflexes."),
        ("Une information partagée par beaucoup de monde est forcément vraie.", False, "La répétition est justement un procédé de propagande."),
        ("Un message qui me met très en colère mérite d'être vérifié avant d'être partagé.", True, "Les émotions fortes poussent à partager sans réfléchir.")]),
    qcm("Dans le roman, qui est le « maître de la propagande » ?", ["Malabar", "Brille-Babil", "Sage l'Ancien"], 1, "Brille-Babil, porte-parole de Napoléon, convainc chaque animal et modifie les lois la nuit."),
    ordre("Remets la méthode dans un ordre logique.", ["Qui publie ?", "Quand et où ?", "D'où vient l'image ?", "Qui d'autre le dit ?"], "On part de la source, puis on remonte à l'origine et on croise."),
  )}
{ex_cahier("Trois questions pour mon futur quiz", [
    "Choisis <strong>deux procédés</strong> du tableau.",
    "Pour chacun, écris une question de quiz qui relie <strong>le roman</strong> et <strong>aujourd'hui</strong>, avec la bonne réponse et deux mauvaises réponses crédibles.",
    "Écris une troisième question « <strong>Vrai ou manipulé ?</strong> » à partir d'un exemple inventé de publication sur un réseau social.",
    "Note pour chaque question la <strong>source</strong> qui permet de vérifier la bonne réponse. Ces questions entreront dans ta base de données au chapitre 4.",
  ])}
{plus_loin(
    ("Des jeux qui entraînent contre les fausses informations", "<p>Des chercheurs ont créé des jeux où le joueur fabrique lui-même de fausses informations, pour apprendre à reconnaître leurs ficelles. C'est le principe du « vaccin » : on s'entraîne sur une petite dose. Ton quiz peut s'en inspirer.</p>"),
    ("Le slogan final", "<p>À la fin du roman, il ne reste qu'une règle sur le mur : « Tous les animaux sont égaux, mais certains sont plus égaux que d'autres. » Explique en une phrase pourquoi cette règle se contredit elle-même.</p>"),
  )}
{bilan([
    "définir la propagande et une fausse information ;",
    "reconnaître cinq procédés de propagande dans le roman et aujourd'hui ;",
    "citer des indices d'une image générée par IA, et leurs limites ;",
    "appliquer la méthode en 5 questions avant de partager."
  ], "un contenu peut sembler parfait et être faux : je vérifie la source, pas seulement l'apparence.")}
'''
chapitre(1, "01-propagande.html", "Propagande et fausses informations", "Propagande d'hier, <span>fausses informations</span> d'aujourd'hui", "environ 1 h", contenu)
