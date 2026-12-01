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
table.deduire td:last-child{font-style:italic}
.gen{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:16px;display:grid;gap:14px}
.gen .choix-gen{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.gen label.champ{display:grid;gap:4px;font-weight:600}
.gen select{font:inherit;padding:.45rem .6rem;border-radius:8px;border:1.5px solid #C9CFDB;background:#fff}
.gen .resultat{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:0 var(--r) var(--r) 0;padding:12px 16px;font-weight:700;font-size:1.1rem;line-height:1.4}
table.plan{width:100%;border-collapse:collapse}
table.plan th,table.plan td{padding:8px 10px;border:1px solid #D7DCE6;text-align:left;vertical-align:top;font-size:.95rem}
table.plan th{background:#F4F6FA}
table.plan td.vide{color:#8A90A6}
"""

def case(t): return f'<label><input type="checkbox"> <span>{t}</span></label>'

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Que dois-je chercher ?</h2>
    <p class="question" style="margin:0">Tu as choisi un défi, par exemple l'eau. Tu tapes « eau » dans un moteur de recherche… et tu obtiens des millions de pages. Par où commencer ? Que garder ? Tu risques de te perdre.</p>
    <p>Bonne nouvelle : <strong>tu sais déjà ce que tu dois chercher</strong>. Tu connais la <strong>mission</strong> d'une infographie et les <strong>parties</strong> qui la composent (chapitre 8). Chaque partie a besoin d'une information. Il suffit de se demander : <em>« Pour remplir cette partie, qu'est-ce que je dois savoir ? »</em> La liste des réponses, c'est ton <strong>plan de recherche</strong>.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Déduire ses recherches de l'infographie</h2>
    <p>La démarche est <strong>logique</strong> : on part de ce que l'on veut fabriquer pour trouver ce qu'il faut savoir.</p>
    <ol class="demarche">
      <li><strong>Je rappelle la mission</strong>Que doit faire mon infographie, et pour qui ?</li>
      <li><strong>Je liste les parties</strong>Titre, donnée clé, visuels, source… et le public.</li>
      <li><strong>Je déduis une question par partie</strong>« Pour remplir cette partie, que dois-je savoir ? »</li>
      <li><strong>Je prévois où chercher</strong>Pour chaque question, une ou deux sources fiables.</li>
    </ol>

    <h3>1 · La mission d'une infographie de sensibilisation</h3>
    <div class="mission">
      <div><b>Faire comprendre</b>un problème, vite et clairement</div>
      <div><b>Convaincre</b>avec des faits vrais et des chiffres</div>
      <div><b>Faire ressentir</b>une émotion : inquiétude, espoir ou envie d'agir</div>
      <div><b>Donner envie d'agir</b>en proposant des gestes possibles</div>
      <div><b>Parler à un public</b>précis, avec ses mots et ce qu'il connaît</div>
    </div>

    <h3>2 et 3 · De chaque partie à une question</h3>
    <p>Pour chaque partie de l'infographie (et pour le public), on se demande ce qu'il faut savoir. On obtient les questions de recherche :</p>
    <div class="tableau-wrap">
      <table class="deduire">
        <thead><tr><th>Partie ou mission</th><th>Ce que je dois savoir</th><th>Ma question de recherche</th></tr></thead>
        <tbody>
          <tr><td>Le titre (le message)</td><td>Quel est exactement le problème, et pourquoi c'est grave</td><td>Qu'est-ce que ce problème et quelles sont ses conséquences ?</td></tr>
          <tr><td>La donnée clé</td><td>Un chiffre frappant, vrai et récent</td><td>Quel chiffre montre l'importance du problème ?</td></tr>
          <tr><td>Les visuels et pictogrammes</td><td>Les gestes ou solutions que l'on va illustrer</td><td>Quels gestes simples mon public peut-il faire ?</td></tr>
          <tr><td>Le public et l'émotion</td><td>Ce que mon public sait déjà, ce qui le touche</td><td>Que sait déjà mon public, et en quoi est-il concerné ?</td></tr>
          <tr><td>La source</td><td>Où trouver des informations fiables</td><td>Quels organismes sérieux parlent de ce sujet ?</td></tr>
          <tr><td>La forme</td><td>Comment d'autres ont réalisé une infographie sur ce sujet</td><td>Quelles infographies existent déjà, et que puis-je en apprendre ?</td></tr>
        </tbody>
      </table>
    </div>
    <p>La dernière ligne te renvoie à la <strong>grille d'analyse</strong> du chapitre 8 : analyser une infographie existante fait partie de la recherche.</p>

    <h3>4 · Mon plan de recherche</h3>
    <p>Le <strong>plan de recherche</strong> est un tableau : une ligne par question, avec <strong>où chercher</strong> et une case pour noter <strong>ce que j'ai trouvé</strong> et sa <strong>source</strong>. Choisis ton défi, ton public et ton émotion : le générateur prépare ta question principale et ton plan.</p>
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
      <p>Pour savoir quoi chercher, je pars de mon infographie : sa <strong>mission</strong> (faire comprendre, convaincre, faire ressentir, donner envie d'agir, pour un public) et ses <strong>parties</strong> (titre, donnée clé, visuels, source).</p>
      <p>Pour chaque partie, je me demande : <strong>« Que dois-je savoir pour la remplir ? »</strong> J'obtiens mes questions de recherche.</p>
      <p>Mon <strong>plan de recherche</strong> est un tableau : question, partie concernée, où chercher, ce que j'ai trouvé avec la source.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="ordre" data-explication="On part de ce que l'on veut fabriquer (mission, parties), on en déduit les questions, puis on cherche.">
      <p class="q">1. Remets la démarche dans l'ordre.</p>
      <ol>
        <li>Rappeler la mission de mon infographie</li>
        <li>Lister les parties de l'infographie</li>
        <li>Déduire une question pour chaque partie</li>
        <li>Prévoir où chercher chaque réponse</li>
        <li>Chercher et noter les réponses avec leur source</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Le titre|La donnée clé|Les pictogrammes|Le public|La source" data-explication="Chaque question sert à remplir une partie précise de l'infographie : c'est ce qui rend la recherche efficace.">
      <p class="q">2. Pour quelle partie de l'infographie cette question est-elle utile ?</p>
      <ol>
        <li data-reponse="La donnée clé">Combien de tonnes de nourriture sont jetées chaque année ?</li>
        <li data-reponse="Les pictogrammes">Quels gestes simples évitent de gaspiller à la cantine ?</li>
        <li data-reponse="Le titre">Qu'est-ce que le gaspillage alimentaire, et pourquoi est-ce un problème ?</li>
        <li data-reponse="La source">Quel organisme sérieux publie des chiffres sur ce sujet ?</li>
        <li data-reponse="Le public">Les élèves de 6<sup>e</sup> savent-ils ce qui est jeté à la cantine ?</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Une bonne question de recherche est ouverte et précise : elle nomme le problème et le public.">
      <p class="q">3. Quelle est la meilleure question de recherche principale ?</p>
      <div class="choix">
        <button data-indice="On peut y répondre par oui ou non : cela ne donne pas matière à chercher.">« Le plastique est-il polluant ? »</button>
        <button data-ok>« Comment les élèves de mon collège peuvent-ils réduire leurs déchets plastiques ? »</button>
        <button data-indice="C'est un sujet, pas une question : il manque un public et un but.">« Le plastique »</button>
      </div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="vrai" data-explication="Les parties de l'infographie disent exactement quelles informations il faut trouver.">Les parties d'une infographie m'aident à savoir quoi chercher.</li>
        <li data-reponse="faux" data-explication="Sans plan, on se perd dans des millions de pages : on cherche avec des questions précises.">Il vaut mieux chercher le mot « eau » et tout lire.</li>
        <li data-reponse="vrai" data-explication="Noter la source permet de vérifier l'information et de la citer en bas de l'infographie.">Je note la source de chaque information trouvée.</li>
        <li data-reponse="faux" data-explication="Le public fait partie de la recherche : il faut savoir ce qu'il connaît et ce qui le touche.">Le public n'a pas besoin d'être étudié, seul le sujet compte.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Mon plan de recherche d'entraînement</h2>
    <div class="consigne">
      <ol>
        <li>Défi d'entraînement : « <strong>économiser l'énergie à la maison</strong> », pour <strong>les familles</strong>, émotion : <strong>l'envie d'agir</strong>.</li>
        <li>Écris la <strong>mission</strong> de cette infographie en une phrase.</li>
        <li>Recopie le tableau « Ma question · Pour quelle partie ? · Où chercher ? · Ce que j'ai trouvé + source » et écris <strong>5 questions</strong>, une par partie.</li>
        <li>Pour 2 de tes questions, cherche la réponse avec un adulte ou au CDI et note la source (organisme, titre, année).</li>
      </ol>
      <p><strong>Défi :</strong> ajoute une question pour la ligne « La forme » et analyse une infographie existante avec la grille du chapitre 8.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Des mots-clés efficaces</strong> : transforme ta question en 2 ou 3 mots-clés. « Combien de nourriture est jetée chaque année ? » devient <em>gaspillage alimentaire chiffres monde</em>.</p>
        <p><strong>Des sources fiables</strong> : préfère les sites d'organisations reconnues (ONU, UNICEF, OMS, ministères, musées) aux blogs et aux réseaux sociaux. Compare toujours <strong>deux sources</strong> avant de croire un chiffre.</p>
        <p><strong>Citer ses sources</strong> : écris le nom de l'organisation, le titre du document et l'année. Sur l'infographie, une ligne suffit : « Source : OMS, 2023 ».</p>
        <p><strong>Interroger son public</strong> : poser 3 questions à quelques personnes de ton public est aussi une recherche. On appelle cela une <strong>enquête</strong>.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "expliquer pourquoi je pars des parties de l'infographie pour savoir quoi chercher ;",
    "écrire une question de recherche pour chaque partie ;",
    "construire un plan de recherche sous forme de tableau ;",
    "noter la source de chaque information."], "c'est l'infographie que je veux fabriquer qui me dit ce que je dois chercher.") + """
<script>
/* Générateur : question principale + plan de recherche déduit des parties */
(function(){
  var d = document.getElementById("g-defi"), p = document.getElementById("g-public"), e = document.getElementById("g-emo");
  var q = document.getElementById("g-question"), plan = document.getElementById("g-plan");
  var verbes = { inquiet: "prendre conscience de l'urgence", espoir: "croire qu'on peut agir", agir: "passer à l'action" };
  function maj(){
    var defi = d.value, pub = p.value;
    q.textContent = "Comment une infographie sur « " + defi + " » peut-elle amener " + pub + " à " + verbes[e.value] + " ?";
    var lignes = [
      ["Qu'est-ce que le problème de « " + defi + " », et quelles sont ses conséquences ?", "le titre", "encyclopédie, site d'un organisme (ONU, UNICEF…)"],
      ["Quel chiffre montre l'importance du problème de « " + defi + " » ?", "la donnée clé", "rapports d'organismes officiels"],
      ["Quels gestes simples " + pub + " peuvent-ils faire ?", "les pictogrammes", "guides pratiques, associations"],
      ["Que savent déjà " + pub + " sur « " + defi + " » ?", "le public et l'émotion", "petite enquête de 3 questions"],
      ["Quelles infographies existent déjà sur « " + defi + " » ?", "la forme", "recherche d'images, grille du chapitre 8"]
    ];
    plan.innerHTML = lignes.map(function(l){ return "<tr><td>" + l[0] + "</td><td>" + l[1] + "</td><td>" + l[2] + "</td><td class=\\"vide\\">…</td></tr>"; }).join("");
  }
  [d,p,e].forEach(function(x){ x.addEventListener("change", maj); }); maj();
})();
</script>"""

open(sys.argv[1], "w").write(page(9, "Le plan de recherche", "Le plan <span>de recherche</span>", "environ 45 min", contenu, "", style))
