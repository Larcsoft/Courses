/* Fil de navigation + repère « Chapitre X sur N » + bouton « La suite », générés à partir
   d'une seule liste de chapitres (fichier chapitres.js du site). Modifier la liste une fois
   suffit pour toutes les pages.
   Dans la page : <nav class="fil" data-chapitre="1"></nav>, <div class="progression"></div>, <div class="suite"></div> */
(function(){
  "use strict";
  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */
  var liste = window.CHAPITRES || [];
  var porteur = document.querySelector("[data-chapitre]");
  var ici = porteur ? +porteur.dataset.chapitre : 0;
  var nav = document.querySelector("nav.fil[data-chapitre]");
  function esc(t){ var d=document.createElement("div"); d.textContent=t; return d.innerHTML; }

  if(nav){
    var h = '<ol class="parcours"><li><a class="som" href="' + (window.SOMMAIRE_COURS || "index.html") + '"' + (ici===0?' aria-current="page"':'') + '>' + T('Sommaire', 'Contents') + '</a></li>';
    liste.forEach(function(c, i){
      var n = i + 1, cur = n === ici ? ' aria-current="page"' : '';
      h += c.pret
        ? '<li><a href="' + c.fichier + '"' + cur + '><b>' + n + '</b><span class="t">' + esc(c.court) + '</span></a></li>'
        : '<li><a class="a-venir" aria-disabled="true" title="' + T('Bientôt', 'Coming soon') + '"><b>' + n + '</b><span class="t">' + esc(c.court) + '</span></a></li>';
    });
    nav.innerHTML = h + '</ol>';
  }
  document.querySelectorAll(".progression").forEach(function(p){
    if(!ici){ p.hidden = true; return; }
    var h = '<span>' + T('Chapitre ', 'Chapter ') + ici + T(' sur ', ' of ') + liste.length + '</span><ol aria-hidden="true">';
    liste.forEach(function(c, i){ h += '<li class="' + (i+1 < ici ? 'fait' : i+1 === ici ? 'ici' : '') + '"></li>'; });
    p.innerHTML = h + '</ol>';
  });
  document.querySelectorAll(".suite").forEach(function(s){
    var c = liste[ici];
    if(!c){ s.innerHTML = '<span>' + T('Bravo, tu as terminé le cours !', 'Well done, you have finished the course!') + '</span><a class="hors-sites" href="' + (window.SOMMAIRE_COURS || "index.html") + '">' + T('Retour au sommaire', 'Back to contents') + '</a>'; return; }
    var titre = (ici + 1) + '. ' + esc(c.titre);
    s.innerHTML = '<span>' + T('La suite : ', 'Next: ') + '<strong>' + titre + '</strong></span>'
      + (c.pret ? '<a class="hors-sites" href="' + c.fichier + '">' + T('Chapitre suivant →', 'Next chapter →') + '</a>' : '<span class="hors-sites">' + T('Bientôt disponible', 'Coming soon') + '</span>')
      + '<span class="dans-sites">' + T('Clique sur « ' + titre + ' » dans le menu du site', 'Click “' + titre + '” in the site menu') + '</span>';
  });
})();
