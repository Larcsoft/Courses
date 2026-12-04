p="/home/user/courses/commun/boite-composants.js"; s=open(p).read()
R=[
('  var A = window.AtelierCode, C = window.COMPOSANTS;\n','  var A = window.AtelierCode, C = window.COMPOSANTS;\n  var EN = /^en/i.test(document.documentElement.lang); function T(fr, en){ return EN ? en : fr; }  /* textes en anglais sur les sites MYP (lang="en") */\n  function I(info, fr, en){ return info[fr] || info[en] || ""; }   /* commentaire du composant : clés françaises ou anglaises */\n'),
('atelier.dataset.titre = "Ma page « " + C.pages[i].titre.replace(/^\\S+\\s/, "") + " »";','atelier.dataset.titre = T("Ma page « ", "My page “") + C.pages[i].titre.replace(/^\\S+\\s/, "") + T(" »", "”");'),
('nom = info["Composant"] || id;','nom = I(info, "Composant", "Component") || id;'),
('(info["Tu peux changer"] || "")','I(info, "Tu peux changer", "You can change")'),
("""title="Aperçu : ' + esc(nom)""","""title="' + T("Aperçu : ", "Preview: ") + esc(nom)"""),
("""'<p class="comp-sert"><b>Sert à :</b> ' + esc(info["Sert à"] || "")""","""'<p class="comp-sert"><b>' + T("Sert à :", "Used for:") + '</b> ' + esc(I(info, "Sert à", "Used for"))"""),
("""'<div class="comp-changer"><b>✏️ Tu peux changer</b><ul>'""","""'<div class="comp-changer"><b>✏️ ' + T("Tu peux changer", "You can change") + '</b><ul>'"""),
("""(info["Attention"] ? '<p class="comp-attention">⚠️ ' + esc(info["Attention"])""","""(I(info, "Attention", "Watch out") ? '<p class="comp-attention">⚠️ ' + esc(I(info, "Attention", "Watch out"))"""),
("""(info["Défi"] ? '<p class="comp-defi"><b>🎯 Défi</b> ' + esc(info["Défi"])""","""(I(info, "Défi", "Challenge") ? '<p class="comp-defi"><b>🎯 ' + T("Défi", "Challenge") + '</b> ' + esc(I(info, "Défi", "Challenge"))"""),
("""<summary>Voir le code</summary>'""","""<summary>' + T("Voir le code", "See the code") + '</summary>'"""),
("""data-o="html">Le HTML <small>(dans body)</small></button>""","""data-o="html">' + T("Le HTML <small>(dans body)</small>", "The HTML <small>(in body)</small>") + '</button>"""),
("""data-o="css">Le CSS <small>(dans style)</small></button>""","""data-o="css">' + T("Le CSS <small>(dans style)</small>", "The CSS <small>(in style)</small>") + '</button>"""),
("""class="comp-copier">📋 Copier le HTML</button>""","""class="comp-copier">📋 ' + T("Copier le HTML", "Copy the HTML") + '</button>"""),
("""class="comp-essayer">&lt;/&gt; Essayer ce composant</button>'""","""class="comp-essayer">&lt;/&gt; ' + T("Essayer ce composant", "Try this component") + '</button>'"""),
('o === "html" ? "📋 Copier le HTML" : "📋 Copier le CSS"','o === "html" ? T("📋 Copier le HTML", "📋 Copy the HTML") : T("📋 Copier le CSS", "📋 Copy the CSS")'),
('onglet === "html" ? "HTML copié ! Colle-le dans body." : "CSS copié ! Colle-le dans la balise style."','onglet === "html" ? T("HTML copié ! Colle-le dans body.", "HTML copied! Paste it into body.") : T("CSS copié ! Colle-le dans la balise style.", "CSS copied! Paste it into the style tag.")'),
("""'<div class="dlg-haut"><p>Modifie le code : le résultat change en direct.</p><button type="button" class="dlg-fermer">✕ Fermer</button></div>""","""'<div class="dlg-haut"><p>' + T("Modifie le code : le résultat change en direct.", "Change the code: the result changes live.") + '</p><button type="button" class="dlg-fermer">✕ ' + T("Fermer", "Close") + '</button></div>"""),
('place.textContent = "Chargement…";','place.textContent = T("Chargement…", "Loading…");'),
('place.textContent = "Ce composant n\'a pas pu se charger.";','place.textContent = T("Ce composant n\'a pas pu se charger.", "This component could not load.");'),
('zcat.innerHTML = "<p>La boîte à composants n\'a pas pu se charger. Recharge la page.</p>";','zcat.innerHTML = T("<p>La boîte à composants n\'a pas pu se charger. Recharge la page.</p>", "<p>The component box could not load. Reload the page.</p>");'),
]
for a,b in R:
    if s.count(a)!=1: print("PB",s.count(a),a[:70])
    s=s.replace(a,b)
open(p,"w").write(s)
