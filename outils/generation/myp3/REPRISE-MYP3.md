# Note de reprise · MYP 3 « Cinema and heroes » (version anglaise du PEI 3 robots)

Écrire en français à Pat. Rien en ligne (main) sans son feu vert.

## Où est le travail
- Branche `claude/project-thread-0rgfi4` (fusionne la branche PEI-3 `claude/project-thread-4yiqeu` : cours « mission rover », simulateur, règlements).
- Site anglais : `en/myp3/robots/`. Générateurs : `outils/generation/myp3/` (un .py par cours, même structure que `outils/generation/pei3/`, textes traduits ; `assemble.sh` reprend les styles du fichier FR et ajoute le corps anglais).
- Générer, depuis `en/myp3/robots` : `python3 ../../../outils/generation/myp3/c01_mission.py 01-rover-mission.html` (idem c02…c09, noms de fichiers dans `chapitres.js`).

## Décisions
- Termes IB : statement of inquiry, design brief, research plan, design specification, criteria A–D.
- Titre de l'unité inchangé : « Cinema and heroes » (fichiers de Pat).
- Présentation et activité conceptuelle : reprises TELLES QUELLES des versions anglaises de Pat (D:\- Claude\BureauVirtuel\Creation\U3\MYP-3 - Cinema and heroes), comme pour le PEI-3 (ac_import.py) : seules les phrases sur l'ancienne tâche finale (bande-annonce) sont adaptées au tournoi de robots. Pas d'adresse de l'école dans le dépôt public (lien Google Sites et nom de l'école retirés).
- Vocabulaire B : statement of need, interactor diagram, main function (MF), constraint function (CF), table of constraints and criteria (criterion, level, flexibility F0–F3).
- Simulateur bilingue : `outils/simulateur/src/langue.js` (anglais si `<html lang="en">`) ; `npm run build` réécrit `commun/simulateur-mbot2.js` (FR et EN).
- Projet : demande de Pat (2026-12-04) : page « The project » + une page par critère A, B, C, D (modèle des pages Projet U3&4 de la branche `claude/project-thread-0whil8`, `outils/generation/projet_criteres.py`).

## État (2026-12-04)
- [x] Simulateur bilingue
- [x] 9 cours traduits (01-rover-mission … 09-useful-object)
- [ ] unite.js, chapitres.js, course.html
- [ ] Projet : project.html + project-a/b/c/d.html
- [ ] Règlements PDF anglais (rules/), page 3D reverse-engineering.html, simulator.html, files/ (STEP)
- [ ] Présentation (index.html) et conceptual-activity.html
- [ ] Aperçus PNG dans /mnt/project-files/myp3-cinema-heroes/ et iframe dans /mnt/project-files/iframes/
