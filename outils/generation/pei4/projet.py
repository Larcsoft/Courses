"""Génère les pages Projet du PEI 4 (Héritage) : projet.html (accueil) + projet-a/b/c/d.html (une page par critère).
Lancer depuis fr/pei4/jeu-base-de-donnees : python3 ../../../outils/generation/pei4/projet.py
Structure calquée sur les projets U1&2 de l'enseignant (une page par critère, découpée par tâche, point d'arrêt en fin de critère).
Intitulés officiels repris du projet U1&2 PEI-4 « Sensibiliser en série » ; B.iv (guide de design, année 5), C.i et D.iii ajoutés (à vérifier par l'enseignant).
Le fil rouge (Séna et Komi, le jeu du tri) est volontairement dans un AUTRE contexte que le projet des élèves."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from projet_criteres import Unite, tableau, vf, organigramme, exemple_ouvert, plan_rempli, taches_du_plan

src = open("activite-conceptuelle.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

CH = {1:("01-propagande.html","Propagande"),2:("02-tableaux-croises.html","Tableaux croisés"),3:("03-merise.html","Merise"),
      4:("04-access.html","Access"),5:("05-recherche.html","Recherche"),6:("06-regles-du-jeu.html","Règles du jeu"),
      7:("07-interfaces.html","Interfaces"),8:("08-cahier-des-charges.html","Cahier des charges"),9:("09-boucle-de-jeu.html","Boucle de jeu"),
      10:("10-base-en-ligne.html","Base en ligne"),11:("11-animaux-3d.html","Animaux en 3D")}

PAGES = [("projet.html","","Le projet","la lettre, les étapes"),
         ("projet-a.html","A","Recherche et analyse","problème, recherches, énoncé"),
         ("projet-b.html","B","Développement des idées","cahier des charges, idées, choix"),
         ("projet-c.html","C","Création","plan, base, jeu"),
         ("projet-d.html","D","Évaluation","tests, réussite, club lecture")]

U = Unite(niveau=4, titre_unite="Héritage", deco='<span class="balise-deco" aria-hidden="true">▦</span>',
          css=["base.css","themes/atelier-graphique.css","exercices.css","menus.css","themes/atelier-web.css"],
          integre=integre, chapitres=CH, pages=PAGES, fil_nom="Exemple de Séna et Komi")

def ch(n): return f'<a class="hors-sites" href="{CH[n][0]}">chapitre {n}</a><span class="dans-sites">chapitre {n} · {CH[n][1]}</span>'

OFF = {
 "A.i":"Expliquer et justifier le besoin d'apporter une solution à un problème pour un client ou un public cible spécifique.",
 "A.ii":"Identifier et hiérarchiser les recherches primaires et secondaires nécessaires au développement d'une solution au problème.",
 "A.iii":"Analyser une gamme de produits existants servant d'inspiration pour trouver une solution au problème.",
 "A.iv":"Développer un énoncé de projet détaillé qui récapitule l'analyse des recherches pertinentes qu'ils ont menées.",
 "B.i":"Développer un cahier des charges énonçant clairement les critères de réussite établis pour la conception d'une solution.",
 "B.ii":"Développer un éventail d'idées de conception réalisables pouvant être correctement interprétées par d'autres personnes.",
 "B.iii":"Présenter la conception retenue et justifier leur choix.",
 "B.iv":"Développer des dessins ou des schémas de planification précis et détaillés, et résumer les modalités requises pour la création de la solution retenue.",
 "C.i":"Élaborer un plan logique qui décrit l'utilisation efficace du temps et des ressources, suffisamment détaillé pour que d'autres puissent le suivre pour créer la solution.",
 "C.ii":"Démontrer des compétences techniques excellentes lors de la réalisation de la solution.",
 "C.iii":"Suivre le plan afin de créer la solution, qui fonctionne comme prévu.",
 "D.i":"Élaborer des méthodes d'essai détaillées et pertinentes qui génèrent des données afin de mesurer l'efficacité de la solution.",
 "D.ii":"Évaluer de manière critique dans quelle mesure la solution est une réussite par rapport au cahier des charges.",
 "D.iii":"Expliquer comment la solution pourrait être améliorée.",
}
MOTS = {
 "A.i":"dire quelle difficulté les lecteurs ont avec le roman, qui exactement, et pourquoi un jeu peut les aider (avec un fait).",
 "A.ii":"faire mes recherches primaires et secondaires, avec leurs sources, et dire laquelle compte le plus.",
 "A.iii":"analyser deux quiz ou jeux qui existent et dire ce que je reprends et ce que j'évite.",
 "A.iv":"résumer mon jeu en un énoncé de projet, avec mes user stories.",
 "B.i":"écrire ce que mon jeu doit respecter : une fonction principale et des contraintes vérifiables.",
 "B.ii":"présenter trois idées de jeu vraiment différentes, testées sur papier, que d'autres comprennent sans moi.",
 "B.iii":"choisir une idée, la justifier avec mon cahier des charges, et la présenter avec un croquis annoté.",
 "B.iv":"dessiner l'organigramme de création de mon jeu (services, tâches, liens), puis le plan de ma base, les écrans et l'algorithme.",
 "C.i":"écrire mon plan d'action : reprendre mes services et mes tâches, puis ajouter qui, combien de temps et avec quoi.",
 "C.ii":"construire ma base dans Access et mon jeu avec soin.",
 "C.iii":"suivre mon plan, obtenir un jeu qui marche du début à la fin, et noter chaque changement avec sa raison.",
 "D.i":"prévoir des tests qui donnent des chiffres, tirés de mon cahier des charges.",
 "D.ii":"juger, avec mes chiffres, ce qui a réussi ou non, contrainte par contrainte, et expliquer pourquoi.",
 "D.iii":"proposer des améliorations précises, justifiées par mes tests.",
}

def T(code, titre, html, modele=None, piege=None, exemple=None):
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple)

# ---------------------------------------------------------------- accueil
accueil = dict(
 fichier="projet.html",
 h1="Le projet : <span>mon quiz</span>",
 lead="<strong>Ta mission :</strong> tu travailles dans une entreprise qui conçoit des jeux de connaissance et de sensibilisation. Tu crées <strong>un cahier des charges et un quiz</strong> sur <em>La Ferme des animaux</em>, qui s'appuie sur ta propre base de données, en suivant le cycle de design de A à D.",
 lettre="""<p class="de">De : la direction des projets de l'entreprise · À : l'équipe de design</p>
<p>Bonjour à toutes et à tous,</p>
<p>Le <strong>club lecture</strong> du collège nous a écrit : beaucoup d'élèves lisent <em>La Ferme des animaux</em> comme une simple histoire d'animaux. Ils ne voient pas que le roman parle du pouvoir, de la propagande et des mensonges, ni que ces mécanismes existent encore aujourd'hui, avec les fausses informations et les contenus fabriqués par l'IA.</p>
<p>Nous avons besoin d'un <strong>quiz ou d'un jeu</strong> qui fait comprendre le message du roman. Nos exigences :</p>
<ul>
<li>les questions viennent d'une <strong>base de données</strong> que vous concevez vous-mêmes : nous voulons pouvoir la réutiliser pour d'autres œuvres ;</li>
<li>chaque question a une <strong>source vérifiée</strong> ;</li>
<li>le jeu peut être un <strong>jeu vidéo</strong> (Access ou Thunkable ; Python en option) ou un <strong>jeu de plateau</strong> avec des cartes imprimées depuis la base ;</li>
<li><strong>aucune donnée personnelle</strong> : des pseudos seulement.</li>
</ul>
<p>À la fin, présentez au club lecture une proposition pour réutiliser votre quiz avec une œuvre togolaise ou africaine qui fait réfléchir sur la société. Merci pour votre travail !</p>""",
 defis='<p><strong>Énoncé de recherche :</strong> Les réalisations artistiques nous font réfléchir sur nos sociétés.</p>',
 cours=f"""<p>Les cours ne font pas partie du projet : ce sont tes outils. Tu t'en sers quand une tâche te le demande, et tu les cites dans ton portfolio.</p>
<ul>
<li><strong>Comprendre le roman et la propagande</strong> : {ch(1)}.</li>
<li><strong>Organiser des données</strong> : {ch(2)}, {ch(3)}, {ch(4)}.</li>
<li><strong>Chercher et écrire les besoins</strong> : {ch(5)}.</li>
<li><strong>Concevoir un jeu</strong> : {ch(6)}, {ch(7)}, {ch(8)}.</li>
<li><strong>Réaliser</strong> : {ch(9)}, {ch(10)}, {ch(11)}.</li>
</ul>""",
 etapes=[("projet-a.html","A","Recherche et analyse","Le problème et le public, mes recherches, deux quiz analysés, mon énoncé de projet."),
         ("projet-b.html","B","Développement des idées","Mon cahier des charges, trois idées testées sur papier, mon choix, mon organigramme de création et le plan de ma base."),
         ("projet-c.html","C","Création","Mon plan d'action, ma base dans Access, mon jeu, mon journal des modifications."),
         ("projet-d.html","D","Évaluation","Mes tests avec des joueurs, ma réussite, mes améliorations, ma proposition au club lecture.")],
 taches=[dict(code=k, officiel=OFF[k], mots=MOTS[k]) for k in OFF],
 evaluation="<p>Chaque élève est évalué <strong>seul</strong>, sur son propre portfolio, même si l'équipe partage certaines pièces du jeu. Chaque page se termine par un <strong>point d'arrêt</strong> : tu vérifies ta checklist avant de passer au critère suivant.</p>",
 portfolio="""<p>Ton <strong>portfolio électronique</strong> est un document de présentation avec <strong>une diapositive par aspect</strong>. Tu en remplis quelques-unes à chaque point d'arrêt. Ton enseignant te donne le <strong>modèle à copier</strong> et l'endroit où le déposer.</p>
<p>Ce site <strong>n'enregistre rien</strong> : les cases à cocher servent seulement à te guider. Ton vrai travail vit dans ton portfolio.</p>""",
 fil_rouge=("Séna et Komi et le jeu du tri", """<p>Pour t'aider, chaque tâche montre un exemple <strong>dans un autre contexte</strong> que le tien. Séna et Komi conçoivent un <strong>quiz sur le tri des déchets</strong> pour les élèves de CM2 de l'école primaire voisine, qui jettent tout dans la même poubelle à la cantine. Leur base contient les poubelles, les déchets et les questions ; leur jeu tourne sur la tablette de la classe, avec des cartes imprimées en secours.</p>
<p>Leur sujet n'est pas le tien : regarde <strong>comment</strong> ils font, puis fais-le avec <em>La Ferme des animaux</em>.</p>"""),
)

# ---------------------------------------------------------------- A
A = dict(fichier="projet-a.html", lettre="A", titre="Recherche et analyse", icone="🔎", etiquette="A. Recherche et analyse",
 intro="Avant d'inventer ton jeu, tu dois comprendre <strong>pour qui</strong> tu le fais et <strong>ce qui leur manque</strong>. Les quatre tâches s'enchaînent : chacune se sert de la précédente.",
 taches=[
  T("A.i","Le problème, le public, le besoin",
    f"""<p>Repars de ton projet 4.1 de l'activité conceptuelle. Écris ton problème en trois morceaux :</p>
<ol><li><strong>La difficulté</strong> : qu'est-ce que les lecteurs ne comprennent pas dans le roman ?</li>
<li><strong>Le public</strong> : qui exactement (âge, classe, club, habitudes) ? Un seul public, pas « tout le monde ».</li>
<li><strong>Le besoin, expliqué et justifié</strong> : pourquoi un jeu peut aider, et ce qui se passe si rien ne change. Appuie-toi sur <strong>un fait</strong> : une observation, une réponse d'élève, un chiffre.</li></ol>""",
    modele="<p>Les … (public) ne comprennent pas … (difficulté). Je l'ai constaté : … (fait). Ils ont besoin d'un jeu qui … C'est important, parce que si rien ne change, …</p>",
    exemple="<p>« Les élèves de CM2 de l'école voisine ne savent pas dans quelle poubelle jeter leurs déchets. À la cantine, j'ai compté 14 bouteilles en plastique sur 20 dans la poubelle des restes. Ils ont besoin d'un jeu court qui leur apprend le bon geste. Si rien ne change, le compost de l'école reste inutilisable. »</p>"),
  T("A.ii","Mon plan de recherche",
    f"""<p>Une recherche <strong>primaire</strong>, tu l'obtiens toi-même (enquête, observation, entretien). Une recherche <strong>secondaire</strong>, d'autres l'ont déjà publiée (livre, article, fiche de lecture). Ton plan contient au moins ces quatre recherches, puis tu les <strong>classes par priorité</strong> : sans quelle réponse ne peux-tu pas commencer ?</p>
<ol><li><strong>Le message du roman</strong> (secondaire) : qui représente qui, quels procédés de propagande ({ch(1)}).</li>
<li><strong>Ce que sait mon public</strong> (primaire) : 3 questions posées à 5 élèves, réponses comptées.</li>
<li><strong>Mes questions et leurs sources</strong> (secondaire) : d'où vient chaque information, est-elle vérifiée, a-t-elle été produite par une IA ?</li>
<li><strong>Ce qui donne envie de rejouer</strong> (primaire) : observer un camarade jouer à un quiz et noter ce qui l'amuse ou l'agace.</li></ol>""",
    modele=tableau(["Ma question","Primaire ou secondaire","Où chercher","Priorité (1, 2, 3)","Ce que j'ai trouvé + source"], 4),
    piege="« Est-ce que mon jeu va plaire ? » n'est pas une question de recherche : personne ne peut y répondre avant le test. Demande plutôt « Combien d'élèves de mon public connaissent déjà … ? »"),
  T("A.iii","J'analyse deux quiz qui existent",
    f"""<p>Choisis <strong>deux</strong> jeux de questions très différents : un quiz sur écran et un jeu de cartes ou de plateau, par exemple. Pour chacun, observe quatre choses :</p>
<table class="objectifs"><thead><tr><th>Je regarde</th><th>Je me demande</th></tr></thead><tbody>
<tr><td>Le public</td><td>À qui s'adresse-t-il ? Comment le sait-on ?</td></tr>
<tr><td>La mécanique</td><td>Comment on répond, on gagne des points, le temps, les vies.</td></tr>
<tr><td>L'interface</td><td>Ce qu'on voit tout de suite, la taille des boutons, les couleurs.</td></tr>
<tr><td>Pour moi</td><td>Deux idées à reprendre, une erreur à éviter.</td></tr></tbody></table>""",
    exemple="<p>Séna analyse un quiz en ligne sur l'environnement : « Les réponses s'affichent en 4 grosses couleurs, faciles à toucher pour des CM2 (je garde). Mais la bonne réponse n'est jamais expliquée : on devine sans apprendre (j'évite). »</p>"),
  T("A.iv","Mon énoncé de projet et mes user stories",
    f"""<p>Ta recherche te donne les <strong>besoins de ton public</strong>. Écris-en quatre sous forme de <strong>user stories</strong>, chacune avec un critère d'acceptation : c'est ce que tu vérifieras en D ({ch(5)}). Puis résume tout dans ton <strong>énoncé de projet</strong> : quoi, pour qui, pourquoi, et ce que ta recherche a montré.</p>""",
    modele="<p><strong>User story :</strong> En tant que … je veux … afin de … · Je saurai que c'est réussi si …</p><p><strong>Énoncé :</strong> Je vais créer … pour … qui … Ma recherche montre que … Mon jeu … Les questions viendront de ma base de données.</p>",
    exemple="<p>« En tant qu'élève de CM2, je veux voir une image du déchet afin de le reconnaître sans lire · réussi si chaque question montre une photo. »</p><p>« Nous allons créer un quiz sur tablette pour les CM2 de l'école voisine, qui confondent les poubelles. 4 élèves sur 5 de notre enquête ne savent pas où va une canette. Chaque réponse montrera la bonne poubelle et dira pourquoi. Les questions viendront de notre base. »</p>"),
 ],
 exo_titre="Vérifie ton A avec ce petit test, puis ta checklist.",
 exo=vf("Bonne pratique ou pas ?", [
   ("Mon public : « les jeunes ».", "faux", "Trop large : précise l'âge, la classe ou le club."),
   ("J'ai interrogé 5 élèves de mon public et compté leurs réponses.", "vrai", "C'est une recherche primaire qui donne un fait."),
   ("Je recopie une question trouvée sur Internet sans noter d'où elle vient.", "faux", "Chaque question a une source vérifiée."),
   ("Chaque user story a un critère que je pourrai vérifier en test.", "vrai", "Ces critères deviendront tes tests en D.")]),
 diapos=["Diapo « Mon problème et mon public »","Diapo « Mon plan de recherche et mes résultats » (sans noms)","Diapo « L'analyse de deux quiz »","Diapo « Mes user stories »","Diapo « Mon énoncé de projet »"],
 check=["Mon problème dit <strong>quelle difficulté, pour qui</strong>, et il est justifié par un fait.","Mes recherches sont <strong>classées par priorité</strong>, avec au moins une primaire et une secondaire.","J'ai analysé <strong>deux</strong> quiz ou jeux et noté ce que je reprends.","Mes 4 user stories ont un <strong>critère d'acceptation vérifiable</strong>.","Mon énoncé dit <strong>quoi, pour qui, pourquoi</strong> et ce que ma recherche a montré."],
 rappels=(1, 5))

# Même découpage en B.iv (organigramme) et en C.i (plan d'action)
SERVICES = [
 ('Design', 'Choisir les couleurs et les polices ; Fixer les règles du score', '', 'Fiche design, les règles communes'),
 ('Base de données', 'Créer les tables ; Relier les tables ; Saisir les poubelles et les déchets', '1', 'tri.accdb, la mémoire du jeu'),
 ('Images', 'Photographier les déchets ; Noter l’auteur de chaque image', '1', 'Dossier photos, ce que le joueur reconnaît'),
 ('Écrans', 'Construire l’accueil ; Construire l’écran de question ; Construire l’écran de score', '1', 'Écrans Thunkable, ce que le joueur voit et touche'),
 ('Questions', 'Écrire 12 questions ; Vérifier leurs sources', '2', 'Table Question, ce que le joueur apprend'),
 ('Règles du jeu', 'Tirer un déchet au hasard ; Comparer la réponse ; Compter le score', '4', 'Blocs Thunkable, une partie jouable'),
 ('Assemblage', 'Relier le jeu à la base ; Jouer une partie entière', '3, 5, 6', 'Un premier jeu complet à vérifier'),
 ('Vérification', 'Vérifier le cahier des charges ; Corriger', '7', 'Le quiz terminé, prêt pour les tests'),
]
PLAN = [
 ('1', 'Design', 'Choisir les couleurs et les polices', 'Séna et Komi', '20 min', 'Cahier des charges, croquis', 'Chaque poubelle a sa couleur sur la fiche.'),
 ('1', 'Design', 'Fixer les règles du score', 'Séna et Komi', '10 min', 'Prototype papier', 'La fiche dit combien vaut une bonne réponse.'),
 ('2', 'Base de données', 'Créer les tables', 'Séna', '40 min', 'Access, plan de la base', 'Les 3 tables ont leur clé primaire.'),
 ('2', 'Base de données', 'Relier les tables', 'Séna', '15 min', 'Access', 'Chaque Ref_ est reliée à sa table.'),
 ('2', 'Base de données', 'Saisir les poubelles et les déchets', 'Séna', '25 min', 'Access', 'Chaque déchet a sa poubelle.'),
 ('2', 'Images', 'Photographier les déchets', 'Komi', '20 min', 'Téléphone, déchets propres', 'Chaque déchet a une photo nette.'),
 ('2', 'Images', 'Noter l’auteur de chaque image', 'Komi', '10 min', 'Tableur', 'Aucune image n’est sans auteur.'),
 ('2', 'Écrans', 'Construire l’accueil', 'Komi', '15 min', 'Thunkable, croquis', 'Le bouton « Jouer » ouvre la question.'),
 ('2', 'Écrans', 'Construire l’écran de question', 'Komi', '25 min', 'Thunkable', 'La photo et les boutons se voient sans défiler.'),
 ('2', 'Écrans', 'Construire l’écran de score', 'Komi', '10 min', 'Thunkable', 'Le bouton « Rejouer » revient à l’accueil.'),
 ('3', 'Questions', 'Écrire 12 questions', 'Séna', '50 min', 'Access, recherches', '12 questions ont une explication.'),
 ('3', 'Questions', 'Vérifier leurs sources', 'Séna', '20 min', 'Sites et livres notés en A', '12 questions sur 12 sont marquées vérifiées.'),
 ('3', 'Règles du jeu', 'Tirer un déchet au hasard', 'Komi', '20 min', 'Thunkable, algorithme', 'Aucun déchet ne revient deux fois.'),
 ('3', 'Règles du jeu', 'Comparer la réponse', 'Komi', '25 min', 'Thunkable', 'La bonne et la mauvaise réponse donnent chacune leur message.'),
 ('3', 'Règles du jeu', 'Compter le score', 'Komi', '15 min', 'Thunkable', 'Le score est juste après 10 réponses.'),
 ('4', 'Assemblage', 'Relier le jeu à la base', 'Séna et Komi', '40 min', 'Base en ligne, Thunkable', 'Une question changée dans la base change dans le jeu.'),
 ('4', 'Assemblage', 'Jouer une partie entière', 'Séna et Komi', '15 min', 'Tablette', 'La partie va de l’accueil au score sans blocage.'),
 ('5', 'Vérification', 'Vérifier le cahier des charges', 'Séna et Komi', '20 min', 'Cahier des charges', 'Chaque contrainte a une réponse : oui ou non.'),
 ('5', 'Vérification', 'Corriger', 'Séna et Komi', '40 min', 'Liste des « non »', 'Chaque « non » est corrigé ou expliqué.'),
]

# ---------------------------------------------------------------- B
B = dict(fichier="projet-b.html", lettre="B", titre="Développement des idées", icone="✏️", etiquette="B. Développement des idées",
 intro="Tu transformes tes besoins en <strong>règles vérifiables</strong>, puis tu explores plusieurs jeux possibles avant d'en choisir un. On ne code rien ici : on dessine, on joue sur papier, on compare.",
 taches=[
  T("B.i","Mon cahier des charges",
    f"""<p>Commence par ta <strong>fonction principale</strong> en une phrase. Puis écris <strong>une contrainte vérifiable par catégorie</strong> : public, contenu, données, règles, interface, message, sécurité. Chaque contrainte vient d'une user story ou d'une recherche, et tu dois déjà savoir <strong>comment tu la testeras</strong> ({ch(8)}).</p>""",
    modele="<p>Fonction principale : Mon jeu doit permettre à … de comprendre … en …</p>" + tableau(["Catégorie","Contrainte vérifiable","D'où elle vient","Comment je la testerai"], 3),
    piege="« Le jeu est amusant » ne se vérifie pas. « 4 testeurs sur 5 veulent rejouer » se vérifie."),
  T("B.ii","Trois idées vraiment différentes",
    f"""<p>Change vraiment quelque chose d'une idée à l'autre : le <strong>support</strong> (ordinateur, téléphone, plateau), la <strong>mécanique</strong> (répondre vite, avancer, éliminer), ou l'<strong>interface</strong>. Chaque idée = un croquis annoté ou une maquette d'écran, et une phrase ({ch(7)}).</p>
<p>Avant de choisir, joue tes règles avec un <strong>prototype papier</strong> : des cartes découpées, un dé, un camarade d'un autre groupe ({ch(6)}). Note ce qui coince.</p>""",
    exemple="<p>Idée 1 : quiz sur tablette, 10 photos de déchets, on touche la bonne poubelle. Idée 2 : jeu de cartes « Bataille du tri » imprimé depuis la base. Idée 3 : course sur un plateau, chaque case pose une question. Au test papier, l'idée 3 durait 20 minutes : trop long pour la récréation.</p>"),
  T("B.iii","Ma conception retenue",
    """<p>Compare tes trois idées avec ton cahier des charges, dans un tableau. Choisis, puis <strong>justifie</strong> : quelles contraintes ton idée respecte, et quelle est sa <strong>limite</strong>.</p>
<p>Présente ensuite l'idée retenue avec un <strong>croquis annoté</strong> : ses parties, le nom de chacune et son rôle. Tu réutiliseras ces noms dans ton organigramme.</p>""",
    modele=tableau(["Contrainte","Idée 1","Idée 2","Idée 3"], 3) + "<p>Je choisis l'idée … parce que … Sa limite : …</p>" + tableau(["Partie de mon jeu","Son nom (fichier, table, écran)","Son rôle"], 3),
    exemple="<p>« Nous choisissons l'idée 1, le quiz sur tablette : une partie dure moins de 5 minutes et chaque question montre une photo. Sa limite : il faut une tablette chargée. » Ses parties : <strong>tri.accdb</strong>, la base qui garde les poubelles, les déchets et les questions ; le <strong>dossier photos</strong>, pour reconnaître le déchet ; <strong>trois écrans Thunkable</strong> (accueil, question, score).</p>"),
  T("B.iv","Mon organigramme de création et mes plans",
    """<h3>1. L'organigramme de création</h3>
<p>On découpe une création comme on partage le travail dans une équipe. Chaque partie s'appelle un <strong>système</strong>, ou un <strong>service</strong>. Un service fait ses tâches dans l'ordre, puis <strong>donne</strong> son résultat aux autres.</p>
<ol><li><strong>Nomme tes services</strong> : le design, la base de données, les questions, les images, les écrans, les règles du jeu…</li>
<li><strong>Écris les tâches</strong> de chaque service, dans l'ordre.</li>
<li><strong>Relie les services.</strong> Demande-toi : « De quels services ai-je besoin avant de commencer celui-ci ? » S'il attend un autre service, il vient après : c'est <strong>en séquence</strong>. Si deux services ne s'attendent pas, ils avancent <strong>en parallèle</strong>.</li>
<li><strong>Note ce que chaque service donne</strong> : le nom du fichier, de la table ou de l’écran, <strong>et</strong> ce que cela représente.</li></ol>
<p>Ici, n'écris ni temps, ni personnes : ce sera le plan d'action, en C.i.</p>""" + exemple_ouvert("L'organigramme de Séna et Komi", organigramme(SERVICES) + """<p>La base, les images et les écrans avancent en parallèle : aucun n'attend l'autre. Les questions attendent la base, parce qu'elles s'écrivent dans ses tables. L'assemblage attend les services 3, 5 et 6.</p>""")
    + """<h3>À toi : ton organigramme</h3><p>Remplis les cinq colonnes : ton organigramme se dessine tout seul. Recopie-le ensuite dans ton portfolio.</p><div class="orga-moi"></div>"""
    + f"""<h3>2. Les plans de mes services</h3>
<ul><li><strong>Le plan de ta base</strong> : liste des informations, entités, MCD, attributs avec leur format, tables avec clés primaires et clés étrangères Ref_ ({ch(3)}).</li>
<li><strong>Les écrans principaux</strong> (accueil, question, réponse, score) ou le plateau et les cartes, annotés ({ch(7)}).</li>
<li><strong>L'algorithme de ton jeu</strong>, en pseudo-code : variables, boucle, condition, hasard ({ch(9)}).</li></ul>""",
    exemple="""<p>Tables de Séna et Komi : <strong>Poubelle</strong> (IdPoubelle, Couleur Varchar, Consigne Text) ; <strong>Déchet</strong> (IdDechet, Nom Varchar, Photo Blob, Ref_IdPoubelle) ; <strong>Question</strong> (IdQuestion, Enonce Text, Explication Text, Source Varchar, Verifiee Boolean, Ref_IdDechet). Une poubelle reçoit plusieurs déchets ; un déchet peut avoir plusieurs questions.</p>
<p>Leur algorithme :</p><pre>score ← 0
répéter 10 fois
    déchet ← un déchet au hasard dans la base
    afficher la photo du déchet
    attendre la poubelle touchée
    si poubelle touchée = bonne poubelle
        score ← score + 1
    afficher l'explication
afficher le score</pre>"""),
 ],
 exo_titre="Vérifie ton B avec ce petit test, puis ta checklist.",
 exo=vf("Contrainte vérifiable ?", [
   ("Le jeu est beau.", "faux", "Impossible à vérifier par oui ou non."),
   ("Une partie dure moins de 5 minutes.", "vrai", "On chronomètre."),
   ("Toutes les questions viennent de la base.", "vrai", "On vérifie qu'aucune question n'est écrite dans le programme."),
   ("Les joueurs apprennent beaucoup.", "faux", "À préciser, par exemple : « 4 joueurs sur 5 répondent juste après une partie ».")]),
 diapos=["Diapo « Mon cahier des charges »","Diapo « Mes trois idées » (croquis, maquettes)","Diapo « Le test du prototype papier »","Diapo « Mon choix justifié »","Diapo « Mon organigramme de création »","Diapo « Le plan de ma base » (MCD + tables)","Diapo « Mes écrans et mon algorithme »"],
 check=["Chaque contrainte se vérifie par <strong>oui ou non</strong> et dit comment je la testerai.","Mes trois idées sont <strong>vraiment différentes</strong> et compréhensibles sans moi.","Mes règles ont été <strong>testées sur papier</strong> par un autre groupe.","Mon choix cite <strong>mon cahier des charges</strong> et une limite.","Mon organigramme montre les <strong>services</strong>, leurs tâches et ce qui se fait <strong>en parallèle</strong>.","Mon MCD a des <strong>cardinalités</strong> et mes tables ont leurs <strong>clés</strong>."],
 rappels=(8, 3, 6, 7, 9))

# ---------------------------------------------------------------- C
C = dict(fichier="projet-c.html", lettre="C", titre="Création", icone="🛠️", etiquette="C. Création",
 intro="Tu construis ta base, puis ton jeu, <strong>en suivant ton plan</strong>. Quand la réalité t'oblige à changer quelque chose, tu le notes : un changement expliqué compte autant qu'un jeu réussi.",
 taches=[
  T("C.i","Mon plan d'action",
    """<p>Écris ton plan <strong>avant</strong> de programmer. Reprends ton <strong>organigramme de création</strong> (B.iv) : les mêmes services et les mêmes tâches. Ajoute maintenant le temps, les personnes et les ressources. Quelqu'un d'autre doit pouvoir suivre ton plan.</p>
<ol><li><strong>Recopie</strong> chaque service et ses tâches, une tâche par ligne.</li>
<li><strong>Numérote l'ordre.</strong> Deux services en parallèle ont le même numéro.</li>
<li><strong>Complète</strong> : qui, combien de temps, avec quoi.</li>
<li><strong>Écris « Finie quand… »</strong> : le résultat qui montre que la tâche est finie.</li>
<li>Pendant la création, <strong>note le temps réel</strong>.</li></ol>""" + exemple_ouvert("Le plan de Séna et Komi", plan_rempli(["Ordre","Service","Tâche","Qui ?","Temps prévu","Ressources","Finie quand…"], taches_du_plan(SERVICES, PLAN)) + """<p>Trois services portent le numéro 2, mais ils ne sont que deux : Séna s'occupe de la base, Komi des images puis des écrans.</p>"""),
    modele=tableau(["Ordre","Service","Tâche","Qui ?","Temps prévu","Ressources","Finie quand…","Temps réel"], 6)),
  T("C.ii","Je construis ma base et mon jeu",
    f"""<p>Travaille dans cet ordre : la base d'abord, le jeu ensuite. Un jeu sans base ne répond pas à la demande du client.</p>
<table class="objectifs"><thead><tr><th>Pièce</th><th>Ce qui est attendu</th></tr></thead><tbody>
<tr><td>La base</td><td>Tables, clés, relations dans Access ; au moins <strong>12 questions</strong> avec leur source, marquées vérifiées ; une requête qui choisit les questions ({ch(4)}).</td></tr>
<tr><td>Le jeu</td><td>Quiz Access, application Thunkable, programme Python ou plateau avec cartes imprimées depuis Access ; les questions viennent <strong>de la base</strong> ({ch(10)}).</td></tr>
<tr><td>La 3D (si ton jeu en a)</td><td>Un pion-personnage avec sa clé gravée, ou le moulin du hasard ({ch(11)}).</td></tr></tbody></table>""",
    piege="Les données personnelles n'ont rien à faire dans ton jeu : pseudos seulement, images libres ou à toi, avec leur auteur."),
  T("C.iii","Je suis mon plan",
    """<p>À la fin de chaque séance, compare ce que tu as fait avec ton plan et note chaque <strong>écart avec ta conception</strong> : ce qui a changé et pourquoi. Ton jeu doit fonctionner <strong>du début à la fin d'une partie</strong>.</p>""",
    modele=tableau(["Date","Ce qui a changé","Pourquoi","Contrainte concernée"], 2),
    exemple="<p>« J'ai remplacé la saisie du nom de la poubelle par quatre boutons de couleur : les CM2 écrivaient « plastik » et le quiz disait « Raté » (contrainte public). »</p>"),
 ],
 exo_titre="Vérifie ton C avec ce petit test, puis ta checklist.",
 exo=vf("Bonne pratique ou pas ?", [
   ("J'écris mes questions directement dans le programme, c'est plus rapide.", "faux", "Les questions doivent venir de ta base."),
   ("Mon plan dit combien de temps je prévois pour chaque étape.", "vrai", "C'est ce qui permet de suivre et d'ajuster le plan."),
   ("J'ai changé les couleurs des boutons et j'ai noté pourquoi.", "vrai", "Un changement justifié est une preuve de C."),
   ("Mon classement affiche les prénoms et les noms des joueurs.", "faux", "Des pseudos seulement.")]),
 diapos=["Diapo « Mon plan d'action » (services, tâches, temps)","Diapo « Ma base » (captures des tables, relations, requête)","Diapo « Mon jeu » (captures à 2 ou 3 moments)","Diapo « Mes changements justifiés »"],
 check=["Mon plan d'action est <strong>écrit avant</strong> de programmer, avec les temps prévus.","Il reprend <strong>tous les services et toutes les tâches</strong> de mon organigramme.","Ma base a au moins <strong>12 questions</strong> avec source, et les questions du jeu viennent <strong>de la base</strong>.","Mon jeu <strong>fonctionne</strong> du début à la fin d'une partie.","Aucune <strong>donnée personnelle</strong> ; images libres ou à moi.","J'ai noté au moins <strong>deux changements</strong> avec leur raison."],
 rappels=(4, 9, 10, 11))

# ---------------------------------------------------------------- D
D = dict(fichier="projet-d.html", lettre="D", titre="Évaluation", icone="🧪", etiquette="D. Évaluation",
 intro="Ton jeu marche-t-il <strong>pour ton public</strong> ? Tu le fais jouer, tu mesures, puis tu juges honnêtement, chiffres à l'appui. Tu termines par ta proposition au club lecture.",
 taches=[
  T("D.i","Mes méthodes de test",
    """<p>Reprends chaque contrainte de ton cahier des charges et prévois <strong>un test qui donne un chiffre</strong> : un temps, un nombre de bonnes réponses, un nombre de joueurs qui veulent rejouer. Ajoute un test <strong>avant / après</strong> : les joueurs comprennent-ils mieux le roman après une partie ? Fais jouer au moins <strong>3 élèves de ton public</strong> (ou d'une autre classe).</p>""",
    modele=tableau(["Contrainte","Mon test","Avec qui, combien de fois","Ce que je mesure"], 3)),
  T("D.ii","Ma solution a-t-elle réussi ?",
    """<p>Pour chaque contrainte : <strong>oui, en partie ou non</strong>, avec la preuve (le chiffre). Puis explique les <strong>causes</strong> : pourquoi ça a marché, pourquoi ça n'a pas marché. Un jugement critique parle aussi des faiblesses.</p>""",
    exemple="<p>« Avant de jouer, 2 CM2 sur 5 savaient où jeter une canette ; après une partie, 5 sur 5 (réussi). Mais 3 joueurs sur 5 ont dépassé 5 minutes (non respecté) : les explications étaient trop longues à lire. »</p>"),
  T("D.iii","Mes améliorations",
    """<p>Propose au moins <strong>deux améliorations précises</strong>, chacune justifiée par un résultat de test. Parle de ton jeu, pas de ce que tu aurais dû faire.</p>""",
    modele="<p>Si j'avais plus de temps, je … parce que mes tests ont montré que …</p>"),
 ],
 extra=f"""
  <section id="club-lecture" data-menu="Présenter au club lecture" class="bloc tache" aria-labelledby="t-club">
    <p class="etiquette"><i>📣</i> Projet communautaire</p>
    <h2 id="t-club">Ma proposition au club lecture</h2>
    <p>Présente au club lecture comment réutiliser ton quiz pour faire comprendre le message d'une <strong>œuvre togolaise ou africaine</strong> qui fait réfléchir sur la société. Appuie-toi sur ta base : qu'est-ce qui reste, qu'est-ce qui change ?</p>
    <details class="ailleurs"><summary>💡 Exemple de Séna et Komi</summary><p>« Notre base garde la même structure : il suffit de remplacer la table Déchet et les questions pour faire un quiz sur les gestes contre le paludisme. »</p></details>
  </section>""",
 exo_titre="Vérifie ton D avec ce petit test, puis ta checklist. Ensuite, relis et dépose ton portfolio.",
 exo=vf("Bonne évaluation ou pas ?", [
   ("Mon jeu est réussi parce que les testeurs ont aimé.", "faux", "Il manque un chiffre et le lien avec une contrainte."),
   ("4 joueurs sur 5 ont fini une partie en moins de 5 minutes.", "vrai", "Un chiffre, relié à une contrainte."),
   ("Amélioration : j'aurais dû commencer plus tôt.", "faux", "Une amélioration parle du jeu, pas de ton organisation."),
   ("Je dis aussi ce qui n'a pas marché, et pourquoi.", "vrai", "C'est ce qui rend l'évaluation critique.")]),
 diapos=["Diapo « Mes tests »","Diapo « Mes résultats » (tableau ou graphique, sans noms)","Diapo « Mon évaluation du cahier des charges »","Diapo « Mes améliorations »","Diapo « Ma proposition au club lecture »","Diapo « Mes sources »"],
 check=["Chaque test mesure <strong>une contrainte</strong> de mon cahier des charges.","J'ai testé avec <strong>au moins 3 joueurs</strong> de mon public, sans noter leurs noms.","Chaque contrainte a un verdict et <strong>une preuve chiffrée</strong>.","Mes 2 améliorations sont <strong>précises et justifiées</strong> par mes tests.","Ma proposition au club lecture s'appuie sur <strong>ma base et mon quiz</strong>.","Mon portfolio est relu <strong>à voix haute</strong> et <strong>déposé</strong> (je vérifie qu'il s'ouvre)."],
 rappels=(8, 5))

U.ecrire("projet.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
