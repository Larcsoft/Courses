# Reprise : sites MYP (anglais) — état au 4 décembre 2026

Fichier pour reprendre le travail avec un autre compte Claude. À lire en premier.

## Ce qui est demandé (Pat)
Faire, pour chaque site PEI (français) de l'unité 3&4, le site MYP identique en anglais,
avec les termes habituels de l'IB. On traduit ; on ne change pas le contenu.

## État
| Niveau | Dossier | Où | État |
|---|---|---|---|
| MYP-1 « Expression of emotions » | en/myp1/graphic-design/ | **en ligne** (main) | cours 1-10, présentation, activité conceptuelle, projet (ancienne page unique) |
| MYP-2 « Interactions » | en/myp2/websites/ | branche `claude/project-thread-o6sma3` | complet ; **pas sur main : Pat veut le relire d'abord** |
| MYP-3 « Cinema and heroes » | — | autre fil (à partir de la branche PEI-3 `claude/project-thread-4yiqeu`, version « mission rover ») | en cours ailleurs |
| MYP-4 « Legacy » | en/myp4/database-game/ | **en ligne** (main) | cours 1-11, présentation, activité conceptuelle, projet (ancienne page unique) |

Pages Projet « accueil + une page par critère » (project.html, project-a.html … project-d.html), traduites des pages PEI
(générateur `outils/generation/projet_criteres.py`) avec `outils/traduction-myp/projet/tp.py` :
- MYP-2 : fait (liste `projet/myp2.py`, source fr/pei2/sites-web/projet*.html de main), sur la branche, pas sur main.
- MYP-1 et MYP-4 : confiés à un autre fil (« Enrichir les pages Projet U3&4 »). Une traduction MYP-1 existe déjà : `projet/myp1.py`
  (faite sur les pages PEI-1 de la branche 0whil8 ; à revérifier si les pages FR ont changé) ; résultat dans /mnt/project-files/myp-reprise/projet-myp1-traduit/.
- Quand une page FR change : `python3 tp.py x myp2 <dossier des 5 pages FR>` montre la liste ; corriger `myp2.py` (même ordre), puis `tp.py a`.

## Règles de Pat (à respecter)
- Rien sur `main` sans l'accord explicite de Pat. Le workflow « Publier le site » publie main sur GitHub Pages.
- Ne jamais changer un titre d'unité ni les données conceptuelles (énoncé de recherche, concepts, contexte mondial).
- Unité PEI-2 / MYP-2 = « Interactions » (jamais « communautés virtuelles »).
- **Présentation et activité conceptuelle : ne pas traduire depuis le français.** Reprendre telles quelles les versions anglaises de Pat :
  `D:\- Claude\BureauVirtuel\Creation\U3\MYP-x - <titre>` (presentation, student sheet, images). Jamais la fiche enseignant ni le corrigé.
  Ne pas recopier le pied de page de l'école ni ses liens Google Sites (le workflow bloque toute adresse de l'école).
- Choix tranchés par Pat : MYP-2 concept connexe = **Collaboration** (pas Sustainability) ; MYP-1 logiciel = **Paint.net** (pas Photofiltre) ;
  MYP-4 concept connexe = **Perspective** ; concept clé MYP-2 = **Communities**.
- Exemples des pages Projet : toujours dans un autre contexte que le projet de l'élève (anti-plagiat).

## Termes IB
statement of inquiry, key concept, related concept, global context, design brief, research plan, design specification,
criterion A Inquiring and analysing, B Developing ideas, C Creating the solution, D Evaluating ; portfolio ; checklist.

## Méthode technique
- Les JS communs (commun/atelier-code.js, boite-composants.js, editeur-composants.js, menus.js) sont bilingues :
  `lang="en"` sur la page suffit (fonction `T(fr, en)`).
- `outil.py` : traduction segment par segment d'une page HTML.
  - `python3 outil.py x page.html` liste les segments à traduire.
  - `python3 outil.py a page-fr.html liste.py page-en.html` applique une liste (dictionnaire FR → EN ; option RENOMME pour les liens, POST pour les retouches).
- Listes : `enNN.py`, `encours.py`, `enprojet.py`, `en_act1.py`, `en_idx1.py` (MYP-1) ; `p2*.py`, `en_act2.py`, `en_idx2.py`, `p2ren.py` (MYP-2) ;
  `js_*.py` (passage des JS communs en bilingue, déjà appliqué). MYP-4 a ses propres générateurs : `outils/generation/myp4/`.
- Vérification : `python3 -m http.server 8765` à la racine du dépôt, puis `node v5.js` (Playwright : menu, erreurs JS, 404, restes de français).
- Codes iframe pour Google Sites : `/mnt/project-files/iframes/` (pointent sur `index.html?complet`).
- Le menu de l'unité est dans `unite.js` de chaque site (Presentation, Conceptual activity, Course, [Component box, Editor], Project).
