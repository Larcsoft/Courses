/* Construit la barre du haut et le menu de gauche d'un cours, à partir d'une seule liste : window.COURS
   (fichier cours.js du cours). Dans la page, juste après <body> :
     <script src="cours.js"></script><script src="../../../commun/menu-cours.js"></script>
   Le sommaire de la page (nav.rail) est déplacé sous la page ouverte dans le menu. */
(function(){
  "use strict";
  var C = window.COURS, corps = document.body, racine = document.documentElement;
  if(!C || racine.classList.contains("integre")) return;   /* dans Google Sites : le menu de Sites suffit */
  function esc(t){ var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function lit(){ try{ return localStorage.getItem("menu-cours") !== "ferme"; }catch(e){ return true; } }
  function garde(o){ try{ localStorage.setItem("menu-cours", o ? "ouvert" : "ferme"); }catch(e){} }

  var fichier = decodeURIComponent(location.pathname.split("/").pop()) || "index.html";
  if(window.PAGE_COURS) fichier = window.PAGE_COURS;
  var pages = [], ici = -1, rub = -1;
  C.rubriques.forEach(function(r, i){ r.pages.forEach(function(p){
    if(!p.fichier) return;                                  /* page à venir : en gris dans le menu */
    if(p.fichier === fichier){ ici = pages.length; rub = i; }
    pages.push(p);
  }); });

  /* ---- barre du haut et menu ---- */
  var barre = document.createElement("div"), menu = document.createElement("nav");
  barre.className = "barre-cours";
  barre.innerHTML = '<button type="button" aria-expanded="false" aria-controls="menu-cours"><svg viewBox="0 0 20 16" width="20" height="16" aria-hidden="true"><path d="M0 2h20M0 8h20M0 14h20" stroke="currentColor" stroke-width="2.5"/></svg>Menu</button>'
    + '<a class="marque" href="' + C.accueil + '">' + esc(C.titre) + '</a><nav class="rus" aria-label="Rubriques">'
    + C.rubriques.map(function(r, i){ 
        var p = r.pages.filter(function(p){ return p.fichier; })[0];
        return p ? '<a class="ru" href="' + p.fichier + '"' + (i === rub ? ' aria-current="true"' : '') + '>' + esc(r.titre) + '</a>' : '<span class="ru a-venir" title="À venir">' + esc(r.titre) + '</span>'; }).join("")
    + '</nav>' + (ici < 0 ? '' : '<span class="ou-je">' + esc(pages[ici].titre) + '</span>');
  menu.className = "menu-cours"; menu.id = "menu-cours"; menu.setAttribute("aria-label", "Pages du cours");
  menu.innerHTML = '<ul class="mac"><li><a href="' + C.accueil + '"' + (ici < 0 ? ' aria-current="page"' : '') + '>Accueil</a></li></ul>'
    + C.rubriques.map(function(r, i){
      return '<div class="sec' + (i === rub ? ' ici' : '') + '"><h2>' + esc(r.titre) + '</h2><ul>' + r.pages.map(function(p){
        if(!p.fichier) return '<li><span class="a-venir" title="À venir"><b>' + p.no + '</b>' + esc(p.titre) + '</span></li>';
        return '<li><a href="' + p.fichier + '"' + (p.fichier === fichier ? ' aria-current="page"' : '') + '><b>' + p.no + '</b>' + esc(p.titre) + '</a></li>';
      }).join("") + '</ul></div>';
    }).join("");
  corps.prepend(barre, menu);
  racine.classList.add("avec-barre");
  corps.classList.add("a-menu"); if(ici < 0) corps.classList.add("accueil-cours");

  /* ---- ouvrir et fermer ---- */
  var bouton = barre.querySelector("button"), large = window.matchMedia("(min-width:1100px)");
  function ouvre(o){ corps.classList.toggle("menu-ouvert", o); bouton.setAttribute("aria-expanded", o); }
  function regle(){ ouvre(large.matches && lit()); }
  regle(); large.addEventListener("change", regle);
  bouton.addEventListener("click", function(){ var o = !corps.classList.contains("menu-ouvert"); ouvre(o); if(large.matches) garde(o); });
  document.addEventListener("keydown", function(e){ if(e.key === "Escape" && !large.matches && corps.classList.contains("menu-ouvert")){ ouvre(false); bouton.focus(); } });
  document.addEventListener("click", function(e){
    if(large.matches || bouton.contains(e.target)) return;
    if(!menu.contains(e.target) || e.target.closest("a,button")) ouvre(false);
  });

  /* ---- quand la page est prête : son sommaire va dans le menu ---- */
  document.addEventListener("DOMContentLoaded", function(){
    if(ici < 0) return;
    var rail = document.querySelector("nav.rail"), lien = menu.querySelector("a[aria-current=page]");
    if(rail){ if(!rail.hasAttribute("aria-label")) rail.setAttribute("aria-label", "Dans cette page"); lien.parentNode.appendChild(rail); }

    var suite = pages[ici + 1], main = document.querySelector("main");
    if(suite && main){
      var p = document.createElement("p"), mods = main.querySelectorAll("section.mod"), pied = main.querySelector(":scope > footer");
      p.className = "etape-suivante";
      p.innerHTML = '<a href="' + suite.fichier + '">Page suivante : ' + esc(suite.titre) + ' →</a>';
      if(mods.length) window.addEventListener("load", function(){ setTimeout(function(){ window.scrollTo(0, 0); }, 0); });   /* atelier : ouvrir en haut, titre visible */
      if(mods.length) mods[mods.length - 1].appendChild(p); else main.insertBefore(p, pied);
    }

    /* la partie lue, en gras (pages longues ; les ateliers le font déjà) */
    var liens = rail ? [].slice.call(rail.querySelectorAll('a[href^="#"]')) : [];
    if(!liens.length) return;
    var cibles = liens.map(function(a){ return document.getElementById(a.getAttribute("href").slice(1)); });
    function lire(){
      var k = 0, bas = window.innerHeight + window.scrollY >= racine.scrollHeight - 4;
      cibles.forEach(function(c, i){ if(c && c.getBoundingClientRect().top <= window.innerHeight * .3) k = i; });
      if(bas && window.scrollY > 0) k = liens.length - 1;
      liens.forEach(function(a, i){ if(i === k) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
    }
    window.addEventListener("scroll", lire, {passive:true}); lire();
  });
})();
