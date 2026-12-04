# Reprise : pages Projet U3&4 « une page par critère » (mise à jour 2026-12-04)

À lire en premier par un nouveau compte ou une nouvelle session.
Style visuel commun (couleurs, angles droits, feuille `commun/serein.css`) : voir `outils/style/REPRISE-STYLE.md`.

## Ce que l'enseignant·e veut (règles)
- Les pages Projet U3&4 suivent le modèle des projets U1&2 : **une page d'accueil** (lettre du client, cours utiles, étapes, « Ce qui sera évalué » avec intitulé officiel + « avec mes mots », portfolio, fil rouge) puis **une page par critère** (A, B, C, D).
- Dans chaque page critère, une section par tâche (A.i, A.ii…) : intitulé officiel, consigne courte, et selon le besoin un modèle, un piège, un exemple. Ne pas tout répéter dans chaque tâche (« trop répétitif, ça plombe le dynamisme »).
- **Un seul point d'arrêt à la fin de chaque critère** : petit vrai/faux, diapos du portfolio, checklist, rappels de chapitres, puis passage au critère suivant.
- Interactivité légère (moins qu'en PEI-1).
- Exemples toujours dans **un autre contexte** que le projet de l'élève (contre le plagiat) : un fil rouge par niveau.
- Le contenu doit correspondre au fascicule Google Doc. Prochaine étape demandée : fascicules avec **autoévaluation à la fin de chaque critère**.
- Rien de privé dans le dépôt public (fiches enseignant, corrigés, adresses de l'école).

## Le moteur commun
`outils/generation/projet_criteres.py` : classe `Unite` (FR et EN via `lang="fr"|"en"`), méthodes `page_accueil(d)` et `page_critere(c)`, aides `tableau()` et `vf()`. `ecrire()` refuse les adresses de l'école.

## Générateurs (lancer depuis le dossier du site)
| Niveau | Dossier du site | Commande | Fil rouge | État |
|---|---|---|---|---|
| PEI-1 | fr/pei1/design-graphique | `python3 ../../../outils/generation/projet.py` | Ama, infographie sur le sommeil | en ligne |
| PEI-2 | fr/pei2/sites-web | `python3 ../../../outils/generation/pei2/projet.py` | Kossi, site d'accueil des nouveaux | en ligne |
| PEI-3 | fr/pei3/robots | `python3 ../../../outils/generation/pei3/projet.py` | écurie d'Edem, robot porte-gobelets de la kermesse | en ligne (2026-12-04) |
| PEI-4 | fr/pei4/jeu-base-de-donnees | `python3 ../../../outils/generation/pei4/projet.py` | Séna et Komi, quiz sur le tri des déchets (CM2) | en ligne |
| MYP-1 | en/myp1/graphic-design | `python3 ../../../outils/generation/myp1/project.py` | Ama | en ligne (2026-12-04) |
| MYP-4 | en/myp4/database-game | `python3 ../../../outils/generation/myp4/projet.py` | Sena and Komi | en ligne (2026-12-04) |
| MYP-3 | en/myp3/robots | `python3 ../../../outils/generation/myp3/project.py` | Edem's team, fun-fair cup-carrying robot | en ligne (2026-12-04) |
| MYP-2 | — | fait par une autre session | — | — |

Fichiers produits : `projet.html` + `projet-a/b/c/d.html` (FR), `project.html` + `project-a/b/c/d.html` (EN). Supprimer `__pycache__` avant de committer.

## PEI-3 (robots) : publié le 2026-12-04 avec l'accord de l'enseignant·e
- Cours « mission rover », simulateur et pages Projet publiés sur main (fusion de claude/project-thread-0whil8). A.i aligné sur la règle commune (problème avec un fait, client décrit, besoin expliqué et justifié).
- La branche claude/project-thread-0whil8 contient le cours rover fusionné + les pages Projet par critère alignées dessus (chapitres 1 à 9, A 2 h 30, B 4 h, C 4 h 30, tournoi de classe 2 h + D 1 h, règlements « à la loupe », fiche MacGyver, impression 3D hors cours). Le projet reste le **vrai défi** (4 épreuves), découvert au lancement du projet.
- Pour publier après validation : fusionner claude/project-thread-0whil8 dans main (ou cherry-pick des commits PEI-3), régénérer, vérifier que le workflow « Publier le site » passe.

## Côté Google Sites (à faire par l'enseignant·e)
Sous la page « Projet » de chaque site, créer 4 sous-pages (A, B, C, D) et y intégrer `projet-a.html`… en mode intégré, comme pour U1&2.

## Reste à faire
2. Fascicules (Google Doc) par niveau, alignés sur les pages, avec autoévaluation en fin de chaque critère.
