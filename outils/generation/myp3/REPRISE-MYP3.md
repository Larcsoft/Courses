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

## Fichiers du site (en/myp3/robots)
- index.html (présentation : texte anglais de Pat ; seules « Final task » et « Unit content » suivent le tournoi de robots, comme la version FR), conceptual-activity.html (`ac_import_en.py` + `ac_tete_en.html` depuis la fiche élève anglaise de Pat).
- course.html, 01-rover-mission … 09-useful-object.html (c01…c09), chapitres.js, unite.js.
- project.html + project-a/b/c/d.html (`projet.py`, module `projet_criteres_en.py` = version anglaise de `outils/generation/projet_criteres.py` de la branche claude/project-thread-0whil8). Fil rouge : l'équipe d'Edem, robot porte-gobelets de la kermesse (autre contexte).
- simulator.html (simulateur bilingue ; `?defi` = terrains du vrai défi), reverse-engineering.html (page 3D, textes traduits), files/*.step, rules/rules-1…4.pdf (`rules/rules.py` puis impression PDF avec Chromium), images/.
- Aperçus : /mnt/project-files/myp3-cinema-heroes/apercus/ ; iframe : /mnt/project-files/iframes/myp3-cinema-heroes-iframe.txt (index.html?complet).

## État (2026-12-04, fin d'après-midi)
- [x] Simulateur bilingue (corrigé : `t` masqué dans main.js → import renommé `tr`) ; FR et EN testés (programme qui roule, aucune erreur).
- [x] 9 cours, sommaire, menus, projet A-D, règlements PDF, page 3D, présentation, activité conceptuelle.
- [ ] Relecture de Pat, puis feu vert pour publier sur main (avec la branche PEI-3 4yiqeu, qu'elle contient).
- [ ] Le FR PEI-3 n'a pas encore son projet « mission rover » découpé par critère : le même découpage peut être porté en français si Pat le veut.
