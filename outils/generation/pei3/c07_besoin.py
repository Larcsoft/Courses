import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan
from commun import STYLE

STYLE5 = STYLE + """
.diag{margin:8px 0;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px}
.diag svg{width:100%;max-width:620px;height:auto;display:block;margin:auto;font-family:inherit}
.phrase{background:#fff;border:2px dashed #25AAE2;border-radius:var(--r);padding:12px 16px;font-size:1.08rem}
.phrase b{color:#204394}
"""

# Diagramme des interacteurs de la lampe de bureau
SVG = """<svg viewBox="0 0 620 380" role="img" aria-label="Diagramme des interacteurs d'une lampe de bureau">
  <defs><style>
    .el{fill:#F4F6FA;stroke:#204394;stroke-width:2}
    .pr{fill:#204394}
    .tx{font-size:15px;fill:#1B2440;text-anchor:middle}
    .tw{font-size:16px;fill:#fff;font-weight:700;text-anchor:middle}
    .fp{stroke:#25AAE2;stroke-width:4;fill:none}
    .fc{stroke:#204394;stroke-width:2.5;fill:none}
    .lb{font-size:14px;font-weight:700;text-anchor:middle}
  </style></defs>
  <path class="fp" d="M135 85 Q310 265 485 85"/>
  <path class="fc" d="M310 190 L110 310"/>
  <path class="fc" d="M310 190 L310 330"/>
  <path class="fc" d="M310 190 L510 310"/>
  <path class="fc" d="M310 190 L560 190"/>
  <ellipse class="pr" cx="310" cy="190" rx="95" ry="38"/>
  <text class="tw" x="310" y="196">Lampe de bureau</text>
  <ellipse class="el" cx="110" cy="60" rx="70" ry="28"/><text class="tx" x="110" y="65">L'élève</text>
  <ellipse class="el" cx="510" cy="60" rx="80" ry="28"/><text class="tx" x="510" y="65">Sa feuille</text>
  <ellipse class="el" cx="110" cy="320" rx="80" ry="28"/><text class="tx" x="110" y="325">La prise</text>
  <ellipse class="el" cx="310" cy="345" rx="70" ry="26"/><text class="tx" x="310" y="350">Le bureau</text>
  <ellipse class="el" cx="510" cy="320" rx="80" ry="28"/><text class="tx" x="510" y="325">La chambre</text>
  <ellipse class="el" cx="560" cy="190" rx="55" ry="26"/><text class="tx" x="560" y="195">La main</text>
  <rect x="168" y="118" width="44" height="24" rx="12" fill="#25AAE2"/><text class="lb" x="190" y="135" fill="#fff">FP</text>
  <text class="lb" x="190" y="255" fill="#204394">FC1</text>
  <text class="lb" x="335" y="275" fill="#204394">FC2</text>
  <text class="lb" x="430" y="255" fill="#204394">FC3</text>
  <text class="lb" x="455" y="180" fill="#204394">FC4</text>
</svg>"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Avant de fabriquer, à quoi ça sert ?</h2>
    <p class="question" style="margin:0">Pour l'épreuve de l'échantillon, ton équipe veut fixer « un truc » à l'avant du rover. Un camarade dessine déjà une pelle géante. Mais à qui sert-elle ? Sur quoi agit-elle ? Et qu'est-ce qu'elle ne doit surtout pas gêner ?</p>
    <p>Un designer ne commence pas par dessiner. Il commence par <strong>dire le besoin</strong> en une phrase, puis par <strong>repérer tout ce qui entoure</strong> l'objet. Deux outils simples suffisent : l'<strong>expression du besoin</strong> et le <strong>diagramme des interacteurs</strong>. On les apprend sur une lampe de bureau, puis on les applique ensemble au rover. Dans le projet, tu les referas seul pour ton robot.</p>
    <p class="fil-rouge">Qui fait quoi, avec quoi ? L'expression du besoin dit à quoi sert l'objet. Sur quoi dois-je faire attention ? Le diagramme des interacteurs le montre.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Deux outils pour comprendre un besoin</h2>

    <h3>1 · L'expression du besoin : trois questions, une phrase</h3>
    <div class="questions3">
      <div><b>À qui rend-il service ?</b>L'utilisateur : celui qui profite de l'objet.<br><em>L'élève.</em></div>
      <div><b>Sur quoi agit-il ?</b>La chose que l'objet modifie ou sur laquelle il travaille.<br><em>Sa feuille.</em></div>
      <div><b>Dans quel but ?</b>Ce que l'objet permet de faire, avec un verbe.<br><em>Lire et écrire sans se fatiguer les yeux.</em></div>
    </div>
    <p class="phrase" style="margin-top:12px">La lampe de bureau <b>rend service à</b> l'élève <b>en agissant sur</b> sa feuille <b>pour</b> qu'il lise et écrive sans se fatiguer les yeux.</p>
    <p class="piege"><strong>Piège :</strong> « La lampe sert à faire de la lumière » décrit <em>comment</em> elle marche, pas <em>pourquoi</em> on en a besoin. Le but parle toujours de l'utilisateur.</p>

    <h3>2 · Le diagramme des interacteurs : tout ce qui entoure l'objet</h3>
    <p>Au centre, l'objet. Autour, tous les <strong>éléments</strong> avec lesquels il est en relation pendant son utilisation : des personnes, des objets, l'environnement, des règles.</p>
    <div class="diag">""" + SVG + """</div>
    <div class="trois">
      <div><b>Fonction principale (FP)</b>Un trait qui <strong>relie deux éléments en passant par l'objet</strong>. C'est la raison d'être de l'objet.<br><em>FP : permettre à l'élève d'éclairer sa feuille.</em></div>
      <div><b>Fonctions contraintes (FC)</b>Un trait entre l'objet et <strong>un seul élément</strong>. L'objet doit s'adapter à cet élément.<br><em>FC1 : se brancher sur la prise. FC2 : tenir stable sur le bureau. FC3 : s'accorder avec la décoration de la chambre. FC4 : ne pas brûler la main.</em></div>
    </div>
    <p>Chaque fonction se rédige avec un <strong>verbe à l'infinitif</strong>. Les contraintes que l'on oublie ici, on les découvre trop tard, pendant les essais.</p>

    <h3>3 · Et pour le rover ?</h3>
    <p>Pour l'épreuve de l'échantillon, l'objet au centre est <strong>le rover équipé de sa pelle</strong>. <span class="phrase" style="display:block;margin:8px 0">Le rover équipé <b>rend service au</b> pilote <b>en agissant sur</b> l'échantillon <b>pour</b> le rapporter à la base.</span>Les éléments autour peuvent être : le pilote, l'échantillon, les roches, le règlement, les capteurs à ne pas cacher, la batterie… Dans le projet, ce sera ton robot équipé pour une épreuve. Le minimum demandé : <strong>une phrase de besoin</strong> et <strong>un diagramme avec au plus 4 éléments</strong>.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Cours 7 · Expression du besoin et diagramme des interacteurs</h3>
      <p>L'<strong>expression du besoin</strong> répond à trois questions : <strong>à qui</strong> l'objet rend-il service ? <strong>sur quoi</strong> agit-il ? <strong>dans quel but</strong> ? On l'écrit en une phrase : « L'objet rend service à… en agissant sur… pour… ».</p>
      <p>Le <strong>diagramme des interacteurs</strong> place l'objet au centre et les éléments qui l'entourent autour.</p>
      <p>Une <strong>fonction principale (FP)</strong> relie deux éléments en passant par l'objet. Une <strong>fonction contrainte (FC)</strong> relie l'objet à un seul élément. Chaque fonction commence par un verbe à l'infinitif.</p>
      <p>Je recopie le diagramme de la lampe de bureau.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="À qui ?|Sur quoi ?|Dans quel but ?" data-explication="Le but parle toujours de ce que l'utilisateur peut faire grâce à l'objet.">
      <p class="q">1. Une trousse : à quelle question répond chaque morceau ?</p>
      <ol>
        <li data-reponse="À qui ?">L'élève</li>
        <li data-reponse="Sur quoi ?">Ses stylos et sa gomme</li>
        <li data-reponse="Dans quel but ?">Les transporter et les retrouver vite</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Le but décrit le service rendu à l'utilisateur, pas le fonctionnement de l'objet.">
      <p class="q">2. Quelle est la bonne expression du besoin d'un parapluie ?</p>
      <div class="choix"><button>Le parapluie sert à s'ouvrir quand il pleut.</button><button data-ok>Le parapluie rend service au passant en agissant sur la pluie pour qu'il reste au sec.</button><button>Le parapluie rend service à la pluie en agissant sur le passant.</button></div>
    </div>

    <div class="exo" data-type="associer" data-options="Fonction principale|Fonction contrainte" data-explication="La FP relie deux éléments en passant par l'objet ; une FC relie l'objet à un seul élément.">
      <p class="q">3. Rover équipé d'une pelle : FP ou FC ?</p>
      <ol>
        <li data-reponse="Fonction principale">Permettre au pilote de rapporter l'échantillon à la base</li>
        <li data-reponse="Fonction contrainte">Ne pas cacher le capteur à ultrasons</li>
        <li data-reponse="Fonction contrainte">Respecter les dimensions du règlement</li>
        <li data-reponse="Fonction contrainte">Ne pas trop décharger la batterie</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="faux" data-explication="On commence par le besoin : dessiner trop tôt fait oublier des contraintes.">Un designer commence par dessiner l'objet, puis il cherche à quoi il sert.</li>
        <li data-reponse="vrai" data-explication="Une FC relie l'objet à un seul élément de son environnement.">« Tenir stable sur le bureau » est une fonction contrainte de la lampe.</li>
        <li data-reponse="vrai" data-explication="Une fonction se rédige avec un verbe : éclairer, résister, respecter…">Chaque fonction commence par un verbe à l'infinitif.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Le besoin d'un objet de mon sac</h2>
    <div class="consigne">
      <ol>
        <li>Choisis un objet de ta trousse ou de ton sac (gourde, règle, calculatrice…).</li>
        <li>Écris son expression du besoin en une phrase : « … rend service à … en agissant sur … pour … ».</li>
        <li>Dessine son diagramme des interacteurs avec <strong>au plus 4 éléments</strong>.</li>
        <li>Écris la FP et deux FC, chacune avec un verbe à l'infinitif.</li>
      </ol>
      <p><strong>Défi :</strong> échange ton cahier avec ton voisin. Trouve-t-il un élément que tu as oublié ?</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Le besoin peut-il disparaître ?</strong> Un designer se demande aussi ce qui pourrait rendre l'objet inutile. Si les salles de classe sont très bien éclairées, la lampe de bureau sert-elle encore ?</p>
        <p><strong>Plusieurs fonctions principales</strong> : un objet peut en avoir plusieurs. Une lampe avec un port USB permet aussi de recharger le téléphone de l'élève.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "exprimer le besoin d'un objet en une phrase (à qui, sur quoi, dans quel but) ;",
    "placer les éléments qui entourent un objet dans un diagramme des interacteurs ;",
    "distinguer une fonction principale et une fonction contrainte ;",
    "rédiger une fonction avec un verbe à l'infinitif."], "avant de dessiner, je dis à quoi sert l'objet et je repère tout ce qui l'entoure.")

open(sys.argv[1], "w").write(page(7, "Besoin et interacteurs", "Le besoin et <span>les interacteurs</span>", "environ 30 min", contenu, "", STYLE5))
