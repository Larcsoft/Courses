import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.fil-rouge{background:#204394;color:#fff;border-radius:var(--r);padding:14px 18px;font-weight:700;font-size:1.1rem;line-height:1.45;margin:0}
.chaine{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;margin:8px 0 4px}
.chaine div{flex:1 1 140px;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 12px;border-top:5px solid var(--c,#204394)}
.chaine b{display:block;color:var(--c,#204394);text-transform:uppercase;font-size:.82rem;letter-spacing:.06em}
.chaine .fl{flex:0 0 auto;align-self:center;background:none;box-shadow:none;border:0;padding:0;font-size:1.4rem;color:#8A90A6}
.energie div{--c:#25AAE2}.info div{--c:#0E87B5}
.tableau-wrap{overflow-x:auto}
table.pieces{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
table.pieces th,table.pieces td{padding:9px 12px;text-align:left;border-bottom:1px solid #E6E9F0;vertical-align:top}
table.pieces thead th{background:#204394;color:#fff;font-weight:600}
table.pieces td:first-child{font-weight:700}
.outil{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.outil a,.outil div{display:block;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 16px;text-decoration:none;color:inherit;border-left:5px solid #25AAE2}
.outil b{display:block;color:#204394;font-size:1.05rem;margin-bottom:4px}
.questions3{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.questions3 div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.questions3 b{display:block;color:#1479AD;font-size:1.05rem}
.piege{background:#FFF4E5;border-left:5px solid #25AAE2;border-radius:0 var(--r) var(--r) 0;padding:12px 16px}
.trois{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.trois>div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;min-width:0}
.trois>div>b{display:block;color:#204394;font-size:1.05rem;margin-bottom:4px}
"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Deux robots sur la table… et rien n'est prêt</h2>
    <p class="question" style="margin:0">Le rover de la base, ce sera un de nos robots. Nous en avons de deux sortes : le <strong>mBot2</strong> et l'<strong>ELEGOO Smart Robot Car</strong>. Que sait faire chacun ? Que puis-je faire avec ? Et que leur manque-t-il pour la mission ?</p>
    <p>MacGyver, le héros de série, se sort de tout avec ce qu'il a sous la main. Mais il commence toujours par <strong>bien regarder</strong> ce qu'il a.</p>
    <p>Un designer ne commence jamais par fabriquer. Il commence par <strong>comprendre l'objet</strong> : de quoi il est fait, à quoi sert chaque pièce, ce qu'on peut changer et ce qu'il ne faut surtout pas abîmer. On appelle cela la <strong>rétro-ingénierie</strong> : on « démonte » un objet existant pour comprendre comment il marche.</p>
    <p>Une seule question guide tout le cours, et tous les cours de l'unité :</p>
    <p class="fil-rouge">Que sait faire le robot ? Que puis-je faire avec ? Que faut-il ajouter ou améliorer ?</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Nos robots sont des objets techniques</h2>
    <p>Un <strong>objet technique</strong> est un objet fabriqué par l'être humain pour répondre à un <strong>besoin</strong>. Le mBot2 répond au besoin de se déplacer seul ou piloté, de percevoir son environnement et d'agir sur lui. Pour le comprendre, on le découpe en <strong>sous-ensembles</strong> : chacun remplit une <strong>fonction</strong>.</p>

    <h3>1 · Les trois questions de la rétro-ingénierie</h3>
    <div class="questions3">
      <div><b>Qui fait quoi ?</b>Quelle pièce remplit quelle fonction : mesurer, décider, faire tourner, alimenter…</div>
      <div><b>Avec quoi ?</b>De quelle énergie ou de quelle information la pièce a-t-elle besoin, et d'où vient-elle ?</div>
      <div><b>Sur quoi puis-je agir ?</b>Ce que je peux changer (programme, réglages, instrument) et ce à quoi je dois être vigilant.</div>
    </div>

    <h3>2 · Éclater l'objet en sous-ensembles</h3>
    <p>Ouvre le modèle 3D du mBot2 : tourne-le, éclate-le avec le curseur et clique sur chaque pièce pour lire sa fiche. Tu peux aussi ouvrir le fichier STEP dans <strong>eDrawings</strong> : ses pièces sont déjà rangées par fonction dans l'arbre, à gauche.</p>
    <div class="outil">
      <a href="retro-ingenierie.html" target="_blank" rel="noopener"><b>🧩 Le mBot2 en 3D</b>Vue éclatée, fiche « qui fait quoi » de chaque pièce.</a>
      <a href="fichiers/mBot2-par-fonctions.step" download><b>📐 Fichier pour eDrawings</b>Le robot monté, 6 sous-ensembles rangés par fonction (STEP).</a>
      <a href="fichiers/mBot2-eclate.step" download><b>💥 Version déjà éclatée</b>Le même modèle, pièces écartées (STEP).</a>
    </div>
    <p><small>Modèle simplifié : seules les cotes du CyberPi (84 × 35 × 13 mm) viennent du fabricant. Les autres sont approchées : mesure-les sur le vrai robot.</small></p>

    <h3>3 · Qui fait quoi dans le mBot2 ?</h3>
    <div class="tableau-wrap">
      <table class="pieces">
        <thead><tr><th>Pièce</th><th>Sa fonction (qui fait quoi ?)</th><th>Sous-ensemble</th></tr></thead>
        <tbody>
          <tr><td>Châssis et roulette folle</td><td>Porter toutes les pièces, soutenir l'avant du robot</td><td>Structure</td></tr>
          <tr><td>Batterie (dans le shield)</td><td>Stocker et fournir l'énergie électrique</td><td>Chaîne d'énergie</td></tr>
          <tr><td>Moteurs à encodeur</td><td>Transformer l'énergie électrique en rotation, mesurer l'angle parcouru</td><td>Chaîne d'énergie</td></tr>
          <tr><td>Roues</td><td>Transmettre le mouvement au sol</td><td>Chaîne d'énergie</td></tr>
          <tr><td>Capteur à ultrasons</td><td>Mesurer la distance d'un obstacle</td><td>Chaîne d'information</td></tr>
          <tr><td>Capteur quadruple RGB</td><td>Détecter la ligne noire et les couleurs au sol</td><td>Chaîne d'information</td></tr>
          <tr><td>CyberPi</td><td>Exécuter le programme : décider, afficher, émettre un son</td><td>Chaîne d'information</td></tr>
        </tbody>
      </table>
    </div>

    <h3>4 · Et l'ELEGOO ? Comparer deux robots</h3>
    <p>Les deux robots remplissent les mêmes fonctions, mais pas avec les mêmes pièces. C'est en les comparant qu'on voit ce que chacun sait faire, et ce qui lui manque.</p>
    <!-- Fiche ELEGOO Smart Robot Car V4.0 : à vérifier sur le robot acheté (version, capteurs, logiciel par blocs). -->
    <div class="tableau-wrap">
      <table class="pieces">
        <thead><tr><th>Fonction</th><th>mBot2</th><th>ELEGOO Smart Robot Car</th></tr></thead>
        <tbody>
          <tr><td>Traiter (décider)</td><td>CyberPi</td><td>Carte Arduino Uno</td></tr>
          <tr><td>Voir les obstacles</td><td>Capteur à ultrasons fixe</td><td>Capteur à ultrasons sur un servomoteur : il peut tourner la tête</td></tr>
          <tr><td>Voir le sol</td><td>Capteur quadruple RGB : la ligne et les couleurs</td><td>Trois capteurs de ligne : noir ou blanc, pas de couleurs</td></tr>
          <tr><td>Se déplacer</td><td>2 moteurs à encodeur : ils mesurent l'angle parcouru</td><td>4 moteurs sans encodeur : 4 roues motrices</td></tr>
          <tr><td>Être piloté</td><td>Depuis l'ordinateur, avec mBlock</td><td>Télécommande infrarouge ou application</td></tr>
          <tr><td>Montrer, signaler</td><td>Écran couleur, 5 LED, haut-parleur</td><td>Quelques LED, pas d'écran</td></tr>
          <tr><td>Se monter</td><td>Livré monté</td><td>Kit à monter soi-même</td></tr>
        </tbody>
      </table>
    </div>
    <p class="piege"><strong>Comparer, ce n'est pas classer.</strong> L'ELEGOO tourne la tête pour regarder autour de lui ; le mBot2 avance plus précisément grâce à ses encodeurs. Chaque robot a ses forces : on choisit selon la mission.</p>

    <h3>5 · Les deux chaînes du robot</h3>
    <p>Dans un robot, deux chaînes travaillent ensemble. La <strong>chaîne d'information</strong> décide ; la <strong>chaîne d'énergie</strong> agit.</p>
    <p><strong>Chaîne d'information</strong> (avec quoi le robot décide)</p>
    <div class="chaine info">
      <div><b>Acquérir</b>Capteur à ultrasons, capteur quadruple RGB</div><div class="fl">→</div>
      <div><b>Traiter</b>CyberPi (le programme)</div><div class="fl">→</div>
      <div><b>Communiquer</b>Ordres aux moteurs, écran, LED, son</div>
    </div>
    <p><strong>Chaîne d'énergie</strong> (avec quoi le robot agit)</p>
    <div class="chaine energie">
      <div><b>Alimenter</b>Batterie 2 500 mAh</div><div class="fl">→</div>
      <div><b>Distribuer</b>Carte du shield</div><div class="fl">→</div>
      <div><b>Convertir</b>Moteurs</div><div class="fl">→</div>
      <div><b>Transmettre</b>Roues</div>
    </div>
    <p>Exemple : le robot s'arrête devant un mur. Le capteur à ultrasons <strong>mesure</strong> 9 cm, le CyberPi <strong>compare</strong> avec 10 cm et <strong>décide</strong> d'arrêter, le shield <strong>coupe</strong> l'énergie des moteurs, les roues <strong>s'arrêtent</strong>.</p>

    <h3>6 · Sur quoi puis-je agir ? Que manque-t-il pour la mission ?</h3>
    <div class="questions3">
      <div><b>Je peux changer</b>Le programme (stratégie, vitesse, distances), les LED, l'écran, les sons ; ajouter un instrument fixé sur le châssis.</div>
      <div><b>Je dois être vigilant</b>Ne pas cacher les capteurs ni l'écran, ne pas appuyer sur le CyberPi, garder l'interrupteur et la prise USB libres.</div>
      <div><b>Je dois surveiller</b>Le poids ajouté (il ralentit le robot et vide la batterie), la charge de la batterie avant chaque essai.</div>
    </div>
    <div class="trois" style="margin-top:12px">
      <div><b>À ajouter : un instrument</b>Aucun des deux robots ne sait ramasser un échantillon. Il faudra lui ajouter une <strong>pelle</strong>, et un <strong>habillage</strong>.</div>
      <div><b>À améliorer : le programme</b>Les capteurs sont là, mais le robot ne sait pas encore éviter les roches ni envoyer un signal : c'est le <strong>programme</strong> qui le lui apprendra.</div>
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 3 · Mission MacGyver</h3>
      <p>Un <strong>objet technique</strong> répond à un besoin. Pour le comprendre, je fais de la <strong>rétro-ingénierie</strong> : je l'éclate en <strong>sous-ensembles</strong> et je me demande <strong>qui fait quoi, avec quoi, et sur quoi je peux agir</strong>.</p>
      <p>Comparer deux robots montre ce que chacun <strong>sait faire</strong> et ce qui lui <strong>manque</strong> : ce qu'il faut <strong>ajouter</strong> (un instrument) ou <strong>améliorer</strong> (le programme).</p>
      <p><strong>Chaîne d'information</strong> : acquérir (capteurs) → traiter (CyberPi) → communiquer (ordres, écran, son).</p>
      <p><strong>Chaîne d'énergie</strong> : alimenter (batterie) → distribuer (shield) → convertir (moteurs) → transmettre (roues).</p>
      <p>Je peux agir sur le <strong>programme</strong> et sur les <strong>instruments</strong>, sans cacher les capteurs ni abîmer le CyberPi.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Mesurer une distance|Détecter la ligne et les couleurs|Exécuter le programme|Faire tourner une roue|Stocker l'énergie" data-explication="Chaque pièce remplit une seule fonction principale : c'est ce qu'on appelle « qui fait quoi ».">
      <p class="q">1. Qui fait quoi ?</p>
      <ol>
        <li data-reponse="Mesurer une distance">Capteur à ultrasons</li>
        <li data-reponse="Détecter la ligne et les couleurs">Capteur quadruple RGB</li>
        <li data-reponse="Exécuter le programme">CyberPi</li>
        <li data-reponse="Faire tourner une roue">Moteur à encodeur</li>
        <li data-reponse="Stocker l'énergie">Batterie</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Chaîne d'information|Chaîne d'énergie|Structure" data-explication="L'information sert à décider, l'énergie sert à agir, la structure porte le tout.">
      <p class="q">2. Dans quel sous-ensemble ?</p>
      <ol>
        <li data-reponse="Chaîne d'information">Capteur à ultrasons</li>
        <li data-reponse="Chaîne d'énergie">Roues</li>
        <li data-reponse="Chaîne d'information">CyberPi</li>
        <li data-reponse="Chaîne d'énergie">Batterie</li>
        <li data-reponse="Structure">Châssis</li>
      </ol>
    </div>

    <div class="exo" data-type="ordre" data-explication="L'information va du capteur au CyberPi ; l'ordre passe ensuite par le shield jusqu'aux moteurs, puis aux roues.">
      <p class="q">3. Le robot s'arrête devant un mur. Remets les étapes dans l'ordre.</p>
      <ol>
        <li>Le capteur à ultrasons mesure la distance du mur</li>
        <li>Le CyberPi compare la distance avec 10 cm</li>
        <li>Le CyberPi envoie l'ordre d'arrêt</li>
        <li>Le shield coupe l'énergie des moteurs</li>
        <li>Les roues s'arrêtent</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="faux" data-explication="Le capteur quadruple RGB regarde le sol : s'il est caché, le robot ne voit plus ni la ligne ni les couleurs.">Un instrument peut cacher le capteur quadruple RGB sans problème.</li>
        <li data-reponse="vrai" data-explication="Les moteurs doivent fournir plus d'effort : la batterie se vide plus vite et le robot ralentit.">Plus le robot est lourd, plus il dépense d'énergie.</li>
        <li data-reponse="faux" data-explication="Le capteur à ultrasons mesure seulement une distance. Les couleurs, c'est le capteur quadruple RGB.">Le capteur à ultrasons reconnaît les couleurs.</li>
        <li data-reponse="vrai" data-explication="Le programme est le premier levier : stratégie, vitesse, distances, sons et lumières.">Je peux améliorer le robot sans le démonter, en changeant son programme.</li>
        <li data-reponse="faux" data-explication="Ses trois capteurs de ligne voient seulement le noir et le blanc. Les couleurs, c'est le capteur quadruple RGB du mBot2.">L'ELEGOO reconnaît les couleurs au sol.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Ma fiche MacGyver</h2>
    <div class="consigne">
      <ol>
        <li>Recopie le tableau : <strong>Pièce · Ce qu'elle fait · Ce que je peux faire (programme ou instrument) · Attention à…</strong></li>
        <li>Remplis une ligne pour 5 pièces du mBot2 : CyberPi, capteur à ultrasons, capteur quadruple RGB, moteurs, batterie. Aide-toi du modèle 3D et du vrai robot.</li>
        <li>Observe l'ELEGOO : pour chaque fonction du tableau 4, écris une chose qu'il fait <strong>mieux</strong> ou <strong>moins bien</strong> que le mBot2.</li>
        <li>Dessine la <strong>chaîne d'information</strong> du robot qui suit une ligne noire (acquérir → traiter → communiquer), avec le nom des pièces.</li>
        <li>Écris une phrase qui répond au fil rouge : « Pour la mission rover, il faut surtout ajouter … et améliorer … parce que … ».</li>
      </ol>
      <p><strong>Défi :</strong> mesure au pied à coulisse la largeur du robot et le diamètre d'une roue. Compare avec le modèle 3D : quelle cote est la plus fausse ?</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Option énergie</strong> : la batterie stocke environ 2,5 Ah sous 3,7 V, soit à peu près 33 000 J. La puissance d'un appareil se calcule avec <strong>P = U × I</strong> (en watts). Cherche l'intensité d'un moteur qui roule et calcule sa puissance. Le simulateur affiche l'énergie dépensée sur un parcours : essaie deux vitesses et compare.</p>
        <p><strong>eDrawings</strong> : dans l'arbre, masque un sous-ensemble entier (clic droit, Masquer) pour voir ce qu'il cache. Utilise l'outil de mesure pour comparer les cotes du modèle.</p>
        <p><strong>Les encodeurs</strong> : chaque moteur sait de combien de degrés il a tourné. C'est ce qui permet au robot d'avancer de 30 cm précis. Comment ferait-il sans eux ?</p>
      </div>
    </details>
  </section>
""" + bilan([
    "expliquer ce qu'est un objet technique et la rétro-ingénierie ;",
    "dire qui fait quoi pour chaque pièce du mBot2 ;",
    "ranger les pièces dans la chaîne d'information ou la chaîne d'énergie ;",
    "comparer deux robots et dire ce qu'il faut ajouter ou améliorer pour une mission."], "avant d'agir, je regarde ce que j'ai : que sait faire le robot, que puis-je faire avec, que lui manque-t-il ?")

open(sys.argv[1], "w").write(page(3, "Mission MacGyver", "Mission <span>MacGyver</span>", "environ 2 h", contenu, "", style))
