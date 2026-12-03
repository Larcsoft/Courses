# Génération des pages du cours PEI 2 « Créer un site web » (unités 3 et 4 · Interactions)

Depuis `fr/pei2/sites-web` :

    python3 ../../../outils/generation/pei2/chN.py     # N = 1 à 7 → 0N-….html
    python3 ../../../outils/generation/pei2/boite.py   # → boite-a-composants.html

- `gabarit.py` : en-tête, menus, scripts communs, bilan « Je sais… », blocs de code colorés.
- Mise en page PLEINE LARGEUR : `commun/themes/atelier-web.css` (chargé après atelier-graphique.css).
- Atelier de code (code à gauche, résultat à droite) : `commun/atelier-code.js` + `.css`.
- Boîte à composants : `commun/boite-composants.js` + `.css`, liste dans `fr/pei2/sites-web/composants/liste.js`.
- Un composant = un fichier `composants/<id>.html` : commentaire de présentation (Composant, Sert à, Pour, Niveau,
  Tu peux changer (séparés par ·), Défi, Attention), puis `<style>`, puis le HTML. Classes préfixées par le nom du composant,
  couleurs et polices par les réglages `var(--couleur-principale)`…, aucun JavaScript.
- Squelette de page : `composants/squelette.html` (marques 📋 où l'atelier insère CSS et HTML).
- Plan de l'unité : pas de plan écrit ; sources de l'enseignant (présentation, AC) dans Creation\U3\PEI-2 - Communautés virtuelles sur son PC. Ch. 8 boîtier et 9 Tinkercad = la boîte à messages bienveillants de la classe, sans électronique (choix de l'enseignant, 2026-12-02) ; ch. 10 recherche (A), ch. 11 cahier des charges (B).
- Page Projet : `projet.py` (modèle du PEI 1).
- Présentation (index.html) et activité conceptuelle : `presentation.py`, contenu repris de la présentation et de la fiche élève de l'enseignant (jamais la fiche enseignant ni la correction : dépôt public).
- Éditeur de composants (petit outil de code pour les élèves) : `fr/pei2/sites-web/editeur.html` + `commun/editeur-composants.js` + `.css` (blocs ajoutés, déplacés, enlevés ; un bloc édité à la fois ; aperçu cliquable ; travail gardé dans le navigateur, rien n'est envoyé).
