import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.carte svg .ko{fill:#B83A33;font:700 12px Roboto,sans-serif}
.carte svg .ok{fill:#1E7F46;font:700 12px Roboto,sans-serif}
.repare{display:grid;gap:14px}
.interrupteurs{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.interrupteurs button{font:inherit;font-weight:600;border:2px solid #204394;color:#204394;background:#fff;border-radius:999px;padding:.4rem 1rem;cursor:pointer}
.interrupteurs button[aria-pressed=true]{background:#204394;color:#fff}
.affiche{position:relative;background:#fff;border-radius:var(--r);box-shadow:var(--ombre);padding:26px;width:100%;max-width:440px;min-height:500px;margin:0 auto;display:flex;flex-direction:column;gap:10px;overflow:hidden}
.affiche,.affiche *{transition:all .6s ease}
.affiche h4{margin:0;font-family:var(--f-display);font-size:1rem;font-weight:400;color:#1B1F2E;margin-left:30%}
.affiche .a-sous{margin:0;font-weight:700;font-size:1.05rem;margin-left:6%}
.affiche ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.affiche li{display:flex;align-items:center;justify-content:space-between;gap:12px}
.affiche li span{max-width:58%}
.affiche li:nth-child(1){margin-left:14%}.affiche li:nth-child(3){margin-left:22%}
.affiche .ic{flex:none;width:26px;height:26px;display:block}
.affiche li:nth-child(1) .ic{background:#D7261E;border-radius:50%}
.affiche li:nth-child(2) .ic{background:#2E8B57;border-radius:0}
.affiche li:nth-child(3) .ic{background:#7B4BB0;clip-path:polygon(50% 0,100% 100%,0 100%)}
.affiche li:nth-child(2) span{font-family:Georgia,serif;font-style:italic}
.affiche li:nth-child(3) span{text-transform:uppercase;font-size:.85rem}
.affiche .a-source{margin:0;font-size:.85rem;color:var(--muted);margin-left:40%}
.affiche .a-goutte{position:absolute;width:150px;left:24px;top:calc(100% - 190px)}
.affiche.hi h4{font-size:2.1rem;font-weight:800;color:#204394;line-height:1.1}
.affiche.hi .a-sous{font-weight:400;color:var(--muted)}
.affiche.al h4,.affiche.al .a-sous,.affiche.al li,.affiche.al .a-source{margin-left:0!important}
.affiche.pr li{justify-content:flex-start}
.affiche.pr ul{margin:22px 0;gap:18px}
.affiche.pr li span{max-width:none}
.affiche.re li .ic{background:#0E87B5!important;border-radius:50%!important;clip-path:none!important}
.affiche.re li span{font-family:inherit!important;font-style:normal!important;text-transform:none!important;font-size:1rem!important}
.affiche.eq .a-goutte{width:96px;left:calc(100% - 120px);top:24px}
.affiche.eq h4,.affiche.eq .a-sous{padding-right:100px}
.affiche.eq .a-source{margin-top:auto}
.repare-msg{text-align:center;font-weight:700}
@media(max-width:600px){.affiche{min-height:600px;padding:20px}.affiche .a-goutte{width:96px;top:calc(100% - 124px)}.affiche.eq .a-goutte{width:60px;left:calc(100% - 80px);top:20px}.affiche.eq h4,.affiche.eq .a-sous{padding-right:64px}.affiche.hi h4{font-size:1.7rem}}
"""

def mini(avant, apres):
    return f'''<svg viewBox="0 0 240 90" aria-hidden="true">
          <line x1="120" y1="8" x2="120" y2="82" stroke="#D7DCE6" stroke-width="2"/>
          <text x="8" y="16" class="ko">✗</text><text x="228" y="16" class="ok">✓</text>
          {avant}{apres}
        </svg>'''

def carte(n, titre, svg, texte, effet):
    return f'''      <article class="carte">
        <h3><b>{n}</b> {titre}</h3>
        {svg}
        <p>{texte}</p>
        <p class="emo">{effet}</p>
      </article>'''

c_eq = carte(1, "L'équilibre", mini(
    '<path d="M60 70 L50 86 H70 Z" fill="#1B1F2E"/><line x1="14" y1="80" x2="106" y2="60" stroke="#1B1F2E" stroke-width="3"/><rect x="16" y="50" width="28" height="28" fill="#25AAE2"/><rect x="92" y="50" width="10" height="10" fill="#0E87B5"/>',
    '<path d="M180 70 L170 86 H190 Z" fill="#1B1F2E"/><line x1="134" y1="70" x2="226" y2="70" stroke="#1B1F2E" stroke-width="3"/><rect x="140" y="48" width="22" height="22" fill="#25AAE2"/><rect x="198" y="48" width="22" height="22" fill="#0E87B5"/>'),
    "Répartir le « poids » visuel (grands éléments, couleurs foncées) pour que l'affiche ne penche pas d'un côté.",
    "Symétrique = <strong>calme, sérieux</strong> · asymétrique = <strong>mouvement</strong>")

c_al = carte(2, "L'alignement", mini(
    '<rect x="30" y="24" width="60" height="8" rx="3" fill="#204394"/><rect x="14" y="40" width="70" height="6" rx="3" fill="#8A90A6"/><rect x="40" y="54" width="56" height="6" rx="3" fill="#8A90A6"/><rect x="22" y="68" width="64" height="6" rx="3" fill="#8A90A6"/>',
    '<line x1="137" y1="20" x2="137" y2="80" stroke="#25AAE2" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="138" y="24" width="60" height="8" rx="3" fill="#204394"/><rect x="138" y="40" width="70" height="6" rx="3" fill="#8A90A6"/><rect x="138" y="54" width="56" height="6" rx="3" fill="#8A90A6"/><rect x="138" y="68" width="64" height="6" rx="3" fill="#8A90A6"/>'),
    "Placer les éléments sur des lignes invisibles communes. Rien n'est posé au hasard.",
    "Effet : <strong>ordre, propreté, confiance</strong>")

c_hi = carte(3, "La hiérarchie", mini(
    '<rect x="16" y="30" width="80" height="10" rx="3" fill="#8A90A6"/><rect x="16" y="48" width="80" height="10" rx="3" fill="#8A90A6"/><rect x="16" y="66" width="80" height="10" rx="3" fill="#8A90A6"/>',
    '<rect x="136" y="24" width="90" height="22" rx="4" fill="#204394"/><rect x="136" y="54" width="70" height="10" rx="3" fill="#25AAE2"/><rect x="136" y="72" width="54" height="5" rx="2" fill="#8A90A6"/>'),
    "Le plus important est le plus grand, le plus gras ou le plus coloré : on le lit en premier.",
    "Effet : on comprend <strong>tout de suite</strong> le message")

c_pr = carte(4, "La proximité", mini(
    ''.join(f'<circle cx="{22+i*16}" cy="{36 if j==0 else 64}" r="6" fill="#0E87B5"/>' for i in range(6) for j in range(2)),
    ''.join(f'<circle cx="{140+(i%3)*14}" cy="{36+(i//3)*14}" r="6" fill="#0E87B5"/>' for i in range(6)) + ''.join(f'<circle cx="{190+(i%3)*14}" cy="{50+(i//3)*14}" r="6" fill="#25AAE2"/>' for i in range(6))),
    "Rapprocher ce qui va ensemble, éloigner ce qui est différent. Un pictogramme reste collé à son texte.",
    "Effet : l'œil voit des <strong>groupes</strong> d'informations")

c_re = carte(5, "La répétition", mini(
    '<circle cx="26" cy="40" r="9" fill="#D7261E"/><rect x="46" y="31" width="18" height="18" fill="#2E8B57"/><path d="M84 31 L94 49 H74 Z" fill="#7B4BB0"/><rect x="14" y="60" width="24" height="5" fill="#8A90A6"/><rect x="46" y="60" width="18" height="9" fill="#1B1F2E"/><rect x="74" y="60" width="24" height="3" fill="#25AAE2"/>',
    '<circle cx="146" cy="40" r="9" fill="#0E87B5"/><circle cx="178" cy="40" r="9" fill="#0E87B5"/><circle cx="210" cy="40" r="9" fill="#0E87B5"/><rect x="134" y="60" width="24" height="5" fill="#8A90A6"/><rect x="166" y="60" width="24" height="5" fill="#8A90A6"/><rect x="198" y="60" width="24" height="5" fill="#8A90A6"/>'),
    "Réutiliser les mêmes couleurs, polices et formes d'un bout à l'autre du document.",
    "Effet : <strong>unité</strong>, tout semble faire partie d'un même ensemble")

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Laquelle lis-tu le plus vite ?</h2>
    <div class="accroche">
      <figure>
        <svg viewBox="0 0 200 150" role="img" aria-label="Affiche désordonnée : textes éparpillés, titre minuscule, pictogrammes tous différents">
          <rect width="200" height="150" fill="#fff"/>
          <g font-family="Roboto, sans-serif" fill="#1B1F2E">
            <text x="112" y="22" font-size="10">Économise l'eau</text>
            <circle cx="28" cy="48" r="6" fill="#D7261E"/><text x="108" y="58" font-size="9">Ferme le robinet</text>
            <rect x="150" y="76" width="12" height="12" fill="#2E8B57"/><text x="14" y="98" font-size="9" font-style="italic" font-family="Georgia, serif">Douche courte</text>
            <path d="M40 112 L48 126 H32 Z" fill="#7B4BB0"/><text x="92" y="134" font-size="8">RÉPARE LES FUITES</text>
          </g>
        </svg>
        <figcaption>Affiche A</figcaption>
      </figure>
      <figure>
        <svg viewBox="0 0 200 150" role="img" aria-label="Affiche ordonnée : grand titre, trois conseils alignés avec le même pictogramme">
          <rect width="200" height="150" fill="#E3F2FA"/>
          <g font-family="Roboto, sans-serif">
            <text x="16" y="34" font-size="20" font-weight="800" fill="#204394">Économise l'eau</text>
            <rect x="16" y="42" width="40" height="3" fill="#25AAE2"/>
            <circle cx="24" cy="70" r="8" fill="#0E87B5"/><text x="40" y="74" font-size="11" fill="#1B1F2E">Ferme le robinet</text>
            <circle cx="24" cy="96" r="8" fill="#0E87B5"/><text x="40" y="100" font-size="11" fill="#1B1F2E">Douche courte</text>
            <circle cx="24" cy="122" r="8" fill="#0E87B5"/><text x="40" y="126" font-size="11" fill="#1B1F2E">Répare les fuites</text>
          </g>
        </svg>
        <figcaption>Affiche B</figcaption>
      </figure>
      <p class="question">Les deux affiches disent <strong>exactement la même chose</strong>, avec les mêmes mots. Pourtant, la B se lit en deux secondes et la A donne mal à la tête. La différence, c'est la <strong>composition</strong> : la façon de placer les éléments sur la page.</p>
    </div>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Les 5 principes de composition</h2>
    <p>Pour chaque principe : à gauche ce qu'il faut éviter ✗, à droite ce qu'il faut faire ✓.</p>
    <div class="cartes">
""" + "\n".join([c_eq, c_al, c_hi, c_pr, c_re]) + """
    </div>
    <p>N'oublie pas <strong>l'espace vide</strong> : il n'est pas du gaspillage. Il laisse respirer le message et aide l'œil à voir les groupes.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 4 · La composition</h3>
      <p>La <strong>composition</strong>, c'est la façon de placer les éléments sur la page. Cinq principes :</p>
      <p>1. <strong>Équilibre</strong> : le poids visuel est bien réparti. 2. <strong>Alignement</strong> : les éléments suivent des lignes invisibles. 3. <strong>Hiérarchie</strong> : le plus important est le plus visible. 4. <strong>Proximité</strong> : ce qui va ensemble est rapproché. 5. <strong>Répétition</strong> : mêmes couleurs, polices et formes partout.</p>
      <p>L'espace vide aide à lire.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>

    <div class="exo repare">
      <p class="q">1. Répare l'affiche ! Clique sur chaque principe et regarde ce qui change.</p>
      <div class="interrupteurs" role="group" aria-label="Principes à appliquer">
        <button type="button" data-p="eq" aria-pressed="false">⚖️ Équilibrer</button>
        <button type="button" data-p="al" aria-pressed="false">📏 Aligner</button>
        <button type="button" data-p="hi" aria-pressed="false">🔠 Hiérarchiser</button>
        <button type="button" data-p="pr" aria-pressed="false">🧲 Rapprocher</button>
        <button type="button" data-p="re" aria-pressed="false">🔁 Répéter</button>
      </div>
      <div class="affiche" id="affiche">
        <svg class="a-goutte" viewBox="0 0 100 130" aria-hidden="true"><path d="M50 4 C 30 40, 8 62, 8 86 a42 42 0 0 0 84 0 C 92 62, 70 40, 50 4 Z" fill="#25AAE2"/><path d="M28 86 a22 22 0 0 0 22 22" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>
        <h4>Économise l'eau</h4>
        <p class="a-sous">3 gestes simples, chaque jour</p>
        <ul>
          <li><i class="ic"></i><span>Ferme le robinet en te brossant les dents</span></li>
          <li><i class="ic"></i><span>Prends une douche courte plutôt qu'un bain</span></li>
          <li><i class="ic"></i><span>Signale les fuites d'eau à un adulte</span></li>
        </ul>
        <p class="a-source">Club Environnement du collège</p>
      </div>
      <p class="repare-msg" id="repare-msg" aria-live="polite"></p>
    </div>

    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Équilibre|Alignement|Hiérarchie|Proximité|Répétition" data-explication="Chaque principe règle un problème différent : ensemble, ils rendent l'affiche claire.">
      <p class="q">2. Quel principe est utilisé ?</p>
      <ol>
        <li data-reponse="Hiérarchie">Le titre est écrit plus gros et plus gras que le reste.</li>
        <li data-reponse="Proximité">Chaque pictogramme est collé à son texte.</li>
        <li data-reponse="Alignement">Tous les textes commencent sur la même ligne invisible à gauche.</li>
        <li data-reponse="Répétition">Toutes les icônes ont la même forme et la même couleur.</li>
        <li data-reponse="Équilibre">Les grands éléments ne sont pas tous du même côté de l'affiche.</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Si tout a la même taille, rien ne ressort : il faut une hiérarchie.">
      <p class="q">3. Sur l'affiche de Léa, le titre, le texte et la source ont tous la même taille. Quel principe manque ?</p>
      <div class="choix">
        <button data-indice="Le problème n'est pas la place des éléments, mais leur importance.">L'alignement</button>
        <button data-ok>La hiérarchie</button>
        <button data-indice="Répéter la même taille partout, c'est justement le problème ici !">La répétition</button>
      </div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="vrai" data-explication="La symétrie donne une impression de stabilité et de calme.">Une affiche symétrique donne une impression de calme.</li>
        <li data-reponse="faux" data-explication="Des pictogrammes tous différents cassent l'unité : on répète la même forme et la même couleur.">Pour être original, chaque pictogramme doit avoir une couleur différente.</li>
        <li data-reponse="vrai" data-explication="L'espace vide sépare les groupes et laisse respirer le message.">Laisser de l'espace vide entre les groupes d'informations aide à lire.</li>
        <li data-reponse="faux" data-explication="Placer les textes au hasard donne une impression de désordre, pas de dynamisme.">Placer les textes au hasard rend l'affiche plus dynamique.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">Le plan de mon affiche</h2>
    <div class="consigne">
      <ol>
        <li>Trace un cadre de 10 cm × 14 cm. Dessine le plan d'une affiche « Économise l'eau » avec <strong>des rectangles seulement</strong> : le titre, une image, trois conseils, la source.</li>
        <li><strong>Numérote</strong> les zones dans l'ordre où l'œil doit les lire : 1, 2, 3…</li>
        <li>Trace en pointillés tes <strong>lignes d'alignement</strong>.</li>
        <li>À côté du plan, écris quel principe tu as utilisé pour chaque choix (par exemple : « titre en haut et très grand → hiérarchie »).</li>
      </ol>
      <p><strong>Défi :</strong> dessine une deuxième version <strong>asymétrique</strong> qui reste équilibrée.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>La règle des tiers</strong> : partage ta page en 3 × 3 cases égales. Place l'élément le plus important sur une des 4 intersections des lignes plutôt qu'au centre : l'image devient plus vivante. Beaucoup d'appareils photo affichent cette grille.</p>
        <p><strong>La lecture en Z</strong> : sur une affiche, l'œil part en haut à gauche, file vers la droite, descend en diagonale puis repart vers la droite. Place le titre au début du Z et l'action à faire (« Agis ! ») à la fin.</p>
        <p><strong>La grille</strong> : les graphistes dessinent des colonnes invisibles avant de placer quoi que ce soit. Dans Canva, active les règles et les repères (menu Fichier) ; dans Word, utilise les tableaux sans bordure.</p>
        <p><strong>Le contraste de taille</strong> : un très grand chiffre à côté d'un petit texte attire l'œil immédiatement. C'est l'astuce préférée des infographies !</p>
      </div>
    </details>
  </section>
""" + bilan([
    "nommer et expliquer les 5 principes de composition ;",
    "repérer ce qui ne va pas dans une affiche mal composée ;",
    "placer le plus important en premier grâce à la hiérarchie ;",
    "dessiner le plan d'une affiche avec un ordre de lecture."], "le message est le même, c'est la place des éléments qui le rend clair.") + """
<script>
/* Répare l'affiche : chaque bouton applique un principe */
(function(){
  var aff = document.getElementById("affiche"), msg = document.getElementById("repare-msg");
  var btns = document.querySelectorAll(".interrupteurs button");
  function maj(){
    var n = aff.classList.length - 1;
    msg.textContent = n === 5 ? "🎉 Bravo ! Les 5 principes sont appliqués : l'affiche se lit en un coup d'œil." : n + " principe" + (n > 1 ? "s" : "") + " sur 5 appliqué" + (n > 1 ? "s" : "") + ".";
  }
  btns.forEach(function(b){
    b.addEventListener("click", function(){
      var on = b.getAttribute("aria-pressed") !== "true";
      b.setAttribute("aria-pressed", on);
      aff.classList.toggle(b.dataset.p, on);
      maj();
    });
  });
  maj();
})();
</script>"""

open(sys.argv[1], "w").write(page(4, "La composition", "La <span>composition</span>", "environ 1 h", contenu, "", style))
