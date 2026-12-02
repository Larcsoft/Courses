import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.fil-rouge{background:#204394;color:#fff;border-radius:var(--r);padding:14px 18px;font-weight:700;font-size:1.1rem;line-height:1.45;margin:0}
.chaine{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;margin:8px 0 4px}
.chaine div{flex:1 1 140px;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 12px;border-top:5px solid var(--c,#204394)}
.chaine b{display:block;color:var(--c,#204394);text-transform:uppercase;font-size:.82rem;letter-spacing:.06em}
.chaine .fl{flex:0 0 auto;align-self:center;background:none;box-shadow:none;border:0;padding:0;font-size:1.4rem;color:#8A90A6}
.energie div{--c:#E07B12}.info div{--c:#0E87B5}
.tableau-wrap{overflow-x:auto}
table.pieces{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
table.pieces th,table.pieces td{padding:9px 12px;text-align:left;border-bottom:1px solid #E6E9F0;vertical-align:top}
table.pieces thead th{background:#204394;color:#fff;font-weight:600}
table.pieces td:first-child{font-weight:700}
.outil{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.outil a,.outil div{display:block;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 16px;text-decoration:none;color:inherit;border-left:5px solid #E07B12}
.outil b{display:block;color:#204394;font-size:1.05rem;margin-bottom:4px}
.questions3{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.questions3 div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.questions3 b{display:block;color:#E07B12;font-size:1.05rem}
"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Un robot posé sur la table… et rien n'est prêt</h2>
    <p class="question" style="margin:0">Notre classe organise un tournoi de robots. Le mBot2 est là, sur la table : il n'a ni programme, ni instrument, ni design. Avant de le programmer ou de l'équiper, que faut-il savoir sur lui ?</p>
    <p>Un designer ne commence jamais par fabriquer. Il commence par <strong>comprendre l'objet</strong> : de quoi il est fait, à quoi sert chaque pièce, ce qu'on peut changer et ce qu'il ne faut surtout pas abîmer. On appelle cela la <strong>rétro-ingénierie</strong> : on « démonte » un objet existant pour comprendre comment il marche.</p>
    <p>Une seule question guide tout le cours, et tous les cours de l'unité :</p>
    <p class="fil-rouge">Qui fait quoi, avec quoi, et sur quoi puis-je agir ?</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Le mBot2 est un objet technique</h2>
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

    <h3>4 · Les deux chaînes du robot</h3>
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

    <h3>5 · Sur quoi puis-je agir ?</h3>
    <div class="questions3">
      <div><b>Je peux changer</b>Le programme (stratégie, vitesse, distances), les LED, l'écran, les sons ; ajouter un instrument fixé sur le châssis.</div>
      <div><b>Je dois être vigilant</b>Ne pas cacher les capteurs ni l'écran, ne pas appuyer sur le CyberPi, garder l'interrupteur et la prise USB libres.</div>
      <div><b>Je dois surveiller</b>Le poids ajouté (il ralentit le robot et vide la batterie), la charge de la batterie avant chaque essai.</div>
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 1 · Le mBot2, objet technique</h3>
      <p>Un <strong>objet technique</strong> répond à un besoin. Pour le comprendre, je fais de la <strong>rétro-ingénierie</strong> : je l'éclate en <strong>sous-ensembles</strong> et je me demande <strong>qui fait quoi, avec quoi, et sur quoi je peux agir</strong>.</p>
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
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Ma fiche de rétro-ingénierie</h2>
    <div class="consigne">
      <ol>
        <li>Recopie le tableau : <strong>Pièce · Ce qu'elle fait · Ce que je peux faire (programme ou instrument) · Attention à…</strong></li>
        <li>Remplis une ligne pour 5 pièces : CyberPi, capteur à ultrasons, capteur quadruple RGB, moteurs, batterie. Aide-toi du modèle 3D et du vrai robot.</li>
        <li>Dessine la <strong>chaîne d'information</strong> du robot qui suit une ligne noire (acquérir → traiter → communiquer), avec le nom des pièces.</li>
        <li>Écris une phrase qui répond au fil rouge : « Pour le tournoi, je peux surtout agir sur … parce que … ».</li>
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
    "dire sur quoi je peux agir et à quoi je dois être vigilant."], "avant d'agir sur un objet, je le comprends : qui fait quoi, avec quoi, et sur quoi puis-je agir ?")

open(sys.argv[1], "w").write(page(1, "Le mBot2, objet technique", "Le mBot2, <span>objet technique</span>", "environ 1 h 30", contenu, "", style))
