# Note de reprise · PEI-3 Unités 3 & 4 · Cinéma et héros (défi robotique, mBot2)

État au 2 décembre 2026. Note écrite pour reprendre le travail depuis un autre compte.

## Ce que Pat a décidé

- **Ne pas toucher aux données conceptuelles de la fiche consigne** : titre « Cinéma et héros », énoncé « Les innovations influencent les méthodes de production », concept clé Développement, concept connexe Innovation, contexte mondial Innovation scientifique et technique, 22 h, fin le 25 février. On ne change que le **contenu**, le **produit** et le **GRASPS**.
- **L'élève ne conçoit pas le robot.** Il le **programme** (mBlock, blocs) et l'**équipe d'instruments imprimés en 3D** (Tinkercad ou FreeCAD, suite de l'U1&2 « Ma canne »). Robots : quelques **mBot2** (Makeblock).
- **Problème** : « Notre classe organise un tournoi de robots, et rien n'est prêt : notre mBot2 n'a ni programme, ni instrument, ni design. » (pas « nous voulons gagner »).
- **Contexte (GRASPS)** : une écurie de robots répond à l'annonce d'une agence de jeux qui cherche les robots les mieux programmés et les mieux équipés pour conquérir son arène. Le G met en parallèle « les robots changent la manière de jouer des jeunes » et la comparaison de deux méthodes de production (programmer par essais sur le robot ou tester d'abord dans un simulateur ; fabriquer un instrument à la main ou l'imprimer en 3D), « et explorera donc l'énoncé de recherche ».
- **Rester générique** dans la fiche : pas de détails du Défi robotique ZAC (les règles changent chaque année).
- **L'unité se joue en classe** : tournoi de classe avec jury (« la classe et le jury du tournoi » dans le A du GRASPS). Les meilleurs et les plus motivés iront ensuite au défi inter-écoles. Chaque élève suit le cycle de conception (portfolio A à D) ; le tournoi ne compte pas dans la note, ses résultats servent de données de test en D.
- La **vidéo YouTube** 5jdB41tjr8U sert à présenter le vrai défi aux élèves (lancement de l'unité).
- **Les 4 épreuves du défi** :
  1. *Robot chercheur de fromage* : seul (ou avec des extensions prévues par l'équipe), dans un labyrinthe en bois, trouver l'autre bout où attend un morceau de fromage.
  2. *Robot facteur* : avec les extensions faites, amener des colis colorés chez des personnes (maison de la même couleur). Télécommande sur smartphone, éventuellement avec des actions préprogrammées.
  3. *Robot danse* (par envoi d'une vidéo) : deux robots ou plus dansent sur une musique.
  4. *BÔ robot* : le robot le plus élégant avec l'équipe la plus pro.
- **À intégrer dans le cours** : les compétences de technologie (AEFE = programme français du cycle 4, BO n° 9 du 29/02/2024) ; en **A** un contexte « dépenser le moins d'énergie possible » pour apprendre la chaîne d'énergie, avec mesure de l'énergie dépensée sur un parcours ; en **B** un cahier des charges **sans « bête à cornes » ni « pieuvre »** (noms abandonnés). Aucun texte officiel trouvé sur les nouveaux noms : par défaut « expression du besoin » et « diagramme des interacteurs » (à confirmer par Pat). Une **séance de rétro-ingénierie** du mBot2 (A(iii)) : qui fait quoi, ce qu'on peut améliorer, ce à quoi il faut être vigilant.
- Habitudes de Pat : écrire en français, liens en clair, pas de longues listes de questions (décider par défaut et le signaler), ne pas aller trop loin sans demander, rien sur le site public sans accord.

## Ce qui est fait

| Élément | Où | État |
|---|---|---|
| Fiche consigne adaptée (Word + PDF, gabarit de Pat) | `PEI3 Design U3 FC - defi robotique.docx/.pdf` | à relire par Pat |
| Page 3D de rétro-ingénierie du mBot2 (éclaté, fiche « qui fait quoi » par pièce, tableau élève) + modèle simplifié STEP/STL | dossier `retro-ingenierie/` | cotes approchées sauf CyberPi 84 × 35 × 13 mm |
| **Simulateur mBot2** (Blockly, blocs façon mBlock) | dépôt, branche `claude/project-thread-4yiqeu` : `fr/pei3/robots/simulateur.html`, sources `outils/simulateur/` | **pas sur main** ; Pat le testera, « on finalisera après » |
| Aperçu autonome du simulateur (un seul fichier HTML) | `simulateur-mbot2-apercu.html` | à jour |
| Plan du cours v2 (11 séances, 22 h, critères + compétences) | `plan/unite3-pei3-robots.md` | v2 du 3 déc. après relecture de Pat, en attente de validation |

### Le simulateur en bref
- Terrains : *Fromage* (3 labyrinthes de cases de 30 cm), *Facteur* (colis au dépôt ou placés au hasard, 4 maisons de couleur, routes noires, télécommande flèches + touches 1 à 4, pince avec capteur de couleur), *Danse* (2 ou 3 robots, même programme, 100 battements/min, bloc « numéro de ce robot »), *Piste* (suivi de ligne). BÔ robot : pas de simulateur (jugé sur le vrai robot).
- Blocs : mouvements (temps, cm, degrés, puissance moteurs), capteurs (ultrasons, 4 sondes L2 L1 R1 R2, couleur, écart à la ligne, batterie, énergie, minuteur), pince, LED, écran, notes, contrôle, opérateurs, variables.
- **Énergie** : estimation en joules et % de batterie (2500 mAh × 3,7 V) ; constantes dans `src/simulation.js` (`ENERGIE`).
- Travail gardé dans le navigateur + Enregistrer/Ouvrir en .json. Construire : `cd outils/simulateur && npm install && npm run build` (écrit `commun/simulateur-mbot2.js`).
- Dimensions des terrains = choix de classe ; les plans officiels du défi sont sur l'espace Orion de Pat (non reçus).

## Ce qui reste à faire

1. Faire valider le plan du cours par Pat, puis écrire les pages du cours (comme pour le PEI-1 : un fichier par séance, générés par scripts).
2. Finaliser le simulateur avec Pat (après ses essais), puis le publier sur main avec son accord.
3. Si Pat donne les vrais noms qui remplacent la bête à cornes et la pieuvre, les utiliser en B.
4. Éventuellement : vraies cotes du mBot2 mesurées en classe pour corriger le modèle 3D.

## Mise à jour du 3 décembre (relecture du plan par Pat)

- **Ajout d'une séance 2 « Mon défi, c'est quoi exactement ? Les règles à la loupe »** (Pat : « plan de recherche » refroidit, ne pas employer ce mot devant les élèves) juste après le lancement : pour chaque épreuve, que dois-je faire exactement, quelles sont les règles. C'est le A(ii).
- **La rétro-ingénierie devient la séance 3 « Mission MacGyver : que sait faire notre robot, et que lui manque-t-il ? »** (2 h, « super important » pour Pat) : ce que le robot sait faire, ce que je peux faire avec lui, ce qu'il faut ajouter ou améliorer. A(iii) et A(iv).
- **Le « défi énergie » est retiré** : il n'est pas demandé dans le défi. La chaîne d'énergie reste vue en séance 3 (programme de technologie). Le compteur d'énergie du simulateur reste, sans séance dédiée.

## Mise à jour du 3 décembre (suite) : plan v3

- **Le cours suit un défi d'entraînement guidé** : « Mission rover : sauver la base martienne » (champ de roches au hasard avec ultrasons, échantillon ramené avec une pelle 3D à la télécommande, signal lumineux et sonore en rythme, habillage du rover). **Le vrai défi (règlement, terrains, vidéo) n'est découvert qu'au projet** (séance 6).
- **Deux types de robots** pour élargir la Mission MacGyver (second robot à préciser par Pat).
- Simulateur : ajouter les terrains rover pour la page du cours ; garder les terrains du vrai défi pour la page Projet seulement.
- Plan complet : `plan/unite3-pei3-robots.md` (v3).

## 3 décembre : temps d'impression (demande de Pat)

L'impression 3D se fait hors cours et n'est pas comptée dans les 22 h. Réalisation : 5 h 30 → 4 h. Temps libéré : séance 7 passe à 2 h 30 (+30 min d'essais au simulateur) et une « Répétition générale » de 1 h avant le tournoi.

## 3 décembre : lecture des règlements (demande de Pat)

« Ma mission, c'est quoi exactement ? » passe à 2 h (lecture des 4 règlements en équipes d'experts) et le lancement du projet à 2 h 30. Pris sur : lancement rover 30 min, séance 7 2 h, répétition générale 30 min, marge 30 min.

## 3 décembre (soir) : pages du cours réécrites (feu vert de Pat sur le plan)

9 cours sur la mission rover (fr/pei3/robots/01 à 09, générés par outils/generation/pei3/c01…c09) : 1 lancement, 2 règles à la loupe, 3 Mission MacGyver (mBot2 + ELEGOO, fiche ELEGOO à vérifier à l'achat), 4 simulateur (champ de roches), 5 vrai robot, 6 télécommande + signal, 7 besoin et interacteurs, 8 tableau des contraintes, 9 objet utile à un autre. Projet : vrai défi, 14 h, lien simulateur.html?defi (terrains du vrai défi). Aperçus : /mnt/project-files/pei3-defi-robotique/apercu-cours/. Rien sur main.
