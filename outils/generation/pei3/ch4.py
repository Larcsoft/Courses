import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE, prog

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Le robot facteur a besoin d'un pilote</h2>
    <p class="question" style="margin:0">Dans l'épreuve du facteur, il faut amener chaque colis dans la maison de sa couleur, le plus vite possible. Le terrain change à chaque partie : impossible de tout prévoir. Qui conduit ?</p>
    <p>Cette fois, c'est <strong>toi</strong>. Le robot obéit aux touches d'une <strong>télécommande</strong> (le clavier, une tablette ou un smartphone). Mais un bon pilote ne fait pas tout à la main : il <strong>préprogramme</strong> certaines actions pour aller plus vite et se tromper moins.</p>
    <p class="fil-rouge">Qui fait quoi ? Le pilote décide, le programme exécute. Sur quoi puis-je agir ? Sur ce que fait chaque touche.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Une touche = un événement</h2>
    <p>Jusqu'ici, ton programme avait un seul départ : « quand on clique sur ▶ Lancer ». Avec une télécommande, chaque touche est un <strong>événement</strong> : on écrit un petit programme sous chaque touche.</p>
    <div class="trois">
      <div><b>Avancer et reculer</b>""" + prog(["quand la touche ↑ est pressée", "avancer de 10 cm"]) + prog(["quand la touche ↓ est pressée", "reculer de 10 cm"]) + """</div>
      <div><b>Tourner</b>""" + prog(["quand la touche ← est pressée", "tourner à gauche de 15 °"]) + prog(["quand la touche → est pressée", "tourner à droite de 15 °"]) + """</div>
      <div><b>La pince</b>""" + prog(["quand la touche 1 est pressée", "fermer la pince (attraper le colis)"]) + prog(["quand la touche 2 est pressée", "ouvrir la pince (déposer le colis)"]) + """</div>
    </div>
    <div class="outil">
      <a href="simulateur.html" target="_blank" rel="noopener"><b>🤖 Essayer sur le terrain « Robot facteur »</b>Les flèches et les touches 1 à 4 du clavier (ou les boutons à l'écran) sont la télécommande.</a>
    </div>

    <h3>1 · Piloter à la main ou préprogrammer ?</h3>
    <p>Une <strong>action préprogrammée</strong> est une suite de blocs lancée par une seule touche. Exemple : la touche 3 dépose le colis et fait demi-tour.</p>
    """ + prog(["quand la touche 3 est pressée", "ouvrir la pince (déposer le colis)", "reculer de 10 cm", "tourner à droite de 180 °", "allumer les LED en vert"]) + """
    <div class="trois" style="margin-top:12px">
      <div><b>À la main</b>Je m'adapte à l'imprévu (un colis mal placé), mais je suis plus lent et je peux me tromper.</div>
      <div><b>Préprogrammé</b>Rapide, précis et toujours pareil, mais il faut avoir prévu la situation et réglé les valeurs.</div>
      <div><b>Le bon pilote</b>Combine les deux : il pilote à la main et garde 2 ou 3 actions préprogrammées pour les gestes répétés.</div>
    </div>

    <h3>2 · Avec le vrai robot</h3>
    <p>Le mBot2 n'a pas de récepteur de télécommande infrarouge. On le pilote :</p>
    <ul>
      <li>depuis <strong>mBlock</strong>, en mode <strong>Direct</strong> : un lutin reçoit les touches du clavier et envoie un message au robot (câble USB ou Bluetooth) ;</li>
      <li>ou depuis l'<strong>application</strong> sur tablette ou smartphone, en Bluetooth.</li>
    </ul>
    <p>Ton professeur te dira laquelle on utilise en classe. Dans les deux cas, la logique est la même : <strong>une touche, un petit programme</strong>.</p>

    <h3>3 · Régler la précision</h3>
    <p>Des pas trop grands (avancer de 30 cm, tourner de 90°) rendent le pilotage brutal ; des pas trop petits le rendent lent. Essaie plusieurs valeurs et garde celles qui te permettent de déposer un colis du premier coup.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 4 · mBlock et la télécommande</h3>
      <p>Avec une télécommande, chaque touche est un <strong>événement</strong> : j'écris un petit programme sous chaque touche.</p>
      <p>Une <strong>action préprogrammée</strong> lance une suite de blocs avec une seule touche : plus rapide et plus précis, mais il faut l'avoir prévue.</p>
      <p>Piloter à la main permet de <strong>s'adapter</strong> ; préprogrammer permet d'être <strong>rapide et régulier</strong>. Le bon pilote combine les deux.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="avancer|reculer|tourner à gauche|tourner à droite|fermer la pince" data-explication="Une touche = un événement = un petit programme.">
      <p class="q">1. Programme la télécommande du facteur.</p>
      <ol>
        <li data-reponse="avancer">Touche ↑</li>
        <li data-reponse="reculer">Touche ↓</li>
        <li data-reponse="tourner à gauche">Touche ←</li>
        <li data-reponse="tourner à droite">Touche →</li>
        <li data-reponse="fermer la pince">Touche 1</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Une action préprogrammée enchaîne plusieurs blocs avec une seule touche.">
      <p class="q">2. Laquelle est une action préprogrammée ?</p>
      <div class="choix"><button>Touche ↑ : avancer de 10 cm</button><button data-ok>Touche 3 : ouvrir la pince, reculer, faire demi-tour</button><button>Touche 1 : fermer la pince</button></div>
    </div>

    <div class="exo" data-type="associer" data-options="À la main|Préprogrammé" data-explication="La main s'adapte ; le préprogrammé est rapide et régulier.">
      <p class="q">3. Quelle solution a cet avantage ?</p>
      <ol>
        <li data-reponse="À la main">Contourner un colis tombé au mauvais endroit</li>
        <li data-reponse="Préprogrammé">Faire exactement le même demi-tour à chaque fois</li>
        <li data-reponse="Préprogrammé">Gagner du temps sur un geste répété</li>
        <li data-reponse="À la main">Réagir à un robot adverse qui bloque le passage</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le simulateur et le cahier</p>
    <h2 id="t-cahier2">Ma télécommande de facteur</h2>
    <div class="consigne">
      <ol>
        <li>Terrain <strong>Robot facteur</strong> : programme les quatre flèches et les touches 1 et 2 (pince).</li>
        <li>Livre les 4 colis à la main et note ton temps.</li>
        <li>Crée une action préprogrammée (touche 3 ou 4) pour un geste que tu répètes souvent. Refais la partie et note ton temps.</li>
        <li>Dans le cahier : dessine ta télécommande (une case par touche, ce qu'elle fait) et compare tes deux temps en une phrase.</li>
      </ol>
      <p><strong>Défi :</strong> place les colis « au hasard ». Ton action préprogrammée marche-t-elle encore ? Pourquoi ?</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Le capteur de couleur de la pince</strong> : le bloc « couleur du colis porté » permet une action qui choisit seule la bonne maison. Le pilote n'a plus qu'à appuyer sur une touche.</p>
        <p><strong>Pilote et copilote</strong> : à deux, l'un pilote, l'autre annonce le prochain colis et surveille le temps. C'est une vraie organisation d'écurie.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "programmer une touche avec un bloc événement ;",
    "créer une action préprogrammée lancée par une seule touche ;",
    "comparer le pilotage à la main et le préprogrammé ;",
    "régler la taille des pas pour piloter avec précision."], "une touche, un petit programme : je pilote à la main et je préprogramme les gestes répétés.")

open(sys.argv[1], "w").write(page(4, "mBlock et la télécommande", "mBlock et <span>la télécommande</span>", "environ 1 h", contenu, "", STYLE))
