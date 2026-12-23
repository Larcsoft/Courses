"""Génère les pages Projet du PEI 3 (Cinéma et héros, robots mBot2) : projet.html (accueil) + projet-a/b/c/d.html.
Lancer depuis fr/pei3/robots : python3 ../../../outils/generation/pei3/projet.py
Structure calquée sur les projets U1&2 de l'enseignant (une page par critère, découpée par tâche, point d'arrêt en fin de critère).
Intitulés officiels repris du projet U1&2 PEI-3 « Ma canne ». Cahier des charges sans bête à cornes ni pieuvre
(expression du besoin, diagramme des interacteurs, tableau des contraintes : cours 7 et 8).
Le cours suit la mission rover (défi d'entraînement) ; le projet est le VRAI défi, découvert en début de projet.
Durées alignées sur le planning v3 : A 2 h 30, B 4 h, C 4 h 30, tournoi de classe 2 h + D 1 h. Impression 3D hors cours.
Le fil rouge (l'écurie d'Edem, le robot porte-gobelets de la kermesse) est volontairement dans un AUTRE contexte que le tournoi."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from projet_criteres import Unite, tableau, vf, organigramme, exemple_ouvert, plan_rempli, taches_du_plan

src = open("activite-conceptuelle.html", encoding="utf-8").read()
integre = re.search(r"<script>/\* Dans une iframe.*?</script>", src, re.S).group(0)

CH = {1:("01-mission-rover.html","Mission rover"),2:("02-regles-a-la-loupe.html","Les règles à la loupe"),3:("03-mission-macgyver.html","Mission MacGyver"),
      4:("04-simulateur.html","Le simulateur"),5:("05-vrai-robot.html","Le vrai robot"),6:("06-telecommande-signal.html","Télécommande et signal"),
      7:("07-besoin-interacteurs.html","Besoin et interacteurs"),8:("08-exigences.html","Le tableau des contraintes"),9:("09-objet-utile.html","Un objet utile à un autre")}

PAGES = [("projet.html","","Le projet","la lettre, les étapes"),
         ("projet-a.html","A","Recherche et analyse","2 h 30"),
         ("projet-b.html","B","Développement des idées","4 h"),
         ("projet-c.html","C","Création","4 h 30"),
         ("projet-d.html","D","Tournoi et évaluation","2 h + 1 h")]

DECO = '<svg class="calage" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="#F7F3EA" stroke-width="1.5"/><path d="M20 2v36M2 20h36" stroke="#F7F3EA" stroke-width="1.5"/></svg>'

U = Unite(niveau=3, titre_unite="Cinéma et héros", deco=DECO,
          css=["base.css","themes/atelier-graphique.css","exercices.css","menus.css"],
          integre=integre, chapitres=CH, pages=PAGES, fil_nom="Exemple de l'écurie d'Edem")

def ch(n): return f'<a class="hors-sites" href="{CH[n][0]}">chapitre {n}</a><span class="dans-sites">chapitre {n} · {CH[n][1]}</span>'
def page(f, t, nom): return f'<a class="hors-sites" href="{f}">{t}</a><span class="dans-sites">page « {nom} »</span>'
SIMU = page("simulateur.html?defi", "simulateur (version défi)", "Simulateur")
RETRO = page("retro-ingenierie.html", "page 3D du mBot2", "Rétro-ingénierie du mBot2")

OFF = {"A.i":"Expliquer et justifier la nécessité d'une solution à un problème.",
 "A.ii":"Construire un plan de recherche, qui énonce et classe par ordre de priorité les recherches principales et secondaires nécessaires pour développer une solution.",
 "A.iii":"Analyser un groupe de produits similaires qui inspirent une solution au problème.",
 "A.iv":"Élaborer un dossier de conception (design brief) qui présente l'analyse des recherches pertinentes.",
 "B.i":"Élaborer un cahier des charges (design specification) qui énonce les critères de réussite de la conception d'une solution, à partir des données recueillies.",
 "B.ii":"Présenter une gamme d'idées de conception réalisables, qui peuvent être correctement interprétées par d'autres.",
 "B.iii":"Présenter la conception choisie et exposer les raisons de sa sélection.",
 "B.iv":"Élaborer des dessins ou diagrammes de planification précis et exposer les exigences pour la création de la solution choisie.",
 "C.i":"Construire un plan logique, qui expose l'utilisation efficace du temps et des ressources, suffisant pour que des pairs puissent le suivre pour créer la solution.",
 "C.ii":"Faire preuve d'excellentes compétences techniques lors de la création de la solution.",
 "C.iii":"Suivre le plan pour créer la solution, qui fonctionne comme prévu.",
 "C.iv":"Expliquer les changements apportés à la conception choisie et au plan pendant la création de la solution.",
 "D.i":"Décrire des méthodes de test détaillées et pertinentes, qui génèrent des données exactes, pour mesurer la réussite de la solution.",
 "D.ii":"Expliquer la réussite de la solution par rapport au cahier des charges.",
 "D.iii":"Décrire comment la solution pourrait être améliorée.",
 "D.iv":"Décrire l'impact de la solution sur le client ou le public cible."}
MOTS = {"A.i":"expliquer pourquoi notre robot n'est pas prêt et pourquoi il faut agir, pour qui.",
 "A.ii":"lire les règlements à la loupe, trier mes questions (socle + options) et y répondre avec mes sources.",
 "A.iii":"reprendre ma fiche MacGyver (ce que sait faire le mBot2, ce qui lui manque) et analyser des instruments qui existent déjà.",
 "A.iv":"résumer en quelques phrases ce que nous allons programmer et fabriquer, pour quelle épreuve, pour qui.",
 "B.i":"écrire l'expression du besoin, le diagramme des interacteurs et le tableau des contraintes (4 lignes).",
 "B.ii":"présenter au moins 2 idées : une stratégie testée dans le simulateur et un instrument en croquis annoté.",
 "B.iii":"choisir une stratégie et un instrument, et dire pourquoi avec mon tableau des contraintes.",
 "B.iv":"dessiner l'organigramme de création (services, tâches, liens), puis l'instrument coté en mm avec ce qu'il faut pour le fabriquer.",
 "C.i":"écrire le plan d'action de l'écurie : reprendre mes services et mes tâches, puis ajouter qui, combien de temps et avec quoi.",
 "C.ii":"imprimer et monter l'instrument, mettre au point le programme sur le vrai robot.",
 "C.iii":"suivre le plan et arriver au tournoi avec un robot équipé qui marche.",
 "C.iv":"expliquer ce qui a changé depuis le B, et pourquoi.",
 "D.i":"décrire mes tests pendant le tournoi de classe : quoi, comment, combien de fois.",
 "D.ii":"dire, mesures à l'appui, quelles lignes du tableau des contraintes sont respectées.",
 "D.iii":"proposer des améliorations précises pour le tournoi.",
 "D.iv":"décrire l'effet de notre robot sur le public, et ce que l'innovation a changé dans notre façon de produire."}

def T(code, titre, html, modele=None, piege=None, exemple=None):
    return dict(code=code, titre=titre, officiel=OFF[code], mots=MOTS[code], html=html, modele=modele, piege=piege, exemple=exemple)

# ---------------------------------------------------------------- accueil
accueil = dict(
 fichier="projet.html",
 h1="Le projet : <span>prêts pour l'arène</span>",
 lead="<strong>Ta mission :</strong> notre classe organise un tournoi de robots, et rien n'est prêt. Avec ton <strong>écurie</strong> de 4 ou 5, tu <strong>programmes</strong> un mBot2 et tu l'<strong>équipes</strong> d'un instrument pour réussir une épreuve, en respectant ses règles.",
 lettre="""<p class="de">De : l'agence de jeux · À : les écuries de robots de la classe</p>
<p>Bonjour aux écuries,</p>
<p>Notre agence cherche les robots <strong>les mieux programmés et les mieux équipés</strong> pour conquérir son arène. Avant de choisir, nous assisterons au <strong>tournoi de votre classe</strong>, avec un jury.</p>
<p>Chaque écurie choisit une <strong>épreuve principale</strong> :</p>
<ul><li>🧀 <strong>Chercheur de fromage</strong> : sortir seul d'un labyrinthe et trouver le fromage ;</li>
<li>📦 <strong>Facteur</strong> : livrer des colis colorés dans la maison de la même couleur, avec une télécommande et des actions préprogrammées.</li></ul>
<p>La <strong>danse</strong> et le <strong>BÔ robot</strong> sont des bonus. Nos exigences :</p>
<ul><li>vous ne construisez pas le robot : vous le <strong>programmez</strong> (mBlock) et vous l'<strong>équipez</strong> ;</li>
<li>un instrument <strong>imprimé en 3D</strong> (2 h d'impression au plus, en dehors des cours) et un accessoire <strong>fait à la main</strong> ;</li>
<li>l'instrument ne cache <strong>aucun capteur</strong> et respecte les règles de l'épreuve.</li></ul>
<p>Dites-nous aussi ce que le simulateur et l'impression 3D ont changé dans votre façon de travailler. Bonne préparation !</p>""",
 defis='<p><strong>Énoncé de recherche :</strong> Les innovations influencent les méthodes de production.</p><p>Dans le cours, tu as préparé le <strong>rover de la base martienne</strong>. Voici maintenant le <strong>vrai défi</strong> : tu refais seul la même démarche. Tes 4 règlements te sont donnés au lancement du projet ; les terrains sont dans le simulateur, version défi.</p><p>Le <strong>tournoi de classe</strong> de l\'étape D te donne tes données de test.</p>',
 cours=f"""<p>Les cours ne font pas partie du projet : ce sont tes outils. Tu t'en sers quand une tâche te le demande.</p>
<ul><li><strong>Comprendre une mission</strong> : {ch(1)}, {ch(2)}.</li>
<li><strong>Le robot</strong> : {ch(3)} et la {RETRO}.</li>
<li><strong>Programmer</strong> : {ch(4)}, {ch(5)}, {ch(6)} et le {SIMU}.</li>
<li><strong>Le cahier des charges</strong> : {ch(7)}, {ch(8)}.</li>
<li><strong>Concevoir un instrument</strong> : {ch(9)}.</li></ul>""",
 etapes=[("projet-a.html","A","Recherche et analyse · 2 h 30","Le problème, les règlements à la loupe, le mBot2 et des instruments analysés, mon dossier de conception."),
         ("projet-b.html","B","Développement des idées · 4 h","Mon cahier des charges, une stratégie et un instrument, mon choix, l'organigramme de création, le dessin coté."),
         ("projet-c.html","C","Création · 4 h 30","Le plan d'action de l'écurie, l'instrument (imprimé hors cours), le programme mis au point, mes changements."),
         ("projet-d.html","D","Tournoi et évaluation · 2 h + 1 h","Le tournoi de classe, mes mesures, ma réussite, mes améliorations, l'impact.")],
 taches=[dict(code=k, officiel=OFF[k], mots=MOTS[k]) for k in OFF],
 evaluation="""<p>L'écurie travaille ensemble, mais chaque élève est évalué <strong>seul</strong>, sur son propre portfolio. Chaque page se termine par un <strong>point d'arrêt</strong> : tu vérifies ta checklist avant de passer au critère suivant.</p>
<div class="sommative"><h3>🎯 L'évaluation sommative (1 h, sur papier)</h3><p>À la fin du projet, une évaluation sur table, sans ordinateur, sur les critères A et D. Garde ton portfolio et tes mesures : elles t'aideront à la préparer.</p></div>""",
 portfolio="""<p><strong>Chacun tient son propre portfolio</strong>, même si l'écurie travaille ensemble. C'est un document de présentation (Google Slides recommandé, PowerPoint accepté) avec <strong>une diapositive par aspect</strong>. Tu en remplis quelques-unes à chaque point d'arrêt. Ton enseignant te donne le <strong>modèle à copier</strong> et l'endroit où le déposer.</p>
<p>Ce site <strong>n'enregistre rien</strong> : les cases à cocher servent seulement à te guider.</p>""",
 fil_rouge=("L'écurie d'Edem et le robot de la kermesse", """<p>Pour t'aider, chaque tâche montre un exemple <strong>dans un autre contexte</strong> que le tien. L'écurie d'Edem prépare un mBot2 pour la <strong>kermesse</strong> d'une école primaire : le robot suit une ligne au sol et apporte des gobelets d'eau aux tables. Il s'arrête devant chaque table grâce au capteur à ultrasons. Leur instrument : un <strong>porte-gobelets</strong> imprimé en 3D.</p>
<p>Leur épreuve n'est pas la tienne : regarde <strong>comment</strong> ils font, puis fais-le pour ton épreuve.</p>"""),
)

# ---------------------------------------------------------------- A
A = dict(fichier="projet-a.html", lettre="A", titre="Recherche et analyse", icone="🔎", etiquette="A. Recherche et analyse · 2 h 30",
 intro="Avant de programmer quoi que ce soit, ton écurie choisit son épreuve et rassemble ce qu'il faut savoir. Les quatre tâches s'enchaînent : chacune se sert de la précédente.",
 taches=[
  T("A.i","Le problème et sa nécessité",
    """<p>Regarde la vidéo du vrai défi, relis la lettre de l'agence et parcours les 4 règlements. Avec ton écurie, choisis <strong>l'épreuve principale</strong> (fromage ou facteur). Le sujet est imposé : <em>notre classe organise un tournoi de robots, et rien n'est prêt</em>. Écris ensuite un texte en <strong>trois parties</strong>.</p>
<ol><li><strong>Le problème.</strong> Ce qui manque pour ton épreuve (le programme, l'instrument, le design, les réglages). Appuie-toi sur <strong>un fait, un chiffre ou une observation</strong> : une règle du règlement, un premier essai dans le simulateur…</li>
<li><strong>Mon client.</strong> Décris <strong>un client précis</strong> (l'agence de jeux, le jury ou la classe) : qui il est, ce qu'il attend, et <strong>comment le problème le touche</strong>.</li>
<li><strong>Le besoin, expliqué et justifié.</strong> <em>Expliquer</em> : « Mon client a besoin de… ». <em>Justifier</em> : « C'est important, parce que si rien ne change… ».</li></ol>""",
    modele="<p><strong>Le problème :</strong> notre classe organise un tournoi de robots, et rien n'est prêt : … (fait, chiffre ou observation). Nous avons choisi l'épreuve … <strong>Mon client :</strong> … Le problème le touche, parce que … <strong>Le besoin :</strong> mon client a besoin de … C'est important, parce que si rien ne change, …</p>",
    piege="Le problème seul ne suffit pas. Sans <strong>client décrit</strong> et sans <strong>besoin expliqué et justifié</strong>, A.i n'est pas complet.",
    exemple="""<p><strong>Le problème :</strong> la kermesse a lieu dans 3 semaines et notre robot ne sait ni suivre la ligne, ni s'arrêter aux tables, ni porter un gobelet. Au premier essai dans le simulateur, il est sorti de la ligne au bout de 40 cm.</p>
<p><strong>Mon client :</strong> les bénévoles de la kermesse, des parents d'élèves. Ils doivent servir 20 tables à la fois et courent toute la journée.</p>
<p><strong>Le besoin :</strong> ils ont besoin d'un robot qui apporte l'eau aux tables tout seul. C'est important, parce que si rien ne change, les invités attendront leur eau en plein soleil.</p>"""),
  T("A.ii","Ma mission, c'est quoi exactement ?",
    f"""<p>Fais comme pour le rover au {ch(2)} : lis les règlements <strong>à la loupe</strong> et écris tes questions <strong>triées</strong>. Ta liste contient le <strong>socle</strong> et <strong>au moins 2 options</strong>. Pour chaque question : primaire ou secondaire, où chercher, et dans quel ordre.</p>
<p><strong>Le socle</strong> : les <strong>règles</strong> de l'épreuve (terrain, temps, points) ; le <strong>mBot2</strong> (ce qu'il sait faire, ses limites) ; le <strong>public</strong> (ce qu'attendent l'agence, la classe et le jury).</p>
<p><strong>Des options</strong> : les stratégies de programmation pour mon épreuve ; fixer un instrument sans gêner les capteurs ; dépenser le moins d'énergie possible sur un parcours (P = U × I, compteur du {SIMU}) ; matériaux et temps d'impression ; rendre le robot beau et reconnaissable.</p>""",
    modele=tableau(["Ma question","Primaire ou secondaire","Où chercher","Ordre","Ce que j'ai trouvé + source"], 5),
    piege="« Est-ce qu'on va gagner ? » n'a pas de réponse. « En combien de temps notre robot sort-il du labyrinthe dans le simulateur ? » en a une."),
  T("A.iii","J'analyse le robot et ce qui existe",
    f"""<p>Deux analyses, rapides et précises :</p>
<ol><li><strong>Le mBot2</strong>, avec ta fiche du {ch(3)} et la {RETRO} : qui fait quoi (capteurs, CyberPi, moteurs, batterie), où on peut fixer un instrument, ce qu'il ne faut surtout pas cacher.</li>
<li><strong>Deux ou trois instruments ou robots existants</strong> qui font un travail proche du tien (vidéos du défi, robots de livraison, pinces de bras robotiques…) : ce que je reprends, ce que j'évite.</li></ol>""",
    exemple="<p>« Les robots serveurs de restaurant ont des plateaux à bords hauts : je reprends l'idée d'un rebord. Mais ils sont lourds et lents : notre porte-gobelets doit rester léger, sinon le mBot2 vide sa batterie plus vite. »</p>"),
  T("A.iv","Mon dossier de conception",
    """<p>Résume ta recherche en 3 ou 4 phrases : ce que vous allez <strong>programmer</strong> et <strong>fabriquer</strong>, pour <strong>quelle épreuve</strong>, pour <strong>qui</strong>, et les <strong>2 ou 3 découvertes</strong> de ta recherche qui guident la suite.</p>""",
    exemple="<p>« Notre écurie va programmer le mBot2 pour qu'il suive la ligne et s'arrête à chaque table, et lui fabriquer un porte-gobelets imprimé, pour les invités de la kermesse. Le règlement de la kermesse interdit de courir près des tables : le robot ira à 30 % de sa vitesse. Le capteur à ultrasons doit rester libre. Nous testerons d'abord dans le simulateur. »</p>"),
 ],
 exo_titre="Vérifie ton A avec ce petit test, puis ta checklist.",
 exo=vf("Bonne pratique ou pas ?", [
   ("Je note où j'ai trouvé chaque réponse (règlement, simulateur, robot, site, personne).", "vrai", "Chaque réponse a sa source."),
   ("Ma liste de questions contient seulement le socle.", "faux", "Il faut aussi au moins 2 options."),
   ("Je fixe l'instrument devant le capteur à ultrasons, c'est plus simple.", "faux", "Un capteur caché ne mesure plus rien."),
   ("Mon dossier de conception cite des découvertes de ma recherche.", "vrai", "C'est ce qui le relie à l'analyse.")]),
 diapos=["Diapo « Le défi et mon épreuve »","Diapo « Le problème et sa nécessité »","Diapo « Mes questions triées »","Diapo « Ce que j'ai trouvé » (règles, robot, public, sources)","Diapo « Le mBot2 et les produits existants »","Diapo « Mon dossier de conception »"],
 check=["J'ai écrit le problème, <strong>pour qui</strong>, et pourquoi il faut agir.","Ma liste contient le <strong>socle</strong> et <strong>au moins 2 options</strong>, classés, avec où chercher.","J'ai noté mes <strong>sources</strong>.","J'ai analysé le mBot2 et <strong>au moins 2</strong> produits existants.","Mon dossier dit <strong>quoi, pour quelle épreuve, pour qui</strong>."],
 rappels=(2, 3))

# Même découpage en B.iv (organigramme) et en C.i (plan d'action)
SERVICES = [
 ('Stratégie', 'Choisir le trajet et les arrêts ; Fixer les limites de l’instrument', '', 'Fiche stratégie, les règles communes'),
 ('Déplacements', 'Suivre la ligne ; Repartir après un arrêt', '1', 'Bloc « suivre », le robot reste sur la ligne'),
 ('Capteurs', 'Repérer la table ; S’arrêter devant la table', '1', 'Bloc « arrêt », le robot trouve la bonne table'),
 ('Porte-gobelets', 'Dessiner la pièce en 3D ; Imprimer la pièce', '1', 'porte-gobelets.stl, l’instrument qui transporte'),
 ('Accessoire', 'Choisir le tissu ; Fabriquer la nappe', '1', 'La nappe, l’ambiance de la kermesse'),
 ('Programme complet', 'Réunir les blocs ; Tester une tournée dans le simulateur', '2, 3', 'kermesse.json, une tournée complète'),
 ('Robot équipé', 'Téléverser le programme ; Fixer l’instrument et la nappe', '4, 5, 6', 'Le robot monté, prêt à rouler'),
 ('Essais et réglages', 'Mesurer trois essais ; Régler une seule valeur à la fois', '7', 'Un robot réglé, qui tient son niveau'),
]
PLAN = [
 ('1', 'Stratégie', 'Choisir le trajet et les arrêts', 'Toute l’écurie', '10 min', 'Plan du terrain', 'Le trajet et les arrêts sont dessinés.'),
 ('1', 'Stratégie', 'Fixer les limites de l’instrument', 'Toute l’écurie', '10 min', 'Cahier des charges, robot', 'La taille, la masse et les zones à laisser libres sont notées.'),
 ('2', 'Déplacements', 'Suivre la ligne', 'Afi', '30 min', 'Simulateur', '0 sortie de ligne sur 3 parcours.'),
 ('2', 'Déplacements', 'Repartir après un arrêt', 'Afi', '20 min', 'Simulateur', 'Le robot repart seul 5 fois sur 5.'),
 ('2', 'Capteurs', 'Repérer la table', 'Kodjo', '30 min', 'Simulateur', 'La bonne table est trouvée 5 fois sur 5.'),
 ('2', 'Capteurs', 'S’arrêter devant la table', 'Kodjo', '20 min', 'Simulateur', 'Le robot s’arrête sans toucher la table.'),
 ('2', 'Porte-gobelets', 'Dessiner la pièce en 3D', 'Edem', '50 min', 'FreeCAD, dessin coté', 'Les cotes sont celles du dessin.'),
 ('2', 'Porte-gobelets', 'Imprimer la pièce', 'Edem', '1 h 40, hors cours', 'Imprimante 3D', 'Un gobelet tient dans chaque alvéole.'),
 ('2', 'Accessoire', 'Choisir le tissu', 'Mawuena', '10 min', 'Chutes de tissu', 'Le tissu couvre le dessus du robot.'),
 ('2', 'Accessoire', 'Fabriquer la nappe', 'Mawuena', '30 min', 'Ciseaux, aiguille, fil', 'La nappe ne cache aucun capteur.'),
 ('3', 'Programme complet', 'Réunir les blocs', 'Afi et Kodjo', '20 min', 'mBlock', 'Un seul programme contient les deux blocs.'),
 ('3', 'Programme complet', 'Tester une tournée dans le simulateur', 'Afi et Kodjo', '20 min', 'Simulateur', 'Les 10 tables sont servies.'),
 ('4', 'Robot équipé', 'Téléverser le programme', 'Kodjo', '10 min', 'Vrai robot, câble', 'Le programme démarre sur le robot.'),
 ('4', 'Robot équipé', 'Fixer l’instrument et la nappe', 'Edem et Mawuena', '15 min', 'Vis ou clips', 'Rien ne bouge quand le robot roule.'),
 ('5', 'Essais et réglages', 'Mesurer trois essais', 'Toute l’écurie', '30 min', 'Terrain, chronomètre, gobelets', 'Trois résultats sont notés dans le journal.'),
 ('5', 'Essais et réglages', 'Régler une seule valeur à la fois', 'Toute l’écurie', '40 min', 'Terrain, journal d’essais', '9 gobelets sur 10 arrivent sans être renversés.'),
]

# ---------------------------------------------------------------- B
B = dict(fichier="projet-b.html", lettre="B", titre="Développement des idées", icone="✏️", etiquette="B. Développement des idées · 4 h",
 intro="Tu écris ce que le robot équipé doit réussir, puis tu cherches plusieurs façons d'y arriver : dans le simulateur pour le programme, sur papier pour l'instrument.",
 taches=[
  T("B.i","Mon cahier des charges",
    f"""<p>Trois outils, dans cet ordre ({ch(7)}, {ch(8)}) :</p>
<ol><li><strong>L'expression du besoin</strong> : « Le robot équipé rend service à … en agissant sur … pour … »</li>
<li><strong>Le diagramme des interacteurs</strong> : le robot au centre, au plus 4 éléments autour (terrain, colis ou fromage, pilote, règlement, batterie…), la fonction principale et les fonctions contraintes.</li>
<li><strong>Le tableau des contraintes</strong> : 4 lignes, la FP et 3 contraintes, chacune avec un <strong>critère</strong> et un <strong>niveau</strong>. C'est ce tableau que tu testeras au tournoi de classe.</li></ol>""",
    modele=tableau(["Fonction","Critère","Niveau","Flexibilité (option)"], 4),
    exemple="""<table><thead><tr><th>Fonction</th><th>Critère</th><th>Niveau</th></tr></thead><tbody>
<tr><td>FP : apporter un gobelet d'eau à chaque table</td><td>Gobelets livrés sans renverser</td><td>9 sur 10</td></tr>
<tr><td>FC1 : suivre la ligne au sol</td><td>Sorties de la ligne</td><td>0 sur le parcours</td></tr>
<tr><td>FC2 : laisser le capteur à ultrasons libre</td><td>Zone devant le capteur</td><td>oui / non (F0)</td></tr>
<tr><td>FC3 : économiser la batterie</td><td>Batterie utilisée pour 10 tables</td><td>moins de 5 %</td></tr></tbody></table>""",
    piege="« Rapide », « solide », « joli » ne sont pas des niveaux. Demande-toi : comment je le vérifierai pendant le tournoi ?"),
  T("B.ii","Mes idées : une stratégie et un instrument",
    f"""<p>Au moins <strong>deux idées</strong>, que quelqu'un d'autre comprend sans toi :</p>
<ul><li>une <strong>stratégie</strong> programmée et essayée dans le {SIMU} (programme enregistré en .json, capture des blocs) ;</li>
<li>un <strong>instrument</strong> en croquis annoté, avec la méthode du {ch(9)} : adaptabilité (comment il se fixe), principe de fonction (comment il marche), harmonie (il va avec le robot).</li></ul>
<p>Option très utile : une deuxième stratégie ou un deuxième instrument, pour pouvoir vraiment comparer.</p>"""),
  T("B.iii","Mon choix et mes raisons",
    """<p>Compare tes idées <strong>ligne par ligne</strong> avec ton tableau des contraintes, puis choisis. Donne au moins <strong>deux raisons</strong> tirées du tableau, et des mesures du simulateur si tu en as.</p>""",
    exemple="<p>« Nous gardons l'arrêt au capteur à ultrasons plutôt que le comptage des virages : dans le simulateur, il s'arrête à la bonne table 10 fois sur 10, contre 7 sur 10 (FP). Le porte-gobelets à 2 alvéoles pèse moins que celui à 4 (FC3). »</p>"),
  T("B.iv","L'organigramme de création et le dessin coté",
    """<h3>1. L'organigramme de création</h3>
<p>On découpe une création comme on partage le travail dans une équipe. Chaque partie s'appelle un <strong>système</strong>, ou un <strong>service</strong>. Un service fait ses tâches dans l'ordre, puis <strong>donne</strong> son résultat aux autres.</p>
<ol><li><strong>Nomme tes services</strong> : la stratégie, les déplacements, les capteurs, l’instrument, l’accessoire, le programme complet…</li>
<li><strong>Écris les tâches</strong> de chaque service, dans l'ordre.</li>
<li><strong>Relie les services.</strong> Demande-toi : « De quels services ai-je besoin avant de commencer celui-ci ? » S'il attend un autre service, il vient après : c'est <strong>en séquence</strong>. Si deux services ne s'attendent pas, ils avancent <strong>en parallèle</strong>.</li>
<li><strong>Note ce que chaque service donne</strong> : le nom du fichier, du bloc ou de la pièce, <strong>et</strong> ce que cela représente.</li></ol>
<p>Ici, n'écris ni temps, ni personnes : ce sera le plan d'action, en C.i.</p>""" + exemple_ouvert("L'organigramme de l'écurie d'Edem", organigramme(SERVICES) + """<p>Les services 2, 3, 4 et 5 avancent en parallèle : personne n'attend l'imprimante pour programmer. Le service 7 attend les services 4, 5 et 6 : on ne monte pas un robot sans programme ni instrument.</p>""")
    + """<h3>À toi : ton organigramme</h3><p>Remplis les cinq colonnes : ton organigramme se dessine tout seul. Recopie-le ensuite dans ton portfolio.</p><div class="orga-moi"></div>
<h3>2. Le dessin coté de l'instrument</h3>
<p>C'est le plan du service qui fabrique l'instrument. Dessine l'instrument choisi : vues orthogonales 2D ou perspective cotée, en mm, dans FreeCAD (mise en plan) ou à la main. Puis liste les <strong>exigences</strong> pour le fabriquer : matière, dimensions, vis ou clips, outils, accessoire fait main.</p>""",
    modele=tableau(["Ce qu'il faut","Quantité ou valeur","Pour quel service ?"], 3),
    piege="Laisse un peu de jeu pour l'impression 3D : une fente de 3,2 mm pour une pièce de 3 mm."),
 ],
 exo_titre="Vérifie ton B avec ce petit test, puis ta checklist.",
 exo=vf("Niveau vérifiable ?", [
   ("Le robot va vite.", "faux", "Donne une valeur : « moins de 2 min pour le parcours »."),
   ("Au moins 3 colis livrés sur 4.", "vrai", "On compte pendant le passage."),
   ("Le capteur de couleur reste visible : oui / non.", "vrai", "Un oui/non est un niveau."),
   ("L'instrument est solide.", "faux", "Précise : « ne se détache pas après 3 passages »." )]),
 diapos=["Diapo « Mon cahier des charges » (besoin, interacteurs, tableau)","Diapo « Mes idées » (capture du programme, croquis)","Diapo « Mon choix et mes raisons »","Diapo « Mon organigramme de création »","Diapo « Le dessin coté et les exigences »"],
 check=["Mon tableau a <strong>4 lignes</strong> avec des niveaux vérifiables.","Mon programme est <strong>enregistré</strong> (.json) et testé dans le simulateur.","Mon croquis montre comment l'instrument se fixe <strong>sans gêner les capteurs</strong>.","Mon choix donne au moins <strong>2 raisons</strong> liées au tableau.","Mon organigramme montre les <strong>services</strong>, leurs tâches et ce qui se fait <strong>en parallèle</strong>.","Mon dessin est <strong>coté en mm</strong> et j'ai listé les exigences."],
 rappels=(7, 8, 9, 4))

# ---------------------------------------------------------------- C
C = dict(fichier="projet-c.html", lettre="C", titre="Création", icone="🛠️", etiquette="C. Création · 4 h 30",
 intro="Les robots tournent entre les écuries : sans plan, on perd son tour. Tu organises, tu fabriques, tu règles, et tu notes ce qui change.",
 taches=[
  T("C.i","Le plan d'action de l'écurie",
    """<p>Reprends ton <strong>organigramme de création</strong> (B.iv) : les mêmes services et les mêmes tâches. Ajoute maintenant le temps, les personnes et les ressources. Une autre écurie doit pouvoir suivre ton plan.</p>
<ol><li><strong>Recopie</strong> chaque service et ses tâches, une tâche par ligne.</li>
<li><strong>Numérote l'ordre.</strong> Deux services en parallèle ont le même numéro.</li>
<li><strong>Complète</strong> : qui, combien de temps, avec quoi (robot, imprimante, outil).</li>
<li><strong>Écris « Finie quand… »</strong> : le résultat qui montre que la tâche est finie.</li></ol>
<p>Deux services en parallèle ne peuvent pas utiliser le même robot au même moment. Prévois ton tour de robot et l'impression hors cours.</p>""" + exemple_ouvert("Le plan de l'écurie d'Edem", plan_rempli(["Ordre","Service","Tâche","Qui ?","Temps prévu","Ressources","Finie quand… (à cocher)"], taches_du_plan(SERVICES, PLAN))),
    modele=tableau(["Ordre","Service","Tâche","Qui ?","Temps prévu","Ressources","Finie quand… (à cocher)"], 6)),
  T("C.ii","Je fabrique et je mets au point",
    f"""<p>Deux chantiers en parallèle :</p>
<ul><li><strong>L'instrument</strong> : imprimé en 3D en dehors des cours (2 h au plus, sinon une version à la main), monté sans abîmer le robot, et un accessoire fait main.</li>
<li><strong>Le programme</strong> : téléversé sur le vrai robot, puis réglé avec la méthode du {ch(5)} : même départ, batterie chargée, <strong>une seule valeur changée à la fois</strong>, 3 essais, un journal d'essais.</li></ul>""",
    modele=tableau(["Essai","Ce que j'ai changé","Résultat mesuré","Je garde ?"], 3)),
  T("C.iii","Je suis le plan",
    """<p>À chaque séance, coche dans la dernière colonne ce qui est fini et ajuste la suite. À la fin, le robot équipé doit être <strong>prêt pour le tournoi</strong> : batterie chargée, programme téléversé, instrument fixé.</p>"""),
  T("C.iv","Mes changements expliqués",
    """<p>Compare ce que tu as fait avec ton B : chaque changement de <strong>conception</strong> ou de <strong>plan</strong>, avec sa raison (une mesure, un essai raté, un problème de temps).</p>""",
    exemple="<p>« Sur la vraie table, le robot tournait trop court : nous avons réglé l'angle de 90° à 97° (3 essais sur 3). Le porte-gobelets touchait le capteur : nous l'avons reculé de 8 mm. L'impression a pris 2 h 10 : nous avons réduit le remplissage. »</p>"),
 ],
 exo_titre="Vérifie ton C avec ce petit test, puis ta checklist.",
 exo=vf("Bonne méthode ou pas ?", [
   ("Je change la vitesse et l'angle en même temps pour gagner du temps.", "faux", "Une seule valeur à la fois, sinon tu ne sais pas laquelle a compté."),
   ("Je refais chaque essai 3 fois.", "vrai", "Un seul essai peut tromper."),
   ("Chaque tâche du plan a un responsable.", "vrai", "Sinon personne ne la fait."),
   ("Je ne note que les essais réussis.", "faux", "Les essais ratés expliquent tes changements.")]),
 diapos=["Diapo « Notre plan d'action » (services, tâches et noms)","Diapo « Notre instrument » (photos : imprimé et fait main)","Diapo « Mon journal d'essais »","Diapo « Mes changements expliqués »"],
 check=["Mon plan reprend <strong>tous les services et toutes les tâches</strong> de mon organigramme.","Chaque tâche du plan a un <strong>responsable</strong> et un temps prévu.","L'impression dure <strong>2 h au plus</strong>.","J'ai changé <strong>une seule valeur</strong> à la fois pendant les essais.","J'ai expliqué au moins <strong>2 changements</strong>.","Le robot équipé est <strong>prêt</strong> (batterie chargée, programme téléversé)."],
 rappels=(5, 6, 9))

# ---------------------------------------------------------------- D
D = dict(fichier="projet-d.html", lettre="D", titre="Tournoi et évaluation", icone="🧪", etiquette="D. Évaluation · tournoi 2 h + évaluation 1 h",
 intro="Le <strong>tournoi de classe</strong> te donne tes données : chaque écurie passe plusieurs fois, dans les mêmes conditions. Ensuite, tu juges ton robot avec ces mesures.",
 taches=[
  T("D.i","Mes tests pendant le tournoi de classe",
    """<p>Avant le tournoi, prépare une fiche de mesures : pour <strong>chaque ligne de ton tableau des contraintes</strong>, ce que tu mesures, comment, combien de fois. Pendant le tournoi : au moins <strong>2 passages</strong>, et l'avis de la classe et du jury, sans noms.</p>
<p>En cas de panne ou d'absence, fais tes tests dans le simulateur ou à une autre séance, et dis-le.</p>""",
    modele=tableau(["Ligne du tableau","Ce que je mesure","Comment","Passage 1","Passage 2"], 4)),
  T("D.ii","Ma solution réussit-elle ?",
    """<p>Pour chaque ligne du tableau : le résultat mesuré et <strong>respecté, en partie ou non</strong>. Puis explique pourquoi : la cause d'une réussite, la cause d'un échec.</p>""",
    exemple="<p>« FP : 8 gobelets livrés sur 10, sous notre niveau de 9 (en partie) : les gobelets glissaient dans les virages. FC1 : 0 sortie de ligne (respecté). FC3 : 4 % de batterie pour 10 tables (respecté). »</p>"),
  T("D.iii","Mes améliorations",
    """<p>Au moins <strong>deux améliorations</strong> précises, chacune justifiée par une mesure, pour le tournoi. Elles parlent du robot équipé, pas de ce que tu aurais dû faire.</p>""",
    modele="<p>Pour le tournoi, je … parce que pendant le tournoi de classe, … (mesure).</p>"),
  T("D.iv","L'impact et les méthodes de production",
    """<p>Deux parties :</p>
<ol><li><strong>L'impact sur le public</strong> : qu'ont dit la classe et le jury ? Notre robot équipé répond-il à l'attente de l'agence ?</li>
<li><strong>Les méthodes de production</strong> : compare simulateur et vrai robot, puis fabrication à la main et impression 3D, avec des mesures (temps, nombre d'essais, résultat). L'innovation a-t-elle changé ta façon de produire ? C'est ta réponse à l'énoncé de recherche.</li></ol>""",
    exemple="<p>« Le simulateur nous a permis 15 essais en 20 minutes, contre 4 sur le vrai robot. Mais seul le vrai robot a montré que les gobelets glissaient. La nappe faite main a pris 10 minutes, le porte-gobelets imprimé 1 h 40, mais il est plus précis. »</p>"),
 ],
 exo_titre="Vérifie ton D avec ce petit test, puis ta checklist. Ensuite, relis et dépose ton portfolio.",
 exo=vf("Bonne évaluation ou pas ?", [
   ("Notre robot est réussi parce que le jury a applaudi.", "faux", "Il faut une mesure reliée à une ligne du tableau."),
   ("Passage 2 : 4 colis sur 4 en 1 min 55, niveau respecté.", "vrai", "Une mesure, un niveau, un verdict."),
   ("Amélioration : on aurait dû mieux s'organiser.", "faux", "Une amélioration parle du robot équipé."),
   ("Je compare simulateur et vrai robot avec des chiffres.", "vrai", "C'est ce qui permet d'explorer l'énoncé de recherche.")]),
 diapos=["Diapo « Mes tests et mes mesures au tournoi »","Diapo « Mon tableau des contraintes vérifié »","Diapo « Mes améliorations »","Diapo « L'impact et deux méthodes de production comparées »"],
 check=["J'ai fait au moins <strong>2 passages</strong> et une mesure pour chaque ligne.","Chaque ligne du tableau a un <strong>verdict</strong> et une <strong>cause</strong>.","Mes améliorations parlent de la <strong>solution</strong>, avec une mesure.","Ma comparaison des méthodes donne <strong>2 exemples chiffrés</strong>.","Mon portfolio est <strong>relu</strong> et <strong>déposé</strong>."],
 rappels=(8, 5))

U.ecrire("projet.html", U.page_accueil(accueil))
for c in (A, B, C, D):
    U.ecrire(c["fichier"], U.page_critere(c))
