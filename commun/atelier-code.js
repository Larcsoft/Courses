/* Atelier de code : le code à gauche, le résultat en direct à droite (tous les cours).
   Rien n'est enregistré (aucune donnée d'élève) : l'élève copie son code dans son propre fichier.
   Le résultat s'affiche dans un cadre « bac à sable » : aucun script ne peut s'y exécuter.

   Dans une page :
     <div class="atelier" data-titre="Ma page"><textarea>…code de départ…</textarea></div>
   ou, pour partir du squelette de page + des composants (comme le fera l'élève) :
     <div class="atelier" data-titre="Ma page" data-composants="en-tete carte"></div>
   Options : data-hauteur="460" (en pixels).

   Utilisé aussi par la boîte à composants : window.AtelierCode.monter(div, code),
   AtelierCode.assembler(["en-tete","carte"]) → promesse du code complet, AtelierCode.surligner(code). */
(function(){
  "use strict";
  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */
  var SITE = "https://larcsoft.github.io/Courses/";

  function esc(s){ return s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;"); }

  /* ---------- coloration du code (HTML + CSS dans la balise <style>) ---------- */
  function attrs(a){
    var out = "", last = 0;
    a.replace(/([\w:-]+)(?:(\s*=\s*)("[^"]*"?|'[^']*'?|[^\s>]+))?/g, function(m, n, eq, v, i){
      out += esc(a.slice(last, i)) + '<span class="c-att">' + esc(n) + "</span>" + (eq ? esc(eq) + '<span class="c-val">' + esc(v) + "</span>" : "");
      last = i + m.length; return m;
    });
    return out + esc(a.slice(last));
  }
  function css(s){
    var out = "", last = 0;
    s.replace(/(\/\*[\s\S]*?(?:\*\/|$))|([^{}\/;]+)(?=\{)|(--[\w-]+|[a-z-]+)(?=\s*:[^{]*?[;}\n])/gi, function(m, com, sel, prop, i){
      out += esc(s.slice(last, i));
      if(com) out += '<span class="c-com">' + esc(com) + "</span>";
      else if(sel) out += '<span class="c-sel">' + esc(sel) + "</span>";
      else out += '<span class="' + (prop.indexOf("--") === 0 ? "c-var" : "c-prop") + '">' + esc(prop) + "</span>";
      last = i + m.length; return m;
    });
    out += esc(s.slice(last));
    return out.replace(/var\((--[\w-]+)\)/g, 'var(<span class="c-var">$1</span>)');
  }
  function html(s){
    var out = "", last = 0;
    s.replace(/(<!--[\s\S]*?(?:-->|$))|(<\/?)([a-zA-Z][\w-]*|!DOCTYPE)([^>]*)(>?)/g, function(m, com, ouv, nom, at, fer, i){
      out += esc(s.slice(last, i));
      if(com) out += '<span class="c-com">' + esc(com) + "</span>";
      else out += '<span class="c-bal">' + esc(ouv + nom) + "</span>" + attrs(at) + '<span class="c-bal">' + esc(fer) + "</span>";
      last = i + m.length; return m;
    });
    return out + esc(s.slice(last));
  }
  function surligner(code){
    if(!/<[a-zA-Z!\/]/.test(code)) return css(code);   /* que du CSS */
    var out = "", last = 0;
    code.replace(/(<style[^>]*>)([\s\S]*?)(<\/style>|$)/gi, function(m, o, c, f, i){
      out += html(code.slice(last, i)) + html(o) + css(c) + html(f);
      last = i + m.length; return m;
    });
    return out + html(code.slice(last));
  }

  /* ---------- composants : lecture des fichiers et assemblage dans le squelette ---------- */
  function dossier(){ return (window.COMPOSANTS && COMPOSANTS.dossier) || "composants/"; }
  var cache = {};
  function charger(nom){
    var url = dossier() + nom + ".html";
    if(!cache[url]) cache[url] = fetch(url).then(function(r){ if(!r.ok) throw new Error(url); return r.text(); });
    return cache[url];
  }
  /* Un fichier composant = un commentaire de présentation, puis <style>…</style>, puis le HTML */
  function lire(texte){
    var info = {}, m = texte.match(/^\s*<!--([\s\S]*?)-->/);
    if(m) m[1].split("\n").forEach(function(l){ var p = l.match(/^\s*([^:]{2,30}?)\s*:\s*(.+)$/); if(p) info[p[1].trim()] = p[2].trim(); });
    var st = texte.match(/<style>\n?([\s\S]*?)\n?<\/style>/);
    var cssTxt = st ? st[1] : "";
    var htmlTxt = texte.replace(/^\s*<!--[\s\S]*?-->/, "").replace(st ? st[0] : "", "")
      .replace(/<!-- (🧱 (?:LE|THE) HTML|🎨 (?:LE|THE) CSS)[^\n]*-->\n?/g, "").trim();
    return { info: info, css: cssTxt, html: htmlTxt };
  }
  var MARQUE_CSS = /(\/\* 📋 (?:COLLE LE|PASTE THE) CSS[^\n]*\n)/, MARQUE_HTML = /(<!-- 📋 (?:COLLE LE|PASTE THE) HTML[^\n]*\n)/;
  function inserer(squelette, morceaux){
    var c = "", h = "";
    morceaux.forEach(function(p){ c += "\n" + p.css + "\n"; h += "\n" + p.html + "\n"; });
    return squelette.replace(MARQUE_CSS, function(x){ return x + c.replace(/^\n/, ""); })
                    .replace(MARQUE_HTML, function(x){ return x + h.replace(/^\n/, ""); });
  }
  function assembler(noms){
    return Promise.all([charger("squelette")].concat(noms.map(charger))).then(function(t){
      return inserer(t[0], t.slice(1).map(lire));
    });
  }
  /* Les images d'exemple ont une adresse complète (pour marcher chez l'élève) ; ici on les lit sur le même site */
  function racine(){
    var s = document.querySelector('script[src*="atelier-code.js"]');
    return s ? s.getAttribute("src").replace(/commun\/atelier-code\.js.*$/, "") : "";
  }
  /* Dans l'aperçu, une vidéo YouTube ne peut pas se lire (cadre protégé) : on montre sa place à la place */
  function videoApercu(m, id){
    var vide = /^(ID_DE_TA_VIDEO|YOUR_VIDEO_ID)$/.test(id);
    return '<div style="width:100%;aspect-ratio:16/9;border-radius:12px;background:#1B1F2E;color:#fff;display:grid;place-content:center;text-align:center;gap:6px;font:16px Arial,sans-serif;padding:16px">' +
      '<span style="font-size:48px">▶</span><b>' + (vide ? T("Ta vidéo s'affichera ici", "Your video will appear here") : T("Vidéo YouTube : ", "YouTube video: ") + esc(id)) + '</b><span style="opacity:.8">' +
      (vide ? T("Remplace ID_DE_TA_VIDEO par l'identifiant de ta vidéo.", "Replace YOUR_VIDEO_ID with the ID of your video.") : T("Elle se lira sur ton site publié.", "It will play on your published site.")) + "</span></div>";
  }
  function pourApercu(code){
    return code.split(SITE).join(new URL(racine(), location.href).href)
      .replace(/<iframe[^>]*src="https?:\/\/(?:www\.)?youtube(?:-nocookie)?\.com\/embed\/([^"?&\/]*)[^"]*"[^>]*>\s*<\/iframe>/gi, videoApercu);
  }

  /* ---------- les couleurs du site (partagées par tous les ateliers de la page) ---------- */
  var POLICES = [['Georgia, serif',T('Georgia (classique)','Georgia (classic)')],['Verdana, sans-serif','Verdana (simple)'],['"Trebuchet MS", sans-serif',T('Trebuchet (moderne)','Trebuchet (modern)')],['"Comic Sans MS", cursive',T('Comic Sans (ludique)','Comic Sans (playful)')],['"Courier New", monospace',T('Courier (machine à écrire)','Courier (typewriter)')]];
  var REGLAGES = [
    { v:T("--couleur-principale", "--main-colour"),   t:T("Couleur principale", "Main colour"),   val:"#204394", depart:"#204394" },
    { v:T("--couleur-accent", "--accent-colour"),     t:T("Couleur d'accent", "Accent colour"),   val:"#E07B12", depart:"#E07B12" },
    { v:T("--couleur-fond", "--background-colour"),   t:T("Fond de la page", "Page background"),  val:"#F4F6FA", depart:"#F4F6FA" },
    { v:T("--police-titres", "--heading-font"),       t:T("Police des titres", "Heading font"),   val:POLICES[0][0], depart:POLICES[0][0], police:true }
  ];
  var abonnes = [];
  function appliquer(code){
    REGLAGES.forEach(function(r){ code = code.replace(new RegExp("(" + r.v + ":\\s*)[^;]+;"), function(m, d){ return d + r.val + ";"; }); });
    return code;
  }
  function changer(){ abonnes.forEach(function(f){ f(); }); }
  /* Des pastilles de couleur et une liste de polices : l'élève choisit sans toucher au code */
  function pastilles(zone){
    zone.classList.add("pastilles");
    zone.innerHTML = REGLAGES.map(function(r, i){
      return '<label><span>' + r.t + '</span>' + (r.police
        ? '<select data-i="' + i + '">' + POLICES.map(function(p){ return "<option value='" + p[0] + "' style='font-family:" + p[0] + "'>" + p[1] + "</option>"; }).join("") + "</select>"
        : '<input type="color" data-i="' + i + '">') + "</label>";
    }).join("");
    function lireValeurs(){ zone.querySelectorAll("[data-i]").forEach(function(c){ c.value = REGLAGES[+c.dataset.i].val; }); }
    lireValeurs(); abonnes.push(lireValeurs);
    zone.addEventListener("input", function(e){ var c = e.target.closest("[data-i]"); if(!c) return; REGLAGES[+c.dataset.i].val = c.value; changer(); });
  }

  /* ---------- l'atelier ----------
     Mode normal : le code complet de la page.
     Mode simple (opts.simple) : l'élève ne voit que le code des composants ; le squelette est caché
     mais il est ajouté quand on copie (« Copier ma page complète »). Couleurs choisies par pastilles. */
  function monter(boite, code, opts){
    opts = opts || {};
    var depart = code, simple = !!opts.simple;
    boite.classList.add("atelier-pret");
    boite.classList.toggle("atelier-simple", simple);
    boite.style.setProperty("--h", (+boite.dataset.hauteur || 460) + "px");
    boite.innerHTML =
      '<div class="at-barre"><b class="at-titre"></b>' +
      '<button type="button" data-a="recommencer" title="' + T("Revenir au code de départ", "Go back to the starting code") + '">↺ ' + T("Recommencer", "Start again") + '</button>' +
      '<button type="button" data-a="copier" class="at-principal">📋 ' + (simple ? T("Copier ma page complète", "Copy my whole page") : T("Copier tout le code", "Copy all the code")) + '</button>' +
      '<button type="button" data-a="agrandir" aria-pressed="false">⤢ ' + T("Agrandir", "Enlarge") + '</button></div>' +
      (simple ? '<div class="at-pastilles"></div>' : "") +
      '<div class="at-zones"><div class="at-code"><span class="at-leg">' + (simple ? T("Le code de tes composants", "The code of your components") : T("Ton code", "Your code")) + '</span><div class="at-ed"><pre aria-hidden="true"><code></code></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="' + T("Code HTML et CSS", "HTML and CSS code") + '"></textarea></div></div>' +
      '<div class="at-rendu"><span class="at-leg">' + T("Le résultat, en direct", "The result, live") + '</span><iframe sandbox title="' + T("Résultat du code", "Result of the code") + '"></iframe></div></div>' +
      '<p class="at-msg" aria-live="polite"></p>';
    boite.querySelector(".at-titre").textContent = boite.dataset.titre || T("Atelier de code", "Code workshop");
    var ta = boite.querySelector("textarea"), pre = boite.querySelector("pre code"), fr = boite.querySelector("iframe"), msg = boite.querySelector(".at-msg"), minuteur;
    function pageComplete(){ return simple ? appliquer(inserer(opts.squelette, [lire(ta.value)])) : ta.value; }
    function majCouleurs(){ pre.innerHTML = surligner(ta.value) + "\n"; }
    function majRendu(){ fr.srcdoc = pourApercu(pageComplete()); }
    function defiler(){ pre.parentNode.scrollTop = ta.scrollTop; pre.parentNode.scrollLeft = ta.scrollLeft; }
    if(simple){ pastilles(boite.querySelector(".at-pastilles")); abonnes.push(majRendu); }
    ta.value = code; majCouleurs(); majRendu();
    ta.addEventListener("input", function(){ majCouleurs(); defiler(); clearTimeout(minuteur); minuteur = setTimeout(majRendu, 300); });
    ta.addEventListener("scroll", defiler);
    ta.addEventListener("keydown", function(e){
      if(e.key === "Tab" && !e.shiftKey){ e.preventDefault(); document.execCommand ? document.execCommand("insertText", false, "  ") : null; }
      if(e.key === "Escape") ta.blur();   /* pour sortir de la zone de code au clavier */
    });
    boite.querySelector(".at-barre").addEventListener("click", function(e){
      var b = e.target.closest("button"); if(!b) return;
      if(b.dataset.a === "recommencer"){ ta.value = depart; majCouleurs(); majRendu(); msg.textContent = T("Le code de départ est revenu.", "The starting code is back."); }
      if(b.dataset.a === "copier") copier(pageComplete(), msg, simple
        ? T("Ta page complète est copiée ! Colle-la dans un fichier vide (par exemple accueil.html) ou dans Google Sites (Intégrer > Code d'intégration).", "Your whole page is copied! Paste it into an empty file (for example home.html) or into Google Sites (Embed > Embed code).")
        : T("Code copié ! Colle-le dans ton fichier (Ctrl + V).", "Code copied! Paste it into your file (Ctrl + V)."));
      if(b.dataset.a === "agrandir"){ var on = boite.classList.toggle("at-grand"); b.setAttribute("aria-pressed", on); b.textContent = on ? T("⤡ Réduire", "⤡ Reduce") : T("⤢ Agrandir", "⤢ Enlarge"); document.documentElement.classList.toggle("at-bloque", on); }
    });
    return { textarea: ta };
  }
  /* Le code « simple » de plusieurs composants : tous les HTML d'abord (ce que l'élève change le plus), puis un seul <style> */
  function codeSimple(morceaux){
    return T("<!-- 🧱 LE HTML : ce qu'il y a. Change les textes et les images ici. -->\n", "<!-- 🧱 THE HTML: what there is. Change the texts and the images here. -->\n") + morceaux.map(function(p){ return p.html; }).join("\n\n") +
      T("\n\n<!-- 🎨 LE CSS : à quoi ça ressemble. Change les lignes ✏️. -->\n<style>\n", "\n\n<!-- 🎨 THE CSS: what it looks like. Change the ✏️ lines. -->\n<style>\n") + morceaux.map(function(p){ return p.css; }).join("\n\n") + "\n</style>\n";
  }
  function monterSimple(boite, noms){
    boite.innerHTML = '<p class="at-msg">' + T("Chargement de l'atelier…", "Loading the workshop…") + '</p>';
    return Promise.all([charger("squelette")].concat(noms.map(charger))).then(function(t){
      monter(boite, codeSimple(t.slice(1).map(lire)), { simple:true, squelette:t[0] });
    }, function(){ boite.innerHTML = '<p class="at-msg">' + T("L'atelier n'a pas pu se charger. Recharge la page.", "The workshop could not load. Reload the page.") + '</p>'; });
  }
  function copier(texte, msg, ok){
    function repli(){ var t = document.createElement("textarea"); t.value = texte; document.body.appendChild(t); t.select(); try{ document.execCommand("copy"); if(msg) msg.textContent = ok; }catch(e){ if(msg) msg.textContent = T("Sélectionne le code puis Ctrl + C.", "Select the code then Ctrl + C."); } t.remove(); }
    if(navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(texte).then(function(){ if(msg) msg.textContent = ok; }, repli); else repli();
  }

  window.AtelierCode = { monterSimple: monterSimple, pastilles: pastilles, appliquer: appliquer, reglages: REGLAGES, abonner: function(f){ abonnes.push(f); }, monter: monter, assembler: assembler, charger: charger, lire: lire, inserer: inserer, surligner: surligner, copier: copier, pourApercu: pourApercu };

  document.querySelectorAll(".atelier").forEach(function(b){
    if(b.dataset.composants && b.hasAttribute("data-simple")) monterSimple(b, b.dataset.composants.split(/\s+/));
    else if(b.dataset.composants){
      b.innerHTML = '<p class="at-msg">' + T("Chargement de l'atelier…", "Loading the workshop…") + '</p>';
      assembler(b.dataset.composants.split(/\s+/)).then(function(code){ monter(b, code); }, function(){
        b.innerHTML = '<p class="at-msg">' + T("L'atelier n'a pas pu se charger. Recharge la page.", "The workshop could not load. Reload the page.") + '</p>';
      });
    } else if(!b.hasAttribute("data-simple")){   /* un atelier simple sans composants est monté par un autre script */
      var t = b.querySelector("textarea");
      monter(b, t ? t.value.replace(/^\n/, "") : "");
    }
  });
  /* Aperçus simples : <iframe data-apercu="en-tete menu carte"></iframe> (squelette + composants, sans le code) */
  document.querySelectorAll("iframe[data-apercu]").forEach(function(f){
    f.setAttribute("sandbox", "allow-same-origin");
    f.addEventListener("load", function(){ try{ if(f.dataset.auto !== "non"){ f.style.height = "0px"; f.style.height = f.contentDocument.documentElement.scrollHeight + "px"; } }catch(e){} });
    assembler(f.dataset.apercu.split(/\s+/)).then(function(code){ f._code = code; f.srcdoc = pourApercu(appliquer(code)); });
    abonnes.push(function(){ if(f._code) f.srcdoc = pourApercu(appliquer(f._code)); });
  });
  /* Coloration des blocs <pre class="code" data-colorer> de la page */
  document.querySelectorAll("pre.code[data-colorer] code").forEach(function(c){ c.innerHTML = surligner(c.textContent); });
})();
