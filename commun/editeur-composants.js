/* L'éditeur de composants : un petit outil de code qui ne gère que des composants.
   À gauche : ma page = la liste des blocs (ajouter, monter, descendre, supprimer), les couleurs.
   Au milieu : le code du bloc choisi, en deux onglets (HTML = textes et images, CSS = style).
   À droite : la page en direct ; un clic sur une partie de la page choisit son bloc.
   « Copier ma page complète » donne la page entière (squelette + couleurs + blocs).
   Le travail est gardé dans CE navigateur seulement (localStorage) : rien n'est envoyé.
   Utilise commun/atelier-code.js (lecture des composants, couleurs, coloration) et window.COMPOSANTS (liste.js). */
(function(){
  "use strict";
  var A = window.AtelierCode, C = window.COMPOSANTS, app = document.getElementById("editeur");
  if(!A || !C || !app) return;
  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */
  function I(info, fr, en){ return info[fr] || info[en] || ""; }   /* commentaire du composant : clés françaises ou anglaises */
  var dansApercu = false, CLE = T("editeur-composants-v1", "editeur-composants-en-v1"), squelette = "", modeles = {}, blocs = [], ici = 0, onglet = "html", historique = [];
  function esc(t){ var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  var $ = function(s){ return app.querySelector(s); };

  app.innerHTML = EN ?
    '<div class="ed-barre">' +
      '<label class="ed-choix">📄 I am making the page <select id="ed-modele" aria-label="Page to make"></select></label>' +
      '<button type="button" data-a="ouvrir" title="Paste back a page already saved">📂 Open my page</button>' +
      '<button type="button" data-a="annuler" title="Undo the last action">↶ Undo</button>' +
      '<button type="button" data-a="copier" class="ed-principal">📋 Copy my whole page</button>' +
      '<button type="button" data-a="vscode">❓ What next? Move to VS Code</button>' +
    '</div>' +
    '<p class="at-msg ed-msg" aria-live="polite"></p>' +
    '<div class="ed-zones">' +
      '<aside class="ed-gauche">' +
        '<h2>My page</h2><ol class="ed-blocs"></ol>' +
        '<details class="ed-ajout" open><summary>＋ Add a component</summary><div class="ed-palette"></div></details>' +
        '<div class="ed-couleurs"><h2>🎨 My colours</h2><div class="ed-pastilles"></div></div>' +
      '</aside>' +
      '<section class="ed-milieu" aria-label="Code of the chosen block">' +
        '<div class="ed-titre-bloc"></div>' +
        '<div class="ed-onglets" role="tablist">' +
          '<button type="button" role="tab" data-o="html">🧱 Texts and images <small>HTML</small></button>' +
          '<button type="button" role="tab" data-o="css">🎨 Style <small>CSS</small></button></div>' +
        '<p class="ed-aide"></p>' +
        '<div class="at-ed ed-code"><pre aria-hidden="true"><code></code></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Code of the block"></textarea></div>' +
      '</section>' +
      '<section class="ed-droite" aria-label="My page live"><span class="at-leg">My page, live · click on a part to change it</span><iframe sandbox="allow-same-origin" title="My page live"></iframe></section>' +
    '</div>' :
    '<div class="ed-barre">' +
      '<label class="ed-choix">📄 Je fabrique la page <select id="ed-modele" aria-label="Page à fabriquer"></select></label>' +
      '<button type="button" data-a="ouvrir" title="Recoller une page déjà enregistrée">📂 Ouvrir ma page</button>' +
      '<button type="button" data-a="annuler" title="Annuler la dernière action">↶ Annuler</button>' +
      '<button type="button" data-a="copier" class="ed-principal">📋 Copier ma page complète</button>' +
      '<button type="button" data-a="vscode">❓ Et après ? Passer dans VS Code</button>' +
    '</div>' +
    '<p class="at-msg ed-msg" aria-live="polite"></p>' +
    '<div class="ed-zones">' +
      '<aside class="ed-gauche">' +
        '<h2>Ma page</h2><ol class="ed-blocs"></ol>' +
        '<details class="ed-ajout" open><summary>＋ Ajouter un composant</summary><div class="ed-palette"></div></details>' +
        '<div class="ed-couleurs"><h2>🎨 Mes couleurs</h2><div class="ed-pastilles"></div></div>' +
      '</aside>' +
      '<section class="ed-milieu" aria-label="Code du bloc choisi">' +
        '<div class="ed-titre-bloc"></div>' +
        '<div class="ed-onglets" role="tablist">' +
          '<button type="button" role="tab" data-o="html">🧱 Textes et images <small>HTML</small></button>' +
          '<button type="button" role="tab" data-o="css">🎨 Style <small>CSS</small></button></div>' +
        '<p class="ed-aide"></p>' +
        '<div class="at-ed ed-code"><pre aria-hidden="true"><code></code></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Code du bloc"></textarea></div>' +
      '</section>' +
      '<section class="ed-droite" aria-label="Ma page en direct"><span class="at-leg">Ma page, en direct · clique sur une partie pour la modifier</span><iframe sandbox="allow-same-origin" title="Ma page en direct"></iframe></section>' +
    '</div>';

  var ta = $("textarea"), pre = $("pre code"), fr = $("iframe"), msg = $(".ed-msg"), minuteur;
  A.pastilles($(".ed-pastilles"));

  /* ---------- sauvegarde dans ce navigateur ---------- */
  function garder(){
    try{ localStorage.setItem(CLE, JSON.stringify({ blocs: blocs, ici: ici, couleurs: A.reglages.map(function(r){ return r.val; }), modele: $("#ed-modele").value })); }catch(e){}
  }
  function relire(){
    try{ var d = JSON.parse(localStorage.getItem(CLE) || "null"); if(d && d.blocs && d.blocs.length) return d; }catch(e){}
    return null;
  }
  function memoriser(){ historique.push(JSON.stringify({ blocs: blocs, ici: ici })); if(historique.length > 40) historique.shift(); }

  /* ---------- un bloc = une copie d'un composant ---------- */
  function nouveauBloc(id){ var m = modeles[id]; return { id: id, nom: I(m.info, "Composant", "Component") || id, html: m.html, css: m.css }; }
  function emoji(id){ return { "en-tete":"📄", "menu":"🧭", "pied":"🔚", "texte-image":"🖼️", "carte":"🃏", "video":"🎬", "regle":"🤝", "messages":"💛", "header":"📄", "footer":"🔚", "text-image":"🖼️", "card":"🃏", "rule":"🤝" }[id] || "🧩"; }

  /* ---------- affichage ---------- */
  function listeBlocs(){
    $(".ed-blocs").innerHTML = blocs.map(function(b, i){
      return '<li class="' + (i === ici ? "ici" : "") + '"><button type="button" class="ed-nom" data-b="' + i + '"' + (i === ici ? ' aria-current="true"' : "") + ">" + emoji(b.id) + " " + esc(b.nom) + "</button>" +
        '<span class="ed-outils"><button type="button" data-m="-1" data-b="' + i + '" title="' + T("Monter", "Move up") + '" aria-label="' + T("Monter ", "Move up ") + esc(b.nom) + '"' + (i === 0 ? " disabled" : "") + ">▲</button>" +
        '<button type="button" data-m="1" data-b="' + i + '" title="' + T("Descendre", "Move down") + '" aria-label="' + T("Descendre ", "Move down ") + esc(b.nom) + '"' + (i === blocs.length - 1 ? " disabled" : "") + ">▼</button>" +
        '<button type="button" data-x data-b="' + i + '" title="' + T("Enlever", "Remove") + '" aria-label="' + T("Enlever ", "Remove ") + esc(b.nom) + '">✕</button></span></li>';
    }).join("") || T('<li class="ed-vide">Ta page est vide : ajoute un composant ci-dessous.</li>', '<li class="ed-vide">Your page is empty: add a component below.</li>');
  }
  function editeur(){
    var b = blocs[ici];
    app.querySelectorAll("[data-o]").forEach(function(x){ x.setAttribute("aria-selected", x.dataset.o === onglet); });
    if(!b){ ta.value = ""; ta.disabled = true; $(".ed-titre-bloc").textContent = T("Aucun bloc choisi", "No block chosen"); pre.innerHTML = ""; $(".ed-aide").textContent = ""; return; }
    ta.disabled = false;
    $(".ed-titre-bloc").innerHTML = T("Tu modifies : <b>", "You are changing: <b>") + emoji(b.id) + " " + esc(b.nom) + "</b>";
    var m = modeles[b.id];
    $(".ed-aide").textContent = onglet === "html"
      ? T("Change les textes entre les balises, et les images (src = l'adresse, alt = la description).", "Change the texts between the tags, and the images (src = the address, alt = the description).")
      : T("Change les valeurs des lignes ✏️. Les couleurs et la police viennent de « Mes couleurs ».", "Change the values of the ✏️ lines. The colours and the font come from “My colours”.");
    if(m && I(m.info, "Défi", "Challenge")) $(".ed-aide").textContent += T("  🎯 Défi : ", "  🎯 Challenge: ") + I(m.info, "Défi", "Challenge");
    ta.value = b[onglet]; colorer(); ta.scrollTop = 0;
  }
  function colorer(){ pre.innerHTML = (onglet === "css" ? A.surligner("<style>\n" + ta.value + "\n</style>").replace(/^.*?\n/, "").replace(/\n[^\n]*$/, "") : A.surligner(ta.value)) + "\n"; }
  function pageComplete(){ return A.appliquer(A.inserer(squelette, blocs)); }
  function rendre(){
    var y = 0; try{ y = fr.contentWindow.scrollY; }catch(e){}
    fr.onload = function(){
      try{
        var d = fr.contentDocument, st = d.createElement("style");
        st.textContent = "[data-ed]{cursor:pointer}[data-ed]:hover{outline:3px dashed #25AAE2;outline-offset:-3px}[data-ed].ed-ici{outline:3px solid #E07B12;outline-offset:-3px}";
        d.head.appendChild(st);
        [].slice.call(d.body.children).forEach(function(el, i){
          if(i >= blocs.length) return;
          el.setAttribute("data-ed", i); if(i === ici) el.classList.add("ed-ici");
          el.addEventListener("click", function(e){ e.preventDefault(); dansApercu = true; choisir(i); }, true);
        });
        fr.contentWindow.scrollTo(0, y);
      }catch(e){}
    };
    fr.srcdoc = A.pourApercu(pageComplete());
  }
  function tout(){ listeBlocs(); editeur(); rendre(); garder(); }
  function choisir(i){
    ici = i; listeBlocs(); editeur(); garder();
    try{ [].slice.call(fr.contentDocument.querySelectorAll("[data-ed]")).forEach(function(el){ el.classList.toggle("ed-ici", +el.dataset.ed === i); if(+el.dataset.ed === i && !dansApercu) el.scrollIntoView({ block:"nearest", behavior:"smooth" }); }); }catch(e){}
    dansApercu = false;
  }

  /* ---------- actions ---------- */
  ta.addEventListener("input", function(){
    if(!blocs[ici]) return;
    blocs[ici][onglet] = ta.value; colorer();
    clearTimeout(minuteur); minuteur = setTimeout(function(){ rendre(); garder(); }, 300);
  });
  ta.addEventListener("scroll", function(){ pre.parentNode.scrollTop = ta.scrollTop; pre.parentNode.scrollLeft = ta.scrollLeft; });
  ta.addEventListener("keydown", function(e){
    if(e.key === "Tab" && !e.shiftKey){ e.preventDefault(); if(document.execCommand) document.execCommand("insertText", false, "  "); }
    if(e.key === "Escape") ta.blur();
  });
  app.querySelector(".ed-onglets").addEventListener("click", function(e){ var b = e.target.closest("[data-o]"); if(b){ onglet = b.dataset.o; editeur(); } });
  $(".ed-blocs").addEventListener("click", function(e){
    var b = e.target.closest("button"); if(!b) return;
    var i = +b.dataset.b;
    if(b.classList.contains("ed-nom")) return choisir(i);
    memoriser();
    if(b.hasAttribute("data-x")){ var nom = blocs[i].nom; blocs.splice(i, 1); ici = Math.min(ici, blocs.length - 1); msg.textContent = T("« " + nom + " » enlevé. (↶ Annuler pour le remettre)", "“" + nom + "” removed. (↶ Undo to put it back)"); }
    else { var j = i + +b.dataset.m, t = blocs[i]; blocs[i] = blocs[j]; blocs[j] = t; ici = j; }
    tout();
  });
  $(".ed-palette").addEventListener("click", function(e){
    var b = e.target.closest("[data-id]"); if(!b) return;
    memoriser();
    var pos = blocs.length && blocs[blocs.length - 1].id === "pied" ? Math.min(ici + 1, blocs.length - 1) : ici + 1;
    blocs.splice(pos, 0, nouveauBloc(b.dataset.id)); ici = pos; onglet = "html";
    msg.textContent = T("« " + blocs[pos].nom + " » ajouté. Monte-le ou descends-le avec ▲ ▼.", "“" + blocs[pos].nom + "” added. Move it up or down with ▲ ▼."); tout();
  });
  app.querySelector(".ed-barre").addEventListener("click", function(e){
    var b = e.target.closest("button"); if(!b) return;
    if(b.dataset.a === "copier") A.copier(pageComplete(), msg, T("Ta page complète est copiée ! Colle-la dans un fichier vide (par exemple accueil.html) ou dans Google Sites (Intégrer > Code d'intégration).", "Your whole page is copied! Paste it into an empty file (for example home.html) or into Google Sites (Embed > Embed code)."));
    if(b.dataset.a === "vscode") fenetre("vscode");
    if(b.dataset.a === "ouvrir") fenetre("ouvrir");
    if(b.dataset.a === "annuler"){
      if(!historique.length){ msg.textContent = T("Rien à annuler.", "Nothing to undo."); return; }
      var d = JSON.parse(historique.pop()); blocs = d.blocs; ici = d.ici; msg.textContent = T("Action annulée.", "Action undone."); tout();
    }
  });
  $("#ed-modele").addEventListener("change", function(e){
    var p = C.pages[+e.target.value]; if(!p) return;
    memoriser();
    blocs = p.composants.map(nouveauBloc); ici = 0; onglet = "html";
    msg.textContent = T("Nouvelle page « " + p.titre.replace(/^\S+\s/, "") + " ». (↶ Annuler pour revenir à ta page d'avant)", "New page “" + p.titre.replace(/^\S+\s/, "") + "”. (↶ Undo to go back to your previous page)"); tout();
  });
  A.abonner(function(){ rendre(); garder(); });

  /* ---------- « Ouvrir ma page » : redécouper une page complète en blocs ---------- */
  var CLASSES = EN ? { "top":"header", "menu":"menu", "bottom":"footer", "text-image":"text-image", "cards":"card", "card":"card",
                  "video":"video", "rules":"rule", "rule":"rule", "messages":"messages", "message":"messages" }
                : { "entete":"en-tete", "menu":"menu", "pied":"pied", "texte-image":"texte-image", "cartes":"carte", "carte":"carte",
                  "video":"video", "regles":"regle", "regle":"regle", "messages":"messages", "message":"messages" };
  function idDeClasse(cls){ return CLASSES[(cls || "").trim().split(/\s+/)[0]] || null; }
  function decouper(page){
    var style = "", corps = "", m;
    /* le CSS : après la ligne 📋 si elle existe, sinon tout le contenu des balises <style> */
    var styles = page.match(/<style[^>]*>([\s\S]*?)<\/style>/gi) || [];
    styles.forEach(function(st){ var c = st.replace(/^<style[^>]*>/i, "").replace(/<\/style>$/i, ""); var i = c.search(/\/\* 📋 (COLLE LE|PASTE THE) CSS/); style += (i >= 0 ? c.slice(c.indexOf("\n", i) + 1) : c) + "\n"; });
    /* les couleurs du panneau de réglages */
    A.reglages.forEach(function(r){ var x = page.match(new RegExp(r.v + ":\\s*([^;]+);")); if(x) r.val = x[1].trim(); });
    m = page.match(/<body[^>]*>([\s\S]*?)<\/body>/i); corps = m ? m[1] : page.replace(/<style[\s\S]*?<\/style>/gi, "");
    corps = corps.replace(/<!--[\s\S]*?-->/g, "");
    /* le CSS découpé en morceaux « ===== Nom ===== » ; chaque morceau va au bloc dont il habille la classe */
    var morceaux = style.split(/(?=\/\* =====)/).map(function(t){ return t.trim(); }).filter(Boolean);
    var doc = new DOMParser().parseFromString("<body>" + corps + "</body>", "text/html");
    var nouveaux = [].slice.call(doc.body.children).map(function(el){
      var id = idDeClasse(el.getAttribute("class")), code = el.outerHTML.replace(/ ([a-z-]+)=""/g, " $1");   /* allowfullscreen="" → allowfullscreen */
      return id && modeles[id] ? { id:id, nom: I(modeles[id].info, "Composant", "Component") || id, html: code, css:"" } : { id:"perso", nom:T("Mon composant", "My component"), html: code, css:"" };
    });
    if(!nouveaux.length) return null;
    morceaux.forEach(function(c){
      var sel = c.replace(/\/\*[\s\S]*?\*\//g, "").match(/\.([\w-]+)/), id = sel ? idDeClasse(sel[1]) : null, cible = null;
      nouveaux.forEach(function(b){ if(!cible && id && b.id === id) cible = b; });
      if(!cible){ nouveaux.forEach(function(b){ if(!cible && sel && b.html.indexOf(sel[1]) >= 0) cible = b; }); }
      (cible || nouveaux[nouveaux.length - 1]).css += (cible && cible.css ? "\n\n" : "") + c;
    });
    nouveaux.forEach(function(b){ b.css = b.css.trim(); });
    return nouveaux;
  }

  /* ---------- les fenêtres « Passer dans VS Code » et « Ouvrir ma page » ---------- */
  var dlg;
  function fenetre(quoi){
    if(!dlg){ dlg = document.createElement("dialog"); dlg.className = "ed-dlg"; document.body.appendChild(dlg); }
    if(quoi === "vscode") dlg.innerHTML = EN ?
      '<h2>What next? Move to VS Code</h2>' +
      '<ol class="ed-etapes">' +
        '<li><b>Copy your page.</b> Click on <strong>📋 Copy my whole page</strong>.</li>' +
        '<li><b>Open your folder.</b> In VS Code: <strong>File &gt; Open Folder</strong>, then choose (or create) your folder <code>my-site</code>.</li>' +
        '<li><b>Create the file.</b> <strong>File &gt; New File</strong>, paste with <kbd>Ctrl</kbd> + <kbd>V</kbd>, then save with <kbd>Ctrl</kbd> + <kbd>S</kbd> with the name <code>home.html</code>. The name must end with <code>.html</code>, with no spaces or accents.</li>' +
        '<li><b>Look at your page with Live Server (recommended).</b> Right-click on <code>home.html</code>, then <strong>Open with Live Server</strong>. Not installed yet? <strong>Extensions</strong> tab (the 4 squares), search for “Live Server”, then <strong>Install</strong>. <em>Without Live Server: double-click on <code>home.html</code> in the file explorer.</em></li>' +
        '<li><b>Carry on in VS Code.</b> Change, save with <kbd>Ctrl</kbd> + <kbd>S</kbd>. With Live Server, the page updates by itself; otherwise, reload it with <kbd>F5</kbd>.</li>' +
      '</ol>' +
      '<p class="ed-astuce">💡 One page = one file: <code>home.html</code>, <code>passion.html</code>, <code>rules.html</code>, <code>messages.html</code>, all in the same folder. To come back to the editor, copy your whole file then click on <strong>📂 Open my page</strong>.</p>' +
      '<div class="ed-dlg-actions"><button type="button" data-f="fermer" class="ed-principal">Got it</button></div>' :
      '<h2>Et après ? Passer dans VS Code</h2>' +
      '<ol class="ed-etapes">' +
        '<li><b>Copie ta page.</b> Clique sur <strong>📋 Copier ma page complète</strong>.</li>' +
        '<li><b>Ouvre ton dossier.</b> Dans VS Code : <strong>Fichier &gt; Ouvrir le dossier</strong>, puis choisis (ou crée) ton dossier <code>mon-site</code>.</li>' +
        '<li><b>Crée le fichier.</b> <strong>Fichier &gt; Nouveau fichier</strong>, colle avec <kbd>Ctrl</kbd> + <kbd>V</kbd>, puis enregistre avec <kbd>Ctrl</kbd> + <kbd>S</kbd> sous le nom <code>accueil.html</code>. Le nom doit finir par <code>.html</code>, sans espace ni accent.</li>' +
        '<li><b>Regarde ta page avec Live Server (conseillé).</b> Clic droit sur <code>accueil.html</code>, puis <strong>Open with Live Server</strong>. Pas encore installé ? Onglet <strong>Extensions</strong> (les 4 carrés), cherche « Live Server », puis <strong>Installer</strong>. <em>Sans Live Server : double-clique sur <code>accueil.html</code> dans l\'explorateur de fichiers.</em></li>' +
        '<li><b>Continue dans VS Code.</b> Modifie, enregistre avec <kbd>Ctrl</kbd> + <kbd>S</kbd>. Avec Live Server, la page se met à jour toute seule ; sinon, recharge-la avec <kbd>F5</kbd>.</li>' +
      '</ol>' +
      '<p class="ed-astuce">💡 Une page = un fichier : <code>accueil.html</code>, <code>passion.html</code>, <code>regles.html</code>, <code>messages.html</code>, tous dans le même dossier. Pour revenir dans l\'éditeur, copie tout ton fichier puis clique sur <strong>📂 Ouvrir ma page</strong>.</p>' +
      '<div class="ed-dlg-actions"><button type="button" data-f="fermer" class="ed-principal">J\'ai compris</button></div>';
    else dlg.innerHTML = EN ?
      '<h2>📂 Open my page</h2>' +
      '<p>In VS Code, open your page, select all (<kbd>Ctrl</kbd> + <kbd>A</kbd>), copy (<kbd>Ctrl</kbd> + <kbd>C</kbd>) and paste here (<kbd>Ctrl</kbd> + <kbd>V</kbd>). The editor cuts it back into blocks.</p>' +
      '<textarea class="ed-coller" spellcheck="false" aria-label="Paste the code of your page here" placeholder="Paste all the code of your page here…"></textarea>' +
      '<p class="at-msg ed-dlg-msg" aria-live="polite"></p>' +
      '<div class="ed-dlg-actions"><button type="button" data-f="fermer">Cancel</button><button type="button" data-f="ouvrir" class="ed-principal">Open in the editor</button></div>' :
      '<h2>📂 Ouvrir ma page</h2>' +
      '<p>Dans VS Code, ouvre ta page, sélectionne tout (<kbd>Ctrl</kbd> + <kbd>A</kbd>), copie (<kbd>Ctrl</kbd> + <kbd>C</kbd>) et colle ici (<kbd>Ctrl</kbd> + <kbd>V</kbd>). L\'éditeur la redécoupe en blocs.</p>' +
      '<textarea class="ed-coller" spellcheck="false" aria-label="Colle ici le code de ta page" placeholder="Colle ici tout le code de ta page…"></textarea>' +
      '<p class="at-msg ed-dlg-msg" aria-live="polite"></p>' +
      '<div class="ed-dlg-actions"><button type="button" data-f="fermer">Annuler</button><button type="button" data-f="ouvrir" class="ed-principal">Ouvrir dans l\'éditeur</button></div>';
    dlg.onclick = function(e){
      var b = e.target.closest("[data-f]"); if(!b) return;
      if(b.dataset.f === "fermer") return dlg.close();
      var texte = dlg.querySelector(".ed-coller").value, nouveaux = texte.trim() ? decouper(texte) : null;
      if(!nouveaux){ dlg.querySelector(".ed-dlg-msg").textContent = T("Je ne trouve pas de page dans ce code. As-tu bien tout copié ?", "I cannot find a page in this code. Did you copy all of it?"); return; }
      memoriser(); blocs = nouveaux; ici = 0; onglet = "html";
      app.querySelectorAll(".ed-pastilles [data-i]").forEach(function(c){ c.value = A.reglages[+c.dataset.i].val; });
      msg.textContent = T("Ta page est ouverte : " + blocs.length + " blocs. (↶ Annuler pour revenir à la page d'avant)", "Your page is open: " + blocs.length + " blocks. (↶ Undo to go back to the previous page)");
      dlg.close(); tout();
    };
    dlg.showModal();
  }

  /* ---------- démarrage ---------- */
  Promise.all([A.charger("squelette")].concat(C.composants.map(A.charger))).then(function(t){
    squelette = t[0];
    C.composants.forEach(function(id, i){ modeles[id] = A.lire(t[i + 1]); });
    $(".ed-palette").innerHTML = C.composants.map(function(id){ return '<button type="button" data-id="' + id + '">' + emoji(id) + " " + esc(I(modeles[id].info, "Composant", "Component") || id) + "</button>"; }).join("");
    $("#ed-modele").innerHTML = C.pages.map(function(p, i){ return '<option value="' + i + '">' + esc(p.titre) + "</option>"; }).join("");
    var d = relire();
    if(d){
      blocs = d.blocs.filter(function(b){ return b && (modeles[b.id] || b.id === "perso"); }); ici = Math.min(d.ici || 0, blocs.length - 1);
      if(d.couleurs) A.reglages.forEach(function(r, i){ if(d.couleurs[i]) r.val = d.couleurs[i]; });
      if(d.modele) $("#ed-modele").value = d.modele;
      app.querySelectorAll(".ed-pastilles [data-i]").forEach(function(c){ c.value = A.reglages[+c.dataset.i].val; });
      msg.textContent = T("Ton travail a été retrouvé sur cet ordinateur.", "Your work was found on this computer.");
    } else blocs = C.pages[0].composants.map(nouveauBloc);
    tout();
  }, function(){ app.innerHTML = T("<p>L'éditeur n'a pas pu se charger. Recharge la page.</p>", "<p>The editor could not load. Reload the page.</p>"); });
})();
