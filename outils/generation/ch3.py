import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.roue{display:grid;grid-template-columns:minmax(0,220px) minmax(0,1fr);gap:20px;align-items:center}
.roue svg{width:100%;height:auto}
.emos{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px}
.emos div{border-radius:12px;padding:12px;color:#fff;font-weight:500;line-height:1.35}
.emos b{display:block;font-family:var(--f-display);font-size:1.1rem}
.emos .clair{color:#1B1F2E}
.nuance{background:var(--accent-soft);border-left:5px solid var(--accent);border-radius:0 var(--r) var(--r) 0;padding:12px 16px}
.contraste{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.contraste div{border-radius:12px;padding:16px;font-weight:700;font-size:1.1rem;box-shadow:var(--ombre)}
.contraste small{display:block;font-weight:500;font-size:.85rem;margin-top:4px}
.testeur{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:16px;display:grid;gap:12px}
.testeur .reglages{display:flex;flex-wrap:wrap;gap:16px;align-items:center}
.testeur label{display:flex;gap:8px;align-items:center;font-weight:500}
.testeur input[type=color]{width:48px;height:36px;border:0;padding:0;background:none;cursor:pointer}
.testeur .apercu{border-radius:12px;padding:20px;font-size:1.3rem;font-weight:700;text-align:center}
.testeur .verdict{font-weight:700}
.palette{display:flex;gap:6px;justify-content:center}
.palette i{width:34px;height:34px;border-radius:8px;display:block}
"""

def pal(*c): return '<span class="palette">' + "".join(f'<i style="background:{x}"></i>' for x in c) + "</span>"

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Laquelle te donne envie d'entrer ?</h2>
    <div class="accroche">
      <figure>
        <svg viewBox="0 0 200 150" role="img" aria-label="Affiche Infirmerie en rouge vif et noir">
          <rect width="200" height="150" fill="#111"/><rect x="0" y="110" width="200" height="40" fill="#D7261E"/>
          <rect x="88" y="28" width="24" height="64" fill="#D7261E"/><rect x="68" y="48" width="64" height="24" fill="#D7261E"/>
          <text x="100" y="137" text-anchor="middle" font-family="Roboto, sans-serif" font-weight="700" font-size="18" fill="#111">INFIRMERIE</text>
        </svg>
        <figcaption>Affiche A</figcaption>
      </figure>
      <figure>
        <svg viewBox="0 0 200 150" role="img" aria-label="Affiche Infirmerie en bleu clair et vert doux">
          <rect width="200" height="150" fill="#E3F2FA"/><rect x="0" y="110" width="200" height="40" fill="#5DB98A"/>
          <rect x="88" y="28" width="24" height="64" rx="6" fill="#5DB98A"/><rect x="68" y="48" width="64" height="24" rx="6" fill="#5DB98A"/>
          <text x="100" y="137" text-anchor="middle" font-family="Roboto, sans-serif" font-weight="700" font-size="18" fill="#fff">INFIRMERIE</text>
        </svg>
        <figcaption>Affiche B</figcaption>
      </figure>
      <p class="question">Même dessin, mêmes mots… mais l'affiche A fait penser à une urgence, presque à un danger, et l'affiche B <strong>rassure</strong>. Seules les <strong>couleurs</strong> ont changé. La couleur est souvent la première chose que l'œil remarque, avant même la forme et les mots.</p>
    </div>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Le cercle chromatique</h2>
    <div class="roue">
      <svg viewBox="-110 -110 220 220" role="img" aria-label="Cercle chromatique : rouge, orange, jaune, vert, bleu, violet">
        <g stroke="#fff" stroke-width="3">
          <path d="M0 0 L0 -100 A100 100 0 0 1 86.6 -50 Z" fill="#E4412B"/>
          <path d="M0 0 L86.6 -50 A100 100 0 0 1 86.6 50 Z" fill="#F28C1E"/>
          <path d="M0 0 L86.6 50 A100 100 0 0 1 0 100 Z" fill="#F2C705"/>
          <path d="M0 0 L0 100 A100 100 0 0 1 -86.6 50 Z" fill="#3BA55C"/>
          <path d="M0 0 L-86.6 50 A100 100 0 0 1 -86.6 -50 Z" fill="#1F6FC5"/>
          <path d="M0 0 L-86.6 -50 A100 100 0 0 1 0 -100 Z" fill="#7B4BB0"/>
        </g>
        <circle r="30" fill="#fff"/>
        <g font-family="Roboto, sans-serif" font-weight="700" font-size="11" text-anchor="middle" fill="#fff">
          <text x="38" y="-62">rouge</text><text x="72" y="4">orange</text><text x="36" y="70" fill="#1B1F2E">jaune</text>
          <text x="-38" y="70">vert</text><text x="-70" y="4">bleu</text><text x="-38" y="-62">violet</text>
        </g>
      </svg>
      <div style="display:grid;gap:10px">
        <p>Les <strong>couleurs primaires</strong> sont le <strong>rouge</strong>, le <strong>jaune</strong> et le <strong>bleu</strong>.</p>
        <p>En les mélangeant deux à deux, on obtient les <strong>couleurs secondaires</strong> : rouge + jaune = <strong>orange</strong>, jaune + bleu = <strong>vert</strong>, bleu + rouge = <strong>violet</strong>.</p>
        <p>D'un côté du cercle, les <strong>couleurs chaudes</strong> (rouge, orange, jaune) ; de l'autre, les <strong>couleurs froides</strong> (vert, bleu, violet).</p>
      </div>
    </div>

    <h3>Les couleurs et les émotions</h3>
    <div class="emos">
      <div style="background:#D7261E"><b>Rouge</b>énergie, amour, colère, danger</div>
      <div style="background:#25AAE2"><b>Orange</b>joie, chaleur, enthousiasme</div>
      <div class="clair" style="background:#F2C705"><b>Jaune</b>soleil, gaieté, attention</div>
      <div style="background:#2E8B57"><b>Vert</b>nature, santé, calme</div>
      <div style="background:#1F6FC5"><b>Bleu</b>calme, confiance, parfois tristesse</div>
      <div style="background:#7B4BB0"><b>Violet</b>mystère, rêve, imagination</div>
    </div>
    <p class="nuance"><strong>Attention :</strong> le sens d'une couleur dépend de la culture. Le blanc est la couleur des mariages dans beaucoup de pays d'Europe, mais celle du deuil dans plusieurs pays d'Asie. Pense toujours à ton <strong>public</strong>.</p>

    <h3>Le contraste : pour qu'on puisse lire</h3>
    <div class="contraste">
      <div style="background:#fff;color:#F2D24B">Jaune sur blanc<small style="color:#B83A33">Illisible</small></div>
      <div style="background:#3BA55C;color:#E4412B">Rouge sur vert<small style="color:#fff">Fatigant, et invisible pour les daltoniens</small></div>
      <div style="background:#fff;color:#204394">Bleu foncé sur blanc<small style="color:#1E7F46">Très lisible</small></div>
      <div style="background:#204394;color:#fff">Blanc sur bleu foncé<small style="color:#F2C705">Très lisible</small></div>
    </div>
    <p>Règle simple : un <strong>texte foncé sur un fond clair</strong>, ou un texte clair sur un fond foncé. Et <strong>3 couleurs maximum</strong> : une principale, une secondaire, une pour attirer l'œil.</p>

    <div class="testeur" id="testeur">
      <p><strong>🧪 Le testeur de contraste</strong> : choisis une couleur de texte et une couleur de fond.</p>
      <div class="reglages">
        <label>Texte <input type="color" id="c-texte" value="#25AAE2"></label>
        <label>Fond <input type="color" id="c-fond" value="#FFFFFF"></label>
      </div>
      <div class="apercu" id="c-apercu">Sauvons l'eau !</div>
      <p class="verdict" id="c-verdict" aria-live="polite"></p>
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 3 · La couleur</h3>
      <p>Les <strong>couleurs primaires</strong> sont le rouge, le jaune et le bleu. En les mélangeant, on obtient les <strong>secondaires</strong> : orange, vert, violet.</p>
      <p>Les couleurs <strong>chaudes</strong> (rouge, orange, jaune) donnent de l'énergie ; les couleurs <strong>froides</strong> (bleu, vert, violet) apaisent. Le sens d'une couleur peut changer selon les cultures.</p>
      <p>Pour être lisible : un <strong>texte foncé sur un fond clair</strong> (ou l'inverse), et <strong>3 couleurs maximum</strong>.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="qcm" data-explication="Des bleus et des verts doux, peu nombreux : c'est une palette froide et apaisante.">
      <p class="q">1. Tu crées une affiche « Respire, c'est la pause » pour la salle de repos. Quelle palette choisir ?</p>
      <div class="choix">
        <button data-indice="Rouge, noir et jaune vif : c'est une palette d'alerte, elle énerve plutôt.">""" + pal("#D7261E","#111","#F2C705") + """A</button>
        <button data-ok>""" + pal("#9FD3E8","#5DB98A","#F4F6FA") + """B</button>
        <button data-indice="Six couleurs vives : c'est la fête, pas la pause ! Et c'est plus de 3 couleurs.">""" + pal("#E4412B","#F28C1E","#F2C705","#3BA55C","#1F6FC5","#7B4BB0") + """C</button>
      </div>
    </div>

    <div class="exo" data-type="associer" data-options="Rouge|Vert|Bleu|Jaune" data-explication="Ce sont les associations les plus courantes : n'oublie pas de vérifier qu'elles marchent pour ton public.">
      <p class="q">2. Quelle couleur principale choisirais-tu pour…</p>
      <ol>
        <li data-reponse="Rouge">un panneau « Danger : courant électrique »</li>
        <li data-reponse="Vert">une campagne pour protéger les forêts</li>
        <li data-reponse="Bleu">une affiche qui doit apaiser avant un examen</li>
        <li data-reponse="Jaune">une invitation à une fête d'été pleine de soleil</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Un texte foncé sur un fond clair offre le meilleur contraste.">
      <p class="q">3. Quel texte se lit le mieux de loin ?</p>
      <div class="choix">
        <button data-indice="Le jaune sur blanc n'a presque pas de contraste : on ne voit rien de loin."><span style="display:block;background:#fff;color:#F2D24B;font-weight:700;padding:10px;border-radius:8px">Lavez-vous les mains</span>A</button>
        <button data-ok><span style="display:block;background:#fff;color:#204394;font-weight:700;padding:10px;border-radius:8px">Lavez-vous les mains</span>B</button>
        <button data-indice="Le rouge sur vert vibre et fatigue les yeux ; les daltoniens ne le voient pas."><span style="display:block;background:#3BA55C;color:#E4412B;font-weight:700;padding:10px;border-radius:8px">Lavez-vous les mains</span>C</button>
      </div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="vrai" data-explication="Jaune + bleu = vert : c'est une couleur secondaire.">Le vert s'obtient en mélangeant le jaune et le bleu.</li>
        <li data-reponse="faux" data-explication="Le sens d'une couleur dépend de la culture : pense au blanc, joyeux ou triste selon les pays.">Une couleur a le même sens partout dans le monde.</li>
        <li data-reponse="faux" data-explication="Trop de couleurs brouillent le message : 3 couleurs maximum.">Plus il y a de couleurs, plus le message est clair.</li>
        <li data-reponse="vrai" data-explication="Le bleu fait partie des couleurs froides, comme le vert et le violet.">Le bleu est une couleur froide.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Un dessin, deux ambiances</h2>
    <div class="consigne">
      <ol>
        <li>Dessine deux fois le <strong>même</strong> petit paysage (une maison, un arbre, le ciel) dans deux cadres de 8 cm.</li>
        <li>Colorie le premier uniquement avec des <strong>couleurs chaudes</strong>, le second uniquement avec des <strong>couleurs froides</strong>.</li>
        <li>Sous chaque dessin, écris l'émotion qu'il te fait ressentir et l'heure de la journée qu'il évoque.</li>
      </ol>
      <p><strong>Défi :</strong> refais le dessin avec seulement <strong>3 couleurs</strong> de ton choix. Est-il plus clair ou moins clair ?</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Les couleurs complémentaires</strong> sont face à face sur le cercle (bleu et orange, rouge et vert, jaune et violet). Ensemble, elles créent un contraste fort. Regarde ce site : bleu et orange !</p>
        <p><strong>Les couleurs analogues</strong> sont voisines sur le cercle (bleu, bleu-vert, vert). Ensemble, elles créent une harmonie douce.</p>
        <p><strong>Les codes couleur</strong> : sur un ordinateur, chaque couleur a un code. Le bleu de ton école est <code>#204394</code>. Dans Canva ou Word, tu peux taper ce code pour retrouver exactement la même couleur.</p>
        <p><strong>Le daltonisme</strong> : environ 1 garçon sur 12 confond certaines couleurs, souvent le rouge et le vert. Ne donne donc jamais une information <em>seulement</em> par la couleur : ajoute un mot ou un pictogramme.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "nommer les couleurs primaires et secondaires ;",
    "distinguer couleurs chaudes et froides et les émotions qu'elles font ressentir ;",
    "choisir des couleurs bien contrastées pour être lisible ;",
    "limiter mon design à 3 couleurs."], "la couleur parle avant les mots, mais elle ne dit pas la même chose à tout le monde.") + """
<script>
/* Testeur de contraste (formule officielle de lisibilité du web, WCAG) */
(function(){
  var t = document.getElementById("c-texte"), f = document.getElementById("c-fond"), a = document.getElementById("c-apercu"), v = document.getElementById("c-verdict");
  function lum(hex){ var c = [1,3,5].map(function(i){ var x = parseInt(hex.substr(i,2),16)/255; return x <= .03928 ? x/12.92 : Math.pow((x+.055)/1.055, 2.4); }); return .2126*c[0] + .7152*c[1] + .0722*c[2]; }
  function maj(){
    a.style.color = t.value; a.style.background = f.value;
    var l1 = lum(t.value), l2 = lum(f.value), r = (Math.max(l1,l2) + .05) / (Math.min(l1,l2) + .05);
    var txt = r >= 7 ? "✅ Très lisible" : r >= 4.5 ? "👍 Lisible" : r >= 3 ? "⚠️ Seulement pour un gros titre" : "❌ Difficile à lire";
    v.textContent = txt + " (contraste " + r.toFixed(1) + " sur 21)";
  }
  t.addEventListener("input", maj); f.addEventListener("input", maj); maj();
})();
</script>"""

open(sys.argv[1], "w").write(page(3, "La couleur", "La <span>couleur</span>", "environ 1 h", contenu, "", style))
