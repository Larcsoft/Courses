import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE, prog

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Ça marchait dans le simulateur !</h2>
    <p class="question" style="margin:0">Ton rover traversait le champ de roches à chaque fois dans le simulateur. Sur la vraie table, il frotte une roche au deuxième virage et tourne trop peu. Que s'est-il passé ?</p>
    <p>Le simulateur est un <strong>modèle</strong> : il simplifie la réalité. Le vrai sol glisse, la lumière change, la batterie s'use, les roues ne sont jamais parfaites. Passer du simulateur au robot, c'est une autre <strong>méthode de production</strong> : on <strong>règle</strong> le programme par des essais réels.</p>
    <p class="fil-rouge">Qui fait quoi ? Le vrai robot révèle ce que le simulateur cache. Sur quoi puis-je agir ? Sur les réglages, un par un.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Du simulateur au vrai mBot2</h2>

    <h3>1 · Envoyer le programme dans le robot</h3>
    <ol class="etapes-test">
      <li>Dans <strong>mBlock</strong>, ajoute l'appareil <strong>CyberPi</strong> et l'extension <strong>mBot2</strong>.</li>
      <li>Recopie ton programme du simulateur : les blocs ont presque les mêmes noms.</li>
      <li>Branche le robot en USB (ou en Bluetooth), allume-le, clique sur <strong>Connecter</strong>.</li>
      <li>Choisis le mode <strong>Téléverser</strong>, puis clique sur <strong>Téléverser</strong> : le programme est copié dans le CyberPi. Le robot peut ensuite rouler sans câble.</li>
    </ol>
    <p class="piege"><strong>Avant chaque essai</strong> : batterie chargée, robot posé au même point de départ, dans la même direction. Sinon, tu ne sauras pas si c'est ton programme ou le départ qui a changé.</p>

    <h3>2 · Pourquoi le vrai robot ne fait pas pareil</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Ce que j'observe</th><th>Cause probable</th><th>Ce que je règle</th></tr></thead>
        <tbody>
          <tr><td>Il avance moins loin que prévu</td><td>Les roues glissent, le sol freine, le robot est lourd</td><td>La distance en cm, ou une vitesse plus basse</td></tr>
          <tr><td>Il tourne trop ou pas assez</td><td>Glissement des roues pendant le virage</td><td>L'angle (88° au lieu de 90°, par exemple)</td></tr>
          <tr><td>Il ne voit pas la ligne</td><td>La lumière de la salle, la hauteur du capteur</td><td>Calibrer le capteur quadruple RGB (bouton du capteur)</td></tr>
          <tr><td>Il s'arrête trop tard devant une roche</td><td>Il va trop vite, le capteur mesure moins souvent</td><td>Une distance d'arrêt plus grande ou une vitesse plus basse</td></tr>
          <tr><td>Il est de plus en plus lent</td><td>La batterie se vide</td><td>Recharger, alléger l'instrument</td></tr>
        </tbody>
      </table>
    </div>

    <h3>3 · Mettre au point avec méthode</h3>
    <ol class="etapes-test">
      <li><b>Je fais un essai</b> et je mesure le résultat (en cm, en secondes, réussi ou non).</li>
      <li><b>Je change une seule valeur</b> : sinon je ne sais pas laquelle a compté.</li>
      <li><b>Je refais l'essai</b> trois fois : un seul essai peut tromper.</li>
      <li><b>Je note</b> dans mon journal d'essais.</li>
    </ol>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Essai</th><th>Ce que j'ai changé</th><th>Résultat mesuré</th><th>Je garde ?</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Programme du simulateur, tourner de 90°</td><td>Le robot tourne de 80° environ</td><td>Non</td></tr>
          <tr><td>2</td><td>Tourner de 98°</td><td>Le robot tourne juste (3 essais sur 3)</td><td>Oui</td></tr>
        </tbody>
      </table>
    </div>

    <h3>4 · Deux méthodes de production, à comparer</h3>
    <div class="trois">
      <div><b>Programmer directement sur le robot</b>Réaliste tout de suite, mais il faut attendre son tour, et chaque essai prend du temps.</div>
      <div><b>Tester d'abord dans le simulateur</b>Rapide, sans casse, tout le monde en même temps, mais il faut ensuite régler sur le vrai robot.</div>
    </div>
    <p>Garde tes mesures : à la fin du projet, tu compareras ces deux méthodes. C'est ce qui permet d'explorer l'énoncé de recherche : <em>les innovations influencent les méthodes de production</em>.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 5 · Du simulateur au vrai robot</h3>
      <p>Le simulateur est un <strong>modèle</strong> qui simplifie la réalité. Sur le vrai robot, le sol, la lumière, le poids et la batterie changent le résultat.</p>
      <p>Pour <strong>mettre au point</strong> : même départ, batterie chargée ; je change <strong>une seule valeur</strong> ; je refais l'essai <strong>trois fois</strong> ; je note dans mon <strong>journal d'essais</strong>.</p>
      <p>Simulateur et vrai robot sont deux <strong>méthodes de production</strong> : je garde mes mesures pour les comparer.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="ordre" data-explication="On envoie le programme, on fait l'essai, on note, puis on ne change qu'une seule valeur avant de recommencer.">
      <p class="q">1. Remets la mise au point dans l'ordre.</p>
      <ol>
        <li>Téléverser le programme dans le CyberPi</li>
        <li>Poser le robot au point de départ et lancer l'essai</li>
        <li>Mesurer et noter le résultat dans le journal</li>
        <li>Changer une seule valeur dans le programme</li>
        <li>Recommencer jusqu'au résultat voulu</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Le sol ou les roues|La lumière|La batterie" data-explication="Chaque écart a une cause physique : la trouver dit quoi régler.">
      <p class="q">2. Quelle est la cause la plus probable ?</p>
      <ol>
        <li data-reponse="Le sol ou les roues">Le robot tourne de 80° au lieu de 90°.</li>
        <li data-reponse="La lumière">Le robot ne voit plus la ligne près de la fenêtre.</li>
        <li data-reponse="La batterie">Le robot est plus lent à la fin du cours qu'au début.</li>
        <li data-reponse="Le sol ou les roues">Le robot avance de 26 cm au lieu de 30 cm.</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">3. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="faux" data-explication="Si on change plusieurs choses, on ne sait pas laquelle a amélioré (ou abîmé) le résultat.">Pour aller plus vite, je change trois valeurs entre deux essais.</li>
        <li data-reponse="vrai" data-explication="Un seul essai peut être un hasard ; trois essais montrent si le réglage est fiable.">Je refais chaque essai plusieurs fois avant de conclure.</li>
        <li data-reponse="vrai" data-explication="En mode Téléverser, le programme reste dans le CyberPi : le câble n'est plus utile.">Après le téléversement, le robot peut rouler sans câble.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice sur le robot et dans le cahier</p>
    <h2 id="t-cahier2">Mon journal d'essais</h2>
    <div class="consigne">
      <ol>
        <li>Recopie le tableau : <strong>Essai · Ce que j'ai changé · Résultat mesuré · Je garde ?</strong></li>
        <li>Téléverse ton programme « carré de 30 cm ». Mesure l'écart entre le point de départ et le point d'arrivée.</li>
        <li>Règle l'angle puis la distance, une valeur à la fois, jusqu'à un écart de moins de 3 cm, trois fois de suite.</li>
        <li>Écris deux phrases : un avantage du simulateur, un avantage du vrai robot, avec une mesure pour chacun.</li>
      </ol>
      <p><strong>Défi :</strong> pendant que tu attends ton tour, prépare dans le simulateur la version suivante de ton programme.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Le mode Direct (Live)</strong> : le robot reste branché et obéit tout de suite à chaque clic. Pratique pour essayer un bloc, mais le robot ne peut pas s'éloigner de l'ordinateur.</p>
        <p><strong>Les encodeurs</strong> : « avancer de 30 cm » utilise les encodeurs des moteurs. « Avancer pendant 1 s » dépend de la batterie. Lequel est le plus fiable ? Mesure-le.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "téléverser un programme dans le mBot2 ;",
    "expliquer pourquoi le vrai robot ne fait pas exactement comme le simulateur ;",
    "mettre au point en changeant une seule valeur à la fois ;",
    "tenir un journal d'essais avec des mesures."], "le simulateur me fait gagner du temps, le vrai robot me dit la vérité : je règle avec des mesures.")

open(sys.argv[1], "w").write(page(5, "Du simulateur au vrai robot", "Du simulateur <span>au vrai robot</span>", "environ 30 min", contenu, "", STYLE))
