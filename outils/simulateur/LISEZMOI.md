# Simulateur mBot2 (Design PEI 3 · robots en classe)

Page : `fr/pei3/robots/simulateur.html`. Programme par blocs façon mBlock (Blockly), mBot2 vu de dessus.

- `src/blocs.js` : blocs (noms proches de mBlock) et traduction en JavaScript.
- `src/simulation.js` : moteurs, capteurs (ultrasons, quadruple RGB), LED, écran, son, **estimation de l'énergie** (valeurs dans `ENERGIE`).
- `src/monde.js` : épreuves version classe (fromage/labyrinthe, facteur, danse, piste d'entraînement). Les cotes sont des choix de classe, pas celles du Défi officiel.
- `src/exemples.js` : programmes de départ.
- `src/rendu.js`, `src/main.js` : dessin et interface.

Construire : `npm install` puis `npm run build` (écrit `commun/simulateur-mbot2.js`). Icônes Blockly : `commun/blockly-media/`.
Le travail des élèves est gardé dans le navigateur (localStorage) et peut être enregistré en fichier .json.
