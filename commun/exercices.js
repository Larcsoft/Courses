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
      s.textContent = "Exercices réussis : " + reussis.size + " sur " + exos.length;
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
            dire(r, true, "Bravo ! " + (exo.dataset.explication || ""));
            reussi(exo);
          } else {
            b.classList.add("faux"); b.disabled = true;
            dire(r, false, b.dataset.indice || "Pas tout à fait. Regarde encore et essaie une autre réponse.");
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
          var b = el("button", null, v === "vrai" ? "Vrai" : "Faux"); b.type = "button";
          b.addEventListener("click", function(){
            if(v === li.dataset.reponse){
              b.classList.add("bon");
              zone.querySelectorAll("button").forEach(function(x){ x.disabled = true; });
              dire(fb, true, "Oui ! " + (li.dataset.explication || ""));
              if(++bons === items.length) reussi(exo);
            } else {
              b.classList.add("faux"); b.disabled = true;
              dire(fb, false, "Non… relis bien l'affirmation.");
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
        var s = el("select"); s.setAttribute("aria-label", "Réponse pour : " + li.textContent.trim());
        s.appendChild(el("option", null, "— choisis —")).value = "";
        options.forEach(function(o){ var op = el("option", null, o); op.value = o; s.appendChild(op); });
        s.addEventListener("change", function(){ li.classList.remove("bon","faux"); });
        li.appendChild(s);
      });
      var b = el("button","verifier","Vérifier"); b.type = "button";
      var r = retour(exo);
      exo.insertBefore(b, r);
      b.addEventListener("click", function(){
        var n = 0;
        items.forEach(function(li){
          var v = li.querySelector("select").value, ok = v === li.dataset.reponse;
          li.classList.toggle("bon", ok); li.classList.toggle("faux", !ok && v !== "");
          if(ok) n++;
        });
        if(n === items.length){ dire(r, true, "Tout est juste ! " + (exo.dataset.explication || "")); reussi(exo); }
        else dire(r, false, n + " bonne(s) réponse(s) sur " + items.length + ". Corrige les cases en rouge ou vides.");
      });
    },

    ordre: function(exo){
      var ol = exo.querySelector("ol");
      var juste = [].slice.call(ol.children).map(function(li){ return li.textContent.trim(); });
      var lis = melanger([].slice.call(ol.children));
      lis.forEach(function(li){
        var h = el("button","monter","▲"), d = el("button","descendre","▼");
        h.type = d.type = "button"; h.setAttribute("aria-label","Monter"); d.setAttribute("aria-label","Descendre");
        h.addEventListener("click", function(){ if(li.previousElementSibling) ol.insertBefore(li, li.previousElementSibling); });
        d.addEventListener("click", function(){ if(li.nextElementSibling) ol.insertBefore(li.nextElementSibling, li); });
        var t = el("span","texte"); while(li.firstChild) t.appendChild(li.firstChild);
        li.appendChild(t); li.appendChild(h); li.appendChild(d);
        ol.appendChild(li);
      });
      var b = el("button","verifier","Vérifier l'ordre"); b.type = "button";
      var r = retour(exo); exo.insertBefore(b, r);
      b.addEventListener("click", function(){
        var actuel = [].slice.call(ol.children).map(function(li){ return li.querySelector(".texte").textContent.trim(); });
        var ok = actuel.every(function(t,i){ return t === juste[i]; });
        if(ok){ dire(r, true, "C'est le bon ordre ! " + (exo.dataset.explication || "")); reussi(exo); }
        else dire(r, false, "Pas encore. Déplace les étapes avec les flèches.");
      });
    }
  };

  exos.forEach(function(exo){ var f = types[exo.dataset.type]; if(f) f(exo); });
  majScore();
})();
