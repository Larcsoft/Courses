import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE7 = STYLE + """
.methode{display:grid;gap:10px;counter-reset:m;padding:0;list-style:none}
.methode li{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px 12px 58px;position:relative}
.methode li::before{counter-increment:m;content:counter(m);position:absolute;left:14px;top:12px;width:32px;height:32px;border-radius:50%;background:#204394;color:#fff;font-weight:700;display:grid;place-items:center}
.methode b{color:#204394}
.methode .ex{display:block;margin-top:4px;color:#5A6275}
.dessin{margin:8px 0;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px}
.dessin svg{width:100%;max-width:640px;height:auto;display:block;margin:auto;font-family:inherit}
.dessin p{margin:6px 0 0;text-align:center;font-size:.9rem;color:#5A6275}
"""

# Vues orthogonales cotées de la poignée (projection européenne : dessus sous la face, gauche à droite)
SVG = """<svg viewBox="0 0 640 400" role="img" aria-label="Vues orthogonales cotées de la poignée de règle">
  <defs>
    <marker id="fl" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#E07B12"/></marker>
    <style>
      .co{stroke:#1B2440;stroke-width:2.2;fill:none}
      .ca{stroke:#1B2440;stroke-width:1.2;fill:none;stroke-dasharray:6 4}
      .cot{stroke:#E07B12;stroke-width:1.2;fill:none;marker-start:url(#fl);marker-end:url(#fl)}
      .at{stroke:#E07B12;stroke-width:.8;fill:none}
      .v{font-size:13px;fill:#E07B12;font-weight:700;text-anchor:middle}
      .n{font-size:13px;fill:#204394;font-weight:700;text-anchor:middle}
    </style>
  </defs>
  <!-- VUE DE FACE : 100 x 30 (échelle 2,4 px/mm) origine (60,60) -->
  <text class="n" x="180" y="40">Vue de face</text>
  <path class="co" d="M60 132 L60 60 L300 60 L300 132 L252 132 L252 108 Q180 84 108 108 L108 132 Z"/>
  <line class="ca" x1="60" y1="122" x2="108" y2="122"/><line class="ca" x1="60" y1="129.6" x2="108" y2="129.6"/><line class="ca" x1="252" y1="122" x2="300" y2="122"/><line class="ca" x1="252" y1="129.6" x2="300" y2="129.6"/>
  <line class="at" x1="60" y1="140" x2="60" y2="160"/><line class="at" x1="300" y1="140" x2="300" y2="160"/>
  <line class="cot" x1="60" y1="154" x2="300" y2="154"/><text class="v" x="180" y="150">100</text>
  <line class="at" x1="40" y1="60" x2="54" y2="60"/><line class="at" x1="40" y1="132" x2="54" y2="132"/>
  <line class="cot" x1="44" y1="60" x2="44" y2="132"/><text class="v" x="28" y="100">30</text>
  <line class="at" x1="108" y1="140" x2="108" y2="178"/>
  <line class="cot" x1="60" y1="174" x2="108" y2="174"/><text class="v" x="84" y="170">20</text>
  <!-- VUE DE GAUCHE : 34 x 30 à droite -->
  <text class="n" x="441" y="40">Vue de gauche</text>
  <rect class="co" x="400" y="60" width="82" height="72"/>
  <rect class="co" x="404" y="122" width="74" height="7.6"/>
  <line class="at" x1="400" y1="140" x2="400" y2="160"/><line class="at" x1="482" y1="140" x2="482" y2="160"/>
  <line class="cot" x1="400" y1="154" x2="482" y2="154"/><text class="v" x="441" y="150">34</text>
  <line class="at" x1="484" y1="122" x2="530" y2="122"/><line class="at" x1="484" y1="129.6" x2="530" y2="129.6"/>
  <line class="cot" x1="524" y1="105" x2="524" y2="122"/><line class="cot" x1="524" y1="146" x2="524" y2="129.6"/>
  <text class="v" x="572" y="130">fente 3,2</text>
  <!-- VUE DE DESSUS : 100 x 34 sous la face -->
  <text class="n" x="180" y="232">Vue de dessus</text>
  <rect class="co" x="60" y="250" width="240" height="82"/>
  <line class="ca" x1="108" y1="250" x2="108" y2="332"/><line class="ca" x1="252" y1="250" x2="252" y2="332"/>
  <line class="ca" x1="60" y1="254" x2="300" y2="254"/><line class="ca" x1="60" y1="328" x2="300" y2="328"/>
  <line class="at" x1="306" y1="250" x2="340" y2="250"/><line class="at" x1="306" y1="332" x2="340" y2="332"/>
  <line class="cot" x1="334" y1="250" x2="334" y2="332"/><text class="v" x="352" y="296">34</text>
  <line class="at" x1="60" y1="338" x2="60" y2="360"/><line class="at" x1="300" y1="338" x2="300" y2="360"/>
  <line class="cot" x1="60" y1="354" x2="300" y2="354"/><text class="v" x="180" y="350">100</text>
  <text x="440" y="270" font-size="13" fill="#1B2440">Cotes en mm</text>
  <text x="440" y="290" font-size="13" fill="#1B2440">Règle : 300 × 30 × 3</text>
  <text x="440" y="310" font-size="13" fill="#1B2440">Pointillés : arêtes cachées</text>
  <text x="440" y="330" font-size="13" fill="#1B2440">Matière : PLA, 2 mm d'épaisseur</text>
</svg>"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Ajouter un objet à un autre objet</h2>
    <p class="question" style="margin:0">Quand tu traces un trait au feutre, ta règle étale l'encre. Et pour la soulever, tu dois glisser un ongle dessous. Que pourrait-on <strong>ajouter</strong> à la règle pour régler ces deux problèmes, sans la changer ?</p>
    <p>Tu feras la même chose dans le projet : <strong>ajouter un instrument au mBot2</strong> (une pince, une pelle, un support…) sans modifier le robot. Aujourd'hui, on apprend la <strong>méthode</strong> sur un objet simple : une règle de 30 cm à laquelle on ajoute une <strong>poignée amovible</strong>.</p>
    <p class="fil-rouge">Qui fait quoi ? L'objet hôte existe déjà, l'ajout lui rend un service de plus. Sur quoi puis-je agir ? Sur l'ajout seulement.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">La méthode en 7 étapes</h2>
    <ol class="methode">
      <li><b>Observer l'objet hôte.</b> Ses dimensions, sa matière, les zones à ne pas couvrir.<span class="ex">Règle : 300 × 30 × 3 mm, plastique ; ne pas cacher les graduations ni le bord de traçage.</span></li>
      <li><b>Exprimer le besoin de l'ajout</b> (cours 5).<span class="ex">La poignée rend service à l'élève en agissant sur la règle pour la soulever et la tenir sans étaler l'encre.</span></li>
      <li><b>Adaptabilité : comment l'ajout se fixe.</b> Il s'adapte à l'objet hôte sans l'abîmer et peut s'enlever.<span class="ex">Une pince en U qui serre l'épaisseur de la règle (fente de 3,2 mm pour 3 mm) : sans colle, sans vis, amovible.</span></li>
      <li><b>Principe de fonction : comment l'ajout marche.</b> La forme qui rend le service.<span class="ex">Une arche qui laisse passer les doigts ; ses pieds soulèvent la règle de 1 mm au-dessus de la feuille, donc l'encre ne touche pas le bord.</span></li>
      <li><b>Harmonie : l'ajout va avec l'objet.</b> Proportions, couleurs, poids, style.<span class="ex">Même largeur que la règle (30 mm), longueur d'un tiers de la règle, couleur assortie, plus léger que la règle.</span></li>
      <li><b>Croquis et dessin technique.</b> D'abord un croquis à main levée annoté, puis un dessin coté : <strong>vues orthogonales 2D</strong> (face, dessus, côté) ou <strong>perspective cotée</strong>.<span class="ex">Le dessin ci-dessous, à la main ou dans FreeCAD (mise en plan).</span></li>
      <li><b>Prototype et test.</b> On fabrique (à la main ou en impression 3D) et on vérifie le tableau des contraintes (cours 6).<span class="ex">La poignée tient-elle sur la règle ? Peut-on tracer 10 traits au feutre sans tache ?</span></li>
    </ol>

    <h3>Les trois mots à retenir</h3>
    <div class="trois">
      <div><b>Adaptabilité</b>L'ajout <strong>se fixe</strong> à l'objet hôte sans l'abîmer, et s'enlève.</div>
      <div><b>Principe de fonction</b>La <strong>forme</strong> de l'ajout explique comment il rend son service.</div>
      <div><b>Harmonie</b>L'ajout <strong>va avec</strong> l'objet : proportions, couleurs, poids.</div>
    </div>

    <h3>Le dessin technique de la poignée</h3>
    <div class="dessin">""" + SVG + """<p>Vues orthogonales cotées (projection européenne : la vue de dessus est sous la vue de face, la vue de gauche à droite).</p></div>
    <p class="piege"><strong>Rappel des unités 1 et 2 :</strong> une cote se lit en mm, sans unité écrite ; chaque dimension n'est cotée qu'une fois ; les arêtes cachées sont en pointillés. Pour l'impression 3D, on laisse un peu de jeu (3,2 mm pour une règle de 3 mm).</p>

    <h3>Et pour le mBot2 ?</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Étape</th><th>Sur la règle</th><th>Sur le mBot2 (dans le projet)</th></tr></thead>
        <tbody>
          <tr><td>Observer</td><td>Graduations, bord de traçage</td><td>Capteurs, écran, interrupteur, trous de fixation</td></tr>
          <tr><td>Adaptabilité</td><td>Pince en U, amovible</td><td>Vis M4 dans les trous du châssis ou clip, sans gêner les capteurs</td></tr>
          <tr><td>Principe de fonction</td><td>Arche pour les doigts</td><td>Pince, pelle, bras ou support, selon l'épreuve</td></tr>
          <tr><td>Harmonie</td><td>Couleur, proportions</td><td>Taille et poids adaptés, couleurs de ton écurie</td></tr>
          <tr><td>Fabriquer</td><td>À la main ou imprimé</td><td>Un instrument imprimé et un accessoire fait à la main</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 7 · Concevoir un objet utile à un autre</h3>
      <p>Pour ajouter un objet à un objet hôte : 1. observer l'hôte ; 2. exprimer le besoin ; 3. <strong>adaptabilité</strong> (comment l'ajout se fixe) ; 4. <strong>principe de fonction</strong> (comment il marche) ; 5. <strong>harmonie</strong> (il va avec l'objet) ; 6. croquis puis dessin technique coté ; 7. prototype et test.</p>
      <p>Le dessin technique : <strong>vues orthogonales 2D cotées</strong> (face, dessus, côté) ou <strong>perspective cotée</strong>, cotes en mm.</p>
      <p>Je recopie les trois vues de la poignée.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Adaptabilité|Principe de fonction|Harmonie" data-explication="Se fixer = adaptabilité ; la forme qui rend service = principe de fonction ; aller avec l'objet = harmonie.">
      <p class="q">1. Une pince pour le robot facteur : quel mot convient ?</p>
      <ol>
        <li data-reponse="Adaptabilité">Elle se visse dans deux trous du châssis et s'enlève en 1 minute.</li>
        <li data-reponse="Principe de fonction">Ses deux bras en entonnoir guident le colis vers le centre.</li>
        <li data-reponse="Harmonie">Elle est aussi large que le robot et aux couleurs de l'écurie.</li>
        <li data-reponse="Adaptabilité">Elle laisse libre le capteur à ultrasons.</li>
      </ol>
    </div>

    <div class="exo" data-type="ordre" data-explication="On comprend l'hôte et le besoin avant de chercher une forme, et on dessine avant de fabriquer.">
      <p class="q">2. Remets ces étapes dans l'ordre.</p>
      <ol>
        <li>Observer l'objet hôte</li>
        <li>Exprimer le besoin de l'ajout</li>
        <li>Choisir comment l'ajout se fixe et comment il marche</li>
        <li>Faire le croquis puis le dessin coté</li>
        <li>Fabriquer le prototype et le tester</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="En projection européenne, la vue de dessus se place sous la vue de face.">
      <p class="q">3. Où se place la vue de dessus par rapport à la vue de face ?</p>
      <div class="choix"><button>Au-dessus</button><button data-ok>En dessous</button><button>À gauche</button></div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="faux" data-explication="L'ajout doit s'adapter à l'hôte, pas l'inverse : on ne perce pas le robot.">Pour fixer mon instrument, je peux percer le châssis du mBot2.</li>
        <li data-reponse="vrai" data-explication="Le jeu évite de forcer et de casser la pièce imprimée.">On laisse un peu de jeu entre la pièce imprimée et l'objet hôte.</li>
        <li data-reponse="vrai" data-explication="Une perspective cotée est aussi acceptée.">Le dessin technique peut être en vues orthogonales ou en perspective cotée.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Un ajout pour ma gourde, ma trousse ou ma calculatrice</h2>
    <div class="consigne">
      <ol>
        <li>Choisis un objet hôte et observe-le : mesure-le à la règle, note les zones à ne pas couvrir.</li>
        <li>Imagine un ajout utile. Écris son besoin en une phrase.</li>
        <li>Écris une phrase pour l'adaptabilité, une pour le principe de fonction, une pour l'harmonie.</li>
        <li>Fais un croquis annoté, puis le dessin coté : trois vues orthogonales ou une perspective cotée.</li>
      </ol>
      <p><strong>Défi :</strong> dessine-le dans FreeCAD et fais la mise en plan.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>À la main ou en impression 3D ?</strong> Fabrique la poignée en carton plume, puis compare avec la version imprimée : temps, solidité, précision, aspect. C'est l'énoncé de recherche de l'unité : <em>les innovations influencent les méthodes de production</em>.</p>
        <p><strong>Les zones du mBot2</strong> : ouvre la <a href="retro-ingenierie.html">page 3D du robot</a> et repère les trous de fixation et les capteurs à laisser libres.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "suivre les 7 étapes pour ajouter un objet à un objet hôte ;",
    "expliquer l'adaptabilité, le principe de fonction et l'harmonie d'un ajout ;",
    "lire et faire des vues orthogonales cotées ou une perspective cotée ;",
    "transposer la méthode à un instrument pour le mBot2."], "j'observe l'hôte, je dis le besoin, je fixe, je fais fonctionner, j'harmonise, je dessine coté, je teste.")

open(sys.argv[1], "w").write(page(7, "Objet utile à un autre", "Un objet utile <span>à un autre</span>", "environ 1 h 30", contenu, "", STYLE7))
