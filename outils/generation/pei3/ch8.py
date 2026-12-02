import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE8 = STYLE + """
.epreuves{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.epreuves div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;border-top:6px solid #E07B12}
.epreuves b{display:block;color:#204394;font-size:1.05rem}
.epreuves small{display:block;margin-top:4px;color:#5A6275}
.tri{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.tri div{border-radius:var(--r);padding:12px 14px;color:#fff;font-weight:600}
.tri small{display:block;font-weight:400;opacity:.92;margin-top:4px}
.revele{background:#204394;color:#fff;border-radius:var(--r);padding:16px 18px;font-size:1.08rem;line-height:1.5}
.revele b{color:#FFC98A}
"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Défi accepté !</h2>
    <p class="question" style="margin:0">Une agence de jeux te lance un défi : « Programme et équipe un robot pour conquérir notre arène. » Tu as dit oui. Demain, tu entres dans l'arène. Que dois-tu savoir avant ?</p>
    <p>Un joueur fonce. Un <strong>designer</strong> commence par se poser les bonnes questions, puis il cherche les réponses au bon endroit. Aujourd'hui, c'est <strong>toi</strong> qui écris les questions. Personne ne te donne la liste.</p>
    <p class="fil-rouge">Qui fait quoi, avec quoi, sur quel terrain ? Sur quoi puis-je agir ? Où vais-je trouver chaque réponse ?</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Les bonnes questions, au bon endroit</h2>

    <h3>1 · L'arène : quatre épreuves</h3>
    <div class="epreuves">
      <div><b>🧀 Chercheur de fromage</b>Sortir seul d'un labyrinthe et trouver le fromage.<small>Programme autonome, capteurs.</small></div>
      <div><b>📦 Facteur</b>Livrer des colis colorés dans la maison de la même couleur.<small>Télécommande, actions préprogrammées, instrument.</small></div>
      <div><b>💃 Danse</b>Deux robots ou plus dansent ensemble sur une musique.<small>Programme synchronisé, vidéo. Bonus.</small></div>
      <div><b>✨ BÔ robot</b>Le robot le plus élégant, l'équipe la plus pro.<small>Design, présentation. Bonus.</small></div>
    </div>
    <p>Les règles exactes changent d'une année à l'autre : c'est justement à toi de les trouver.</p>

    <h3>2 · Étape 1 : je vide mon sac à questions</h3>
    <p>Pendant 5 minutes, chacun écrit <strong>toutes</strong> les questions qui lui viennent, sans trier. Pour t'aider, pense à ces familles :</p>
    <div class="familles">
      <div style="--c:#204394"><b>Règles et épreuves</b>Combien de temps ? Combien de points ? Qu'est-ce qui est interdit ?</div>
      <div style="--c:#E07B12"><b>Terrain</b>Quelle taille ? Quelles couleurs ? Des murs, des lignes ?</div>
      <div style="--c:#2E8B57"><b>Robot et ses limites</b>Que voit le capteur ? Quelle vitesse ? Combien dure la batterie ?</div>
      <div style="--c:#7A4DB3"><b>Temps et matériel</b>Combien de séances ? Combien de robots pour la classe ? Une imprimante ?</div>
      <div style="--c:#C0392B"><b>Ce sur quoi j'agis</b>Le programme ? Un instrument ? Les réglages ? Le pilotage ?</div>
      <div style="--c:#1A8FA8"><b>Le public</b>Qu'attendent l'agence, le jury, les joueurs ?</div>
    </div>

    <h3>3 · Étape 2 : je trie</h3>
    <div class="tri">
      <div style="background:#204394">Indispensable<small>Sans la réponse, je ne peux pas participer. Je la cherche en premier.</small></div>
      <div style="background:#E07B12">Utile<small>La réponse m'aide à mieux réussir.</small></div>
      <div style="background:#7F8A9E">Bonus<small>Pour aller plus loin si j'ai le temps.</small></div>
    </div>

    <h3>4 · Étape 3 : où et comment trouver chaque réponse ?</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Source</th><th>Ce qu'on y trouve</th><th>Exemple de question</th></tr></thead>
        <tbody>
          <tr><td>Le règlement</td><td>Épreuves, dimensions, temps, points, interdits</td><td>Quelle taille maximale pour le robot équipé ?</td></tr>
          <tr><td>Le simulateur</td><td>Essais rapides de programmes et de stratégies</td><td>Quelle stratégie sort le plus vite du labyrinthe ?</td></tr>
          <tr><td>Le robot (et la page 3D)</td><td>Pièces, capteurs, mesures réelles</td><td>Où puis-je fixer un instrument ?</td></tr>
          <tr><td>Internet</td><td>Vidéos du défi, idées d'instruments</td><td>Quelles pinces ont inventées les autres équipes ?</td></tr>
          <tr><td>Camarades et professeur</td><td>Expérience, organisation de la classe</td><td>Quand pourrons-nous imprimer ?</td></tr>
        </tbody>
      </table>
    </div>
    <p class="piege"><strong>Une bonne question</strong> a une réponse que l'on peut trouver. « Est-ce qu'on va gagner ? » n'a pas de réponse. « En combien de temps notre robot sort-il du labyrinthe dans le simulateur ? » en a une.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 8 · Défi accepté ! Que dois-je savoir avant d'entrer dans l'arène ?</h3>
      <p>Avant d'agir, un designer <strong>écrit ses questions</strong> (règles, terrain, robot, temps et matériel, ce sur quoi il agit, public).</p>
      <p>Il les <strong>trie</strong> : indispensable, utile, bonus.</p>
      <p>Pour chacune, il note <strong>où</strong> chercher la réponse (règlement, simulateur, robot, internet, camarades, professeur) et dans quel ordre.</p>
      <p>Une bonne question a une réponse que l'on peut trouver.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Règles et épreuves|Terrain|Robot et ses limites|Ce sur quoi j'agis" data-explication="Ranger ses questions par famille aide à n'oublier aucun sujet.">
      <p class="q">1. Range chaque question dans sa famille.</p>
      <ol>
        <li data-reponse="Règles et épreuves">Combien de points rapporte un colis bien livré ?</li>
        <li data-reponse="Terrain">De quelle couleur sont les routes du facteur ?</li>
        <li data-reponse="Robot et ses limites">À quelle distance le capteur à ultrasons voit-il un mur ?</li>
        <li data-reponse="Ce sur quoi j'agis">Puis-je ajouter une pince à l'avant du robot ?</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Le règlement|Le simulateur|Le robot|Le professeur" data-explication="Chaque question a sa meilleure source : c'est là qu'on la cherche d'abord.">
      <p class="q">2. Où chercher d'abord la réponse ?</p>
      <ol>
        <li data-reponse="Le règlement">Le robot équipé a-t-il une taille maximale ?</li>
        <li data-reponse="Le simulateur">Suivre le mur de droite est-il plus rapide que tourner au hasard ?</li>
        <li data-reponse="Le robot">Mon programme marche-t-il sur la vraie table ?</li>
        <li data-reponse="Le professeur">Combien de robots aura la classe pendant les essais ?</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Une bonne question a une réponse que l'on peut chercher et vérifier.">
      <p class="q">3. Laquelle est une bonne question de recherche ?</p>
      <div class="choix"><button>Est-ce qu'on va gagner le tournoi ?</button><button data-ok>Combien de temps dure une manche de l'épreuve du fromage ?</button><button>Le robot est-il bien ?</button></div>
    </div>

    <div class="exo" data-type="ordre" data-explication="On écrit d'abord sans se censurer, puis on trie, puis on cherche où trouver les réponses.">
      <p class="q">4. Remets la démarche dans l'ordre.</p>
      <ol>
        <li>Écrire toutes ses questions, sans trier</li>
        <li>Les ranger par famille</li>
        <li>Les trier : indispensable, utile, bonus</li>
        <li>Noter où trouver chaque réponse</li>
        <li>Chercher en commençant par les indispensables</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier, en équipe</p>
    <h2 id="t-cahier2">Notre liste avant l'arène</h2>
    <div class="consigne">
      <ol>
        <li>En équipe, écrivez au moins <strong>10 questions</strong> en 5 minutes, sans trier.</li>
        <li>Rayez celles qui n'ont pas de réponse possible, réécrivez-les mieux.</li>
        <li>Recopiez le tableau : <strong>Question · Famille · Indispensable / utile / bonus · Où chercher</strong>.</li>
        <li>Entourez les 3 questions indispensables : ce sont celles que vous chercherez en premier.</li>
      </ol>
      <p><strong>Défi :</strong> cherchez dès maintenant la réponse à une question avec le simulateur, et notez-la.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p class="revele">Tu viens de faire un <b>plan de recherche</b> : des questions triées, et pour chacune l'endroit où chercher la réponse. Au début du projet, en A, tu le reprendras tel quel, ou tu le changeras. C'est toi qui décides.</p>
        <p><strong>Option énergie</strong> : ajoute la question « Comment dépenser le moins d'énergie possible sur un parcours ? ». Le simulateur affiche l'énergie dépensée.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "écrire des questions utiles avant de commencer un projet ;",
    "les ranger par famille et les trier par importance ;",
    "choisir pour chaque question la source où chercher la réponse ;",
    "reconnaître une question à laquelle on peut vraiment répondre."], "avant d'entrer dans l'arène, je sais ce que je dois savoir et où le trouver : c'est mon plan de recherche.")

open(sys.argv[1], "w").write(page(8, "Défi accepté !", "Défi <span>accepté !</span>", "environ 1 h", contenu, "", STYLE8))
