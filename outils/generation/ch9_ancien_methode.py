import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.gen{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:16px;display:grid;gap:14px}
.gen .choix-gen{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.gen label.champ{display:grid;gap:4px;font-weight:600}
.gen select{font:inherit;padding:.45rem .6rem;border-radius:8px;border:1.5px solid #C9CFDB;background:#fff}
.gen .resultat{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:0 var(--r) var(--r) 0;padding:12px 16px;font-weight:700;font-size:1.1rem;line-height:1.4}
.gen .plan{margin:0;padding-left:1.2rem;display:grid;gap:4px}
.cdc{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px}
.cdc h3{margin:0 0 6px}
.cdc ul{margin:0;padding-left:1.2rem;display:grid;gap:4px}
.maquette{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px;max-width:520px;margin:0 auto}
.maquette svg{width:100%;height:auto;display:block}
.etapes-meth{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:0;padding:0;list-style:none;counter-reset:m}
.etapes-meth li{counter-increment:m;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px 12px 54px;position:relative;border-top:5px solid var(--accent)}
.etapes-meth li:nth-child(3n+2){border-top-color:#0E87B5}.etapes-meth li:nth-child(3n){border-top-color:#25AAE2}
.etapes-meth li::before{content:counter(m);position:absolute;left:12px;top:12px;width:30px;height:30px;border-radius:50%;background:#204394;color:#fff;display:grid;place-items:center;font-weight:700}
.etapes-meth strong{display:block}
.liste-ctrl{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px;display:grid;gap:8px}
.liste-ctrl label{display:flex;gap:8px;align-items:flex-start}
.liste-ctrl .bilan-ctrl{font-weight:700}
"""

maquette = """<svg viewBox="0 0 520 330" role="img" aria-label="Maquette annotée d'une infographie : un cadre au crayon avec des zones numérotées et des notes sur les couleurs, les polices et le public">
  <rect width="520" height="330" rx="8" fill="#FBFAF6"/>
  <rect x="20" y="20" width="200" height="290" rx="4" fill="#fff" stroke="#1B1F2E" stroke-width="2"/>
  <g font-family="Roboto,sans-serif" font-weight="700" fill="#1B1F2E" font-size="12" text-anchor="middle">
    <rect x="32" y="32" width="176" height="34" fill="#DCE3F3" stroke="#1B1F2E"/><text x="120" y="54">TITRE</text>
    <rect x="32" y="78" width="176" height="70" fill="#CFEBF5" stroke="#1B1F2E"/><text x="120" y="118">CHIFFRE CLÉ</text>
    <rect x="32" y="160" width="52" height="52" fill="#E3F4FC" stroke="#1B1F2E"/><text x="58" y="190">icône</text>
    <rect x="94" y="160" width="114" height="52" fill="#fff" stroke="#1B1F2E" stroke-dasharray="3 3"/><text x="151" y="190">texte</text>
    <rect x="32" y="222" width="52" height="52" fill="#E3F4FC" stroke="#1B1F2E"/><text x="58" y="252">icône</text>
    <rect x="94" y="222" width="114" height="52" fill="#fff" stroke="#1B1F2E" stroke-dasharray="3 3"/><text x="151" y="252">texte</text>
    <rect x="32" y="284" width="176" height="16" fill="#fff" stroke="#1B1F2E" stroke-dasharray="3 3"/><text x="120" y="297" font-size="10">source</text>
  </g>
  <g font-family="Roboto,sans-serif" font-size="13" fill="#1B1F2E">
    <g stroke="#25AAE2" stroke-width="2" fill="none"><path d="M222 49 H262"/><path d="M222 113 H262"/><path d="M222 186 H262"/><path d="M222 292 H262"/></g>
    <circle cx="272" cy="49" r="10" fill="#25AAE2"/><circle cx="272" cy="113" r="10" fill="#25AAE2"/><circle cx="272" cy="186" r="10" fill="#25AAE2"/><circle cx="272" cy="292" r="10" fill="#25AAE2"/>
    <g fill="#fff" font-weight="700" text-anchor="middle"><text x="272" y="54">1</text><text x="272" y="118">2</text><text x="272" y="191">3</text><text x="272" y="297">4</text></g>
    <text x="292" y="45" font-weight="700">1 · Titre</text><text x="292" y="62">police ronde, bleu foncé, grande taille</text>
    <text x="292" y="109" font-weight="700">2 · Donnée clé</text><text x="292" y="126">très gros, orange, en haut à gauche</text>
    <text x="292" y="182" font-weight="700">3 · Trois gestes</text><text x="292" y="199">même icône bleue, alignés à gauche</text>
    <text x="292" y="288" font-weight="700">4 · Source</text><text x="292" y="305">petit, gris, en bas</text>
  </g>
</svg>"""

def case(t): return f'<label><input type="checkbox"> <span>{t}</span></label>'

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Comment ne pas rester devant une page blanche ?</h2>
    <p class="question" style="margin:0">Tu as appris les éléments du design, la typographie, la couleur, la composition, les images, les outils et ce qu'est une infographie. Maintenant, on va fabriquer la tienne. Mais pas n'importe comment : les designers <strong>ne commencent jamais par l'ordinateur</strong>. Ils commencent par réfléchir, chercher, puis dessiner à la main.</p>
    <p>Ce chapitre te donne <strong>la méthode</strong>, étape par étape, de la question de départ à la <strong>maquette</strong>. C'est elle que tu suivras pendant tout ton projet.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">La méthode en 5 étapes</h2>
    <ol class="etapes-meth">
      <li><strong>Public et message</strong>À qui parles-tu ? Quelle <em>une seule</em> idée veux-tu qu'il retienne ?</li>
      <li><strong>Plan de recherche</strong>Trois questions, deux sources fiables, et tu notes où tu as trouvé chaque information.</li>
      <li><strong>Analyse d'un exemple</strong>Tu observes une infographie existante avec la grille du chapitre 8.</li>
      <li><strong>Cahier des charges</strong>La liste de ce que ton infographie doit respecter (format, couleurs, polices, contenu).</li>
      <li><strong>Croquis et maquette</strong>Plusieurs idées à la main, un choix justifié, puis une maquette annotée.</li>
    </ol>

    <h3>Étape 1 · Ma question de recherche</h3>
    <p>Choisis un défi, un public et une émotion : le générateur te propose une question de départ, et un plan de recherche prêt à compléter.</p>
    <div class="gen" id="gen">
      <div class="choix-gen">
        <label class="champ">Mon défi mondial
          <select id="g-defi">
            <option>l'eau</option><option>les déchets plastiques</option><option>le gaspillage alimentaire</option>
            <option>la biodiversité</option><option>l'énergie</option><option>le harcèlement</option>
          </select></label>
        <label class="champ">Mon public
          <select id="g-public">
            <option value="les enfants de 8 ans">enfants de 8 ans</option><option value="les élèves de mon collège">élèves du collège</option>
            <option value="les familles">les familles</option><option value="tous les âges">tous les âges</option>
          </select></label>
        <label class="champ">L'émotion visée
          <select id="g-emo">
            <option value="inquiet">l'inquiétude</option><option value="espoir">l'espoir</option><option value="agir">l'envie d'agir</option>
          </select></label>
      </div>
      <p class="resultat" id="g-question" aria-live="polite"></p>
      <div>
        <strong>Mon plan de recherche (à copier dans le cahier) :</strong>
        <ol class="plan" id="g-plan"></ol>
      </div>
    </div>

    <h3>Étape 4 · Un cahier des charges</h3>
    <p>Le <strong>cahier des charges</strong> est la liste de tes règles. Tu t'y reporteras à chaque étape, et à la fin pour vérifier ton travail. Voici un exemple :</p>
    <div class="cdc">
      <h3>Exemple : infographie « Économise l'eau »</h3>
      <ul>
        <li><strong>Public :</strong> élèves du collège</li>
        <li><strong>Message :</strong> trois gestes simples pour économiser l'eau</li>
        <li><strong>Format :</strong> infographie verticale, exportée en PDF</li>
        <li><strong>Couleurs :</strong> 3 maximum (bleu foncé, bleu clair, orange)</li>
        <li><strong>Polices :</strong> 2 maximum (une pour le titre, une pour le texte)</li>
        <li><strong>Contenu obligatoire :</strong> titre, un chiffre clé, trois pictogrammes de même style, une source</li>
        <li><strong>Émotion :</strong> l'envie d'agir</li>
      </ul>
    </div>

    <h3>Étape 5 · Une maquette annotée</h3>
    <p>La <strong>maquette</strong> est un plan de ton infographie, dessiné à la main, avec des notes : où va chaque bloc, quelles couleurs, quelles polices. Elle te fait gagner beaucoup de temps devant l'ordinateur.</p>
    <div class="maquette">""" + maquette + """</div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 9 · De la problématique à la maquette</h3>
      <p>La méthode : <strong>1.</strong> public et message ; <strong>2.</strong> plan de recherche ; <strong>3.</strong> analyse d'un exemple ; <strong>4.</strong> cahier des charges ; <strong>5.</strong> croquis et maquette annotée.</p>
      <p>Une bonne question de recherche commence par <strong>« Comment… »</strong> ou <strong>« Pourquoi… »</strong>, pas par un mot qui appelle seulement « oui » ou « non ». Le <strong>cahier des charges</strong> liste mes règles ; la <strong>maquette</strong> montre où va chaque bloc.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="qcm" data-explication="Une bonne question de recherche est ouverte : elle commence par « Comment » ou « Pourquoi » et demande de chercher.">
      <p class="q">1. Quelle est la meilleure question de recherche pour une infographie sur le plastique ?</p>
      <div class="choix">
        <button data-indice="On peut y répondre par oui ou non : cela ne donne pas matière à chercher.">« Le plastique est-il polluant ? »</button>
        <button data-ok>« Comment les élèves de mon collège peuvent-ils réduire leurs déchets plastiques ? »</button>
        <button data-indice="C'est un sujet, pas une question : il manque un public et un but.">« Le plastique »</button>
      </div>
    </div>

    <div class="exo" data-type="ordre" data-explication="On réfléchit et on cherche avant de dessiner, et on dessine à la main avant de passer à l'ordinateur.">
      <p class="q">2. Remets dans l'ordre les étapes de la méthode.</p>
      <ol>
        <li>Choisir le public et le message</li>
        <li>Faire un plan de recherche</li>
        <li>Analyser une infographie existante</li>
        <li>Écrire le cahier des charges</li>
        <li>Dessiner des croquis puis une maquette</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Rechercher (critère A)|Concevoir (critère B)" data-explication="Rechercher, c'est comprendre le besoin et le public ; concevoir, c'est imaginer et choisir des solutions.">
      <p class="q">3. Chaque action appartient à une phase. Laquelle ?</p>
      <ol>
        <li data-reponse="Rechercher (critère A)">trouver deux sources fiables sur le défi choisi</li>
        <li data-reponse="Concevoir (critère B)">dessiner trois croquis différents</li>
        <li data-reponse="Rechercher (critère A)">analyser une infographie existante</li>
        <li data-reponse="Concevoir (critère B)">écrire le cahier des charges</li>
        <li data-reponse="Concevoir (critère B)">expliquer pourquoi je choisis le croquis n° 2</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="faux" data-explication="On dessine d'abord à la main : c'est plus rapide pour essayer plusieurs idées.">Il vaut mieux commencer directement sur l'ordinateur.</li>
        <li data-reponse="vrai" data-explication="Noter ses sources permet de vérifier l'information et de la citer sur l'infographie.">Je dois noter où j'ai trouvé chaque information.</li>
        <li data-reponse="faux" data-explication="Une infographie claire défend une seule idée principale.">Mon infographie doit contenir autant d'idées que possible.</li>
        <li data-reponse="vrai" data-explication="Le cahier des charges sert de liste de vérification à la fin.">Le cahier des charges me sert à vérifier mon travail à la fin.</li>
      </ol>
    </div>

    <h3>Checklist de la maquette</h3>
    <p>Avant de passer à l'ordinateur, vérifie ta maquette. <span id="ctrl-bilan" class="bilan-ctrl"></span></p>
    <div class="liste-ctrl" id="ctrl">
      """ + case("Mon <strong>public</strong> est écrit en haut de la page.") + case("Je peux dire mon <strong>message</strong> en une phrase.") + case("Mes blocs sont <strong>alignés</strong> sur des colonnes.") + case("Le <strong>titre</strong> est le plus visible.") + case("J'ai prévu un <strong>chiffre clé</strong>.") + case("Mes <strong>pictogrammes</strong> sont du même style.") + case("J'ai noté mes <strong>3 couleurs</strong> et mes <strong>2 polices</strong>.") + case("Il y a une <strong>source</strong> en bas.") + case("L'<strong>émotion</strong> choisie est écrite à côté de la maquette.") + """
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Ma maquette d'entraînement</h2>
    <div class="consigne">
      <ol>
        <li>Choisis le défi « <strong>économiser l'énergie à la maison</strong> » (c'est un entraînement : ton vrai défi viendra dans le projet).</li>
        <li>Avec le générateur, écris ta question de recherche, ton public et ton émotion.</li>
        <li>Dessine une page de <strong>10 cm × 14 cm</strong> avec la <strong>maquette</strong> : titre, chiffre clé, trois gestes avec pictogrammes, source.</li>
        <li><strong>Annote</strong> : écris à côté de chaque bloc la couleur, la police et la taille prévues.</li>
        <li>Fais vérifier ta maquette par un camarade avec la checklist ci-dessus.</li>
      </ol>
      <p><strong>Défi :</strong> dessine une deuxième maquette <em>très différente</em> (autre mise en page, autre type d'infographie) et explique laquelle tu choisis, et pourquoi.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Des sources fiables</strong> : préfère les sites d'organisations reconnues (ONU, UNICEF, OMS, ministères, musées) aux blogs ou aux réseaux sociaux. Compare toujours <strong>deux sources</strong> avant de croire un chiffre.</p>
        <p><strong>Citer ses sources</strong> : écris le nom de l'organisation, le titre du document et l'année. Sur l'infographie, une ligne suffit : « Source : OMS, 2023 ».</p>
        <p><strong>Tester avec de vrais lecteurs</strong> : montre ta maquette à deux personnes de ton public pendant cinq secondes. Demande-leur ce qu'ils ont retenu. Si ce n'est pas ton message, change la maquette avant de passer à l'ordinateur.</p>
        <p><strong>Les contraintes aident</strong> : « 3 couleurs, 2 polices » semble limitant, mais c'est ce qui rend une infographie claire et reconnaissable.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "écrire une bonne question de recherche ;",
    "faire un plan de recherche avec des sources fiables ;",
    "écrire un cahier des charges ;",
    "dessiner une maquette annotée."], "on réfléchit, on cherche, puis on dessine à la main, et seulement après on passe à l'ordinateur.") + """
<script>
/* Générateur de question de recherche */
(function(){
  var d = document.getElementById("g-defi"), p = document.getElementById("g-public"), e = document.getElementById("g-emo");
  var q = document.getElementById("g-question"), plan = document.getElementById("g-plan");
  var verbes = { inquiet: "prendre conscience de l'urgence", espoir: "croire qu'on peut agir", agir: "passer à l'action" };
  function maj(){
    var defi = d.value, pub = p.value, emo = e.value;
    q.textContent = "Comment une infographie sur « " + defi + " » peut-elle amener " + pub + " à " + verbes[emo] + " ?";
    plan.innerHTML = [
      "Qu'est-ce que le problème de <strong>" + defi + "</strong> ? (2 faits, 1 chiffre, avec la source)",
      "Pourquoi " + pub + " est-il concerné ? Que sait-il déjà ?",
      "Quels <strong>gestes simples</strong> peut-il faire ? (3 idées)",
      "Où chercher ? (2 sources fiables : nom, titre, année)"
    ].map(function(x){ return "<li>" + x + "</li>"; }).join("");
  }
  [d,p,e].forEach(function(x){ x.addEventListener("change", maj); }); maj();
})();
/* Checklist de la maquette */
(function(){
  var cases = document.querySelectorAll("#ctrl input"), b = document.getElementById("ctrl-bilan");
  function maj(){ var n = [].filter.call(cases, function(c){ return c.checked; }).length;
    b.textContent = n === cases.length ? "🎉 Ta maquette est prête !" : n + " sur " + cases.length + " vérifiés"; }
  cases.forEach(function(c){ c.addEventListener("change", maj); }); maj();
})();
</script>"""

open(sys.argv[1], "w").write(page(9, "De la problématique à la maquette", "De la problématique <span>à la maquette</span>", "environ 1 h", contenu, "", style))
