/* Construit les deux menus communs. Rien à écrire à la main dans les pages :
   - menu horizontal : <nav class="unite" data-partie="cours"></nav> + la liste window.UNITE (fichier unite.js du site)
   - menu vertical   : <nav class="sections"></nav> (dans le cours : <nav class="sections" data-chapitre="1"> → liste des chapitres) ; il liste les éléments <section id="…" data-menu="Libellé court">
                       (data-niveau="2" pour un sous-niveau, ex. les groupes G1 à G4). */
(function(){
  "use strict";
  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */
  function esc(t){ var d=document.createElement("div"); d.textContent=t; return d.innerHTML; }

  /* ---- menu horizontal ---- */
  var u = document.querySelector("nav.unite"), U = window.UNITE;
  if(u && U){
    var ici = u.dataset.partie;
    u.setAttribute("aria-label", T("Parties de l'unité", "Parts of the unit"));
    u.innerHTML = "<ol>" + U.parties.map(function(p){
      if(!p.pret) return '<li><a class="a-venir" aria-disabled="true" title="' + T("Bientôt", "Coming soon") + '">' + esc(p.titre) + "</a></li>";
      return '<li><a href="' + p.fichier + '"' + (p.id === ici ? ' aria-current="page"' : "") + ">" + esc(p.titre) + "</a></li>";
    }).join("") + "</ol>";
  }

  /* ---- menu vertical ---- */
  var nav = document.querySelector("nav.sections");
  if(!nav) return;
  var cibles = [].slice.call(document.querySelectorAll("[data-menu][id]"));
  function listeSections(){
    var h = "", ouvert = false;
    cibles.forEach(function(c, i){
      var sous = c.dataset.niveau === "2", suivant = cibles[i+1], suivSous = suivant && suivant.dataset.niveau === "2";
      if(sous && !ouvert){ h += "<ol>"; ouvert = true; }
      if(!sous && ouvert){ h += "</ol></li>"; ouvert = false; }
      h += '<li><a href="#' + c.id + '">' + esc(c.dataset.menu) + "</a>";
      if(!(!sous && suivSous)) h += "</li>";
    });
    if(ouvert) h += "</ol></li>";
    return h;
  }
  var titre = T("Dans cette page", "On this page"), corps;
  if(nav.hasAttribute("data-chapitre") && window.CHAPITRES){
    /* Dans le cours : le menu vertical liste les chapitres ; le chapitre ouvert déplie ses parties */
    titre = T("Le cours", "The course");
    var n = +nav.dataset.chapitre, integre = document.documentElement.classList.contains("integre");
    corps = '<li class="som"><a href="' + (window.SOMMAIRE_COURS || "index.html") + '"' + (n === 0 ? ' aria-current="page"' : "") + '>' + T('Sommaire du cours', 'Course contents') + '</a></li>';
    CHAPITRES.forEach(function(c, i){
      var num = i + 1, cur = num === n;
      if(cur) corps += '<li class="ici"><a href="#" aria-current="page">' + esc(c.titre) + "</a>" + (cibles.length ? "<ol>" + listeSections() + "</ol>" : "") + "</li>";
      else if(!c.pret) corps += '<li><span class="a-venir">' + esc(c.titre) + "</span></li>";
      else if(integre) corps += '<li><span title="' + T("Ouvre ce chapitre dans le menu du site", "Open this chapter from the site menu") + '">' + esc(c.titre) + "</span></li>";
      else corps += '<li><a href="' + c.fichier + '">' + esc(c.titre) + "</a></li>";
    });
  } else corps = listeSections();
  nav.setAttribute("aria-label", titre);
  nav.innerHTML = "<details><summary>" + titre + "</summary><ol>" + corps + "</ol></details>";
  var det = nav.querySelector("details"), large = window.matchMedia("(min-width:821px)");
  function ajuster(){ det.open = large.matches; }
  ajuster(); large.addEventListener ? large.addEventListener("change", ajuster) : large.addListener(ajuster);
  nav.addEventListener("click", function(e){ if(e.target.closest("a") && !large.matches) det.open = false; });

  /* surbrillance de la partie lue */
  var liens = {};
  nav.querySelectorAll('a[href^="#"]').forEach(function(a){ var id = a.getAttribute("href").slice(1); if(id) liens[id] = a; });
  function marquer(id){
    nav.querySelectorAll('a[aria-current="true"]').forEach(function(a){ a.removeAttribute("aria-current"); });
    var a = liens[id]; if(!a) return;
    a.setAttribute("aria-current", "true");
    var parent = a.closest("ol ol"); if(parent){ var p = parent.parentElement.querySelector(":scope > a"); if(p && !p.hasAttribute("aria-current")) p.setAttribute("aria-current","true"); }
  }
  function lire(){
    var y = window.innerHeight * 0.3, actuel = cibles[0];
    cibles.forEach(function(c){ if(c.getBoundingClientRect().top <= y) actuel = c; });
    if(actuel) marquer(actuel.id);
  }
  window.addEventListener("scroll", lire, {passive:true}); lire();
})();
