import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE6 = STYLE + """
.niveaux{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}
.niveaux div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 12px;border-top:5px solid #204394}
.niveaux b{display:block;color:#204394}
.chemin{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;counter-reset:c}
.chemin div{background:#204394;color:#fff;border-radius:var(--r);padding:10px 12px;font-weight:600}
.chemin div small{display:block;font-weight:400;opacity:.9}
"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">« Ma lampe éclaire bien. » Bien comment ?</h2>
    <p class="question" style="margin:0">Deux élèves testent la même lampe. L'un dit : « elle éclaire bien ». L'autre : « elle n'éclaire pas assez ». Qui a raison ?</p>
    <p>Personne ne peut trancher, car rien n'a été <strong>mesuré</strong>. Un designer transforme chaque fonction en quelque chose que l'on peut <strong>vérifier</strong> : un <strong>critère</strong> et un <strong>niveau</strong>. C'est le <strong>tableau des contraintes et critères</strong>, la dernière pièce du cahier des charges.</p>
    <p class="fil-rouge">Sur quoi puis-je agir ? Sur ce que j'ai écrit dans mon tableau. Comment saurai-je si j'ai réussi ? En vérifiant chaque niveau.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Des fonctions qu'on peut vérifier</h2>

    <h3>1 · Révision : du besoin au tableau</h3>
    <div class="chemin">
      <div>1. Expression du besoin<small>À qui ? Sur quoi ? Dans quel but ? En une phrase.</small></div>
      <div>2. Diagramme des interacteurs<small>L'objet au centre, les éléments autour, la FP et les FC.</small></div>
      <div>3. Tableau des contraintes<small>Chaque fonction reçoit un critère et un niveau.</small></div>
    </div>
    <p>Les trois outils forment le <strong>cahier des charges</strong>. Le tableau reprend <strong>les fonctions du diagramme</strong>, ni plus ni moins.</p>

    <h3>2 · Les trois mots du tableau</h3>
    <div class="trois">
      <div><b>Fonction</b>Ce que l'objet doit faire, avec un verbe (vient du diagramme).<br><em>Ne pas brûler la main.</em></div>
      <div><b>Critère</b>Ce que l'on regarde ou mesure pour savoir si la fonction est remplie.<br><em>La température de l'abat-jour.</em></div>
      <div><b>Niveau</b>La valeur à atteindre, avec une unité, ou un oui/non.<br><em>Moins de 40 °C après 1 h.</em></div>
    </div>

    <h3>3 · L'exemple de la lampe de bureau</h3>
    <div class="tableau-wrap">
      <table class="t">
        <thead><tr><th>Fonction</th><th>Critère</th><th>Niveau</th></tr></thead>
        <tbody>
          <tr><td>FP : permettre à l'élève d'éclairer sa feuille</td><td>Lumière reçue par la feuille</td><td>Toute la feuille A4 est éclairée, à 40 cm sous la lampe</td></tr>
          <tr><td>FC1 : se brancher sur la prise</td><td>Longueur du câble</td><td>Au moins 1,5 m</td></tr>
          <tr><td>FC2 : tenir stable sur le bureau</td><td>Basculement quand on pousse la tête</td><td>Ne tombe pas, bras tendu au maximum</td></tr>
          <tr><td>FC4 : ne pas brûler la main</td><td>Température de l'abat-jour</td><td>Moins de 40 °C après 1 h</td></tr>
        </tbody>
      </table>
    </div>
    <p class="piege"><strong>Piège :</strong> « joli », « solide », « rapide » ne sont pas des niveaux. Demande-toi toujours : <em>comment je le vérifierai pendant le test ?</em> Si tu ne sais pas répondre, ton niveau est trop flou.</p>

    <h3>4 · Option : la flexibilité</h3>
    <p>Certains niveaux sont négociables, d'autres non. On peut l'indiquer dans une quatrième colonne.</p>
    <div class="niveaux">
      <div><b>F0</b>Impératif : aucune tolérance (sécurité, règlement).</div>
      <div><b>F1</b>Peu négociable.</div>
      <div><b>F2</b>Négociable.</div>
      <div><b>F3</b>Très négociable : un souhait.</div>
    </div>

    <h3>5 · Et pour le robot ?</h3>
    <p>Dans le projet, ton tableau aura <strong>4 lignes</strong> : la FP et 3 contraintes de ton diagramme. Exemple de ligne : « FC : respecter le temps de l'épreuve · Critère : durée du parcours · Niveau : moins de 2 min ». <strong>C'est ce tableau que tu testeras en D</strong>, pendant le défi intraclasse : écris-le pour pouvoir le vérifier.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 8 · Le tableau des contraintes et critères</h3>
      <p>Le <strong>cahier des charges</strong> rassemble trois outils : l'expression du besoin, le diagramme des interacteurs et le tableau des contraintes et critères.</p>
      <p>Dans le tableau, chaque <strong>fonction</strong> du diagramme reçoit un <strong>critère</strong> (ce que je mesure ou observe) et un <strong>niveau</strong> (la valeur à atteindre, avec une unité).</p>
      <p>Un bon niveau se <strong>vérifie pendant un test</strong>. Option : la <strong>flexibilité</strong>, de F0 (impératif) à F3 (souhait).</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="ordre" data-explication="On part du besoin, on repère l'environnement, puis on rend chaque fonction vérifiable.">
      <p class="q">1. Remets les outils du cahier des charges dans l'ordre.</p>
      <ol>
        <li>Écrire l'expression du besoin</li>
        <li>Dessiner le diagramme des interacteurs</li>
        <li>Nommer la fonction principale et les contraintes</li>
        <li>Donner à chaque fonction un critère et un niveau</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Fonction|Critère|Niveau" data-explication="La fonction dit quoi faire, le critère quoi mesurer, le niveau quelle valeur atteindre.">
      <p class="q">2. Robot du fromage : fonction, critère ou niveau ?</p>
      <ol>
        <li data-reponse="Fonction">Sortir du labyrinthe</li>
        <li data-reponse="Critère">Temps mis pour sortir</li>
        <li data-reponse="Niveau">Moins de 90 secondes</li>
        <li data-reponse="Niveau">Aucun choc contre les murs</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Un niveau doit pouvoir se vérifier pendant le test : une valeur et une unité.">
      <p class="q">3. Quel niveau est vérifiable pour « transporter le colis » ?</p>
      <div class="choix"><button>Le robot transporte bien le colis.</button><button>La pince est solide.</button><button data-ok>Le colis ne tombe pas sur 2 m de trajet, 3 essais sur 3.</button></div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="vrai" data-explication="Le tableau reprend les fonctions du diagramme des interacteurs.">Les fonctions du tableau viennent du diagramme des interacteurs.</li>
        <li data-reponse="faux" data-explication="Une contrainte du règlement ne se négocie pas : F0.">« Respecter les dimensions du règlement » est très négociable (F3).</li>
        <li data-reponse="vrai" data-explication="En D, on reprend chaque ligne et on compare le résultat mesuré au niveau.">C'est ce tableau que l'on teste à la fin du projet.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Le cahier des charges de mon objet</h2>
    <div class="consigne">
      <ol>
        <li>Reprends l'objet de ton sac du cours 7 (phrase de besoin et diagramme). Corrige-les si besoin.</li>
        <li>Recopie le tableau <strong>Fonction · Critère · Niveau</strong> avec 4 lignes : la FP et 3 FC.</li>
        <li>Pour chaque niveau, écris en dessous comment tu le vérifierais (avec quel instrument, combien d'essais).</li>
      </ol>
      <p><strong>Défi :</strong> ajoute la colonne Flexibilité (F0 à F3) et justifie un F0.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Chiffrer avec le simulateur</strong> : lance trois fois ton programme dans le simulateur et note le temps. Tu as une base réaliste pour fixer le niveau « temps du parcours ».</p>
        <p><strong>Une contrainte d'énergie</strong> : un instrument lourd fait travailler les moteurs plus fort. Tu peux fixer un niveau de masse (par exemple moins de 50 g) pour l'instrument imprimé.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "citer les trois outils du cahier des charges ;",
    "donner à une fonction un critère et un niveau vérifiable ;",
    "repérer un niveau trop flou et le corriger ;",
    "expliquer pourquoi ce tableau sert à évaluer le robot en D."], "une fonction, un critère, un niveau : si je ne peux pas le vérifier, je le réécris.")

open(sys.argv[1], "w").write(page(8, "Le tableau des contraintes", "Le tableau <span>des contraintes</span>", "environ 30 min", contenu, "", STYLE6))
