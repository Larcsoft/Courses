"""Chapitre 1 · Comment marche un site web.  Depuis fr/pei2/sites-web : python3 ../../../outils/generation/pei2/ch1.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gabarit import page, bilan, code, ecrire

SCHEMA = '''<svg viewBox="0 0 760 200" role="img" aria-label="Ton ordinateur demande la page au serveur par Internet, le serveur la renvoie, le navigateur l'affiche">
  <defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#25AAE2"/></marker></defs>
  <rect x="20" y="40" width="170" height="110" rx="12" fill="#fff" stroke="#204394" stroke-width="3"/>
  <rect x="34" y="54" width="142" height="70" rx="6" fill="#E2F2F8"/>
  <rect x="44" y="64" width="80" height="10" rx="3" fill="#204394"/><rect x="44" y="82" width="120" height="7" rx="3" fill="#9AA3B8"/><rect x="44" y="96" width="100" height="7" rx="3" fill="#9AA3B8"/>
  <text x="105" y="142" text-anchor="middle" font-size="15" font-weight="700" fill="#1B1F2E">Ton navigateur</text>
  <ellipse cx="380" cy="95" rx="95" ry="52" fill="#FDF3D3"/>
  <text x="380" y="100" text-anchor="middle" font-size="18" font-weight="700" fill="#7A5A00">🌍 Internet</text>
  <rect x="570" y="30" width="170" height="130" rx="12" fill="#204394"/>
  <rect x="590" y="50" width="130" height="18" rx="4" fill="#2E56AD"/><rect x="590" y="76" width="130" height="18" rx="4" fill="#2E56AD"/><rect x="590" y="102" width="130" height="18" rx="4" fill="#2E56AD"/>
  <circle cx="705" cy="59" r="4" fill="#25AAE2"/><circle cx="705" cy="85" r="4" fill="#25AAE2"/><circle cx="705" cy="111" r="4" fill="#25AAE2"/>
  <text x="655" y="148" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">Le serveur</text>
  <path d="M195 70 C 260 40, 300 40, 300 60" fill="none" stroke="#25AAE2" stroke-width="3" marker-end="url(#f)"/>
  <path d="M460 60 C 500 40, 530 45, 565 60" fill="none" stroke="#25AAE2" stroke-width="3" marker-end="url(#f)"/>
  <path d="M565 130 C 530 150, 500 150, 462 130" fill="none" stroke="#25AAE2" stroke-width="3" marker-end="url(#f)"/>
  <path d="M300 130 C 280 150, 240 150, 195 125" fill="none" stroke="#25AAE2" stroke-width="3" marker-end="url(#f)"/>
  <text x="250" y="30" text-anchor="middle" font-size="13" fill="#0B6E99">1. « Je veux cette page »</text>
  <text x="500" y="185" text-anchor="middle" font-size="13" fill="#0E6F94">2. « Voici le fichier HTML »</text>
</svg>'''

contenu = f'''
  <section id="commencer" data-menu="Pour commencer" class="bloc" aria-labelledby="t-accroche">
    <p class="etiquette"><i>💬</i> Pour commencer</p>
    <h2 id="t-accroche">Que se passe-t-il quand tu ouvres un site ?</h2>
    <p class="lead">Tu tapes une adresse, et en une seconde une page apparaît. Pourtant, cette page n'était pas sur ton ordinateur ! Elle a fait un voyage.</p>
  </section>

  <section id="essentiel" data-menu="L'essentiel" class="bloc" aria-labelledby="t-essentiel">
    <p class="etiquette"><i>💡</i> L'essentiel</p>
    <h2 id="t-essentiel">Le voyage d'une page web</h2>
    <div class="duo">
      <figure style="margin:0;background:#fff;border-radius:var(--r);box-shadow:var(--ombre);padding:14px">{SCHEMA}</figure>
      <ol class="prose" style="display:grid;gap:8px;margin:0;padding-left:1.3em">
        <li>Ton <strong>navigateur</strong> (Chrome, Edge, Firefox…) demande la page, grâce à son <strong>adresse</strong>.</li>
        <li>La demande passe par <strong>Internet</strong> jusqu'au <strong>serveur</strong> : un ordinateur allumé jour et nuit, qui garde les fichiers du site.</li>
        <li>Le serveur renvoie le <strong>fichier HTML</strong> de la page.</li>
        <li>Le navigateur lit ce fichier et <strong>dessine la page</strong> à l'écran.</li>
      </ol>
    </div>
  </section>

  <section id="html-css" data-menu="HTML et CSS" data-niveau="2" class="bloc" aria-labelledby="t-hc">
    <h3 id="t-hc" style="font-size:1.35rem">Deux langages : HTML et CSS</h3>
    <div class="ou-coller">
      <div><b>🧱 Le HTML = ce qu'il y a</b><span>Les titres, les textes, les images, les liens. Comme les <strong>murs et les pièces</strong> d'une maison.</span></div>
      <div><b>🎨 Le CSS = à quoi ça ressemble</b><span>Les couleurs, les tailles, la place des éléments. Comme la <strong>peinture et la décoration</strong>.</span></div>
    </div>
    <div class="demontage" style="grid-template-columns:repeat(2,minmax(0,1fr))">
      <div><h3>Sans CSS</h3><iframe data-auto="non" srcdoc="&lt;h1&gt;🎨 Le coin des dessinateurs&lt;/h1&gt;&lt;p&gt;Partager nos dessins.&lt;/p&gt;&lt;ul&gt;&lt;li&gt;Accueil&lt;/li&gt;&lt;li&gt;Ma passion&lt;/li&gt;&lt;/ul&gt;" title="Une page sans CSS" sandbox style="height:220px"></iframe><p>Le contenu est là, mais tout est noir sur blanc.</p></div>
      <div><h3>Avec CSS</h3><iframe data-apercu="en-tete menu" data-auto="non" title="La même page avec du CSS" style="height:220px"></iframe><p>Le même contenu, habillé.</p></div>
    </div>
  </section>

  <section id="plan" data-menu="Un site = des pages" data-niveau="2" class="bloc" aria-labelledby="t-plan">
    <h3 id="t-plan" style="font-size:1.35rem">Un site = plusieurs pages reliées par des liens</h3>
    <div class="duo">
      <div class="arbre" aria-label="Plan du site : Accueil, puis Ma passion, Nos règles et Messages">
        <span class="arbre-racine">🏠 Accueil</span>
        <div class="arbre-branches"><span>🎨 Ma passion</span><span>🤝 Nos règles</span><span>💛 Messages</span></div>
      </div>
      <div class="prose" style="display:grid;gap:10px">
        <p>Chaque page est <strong>un fichier HTML</strong>. Le <strong>menu</strong> contient des liens qui mènent d'une page à l'autre.</p>
        <p>Le dessin de toutes les pages et de leurs liens s'appelle le <strong>plan du site</strong> (ou arborescence). Voici celui que tu vas fabriquer : 4 pages.</p>
      </div>
    </div>
  </section>

  <section id="a-ecrire" data-menu="À écrire" class="bloc" aria-labelledby="t-ecrire">
    <p class="etiquette"><i>✏️</i> À écrire dans le cahier</p>
    <div class="cahier">
      <h3 id="t-ecrire">Comment marche un site web</h3>
      <ul>
        <li>Le <strong>navigateur</strong> demande la page au <strong>serveur</strong> par Internet, grâce à son adresse.</li>
        <li><strong>HTML</strong> = ce qu'il y a (le contenu). <strong>CSS</strong> = à quoi ça ressemble (l'apparence).</li>
        <li>Un <strong>site</strong> = plusieurs pages reliées par des liens. Son dessin = le <strong>plan du site</strong>.</li>
      </ul>
    </div>
  </section>

  <section id="exercices" data-menu="Exercices sur le site" class="bloc" aria-labelledby="t-exos">
    <p class="etiquette"><i>🖱️</i> Exercices sur le site</p>
    <h2 id="t-exos">À toi de jouer</h2>
    <p><span class="score"></span></p>
    <div class="exos-grille">
      <div class="exo" data-type="associer" data-options="HTML (ce qu'il y a)|CSS (à quoi ça ressemble)">
        <p class="q">HTML ou CSS ?</p>
        <ol>
          <li data-reponse="HTML (ce qu'il y a)">Le titre de la page</li>
          <li data-reponse="CSS (à quoi ça ressemble)">La couleur du fond</li>
          <li data-reponse="HTML (ce qu'il y a)">Une photo de mon dessin</li>
          <li data-reponse="CSS (à quoi ça ressemble)">La taille des lettres</li>
          <li data-reponse="HTML (ce qu'il y a)">Le lien vers la page « Nos règles »</li>
        </ol>
      </div>
      <div class="exo" data-type="ordre" data-explication="Demande, voyage, réponse, affichage.">
        <p class="q">Remets dans l'ordre le voyage d'une page.</p>
        <ol>
          <li>Je tape l'adresse dans le navigateur.</li>
          <li>La demande passe par Internet.</li>
          <li>Le serveur trouve le fichier HTML.</li>
          <li>Le serveur renvoie le fichier.</li>
          <li>Le navigateur dessine la page.</li>
        </ol>
      </div>
      <div class="exo" data-type="qcm" data-explication="Le serveur garde les fichiers du site et les envoie quand on les demande.">
        <p class="q">Où sont rangés les fichiers d'un site publié ?</p>
        <div class="choix"><button>Sur mon ordinateur</button><button data-ok>Sur un serveur</button><button>Dans le navigateur</button></div>
      </div>
      <div class="exo" data-type="vraifaux">
        <p class="q">Vrai ou faux ?</p>
        <ol>
          <li data-reponse="vrai" data-explication="Chaque page a son propre fichier.">Un site de 4 pages a 4 fichiers HTML.</li>
          <li data-reponse="faux" data-explication="Le navigateur est le programme qui affiche les pages : Chrome, Edge, Firefox…">Google est un navigateur.</li>
          <li data-reponse="vrai" data-explication="C'est le rôle du menu.">Les liens du menu permettent de passer d'une page à l'autre.</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="exercice-cahier" data-menu="Exercice dans le cahier" class="bloc" aria-labelledby="t-cahier">
    <p class="etiquette"><i>📓</i> Exercice dans le cahier</p>
    <h2 id="t-cahier">Le plan d'un site que tu connais</h2>
    <div class="consigne">
      <ol>
        <li>Choisis un site que tu utilises (un jeu, un club, une boutique…).</li>
        <li>Dessine son plan : la page d'accueil en haut, puis les pages du menu en dessous, reliées par des traits.</li>
        <li>Entoure en couleur la page qui t'est la plus utile.</li>
      </ol>
    </div>
  </section>

  <section id="plus-loin" data-menu="Pour aller plus loin" class="bloc" aria-labelledby="t-loin">
    <p class="etiquette"><i>🚀</i> Pour aller plus loin</p>
    <details class="loin">
      <summary id="t-loin">Un site léger, c'est plus durable</summary>
      <div class="dedans">
        <p>Chaque page voyage d'un serveur jusqu'à toi, et les serveurs consomment de l'électricité jour et nuit. Plus une page est lourde (grosses images, vidéos), plus elle consomme.</p>
        <p>Un bon designer web choisit des images légères et seulement les pages utiles : c'est la <strong>sobriété numérique</strong>.</p>
      </div>
    </details>
    <details class="loin">
      <summary>Que veut dire une adresse web ?</summary>
      <div class="dedans">
        {code("https://larcsoft.github.io/Courses/fr/pei2/sites-web/cours.html")}
        <p><code>https</code> = la façon de voyager (le « s » veut dire sécurisé) · <code>larcsoft.github.io</code> = le nom du serveur · <code>/Courses/…/cours.html</code> = le chemin jusqu'au fichier.</p>
      </div>
    </details>
  </section>
{bilan([
    "expliquer le voyage d'une page (navigateur, Internet, serveur) ;",
    "dire ce que fait le HTML et ce que fait le CSS ;",
    "dessiner le plan d'un site."
  ], "HTML = ce qu'il y a, CSS = à quoi ça ressemble. Un site = des pages reliées par des liens.")}
'''

ecrire("01-site-web.html", page("1. Comment marche un site web", "Comment marche <span>un site web</span>",
    "environ 45 min", contenu, partie="cours", chapitre=1))
