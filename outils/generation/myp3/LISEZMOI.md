# Site MYP 3 « Cinema and heroes » (robots mBot2), version anglaise du PEI 3 « Cinéma et héros »

Dossier du site : `en/myp3/robots`. Tout se lance depuis ce dossier.

    python3 ../../../outils/generation/myp3/all.py          # les 9 cours + les pages Projet
    python3 ../../../outils/generation/myp3/ac_import.py "<MYP-3 - Cinema and heroes - student sheet.html>" conceptual-activity.html
    python3 ../../../outils/generation/myp3/regulations/regulations.py /tmp/rules   # puis impression en PDF avec Chrome (voir l'en-tête du script)

- Même structure, mêmes cours et même projet que le PEI 3 (`outils/generation/pei3`), traduits en anglais. Quand une page française change, refaire la même modification ici.
- Activité conceptuelle : fiche élève anglaise de l'enseignant (Creation\U3\MYP-3 - Cinema and heroes), reprise telle quelle ; seules l'étape 2 de l'induction et la partie 4 sont adaptées au tournoi de robots (comme en français). Jamais la fiche enseignant ni le corrigé.
- `index.html`, `course.html`, `simulator.html` et `reverse-engineering.html` sont traduits à la main depuis les pages françaises (pas de générateur côté français non plus).
- Le simulateur est le même fichier (`commun/simulateur-mbot2.js`) : il passe en anglais tout seul quand la page a `<html lang="en">` (`outils/simulateur/src/langue.js`).
- Termes : statement of inquiry, key concept, related concept, global context ; statement of need, interactor diagram, main function (MF), constraint function (CF), table of constraints and criteria ; « écurie » = team.
- Intitulés officiels du projet : guide de design PEI/MYP, année 3.
