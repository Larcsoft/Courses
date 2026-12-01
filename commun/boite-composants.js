/* La boîte à composants (tous les cours de création de sites).
   Lit la liste window.COMPOSANTS (fichier composants/liste.js du site), puis pour chaque composant :
   aperçu en direct, code HTML et CSS avec bouton Copier, ce qu'on peut changer, un défi, et « Essayer dans l'atelier ».
   Le panneau de réglages en haut change l'aperçu de TOUS les composants, et donne les lignes à copier.
   Dans la page : <div id="reglages"></div> et un <div class="boite-groupe" data-groupe="toutes"></div> par groupe. */
(function(){
  "use strict";
  var A = window.AtelierCode, C = window.COMPOSANTS;
  if(!A || !C) return;
  function esc(t){ var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }

  /* ---------- réglages ---------- */
  var POLICES = ['Georgia, serif','Arial, sans-serif','Verdana, sans-serif','"Trebuchet MS", sans-serif','"Courier New", monospace','"Comic Sans MS", cursive'];
  var R = [
    { v:"--couleur-principale", t:"Couleur principale", type:"color", val:"#204394" },
    { v:"--couleur-accent",     t:"Couleur d'accent",   type:"color", val:"#E07B12" },
    { v:"--couleur-fond",       t:"Fond de la page",    type:"color", val:"#F4F6FA" },
    { v:"--couleur-texte",      t:"Texte",              type:"color", val:"#1B1F2E" },
    { v:"--police-titres",      t:"Police des titres",  type:"police", val:POLICES[0] },
    { v:"--police-texte",       t:"Police du texte",    type:"police", val:POLICES[1] },
    { v:"--arrondi",            t:"Arrondi des coins",  type:"range", val:"12px" }
  ];
  function appliquer(code){
    R.forEach(function(r){ code = code.replace(new RegExp("(" + r.v + ":\\s*)[^;]+;"), function(m, d){ return d + r.val + ";"; }); });
    return code;
  }
  function lignesReglages(){
    return ":root {\n" + R.map(function(r){ return "  " + r.v + ": " + r.val + ";"; }).join("\n") + "\n}";
  }
  var zoneR = document.getElementById("reglages");
  if(zoneR){
    zoneR.innerHTML = '<div class="reg-champs">' + R.map(function(r, i){
      var champ = r.type === "color" ? '<input type="color" value="' + r.val + '" data-i="' + i + '">'
        : r.type === "range" ? '<input type="range" min="0" max="30" value="12" data-i="' + i + '"><output>12px</output>'
        : '<select data-i="' + i + '">' + POLICES.map(function(p){ return '<option value=\'' + p + '\' style=\'font-family:' + p + '\'>' + esc(p.split(",")[0].replace(/"/g,"")) + "</option>"; }).join("") + "</select>";
      return '<label><span>' + r.t + "</span>" + champ + "</label>";
    }).join("") + '</div><div class="reg-code"><pre class="code"><code></code></pre>' +
      '<div class="reg-actions"><button type="button" data-a="copier">📋 Copier mes réglages</button><button type="button" data-a="defaut">↺ Réglages de départ</button></div><p class="at-msg" aria-live="polite"></p></div>';
    var pre = zoneR.querySelector("pre code"), msgR = zoneR.querySelector(".at-msg");
    zoneR.querySelectorAll("[data-i]").forEach(function(c){ if(c.tagName === "SELECT") c.value = R[+c.dataset.i].val; });
    var majTout = function(){
      pre.innerHTML = A.surligner("<style>\n" + lignesReglages() + "\n</style>").replace(/^.*?\n/, "").replace(/\n[^\n]*$/, "");
      document.querySelectorAll(".comp-apercu").forEach(function(f){ f._dessiner && f._dessiner(); });
    };
    zoneR.addEventListener("input", function(e){
      var c = e.target.closest("[data-i]"); if(!c) return;
      var r = R[+c.dataset.i]; r.val = r.type === "range" ? c.value + "px" : c.value;
      if(r.type === "range") c.nextElementSibling.textContent = r.val;
      majTout();
    });
    zoneR.addEventListener("click", function(e){
      var b = e.target.closest("button"); if(!b) return;
      if(b.dataset.a === "copier") A.copier(lignesReglages(), msgR, "Réglages copiés ! Dans ton fichier, remplace le bloc :root { … } du panneau de réglages.");
      if(b.dataset.a === "defaut"){ location.hash = "reglages"; R.forEach(function(r, i){ r.val = ["#204394","#E07B12","#F4F6FA","#1B1F2E",POLICES[0],POLICES[1],"12px"][i]; var c = zoneR.querySelector('[data-i="' + i + '"]'); c.value = r.type === "range" ? 12 : r.val; if(r.type === "range") c.nextElementSibling.textContent = "12px"; }); majTout(); }
    });
    majTout();
  }

  /* ---------- un composant ---------- */
  function carte(item, squelette, texte){
    var p = A.lire(texte), info = p.info, nom = info["Composant"] || item.id;
    var art = document.createElement("article");
    art.className = "comp"; art.id = "c-" + item.id;
    var changer = (info["Tu peux changer"] || "").split("·").map(function(s){ return s.trim(); }).filter(Boolean);
    art.innerHTML =
      '<div class="comp-vue"><iframe class="comp-apercu" sandbox="allow-same-origin" title="Aperçu : ' + esc(nom) + '"></iframe></div>' +
      '<div class="comp-info">' +
        '<h3>' + esc(nom) + ' <span class="niv niv' + esc(info["Niveau"] || "1") + '">Niveau ' + esc(info["Niveau"] || "1") + "</span></h3>" +
        '<p class="comp-sert"><b>Sert à :</b> ' + esc(info["Sert à"] || "") + "</p>" +
        '<div class="comp-onglets" role="tablist"><button type="button" role="tab" aria-selected="true" data-o="html">1. Le HTML <small>→ dans &lt;body&gt;</small></button><button type="button" role="tab" aria-selected="false" data-o="css">2. Le CSS <small>→ dans &lt;style&gt;</small></button></div>' +
        '<div class="comp-code"><pre class="code"><code></code></pre><button type="button" class="comp-copier">📋 Copier le HTML</button></div>' +
        '<p class="at-msg" aria-live="polite"></p>' +
        (changer.length ? '<div class="comp-changer"><b>✏️ Tu peux changer</b><ul>' + changer.map(function(c){ return "<li>" + esc(c) + "</li>"; }).join("") + "</ul></div>" : "") +
        (info["Attention"] ? '<p class="comp-attention">⚠️ ' + esc(info["Attention"]) + "</p>" : "") +
        (info["Défi"] ? '<p class="comp-defi"><b>🎯 Défi</b> ' + esc(info["Défi"]) + "</p>" : "") +
        '<button type="button" class="comp-essayer">&lt;/&gt; Essayer dans l\'atelier</button>' +
      "</div>";
    var f = art.querySelector("iframe"), code = art.querySelector(".comp-code code"), msg = art.querySelector(".at-msg"), onglet = "html";
    function montrer(o){
      onglet = o;
      art.querySelectorAll("[data-o]").forEach(function(b){ b.setAttribute("aria-selected", b.dataset.o === o); });
      code.innerHTML = o === "html" ? A.surligner(p.html) : A.surligner("<style>\n" + p.css + "\n</style>").replace(/^.*?\n/, "").replace(/\n[^\n]*$/, "");
      art.querySelector(".comp-copier").textContent = o === "html" ? "📋 Copier le HTML" : "📋 Copier le CSS";
    }
    montrer("html");
    art.querySelector(".comp-onglets").addEventListener("click", function(e){ var b = e.target.closest("[data-o]"); if(b) montrer(b.dataset.o); });
    art.querySelector(".comp-copier").addEventListener("click", function(){
      A.copier(onglet === "html" ? p.html : p.css, msg, onglet === "html" ? "HTML copié ! Colle-le dans <body>, sous la ligne 📋." : "CSS copié ! Colle-le dans <style>, sous la ligne 📋.");
    });
    f._dessiner = function(){ f.srcdoc = A.pourApercu(appliquer(A.inserer(squelette, [p]))); };
    f.addEventListener("load", function(){ try{ var d = f.contentDocument; f.style.height = "0px"; f.style.height = Math.min(Math.max(d.documentElement.scrollHeight, 120), 720) + "px"; }catch(e){} });
    f._dessiner();
    art.querySelector(".comp-essayer").addEventListener("click", function(){ ouvrirAtelier(nom, appliquer(A.inserer(squelette, [p]))); });
    return art;
  }

  /* ---------- l'atelier dans une grande fenêtre ---------- */
  var dlg;
  function ouvrirAtelier(nom, code){
    if(!dlg){
      dlg = document.createElement("dialog"); dlg.className = "dlg-atelier";
      dlg.innerHTML = '<div class="dlg-haut"><p>Modifie le code : le résultat change en direct. Quand c\'est bien, copie tout le code dans ton fichier.</p><button type="button" class="dlg-fermer">✕ Fermer</button></div><div class="atelier"></div>';
      document.body.appendChild(dlg);
      dlg.querySelector(".dlg-fermer").addEventListener("click", function(){ dlg.close(); });
    }
    var boite = dlg.querySelector(".atelier");
    boite.dataset.titre = nom + " dans le squelette de page";
    boite.dataset.hauteur = Math.max(300, window.innerHeight - 230);
    A.monter(boite, code);
    dlg.showModal();
    var ta = boite.querySelector("textarea"); ta.setSelectionRange(0, 0); ta.focus({ preventScroll: true }); ta.scrollTop = 0;
  }

  /* ---------- tous les groupes ---------- */
  A.charger("squelette").then(function(squelette){
    C.groupes.forEach(function(g){
      var zone = document.querySelector('.boite-groupe[data-groupe="' + g.id + '"]'); if(!zone) return;
      var bientot = g.composants.filter(function(c){ return !c.pret; });
      g.composants.filter(function(c){ return c.pret; }).forEach(function(c){
        var place = document.createElement("div"); place.className = "comp comp-charge"; place.textContent = "Chargement…"; zone.appendChild(place);
        A.charger(c.id).then(function(t){ place.replaceWith(carte(c, squelette, t)); }, function(){ place.textContent = "Ce composant n'a pas pu se charger."; });
      });
      if(bientot.length){
        var b = document.createElement("p"); b.className = "comp-bientot";
        b.innerHTML = "<b>Bientôt :</b> " + bientot.map(function(c){ return "<span>" + esc(c.nom) + "</span>"; }).join("");
        zone.appendChild(b);
      }
    });
    var sq = document.getElementById("code-squelette");
    if(sq){
      sq.querySelector("code").innerHTML = A.surligner(squelette);
      var m = sq.parentNode.querySelector(".at-msg");
      sq.parentNode.querySelector(".copier-squelette").addEventListener("click", function(){ A.copier(appliquer(squelette), m, "Squelette copié ! Colle-le dans un nouveau fichier, par exemple accueil.html."); });
    }
  }, function(){
    document.querySelectorAll(".boite-groupe").forEach(function(z){ z.innerHTML = "<p>La boîte à composants n'a pas pu se charger. Recharge la page.</p>"; });
  });
})();
