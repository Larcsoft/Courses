"""Chapitre 10 · Le quoi faire : la recherche (critère A).  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch8.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, ecrire, tableau

DEDUIRE = tableau(["Partie de mon site", "Ce que je dois savoir", "Ma question de recherche"], [
    ["🏠 L'accueil", "<strong>Qui</strong> est concerné et <strong>ce qui se passe</strong>", "Où et comment les élèves du collège sont-ils blessés ou mis à l'écart en ligne ?"],
    ["🎨 La page de la communauté", "Ce qui <strong>rapproche</strong> les membres", "Qu'est-ce que les élèves aiment faire ensemble en ligne ?"],
    ["🤝 Nos règles", "Les <strong>causes</strong> du problème et ce qui l'<strong>évite</strong>", "Pourquoi des moqueries commencent-elles dans un groupe ? Quelles règles les évitent ?"],
    ["🆘 Besoin d'aide ?", "Les <strong>gestes</strong> et les <strong>personnes</strong> qui aident", "Que faire si je suis victime ou témoin ? À qui en parler au collège ?"],
    ["💛 Messages", "Ce qui fait qu'un message <strong>fait du bien</strong>", "Quels messages font qu'on se sent accepté dans un groupe ?"],
    ["🔎 Les sites qui existent", "Comment d'autres sites <strong>protègent</strong> leurs utilisateurs", "Comment un site ou une application connue protège-t-il ses utilisateurs ?"],
])

PLAN = tableau(["Ma question", "Pour quelle partie ?", "Où chercher ?", "Ce que j'ai trouvé + source"], [
    ["…", "…", "…", "…"], ["…", "…", "…", "…"], ["…", "…", "…", "…"],
], classe="journal plan-vide")

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Que dois-je chercher ?</h2>
    <p class="lead">Ta tâche finale : un <strong>site internet qui protège ses utilisateurs du harcèlement</strong>. Si tu tapes « harcèlement » dans un moteur de recherche, tu obtiens des millions de pages. Par où commencer ?</p>
    <p>« Le harcèlement » est un <strong>thème</strong>. À la fin de l'activité conceptuelle (projet 4.1), tu as noté trois situations où un élève peut être blessé ou mis à l'écart en ligne, et tu en as choisi une : c'est ton <strong>problème précis</strong>. La question qui guide ce chapitre est :</p>
    <p class="consigne large"><strong>Que dois-je savoir pour faire de mon site un lieu où chacun se sent respecté et en sécurité ?</strong></p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Du problème au plan de recherche</h2>
    <ol class="mode-emploi">
      <li><b>Je choisis un problème précis</b>Quoi ? Qui ? Où ? Et mon site peut-il aider ?</li>
      <li><b>Je rappelle la mission du site</b>Rapprocher les membres et les protéger du harcèlement.</li>
      <li><b>Je déduis mes questions</b>Une question pour chaque partie de mon site.</li>
      <li><b>Je prévois où chercher</b>Des sources fiables, et les personnes concernées.</li>
    </ol>
  </section>

  <section id="probleme" data-menu="Un problème précis" data-niveau="2" class="bloc" aria-labelledby="t-pb">
    <h3 id="t-pb" style="font-size:1.35rem">1 · Du thème au problème précis</h3>
    {tableau(["Un thème (trop large)", "Un problème précis"], [
        ["Le harcèlement", "Dans le groupe de discussion de la classe, des moqueries font partir des élèves."],
        ["Les jeux en ligne", "Dans un jeu, des joueurs insultent les débutants dans le chat."],
        ["Les réseaux sociaux", "Des photos d'élèves sont partagées sans leur accord, avec des commentaires blessants."],
    ])}
    <div class="consigne large">
      <p><strong>Mon problème est-il assez précis ?</strong> Il dit <strong>quoi</strong> (ce qui ne va pas), <strong>qui</strong> et <strong>où</strong> (les personnes et le lieu en ligne), et un <strong>site</strong> peut aider à l'éviter ou à le signaler.</p>
    </div>
  </section>

  <section id="mission" data-menu="La mission du site" data-niveau="2" class="bloc" aria-labelledby="t-mission">
    <h3 id="t-mission" style="font-size:1.35rem">2 · La mission de mon site</h3>
    <ol class="mode-emploi">
      <li><b>Rapprocher</b>Donner envie aux membres de partager leur passion ensemble.</li>
      <li><b>Prévenir</b>Dire clairement les règles avant que les problèmes arrivent.</li>
      <li><b>Aider</b>Dire quoi faire et à qui parler en cas de harcèlement.</li>
      <li><b>Encourager</b>Montrer des messages qui font du bien.</li>
    </ol>
  </section>

  <section id="questions" data-menu="Mes questions" data-niveau="2" class="bloc" aria-labelledby="t-q">
    <h3 id="t-q" style="font-size:1.35rem">3 · Du problème à mes questions de recherche</h3>
    <p>Pour chaque partie de mon site, je me demande : <em>« Que dois-je savoir pour la remplir ? »</em> Exemple avec le problème <strong>« dans le groupe de la classe, des moqueries font partir des élèves »</strong> :</p>
    {DEDUIRE}
    <p class="prose">La dernière ligne compte aussi : <strong>analyser un site qui existe</strong> fait partie de la recherche.</p>
  </section>

  <section id="ou-chercher" data-menu="Où chercher ?" data-niveau="2" class="bloc" aria-labelledby="t-ou">
    <h3 id="t-ou" style="font-size:1.35rem">4 · Où chercher ? Des sources fiables, et des personnes</h3>
    {tableau(["Source", "Pour trouver…", "Exemple"], [
        ["📚 Un organisme sérieux", "des faits, des conseils, des chiffres", "UNICEF (source 4 de l'activité conceptuelle), ministère de l'Éducation"],
        ["🗣️ Une petite enquête", "ce que vivent et pensent les élèves", "3 questions posées à 5 élèves du collège"],
        ["🧑‍🏫 Une personne du collège", "à qui s'adresser, ce qui existe déjà", "le CPE, l'infirmière, le professeur principal"],
        ["🔎 Un site ou une application", "comment d'autres protègent leurs membres", "les règles et le bouton « signaler » d'une application connue"],
    ])}
    <p class="prose">💡 Compare toujours <strong>deux sources</strong> avant de croire une information, et note toujours <strong>d'où elle vient</strong>.</p>
  </section>

  <section id="plan" data-menu="Mon plan de recherche" data-niveau="2" class="bloc" aria-labelledby="t-plan">
    <h3 id="t-plan" style="font-size:1.35rem">5 · Mon plan de recherche</h3>
    <p>Le <strong>plan de recherche</strong> est un tableau : une ligne par question, avec <strong>où chercher</strong> et une case pour noter <strong>ce que j'ai trouvé</strong> et sa <strong>source</strong>.</p>
    {PLAN}
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">La recherche</h3>
      <ul>
        <li>Un <strong>thème</strong> (le harcèlement) n'est pas un <strong>problème</strong>. Mon problème précis dit <strong>quoi</strong>, <strong>qui</strong> et <strong>où</strong>.</li>
        <li>La mission de mon site : <strong>rapprocher, prévenir, aider, encourager</strong>.</li>
        <li>Je déduis <strong>une question par partie</strong> de mon site.</li>
        <li>Mon <strong>plan de recherche</strong> : question, partie, où chercher, ce que j'ai trouvé avec la source.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="Un thème|Un problème précis" data-explication="Un problème précis dit ce qui ne va pas, pour qui et où.">
        <p class="q">Thème ou problème précis ?</p>
        <ol>
          <li data-reponse="Un thème">Internet</li>
          <li data-reponse="Un problème précis">Dans le chat d'un jeu, des joueurs insultent les débutants.</li>
          <li data-reponse="Un thème">Les réseaux sociaux</li>
          <li data-reponse="Un problème précis">Des élèves de 5e sont retirés du groupe de classe sans raison.</li>
        </ol>
      </div>
      <div class="exo" data-type="associer" data-options="Nos règles|Besoin d'aide ?|Messages|L'accueil">
        <p class="q">Pour quelle partie du site sert chaque question ?</p>
        <ol>
          <li data-reponse="Besoin d'aide ?">À qui parler au collège si je suis harcelé ?</li>
          <li data-reponse="Nos règles">Quelles règles évitent les moqueries dans un groupe ?</li>
          <li data-reponse="Messages">Quels messages font qu'on se sent accepté ?</li>
          <li data-reponse="L'accueil">Qui est concerné par mon problème, et où ?</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="On choisit le problème, on rappelle la mission, on déduit les questions, puis on cherche.">
        <p class="q">Remets la démarche dans l'ordre.</p>
        <ol>
          <li>Passer du thème à un problème précis</li>
          <li>Rappeler la mission de mon site</li>
          <li>Déduire une question pour chaque partie du site</li>
          <li>Chercher et noter les réponses avec leur source</li>
        </ol>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="vrai" data-explication="Les élèves concernés savent des choses qu'aucun site ne dit.">Interroger des élèves du collège, c'est aussi de la recherche.</li>
          <li data-reponse="faux" data-explication="Un blog ou une vidéo peut se tromper : je compare avec une deuxième source sérieuse.">Une seule vidéo suffit pour être sûr d'une information.</li>
          <li data-reponse="vrai" data-explication="La source permet de vérifier et de citer l'information.">Je note la source de chaque information.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Mon plan de recherche</h2>
    <div class="consigne">
      <ol>
        <li>Écris ton problème précis (projet 4.1 de l'activité conceptuelle) et vérifie-le : quoi ? qui ? où ? un site peut-il aider ?</li>
        <li>Recopie le tableau « Ma question · Pour quelle partie ? · Où chercher ? · Ce que j'ai trouvé + source ».</li>
        <li>Écris au moins <strong>5 questions</strong>, dont une pour la page « Besoin d'aide ? » et une sur un site qui existe.</li>
        <li>Prépare une enquête de <strong>3 questions</strong> à poser à 5 élèves du collège.</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">L'arbre à problème</summary>
      <div class="dedans"><p>Écris ton problème au milieu d'une feuille (le tronc). En dessous, ses <strong>causes</strong> (les racines). Au-dessus, ses <strong>conséquences</strong> (les branches). Chaque racine et chaque branche devient une question de recherche.</p></div>
    </details>
    <details class="loin">
      <summary>Des mots-clés efficaces</summary>
      <div class="dedans"><p>Transforme ta question en 2 ou 3 mots-clés : « Que faire si je suis témoin de cyberharcèlement ? » devient <em>témoin cyberharcèlement que faire</em>.</p></div>
    </details>
  </section>
{bilan([
    "faire la différence entre un thème et un problème précis ;",
    "dire la mission de mon site ;",
    "déduire une question de recherche pour chaque partie de mon site ;",
    "construire un plan de recherche et noter mes sources."
  ], "je ne cherche pas un thème : je cherche ce qu'il faut savoir pour que mon site rapproche et protège ses membres.")}
'''

ecrire("10-recherche.html", page("10. Le quoi faire : la recherche", "Le quoi faire : <span>la recherche</span>",
    "environ 1 h", contenu, partie="cours", chapitre=10, css_extra=("boite-composants.css",),
    style="table.plan-vide td{height:2.4em;color:var(--muted)}"))
