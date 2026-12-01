/* Construit les deux menus communs. Rien à écrire à la main dans les pages :
   - menu horizontal : <nav class="unite" data-partie="cours"></nav> + la liste window.UNITE (fichier unite.js du site)
   - menu vertical   : <nav class="sections"></nav> ; il liste les éléments <section id="…" data-menu="Libellé court">
                       (data-niveau="2" pour un sous-niveau, ex. les groupes G1 à G4). */
(function(){
  "use strict";
  function esc(t){ var d=document.createElement("div"); d.textContent=t; return d.innerHTML; }

  /* ---- menu horizontal ---- */
  var u = document.querySelector("nav.unite"), U = window.UNITE;
  if(u && U){
    var ici = u.dataset.partie;
    u.setAttribute("aria-label", "Parties de l'unité");
    u.innerHTML = "<ol>" + U.parties.map(function(p){
      if(!p.pret) return '<li><a class="a-venir" aria-disabled="true" title="Bientôt">' + esc(p.titre) + "</a></li>";
      return '<li><a href="' + p.fichier + '"' + (p.id === ici ? ' aria-current="page"' : "") + ">" + esc(p.titre) + "</a></li>";
    }).join("") + "</ol>";
  }

  /* ---- menu vertical ---- */
  var nav = document.querySelector("nav.sections");
  if(!nav) return;
  var cibles = [].slice.call(document.querySelectorAll("[data-menu][id]"));
  var h = "", ouvert = false;
  cibles.forEach(function(c, i){
    var sous = c.dataset.niveau === "2", suivant = cibles[i+1], suivSous = suivant && suivant.dataset.niveau === "2";
    if(sous && !ouvert){ h += "<ol>"; ouvert = true; }
    if(!sous && ouvert){ h += "</ol></li>"; ouvert = false; }
    h += '<li><a href="#' + c.id + '">' + esc(c.dataset.menu) + "</a>";
    if(!(!sous && suivSous)) h += "</li>";
  });
  if(ouvert) h += "</ol></li>";
  nav.setAttribute("aria-label", "Dans cette page");
  nav.innerHTML = '<details><summary>Dans cette page</summary><ol>' + h + "</ol></details>";
  var det = nav.querySelector("details"), large = window.matchMedia("(min-width:821px)");
  function ajuster(){ det.open = large.matches; }
  ajuster(); large.addEventListener ? large.addEventListener("change", ajuster) : large.addListener(ajuster);
  nav.addEventListener("click", function(e){ if(e.target.closest("a") && !large.matches) det.open = false; });

  /* surbrillance de la partie lue */
  var liens = {};
  nav.querySelectorAll("a").forEach(function(a){ liens[a.getAttribute("href").slice(1)] = a; });
  function marquer(id){
    nav.querySelectorAll("a[aria-current]").forEach(function(a){ a.removeAttribute("aria-current"); });
    var a = liens[id]; if(!a) return;
    a.setAttribute("aria-current", "true");
    var parent = a.closest("ol ol"); if(parent){ var p = parent.parentElement.querySelector(":scope > a"); if(p) p.setAttribute("aria-current","true"); }
  }
  function lire(){
    var y = window.innerHeight * 0.3, actuel = cibles[0];
    cibles.forEach(function(c){ if(c.getBoundingClientRect().top <= y) actuel = c; });
    if(actuel) marquer(actuel.id);
  }
  window.addEventListener("scroll", lire, {passive:true}); lire();
})();
