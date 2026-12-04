import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE, prog

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Le rover a besoin d'un pilote</h2>
    <p class="question" style="margin:0">Dans l'épreuve de l'échantillon, il faut aller le chercher entre les roches et le rapporter à la base. Il est placé au hasard : impossible de tout prévoir. Qui conduit ?</p>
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
      <div><b>La pelle-pince</b>""" + prog(["quand la touche 1 est pressée", "fermer la pince (attraper l'objet)"]) + prog(["quand la touche 2 est pressée", "ouvrir la pince (déposer l'objet)"]) + """</div>
    </div>
    <div class="outil">
      <a href="simulateur.html" target="_blank" rel="noopener"><b>🤖 Essayer sur le terrain « Rover : l'échantillon »</b>Les flèches et les touches 1 à 4 du clavier (ou les boutons à l'écran) sont la télécommande.</a>
    </div>

    <h3>1 · Piloter à la main ou préprogrammer ?</h3>
    <p>Une <strong>action préprogrammée</strong> est une suite de blocs lancée par une seule touche. Exemple : la touche 3 dépose l'échantillon et fait demi-tour.</p>
    """ + prog(["quand la touche 3 est pressée", "ouvrir la pince (déposer l'objet)", "reculer de 10 cm", "tourner à droite de 180 °", "allumer les LED en vert"]) + """
    <div class="trois" style="margin-top:12px">
      <div><b>À la main</b>Je m'adapte à l'imprévu (un échantillon près d'une roche), mais je suis plus lent et je peux me tromper.</div>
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
    <p>Des pas trop grands (avancer de 30 cm, tourner de 90°) rendent le pilotage brutal ; des pas trop petits le rendent lent. Essaie plusieurs valeurs et garde celles qui te permettent d'attraper l'échantillon du premier coup.</p>

    <h3>4 · Le signal : lumière, son et rythme</h3>
    <p>Arrivé à la base, le rover envoie un <strong>signal</strong> : une suite de couleurs et de notes, <strong>en rythme</strong>. Le bloc « attendre le prochain temps de la musique » cale chaque geste sur le battement (100 battements par minute).</p>
    """ + prog(["quand on clique sur ▶ Lancer", "répéter 3 fois", "    allumer les LED en rouge", "    jouer la note do pendant 0.25 s", "    attendre le prochain temps de la musique", "    allumer les LED en vert", "    jouer la note sol pendant 0.25 s", "    attendre le prochain temps de la musique", "éteindre les LED"]) + """
    <div class="outil">
      <a href="simulateur.html" target="_blank" rel="noopener"><b>📡 Essayer sur le terrain « Rover : le signal »</b>Le simulateur joue le battement : regarde si ton rover reste bien en rythme.</a>
    </div>
    <p class="piege"><strong>En rythme</strong>, ce n'est pas « vite » : chaque changement de couleur ou de note doit tomber sur un temps. Une note trop longue décale tout le reste.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 6 · La télécommande et le signal</h3>
      <p>Avec une télécommande, chaque touche est un <strong>événement</strong> : j'écris un petit programme sous chaque touche.</p>
      <p>Une <strong>action préprogrammée</strong> lance une suite de blocs avec une seule touche : plus rapide et plus précis, mais il faut l'avoir prévue.</p>
      <p>Piloter à la main permet de <strong>s'adapter</strong> ; préprogrammer permet d'être <strong>rapide et régulier</strong>. Le bon pilote combine les deux.</p>
      <p>Un <strong>signal</strong> est une suite de lumières et de sons. Pour qu'il soit <strong>en rythme</strong>, j'attends le prochain temps entre deux gestes.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="avancer|reculer|tourner à gauche|tourner à droite|fermer la pince" data-explication="Une touche = un événement = un petit programme.">
      <p class="q">1. Programme la télécommande du rover.</p>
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
        <li data-reponse="À la main">Contourner une roche près de l'échantillon</li>
        <li data-reponse="Préprogrammé">Faire exactement le même demi-tour à chaque fois</li>
        <li data-reponse="Préprogrammé">Gagner du temps sur un geste répété</li>
        <li data-reponse="À la main">Rattraper l'échantillon qui a glissé</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le simulateur et le cahier</p>
    <h2 id="t-cahier2">Ma télécommande de rover</h2>
    <div class="consigne">
      <ol>
        <li>Terrain <strong>Rover : l'échantillon</strong> : programme les quatre flèches et les touches 1 et 2 (pince).</li>
        <li>Rapporte l'échantillon à la main et note ton temps.</li>
        <li>Crée une action préprogrammée (touche 3 ou 4) pour un geste que tu répètes souvent. Refais la partie et note ton temps.</li>
        <li>Dans le cahier : dessine ta télécommande (une case par touche, ce qu'elle fait) et compare tes deux temps en une phrase.</li>
      </ol>
      <p><strong>Défi :</strong> terrain <strong>Rover : le signal</strong>. Programme un signal de 3 couleurs et 3 notes, en rythme, qui dure moins de 20 secondes.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Retour automatique</strong> : crée une action préprogrammée qui ramène le rover vers la base en surveillant les ultrasons. Le pilote n'a plus qu'à appuyer sur une touche.</p>
        <p><strong>Pilote et copilote</strong> : à deux, l'un pilote, l'autre guide et surveille le temps. C'est une vraie organisation d'équipe.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "programmer une touche avec un bloc événement ;",
    "créer une action préprogrammée lancée par une seule touche ;",
    "comparer le pilotage à la main et le préprogrammé ;",
    "régler la taille des pas pour piloter avec précision ;",
    "programmer un signal de lumières et de sons en rythme."], "une touche, un petit programme : je pilote à la main et je préprogramme les gestes répétés.")

open(sys.argv[1], "w").write(page(6, "La télécommande et le signal", "La télécommande <span>et le signal</span>", "environ 30 min", contenu, "", STYLE))
