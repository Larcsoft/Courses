p="/home/user/courses/commun/editeur-composants.js"; s=open(p).read()
L=s.split("\n")
def bloc(start_pat, end_pat, pairs, prefix):
    global s
    i=s.index(start_pat); j=s.index(end_pat, i)+len(end_pat)
    fr=s[i+len(prefix):j]
    en=fr
    for a,b in pairs:
        if a not in en: print("MANQUE", a[:60])
        en=en.replace(a,b)
    s=s[:i]+prefix.rstrip()+" EN ?"+en.rstrip().rstrip(";")+" :"+fr+s[j:]
# 1. interface
bloc("  app.innerHTML =\n", "'</div>';\n", [
 ("📄 Je fabrique la page","📄 I am making the page"),('aria-label="Page à fabriquer"','aria-label="Page to make"'),
 ('title="Recoller une page déjà enregistrée">📂 Ouvrir ma page','title="Paste back a page already saved">📂 Open my page'),
 ('title="Annuler la dernière action">↶ Annuler','title="Undo the last action">↶ Undo'),
 ("📋 Copier ma page complète","📋 Copy my whole page"),("❓ Et après ? Passer dans VS Code","❓ What next? Move to VS Code"),
 ("<h2>Ma page</h2>","<h2>My page</h2>"),("＋ Ajouter un composant","＋ Add a component"),("🎨 Mes couleurs","🎨 My colours"),
 ('aria-label="Code du bloc choisi"','aria-label="Code of the chosen block"'),("🧱 Textes et images","🧱 Texts and images"),
 ('aria-label="Code du bloc"','aria-label="Code of the block"'),
 ('aria-label="Ma page en direct"><span class="at-leg">Ma page, en direct · clique sur une partie pour la modifier</span><iframe sandbox="allow-same-origin" title="Ma page en direct">',
  'aria-label="My page live"><span class="at-leg">My page, live · click on a part to change it</span><iframe sandbox="allow-same-origin" title="My page live">'),
], "  app.innerHTML =")
bloc("    if(quoi === \"vscode\") dlg.innerHTML =\n", "J\\'ai compris</button></div>';\n", [
 ("Et après ? Passer dans VS Code","What next? Move to VS Code"),
 ("<li><b>Copie ta page.</b> Clique sur <strong>📋 Copier ma page complète</strong>.</li>","<li><b>Copy your page.</b> Click on <strong>📋 Copy my whole page</strong>.</li>"),
 ("<li><b>Ouvre ton dossier.</b> Dans VS Code : <strong>Fichier &gt; Ouvrir le dossier</strong>, puis choisis (ou crée) ton dossier <code>mon-site</code>.</li>","<li><b>Open your folder.</b> In VS Code: <strong>File &gt; Open Folder</strong>, then choose (or create) your folder <code>my-site</code>.</li>"),
 ("<li><b>Crée le fichier.</b> <strong>Fichier &gt; Nouveau fichier</strong>, colle avec <kbd>Ctrl</kbd> + <kbd>V</kbd>, puis enregistre avec <kbd>Ctrl</kbd> + <kbd>S</kbd> sous le nom <code>accueil.html</code>. Le nom doit finir par <code>.html</code>, sans espace ni accent.</li>",
  "<li><b>Create the file.</b> <strong>File &gt; New File</strong>, paste with <kbd>Ctrl</kbd> + <kbd>V</kbd>, then save with <kbd>Ctrl</kbd> + <kbd>S</kbd> with the name <code>home.html</code>. The name must end with <code>.html</code>, with no spaces or accents.</li>"),
 ("<li><b>Regarde ta page avec Live Server (conseillé).</b> Clic droit sur <code>accueil.html</code>, puis <strong>Open with Live Server</strong>. Pas encore installé ? Onglet <strong>Extensions</strong> (les 4 carrés), cherche « Live Server », puis <strong>Installer</strong>. <em>Sans Live Server : double-clique sur <code>accueil.html</code> dans l\\'explorateur de fichiers.</em></li>",
  "<li><b>Look at your page with Live Server (recommended).</b> Right-click on <code>home.html</code>, then <strong>Open with Live Server</strong>. Not installed yet? <strong>Extensions</strong> tab (the 4 squares), search for “Live Server”, then <strong>Install</strong>. <em>Without Live Server: double-click on <code>home.html</code> in the file explorer.</em></li>"),
 ("<li><b>Continue dans VS Code.</b> Modifie, enregistre avec <kbd>Ctrl</kbd> + <kbd>S</kbd>. Avec Live Server, la page se met à jour toute seule ; sinon, recharge-la avec <kbd>F5</kbd>.</li>",
  "<li><b>Carry on in VS Code.</b> Change, save with <kbd>Ctrl</kbd> + <kbd>S</kbd>. With Live Server, the page updates by itself; otherwise, reload it with <kbd>F5</kbd>.</li>"),
 ("💡 Une page = un fichier : <code>accueil.html</code>, <code>passion.html</code>, <code>regles.html</code>, <code>messages.html</code>, tous dans le même dossier. Pour revenir dans l\\'éditeur, copie tout ton fichier puis clique sur <strong>📂 Ouvrir ma page</strong>.",
  "💡 One page = one file: <code>home.html</code>, <code>passion.html</code>, <code>rules.html</code>, <code>messages.html</code>, all in the same folder. To come back to the editor, copy your whole file then click on <strong>📂 Open my page</strong>."),
 ("J\\'ai compris","Got it"),
], "    if(quoi === \"vscode\") dlg.innerHTML =")
bloc("    else dlg.innerHTML =\n", "Ouvrir dans l\\'éditeur</button></div>';\n", [
 ("📂 Ouvrir ma page","📂 Open my page"),
 ("<p>Dans VS Code, ouvre ta page, sélectionne tout (<kbd>Ctrl</kbd> + <kbd>A</kbd>), copie (<kbd>Ctrl</kbd> + <kbd>C</kbd>) et colle ici (<kbd>Ctrl</kbd> + <kbd>V</kbd>). L\\'éditeur la redécoupe en blocs.</p>",
  "<p>In VS Code, open your page, select all (<kbd>Ctrl</kbd> + <kbd>A</kbd>), copy (<kbd>Ctrl</kbd> + <kbd>C</kbd>) and paste here (<kbd>Ctrl</kbd> + <kbd>V</kbd>). The editor cuts it back into blocks.</p>"),
 ('aria-label="Colle ici le code de ta page" placeholder="Colle ici tout le code de ta page…"','aria-label="Paste the code of your page here" placeholder="Paste all the code of your page here…"'),
 ('data-f="fermer">Annuler</button>','data-f="fermer">Cancel</button>'),("Ouvrir dans l\\'éditeur","Open in the editor"),
], "    else dlg.innerHTML =")
R=[
('  if(!A || !C || !app) return;\n','  if(!A || !C || !app) return;\n  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */\n  function I(info, fr, en){ return info[fr] || info[en] || ""; }   /* commentaire du composant : clés françaises ou anglaises */\n'),
('CLE = "editeur-composants-v1"','CLE = T("editeur-composants-v1", "editeur-composants-en-v1")'),
('"messages":"💛" }[id]','"messages":"💛", "header":"📄", "footer":"🔚", "text-image":"🖼️", "card":"🃏", "rule":"🤝" }[id]'),
("""title="Monter" aria-label="Monter ' + esc(b.nom)""","""title="' + T("Monter", "Move up") + '" aria-label="' + T("Monter ", "Move up ") + esc(b.nom)"""),
("""title="Descendre" aria-label="Descendre ' + esc(b.nom)""","""title="' + T("Descendre", "Move down") + '" aria-label="' + T("Descendre ", "Move down ") + esc(b.nom)"""),
("""title="Enlever" aria-label="Enlever ' + esc(b.nom)""","""title="' + T("Enlever", "Remove") + '" aria-label="' + T("Enlever ", "Remove ") + esc(b.nom)"""),
("""'<li class="ed-vide">Ta page est vide : ajoute un composant ci-dessous.</li>'""","""T('<li class="ed-vide">Ta page est vide : ajoute un composant ci-dessous.</li>', '<li class="ed-vide">Your page is empty: add a component below.</li>')"""),
('.textContent = "Aucun bloc choisi";','.textContent = T("Aucun bloc choisi", "No block chosen");'),
('.innerHTML = "Tu modifies : <b>"','.innerHTML = T("Tu modifies : <b>", "You are changing: <b>")'),
('''      ? "Change les textes entre les balises, et les images (src = l'adresse, alt = la description)."
      : "Change les valeurs des lignes ✏️. Les couleurs et la police viennent de « Mes couleurs ».";''',
'''      ? T("Change les textes entre les balises, et les images (src = l'adresse, alt = la description).", "Change the texts between the tags, and the images (src = the address, alt = the description).")
      : T("Change les valeurs des lignes ✏️. Les couleurs et la police viennent de « Mes couleurs ».", "Change the values of the ✏️ lines. The colours and the font come from “My colours”.");'''),
('if(m && m.info["Défi"]) $(".ed-aide").textContent += "  🎯 Défi : " + m.info["Défi"];','if(m && I(m.info, "Défi", "Challenge")) $(".ed-aide").textContent += T("  🎯 Défi : ", "  🎯 Challenge: ") + I(m.info, "Défi", "Challenge");'),
('msg.textContent = "« " + nom + " » enlevé. (↶ Annuler pour le remettre)";','msg.textContent = T("« " + nom + " » enlevé. (↶ Annuler pour le remettre)", "“" + nom + "” removed. (↶ Undo to put it back)");'),
('msg.textContent = "« " + blocs[pos].nom + " » ajouté. Monte-le ou descends-le avec ▲ ▼.";','msg.textContent = T("« " + blocs[pos].nom + " » ajouté. Monte-le ou descends-le avec ▲ ▼.", "“" + blocs[pos].nom + "” added. Move it up or down with ▲ ▼.");'),
('A.copier(pageComplete(), msg, "Ta page complète est copiée ! Colle-la dans un fichier vide (par exemple accueil.html) ou dans Google Sites (Intégrer > Code d\'intégration).");','A.copier(pageComplete(), msg, T("Ta page complète est copiée ! Colle-la dans un fichier vide (par exemple accueil.html) ou dans Google Sites (Intégrer > Code d\'intégration).", "Your whole page is copied! Paste it into an empty file (for example home.html) or into Google Sites (Embed > Embed code)."));'),
('msg.textContent = "Rien à annuler.";','msg.textContent = T("Rien à annuler.", "Nothing to undo.");'),
('msg.textContent = "Action annulée.";','msg.textContent = T("Action annulée.", "Action undone.");'),
('msg.textContent = "Nouvelle page « " + p.titre.replace(/^\\S+\\s/, "") + " ». (↶ Annuler pour revenir à ta page d\'avant)";','msg.textContent = T("Nouvelle page « " + p.titre.replace(/^\\S+\\s/, "") + " ». (↶ Annuler pour revenir à ta page d\'avant)", "New page “" + p.titre.replace(/^\\S+\\s/, "") + "”. (↶ Undo to go back to your previous page)");'),
('''  var CLASSES = { "entete":"en-tete", "menu":"menu", "pied":"pied", "texte-image":"texte-image", "cartes":"carte", "carte":"carte",
                  "video":"video", "regles":"regle", "regle":"regle", "messages":"messages", "message":"messages" };''',
'''  var CLASSES = EN ? { "top":"header", "menu":"menu", "bottom":"footer", "text-image":"text-image", "cards":"card", "card":"card",
                  "video":"video", "rules":"rule", "rule":"rule", "messages":"messages", "message":"messages" }
                : { "entete":"en-tete", "menu":"menu", "pied":"pied", "texte-image":"texte-image", "cartes":"carte", "carte":"carte",
                  "video":"video", "regles":"regle", "regle":"regle", "messages":"messages", "message":"messages" };'''),
('var i = c.indexOf("/* 📋 COLLE LE CSS");','var i = c.search(/\\/\\* 📋 (COLLE LE|PASTE THE) CSS/);'),
('nom: modeles[id].info["Composant"] || id, html: code, css:"" } : { id:"perso", nom:"Mon composant", html: code, css:"" };','nom: I(modeles[id].info, "Composant", "Component") || id, html: code, css:"" } : { id:"perso", nom:T("Mon composant", "My component"), html: code, css:"" };'),
('.textContent = "Je ne trouve pas de page dans ce code. As-tu bien tout copié ?";','.textContent = T("Je ne trouve pas de page dans ce code. As-tu bien tout copié ?", "I cannot find a page in this code. Did you copy all of it?");'),
('msg.textContent = "Ta page est ouverte : " + blocs.length + " blocs. (↶ Annuler pour revenir à la page d\'avant)";','msg.textContent = T("Ta page est ouverte : " + blocs.length + " blocs. (↶ Annuler pour revenir à la page d\'avant)", "Your page is open: " + blocs.length + " blocks. (↶ Undo to go back to the previous page)");'),
('esc(modeles[id].info["Composant"] || id)','esc(I(modeles[id].info, "Composant", "Component") || id)'),
('msg.textContent = "Ton travail a été retrouvé sur cet ordinateur.";','msg.textContent = T("Ton travail a été retrouvé sur cet ordinateur.", "Your work was found on this computer.");'),
('app.innerHTML = "<p>L\'éditeur n\'a pas pu se charger. Recharge la page.</p>";','app.innerHTML = T("<p>L\'éditeur n\'a pas pu se charger. Recharge la page.</p>", "<p>The editor could not load. Reload the page.</p>");'),
('function nouveauBloc(id){ var m = modeles[id]; return { id: id, nom: m.info["Composant"] || id,','function nouveauBloc(id){ var m = modeles[id]; return { id: id, nom: I(m.info, "Composant", "Component") || id,'),
]
for a,b in R:
    if s.count(a)!=1: print("PB",s.count(a),a[:70])
    s=s.replace(a,b)
open(p,"w").write(s)
