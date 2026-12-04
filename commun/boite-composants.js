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
  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */
  function I(info, fr, en){ return info[fr] || info[en] || ""; }   /* commentaire du composant : clés françaises ou anglaises */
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
      atelier.dataset.titre = T("Ma page « ", "My page “") + C.pages[i].titre.replace(/^\S+\s/, "") + T(" »", "”");
      A.monterSimple(atelier, C.pages[i].composants);
    };
    zp.addEventListener("click", function(e){ var b = e.target.closest("[data-p]"); if(b) ouvrir(+b.dataset.p); });
    ouvrir(0);
  }

  /* ---------- 2. Tous les composants ---------- */
  function carte(id, squelette, texte){
    var p = A.lire(texte), info = p.info, nom = I(info, "Composant", "Component") || id;
    var art = document.createElement("article");
    art.className = "comp"; art.id = "c-" + id;
    var changer = I(info, "Tu peux changer", "You can change").split("·").map(function(s){ return s.trim(); }).filter(Boolean);
    art.innerHTML =
      '<div class="comp-vue"><iframe class="comp-apercu" sandbox="allow-same-origin" title="' + T("Aperçu : ", "Preview: ") + esc(nom) + '"></iframe></div>' +
      '<div class="comp-info">' +
        "<h3>" + esc(nom) + "</h3>" +
        '<p class="comp-sert"><b>' + T("Sert à :", "Used for:") + '</b> ' + esc(I(info, "Sert à", "Used for")) + "</p>" +
        (changer.length ? '<div class="comp-changer"><b>✏️ ' + T("Tu peux changer", "You can change") + '</b><ul>' + changer.map(function(c){ return "<li>" + esc(c) + "</li>"; }).join("") + "</ul></div>" : "") +
        (I(info, "Attention", "Watch out") ? '<p class="comp-attention">⚠️ ' + esc(I(info, "Attention", "Watch out")) + "</p>" : "") +
        (I(info, "Défi", "Challenge") ? '<p class="comp-defi"><b>🎯 ' + T("Défi", "Challenge") + '</b> ' + esc(I(info, "Défi", "Challenge")) + "</p>" : "") +
        '<details class="comp-voir"><summary>' + T("Voir le code", "See the code") + '</summary>' +
          '<div class="comp-onglets" role="tablist"><button type="button" role="tab" aria-selected="true" data-o="html">' + T("Le HTML <small>(dans body)</small>", "The HTML <small>(in body)</small>") + '</button><button type="button" role="tab" aria-selected="false" data-o="css">' + T("Le CSS <small>(dans style)</small>", "The CSS <small>(in style)</small>") + '</button></div>' +
          '<div class="comp-code"><pre class="code"><code></code></pre><button type="button" class="comp-copier">📋 ' + T("Copier le HTML", "Copy the HTML") + '</button></div>' +
          '<p class="at-msg" aria-live="polite"></p>' +
        "</details>" +
        '<button type="button" class="comp-essayer">&lt;/&gt; ' + T("Essayer ce composant", "Try this component") + '</button>' +
      "</div>";
    var f = art.querySelector("iframe"), code = art.querySelector(".comp-code code"), msg = art.querySelector(".at-msg"), onglet = "html";
    function montrer(o){
      onglet = o;
      art.querySelectorAll("[data-o]").forEach(function(b){ b.setAttribute("aria-selected", b.dataset.o === o); });
      code.innerHTML = o === "html" ? A.surligner(p.html) : sansStyle(p.css);
      art.querySelector(".comp-copier").textContent = o === "html" ? T("📋 Copier le HTML", "📋 Copy the HTML") : T("📋 Copier le CSS", "📋 Copy the CSS");
    }
    montrer("html");
    art.querySelector(".comp-onglets").addEventListener("click", function(e){ var b = e.target.closest("[data-o]"); if(b) montrer(b.dataset.o); });
    art.querySelector(".comp-copier").addEventListener("click", function(){
      A.copier(onglet === "html" ? p.html : p.css, msg, onglet === "html" ? T("HTML copié ! Colle-le dans body.", "HTML copied! Paste it into body.") : T("CSS copié ! Colle-le dans la balise style.", "CSS copied! Paste it into the style tag."));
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
      dlg.innerHTML = '<div class="dlg-haut"><p>' + T("Modifie le code : le résultat change en direct.", "Change the code: the result changes live.") + '</p><button type="button" class="dlg-fermer">✕ ' + T("Fermer", "Close") + '</button></div><div class="atelier" data-simple></div>';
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
      var place = document.createElement("div"); place.className = "comp comp-charge"; place.textContent = T("Chargement…", "Loading…"); zcat.appendChild(place);
      A.charger(id).then(function(t){ place.replaceWith(carte(id, squelette, t)); }, function(){ place.textContent = T("Ce composant n'a pas pu se charger.", "This component could not load."); });
    });
  }, function(){ zcat.innerHTML = T("<p>La boîte à composants n'a pas pu se charger. Recharge la page.</p>", "<p>The component box could not load. Reload the page.</p>"); });
})();
