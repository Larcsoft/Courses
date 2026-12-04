import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.demarche{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:0;padding:0;list-style:none;counter-reset:d}
.demarche li{counter-increment:d;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px 12px 54px;position:relative;border-top:5px solid var(--accent)}
.demarche li:nth-child(2){border-top-color:#0E87B5}.demarche li:nth-child(3){border-top-color:#25AAE2}.demarche li:nth-child(4){border-top-color:#2E8B57}
.demarche li::before{content:counter(d);position:absolute;left:12px;top:12px;width:30px;height:30px;border-radius:50%;background:#204394;color:#fff;display:grid;place-items:center;font-weight:700}
.demarche strong{display:block}
.definition{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.definition div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 16px;border-left:5px solid #204394}
.definition div+div{border-left-color:#25AAE2}
.definition b{display:block;font-size:1.05rem;color:#204394}
.definition div+div b{color:#B35F00}
.formule{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:0 var(--r) var(--r) 0;padding:12px 16px;font-weight:700;line-height:1.5}
.formule em{font-style:normal;background:#fff;border-radius:6px;padding:0 6px;color:#204394}
.tableau-wrap{overflow-x:auto}
table.contraintes{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
table.contraintes th,table.contraintes td{padding:10px 12px;text-align:left;border-bottom:1px solid #E6E9F0;vertical-align:top}
table.contraintes thead th{background:#204394;color:#fff;font-weight:600}
table.contraintes thead th:nth-child(2){background:#0E87B5}
table.contraintes thead th:nth-child(3){background:#1479AD}
table.contraintes td:first-child{font-weight:700;white-space:nowrap}
.verif{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.verif div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.verif .oui{border-top:5px solid #2E8B57}.verif .non{border-top:5px solid #B3261E}
.verif b{display:block}
.gen{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:16px;display:grid;gap:14px}
.gen .choix-gen{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.gen label.champ{display:grid;gap:4px;font-weight:600;min-width:0}
.gen select{width:100%;max-width:100%;min-width:0;font:inherit;padding:.45rem .6rem;border-radius:8px;border:1.5px solid #C9CFDB;background:#fff}
.gen .resultat{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:0 var(--r) var(--r) 0;padding:12px 16px;font-weight:700;font-size:1.1rem;line-height:1.4;margin:0}
table.cdc{width:100%;border-collapse:collapse}
table.cdc th,table.cdc td{padding:8px 10px;border:1px solid #D7DCE6;text-align:left;vertical-align:top;font-size:.95rem}
table.cdc th{background:#F4F6FA}
table.cdc td.vide{color:#8A90A6;text-align:center}
.croquis{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:0;padding:0;list-style:none}
.croquis li{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.croquis li>strong:first-child{display:block;color:#204394}
.maquette{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px;max-width:520px;margin:0 auto}
.maquette svg{width:100%;height:auto;display:block}
.liste-ctrl{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px;display:grid;gap:8px}
.liste-ctrl label{display:flex;gap:8px;align-items:flex-start}
.bilan-ctrl{font-weight:700}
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
    <h2 id="t-accroche">Comment savoir si mon infographie est réussie ?</h2>
    <p class="question" style="margin:0">Tu as fait ta recherche (chapitre 9). Tu pourrais ouvrir Canva tout de suite… mais comment sauras-tu, à la fin, si ton infographie est <strong>réussie</strong> ? « Elle est jolie » ne suffit pas : ce n'est pas une preuve.</p>
    <p>Les designers écrivent d'abord un <strong>cahier des charges</strong> : la liste de ce que le produit doit faire et doit respecter. Ensuite seulement, ils dessinent des <strong>croquis</strong> et une <strong>maquette</strong>. À la fin, ils reprennent le cahier des charges pour vérifier leur travail, ligne par ligne.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Du cahier des charges à la maquette</h2>
    <ol class="demarche">
      <li><strong>J'écris la fonction principale</strong>Ce que mon infographie doit faire, en une phrase.</li>
      <li><strong>Je liste les contraintes</strong>Ce qu'elle doit respecter, et que je pourrai vérifier.</li>
      <li><strong>Je dessine 3 croquis</strong>Trois idées vraiment différentes, à la main.</li>
      <li><strong>Je choisis et je fais la maquette</strong>Je justifie mon choix, puis j'annote ma maquette.</li>
    </ol>

    <h3>Qu'est-ce qu'un cahier des charges ?</h3>
    <p>Un <strong>cahier des charges</strong> liste deux choses :</p>
    <div class="definition">
      <div><b>Ce que le produit doit faire</b>C'est sa <strong>fonction principale</strong>, son travail. Pour une infographie : faire comprendre un message à un public.</div>
      <div><b>Ce qu'il doit respecter</b>Ce sont ses <strong>contraintes</strong> : les règles à suivre (contenu, couleurs, format, temps…).</div>
    </div>

    <h3>1 · La fonction principale, en une phrase</h3>
    <p>Tu la <strong>déduis</strong> de ce qu'est une infographie de sensibilisation (chapitre 8) et de ta recherche (chapitre 9). Elle suit toujours le même modèle :</p>
    <p class="formule">Mon infographie doit faire comprendre <em>[mon message]</em> à <em>[mon public]</em> pour <em>[l'émotion ou l'action voulue]</em>.</p>

    <h3>2 · Les contraintes, déduites de ce que tu sais</h3>
    <p>Chaque contrainte vient de quelque part : de ton public, de ce qu'est une infographie, ou des règles apprises aux chapitres 2 à 7.</p>
    <div class="tableau-wrap">
      <table class="contraintes">
        <thead><tr><th>Catégorie</th><th>D'où vient-elle ?</th><th>Exemple de contrainte</th></tr></thead>
        <tbody>
          <tr><td>Public</td><td>Mon public doit pouvoir lire et comprendre</td><td>Mots simples, phrases de 15 mots maximum</td></tr>
          <tr><td>Contenu obligatoire</td><td>Les parties d'une infographie (chapitre 8)</td><td>1 titre, 1 donnée clé, 3 pictogrammes de même style, 1 source</td></tr>
          <tr><td>Forme graphique</td><td>Typographie, couleur, composition (chapitres 2 à 4)</td><td>3 couleurs maximum, 2 polices maximum, texte bien contrasté, blocs alignés sur une grille</td></tr>
          <tr><td>Format et technique</td><td>Images et outils (chapitres 5 à 7)</td><td>Format vertical, réalisé dans Canva (ou Word), exporté en PDF et en PNG, images libres de droits</td></tr>
          <tr><td>Temps</td><td>Le temps du projet</td><td>Réalisée en 4 h sur l'ordinateur</td></tr>
          <tr><td>Émotion</td><td>La mission de l'infographie</td><td>2 lecteurs sur 3 disent ressentir l'émotion choisie</td></tr>
        </tbody>
      </table>
    </div>

    <h3>3 · Une contrainte doit être vérifiable</h3>
    <p>À la fin du projet, tu reprendras chaque contrainte et tu répondras par <strong>oui</strong> ou <strong>non</strong> : « Est-ce que je l'ai respectée ? ». Il faut donc pouvoir la <strong>vérifier</strong> : compter, mesurer, tester.</p>
    <div class="verif">
      <div class="oui"><b>✅ Vérifiable</b>« 3 couleurs maximum » : je compte les couleurs.<br>« Une source en bas » : je regarde si elle y est.</div>
      <div class="non"><b>❌ Pas vérifiable</b>« Elle doit être jolie » : jolie pour qui ?<br>« Des couleurs sympas » : on ne peut pas répondre par oui ou non.</div>
    </div>

    <h3>Mon cahier des charges</h3>
    <p>Choisis ton problème, ton public et ton émotion : l'outil écrit ta fonction principale et prépare le tableau des contraintes. Recopie-le dans ton cahier.</p>
    <div class="gen" id="gen">
      <div class="choix-gen">
        <label class="champ">Mon problème précis
          <select id="c-defi">
            <optgroup label="L'eau">
              <option value="0">on gaspille beaucoup d'eau à la maison</option>
              <option value="1">des enfants n'ont pas d'eau potable</option>
              <option value="2">les rivières sont polluées par les déchets</option>
            </optgroup>
            <optgroup label="Les déchets plastiques">
              <option value="3">on jette des bouteilles en plastique après un seul usage</option>
              <option value="4">les déchets plastiques finissent dans la mer</option>
            </optgroup>
            <optgroup label="Le gaspillage alimentaire">
              <option value="5">on jette beaucoup de nourriture à la cantine</option>
            </optgroup>
            <optgroup label="La biodiversité">
              <option value="6">les abeilles disparaissent</option>
            </optgroup>
            <optgroup label="L'énergie">
              <option value="7">les appareils restent en veille toute la nuit</option>
            </optgroup>
            <optgroup label="Le harcèlement">
              <option value="8">des élèves subissent des moqueries répétées dans la cour</option>
              <option value="9">des messages blessants circulent sur les téléphones</option>
            </optgroup>
          </select></label>
        <label class="champ">Mon public
          <select id="c-public">
            <option value="enfants">enfants de 8 ans</option><option value="college">élèves du collège</option>
            <option value="familles">les familles</option><option value="tous">tous les âges</option>
          </select></label>
        <label class="champ">L'émotion visée
          <select id="c-emo">
            <option value="inquiet">l'inquiétude</option><option value="espoir">l'espoir</option><option value="agir">l'envie d'agir</option>
          </select></label>
      </div>
      <p class="resultat" id="c-fonction" aria-live="polite"></p>
      <div class="tableau-wrap">
        <table class="cdc">
          <thead><tr><th>Catégorie</th><th>Ma contrainte</th><th>Comment je vérifie</th><th>Respectée ?</th></tr></thead>
          <tbody id="c-tableau"></tbody>
        </table>
      </div>
    </div>

    <h3>4 · Trois croquis, un choix, une maquette</h3>
    <ul class="croquis">
      <li><strong>Trois croquis</strong>Dessine à la main <strong>trois idées vraiment différentes</strong> : autre place pour la donnée clé, autre ordre, autre type d'infographie. Pas la même page recopiée !</li>
      <li><strong>Un choix justifié</strong>Garde un croquis et donne <strong>au moins 2 raisons</strong> tirées de ton cahier des charges : « Je choisis le n° 2 parce que… ».</li>
      <li><strong>Une maquette annotée</strong>Redessine le croquis choisi au propre et écris à côté de chaque bloc la <strong>couleur</strong>, la <strong>police</strong> et la <strong>taille</strong> prévues.</li>
    </ul>
    <p>La <strong>maquette</strong> est le plan de ton infographie. Elle te fait gagner beaucoup de temps devant l'ordinateur :</p>
    <div class="maquette">""" + maquette + """</div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 10 · Le cahier des charges et la maquette</h3>
      <p>Un <strong>cahier des charges</strong> liste ce que le produit <strong>doit faire</strong> (sa <strong>fonction principale</strong>) et ce qu'il <strong>doit respecter</strong> (ses <strong>contraintes</strong>).</p>
      <p>Fonction principale : « Mon infographie doit faire comprendre <em>[message]</em> à <em>[public]</em> pour <em>[émotion ou action]</em>. »</p>
      <p>Contraintes : public, contenu obligatoire, forme graphique, format et technique, temps, émotion. Une contrainte doit être <strong>vérifiable</strong> (« 3 couleurs maximum » oui, « jolie » non).</p>
      <p>Ensuite : <strong>3 croquis</strong> différents, un <strong>choix justifié</strong> par le cahier des charges, puis une <strong>maquette annotée</strong>.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="qcm" data-explication="Elle suit le modèle : faire comprendre un message, à un public précis, pour une émotion ou une action.">
      <p class="q">1. Quelle est la meilleure fonction principale ?</p>
      <div class="choix">
        <button data-indice="C'est une contrainte de forme, pas ce que l'infographie doit faire.">« Mon infographie doit avoir 3 couleurs. »</button>
        <button data-indice="Il manque le message et le public : faire comprendre quoi, et à qui ?">« Mon infographie doit être belle et parler de l'eau. »</button>
        <button data-ok>« Mon infographie doit faire comprendre aux élèves du collège que chaque goutte compte, pour leur donner envie d'agir. »</button>
      </div>
    </div>

    <div class="exo" data-type="associer" data-options="Public|Contenu obligatoire|Forme graphique|Format et technique|Temps" data-explication="Ranger ses contraintes par catégorie aide à ne rien oublier.">
      <p class="q">2. À quelle catégorie appartient chaque contrainte ?</p>
      <ol>
        <li data-reponse="Forme graphique">2 polices maximum</li>
        <li data-reponse="Contenu obligatoire">Une source écrite en bas</li>
        <li data-reponse="Format et technique">Exportée en PDF et en PNG</li>
        <li data-reponse="Public">Des phrases de 10 mots maximum pour des enfants de 8 ans</li>
        <li data-reponse="Temps">Terminée en 4 h</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">3. Ces contraintes sont-elles vérifiables ? Réponds « Vrai » si elle est vérifiable.</p>
      <ol>
        <li data-reponse="vrai" data-explication="Il suffit de compter les couleurs.">« 3 couleurs maximum »</li>
        <li data-reponse="faux" data-explication="« Jolie » dépend de chacun : on ne peut pas répondre par oui ou non.">« L'infographie doit être jolie »</li>
        <li data-reponse="vrai" data-explication="On compte les pictogrammes et on regarde s'ils ont le même style.">« 3 pictogrammes du même style »</li>
        <li data-reponse="faux" data-explication="« Assez » ne se mesure pas : on écrit plutôt « titre en 40 points minimum ».">« Un titre assez grand »</li>
        <li data-reponse="vrai" data-explication="On fait le test avec 3 lecteurs et on compte les réponses.">« 2 lecteurs sur 3 disent ressentir l'envie d'agir »</li>
      </ol>
    </div>

    <h3>Checklist de la maquette</h3>
    <p>Avant de passer à l'ordinateur, vérifie ta maquette. <span id="ctrl-bilan" class="bilan-ctrl"></span></p>
    <div class="liste-ctrl" id="ctrl">
      """ + case("Ma <strong>fonction principale</strong> est écrite en haut de la page.") + case("J'ai dessiné <strong>3 croquis</strong> vraiment différents.") + case("J'ai donné <strong>2 raisons</strong> à mon choix, tirées du cahier des charges.") + case("Mes blocs sont <strong>alignés</strong> sur des colonnes.") + case("Le <strong>titre</strong> est le plus visible.") + case("J'ai prévu une <strong>donnée clé</strong>.") + case("Mes <strong>pictogrammes</strong> sont du même style.") + case("J'ai noté mes <strong>3 couleurs</strong> et mes <strong>2 polices</strong>.") + case("Il y a une <strong>source</strong> en bas.") + case("L'<strong>émotion</strong> choisie est écrite à côté de la maquette.") + """
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Mon cahier des charges et ma maquette d'entraînement</h2>
    <div class="consigne">
      <ol>
        <li>Reprends le problème d'entraînement du chapitre 9 : « <strong>les appareils restent en veille toute la nuit à la maison</strong> », pour <strong>les familles</strong>, émotion : <strong>l'envie d'agir</strong>.</li>
        <li>Écris la <strong>fonction principale</strong> avec le modèle : « Mon infographie doit faire comprendre… à… pour… ».</li>
        <li>Recopie le tableau des contraintes (Catégorie · Ma contrainte · Comment je vérifie · Respectée ?) et écris <strong>une contrainte vérifiable</strong> par catégorie.</li>
        <li>Dessine <strong>3 petits croquis</strong> différents, puis entoure celui que tu choisis et écris <strong>2 raisons</strong>.</li>
        <li>Dessine la <strong>maquette annotée</strong> (10 cm × 14 cm) et fais-la vérifier par un camarade avec la checklist.</li>
      </ol>
      <p><strong>Défi :</strong> échange ton cahier des charges avec un camarade. Peut-il vérifier <em>chacune</em> de tes contraintes par oui ou non ? Si non, réécris-la.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Les contraintes aident</strong> : « 3 couleurs, 2 polices » semble limitant, mais c'est ce qui rend une infographie claire et reconnaissable.</p>
        <p><strong>Le cahier des charges sert deux fois</strong> : au début pour choisir ton croquis, à la fin pour <strong>évaluer</strong> ton infographie (étape 4 du projet, critère D).</p>
        <p><strong>Tester avec de vrais lecteurs</strong> : montre ta maquette à deux personnes de ton public pendant cinq secondes. Demande-leur ce qu'elles ont retenu. Si ce n'est pas ton message, change la maquette avant de passer à l'ordinateur.</p>
        <p><strong>Chez les professionnels</strong> : un client donne souvent un cahier des charges au designer. Le designer pose des questions jusqu'à ce que chaque contrainte soit claire et vérifiable.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "dire ce qu'est un cahier des charges : ce que le produit doit faire et ce qu'il doit respecter ;",
    "écrire la fonction principale de mon infographie en une phrase ;",
    "écrire des contraintes vérifiables, rangées par catégorie ;",
    "dessiner 3 croquis, justifier mon choix et annoter ma maquette."], "une bonne contrainte se vérifie par oui ou non ; je choisis mon croquis avec mon cahier des charges.") + """
<script>
/* Outil : fonction principale + tableau des contraintes à recopier */
(function(){
  var d = document.getElementById("c-defi"), p = document.getElementById("c-public"), e = document.getElementById("c-emo");
  var f = document.getElementById("c-fonction"), t = document.getElementById("c-tableau");
  var pbs = ["on gaspille beaucoup d'eau à la maison", "des enfants n'ont pas d'eau potable", "les rivières sont polluées par les déchets",
    "on jette des bouteilles en plastique après un seul usage", "les déchets plastiques finissent dans la mer", "on jette beaucoup de nourriture à la cantine",
    "les abeilles disparaissent", "les appareils restent en veille toute la nuit", "des élèves subissent des moqueries répétées dans la cour",
    "des messages blessants circulent sur les téléphones"];
  function que(x){ return (/^[aeiouéèh]/i.test(x) ? "qu'" : "que ") + x; }
  var publics = {
    enfants: ["aux enfants de 8 ans", "Mots très simples, phrases de 10 mots maximum"],
    college: ["aux élèves du collège", "Mots simples, phrases de 15 mots maximum"],
    familles: ["aux familles", "Mots simples, lisible par un enfant comme par un adulte"],
    tous: ["à des lecteurs de tous les âges", "Mots simples, lisible par un enfant comme par un adulte"]
  };
  var emotions = {
    inquiet: ["pour provoquer une prise de conscience de l'urgence", "l'inquiétude"],
    espoir: ["pour donner de l'espoir", "l'espoir"],
    agir: ["pour donner envie d'agir", "l'envie d'agir"]
  };
  function maj(){
    var pub = publics[p.value], emo = emotions[e.value];
    f.textContent = "Mon infographie doit faire comprendre " + pub[0] + " " + que(pbs[+d.value]) + ", " + emo[0] + ".";
    var lignes = [
      ["Public", pub[1], "je compte les mots des phrases"],
      ["Contenu obligatoire", "1 titre, 1 donnée clé, 3 pictogrammes de même style, 1 source", "je coche chaque élément"],
      ["Forme graphique", "3 couleurs maximum, 2 polices maximum, texte contrasté, blocs alignés", "je compte, je regarde la grille"],
      ["Format et technique", "Format vertical, Canva (ou Word), export PDF et PNG, images libres de droits", "j'ouvre les fichiers exportés"],
      ["Temps", "Réalisée en 4 h sur l'ordinateur", "je note mes heures de travail"],
      ["Émotion", "2 lecteurs sur 3 disent ressentir " + emo[1], "je teste avec 3 lecteurs"]
    ];
    t.innerHTML = lignes.map(function(l){ return "<tr><th>" + l[0] + "</th><td>" + l[1] + "</td><td>" + l[2] + "</td><td class=\\"vide\\">oui / non</td></tr>"; }).join("");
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

open(sys.argv[1], "w").write(page(10, "Le cahier des charges et la maquette", "Le cahier des charges <span>et la maquette</span>", "environ 45 min", contenu, "", style))
