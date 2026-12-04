# Reprise : style visuel commun des sites de cours (mise à jour 2026-12-04)

À lire par un nouveau compte ou une nouvelle session avant de toucher aux couleurs, polices ou arrondis.
Écrire à l'enseignant·e en français. Ne changer que le style : jamais les textes, titres ou noms de pages.

## La demande (2026-12-04)
L'enseignant·e trouvait le design « agressif » et voulait quelque chose de plus posé, clair, serein.
Sa référence : son planning hebdomadaire MYP-3 (Word : fond blanc, bleu école #204394 utilisé avec parcimonie,
filets fins, Roboto, un seul filet orange). Trois variantes ont été montrées (aperçu privé claude.ai) ; il a choisi :

## Choix retenu : « variante 3, tout en bleu clair »
- Le thème actuel est gardé (bandeau bleu école, mises en page, polices).
- **Angles droits partout** (0 px) : les arrondis « agressent ». Y compris les points de progression.
- **Une seule ligne sous le bandeau**, en bleu clair du logo #25AAE2 (fini les 4 bandes bleu/orange/jaune/noir).
- Le **mot mis en valeur dans le titre** du bandeau passe du jaune au bleu clair #25AAE2.
- Repère « Chapitre X sur N » : **petits carrés**, le chapitre en cours en bleu clair.
- **L'orange disparaît** : remplacé par les bleus du logo. Traits et liserés : #25AAE2 ; texte, ou fond sous un texte blanc :
  bleu soutenu #1479AD (le bleu clair est trop pâle pour être lu au vidéoprojecteur).
- Encadrés « Piège » : crème #FBF6EA et trait sable #C9AE6E (alerte douce, sans orange).
- Le jaune ne reste que dans l'encadré « à écrire dans le cahier » (rappel du papier).
- Couleurs de l'école à respecter : bleu #204394, bleu clair du logo #25AAE2. Pas de rose. L'orange #E07B12 n'est plus utilisé.

## Comment c'est fait
- `commun/serein.css` : feuille commune chargée **en dernier** dans chaque page (juste avant `</head>`). Tout le style commun est là.
- `outils/style/adoucir.py` : ajoute ce lien aux pages qui ne l'ont pas, et remplace l'orange (et le jaune des styles propres
  aux pages) dans les pages HTML, `commun/*.css` et les générateurs `outils/generation/**/*.py`. Idempotent.
  **À relancer après chaque régénération de pages et après chaque resynchronisation avec main**, puis vérifier une capture.
- `commun/serein-doux.css` : la variante 2 (style « planning » : bandeau clair, cartes à filet fin), gardée mais **non utilisée**.
- Nouveau site (MYP-2, MYP-3…) : rien à faire de spécial, sauf lancer `python3 outils/style/adoucir.py` avant de publier.

## Historique
- 2026-12-04 : demande, aperçus des variantes 1 à 3, choix de la variante 3 avec trois retouches (contraste, Piège, jaune).
  Branche `claude/style-serein`. Publication sur main : seulement avec l'accord de l'enseignant·e (accord en cours de demande).
