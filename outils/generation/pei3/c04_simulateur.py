import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE, prog

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Cinq mBot2 pour toute la classe ?</h2>
    <p class="question" style="margin:0">Il n'y a que quelques robots pour toute la classe. Si chacun attend son tour pour essayer son idée, on n'avancera pas. Comment tester une stratégie sans avoir le robot dans les mains ?</p>
    <p>Les ingénieurs ont la même question : avant de fabriquer une voiture ou une fusée, ils la font rouler ou voler dans un <strong>simulateur</strong>. C'est une <strong>innovation</strong> qui change la manière de produire. Toi aussi, tu vas programmer le rover dans un simulateur, avec les mêmes blocs que dans mBlock.</p>
    <p class="fil-rouge">Qui fait quoi ? Le programme décide, le robot obéit. Sur quoi puis-je agir ? Sur chaque bloc.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Programmer par blocs</h2>
    <p>Un <strong>programme</strong> est une suite d'instructions que le CyberPi exécute <strong>dans l'ordre</strong>, de haut en bas. Dans mBlock, chaque instruction est un <strong>bloc</strong> que l'on emboîte.</p>
    <div class="outil">
      <a href="simulateur.html" target="_blank" rel="noopener"><b>🤖 Ouvrir le simulateur</b>Les blocs à gauche, le terrain à droite. Ton travail est gardé dans ce navigateur ; « Enregistrer » le met dans un fichier.</a>
    </div>

    <h3>1 · Les familles de blocs</h3>
    <div class="familles">
      <div style="--c:#E0A800"><b>Événements</b>Le départ : « quand on clique sur ▶ Lancer ». Sans lui, rien ne démarre.</div>
      <div style="--c:#4C6EF5"><b>Mouvements</b>Avancer, reculer, tourner : en secondes, en centimètres ou en degrés.</div>
      <div style="--c:#12B886"><b>Capteurs</b>Distance aux ultrasons, ligne noire, couleur : ce que le robot perçoit.</div>
      <div style="--c:#F08C00"><b>Contrôle</b>Répéter, si… alors, attendre jusqu'à : la logique du programme.</div>
      <div style="--c:#AE3EC9"><b>Lumière et son</b>LED, écran, notes : ce que le robot montre au public.</div>
    </div>

    <h3>2 · Les trois structures de base</h3>
    <div class="trois">
      <div><b>La séquence</b>Les blocs s'exécutent l'un après l'autre.""" + prog(["quand on clique sur ▶ Lancer", "avancer de 30 cm", "tourner à droite de 90 °", "avancer de 30 cm"]) + """</div>
      <div><b>La boucle</b>On répète des blocs un nombre de fois, ou indéfiniment.""" + prog(["quand on clique sur ▶ Lancer", "répéter 4 fois", "    avancer de 30 cm", "    tourner à droite de 90 °"]) + """</div>
      <div><b>La condition</b>Le robot choisit selon ce que mesure un capteur.""" + prog(["quand on clique sur ▶ Lancer", "répéter indéfiniment", "    si distance (cm) &lt; 10 alors", "        tourner à droite de 90 °", "    sinon", "        avancer à 50 % de puissance"]) + """</div>
    </div>
    <p class="piege"><strong>Le piège n° 1</strong> : un « si » placé une seule fois au départ n'est testé qu'<strong>une seule fois</strong>. Pour que le robot surveille sans arrêt, le « si » doit être <strong>dans une boucle</strong>, ou il faut « attendre jusqu'à… ».</p>

    <h3>3 · De l'idée au programme : l'algorigramme</h3>
    <p>Avant d'emboîter des blocs, on dessine sa stratégie avec un <strong>algorigramme</strong> : un rectangle pour une action, un losange pour une question (oui / non), des flèches pour l'ordre.</p>
    <figure class="algo">
      <svg viewBox="0 0 520 300" role="img" aria-label="Algorigramme : départ, avancer, obstacle à moins de 10 cm ? si oui tourner à droite, si non revenir à avancer">
        <defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#52607A"/></marker></defs>
        <rect x="190" y="10" width="140" height="38" rx="19" fill="#E0A800"/><text x="260" y="34" text-anchor="middle" fill="#fff" font-weight="700">Départ</text>
        <rect x="190" y="78" width="140" height="40" rx="6" fill="#4C6EF5"/><text x="260" y="103" text-anchor="middle" fill="#fff">Avancer</text>
        <polygon points="260,148 360,192 260,236 160,192" fill="#F08C00"/><text x="260" y="188" text-anchor="middle" fill="#fff" font-size="13">Obstacle à</text><text x="260" y="204" text-anchor="middle" fill="#fff" font-size="13">moins de 10 cm ?</text>
        <rect x="400" y="172" width="110" height="40" rx="6" fill="#4C6EF5"/><text x="455" y="197" text-anchor="middle" fill="#fff">Tourner</text>
        <path d="M260 48V76M260 118V146M360 192H398" stroke="#52607A" stroke-width="2" fill="none" marker-end="url(#f)"/>
        <path d="M160 192H110V98H188" stroke="#52607A" stroke-width="2" fill="none" marker-end="url(#f)"/>
        <path d="M455 212V270H60V98H188" stroke="#52607A" stroke-width="2" fill="none"/>
        <text x="372" y="184" font-size="13" fill="#52607A">oui</text><text x="122" y="184" font-size="13" fill="#52607A">non</text>
      </svg>
    </figure>

    <h3>4 · Tester, observer, corriger</h3>
    <ol class="etapes-test">
      <li><b>Je prévois</b> ce que le robot doit faire.</li>
      <li><b>Je lance</b> et j'observe : le robot fait-il ce que j'avais prévu ?</li>
      <li><b>Je change une seule chose</b> (une valeur, un bloc), puis je relance.</li>
      <li><b>Je note</b> ce qui a marché dans mon journal d'essais.</li>
    </ol>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 4 · Programmer par blocs dans le simulateur</h3>
      <p>Un <strong>programme</strong> est une suite d'instructions exécutées dans l'ordre. Il commence toujours par un bloc <strong>Événement</strong>.</p>
      <p>Trois structures : la <strong>séquence</strong> (l'un après l'autre), la <strong>boucle</strong> (répéter), la <strong>condition</strong> (si… alors… sinon, selon un capteur).</p>
      <p>Un « si » qui doit surveiller sans arrêt se place <strong>dans une boucle</strong>.</p>
      <p>Avant de programmer, je dessine un <strong>algorigramme</strong>. Pour tester : je prévois, je lance, je change <strong>une seule chose</strong>, je note.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="qcm" data-explication="4 fois : avancer de 30 cm puis tourner de 90° dessine les 4 côtés d'un carré.">
      <p class="q">1. Avec le programme « répéter 4 fois : avancer de 30 cm, tourner à droite de 90° », le robot…</p>
      <div class="choix"><button>avance tout droit sur 120 cm</button><button data-ok>dessine un carré de 30 cm de côté</button><button>tourne sur place 4 fois</button></div>
    </div>

    <div class="exo" data-type="qcm" data-explication="Sans boucle, la distance est mesurée une seule fois, au départ, quand le mur est encore loin.">
      <p class="q">2. « avancer à 50 % ; si distance &lt; 10 alors arrêter les moteurs » : le robot percute le mur. Pourquoi ?</p>
      <div class="choix"><button>Le capteur est en panne</button><button data-ok>Le « si » n'est testé qu'une fois : il manque une boucle</button><button>10 cm, c'est trop loin pour le capteur</button></div>
    </div>

    <div class="exo" data-type="associer" data-options="Événements|Mouvements|Capteurs|Contrôle" data-explication="Chaque famille a sa couleur dans mBlock : cela aide à lire un programme.">
      <p class="q">3. À quelle famille appartient chaque bloc ?</p>
      <ol>
        <li data-reponse="Événements">quand on clique sur ▶ Lancer</li>
        <li data-reponse="Mouvements">tourner à gauche de 90 °</li>
        <li data-reponse="Capteurs">distance mesurée par ultrasons (cm)</li>
        <li data-reponse="Contrôle">répéter indéfiniment</li>
        <li data-reponse="Contrôle">attendre jusqu'à…</li>
      </ol>
    </div>

    <div class="exo" data-type="ordre" data-explication="On part, on avance, on attend d'être près du mur, on s'arrête, puis on signale avec les LED.">
      <p class="q">4. Le robot doit avancer, s'arrêter à 10 cm du mur, puis allumer ses LED en rouge. Remets les blocs dans l'ordre.</p>
      <ol>
        <li>quand on clique sur ▶ Lancer</li>
        <li>avancer à 50 % de puissance</li>
        <li>attendre jusqu'à distance &lt; 10 cm</li>
        <li>arrêter les moteurs</li>
        <li>allumer les LED en rouge</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le simulateur et le cahier</p>
    <h2 id="t-cahier2">Mes trois premiers défis</h2>
    <div class="consigne">
      <ol>
        <li>Terrain <strong>Entraînement : suivre une ligne</strong>. Fais faire au robot un carré, puis un triangle (quel angle ?).</li>
        <li>Même terrain : le robot avance et s'arrête à 10 cm du mur, puis allume ses LED. Dessine d'abord l'algorigramme dans ton cahier.</li>
        <li>Terrain <strong>Rover : la traversée du champ de roches</strong> : lance le programme de départ plusieurs fois. Les roches changent de place : pourquoi un programme « avancer de 50 cm, tourner… » ne peut pas marcher ? Dessine l'algorigramme d'une stratégie qui utilise les <strong>ultrasons</strong>, puis programme-la.</li>
        <li>Ton rover est-il arrivé ? Ajoute « attendre jusqu'à la sonde L1 voit la couleur bleu » pour qu'il s'arrête dans la base et l'annonce sur l'écran.</li>
        <li>Note dans ton journal d'essais : ce que j'ai changé · ce que j'ai observé · ce que je garde.</li>
      </ol>
      <p><strong>Défi :</strong> passe à 13 roches. Ton rover arrive-t-il encore à la base ? Combien de chocs ? Change une seule chose à la fois pour faire baisser ce nombre.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Les variables</strong> : une variable est une boîte qui garde un nombre (un compteur de virages, un score). Essaie de compter combien de roches le rover a contournées.</p>
        <p><strong>Suivre une ligne</strong> : sur le terrain d'entraînement, fais suivre la ligne noire au robot avec les sondes L1 et R1.</p>
        <p><strong>Les limites du simulateur</strong> : le vrai sol glisse plus ou moins, la lumière change, la batterie s'use. Un programme qui marche dans le simulateur devra être <strong>réglé</strong> sur le vrai robot : c'est le cours 5.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "lire un programme par blocs et dire ce que fera le robot ;",
    "utiliser une séquence, une boucle et une condition ;",
    "placer un test de capteur dans une boucle ;",
    "dessiner un algorigramme avant de programmer."], "je dessine mon idée, je la programme, je la teste en changeant une seule chose à la fois.")

open(sys.argv[1], "w").write(page(4, "Programmer dans le simulateur", "Programmer <span>dans le simulateur</span>", "environ 1 h", contenu, "", STYLE))
