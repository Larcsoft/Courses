import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.exemple{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px;max-width:460px;margin:0 auto}
.exemple svg{width:100%;height:auto;display:block}
.types svg{width:100%;height:auto;border-radius:8px;background:var(--paper)}
.parties{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0;padding:0;list-style:none}
.parties li{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;display:grid;grid-template-columns:2rem 1fr;gap:10px;align-items:start}
.parties b.n{width:2rem;height:2rem;border-radius:50%;background:#E07B12;color:#fff;display:grid;place-items:center}
.parties strong{display:block}
.emotions{display:flex;flex-wrap:wrap;gap:10px}
.emotions span{border-radius:999px;padding:.35rem 1rem;color:#fff;font-weight:700}
.grille-analyse{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
.grille-analyse th,.grille-analyse td{padding:10px 12px;border-bottom:1px solid #E6E9F0;text-align:left;vertical-align:top}
.grille-analyse th{background:#204394;color:#fff;font-weight:600}
.grille-analyse td:first-child{font-weight:700;width:36%}
.tableau-wrap{overflow-x:auto}
.deux-barres{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}
"""

# Exemple annoté : infographie « eau »
exemple = """<svg viewBox="0 0 320 440" role="img" aria-label="Exemple d'infographie sur l'eau : un titre en haut, un grand chiffre, trois pictogrammes de gestes et une source en bas, avec quatre repères numérotés">
  <rect width="320" height="440" rx="10" fill="#E3F2FA"/>
  <g font-family="Roboto,sans-serif">
    <text x="24" y="52" font-size="28" font-weight="800" fill="#204394">Sauvons l'eau !</text>
    <rect x="24" y="62" width="60" height="4" fill="#E07B12"/>
    <text x="24" y="136" font-size="62" font-weight="800" fill="#0E87B5">1 sur 4</text>
    <text x="24" y="160" font-size="14" fill="#1B1F2E">n'a pas d'eau potable chez soi</text>
    <g transform="translate(24 195)">
      <circle cx="22" cy="22" r="22" fill="#0E87B5"/><path d="M22 8 C16 18 12 22 12 28 a10 10 0 0 0 20 0 C32 22 28 18 22 8Z" fill="#fff"/>
      <text x="56" y="20" font-size="14" font-weight="700" fill="#1B1F2E">Ferme le robinet</text><text x="56" y="38" font-size="12" fill="#5B6275">en te brossant les dents</text>
    </g>
    <g transform="translate(24 255)">
      <circle cx="22" cy="22" r="22" fill="#0E87B5"/><rect x="12" y="12" width="20" height="20" rx="3" fill="#fff"/><rect x="16" y="16" width="12" height="4" fill="#0E87B5"/>
      <text x="56" y="20" font-size="14" font-weight="700" fill="#1B1F2E">Douche courte</text><text x="56" y="38" font-size="12" fill="#5B6275">5 minutes suffisent</text>
    </g>
    <g transform="translate(24 315)">
      <circle cx="22" cy="22" r="22" fill="#0E87B5"/><circle cx="22" cy="22" r="10" fill="none" stroke="#fff" stroke-width="4"/><rect x="20" y="8" width="4" height="28" fill="#fff"/>
      <text x="56" y="20" font-size="14" font-weight="700" fill="#1B1F2E">Répare les fuites</text><text x="56" y="38" font-size="12" fill="#5B6275">une goutte, des litres perdus</text>
    </g>
    <text x="24" y="418" font-size="10" fill="#5B6275">Source : OMS / UNICEF, 2023 (chiffres arrondis)</text>
  </g>
  <g font-family="Roboto,sans-serif" font-weight="700" font-size="13" text-anchor="middle" fill="#fff">
    <circle cx="296" cy="40" r="13" fill="#E07B12"/><text x="296" y="45">1</text>
    <circle cx="296" cy="108" r="13" fill="#E07B12"/><text x="296" y="113">2</text>
    <circle cx="296" cy="236" r="13" fill="#E07B12"/><text x="296" y="241">3</text>
    <circle cx="296" cy="414" r="13" fill="#E07B12"/><text x="296" y="419">4</text>
  </g>
</svg>"""

def type_carte(n, titre, svg, texte, ex):
    return f'''      <article class="carte">
        <h3><b>{n}</b> {titre}</h3>
        {svg}
        <p>{texte}</p>
        <p class="emo">Exemple : <strong>{ex}</strong></p>
      </article>'''

t_chiffres = type_carte(1, "Les chiffres clés",
    '<svg viewBox="0 0 240 90" aria-hidden="true"><text x="12" y="62" font-family="Roboto,sans-serif" font-weight="800" font-size="46" fill="#0E87B5">70 %</text><text x="118" y="42" font-family="Roboto,sans-serif" font-size="12" fill="#1B1F2E">de la planète</text><text x="118" y="60" font-family="Roboto,sans-serif" font-size="12" fill="#1B1F2E">est couverte d\'eau</text></svg>',
    "Un ou deux très grands chiffres, accompagnés d'une phrase courte.", "« 1 personne sur 4 »")
t_etapes = type_carte(2, "Les étapes",
    '<svg viewBox="0 0 240 90" aria-hidden="true"><g fill="#0E87B5"><circle cx="40" cy="45" r="18"/><circle cx="120" cy="45" r="18"/><circle cx="200" cy="45" r="18"/></g><g stroke="#E07B12" stroke-width="3"><line x1="60" y1="45" x2="100" y2="45"/><line x1="140" y1="45" x2="180" y2="45"/></g><g font-family="Roboto,sans-serif" font-weight="700" font-size="16" fill="#fff" text-anchor="middle"><text x="40" y="51">1</text><text x="120" y="51">2</text><text x="200" y="51">3</text></g></svg>',
    "Une suite numérotée d'actions à faire dans l'ordre.", "comment trier ses déchets")
t_compar = type_carte(3, "La comparaison",
    '<svg viewBox="0 0 240 90" aria-hidden="true"><rect x="40" y="20" width="60" height="60" fill="#0E87B5"/><rect x="140" y="50" width="60" height="30" fill="#E07B12"/><g font-family="Roboto,sans-serif" font-size="12" font-weight="700" fill="#1B1F2E" text-anchor="middle"><text x="70" y="15">avant</text><text x="170" y="45">après</text></g></svg>',
    "Deux choses côte à côte pour voir la différence.", "un bain contre une douche")
t_chrono = type_carte(4, "La chronologie",
    '<svg viewBox="0 0 240 90" aria-hidden="true"><line x1="20" y1="45" x2="220" y2="45" stroke="#1B1F2E" stroke-width="3"/><g fill="#E07B12"><circle cx="40" cy="45" r="8"/><circle cx="110" cy="45" r="8"/><circle cx="190" cy="45" r="8"/></g><g font-family="Roboto,sans-serif" font-size="11" fill="#1B1F2E" text-anchor="middle"><text x="40" y="72">1990</text><text x="110" y="72">2005</text><text x="190" y="72">2025</text></g></svg>',
    "Des événements rangés dans l'ordre du temps.", "l'histoire de l'énergie solaire")
t_carte = type_carte(5, "La carte",
    '<svg viewBox="0 0 240 90" aria-hidden="true"><path d="M30 60 C20 30 60 10 100 20 C130 5 180 15 200 40 C215 60 170 80 130 75 C90 85 45 80 30 60Z" fill="#9FD3E8"/><g fill="#E07B12"><circle cx="80" cy="42" r="6"/><circle cx="130" cy="38" r="6"/><circle cx="165" cy="55" r="6"/></g></svg>',
    "Un lieu avec des repères ou des couleurs qui montrent où se passe quelque chose.", "où manque l'eau potable")

def case(t): return f'<label><input type="checkbox"> <span>{t}</span></label>'

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Un tableau de chiffres… ou une infographie ?</h2>
    <p class="question" style="margin:0">Imagine un paragraphe de dix lignes qui dit : « Une personne sur quatre n'a pas d'eau potable à la maison. Pour économiser l'eau, il faut fermer le robinet, prendre des douches courtes et réparer les fuites. » Tu le lirais en entier, toi ?</p>
    <p>Maintenant regarde la même information dans l'exemple de la partie suivante. En <strong>cinq secondes</strong>, tu as compris le problème, les trois gestes à faire et d'où vient l'information. C'est le pouvoir d'une <strong>infographie</strong>.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Qu'est-ce qu'une infographie ?</h2>
    <p>Une <strong>infographie</strong> explique une information avec des <strong>images</strong> (dessins, pictogrammes, graphiques), des <strong>chiffres</strong> et très <strong>peu de texte</strong>. Son but : faire comprendre quelque chose vite et donner envie de réagir.</p>

    <h3>Les 4 parties d'une infographie</h3>
    <div class="exemple">""" + exemple + """</div>
    <ol class="parties">
      <li><b class="n">1</b><span><strong>Le titre</strong>Court et clair : il dit de quoi on parle.</span></li>
      <li><b class="n">2</b><span><strong>La donnée clé</strong>Le chiffre ou le fait le plus important, en grand.</span></li>
      <li><b class="n">3</b><span><strong>Les visuels et pictogrammes</strong>Des images qui remplacent des mots et guident l'œil.</span></li>
      <li><b class="n">4</b><span><strong>La source</strong>D'où vient l'information : elle prouve que c'est vrai.</span></li>
    </ol>

    <h3>Les 5 grands types</h3>
    <div class="cartes types">
""" + "\n".join([t_chiffres, t_etapes, t_compar, t_chrono, t_carte]) + """
    </div>

    <h3>L'émotion visée</h3>
    <p>Comme une affiche, une infographie veut faire <strong>ressentir</strong> quelque chose pour donner envie d'agir. Tu choisis l'émotion avant de choisir les couleurs et les images :</p>
    <div class="emotions">
      <span style="background:#7B4BB0">😟 L'inquiétude : « il faut réagir »</span>
      <span style="background:#2E8B57">🌱 L'espoir : « on peut y arriver »</span>
      <span style="background:#E07B12">💪 L'envie d'agir : « moi aussi je peux »</span>
    </div>
    <p>Dans ton projet, tu choisiras <strong>une seule</strong> émotion et tu t'en serviras pour décider de tes couleurs, de tes polices et de tes images.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 8 · Qu'est-ce qu'une infographie ?</h3>
      <p>Une <strong>infographie</strong> explique une information avec des images, des chiffres et peu de texte.</p>
      <p>Ses 4 parties : <strong>titre</strong>, <strong>donnée clé</strong>, <strong>visuels et pictogrammes</strong>, <strong>source</strong>.</p>
      <p>Ses 5 types : <strong>chiffres</strong>, <strong>étapes</strong>, <strong>comparaison</strong>, <strong>chronologie</strong>, <strong>carte</strong>. On choisit une <strong>émotion</strong> : inquiétude, espoir ou envie d'agir.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Titre|Donnée clé|Pictogrammes|Source" data-explication="Regarde l'exemple de la partie « L'essentiel » : les repères orange 1, 2, 3 et 4 montrent les parties.">
      <p class="q">1. Dans l'exemple « Sauvons l'eau ! », comment s'appelle chaque partie ?</p>
      <ol>
        <li data-reponse="Titre">« Sauvons l'eau ! » (repère 1)</li>
        <li data-reponse="Donnée clé">« 1 sur 4 » en très gros (repère 2)</li>
        <li data-reponse="Pictogrammes">les trois cercles bleus avec les dessins (repère 3)</li>
        <li data-reponse="Source">« OMS / UNICEF, 2023 » en bas (repère 4)</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Pour comparer deux choses côte à côte, on choisit une infographie de comparaison.">
      <p class="q">2. Tu veux montrer la différence de consommation d'eau entre un bain et une douche. Quel type choisir ?</p>
      <div class="choix">
        <button data-indice="Une chronologie range des événements dans le temps : ce n'est pas le sujet ici.">La chronologie</button>
        <button data-ok>La comparaison</button>
        <button data-indice="Une carte montre des lieux : il n'y en a pas ici.">La carte</button>
      </div>
    </div>

    <div class="exo" data-type="associer" data-options="Chiffres clés|Étapes|Chronologie|Carte" data-explication="Le type dépend de ce que tu veux montrer : un chiffre, une marche à suivre, le temps ou un lieu.">
      <p class="q">3. Quel type d'infographie pour…</p>
      <ol>
        <li data-reponse="Étapes">expliquer comment trier ses déchets en 4 gestes</li>
        <li data-reponse="Chronologie">raconter l'histoire du téléphone de 1900 à aujourd'hui</li>
        <li data-reponse="Carte">montrer les pays où il pleut le moins</li>
        <li data-reponse="Chiffres clés">annoncer que 8 millions de tonnes de plastique finissent dans la mer chaque année</li>
      </ol>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Infographie ou pas ? Vrai ou faux ?</p>
      <ol>
        <li data-reponse="faux" data-explication="Une page de texte sans image n'est pas une infographie.">Une page entière de texte avec un titre est une infographie.</li>
        <li data-reponse="vrai" data-explication="Les pictogrammes remplacent des mots et guident l'œil.">Les pictogrammes aident à comprendre plus vite.</li>
        <li data-reponse="faux" data-explication="La source est obligatoire : sans elle, on ne peut pas vérifier que l'information est vraie.">On peut oublier la source si l'infographie est jolie.</li>
        <li data-reponse="vrai" data-explication="Le but est de faire comprendre vite et de donner envie de réagir.">Une infographie sert à faire comprendre vite et à donner envie d'agir.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice cahier" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier2">J'analyse une infographie</h2>
    <div class="consigne">
      <p>Ton enseignant te donne (ou tu trouves, avec un adulte) <strong>une infographie sur un défi mondial</strong>. Recopie la grille ci-dessous dans ton cahier et remplis-la.</p>
    </div>
    <div class="tableau-wrap">
      <table class="grille-analyse">
        <thead><tr><th>Question</th><th>Ma réponse</th></tr></thead>
        <tbody>
          <tr><td>Quel est le sujet ?</td><td>…</td></tr>
          <tr><td>Quel est son type ?</td><td>chiffres, étapes, comparaison, chronologie ou carte</td></tr>
          <tr><td>Quel est le titre ?</td><td>… Est-il court et clair ?</td></tr>
          <tr><td>Quelle est la donnée clé ?</td><td>…</td></tr>
          <tr><td>Quelles couleurs et combien ?</td><td>… (3 maximum ?)</td></tr>
          <tr><td>Quelle émotion ressens-tu ?</td><td>inquiétude, espoir, envie d'agir ou autre</td></tr>
          <tr><td>Y a-t-il une source ?</td><td>oui / non, laquelle ?</td></tr>
          <tr><td>Un point fort, un point à améliorer</td><td>…</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Les infographies trompeuses</strong> : on peut mentir avec un joli graphique. Regarde ces deux barres : elles montrent <em>exactement les mêmes chiffres</em> (96 et 100), mais pas du tout le même effet.</p>
        <div class="deux-barres">
          <svg viewBox="0 0 240 130" role="img" aria-label="Graphique à barres dont l'axe commence à zéro : les deux barres ont presque la même hauteur"><rect x="50" y="20" width="50" height="96" fill="#0E87B5"/><rect x="140" y="16" width="50" height="100" fill="#E07B12"/><line x1="20" y1="116" x2="220" y2="116" stroke="#1B1F2E"/><text x="75" y="130" font-size="11" text-anchor="middle" font-family="Roboto,sans-serif">96</text><text x="165" y="130" font-size="11" text-anchor="middle" font-family="Roboto,sans-serif">100</text></svg>
          <svg viewBox="0 0 240 130" role="img" aria-label="Même graphique dont l'axe commence à 95 : la deuxième barre paraît cinq fois plus haute"><rect x="50" y="100" width="50" height="16" fill="#0E87B5"/><rect x="140" y="16" width="50" height="100" fill="#E07B12"/><line x1="20" y1="116" x2="220" y2="116" stroke="#1B1F2E"/><text x="75" y="130" font-size="11" text-anchor="middle" font-family="Roboto,sans-serif">96</text><text x="165" y="130" font-size="11" text-anchor="middle" font-family="Roboto,sans-serif">100</text></svg>
        </div>
        <p>À gauche, l'axe commence à <strong>zéro</strong> : les barres sont presque égales. À droite, l'axe commence à 95 : l'une paraît énorme ! Pour être honnête, un graphique à barres doit toujours commencer à zéro.</p>
        <p><strong>Autres pièges</strong> : des chiffres sans source, des couleurs qui font peur sans raison, des images trop grosses qui exagèrent. Pose-toi toujours la question : « Qui a fait cette infographie, et pourquoi ? »</p>
      </div>
    </details>
  </section>
""" + bilan([
    "dire ce qu'est une infographie ;",
    "nommer ses 4 parties : titre, donnée clé, visuels, source ;",
    "reconnaître les 5 types d'infographie ;",
    "choisir l'émotion que je veux faire ressentir."], "une infographie dit l'essentiel avec des images, des chiffres et une source, pour donner envie d'agir.")

open(sys.argv[1], "w").write(page(8, "Qu'est-ce qu'une infographie ?", "Qu'est-ce qu'une <span>infographie</span> ?", "environ 1 h", contenu, "", style))
