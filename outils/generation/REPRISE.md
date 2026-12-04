# Reprise du travail : unités 3 & 4 « Expression des émotions » (PEI 1 Design)

Note laissée le 2026-12-01 pour reprendre avec un autre compte. Écrire en français.

## Ce qui est en ligne (https://larcsoft.github.io/Courses/fr/pei1/design-graphique/)
- Présentation (index.html), Activité conceptuelle, Sommaire du cours (cours.html), Projet (projet.html).
- Chapitres 1 à 9 (01-elements … 09-methode.html). Intégration Google Sites : une seule iframe sur index.html?complet.

## Fait le 2026-12-01 : chapitre 9 séparé en deux (demande de l'enseignant·e)
Étapes 1 à 5 faites (09-recherche.html, 10-cahier-des-charges.html, chapitres.js, projet.py, 09-methode.html supprimé). Reste : étape 6 (plan de l'unité, document hors dépôt) et signaler à l'enseignant·e que le cours passe à environ 10 h 30.

### Description de la tâche (pour mémoire)
Objectif : bien distinguer deux objectifs, avec une démarche logique, déduite de l'infographie.
1. **Chapitre 9 · Le plan de recherche (critère A, aspect ii)** : en partant de la **mission** d'une infographie de sensibilisation (faire comprendre, convaincre, faire ressentir, donner envie d'agir, pour un public) et de sa **composition** (titre, donnée clé, visuels/pictogrammes, source, + public, + forme), l'élève **déduit** une question de recherche par partie, puis construit son plan de recherche (tableau : question · partie · où chercher · ce que j'ai trouvé + source).
   → **Déjà écrit** : `ch9.py` (dans ce dossier). Fichier à générer : `09-recherche.html`.
2. **Chapitre 10 · Le cahier des charges et la maquette (critère B)** : écrit (`ch10.py` → `10-cahier-des-charges.html`). Contenu prévu :
   - Définition : un cahier des charges liste ce que le produit **doit faire** (sa fonction principale) et ce qu'il **doit respecter** (ses contraintes).
   - Méthode : (a) **fonction principale** en une phrase, déduite de la nature d'une infographie et de la recherche : « Mon infographie doit faire comprendre [message] à [public] pour [émotion / action] » ; (b) **contraintes**, déduites de ce qu'est une infographie et des chapitres 2 à 7 : public (lisibilité, mots simples), contenu obligatoire (titre, donnée clé, 3 pictogrammes, source), forme graphique (3 couleurs max, 2 polices max, contraste, grille), format et technique (vertical, Canva ou Word, export PDF/PNG, images libres), temps (4 h de réalisation), émotion. (c) Une contrainte doit être **vérifiable** (« 3 couleurs maximum » oui, « jolie » non).
   - Petit outil interactif : construire la phrase de fonction principale + tableau des contraintes à recopier.
   - Puis croquis (3 différents), choix justifié, maquette annotée : reprendre le schéma SVG de maquette et la checklist de `ch9_ancien_methode.py`.
   - Exercices : qcm (meilleure fonction principale), associer (contrainte → catégorie), vraifaux (contrainte vérifiable ou non), checklist de maquette. Cahier : cahier des charges + maquette d'entraînement (défi « énergie à la maison »).
   - Durées : 45 min pour chacun des chapitres 9 et 10 (le cours passe à environ 10 h 30 ; à signaler à l'enseignant·e).

## Étapes pour finir
1. Copier `gabarit.py` et les `chN.py` dans un même dossier, puis depuis `fr/pei1/design-graphique` : `python3 ch9.py 09-recherche.html` et `python3 ch10.py 10-cahier-des-charges.html`.
2. `chapitres.js` : remplacer la ligne 09-methode par deux lignes :
   `{ fichier:"09-recherche.html", court:"Recherche", titre:"Le plan de recherche", pret:true },`
   `{ fichier:"10-cahier-des-charges.html", court:"Cahier des charges", titre:"Le cahier des charges et la maquette", pret:true }`
   puis `git rm 09-methode.html`. (« Chapitre X sur N » et le sommaire se mettent à jour seuls.)
3. `projet.py` : ajouter 10 dans les dictionnaires CH et NOM ; étape 2 → rappel(10, 3, 4) ; étape 4 → rappel(10) ; puis `python3 projet.py`.
4. Vérifier avec un serveur local (`python3 -m http.server 8782` à la racine) et une capture Playwright (modèle : `v5.js`), sans erreur console.
5. Commit, `git push origin main`, vérifier que l'action GitHub Pages est « success ».
6. Mettre à jour le plan de l'unité (tableau des chapitres : 10 chapitres).

## Règles de l'enseignant·e
- Français simple (élèves de 11-12 ans), liens donnés en clair, pas de longues listes de questions : décider et le signaler.
- Dépôt public : aucune adresse de l'école, ni fiche enseignant, ni corrigé, ni donnée d'élève (la publication est bloquée sinon).
- Couleurs (mise à jour 2026-12-04) : bleu école #204394 et bleu clair du logo #25AAE2, angles droits, plus d'orange, pas de rose. Voir `outils/style/REPRISE-STYLE.md`. Canva en priorité, Word en alternative, Paint.net pour les images.
- Sommatives : 2 × 1 h 30, à part des 10 h de cours et des 10 h de projet.
- Photos : licence libre (Wikimedia Commons), crédit sous la photo et dans images/CREDITS.md.
- Facultatif ensuite : modèle de portfolio Google Slides, photos des autres chapitres, fiche sources/G4-pictogrammes.html au nouveau style.

## Structure d'un chapitre
Sections dans l'ordre, avec ces id : commencer, essentiel, a-ecrire (.cahier), exercices (avec <span class="score">), exercice-cahier (.consigne), plus-loin (details.loin), puis bilan(). Exercices déclaratifs (commun/exercices.js) : div.exo data-type = qcm | vraifaux | associer | ordre.
