# Génération des pages du cours MYP 4 « Legacy » (version anglaise du PEI 4 « Héritage »)

Depuis `en/myp4/database-game` :

    python3 ../../../outils/generation/myp4/presentation.py   # index.html + conceptual-activity.html
    python3 ../../../outils/generation/myp4/chN.py            # N = 1 à 11
    python3 ../../../outils/generation/myp4/projet.py         # project.html (à lancer après presentation.py)
    python3 ../../../outils/generation/myp4/fichiers.py       # files/ (classeur Excel de départ, écran maître Python)

- Même structure, même style et mêmes chapitres que le PEI 4 (`outils/generation/pei4`), traduits en anglais (lang="en" : les menus et exercices communs passent en anglais tout seuls).
- Termes IB : statement of inquiry, key concept, related concept, global context, design brief, research plan, design specification, criteria A Inquiring and analysing, B Developing ideas, C Creating the solution, D Evaluating.
- Noms des personnages : noms anglais d'Orwell (Napoleon, Snowball, Squealer, Old Major, Boxer, Moses, Mr Jones).
- Présentation et activité conceptuelle : texte repris tel quel des fichiers anglais de l'enseignant (Creation\U3\MYP-4 - Legacy : presentation, student sheet). Les sources de l'activité anglaise sont différentes de la version française (History Hit, Simple English Wikipedia, Michigan Public / Auchter, NCMA / El Anatsui). Jamais la fiche enseignant ni le corrigé.
- Merise en anglais : qualifié = subject, qualifiants = qualifiers ; MCD = CDM, MLD = LDM ; clés étrangères Ref_IdX gardées.
- Base en ligne : tables en anglais (questions.question/right_answer/wrong1/wrong2/team, scores, game, buzz). Script SQL pour le professeur : fichiers du projet, myp4-legacy/supabase-class-en.sql (hors dépôt).
- Quand une page française change, refaire la même modification ici.
