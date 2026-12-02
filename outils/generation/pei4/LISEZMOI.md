# Génération des pages du cours PEI 4 « La Ferme des animaux » (unité 3 : base de données et jeu)

Depuis `fr/pei4/jeu-base-de-donnees` :

    python3 ../../../outils/generation/pei4/presentation.py   # index.html + activite-conceptuelle.html
    python3 ../../../outils/generation/pei4/chN.py            # N = 1 à 11
    python3 ../../../outils/generation/pei4/projet.py         # projet.html
    python3 ../../../outils/generation/pei4/fichiers.py       # fichiers/ (classeur Excel de départ, écran maître Python)

- `gabarit.py` : modèle du PEI 2 (pleine largeur) + petites fonctions (section, cahier, exercices qcm/vraifaux/associer/ordre, ex_cahier, plus_loin).
- `donnees.py` : personnages et questions d'exemple (noms de la traduction de Jean Quéval), utilisés par les chapitres 2 et 9 et le classeur.
- Présentation et activité conceptuelle : texte repris tel quel des fichiers de l'enseignant (Creation\U3\PEI-4 - La Ferme des animaux : présentation et fiche élève). Jamais la fiche enseignant ni la correction (dépôt public).
- Chapitres : 1 propagande et IA · 2 tableaux croisés (Excel) · 3 Merise · 4 Access (quiz + cartes) · 5 recherche et user stories (A) · 6 règles du jeu · 7 interfaces ordinateur/téléphone · 8 cahier des charges (B) · 9 boucle de jeu (algorithmique, mini-quiz interactif) · 10 base en ligne (Supabase, Thunkable, Python, quiz buzzer multi-appareils) · 11 animaux en 3D (Tinkercad, clé gravée, moulin du hasard).
- Préparation du professeur (Supabase SQL, base Access modèle) : hors dépôt, dans les fichiers du projet (pei4-ferme-des-animaux/).
