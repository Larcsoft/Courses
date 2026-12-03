"""Chapitre 11 · Le cahier des charges et les idées de conception (critère B).  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch9.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, ecrire, tableau

CONTRAINTES = tableau(["Catégorie", "D'où vient-elle ?", "Exemple de contrainte (vérifiable)"], [
    ["👥 Public", "Ma recherche : qui sont mes membres", "Phrases de 15 mots maximum, mots que comprend un élève de 5e"],
    ["🧱 Contenu obligatoire", "La mission du site (chapitre 10)", "4 pages : accueil, ma passion, nos règles, messages ; au moins 4 règles et un encadré « Besoin d'aide ? »"],
    ["🔒 Sécurité et respect", "Bien vivre ensemble en ligne (chapitre 7)", "Aucun nom de famille, aucune adresse, aucune photo de visage ; chaque image est à moi ou libre, avec son auteur cité"],
    ["🧭 Navigation", "Un site de plusieurs pages (chapitre 6)", "Le même menu sur les 4 pages ; tous les liens marchent ; la page où l'on est est signalée"],
    ["🎨 Forme graphique", "CSS, boîtes, composants (chapitres 3 à 5)", "2 couleurs + 1 fond, 1 police pour les titres, texte bien lisible sur son fond"],
    ["⚙️ Technique", "Les outils de l'unité", "Fait en HTML et CSS (éditeur puis VS Code), fichiers nommés sans espace ni accent, dans un dossier mon-site"],
    ["⏱️ Temps", "Le temps du projet", "Réalisé pendant les séances du critère C"],
    ["🧪 Test", "La mission : aider", "3 élèves sur 3 trouvent « Besoin d'aide ? » en moins de 10 secondes"],
])

MAQUETTE = '''<div class="maquette" aria-label="Exemple de maquette annotée de la page d'accueil">
  <div class="zone z-entete">en-tête · titre + phrase · couleur principale <small>composant En-tête</small></div>
  <div class="zone z-menu">menu · 4 liens · « ici » sur Accueil <small>composant Menu</small></div>
  <div class="zone z-texte">texte + image · « Bienvenue » · mon dessin <small>composant Texte et image</small></div>
  <div class="zone z-aide">🆘 encadré « Besoin d'aide ? » bien visible <small>tiré du composant Règles</small></div>
  <div class="zone z-pied">pied de page · contact du CPE <small>composant Pied</small></div>
</div>'''

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Comment saurai-je que mon site est réussi ?</h2>
    <p class="lead">« Mon site doit être beau et sécurisé. » C'est une bonne intention… mais à la fin du projet, comment vérifier ? Beau pour qui ? Sécurisé comment ? Avant de fabriquer, on écrit ce que le site <strong>doit faire</strong> et ce qu'il <strong>doit respecter</strong>, de façon qu'on puisse le <strong>vérifier</strong>. C'est le <strong>cahier des charges</strong>.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Du cahier des charges à la maquette</h2>
    <ol class="mode-emploi">
      <li><b>J'écris la fonction principale</b>Ce que mon site doit faire, en une phrase.</li>
      <li><b>Je liste les contraintes</b>Ce qu'il doit respecter, et que je pourrai vérifier.</li>
      <li><b>Je dessine 3 croquis</b>Trois idées vraiment différentes de la page d'accueil.</li>
      <li><b>Je choisis et je fais la maquette</b>Je justifie mon choix, puis j'annote ma maquette.</li>
    </ol>
  </section>

  <section id="fonction" data-menu="La fonction principale" data-niveau="2" class="bloc" aria-labelledby="t-fp">
    <h3 id="t-fp" style="font-size:1.35rem">1 · La fonction principale, en une phrase</h3>
    <p>Elle vient de ta tâche finale et de ta recherche. Elle suit toujours le même modèle :</p>
    <p class="consigne large"><strong>Mon site doit permettre à</strong> [ma communauté] <strong>de</strong> [ce qu'elle fait ensemble] <strong>en se sentant respectée et en sécurité</strong>.</p>
    <p class="prose">Exemple : « Mon site doit permettre aux élèves dessinateurs du collège de partager leurs dessins en se sentant respectés et en sécurité. »</p>
  </section>

  <section id="contraintes" data-menu="Les contraintes" data-niveau="2" class="bloc" aria-labelledby="t-c">
    <h3 id="t-c" style="font-size:1.35rem">2 · Les contraintes, déduites de ce que tu sais</h3>
    <p>Chaque contrainte vient de quelque part : de ta recherche, de la mission du site, ou des chapitres du cours.</p>
    {CONTRAINTES}
  </section>

  <section id="verifiable" data-menu="Vérifiable ?" data-niveau="2" class="bloc" aria-labelledby="t-v">
    <h3 id="t-v" style="font-size:1.35rem">3 · Une contrainte doit être vérifiable</h3>
    <p>À la fin du projet (critère D), tu reprendras chaque contrainte et tu répondras par <strong>oui</strong> ou <strong>non</strong> : « Est-ce que je l'ai respectée ? ». Il faut donc pouvoir compter, regarder ou tester.</p>
    <div class="duo">
      <div class="ex-v ok"><p><strong>✅ Vérifiable</strong></p><p>« Le même menu sur les 4 pages » : je regarde les 4 pages.<br>« 3 élèves sur 3 trouvent l'aide en moins de 10 secondes » : je teste avec un chronomètre.</p></div>
      <div class="ex-v non"><p><strong>❌ Pas vérifiable</strong></p><p>« Le site doit être joli » : joli pour qui ?<br>« Le site doit être sécurisé » : comment le vérifier ? Il faut dire quoi exactement.</p></div>
    </div>
  </section>

  <section id="idees" data-menu="Croquis et maquette" data-niveau="2" class="bloc" aria-labelledby="t-i">
    <h3 id="t-i" style="font-size:1.35rem">4 · Trois croquis, un choix, une maquette</h3>
    <ol class="mode-emploi">
      <li><b>Trois croquis</b>Dessine à la main trois pages d'accueil vraiment différentes : autre ordre des boîtes, autre place pour l'aide, autres composants.</li>
      <li><b>Un choix justifié</b>Garde un croquis et donne au moins 2 raisons tirées de ton cahier des charges : « Je choisis le n° 2 parce que… ».</li>
      <li><b>Une maquette annotée</b>Redessine le croquis choisi au propre : une boîte par composant, avec son nom, sa couleur et son contenu.</li>
    </ol>
    <p>La maquette est le <strong>plan</strong> de ta page : devant l'ordinateur, tu sais déjà quels composants prendre dans l'<a href="editeur.html">éditeur</a>, et dans quel ordre.</p>
    {MAQUETTE}
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Le cahier des charges</h3>
      <ul>
        <li>Le <strong>cahier des charges</strong> dit ce que le site <strong>doit faire</strong> (la fonction principale) et ce qu'il <strong>doit respecter</strong> (les contraintes).</li>
        <li>Fonction principale : « Mon site doit permettre à … de … en se sentant respectée et en sécurité. »</li>
        <li>Une contrainte est <strong>vérifiable</strong> : on peut répondre par oui ou non.</li>
        <li>3 croquis différents → un choix justifié → une <strong>maquette annotée</strong>.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="Vérifiable|Pas vérifiable" data-explication="Une contrainte vérifiable se compte, se regarde ou se teste.">
        <p class="q">Vérifiable ou pas ?</p>
        <ol>
          <li data-reponse="Vérifiable">Au moins 4 règles sur la page « Nos règles ».</li>
          <li data-reponse="Pas vérifiable">Le site doit être sympa.</li>
          <li data-reponse="Vérifiable">Aucune photo de visage sur le site.</li>
          <li data-reponse="Pas vérifiable">Les couleurs doivent être cool.</li>
        </ol>
      </div>
      <div class="exo" data-type="associer" data-options="Sécurité et respect|Navigation|Forme graphique|Test">
        <p class="q">Dans quelle catégorie va chaque contrainte ?</p>
        <ol>
          <li data-reponse="Navigation">Tous les liens du menu marchent.</li>
          <li data-reponse="Sécurité et respect">Chaque image est libre, avec son auteur cité.</li>
          <li data-reponse="Forme graphique">2 couleurs + 1 fond.</li>
          <li data-reponse="Test">3 élèves sur 3 trouvent l'aide en moins de 10 secondes.</li>
        </ol>
      </div>
      <div class="exo" data-type="qcm" data-explication="Elle dit pour qui, pour faire quoi, et la mission de protection.">
        <p class="q">Quelle fonction principale est la mieux écrite ?</p>
        <div class="choix"><button>Mon site doit être beau.</button><button>Mon site parle de musique.</button><button data-ok>Mon site doit permettre aux musiciens du collège de partager leurs morceaux en se sentant respectés et en sécurité.</button></div>
      </div>
      <div class="exo" data-type="ordre" data-explication="On écrit d'abord ce que le site doit faire et respecter, puis on imagine, on choisit et on prépare.">
        <p class="q">Remets dans l'ordre.</p>
        <ol>
          <li>J'écris la fonction principale.</li>
          <li>Je liste les contraintes vérifiables.</li>
          <li>Je dessine 3 croquis différents.</li>
          <li>Je choisis un croquis et je justifie.</li>
          <li>Je fais la maquette annotée.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Mon cahier des charges et ma maquette</h2>
    <div class="consigne">
      <ol>
        <li>Écris la fonction principale de ton site avec le modèle.</li>
        <li>Recopie le tableau « Catégorie · Ma contrainte · Comment je vérifie · Respectée ? » et écris <strong>une contrainte par catégorie</strong> (laisse la dernière colonne vide : tu la rempliras au critère D).</li>
        <li>Dessine <strong>3 croquis</strong> différents de ta page d'accueil.</li>
        <li>Choisis-en un avec 2 raisons, puis fais la maquette annotée : nom du composant, couleur, contenu de chaque boîte.</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Une maquette pour le téléphone</summary>
      <div class="dedans"><p>Beaucoup d'élèves ouvriront ton site sur un téléphone. Dessine aussi ta page d'accueil en version étroite : les boîtes se rangent les unes sous les autres. L'encadré d'aide est-il encore visible sans faire défiler ?</p></div>
    </details>
  </section>
{bilan([
    "écrire la fonction principale de mon site en une phrase ;",
    "lister des contraintes vérifiables, une par catégorie ;",
    "dessiner 3 croquis différents et justifier mon choix ;",
    "faire une maquette annotée avec les noms des composants."
  ], "une contrainte se vérifie par oui ou non. La maquette est le plan de ma page : une boîte par composant.")}
'''

STYLE = """
.ex-v{background:var(--surface);border-radius:var(--r);box-shadow:var(--ombre);padding:14px 18px;border-top:5px solid #2E8B57}
.ex-v.non{border-top-color:#C0392B}
.maquette{display:grid;gap:8px;max-width:520px;background:#fff;border:2px dashed #9AA3B8;border-radius:var(--r);padding:14px;font-family:var(--f-mono);font-size:.85rem}
.maquette .zone{border:2px solid #C9CFDB;border-radius:8px;padding:10px 12px;display:grid;gap:2px}
.maquette small{color:var(--muted)}
.maquette .z-entete{min-height:70px;border-color:var(--pcb)}
.maquette .z-texte{min-height:110px}
.maquette .z-aide{border-color:var(--accent);background:var(--accent-soft)}
"""

ecrire("11-cahier-des-charges.html", page("11. Le cahier des charges et les idées de conception",
    "Le cahier des charges et les <span>idées</span>", "environ 1 h", contenu, partie="cours", chapitre=11,
    css_extra=("boite-composants.css",), style=STYLE))
