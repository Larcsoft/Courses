import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE1 = STYLE + """
.message{background:#1B2440;color:#E8ECF5;border-radius:var(--r);padding:16px 18px;font-family:var(--f-mono,Consolas,monospace);font-size:.95rem;line-height:1.6}
.message b{color:#FFC98A}
.epreuves{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.epreuves div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;border-top:6px solid #E07B12}
.epreuves b{display:block;color:#204394;font-size:1.05rem}
.epreuves small{display:block;margin-top:4px;color:#5A6275}
.phrase{background:#fff;border:2px dashed #E07B12;border-radius:var(--r);padding:12px 16px;font-size:1.08rem}
.phrase b{color:#204394}
"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">La base martienne appelle à l'aide</h2>
    <p class="message">📡 Message reçu de la base Ares-3, planète Mars.<br>« Ici la base. Notre vieux rover est en panne. Un nouveau rover vient d'arriver, mais <b>rien n'est prêt : il n'a ni programme, ni instrument, ni habillage</b>. Les astronautes ne peuvent pas sortir : la tempête approche. Pouvez-vous le préparer depuis la Terre ? »</p>
    <p>Le nouveau rover, c'est notre robot. Pendant tout le cours, tu vas le préparer <strong>pas à pas, avec la classe</strong>. Tu apprendras ainsi une démarche que tu réutiliseras seul, plus tard, dans le projet.</p>
    <p class="fil-rouge">Quel est le problème ? Pour qui est-il important ? Que faudra-t-il faire ?</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Comprendre un problème avant d'agir</h2>

    <h3>1 · La mission : quatre épreuves</h3>
    <div class="epreuves">
      <div><b>🪨 La traversée du champ de roches</b>Rejoindre seul la base. Les roches changent de place à chaque essai.<small>Programme autonome, capteur à ultrasons.</small></div>
      <div><b>🧪 L'échantillon</b>Aller chercher un échantillon et le rapporter à la base.<small>Télécommande, pelle imprimée en 3D.</small></div>
      <div><b>📡 Le signal</b>À l'arrivée, envoyer un signal de lumières et de sons, en rythme.<small>LED, sons, temps.</small></div>
      <div><b>🎨 L'habillage</b>Un rover solide, reconnaissable, qui donne envie.<small>Design, fixations, dessin coté.</small></div>
    </div>

    <h3>2 · Le problème, en une phrase</h3>
    <p>Un problème de design dit <strong>ce qui ne va pas</strong> aujourd'hui, et <strong>pour qui</strong>. Il ne donne pas encore la solution.</p>
    <p class="phrase">La base martienne <b>a besoin</b> d'un rover qui traverse seul le champ de roches, rapporte un échantillon et envoie un signal, <b>mais</b> rien n'est prêt : le rover n'a ni programme, ni instrument, ni habillage.</p>
    <p class="piege"><strong>Piège :</strong> « Je vais fabriquer une super pelle » n'est pas un problème : c'est déjà une solution. On la cherchera plus tard.</p>

    <h3>3 · Pourquoi c'est important, et pour qui ?</h3>
    <div class="trois">
      <div><b>Les astronautes</b>Ils ne peuvent pas sortir pendant la tempête : le rover travaille à leur place.</div>
      <div><b>La base</b>Sans échantillons, la base ne peut pas faire ses recherches.</div>
      <div><b>Notre équipe</b>Nous devons livrer un rover prêt et fiable, dans le temps donné.</div>
    </div>

    <h3>4 · Deux façons de produire</h3>
    <p>Pour préparer le rover, nous comparerons deux <strong>méthodes de production</strong> :</p>
    <div class="trois">
      <div><b>Le programme</b>Essayer directement sur le robot, ou tester d'abord dans un <strong>simulateur</strong>.</div>
      <div><b>L'instrument</b>Le fabriquer à la main (carton, bois), ou le modéliser et l'<strong>imprimer en 3D</strong>.</div>
    </div>
    <p>Le simulateur et l'impression 3D sont des <strong>innovations</strong>. Changent-elles notre façon de produire ? C'est la question de toute l'unité.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 1 · Lancement de la mission rover</h3>
      <p>Un <strong>problème de design</strong> dit ce qui ne va pas aujourd'hui et pour qui. Il ne donne pas la solution.</p>
      <p>Notre problème : la base martienne a besoin d'un rover pour quatre épreuves, mais <strong>rien n'est prêt</strong> (ni programme, ni instrument, ni habillage).</p>
      <p>Il est important pour les <strong>astronautes</strong>, la <strong>base</strong> et notre <strong>équipe</strong>.</p>
      <p>Nous comparerons deux méthodes de production : tester sur le robot ou dans un simulateur ; fabriquer à la main ou imprimer en 3D.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="qcm" data-explication="Un problème dit ce qui manque et pour qui. Les deux autres phrases sont déjà des solutions.">
      <p class="q">1. Laquelle de ces phrases est un problème, et pas une solution ?</p>
      <div class="choix"><button>Je vais imprimer une pelle géante.</button><button data-ok>La base a besoin d'un rover, mais il n'a pas de programme.</button><button>Le rover roulera à pleine vitesse.</button></div>
    </div>

    <div class="exo" data-type="associer" data-options="Capteur à ultrasons|Télécommande et pelle|LED et sons|Design et fixations" data-explication="Chaque épreuve fait travailler une partie différente du robot.">
      <p class="q">2. Qu'est-ce qui sert surtout dans chaque épreuve ?</p>
      <ol>
        <li data-reponse="Capteur à ultrasons">La traversée du champ de roches</li>
        <li data-reponse="Télécommande et pelle">L'échantillon</li>
        <li data-reponse="LED et sons">Le signal</li>
        <li data-reponse="Design et fixations">L'habillage</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">3. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="vrai" data-explication="On peut essayer vite et souvent, sans attendre son tour au robot.">Le simulateur est une innovation qui change la façon de programmer.</li>
        <li data-reponse="faux" data-explication="On comprend d'abord le problème. La solution vient après.">Un designer commence par fabriquer, puis il regarde à quoi ça sert.</li>
        <li data-reponse="vrai" data-explication="On dessine la pièce sur l'ordinateur, puis l'imprimante la fabrique.">Pour imprimer un instrument en 3D, il faut d'abord le modéliser.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Le problème, avec mes mots</h2>
    <div class="consigne">
      <ol>
        <li>Réécris le problème de la base avec tes propres mots, en une ou deux phrases.</li>
        <li>Donne deux raisons pour lesquelles ce problème est important, et pour qui.</li>
        <li>Pour chaque épreuve, écris ce qui te semble le plus difficile.</li>
      </ol>
      <p><strong>Défi :</strong> à ton avis, laquelle des deux méthodes de production fera gagner le plus de temps à l'équipe ? Écris ta prédiction : on la vérifiera à la fin de l'unité.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Les vrais rovers</strong> : sur Mars, un ordre envoyé depuis la Terre met entre 4 et 24 minutes pour arriver. Impossible de piloter en direct : les rovers doivent savoir avancer seuls entre les roches. Cherche le nom d'un rover martien et ce qu'il transporte comme instruments.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "dire quel est le problème de la mission, sans donner de solution ;",
    "expliquer pour qui ce problème est important ;",
    "citer les quatre épreuves et ce qu'elles demandent ;",
    "nommer deux méthodes de production que nous allons comparer."], "avant de chercher une solution, je dis clairement le problème et pour qui il compte.")

open(sys.argv[1], "w").write(page(1, "Lancement de la mission rover", "Lancement de la <span>mission rover</span>", "environ 30 min", contenu, "", STYLE1))
