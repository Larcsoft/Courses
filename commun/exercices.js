/* Exercices interactifs réutilisables (tous les cours).
   Une page n'écrit que du HTML ; ce fichier rend les exercices interactifs.
   Types : qcm, vraifaux, associer, ordre. Rien n'est enregistré (aucune donnée d'élève).

   QCM       <div class="exo" data-type="qcm" data-explication="…">
               <p class="q">Question</p>
               <div class="choix"><button>Réponse A</button><button data-ok>Réponse B</button></div>
             </div>
   Vrai/faux <div class="exo" data-type="vraifaux"><ol>
               <li data-reponse="faux" data-explication="…">Affirmation</li></ol></div>
   Associer  <div class="exo" data-type="associer" data-options="Ligne|Forme|Couleur"><ol>
               <li data-reponse="Forme">Zone 1</li></ol></div>
   Ordre     <div class="exo" data-type="ordre"><ol>
               <li>Étape 1 (dans le bon ordre : la page les mélange)</li></ol></div>
*/
(function(){
  "use strict";
  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */
  var exos = [].slice.call(document.querySelectorAll(".exo[data-type]"));
  var reussis = new Set();

  function el(tag, cls, txt){ var e=document.createElement(tag); if(cls)e.className=cls; if(txt!=null)e.textContent=txt; return e; }
  function retour(exo){
    var r = exo.querySelector(":scope > .retour");
    if(!r){ r = el("p","retour"); r.setAttribute("aria-live","polite"); exo.appendChild(r); }
    return r;
  }
  function dire(r, ok, txt){ r.className = "retour " + (ok ? "ok" : "ko"); r.textContent = txt; }
  function reussi(exo){ exo.classList.add("reussi"); reussis.add(exo); majScore(); }
  function majScore(){
    document.querySelectorAll(".score").forEach(function(s){
      s.textContent = T("Exercices réussis : ", "Exercises completed: ") + reussis.size + T(" sur ", " of ") + exos.length;
      s.classList.toggle("complet", reussis.size === exos.length);
    });
  }
  function melanger(a){ for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;} return a; }

  var types = {
    qcm: function(exo){
      var r = retour(exo);
      exo.querySelectorAll(".choix button").forEach(function(b){
        b.type = "button";
        b.addEventListener("click", function(){
          if(b.hasAttribute("data-ok")){
            b.classList.add("bon");
            exo.querySelectorAll(".choix button").forEach(function(x){ x.disabled = true; });
            dire(r, true, T("Bravo ! ", "Well done! ") + (exo.dataset.explication || ""));
            reussi(exo);
          } else {
            b.classList.add("faux"); b.disabled = true;
            dire(r, false, b.dataset.indice || T("Pas tout à fait. Regarde encore et essaie une autre réponse.", "Not quite. Look again and try another answer."));
          }
        });
      });
    },

    vraifaux: function(exo){
      var items = [].slice.call(exo.querySelectorAll("li[data-reponse]"));
      var bons = 0;
      items.forEach(function(li){
        var zone = el("span","vf"), fb = el("span","retour");
        fb.setAttribute("aria-live","polite");
        ["vrai","faux"].forEach(function(v){
          var b = el("button", null, v === "vrai" ? T("Vrai", "True") : T("Faux", "False")); b.type = "button";
          b.addEventListener("click", function(){
            if(v === li.dataset.reponse){
              b.classList.add("bon");
              zone.querySelectorAll("button").forEach(function(x){ x.disabled = true; });
              dire(fb, true, T("Oui ! ", "Yes! ") + (li.dataset.explication || ""));
              if(++bons === items.length) reussi(exo);
            } else {
              b.classList.add("faux"); b.disabled = true;
              dire(fb, false, T("Non… relis bien l'affirmation.", "No… read the statement again carefully."));
            }
          });
          zone.appendChild(b);
        });
        li.appendChild(zone); li.appendChild(fb);
      });
    },

    associer: function(exo){
      var options = (exo.dataset.options || "").split("|");
      var items = [].slice.call(exo.querySelectorAll("li[data-reponse]"));
      items.forEach(function(li){
        var s = el("select"); s.setAttribute("aria-label", T("Réponse pour : ", "Answer for: ") + li.textContent.trim());
        s.appendChild(el("option", null, T("— choisis —", "— choose —"))).value = "";
        options.forEach(function(o){ var op = el("option", null, o); op.value = o; s.appendChild(op); });
        s.addEventListener("change", function(){ li.classList.remove("bon","faux"); });
        li.appendChild(s);
      });
      var b = el("button","verifier",T("Vérifier", "Check")); b.type = "button";
      var r = retour(exo);
      exo.insertBefore(b, r);
      b.addEventListener("click", function(){
        var n = 0;
        items.forEach(function(li){
          var v = li.querySelector("select").value, ok = v === li.dataset.reponse;
          li.classList.toggle("bon", ok); li.classList.toggle("faux", !ok && v !== "");
          if(ok) n++;
        });
        if(n === items.length){ dire(r, true, T("Tout est juste ! ", "All correct! ") + (exo.dataset.explication || "")); reussi(exo); }
        else dire(r, false, n + T(" bonne(s) réponse(s) sur ", " correct answer(s) out of ") + items.length + T(". Corrige les cases en rouge ou vides.", ". Fix the boxes in red or left empty."));
      });
    },

    ordre: function(exo){
      var ol = exo.querySelector("ol");
      var juste = [].slice.call(ol.children).map(function(li){ return li.textContent.trim(); });
      var lis = melanger([].slice.call(ol.children));
      lis.forEach(function(li){
        var h = el("button","monter","▲"), d = el("button","descendre","▼");
        h.type = d.type = "button"; h.setAttribute("aria-label",T("Monter","Move up")); d.setAttribute("aria-label",T("Descendre","Move down"));
        h.addEventListener("click", function(){ if(li.previousElementSibling) ol.insertBefore(li, li.previousElementSibling); });
        d.addEventListener("click", function(){ if(li.nextElementSibling) ol.insertBefore(li.nextElementSibling, li); });
        var t = el("span","texte"); while(li.firstChild) t.appendChild(li.firstChild);
        li.appendChild(t); li.appendChild(h); li.appendChild(d);
        ol.appendChild(li);
      });
      var b = el("button","verifier",T("Vérifier l'ordre", "Check the order")); b.type = "button";
      var r = retour(exo); exo.insertBefore(b, r);
      b.addEventListener("click", function(){
        var actuel = [].slice.call(ol.children).map(function(li){ return li.querySelector(".texte").textContent.trim(); });
        var ok = actuel.every(function(t,i){ return t === juste[i]; });
        if(ok){ dire(r, true, T("C'est le bon ordre ! ", "That's the right order! ") + (exo.dataset.explication || "")); reussi(exo); }
        else dire(r, false, T("Pas encore. Déplace les étapes avec les flèches.", "Not yet. Move the steps with the arrows."));
      });
    }
  };

  exos.forEach(function(exo){ var f = types[exo.dataset.type]; if(f) f(exo); });
  majScore();
})();
