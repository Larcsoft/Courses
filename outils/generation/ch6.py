import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan

style = """
.interface{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px}
.interface svg{width:100%;height:auto;display:block}
.gestes{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.geste{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 16px;display:grid;gap:6px;align-content:start;border-top:5px solid var(--accent)}
.geste:nth-child(3n+2){border-top-color:#0E87B5}.geste:nth-child(3n){border-top-color:#F2B705}
.geste h3{margin:0;display:flex;gap:8px;align-items:center}
.geste .chemin{font-family:"Roboto Mono",monospace;font-size:.85rem;background:#F4F6FA;border-radius:8px;padding:6px 8px}
kbd{font-family:"Roboto Mono",monospace;font-size:.8rem;background:#fff;border:1px solid #C9CFDB;border-bottom-width:2px;border-radius:5px;padding:1px 6px;white-space:nowrap}
.defi{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 18px;display:grid;gap:8px}
.defi h3{margin:0}
.defi label{display:flex;gap:8px;align-items:flex-start}
"""

def geste(ico, titre, chemin, texte):
    return f'''      <article class="geste">
        <h3><span>{ico}</span> {titre}</h3>
        <p class="chemin">{chemin}</p>
        <p>{texte}</p>
      </article>'''

gestes = "\n".join([
    geste("✂️", "Recadrer", "Sélection rectangulaire, puis Image › Recadrer selon la sélection · <kbd>Ctrl</kbd>+<kbd>Maj</kbd>+<kbd>X</kbd>",
          "On garde seulement la partie utile de la photo. Recadrer, c'est déjà composer : pense à la hiérarchie et à l'équilibre."),
    geste("📐", "Redimensionner", "Image › Redimensionner · <kbd>Ctrl</kbd>+<kbd>R</kbd>",
          "On change la taille en pixels. Coche « Conserver les proportions » pour ne pas déformer l'image. Réduire, oui ; agrandir beaucoup, non (l'image devient floue)."),
    geste("🗂️", "Les calques", "Calques › Ajouter un nouveau calque · <kbd>Ctrl</kbd>+<kbd>Maj</kbd>+<kbd>N</kbd>",
          "Les calques sont des feuilles transparentes posées les unes sur les autres. On travaille sur un calque sans abîmer les autres. La fenêtre Calques s'ouvre avec <kbd>F7</kbd>."),
    geste("🪄", "Détourer", "Outil Baguette magique, clic sur le fond, puis <kbd>Suppr</kbd>",
          "On enlève le fond autour d'un objet. Le damier gris et blanc qui apparaît signifie « transparent ». Règle la <strong>tolérance</strong> si la baguette prend trop ou pas assez."),
    geste("🔤", "Ajouter du texte", "Outil Texte · <kbd>T</kbd>",
          "Choisis la police, la taille et la couleur <strong>avant</strong> de taper. Mets le texte sur un calque à part : tu pourras le déplacer sans toucher à l'image."),
    geste("💾", "Enregistrer", "Fichier › Enregistrer sous · <kbd>Ctrl</kbd>+<kbd>Maj</kbd>+<kbd>S</kbd>",
          "<strong>.pdn</strong> garde les calques pour continuer plus tard. <strong>.png</strong> garde la transparence pour Canva ou Word. <strong>.jpg</strong> pour une photo sans transparence."),
])

interface = """<svg viewBox="0 0 640 360" role="img" aria-label="Schéma de la fenêtre de Paint.net : menus en haut, barre d'outils dessous, outils à gauche, zone de dessin au centre, fenêtres Calques et Historique à droite">
  <rect width="640" height="360" rx="10" fill="#F4F6FA"/>
  <rect x="10" y="10" width="620" height="26" rx="5" fill="#204394"/>
  <text x="20" y="28" fill="#fff" font-family="Roboto,sans-serif" font-size="12">Fichier   Édition   Affichage   Image   Calques   Réglages   Effets</text>
  <rect x="10" y="42" width="620" height="22" rx="5" fill="#D9E2F2"/>
  <text x="20" y="57" fill="#1B1F2E" font-family="Roboto,sans-serif" font-size="11">Barre d'outils : options de l'outil choisi (taille, tolérance, police…)</text>
  <rect x="10" y="72" width="54" height="278" rx="6" fill="#fff" stroke="#C9CFDB"/>
  <g fill="#0E87B5">""" + "".join(f'<rect x="{18+(i%2)*22}" y="{82+(i//2)*22}" width="16" height="16" rx="3"/>' for i in range(16)) + """</g>
  <rect x="74" y="72" width="390" height="278" rx="6" fill="#fff" stroke="#C9CFDB"/>
  <g opacity=".5"><rect x="84" y="82" width="370" height="258" fill="url(#damier)"/></g>
  <defs><pattern id="damier" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#E3E6EC"/><rect x="8" y="8" width="8" height="8" fill="#E3E6EC"/></pattern></defs>
  <rect x="474" y="72" width="156" height="150" rx="6" fill="#fff" stroke="#C9CFDB"/>
  <rect x="482" y="98" width="140" height="26" rx="4" fill="#FDEBD6"/><rect x="482" y="128" width="140" height="26" rx="4" fill="#F4F6FA"/><rect x="482" y="158" width="140" height="26" rx="4" fill="#F4F6FA"/>
  <rect x="474" y="230" width="156" height="120" rx="6" fill="#fff" stroke="#C9CFDB"/>
  <g font-family="Roboto,sans-serif" font-weight="700" fill="#1B1F2E">
    <text x="37" y="345" font-size="11" text-anchor="middle">Outils</text>
    <text x="269" y="215" font-size="16" text-anchor="middle">Zone de dessin</text>
    <text x="269" y="235" font-size="11" font-weight="400" text-anchor="middle">(le damier = transparent)</text>
    <text x="552" y="90" font-size="12" text-anchor="middle">Calques (F7)</text>
    <text x="552" y="250" font-size="12" text-anchor="middle">Historique (F8)</text>
  </g>
  <text x="552" y="296" font-family="Roboto,sans-serif" font-size="10.5" fill="#5B6275" text-anchor="middle">pour revenir en arrière,</text>
  <text x="552" y="311" font-family="Roboto,sans-serif" font-size="10.5" fill="#5B6275" text-anchor="middle">comme Ctrl+Z</text>
</svg>"""

def case(t): return f'<label><input type="checkbox"> <span>{t}</span></label>'

contenu = """
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Ton atelier de retouche</h2>
    <p class="question" style="margin:0"><strong>Paint.net</strong> est un logiciel gratuit pour Windows. Il travaille sur des <strong>images matricielles</strong>, faites de pixels (souviens-toi du chapitre 5). Dans ton projet, tu t'en serviras pour préparer tes images : les recadrer, les alléger, enlever leur fond, avant de les poser dans ton infographie avec Canva ou Word.</p>
    <p>Aujourd'hui, c'est un <strong>atelier</strong> : tu lis un geste, puis tu l'essaies tout de suite dans Paint.net. Garde ton cahier ouvert pour noter tes réglages.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">La fenêtre de Paint.net</h2>
    <div class="interface">""" + interface + """</div>
    <p>Une règle d'or : <kbd>Ctrl</kbd>+<kbd>Z</kbd> annule la dernière action. Tu peux donc tout essayer sans crainte.</p>
    <h3>Les 6 gestes à connaître</h3>
    <div class="gestes">
""" + gestes + """
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-cahier">Chapitre 6 · Atelier Paint.net</h3>
      <p>Paint.net retouche les images <strong>matricielles</strong>. Les gestes clés : <strong>recadrer</strong> (Ctrl+Maj+X), <strong>redimensionner</strong> (Ctrl+R), travailler en <strong>calques</strong>, <strong>détourer</strong> avec la baguette magique, ajouter du <strong>texte</strong>.</p>
      <p>J'enregistre en <strong>.pdn</strong> pour garder les calques, en <strong>.png</strong> pour garder la transparence, en <strong>.jpg</strong> pour une photo. <strong>Ctrl+Z</strong> annule.</p>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">Quel outil ?</h2>
    <p><span class="score"></span></p>

    <div class="exo" data-type="associer" data-options="Sélection rectangulaire|Baguette magique|Texte|Pot de peinture|Pipette" data-explication="Chaque outil a son métier : c'est le réflexe à acquérir.">
      <p class="q">1. Quel outil utiliser pour…</p>
      <ol>
        <li data-reponse="Baguette magique">sélectionner d'un clic tout le fond blanc derrière un objet</li>
        <li data-reponse="Sélection rectangulaire">choisir la zone à garder avant de recadrer</li>
        <li data-reponse="Texte">écrire le titre « Sauvons l'eau »</li>
        <li data-reponse="Pot de peinture">remplir une grande zone d'une seule couleur</li>
        <li data-reponse="Pipette">récupérer exactement la couleur d'une partie de l'image</li>
      </ol>
    </div>

    <div class="exo" data-type="ordre" data-explication="Ouvrir, détourer, recadrer au plus près, puis enregistrer en PNG pour garder la transparence.">
      <p class="q">2. Remets dans l'ordre les étapes pour obtenir un pictogramme sans fond, prêt pour Canva.</p>
      <ol>
        <li>Ouvrir l'image dans Paint.net</li>
        <li>Cliquer sur le fond avec la baguette magique</li>
        <li>Appuyer sur Suppr pour effacer le fond</li>
        <li>Recadrer au plus près du pictogramme</li>
        <li>Enregistrer sous… au format PNG</li>
      </ol>
    </div>

    <div class="exo" data-type="qcm" data-explication="Le format .pdn est celui de Paint.net : il garde tous les calques séparés.">
      <p class="q">3. Ton travail n'est pas fini et tu veux garder tes calques pour la prochaine séance. Quel format choisir ?</p>
      <div class="choix">
        <button data-indice="Le JPG fusionne tous les calques en une seule image, et il perd la transparence.">.jpg</button>
        <button data-indice="Le PNG garde la transparence, mais il fusionne les calques.">.png</button>
        <button data-ok>.pdn</button>
      </div>
    </div>

    <div class="exo" data-type="vraifaux">
      <p class="q">4. Vrai ou faux ?</p>
      <ol>
        <li data-reponse="vrai" data-explication="Le damier signifie qu'il n'y a rien : c'est transparent.">Dans Paint.net, le damier gris et blanc représente la transparence.</li>
        <li data-reponse="faux" data-explication="Agrandir n'invente pas de pixels : l'image devient floue.">Redimensionner une petite image en très grand la rend plus nette.</li>
        <li data-reponse="vrai" data-explication="Ctrl+Z annule ; la fenêtre Historique permet de revenir plusieurs étapes en arrière.">On peut annuler une erreur avec Ctrl+Z.</li>
        <li data-reponse="faux" data-explication="Sans « Conserver les proportions », l'image est écrasée ou étirée.">Pour redimensionner, il faut décocher « Conserver les proportions ».</li>
      </ol>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Défis Paint.net" class="bloc" aria-labelledby="t-cahier2">
    <p class="etiquette"><i>📓</i> Défis sur l'ordinateur et dans le cahier</p>
    <h2 id="t-cahier2">Trois défis guidés</h2>
    <p>Fais les défis dans l'ordre dans Paint.net. Coche chaque étape réussie. Dans ton cahier, <strong>note tes réglages</strong> : taille en pixels, tolérance de la baguette, police et taille du texte, format d'enregistrement.</p>
    <div class="defi">
      <h3>Défi 1 · La vignette carrée</h3>
      """ + case("Ouvre une photo de ton choix (paysage, objet, animal).") + case("Sélectionne un carré autour du sujet (maintiens <kbd>Maj</kbd> pour un carré parfait) et recadre.") + case("Redimensionne à <strong>1080 × 1080 pixels</strong>, proportions conservées.") + case("Enregistre en <strong>.jpg</strong>. Note le poids du fichier avant et après.") + """
    </div>
    <div class="defi">
      <h3>Défi 2 · Le pictogramme sans fond</h3>
      """ + case("Ouvre une image d'un objet simple sur fond uni.") + case("Avec la baguette magique, sélectionne le fond. Essaie une tolérance de 20 %, puis de 50 % : qu'est-ce qui change ?") + case("Supprime le fond : le damier apparaît.") + case("Enregistre en <strong>.png</strong>.") + """
    </div>
    <div class="defi">
      <h3>Défi 3 · Une image, une émotion</h3>
      """ + case("Ouvre la vignette du défi 1 et ajoute un <strong>nouveau calque</strong>.") + case("Sur ce calque, écris un mot qui exprime une émotion (joie, peur, calme…), avec une police et une couleur qui vont avec (chapitres 2 et 3).") + case("Enregistre en <strong>.pdn</strong> (pour garder les calques) <strong>et</strong> en <strong>.png</strong> (pour l'utiliser ailleurs).") + """
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc">
    <details class="loin">
      <summary><span>🚀</span> Pour aller plus loin</summary>
      <div class="dedans">
        <p><strong>Les effets</strong> : le menu Effets propose du flou, des effets artistiques (crayon, peinture à l'huile), des distorsions… Essaie Effets › Flou › Flou gaussien sur un fond pour faire ressortir le sujet.</p>
        <p><strong>La transparence d'un calque</strong> : double-clique sur un calque pour ouvrir ses propriétés. Baisse l'<strong>opacité</strong> pour qu'il devienne à moitié transparent : idéal pour un texte posé sur une photo.</p>
        <p><strong>Les réglages</strong> : le menu Réglages change la luminosité, le contraste ou les couleurs. Réglages › Noir et blanc, puis un seul élément gardé en couleur : un effet très fort pour attirer l'œil.</p>
        <p><strong>Les modes de fusion</strong> : dans les propriétés d'un calque, essaie « Produit » ou « Écran » pour mélanger deux images de façon surprenante.</p>
      </div>
    </details>
  </section>
""" + bilan([
    "recadrer et redimensionner une image sans la déformer ;",
    "travailler avec des calques ;",
    "détourer un objet avec la baguette magique ;",
    "enregistrer au bon format : .pdn, .png ou .jpg."], "je prépare mes images dans Paint.net, puis je les assemble dans Canva ou Word.")

open(sys.argv[1], "w").write(page(6, "Atelier Paint.net", "Atelier <span>Paint.net</span>", "environ 1 h 30", contenu, "", style))
