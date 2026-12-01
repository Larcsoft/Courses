import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.demarche{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:0;padding:0;list-style:none;counter-reset:d}
.demarche li{counter-increment:d;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px 12px 54px;position:relative;border-top:5px solid var(--accent)}
.demarche li:nth-child(2){border-top-color:#0E87B5}.demarche li:nth-child(3){border-top-color:#F2B705}.demarche li:nth-child(4){border-top-color:#2E8B57}
.demarche li::before{content:counter(d);position:absolute;left:12px;top:12px;width:30px;height:30px;border-radius:50%;background:#204394;color:#fff;display:grid;place-items:center;font-weight:700}
.demarche strong{display:block}
.mission{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px}
.mission div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.mission b{display:block;color:#204394}
.tableau-wrap{overflow-x:auto}
table.deduire{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
table.deduire th,table.deduire td{padding:10px 12px;text-align:left;border-bottom:1px solid #E6E9F0;vertical-align:top}
table.deduire thead th{color:#fff;font-weight:600}
table.deduire thead th:nth-child(1){background:#204394}
table.deduire thead th:nth-child(2){background:#0E87B5}
table.deduire thead th:nth-child(3){background:#E07B12}
table.deduire td:first-child{font-weight:700;white-space:nowrap}
@media (max-width:600px){table.deduire td:first-child{white-space:normal}}
table.deduire td:last-child{font-style:italic}
.gen{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:16px;display:grid;gap:14px}
.gen .choix-gen{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.gen label.champ{display:grid;gap:4px;font-weight:600;min-width:0}
.gen select{width:100%;max-width:100%;min-width:0;font:inherit;padding:.45rem .6rem;border-radius:8px;border:1.5px solid #C9CFDB;background:#fff}
.gen .resultat{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:0 var(--r) var(--r) 0;padding:12px 16px;font-weight:700;font-size:1.1rem;line-height:1.4}
table.plan{width:100%;border-collapse:collapse}
table.plan th,table.plan td{padding:8px 10px;border:1px solid #D7DCE6;text-align:left;vertical-align:top;font-size:.95rem}
table.plan th{background:#F4F6FA}
table.plan td.vide{color:#8A90A6}
"""

def case(t): return f'<label><input type="checkbox"> <span>{t}</span></label>'

style += """
.theme-pb{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.theme-pb div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;border-top:5px solid #204394}
.theme-pb b{display:block;font-size:1.05rem;color:#204394;margin-bottom:4px}
.theme-pb ul{margin:0;padding-left:1.2rem;display:grid;gap:4px}
.guide{background:#204394;color:#fff;border-radius:var(--r);padding:14px 18px;font-weight:700;font-size:1.1rem;line-height:1.45;margin:0}
.test-pb{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 16px}
.test-pb ul{margin:6px 0 0;padding-left:1.2rem;display:grid;gap:4px}
"""

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Que dois-je chercher ?</h2>
    <p class="question" style="margin:0">Tu as choisi le défi de l'eau. Tu tapes « eau » dans un moteur de recherche… et tu obtiens des millions de pages : l'eau du robinet, les océans, la pluie, la sécheresse, la pollution… Par où commencer ?</p>
    <p>Le souci, c'est que <strong>« l'eau » n'est pas un problème</strong> : c'est un <strong>thème</strong>. Il y a beaucoup de problèmes liés à l'eau. Avant de chercher, il faut donc choisir <strong>un problème précis</strong>, par exemple : <em>« Dans les familles, on gaspille beaucoup d'eau à la maison. »</em></p>
    <p>Ensuite, la question qui guide tout le chapitre est :</p>
    <p class="guide">Que dois-je chercher pour transformer mon problème en une infographie qui convainc et donne envie d'agir ?</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Du problème au plan de recherche</h2>
    <p>La démarche est <strong>logique</strong> : on part du problème et de ce que l'on veut fabriquer, et on en déduit ce qu'il faut savoir.</p>
    <ol class="demarche">
      <li><strong>Je choisis un problème précis</strong>Pas un thème : une situation qui pose un souci, pour des personnes.</li>
      <li><strong>Je rappelle la mission</strong>Faire comprendre ce problème, convaincre, faire ressentir, donner envie d'agir.</li>
      <li><strong>Je déduis mes questions</strong>Du problème (causes, conséquences, chiffres, public, gestes) et des parties de l'infographie.</li>
      <li><strong>Je prévois où chercher</strong>Pour chaque question, une ou deux sources fiables.</li>
    </ol>

    <h3>1 · Du thème au problème précis</h3>
    <p>Un <strong>thème</strong> est un grand sujet. Un <strong>problème</strong> est une situation précise qui pose un souci. Un même thème contient beaucoup de problèmes :</p>
    <div class="theme-pb">
      <div><b>💧 Thème : l'eau</b><ul><li>On gaspille beaucoup d'eau à la maison.</li><li>Des enfants n'ont pas d'eau potable près de chez eux.</li><li>Les rivières sont polluées par les déchets.</li></ul></div>
      <div><b>⚡ Thème : l'énergie</b><ul><li>Les appareils restent en veille toute la nuit.</li><li>On chauffe des pièces vides.</li></ul></div>
      <div><b>🤝 Thème : le harcèlement</b><ul><li>Des élèves subissent des moqueries répétées dans la cour.</li><li>Des messages blessants circulent sur les téléphones.</li></ul></div>
    </div>
    <div class="test-pb">
      <strong>Mon problème est-il assez précis ? Je vérifie qu'il dit :</strong>
      <ul>
        <li><strong>Quoi ?</strong> ce qui ne va pas (on gaspille de l'eau) ;</li>
        <li><strong>Qui ? Où ?</strong> les personnes et le lieu concernés (les familles, à la maison) ;</li>
        <li><strong>Que peut-on faire ?</strong> mon public doit pouvoir <strong>agir</strong> dessus.</li>
      </ul>
    </div>

    <h3>2 · La mission de mon infographie</h3>
    <p>Mon infographie doit transformer ce problème en un message qui touche mon public :</p>
    <div class="mission">
      <div><b>Faire comprendre</b>le problème, vite et clairement</div>
      <div><b>Convaincre</b>avec des faits vrais et des chiffres</div>
      <div><b>Faire ressentir</b>une émotion : inquiétude, espoir ou envie d'agir</div>
      <div><b>Donner envie d'agir</b>en proposant des gestes possibles</div>
      <div><b>Parler à un public</b>précis, avec ses mots et ce qu'il connaît</div>
    </div>

    <h3>3 · Du problème à mes questions de recherche</h3>
    <p>Pour chaque partie de l'infographie, je me demande : <em>« Que dois-je savoir sur mon problème pour la remplir ? »</em> Exemple avec le problème <strong>« on gaspille beaucoup d'eau à la maison »</strong> :</p>
    <div class="tableau-wrap">
      <table class="deduire">
        <thead><tr><th>Partie de l'infographie</th><th>Ce que je dois savoir sur le problème</th><th>Ma question de recherche</th></tr></thead>
        <tbody>
          <tr><td>Le titre (le message)</td><td>Ce qui se passe et <strong>pourquoi</strong> (les causes)</td><td>Où et comment gaspille-t-on de l'eau à la maison ?</td></tr>
          <tr><td>La donnée clé</td><td>Un <strong>chiffre</strong> frappant, vrai et récent</td><td>Combien de litres d'eau une famille utilise-t-elle par jour ?</td></tr>
          <tr><td>L'émotion</td><td>Les <strong>conséquences</strong> : pour qui c'est grave</td><td>Que se passe-t-il quand on manque d'eau ?</td></tr>
          <tr><td>Les visuels et pictogrammes</td><td>Les <strong>gestes</strong> possibles</td><td>Quels gestes simples réduisent le gaspillage d'eau ?</td></tr>
          <tr><td>Le public</td><td>Ce que mon public <strong>sait</strong> et <strong>fait</strong> déjà</td><td>Les familles savent-elles combien d'eau elles utilisent ?</td></tr>
          <tr><td>La source</td><td>Qui publie des informations <strong>fiables</strong></td><td>Quels organismes sérieux parlent de ce problème ?</td></tr>
          <tr><td>La forme</td><td>Comment d'autres l'ont présenté</td><td>Quelles infographies existent déjà sur ce problème ?</td></tr>
        </tbody>
      </table>
    </div>
    <p>La dernière ligne te renvoie à la <strong>grille d'analyse</strong> du chapitre 8 : analyser une infographie existante fait partie de la recherche.</p>

    <h3>4 · Mon plan de recherche</h3>
    <p>Le <strong>plan de recherche</strong> est un tableau : une ligne par question, avec <strong>où chercher</strong> et une case pour noter <strong>ce que j'ai trouvé</strong> et sa <strong>source</strong>. Choisis ton problème, ton public et ton émotion : le générateur prépare ta question principale et ton plan.</p>
    <div class="gen" id="gen">
      <div class="choix-gen">
        <label class="champ">Mon problème précis
          <select id="g-pb">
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
          <select id="g-public">
            <option value="les enfants de 8 ans">enfants de 8 ans</option><option value="les élèves de mon collège">élèves du collège</option>
            <option value="les familles">les familles</option><option value="les lecteurs de tous les âges">tous les âges</option>
          </select></label>
        <label class="champ">L'émotion visée
          <select id="g-emo">
            <option value="inquiet">l'inquiétude</option><option value="espoir">l'espoir</option><option value="agir">l'envie d'agir</option>
          </select></label>
      </div>
      <p class="resultat" id="g-question" aria-live="polite"></p>
      <div class="tableau-wrap">
        <table class="plan">
          <thead><tr><th>Ma question</th><th>Pour quelle partie ?</th><th>Où chercher ?</th><th>Ce que j'ai trouvé + source</th></tr></thead>
          <tbody id="g-plan"></tbody>
        </table>
      </div>
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 9 · Le plan de recherche</h3>
      <p>Un <strong>thème</strong> (l'eau) n'est pas un <strong>problème</strong>. Je choisis un problème précis : <strong>quoi</strong>, <strong>qui</strong>, <strong>où</strong>, et sur lequel mon public peut <strong>agir</strong>.</p>
      <p>Je me demande : <strong>« Que dois-je chercher pour transformer mon problème en une infographie qui convainc et donne envie d'agir ? »</strong></p>
      <p>Je déduis mes questions du problème (<strong>causes, conséquences, chiffres, public, gestes</strong>) et des parties de l'infographie (titre, donnée clé, visuels, source).</p>
      <p>Mon <strong>plan de recherche</strong> est un tableau : question, partie concernée, où chercher, ce que j'ai trouvé avec la source.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Un thème|Un problème précis" data-explication="Un problème précis dit ce qui ne va pas, pour qui, et où : on peut alors chercher et agir.">
      <p class="q">1. Thème ou problème précis ?</p>
      <ol>
        <li data-reponse="Un thème">L'eau</li>
        <li data-reponse="Un problème précis">On jette beaucoup de nourriture à la cantine du collège.</li>
        <li data-reponse="Un thème">Le plastique</li>
        <li data-reponse="Un problème précis">Les appareils restent en veille toute la nuit à la maison.</li>
        <li data-reponse="Un thème">La biodiversité</li>
      </ol>
    </div>

    <div class="exo" data-type="ordre" data-explication="On choisit d'abord un problème précis, puis on en déduit les questions, et seulement après on cherche.">
      <p class="q">2. Remets la démarche dans l'ordre.</p>
      <ol>
        <li>Passer du thème à un problème précis</li>
        <li>Rappeler la mission de mon infographie</li>
        <li>Déduire une question pour chaque partie</li>
        <li>Prévoir où chercher chaque réponse</li>
        <li>Chercher et noter les réponses avec leur source</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Les causes|Les conséquences|La donnée clé|Les gestes|La source" data-explication="Chaque question sert à remplir une partie précise de l'infographie : c'est ce qui rend la recherche efficace.">
      <p class="q">3. Problème : « on jette beaucoup de nourriture à la cantine ». Que cherche chaque question ?</p>
      <ol>
        <li data-reponse="La donnée clé">Combien de kilos de nourriture sont jetés chaque jour à la cantine ?</li>
        <li data-reponse="Les causes">Pourquoi les élèves laissent-ils de la nourriture dans leur assiette ?</li>
        <li data-reponse="Les conséquences">Que devient la nourriture jetée, et qu'est-ce que cela coûte ?</li>
        <li data-reponse="Les gestes">Quels gestes simples évitent de gaspiller à la cantine ?</li>
        <li data-reponse="La source">Quel organisme sérieux publie des chiffres sur ce sujet ?</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="faux" data-explication="« L'eau » est un thème : il contient beaucoup de problèmes différents. Il faut en choisir un.">« L'eau » est un problème assez précis pour commencer ma recherche.</li>
        <li data-reponse="vrai" data-explication="Le problème et les parties de l'infographie disent exactement quelles informations il faut trouver.">Mon problème et les parties de l'infographie m'aident à savoir quoi chercher.</li>
        <li data-reponse="vrai" data-explication="Pour donner envie d'agir, il faut des gestes que le public peut vraiment faire.">Je cherche des gestes que mon public peut faire.</li>
        <li data-reponse="vrai" data-explication="Noter la source permet de vérifier l'information et de la citer en bas de l'infographie.">Je note la source de chaque information trouvée.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Mon plan de recherche d'entraînement</h2>
    <div class="consigne">
      <ol>
        <li>Thème d'entraînement : <strong>l'énergie</strong>. Écris <strong>deux problèmes précis</strong> liés à ce thème, puis vérifie-les avec les trois questions : quoi ? qui, où ? que peut-on faire ?</li>
        <li>Garde ce problème : « <strong>les appareils restent en veille toute la nuit à la maison</strong> », pour <strong>les familles</strong>, émotion : <strong>l'envie d'agir</strong>.</li>
        <li>Recopie le tableau « Ma question · Pour quelle partie ? · Où chercher ? · Ce que j'ai trouvé + source » et écris <strong>5 questions</strong> : causes, conséquences, chiffre, gestes, source.</li>
        <li>Pour 2 de tes questions, cherche la réponse avec un adulte ou au CDI et note la source (organisme, titre, année).</li>
      </ol>
      <p><strong>Défi :</strong> ajoute une question pour la ligne « La forme » et analyse une infographie existante avec la grille du chapitre 8.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>L'arbre à problème</strong> : écris ton problème au milieu d'une feuille (le tronc). En dessous, ses <strong>causes</strong> (les racines). Au-dessus, ses <strong>conséquences</strong> (les branches). Chaque racine et chaque branche devient une question de recherche.</p>
        <p><strong>Des mots-clés efficaces</strong> : transforme ta question en 2 ou 3 mots-clés. « Combien d'eau une famille utilise-t-elle par jour ? » devient <em>consommation eau famille jour</em>.</p>
        <p><strong>Des sources fiables</strong> : préfère les sites d'organisations reconnues (ONU, UNICEF, OMS, ministères, musées) aux blogs et aux réseaux sociaux. Compare toujours <strong>deux sources</strong> avant de croire un chiffre.</p>
        <p><strong>Interroger son public</strong> : poser 3 questions à quelques personnes de ton public est aussi une recherche. On appelle cela une <strong>enquête</strong>.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "faire la différence entre un thème et un problème précis ;",
    "déduire mes questions de recherche de mon problème et des parties de l'infographie ;",
    "construire un plan de recherche sous forme de tableau ;",
    "noter la source de chaque information."], "je ne cherche pas un thème, je cherche ce qu'il faut savoir pour transformer mon problème en une infographie qui donne envie d'agir.") + """
<script>
/* Générateur : question principale + plan de recherche déduit du problème */
(function(){
  var d = document.getElementById("g-pb"), p = document.getElementById("g-public"), e = document.getElementById("g-emo");
  var q = document.getElementById("g-question"), plan = document.getElementById("g-plan");
  /* problème, son sujet court (pour les questions) */
  var pbs = [
    ["on gaspille beaucoup d'eau à la maison", "le gaspillage d'eau à la maison"],
    ["des enfants n'ont pas d'eau potable", "le manque d'eau potable"],
    ["les rivières sont polluées par les déchets", "la pollution des rivières"],
    ["on jette des bouteilles en plastique après un seul usage", "les bouteilles en plastique jetables"],
    ["les déchets plastiques finissent dans la mer", "les déchets plastiques dans la mer"],
    ["on jette beaucoup de nourriture à la cantine", "le gaspillage de nourriture à la cantine"],
    ["les abeilles disparaissent", "la disparition des abeilles"],
    ["les appareils restent en veille toute la nuit", "les appareils laissés en veille"],
    ["des élèves subissent des moqueries répétées dans la cour", "les moqueries répétées dans la cour"],
    ["des messages blessants circulent sur les téléphones", "le cyberharcèlement"]
  ];
  function que(x){ return (/^[aeiouéèh]/i.test(x) ? "qu'" : "que ") + x; }
  var buts = { inquiet: "prendre conscience de l'urgence", espoir: "croire qu'on peut changer les choses", agir: "passer à l'action" };
  function maj(){
    var pb = pbs[+d.value], pub = p.value;
    q.textContent = "Mon problème : « " + pb[0] + " ». Que dois-je chercher pour que mon infographie amène " + pub + " à " + buts[e.value] + " ?";
    var lignes = [
      ["Pourquoi est-ce " + que(pb[0]) + " ? Quelles sont les causes ?", "le titre", "encyclopédie, site d'un organisme (ONU, UNICEF…)"],
      ["Quel chiffre frappant montre que c'est un vrai problème ?", "la donnée clé", "rapports d'organismes officiels"],
      ["Quelles sont les conséquences, et pour qui ?", "l'émotion", "articles, reportages, organismes"],
      ["Quels gestes simples peuvent faire " + pub + " ?", "les pictogrammes", "guides pratiques, associations"],
      ["Que savent et que font déjà " + pub + " ?", "le public", "petite enquête de 3 questions"],
      ["Quelles infographies existent déjà sur " + pb[1] + " ?", "la forme", "recherche d'images, grille du chapitre 8"]
    ];
    plan.innerHTML = lignes.map(function(l){ return "<tr><td>" + l[0] + "</td><td>" + l[1] + "</td><td>" + l[2] + "</td><td class=\\"vide\\">…</td></tr>"; }).join("");
  }
  [d,p,e].forEach(function(x){ x.addEventListener("change", maj); }); maj();
})();
</script>"""

open(sys.argv[1], "w").write(page(9, "Le plan de recherche", "Le plan <span>de recherche</span>", "environ 45 min", contenu, "", style))
