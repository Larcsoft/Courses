import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE8 = STYLE + """
.epreuves{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.epreuves div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;border-top:6px solid #25AAE2}
.epreuves b{display:block;color:#204394;font-size:1.05rem}
.epreuves small{display:block;margin-top:4px;color:#5A6275}
.tri{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.tri div{border-radius:var(--r);padding:12px 14px;color:#fff;font-weight:600}
.tri small{display:block;font-weight:400;opacity:.92;margin-top:4px}
.revele{background:#204394;color:#fff;border-radius:var(--r);padding:16px 18px;font-size:1.08rem;line-height:1.5}
.revele b{color:#8FD3F4}
"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Ma mission, c'est quoi exactement ?</h2>
    <p class="question" style="margin:0">La base nous a envoyé le règlement de la mission. On le lit une fois… et on fonce ? Ou bien on le passe à la loupe ?</p>
    <p>Un joueur fonce. Un <strong>designer</strong> lit les règles de près, se pose les bonnes questions, puis cherche les réponses au bon endroit. Aujourd'hui, c'est <strong>toi</strong> qui écris les questions. Personne ne te donne la liste.</p>
    <p class="fil-rouge">Que dois-je faire exactement dans chaque épreuve ? Qu'est-ce qui est permis, interdit, compté ? Où trouver chaque réponse ?</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Les règles à la loupe</h2>

    <h3>1 · Le règlement de la mission rover</h3>
    <div class="epreuves">
      <div><b>🪨 Champ de roches</b>Terrain de 2,4 m × 1,4 m. Départ à gauche, base bleue à droite. De 7 à 13 roches placées au hasard avant chaque essai.<small>2 minutes au plus. Personne ne touche le rover. Un point perdu par choc.</small></div>
      <div><b>🧪 Échantillon</b>Le pilote conduit le rover à la télécommande jusqu'à l'échantillon, placé au hasard, et le rapporte dans la base.<small>3 minutes au plus. Points seulement si l'échantillon est posé dans la base.</small></div>
      <div><b>📡 Signal</b>Arrivé à la base, le rover envoie un signal : au moins 3 couleurs et 3 notes, en rythme (100 battements par minute).<small>20 secondes au plus.</small></div>
      <div><b>🎨 Habillage</b>Un jury note la solidité, l'allure du rover et la propreté des fixations. Un dessin coté de chaque pièce ajoutée est demandé.<small>Rover équipé : 25 cm × 25 cm × 30 cm au plus.</small></div>
    </div>
    <p>Chaque mot compte : « au plus », « seulement si », « personne ne touche »… C'est là que se cachent les points perdus.</p>
    <p>Ci-dessus, un résumé. <strong>Les règlements complets</strong> sont dans quatre fichiers PDF : c'est eux qu'on lit à la loupe.</p>
    <div class="outil">
      <a href="reglements/reglement-1-champ-de-roches.pdf" target="_blank" rel="noopener"><b>📄 Règlement 1</b>La traversée du champ de roches</a>
      <a href="reglements/reglement-2-echantillon.pdf" target="_blank" rel="noopener"><b>📄 Règlement 2</b>L'échantillon</a>
      <a href="reglements/reglement-3-signal.pdf" target="_blank" rel="noopener"><b>📄 Règlement 3</b>Le signal</a>
      <a href="reglements/reglement-4-habillage.pdf" target="_blank" rel="noopener"><b>📄 Règlement 4</b>L'habillage du rover</a>
    </div>
    <p><strong>Lire à plusieurs</strong> : chaque membre de l'équipe devient l'<strong>expert d'une épreuve</strong>. Il lit son règlement en entier, souligne les chiffres et les interdits, puis l'explique aux autres en 2 minutes.</p>

    <h3>2 · Étape 1 : je vide mon sac à questions</h3>
    <p>Pendant 5 minutes, chacun écrit <strong>toutes</strong> les questions qui lui viennent, sans trier. Pour t'aider, pense à ces familles :</p>
    <div class="familles">
      <div style="--c:#204394"><b>Règles et épreuves</b>Combien de temps ? Combien de points ? Qu'est-ce qui est interdit ?</div>
      <div style="--c:#25AAE2"><b>Terrain</b>Quelle taille ? Quelles couleurs ? Combien de roches, de quelle taille ?</div>
      <div style="--c:#2E8B57"><b>Robot et ses limites</b>Que voit le capteur ? Quelle vitesse ? Combien dure la batterie ?</div>
      <div style="--c:#7A4DB3"><b>Temps et matériel</b>Combien de séances ? Combien de robots pour la classe ? Quand imprimer ?</div>
      <div style="--c:#C0392B"><b>Ce sur quoi j'agis</b>Le programme ? Un instrument ? Les réglages ? Le pilotage ?</div>
      <div style="--c:#1A8FA8"><b>Le public</b>Qu'attendent la base, le jury, les astronautes ?</div>
    </div>

    <h3>3 · Étape 2 : je trie</h3>
    <div class="tri">
      <div style="background:#204394">Indispensable<small>Sans la réponse, je ne peux pas participer. Je la cherche en premier.</small></div>
      <div style="background:#25AAE2">Utile<small>La réponse m'aide à mieux réussir.</small></div>
      <div style="background:#7F8A9E">Bonus<small>Pour aller plus loin si j'ai le temps.</small></div>
    </div>

    <h3>4 · Étape 3 : où et comment trouver chaque réponse ?</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Source</th><th>Ce qu'on y trouve</th><th>Exemple de question</th></tr></thead>
        <tbody>
          <tr><td>Le règlement</td><td>Épreuves, dimensions, temps, points, interdits</td><td>Quelle taille maximale pour le robot équipé ?</td></tr>
          <tr><td>Le simulateur</td><td>Essais rapides de programmes et de stratégies</td><td>Quelle stratégie traverse le plus vite le champ de roches ?</td></tr>
          <tr><td>Le robot (et la page 3D)</td><td>Pièces, capteurs, mesures réelles</td><td>Où puis-je fixer un instrument ?</td></tr>
          <tr><td>Internet</td><td>Vidéos de rovers, idées d'instruments</td><td>Quelles pelles ont inventées les ingénieurs ?</td></tr>
          <tr><td>Camarades et professeur</td><td>Expérience, organisation de la classe</td><td>Quand pourrons-nous imprimer ?</td></tr>
        </tbody>
      </table>
    </div>
    <p class="piege"><strong>Une bonne question</strong> a une réponse que l'on peut trouver. « Est-ce que notre rover sera le meilleur ? » n'a pas de réponse. « En combien de temps notre rover traverse-t-il le champ de roches dans le simulateur ? » en a une.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 2 · Ma mission, c'est quoi exactement ? Les règles à la loupe</h3>
      <p>Avant d'agir, un designer <strong>lit le règlement à la loupe</strong> et <strong>écrit ses questions</strong> (règles, terrain, robot, temps et matériel, ce sur quoi il agit, public).</p>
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
        <li data-reponse="Règles et épreuves">Combien de points perd-on par choc contre une roche ?</li>
        <li data-reponse="Terrain">Combien de roches y a-t-il sur le terrain ?</li>
        <li data-reponse="Robot et ses limites">À quelle distance le capteur à ultrasons voit-il une roche ?</li>
        <li data-reponse="Ce sur quoi j'agis">Puis-je ajouter une pelle à l'avant du rover ?</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Le règlement|Le simulateur|Le robot|Le professeur" data-explication="Chaque question a sa meilleure source : c'est là qu'on la cherche d'abord.">
      <p class="q">2. Où chercher d'abord la réponse ?</p>
      <ol>
        <li data-reponse="Le règlement">Le robot équipé a-t-il une taille maximale ?</li>
        <li data-reponse="Le simulateur">Contourner les roches par la gauche est-il plus rapide que par la droite ?</li>
        <li data-reponse="Le robot">Mon programme marche-t-il sur la vraie table ?</li>
        <li data-reponse="Le professeur">Combien de robots aura la classe pendant les essais ?</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Une bonne question a une réponse que l'on peut chercher et vérifier.">
      <p class="q">3. Laquelle est une bonne question de recherche ?</p>
      <div class="choix"><button>Est-ce que notre rover sera le meilleur ?</button><button data-ok>Combien de temps a-t-on pour rapporter l'échantillon ?</button><button>Le robot est-il bien ?</button></div>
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
    <h2 id="t-cahier2">Notre liste avant la mission</h2>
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
        <p class="revele">Tu viens de préparer <b>ta liste de questions triées</b>, avec pour chacune l'endroit où chercher la réponse. Dans le projet, tu referas la même chose, seul, pour un autre défi.</p>
        <p><strong>Piège du règlement</strong> : relis l'épreuve du signal. Que se passe-t-il si le rover joue 3 notes mais seulement 2 couleurs ?</p>
      </div>
    </details>
  </section>
""" + bilan([
    "écrire des questions utiles avant de commencer un projet ;",
    "les ranger par famille et les trier par importance ;",
    "choisir pour chaque question la source où chercher la réponse ;",
    "reconnaître une question à laquelle on peut vraiment répondre."], "avant d'agir, je passe les règles à la loupe : je sais ce que je dois savoir et où le trouver.")

open(sys.argv[1], "w").write(page(2, "Les règles à la loupe", "Ma mission, <span>c'est quoi exactement ?</span>", "environ 2 h", contenu, "", STYLE8))
