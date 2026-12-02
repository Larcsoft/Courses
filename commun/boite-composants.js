/* La boîte à composants (tous les cours de création de sites).
   Lit window.COMPOSANTS (fichier composants/liste.js du site).
   1. « Fabrique ta page » : l'élève choisit ses couleurs (pastilles), puis la page à fabriquer ;
      un atelier simple s'ouvre avec les bons composants ; « Copier ma page complète » donne la page entière.
   2. « Tous les composants » : pour chacun, un aperçu, le code HTML et CSS, ce qu'on peut changer, un défi.
   Dans la page : <div id="couleurs"></div>, <div id="choix-page"></div>, <div class="atelier" id="fabrique" data-simple></div>,
   <div id="catalogue"></div>. */
(function(){
  "use strict";
  var A = window.AtelierCode, C = window.COMPOSANTS;
  if(!A || !C) return;
  function esc(t){ var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function sansStyle(css){ return A.surligner("<style>\n" + css + "\n</style>").replace(/^.*?\n/, "").replace(/\n[^\n]*$/, ""); }

  /* ---------- 1. Fabrique ta page ---------- */
  var zc = document.getElementById("couleurs");
  if(zc) A.pastilles(zc);
  var zp = document.getElementById("choix-page"), atelier = document.getElementById("fabrique");
  if(zp && atelier){
    zp.innerHTML = C.pages.map(function(p, i){ return '<button type="button" data-p="' + i + '" aria-pressed="' + (i === 0) + '">' + esc(p.titre) + "</button>"; }).join("");
    var ouvrir = function(i){
      zp.querySelectorAll("button").forEach(function(b){ b.setAttribute("aria-pressed", +b.dataset.p === i); });
      atelier.dataset.titre = "Ma page « " + C.pages[i].titre.replace(/^\S+\s/, "") + " »";
      A.monterSimple(atelier, C.pages[i].composants);
    };
    zp.addEventListener("click", function(e){ var b = e.target.closest("[data-p]"); if(b) ouvrir(+b.dataset.p); });
    ouvrir(0);
  }

  /* ---------- 2. Tous les composants ---------- */
  function carte(id, squelette, texte){
    var p = A.lire(texte), info = p.info, nom = info["Composant"] || id;
    var art = document.createElement("article");
    art.className = "comp"; art.id = "c-" + id;
    var changer = (info["Tu peux changer"] || "").split("·").map(function(s){ return s.trim(); }).filter(Boolean);
    art.innerHTML =
      '<div class="comp-vue"><iframe class="comp-apercu" sandbox="allow-same-origin" title="Aperçu : ' + esc(nom) + '"></iframe></div>' +
      '<div class="comp-info">' +
        "<h3>" + esc(nom) + "</h3>" +
        '<p class="comp-sert"><b>Sert à :</b> ' + esc(info["Sert à"] || "") + "</p>" +
        (changer.length ? '<div class="comp-changer"><b>✏️ Tu peux changer</b><ul>' + changer.map(function(c){ return "<li>" + esc(c) + "</li>"; }).join("") + "</ul></div>" : "") +
        (info["Attention"] ? '<p class="comp-attention">⚠️ ' + esc(info["Attention"]) + "</p>" : "") +
        (info["Défi"] ? '<p class="comp-defi"><b>🎯 Défi</b> ' + esc(info["Défi"]) + "</p>" : "") +
        '<details class="comp-voir"><summary>Voir le code</summary>' +
          '<div class="comp-onglets" role="tablist"><button type="button" role="tab" aria-selected="true" data-o="html">Le HTML <small>(dans body)</small></button><button type="button" role="tab" aria-selected="false" data-o="css">Le CSS <small>(dans style)</small></button></div>' +
          '<div class="comp-code"><pre class="code"><code></code></pre><button type="button" class="comp-copier">📋 Copier le HTML</button></div>' +
          '<p class="at-msg" aria-live="polite"></p>' +
        "</details>" +
        '<button type="button" class="comp-essayer">&lt;/&gt; Essayer ce composant</button>' +
      "</div>";
    var f = art.querySelector("iframe"), code = art.querySelector(".comp-code code"), msg = art.querySelector(".at-msg"), onglet = "html";
    function montrer(o){
      onglet = o;
      art.querySelectorAll("[data-o]").forEach(function(b){ b.setAttribute("aria-selected", b.dataset.o === o); });
      code.innerHTML = o === "html" ? A.surligner(p.html) : sansStyle(p.css);
      art.querySelector(".comp-copier").textContent = o === "html" ? "📋 Copier le HTML" : "📋 Copier le CSS";
    }
    montrer("html");
    art.querySelector(".comp-onglets").addEventListener("click", function(e){ var b = e.target.closest("[data-o]"); if(b) montrer(b.dataset.o); });
    art.querySelector(".comp-copier").addEventListener("click", function(){
      A.copier(onglet === "html" ? p.html : p.css, msg, onglet === "html" ? "HTML copié ! Colle-le dans body." : "CSS copié ! Colle-le dans la balise style.");
    });
    f._dessiner = function(){ f.srcdoc = A.pourApercu(A.appliquer(A.inserer(squelette, [p]))); };
    f.addEventListener("load", function(){ try{ f.style.height = "0px"; f.style.height = Math.min(Math.max(f.contentDocument.documentElement.scrollHeight, 80), 720) + "px"; }catch(e){} });
    f._dessiner(); A.abonner(f._dessiner);
    art.querySelector(".comp-essayer").addEventListener("click", function(){ ouvrirAtelier(nom, id); });
    return art;
  }

  /* l'atelier d'un seul composant, dans une grande fenêtre */
  var dlg;
  function ouvrirAtelier(nom, id){
    if(!dlg){
      dlg = document.createElement("dialog"); dlg.className = "dlg-atelier";
      dlg.innerHTML = '<div class="dlg-haut"><p>Modifie le code : le résultat change en direct.</p><button type="button" class="dlg-fermer">✕ Fermer</button></div><div class="atelier" data-simple></div>';
      document.body.appendChild(dlg);
      dlg.querySelector(".dlg-fermer").addEventListener("click", function(){ dlg.close(); });
    }
    var boite = dlg.querySelector(".atelier");
    boite.dataset.titre = nom;
    boite.dataset.hauteur = Math.max(260, window.innerHeight - 300);
    dlg.showModal();
    A.monterSimple(boite, [id]);
  }

  var zcat = document.getElementById("catalogue");
  if(zcat) A.charger("squelette").then(function(squelette){
    C.composants.forEach(function(id){
      var place = document.createElement("div"); place.className = "comp comp-charge"; place.textContent = "Chargement…"; zcat.appendChild(place);
      A.charger(id).then(function(t){ place.replaceWith(carte(id, squelette, t)); }, function(){ place.textContent = "Ce composant n'a pas pu se charger."; });
    });
  }, function(){ zcat.innerHTML = "<p>La boîte à composants n'a pas pu se charger. Recharge la page.</p>"; });
})();
