import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.choix-outil{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}
.outil{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 16px;display:grid;gap:6px;align-content:start;border-top:5px solid #0E87B5}
.outil.word{border-top-color:#204394}
.outil h3{margin:0}
.outil .badge{display:inline-block;font-family:"Roboto Mono",monospace;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;border-radius:999px;padding:.1rem .6rem;color:#fff;background:#0E87B5;justify-self:start}
.outil.word .badge{background:#204394}
.tableau-wrap{overflow-x:auto}
table.compare{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
table.compare th,table.compare td{padding:10px 12px;text-align:left;border-bottom:1px solid #E6E9F0;vertical-align:top}
table.compare thead th{color:#fff;font-weight:600}
table.compare thead th:nth-child(1){background:#5B6275}
table.compare thead th:nth-child(2){background:#0E87B5}
table.compare thead th:nth-child(3){background:#204394}
table.compare td:first-child{font-weight:700}
kbd{font-family:"Roboto Mono",monospace;font-size:.8rem;background:#fff;border:1px solid #C9CFDB;border-bottom-width:2px;border-radius:5px;padding:1px 6px;white-space:nowrap}
.grille-demo{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px}
.grille-demo svg{width:100%;height:auto;display:block}
.defi{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px;display:grid;gap:8px}
.defi h3{margin:0}
.defi label{display:flex;gap:8px;align-items:flex-start}
"""

# Schéma : sans grille (flottant) / sur une grille alignée
demo = """<svg viewBox="0 0 640 250" role="img" aria-label="À gauche, des blocs posés au hasard sur la page ; à droite, les mêmes blocs alignés sur une grille de deux colonnes">
  <rect x="10" y="10" width="300" height="230" rx="8" fill="#F4F6FA" stroke="#C9CFDB"/>
  <rect x="36" y="26" width="150" height="26" rx="4" fill="#204394"/>
  <rect x="150" y="70" width="110" height="60" rx="4" fill="#0E87B5"/>
  <rect x="30" y="112" width="90" height="48" rx="4" fill="#E07B12"/>
  <rect x="96" y="180" width="170" height="38" rx="4" fill="#8A90A6"/>
  <text x="160" y="240" font-family="Roboto,sans-serif" font-size="12" font-weight="700" fill="#B83A33" text-anchor="middle" transform="translate(0,-4)">Sans grille</text>
  <rect x="330" y="10" width="300" height="230" rx="8" fill="#F4F6FA" stroke="#C9CFDB"/>
  <g stroke="#E07B12" stroke-width="1" stroke-dasharray="4 3" opacity=".8">
    <line x1="350" y1="20" x2="350" y2="230"/><line x1="480" y1="20" x2="480" y2="230"/><line x1="610" y1="20" x2="610" y2="230"/>
  </g>
  <rect x="350" y="26" width="260" height="26" rx="4" fill="#204394"/>
  <rect x="350" y="70" width="125" height="60" rx="4" fill="#0E87B5"/>
  <rect x="485" y="70" width="125" height="60" rx="4" fill="#E07B12"/>
  <rect x="350" y="148" width="260" height="38" rx="4" fill="#8A90A6"/>
  <text x="480" y="232" font-family="Roboto,sans-serif" font-size="12" font-weight="700" fill="#1E7F46" text-anchor="middle" transform="translate(0,-4)">Sur une grille (colonnes en pointillés)</text>
</svg>"""

def case(t): return f'<label><input type="checkbox"> <span>{t}</span></label>'

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Du matériel à l'affiche</h2>
    <p class="question" style="margin:0">Tu sais maintenant choisir une police, une palette, une composition, et préparer tes images. Il reste à <strong>tout assembler</strong> sur une même page. Deux outils font très bien ce travail :</p>
    <div class="choix-outil">
      <article class="outil">
        <span class="badge">En priorité</span>
        <h3>Canva</h3>
        <p>Un site de création, gratuit pour l'éducation. On glisse des éléments sur la page. Il propose des modèles, des icônes et des formes prêtes à l'emploi. C'est l'outil à essayer en premier.</p>
      </article>
      <article class="outil word">
        <span class="badge">En alternative</span>
        <h3>Word</h3>
        <p>Le traitement de texte que tu connais déjà. On peut très bien y faire une infographie avec des formes, des zones de texte et des icônes. Pratique si tu n'as pas accès à Canva.</p>
      </article>
    </div>
    <p>Les <strong>idées</strong> sont les mêmes dans les deux outils : un format, une grille, des blocs alignés et regroupés. Seuls les boutons changent. Ce chapitre est un <strong>atelier</strong> : lis, puis essaie dans l'outil de ton choix.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Les 6 réflexes de la mise en page</h2>
    <div class="cartes">
      <article class="carte"><h3><b>1</b> Choisir le format</h3><p>Avant de créer quoi que ce soit, décide du <strong>format</strong> : une affiche (A4 ou A3), ou une infographie longue et étroite pour l'écran. Changer de format après coup oblige souvent à tout replacer, alors choisis bien.</p></article>
      <article class="carte"><h3><b>2</b> Poser une grille</h3><p>Une <strong>grille</strong> partage la page en colonnes invisibles. Chaque bloc s'accroche à une colonne : c'est l'alignement du chapitre 4, mis en pratique.</p></article>
      <article class="carte"><h3><b>3</b> Ajouter des zones de texte</h3><p>Une zone de texte par information : titre, chiffre clé, explication, source. Tu y appliques tes polices et tes tailles du chapitre 2.</p></article>
      <article class="carte"><h3><b>4</b> Placer formes et icônes</h3><p>Les <strong>formes</strong> (rectangles, cercles) créent des zones de couleur. Les <strong>icônes</strong> remplacent des mots. Garde le même style partout (répétition !).</p></article>
      <article class="carte"><h3><b>5</b> Superposer, aligner, grouper</h3><p><strong>Superposer</strong> : mettre un élément devant ou derrière un autre. <strong>Aligner</strong> : mettre plusieurs éléments sur la même ligne. <strong>Grouper</strong> : les lier pour les déplacer ensemble.</p></article>
      <article class="carte"><h3><b>6</b> Exporter</h3><p>En <strong>PDF</strong> pour imprimer ou rendre le travail, en <strong>PNG</strong> pour l'utiliser comme image. Ne rends jamais le fichier de travail seul : exporte toujours.</p></article>
    </div>

    <h3>Une grille, ça change tout</h3>
    <div class="grille-demo">""" + demo + """</div>
    <p>Les deux pages contiennent les <strong>mêmes blocs</strong>. À droite, ils suivent des colonnes : la page paraît tout de suite plus sérieuse et plus claire.</p>

    <h3>Où est le bouton ?</h3>
    <p>La même action, dans les deux outils :</p>
    <div class="tableau-wrap">
      <table class="compare">
        <thead><tr><th>Action</th><th>Canva</th><th>Word</th></tr></thead>
        <tbody>
          <tr><td>Choisir le format</td><td>Créer un design › Infographie ou Affiche</td><td>Mise en page › Taille et Orientation</td></tr>
          <tr><td>Afficher la grille</td><td>Fichier › Paramètres › Afficher les règles et les repères</td><td>Affichage › cocher Quadrillage</td></tr>
          <tr><td>Zone de texte</td><td>Texte › Ajouter une zone de texte (ou touche <kbd>T</kbd>)</td><td>Insertion › Zone de texte</td></tr>
          <tr><td>Formes</td><td>Éléments › Formes (ou touche <kbd>R</kbd> pour un rectangle)</td><td>Insertion › Formes</td></tr>
          <tr><td>Icônes</td><td>Éléments › chercher « icône » ou un mot</td><td>Insertion › Icônes</td></tr>
          <tr><td>Superposer</td><td>Position › Avancer ou Reculer</td><td>Format de la forme › Avancer ou Reculer</td></tr>
          <tr><td>Aligner</td><td>Sélectionner plusieurs éléments, puis Position › Aligner</td><td>Sélectionner plusieurs formes, puis Format de la forme › Aligner</td></tr>
          <tr><td>Grouper</td><td><kbd>Ctrl</kbd>+<kbd>G</kbd></td><td>Format de la forme › Grouper</td></tr>
          <tr><td>Exporter</td><td>Partager › Télécharger › PDF ou PNG</td><td>Fichier › Exporter › Créer un document PDF</td></tr>
        </tbody>
      </table>
    </div>
    <p>Un conseil pour Word : pour poser une image n'importe où, clique dessus puis choisis Format de l'image › Habillage du texte › <strong>Devant le texte</strong>.</p>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 7 · Mise en page : Canva et Word</h3>
      <p>Les 6 réflexes : <strong>format</strong>, <strong>grille</strong>, <strong>zones de texte</strong>, <strong>formes et icônes</strong>, <strong>superposer / aligner / grouper</strong>, <strong>exporter</strong>.</p>
      <p>Canva (en priorité) ou Word (en alternative) : les idées sont les mêmes, seuls les boutons changent. J'exporte en <strong>PDF</strong> pour rendre ou imprimer, en <strong>PNG</strong> pour une image.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="ordre" data-explication="On choisit le format d'abord, puis on pose la structure (grille), le contenu, la mise en ordre, et on termine par l'export.">
      <p class="q">1. Remets dans l'ordre les étapes pour construire une infographie.</p>
      <ol>
        <li>Choisir le format de la page</li>
        <li>Afficher la grille et les repères</li>
        <li>Ajouter les zones de texte et les icônes</li>
        <li>Aligner et grouper les éléments</li>
        <li>Exporter en PDF</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Position › Aligner|Ctrl+G|Partager › Télécharger|Éléments › Formes|Texte › Zone de texte" data-explication="Dans Canva, presque tout se trouve dans les menus de gauche ou dans la barre du haut quand on sélectionne un élément.">
      <p class="q">2. Dans <strong>Canva</strong>, comment faire pour…</p>
      <ol>
        <li data-reponse="Position › Aligner">aligner trois blocs sur la même ligne</li>
        <li data-reponse="Ctrl+G">grouper plusieurs éléments</li>
        <li data-reponse="Partager › Télécharger">enregistrer l'affiche en PDF</li>
        <li data-reponse="Éléments › Formes">ajouter un rectangle de couleur</li>
        <li data-reponse="Texte › Zone de texte">écrire un titre</li>
      </ol>
    </div>

    <div class="exo" data-type="associer" data-options="Insertion › Icônes|Insertion › Zone de texte|Affichage › Quadrillage|Fichier › Exporter|Mise en page › Orientation" data-explication="Dans Word, c'est l'onglet Insertion qui contient tout ce qu'on ajoute à la page.">
      <p class="q">3. Dans <strong>Word</strong>, comment faire pour…</p>
      <ol>
        <li data-reponse="Insertion › Icônes">ajouter un pictogramme</li>
        <li data-reponse="Insertion › Zone de texte">écrire un titre n'importe où sur la page</li>
        <li data-reponse="Affichage › Quadrillage">voir la grille</li>
        <li data-reponse="Fichier › Exporter">créer un PDF</li>
        <li data-reponse="Mise en page › Orientation">passer la page en paysage</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Grouper lie les éléments : ils se déplacent et se redimensionnent comme un seul.">
      <p class="q">4. Tu as placé un pictogramme et son texte l'un à côté de l'autre. Comment les déplacer ensemble sans les décaler ?</p>
      <div class="choix">
        <button data-indice="Déplacer deux fois, c'est le meilleur moyen de les décaler.">Les déplacer l'un après l'autre</button>
        <button data-ok>Les grouper</button>
        <button data-indice="Les superposer les cache l'un derrière l'autre : ce n'est pas le but.">Les superposer</button>
      </div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">5. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="vrai" data-explication="Les deux outils savent faire des formes, des zones de texte et des icônes.">On peut faire une infographie dans Canva comme dans Word.</li>
        <li data-reponse="faux" data-explication="Les repères servent à travailler, ils n'apparaissent pas dans l'export.">Les repères de la grille apparaissent sur l'affiche exportée.</li>
        <li data-reponse="vrai" data-explication="Le PDF garde la mise en page identique sur tous les ordinateurs.">Le PDF est le meilleur format pour rendre un document final.</li>
        <li data-reponse="faux" data-explication="Il faut garder le même style d'icônes partout : c'est la répétition.">Chaque icône doit avoir un style différent pour être originale.</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Défis et fiche mémo" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Défis sur l'ordinateur et dans le cahier</p>
    <h2 id="t-cahier2">Ma première mise en page</h2>
    <p>Choisis <strong>Canva</strong> (conseillé) ou <strong>Word</strong>. Coche chaque étape réussie.</p>
    <div class="defi">
      <h3>Défi 1 · La page structurée</h3>
      """ + case("Crée un design au format <strong>Infographie</strong> (Canva) ou une page <strong>A4 portrait</strong> (Word).") + case("Affiche la grille ou les repères.") + case("Écris un titre, avec une police et une couleur choisies dans les chapitres 2 et 3.") + case("Ajoute <strong>trois zones de texte</strong> alignées sur la même colonne.") + """
    </div>
    <div class="defi">
      <h3>Défi 2 · Des icônes et des formes</h3>
      """ + case("Ajoute <strong>trois icônes</strong>, une par zone de texte, avec le même style et la même couleur.") + case("Mets un rectangle de couleur <strong>derrière</strong> le titre (Reculer / Avancer).") + case("Groupe chaque icône avec son texte.") + """
    </div>
    <div class="defi">
      <h3>Défi 3 · L'export</h3>
      """ + case("Exporte ta page en <strong>PDF</strong>.") + case("Exporte-la aussi en <strong>PNG</strong> (Canva) ou enregistre la forme comme image (Word : clic droit › Enregistrer en tant qu'image).") + case("Ouvre le PDF : la mise en page est-elle identique ?") + """
    </div>
    <div class="consigne">
      <p><strong>Dans le cahier : ma fiche mémo.</strong> Recopie le tableau « Où est le bouton ? » pour <strong>l'outil que tu as choisi</strong>. Ajoute une colonne « Ma remarque » et note ce qui t'a surpris ou ce qui n'était pas facile à trouver.</p>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Les modèles Canva</strong> : Canva propose des modèles d'infographies tout prêts. Tu peux t'en inspirer pour voir comment les pros placent leurs blocs, mais change les couleurs, les polices et le texte : ton infographie doit être la tienne.</p>
        <p><strong>La palette de marque</strong> : dans Canva, tu peux enregistrer tes 3 couleurs et tes 2 polices. Tu les retrouves en un clic partout dans ton design. C'est la répétition appliquée !</p>
        <p><strong>SmartArt dans Word</strong> : Insertion › SmartArt crée en quelques clics des schémas (étapes, cycles, hiérarchies). Pratique pour une infographie en étapes.</p>
        <p><strong>Les droits d'auteur</strong> : une image trouvée sur internet n'est pas toujours libre. Utilise les éléments de Canva ou d'autres sources libres, et note toujours la source.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "choisir un format et poser une grille ;",
    "ajouter textes, formes et icônes ;",
    "superposer, aligner et grouper des éléments ;",
    "exporter en PDF ou en PNG."], "les idées sont les mêmes dans Canva et dans Word : une grille, des blocs alignés, un export propre.")

open(sys.argv[1], "w").write(page(7, "Atelier Canva et Word", "Atelier <span>Canva et Word</span>", "environ 1 h 30", contenu, "", style))
