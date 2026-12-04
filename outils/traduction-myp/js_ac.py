import sys
p="/home/user/courses/commun/atelier-code.js"; s=open(p).read()
R=[
('  "use strict";\n  var SITE','  "use strict";\n  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */\n  var SITE'),
('.replace(/<!-- (🧱 LE HTML|🎨 LE CSS)[^\\n]*-->\\n?/g, "")', '.replace(/<!-- (🧱 (?:LE|THE) HTML|🎨 (?:LE|THE) CSS)[^\\n]*-->\\n?/g, "")'),
('var MARQUE_CSS = /(\\/\\* 📋 COLLE LE CSS[^\\n]*\\n)/, MARQUE_HTML = /(<!-- 📋 COLLE LE HTML[^\\n]*\\n)/;',
 'var MARQUE_CSS = /(\\/\\* 📋 (?:COLLE LE|PASTE THE) CSS[^\\n]*\\n)/, MARQUE_HTML = /(<!-- 📋 (?:COLLE LE|PASTE THE) HTML[^\\n]*\\n)/;'),
('var vide = /^ID_DE_TA_VIDEO$/.test(id);','var vide = /^(ID_DE_TA_VIDEO|YOUR_VIDEO_ID)$/.test(id);'),
('(vide ? "Ta vidéo s\'affichera ici" : "Vidéo YouTube : " + esc(id))','(vide ? T("Ta vidéo s\'affichera ici", "Your video will appear here") : T("Vidéo YouTube : ", "YouTube video: ") + esc(id))'),
('(vide ? "Remplace ID_DE_TA_VIDEO par l\'identifiant de ta vidéo." : "Elle se lira sur ton site publié.")','(vide ? T("Remplace ID_DE_TA_VIDEO par l\'identifiant de ta vidéo.", "Replace YOUR_VIDEO_ID with the ID of your video.") : T("Elle se lira sur ton site publié.", "It will play on your published site."))'),
("""var POLICES = [['Georgia, serif','Georgia (classique)'],['Verdana, sans-serif','Verdana (simple)'],['"Trebuchet MS", sans-serif','Trebuchet (moderne)'],['"Comic Sans MS", cursive','Comic Sans (ludique)'],['"Courier New", monospace','Courier (machine à écrire)']];""",
 """var POLICES = [['Georgia, serif',T('Georgia (classique)','Georgia (classic)')],['Verdana, sans-serif','Verdana (simple)'],['"Trebuchet MS", sans-serif',T('Trebuchet (moderne)','Trebuchet (modern)')],['"Comic Sans MS", cursive',T('Comic Sans (ludique)','Comic Sans (playful)')],['"Courier New", monospace',T('Courier (machine à écrire)','Courier (typewriter)')]];"""),
('''    { v:"--couleur-principale", t:"Couleur principale", val:"#204394", depart:"#204394" },
    { v:"--couleur-accent",     t:"Couleur d'accent",   val:"#E07B12", depart:"#E07B12" },
    { v:"--couleur-fond",       t:"Fond de la page",    val:"#F4F6FA", depart:"#F4F6FA" },
    { v:"--police-titres",      t:"Police des titres",  val:POLICES[0][0], depart:POLICES[0][0], police:true }''',
'''    { v:T("--couleur-principale", "--main-colour"),   t:T("Couleur principale", "Main colour"),   val:"#204394", depart:"#204394" },
    { v:T("--couleur-accent", "--accent-colour"),     t:T("Couleur d'accent", "Accent colour"),   val:"#E07B12", depart:"#E07B12" },
    { v:T("--couleur-fond", "--background-colour"),   t:T("Fond de la page", "Page background"),  val:"#F4F6FA", depart:"#F4F6FA" },
    { v:T("--police-titres", "--heading-font"),       t:T("Police des titres", "Heading font"),   val:POLICES[0][0], depart:POLICES[0][0], police:true }'''),
('title="Revenir au code de départ">↺ Recommencer</button>', 'title="\' + T("Revenir au code de départ", "Go back to the starting code") + \'">↺ \' + T("Recommencer", "Start again") + \'</button>'),
('(simple ? "Copier ma page complète" : "Copier tout le code")','(simple ? T("Copier ma page complète", "Copy my whole page") : T("Copier tout le code", "Copy all the code"))'),
("""aria-pressed="false">⤢ Agrandir</button></div>'""", """aria-pressed="false">⤢ ' + T("Agrandir", "Enlarge") + '</button></div>'"""),
('(simple ? "Le code de tes composants" : "Ton code")','(simple ? T("Le code de tes composants", "The code of your components") : T("Ton code", "Your code"))'),
('aria-label="Code HTML et CSS">','aria-label="\' + T("Code HTML et CSS", "HTML and CSS code") + \'">'),
("""'<div class="at-rendu"><span class="at-leg">Le résultat, en direct</span><iframe sandbox title="Résultat du code"></iframe></div></div>'""",
 """'<div class="at-rendu"><span class="at-leg">' + T("Le résultat, en direct", "The result, live") + '</span><iframe sandbox title="' + T("Résultat du code", "Result of the code") + '"></iframe></div></div>'"""),
('boite.dataset.titre || "Atelier de code"','boite.dataset.titre || T("Atelier de code", "Code workshop")'),
('msg.textContent = "Le code de départ est revenu.";','msg.textContent = T("Le code de départ est revenu.", "The starting code is back.");'),
('''        ? "Ta page complète est copiée ! Colle-la dans un fichier vide (par exemple accueil.html) ou dans Google Sites (Intégrer > Code d'intégration)."
        : "Code copié ! Colle-le dans ton fichier (Ctrl + V).");''',
'''        ? T("Ta page complète est copiée ! Colle-la dans un fichier vide (par exemple accueil.html) ou dans Google Sites (Intégrer > Code d'intégration).", "Your whole page is copied! Paste it into an empty file (for example home.html) or into Google Sites (Embed > Embed code).")
        : T("Code copié ! Colle-le dans ton fichier (Ctrl + V).", "Code copied! Paste it into your file (Ctrl + V)."));'''),
('b.textContent = on ? "⤡ Réduire" : "⤢ Agrandir";','b.textContent = on ? T("⤡ Réduire", "⤡ Reduce") : T("⤢ Agrandir", "⤢ Enlarge");'),
('''    return "<!-- 🧱 LE HTML : ce qu'il y a. Change les textes et les images ici. -->\\n"''','''    return T("<!-- 🧱 LE HTML : ce qu'il y a. Change les textes et les images ici. -->\\n", "<!-- 🧱 THE HTML: what there is. Change the texts and the images here. -->\\n")'''),
('''"\\n\\n<!-- 🎨 LE CSS : à quoi ça ressemble. Change les lignes ✏️. -->\\n<style>\\n"''','''T("\\n\\n<!-- 🎨 LE CSS : à quoi ça ressemble. Change les lignes ✏️. -->\\n<style>\\n", "\\n\\n<!-- 🎨 THE CSS: what it looks like. Change the ✏️ lines. -->\\n<style>\\n")'''),
('msg.textContent = "Sélectionne le code puis Ctrl + C.";','msg.textContent = T("Sélectionne le code puis Ctrl + C.", "Select the code then Ctrl + C.");'),
]
for a,b in R:
    n=s.count(a)
    if n<1: print("MANQUE:",a[:80]); continue
    s=s.replace(a,b)
for a,b in [("""'<p class="at-msg">Chargement de l\\'atelier…</p>'""","""'<p class="at-msg">' + T("Chargement de l'atelier…", "Loading the workshop…") + '</p>'"""),
            ("""'<p class="at-msg">L\\'atelier n\\'a pas pu se charger. Recharge la page.</p>'""","""'<p class="at-msg">' + T("L'atelier n'a pas pu se charger. Recharge la page.", "The workshop could not load. Reload the page.") + '</p>'""")]:
    print(s.count(a)); s=s.replace(a,b)
open(p,"w").write(s)
