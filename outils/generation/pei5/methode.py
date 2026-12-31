"""Génère cinq pages de La méthode (cours Arduino) : workflow, plan de recherche, fonctions, énoncé, idées.
Chaque étape énonce la méthode d'abord, puis l'exemple de Koffi l'illustre.
Lancer depuis fr/pei5/arduino-esp32 : python3 ../../../outils/generation/pei5/methode.py"""
import json, re
SRC = open("brouillon/Cahier-des-charges-ancien.html", encoding="utf-8").read()
TETE = SRC[:SRC.index("</head>")]
CSS = '''<style>
.k1{--k:#6B4FA0}.k2{--k:#2F6296}.k3{--k:#A4551F}.k4{--k:#1E7F46}.k5{--k:#14211E}
.dess{border:1.5px solid #14211E;background:#fff;color:#14211E;margin:14px 0}.dess svg{display:block;width:100%;height:auto;font-family:var(--f-body)}
.dess text{fill:#14211E}.dess g>circle+text,.dess [data-p=carte] text{fill:#fff}
.led{fill:#B9C4BF}.air,.ouvre,.son{visibility:hidden}
.on .led{fill:#25AAE2}.on .air,.dehors .ouvre,.alerte .son{visibility:visible}.dehors .ferme{visibility:hidden}.dehors .aimant{transform:translate(26px,14px)}
.on .f1,.dehors .f2,.alerte .f3{stroke-dasharray:14 8;animation:va .6s linear infinite}@keyframes va{to{stroke-dashoffset:-22}}
@media(prefers-reduced-motion:reduce){.dess *{animation:none!important}}
.gl{display:none}.codes{columns:2;column-gap:28px}.plan td,.plan th{font-size:.84rem;padding:7px 8px}.plan table{min-width:760px}.prod td,.prod th{font-size:.88rem}.prod th a{color:#fff}.prod table{min-width:720px}.prod td:first-child{font-weight:700}.prio.p3{background:#fff;color:#8A4B1E;box-shadow:inset 0 0 0 1px #C9A48A}tr.etape td{background:#E3ECE7!important;font-weight:700;color:#0E4A42}.plan tr.attente td{background:#FBF0DC!important}.sc-bloc.comm{background:#F1EBF8;border-color:#6B4FA0}
.wf{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:14px 0}
.wf section{border:0;padding:0;margin:0;background:none;display:contents}
.wf h3{grid-column:1/-1;margin:10px 0 0;padding:6px 12px;background:#0E4A42;color:#fff;font-size:1.05rem}
.wf a,.wf div{display:flex;gap:10px;align-items:center;min-height:64px;padding:8px 12px;border:2px solid #0E4A42;background:#fff;color:#14211E;text-decoration:none;line-height:1.25;position:relative}
.wf a:hover{background:#EEF3F0}.wf b{font-size:1.5rem;color:#B5652A}.wf i{margin-left:auto;font-style:normal;font-size:1.3rem;color:#0E4A42}
.pas{border-top:1px solid var(--line);padding:16px 0 8px;display:grid;grid-template-columns:44px minmax(0,1fr) minmax(0,1fr);gap:0 18px;scroll-margin-top:70px}
.pas>b{font-size:1.8rem;line-height:1.1;color:#B5652A}.pas h3{margin:0 0 6px}.pas p{margin:0 0 6px}.pas .kf{background:#FBF0DC;border-left:5px solid #9A6514;padding:10px 14px;align-self:start}
.ch{display:flex;flex-wrap:wrap;gap:8px}.ch button{font:inherit;font-size:.95rem;min-height:44px;padding:6px 14px;border:2px solid #0E4A42;background:#fff;color:#0E4A42;cursor:pointer}
.ch button[aria-pressed=true]{background:#0E4A42;color:#fff}.ch button.bon{background:#1E7F46;border-color:#1E7F46;color:#fff}.ch button.faux{border-color:#B83A33;color:#B83A33;text-decoration:line-through}
.sc{border:1.5px solid #14211E;border-top:0;margin:-14px 0 14px;padding:12px 16px;min-height:9.5em}.sc p{margin:0 0 6px}
.trav{display:flex;flex-wrap:wrap;gap:6px}.trav span{padding:3px 10px;border:2px solid var(--k);color:var(--k);background:#fff}.trav span.oui{background:var(--k);color:#fff;font-weight:700}
.qui td:nth-child(n+2){text-align:center}.qui td b{color:#1E7F46}
.ss{border-left:8px solid var(--k);padding:2px 0 2px 14px;margin:18px 0}.ss h3{margin:0 0 6px;color:var(--k)}.ss .tab{margin:0}
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.duo.coupe{grid-template-columns:8fr 5fr;align-items:start}.duo.coupe .dess{margin:0}.duo h3{margin:0 0 6px}.duo .dess{margin:0 0 8px}
.non{color:#B83A33;font-weight:700}.oui1{color:#1E7F46;font-weight:700}
.algo{counter-reset:a;list-style:none;margin:12px 0!important;padding:0!important}.algo li{counter-increment:a;border:2px solid #2F6296;padding:9px 14px 9px 46px;position:relative;margin:0 0 16px!important;background:#fff;max-width:640px}
.algo li::before{content:counter(a);position:absolute;left:14px;font-weight:700;color:#2F6296}.algo li:not(:last-child)::after{content:"";position:absolute;left:24px;bottom:-18px;height:16px;border-left:2px solid #2F6296}
.jeu{display:grid;gap:10px;margin:14px 0}.jeu>div{border:1px solid var(--line);padding:12px 14px}.jeu p{margin:0 0 8px}.jeu .rep{margin:8px 0 0}.jeu .rep:empty{display:none}
@media(max-width:760px){.wf,.duo,.duo.coupe{grid-template-columns:minmax(0,1fr)}.pas{grid-template-columns:36px minmax(0,1fr)}.pas .kf{grid-column:1/-1;margin-top:6px}main>section{padding:18px 14px}
.car table,.car tbody,.car tr,.car td{display:block;min-width:0!important;width:auto}.car thead,.car colgroup{display:none}.car tr{padding:10px 12px;border-bottom:1px solid var(--line)}.car td{border:0!important;padding:2px 0!important;text-align:left!important}.car td:nth-child(n+2)::before{content:attr(data-l) " : ";font-weight:700}}
@media print{.ch,.jeu{display:none}}
</style>'''
SS = {1: "Alimentation", 2: "Capteurs", 3: "Traitement et communication", 4: "Boîtier"}

def tab(cols, lignes, cl=""):
    return (f'<div class="tab car {cl}"><table><colgroup>' + "".join(f'<col style="width:{w}%">' for _, w in cols) + "</colgroup><thead><tr>"
            + "".join(f"<th>{t}</th>" for t, _ in cols) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f'<td data-l="{cols[i][0]}">{c}</td>' for i, c in enumerate(l)) + "</tr>" for l in lignes) + "</tbody></table></div>")
def encadre(genre, titre, html): return f'<aside class="encadre {genre}"><p class="etiquette">{titre}</p>{html}</aside>'
def koffi(html, t="L'exemple de Koffi"): return f'<div class="koffi"><p class="titre">{t}</p>{html}</div>'
METH = '<p class="meth">La méthode</p>'
def page(fichier, titre, desc, sections, script="", pied="Koffi et ses chiffres sont inventés.", plus="", rub="La méthode"):
    fichier = fichier.removesuffix(".html") + ".html"
    menu = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in sections)
    corps = "\n".join(f'<section id="{i}"><h2>{t}</h2>{h}</section>' for i, t, h in sections)
    corps = re.sub(r" (?=»|[:;?!](?:\s|<|$))|(?<=«) ", "\u00a0", corps)
    html = re.sub(r"<title>.*?</title>", f"<title>{titre} · Arduino</title>", TETE) + CSS + plus + f'''</head><body>
<script src="cours.js"></script><script src="../../../commun/menu-cours.js"></script>
<header class="board"><div class="board-in"><div class="pins" aria-hidden="true">{"<i></i>" * 24}</div><p class="label">Arduino · {rub}</p>
<h1>{titre}</h1><p class="desc">{desc}</p></div></header>
<div class="page"><nav class="rail"><p>Sommaire</p><ol>{menu}</ol></nav>
<main>{corps}
<footer>{pied}</footer></main></div>
{script}
</body></html>
'''
    assert not re.search(r"(sites|docs|drive|classroom)\.google\.com|arc-en-ciel", html)
    open(fichier, "w", encoding="utf-8").write(html); print("écrit", fichier)

JEU = '''function jeu(el,Q,N){Q.forEach(function(q){var d=document.createElement("div");d.innerHTML="<p><strong>"+q[0]+"</strong></p><div class='ch'>"+N.map(function(n,i){return "<button type='button' data-n='"+i+"'>"+n+"</button>"}).join("")+"</div><p class='rep' role='status'></p>";
d.onclick=function(e){var b=e.target.closest("button");if(!b)return;var ok=+b.dataset.n===q[1];b.className=ok?"bon":"faux";d.querySelector(".rep").textContent=ok?"Oui. "+q[2]:"Non, essaie encore.";if(ok)d.querySelectorAll("button").forEach(function(x){x.disabled=true})};el.appendChild(d)})}'''

# ---------- Le workflow : les numéros 1 à 7 sont ceux des pages ----------
W = [
 ("Plan de recherche", "Plan-de-recherche.html", "", "De quoi mon client a-t-il besoin ? Que doit faire le système ?", "un plan, puis trois fonctions au maximum, de F1 à F3", "Il oublie son climatiseur quand il sort. F1 repérer, F2 avertir, F3 indiquer le coût."),
 ("Fonctions et sous-systèmes", "Fonctions-et-sous-systemes.html", "Relire et corriger l'histoire", "Que se passe-t-il, moment par moment ? Quelles parties travaillent ?", "une histoire que toute l'équipe comprend", "À 20 h, il ouvre la porte. Le climatiseur marche encore : le système l'avertit."),
 ("Produits existants et énoncé", "Enonce-du-projet.html", "", "Comment les autres font-ils ? Que doit respecter ma solution ?", "trois produits comparés, une liste « Ma solution doit… » et l'énoncé", "Une alarme qui sonne à chaque sortie finit par être ignorée."),
 ("Cahier des charges", "Cahier-des-charges.html", "", "Que doit réussir chaque sous-système ?", "cinq tableaux de contraintes, avec un test pour chacune", "3.4 rapidité : avertir moins de 2 s après l'ouverture de la porte."),
 ("Idées", "Idees.html", "Dessiner, comparer, corriger", "Avec quoi répondre à ces contraintes ?", "au moins deux idées dessinées, puis une idée choisie", "Une sonde sur le climatiseur, un contact sur la porte, un buzzer et un écran."),
 ("Organigramme de création", "Organigramme-de-creation.html", "", "Quel travail faire, et dans quel ordre ?", "un schéma des services et de leurs liens", "La porte et la sonde avancent en même temps. L'alerte attend les deux."),
 ("Plan d'action", "Plan-d-action.html", "", "Quand, avec qui et avec quoi ?", "un tableau que n'importe quelle équipe peut suivre", "Séance 2 : l'élève B teste la sonde seule."),
 ("Tester chaque composant seul", "Apprivoiser-un-composant.html", "Un composant, un test", "Est-ce que ce composant marche sans les autres ?", "un petit programme qui marche pour chaque composant", "Le moniteur série affiche la température de l'air."),
 ("Assembler", "", "Ajouter un service, tester", "Est-ce que les services marchent ensemble ?", "un seul programme et un seul montage, dans le boîtier", "La sonde, la porte et le buzzer d'abord, puis l'écran et le coût."),
 ("Tester l'ensemble", "", "", "Est-ce que chaque contrainte est respectée ? Est-ce que mon client a moins de problèmes ?", "une réponse, oui ou non, pour chaque contrainte", "E.3 test global : 10 sorties réussies sur 10, boîtier fermé."),
]
G = [("A. Chercher", 0, 3), ("B. Concevoir", 3, 6), ("C. Créer", 6, 9), ("D. Évaluer", 9, 10)]
def case(i):
    t, f, b = W[i][:3]; r = f'<i title="{b}" aria-label="On recommence : {b}">↻</i>' if b else ""
    return f'<a href="#e{i+1}"><b>{i+1}</b>{t}{r}</a>'
page("Le-workflow.html", "Le workflow d'un système Arduino", "Dix étapes, dans cet ordre, pour tous les projets.", [
 ("image", "Les dix étapes", '<div class="wf">' + "".join(f"<h3>{t}</h3>" + "".join(case(i) for i in range(a, z)) for t, a, z in G) + "</div><p>Le signe ↻ montre les étapes que l'on recommence plusieurs fois. Touche une étape pour lire son explication.</p>"
  + encadre("retenir", "La règle", "<p>Une étape, un résultat. Tu passes à la suivante seulement si tu as ce résultat.</p>")),
 ("etapes", "Chaque étape : la méthode, puis l'exemple de Koffi", "".join(f'<div class="pas" id="e{i+1}"><b>{i+1}</b><div><h3>{t}</h3><p>{q}</p><p><strong>J\'obtiens :</strong> {o}.</p>' + (f"<p>↻ {b}</p>" if b else "") + (f'<p><a href="{f}">Ouvrir la page →</a></p>' if f else "") + f'</div><p class="kf"><strong>Koffi.</strong> {k}</p></div>' for i, (t, f, b, q, o, k) in enumerate(W))),
 ("retour", "Et si je me trompe ?", "<p>C'est normal. Reviens à l'étape où se trouve l'erreur, corrige, puis avance de nouveau.</p>" + tab([("Ce que je vois", 50), ("Où je retourne", 50)], [
   ("Une contrainte n'a pas de test.", "Étape 4, le cahier des charges"), ("Aucune idée ne respecte la taille du boîtier.", "Étape 5, les idées"), ("Le buzzer marche seul, mais plus avec l'écran.", "Étape 9, l'assemblage"), ("Mon client ne se sert pas du système.", "Étape 1, ses besoins")])),
], pied="L'ordre de ces étapes a été écrit pour ce cours. Koffi et ses chiffres sont inventés.")

# ---------- Fonctions et sous-systèmes ----------
# heure, ce que fait Koffi, ce que fait le système, fonctions, sous-systèmes, clim, porte, coût
SCENES = [
 ("18 h", "Koffi rentre des cours et allume le climatiseur.", "En 2 min au plus, il repère que le climatiseur marche. Il commence à compter le coût.", "F1, F3", [2, 3], 1, 0, 0),
 ("19 h", "Il travaille à son bureau.", "Il compte toujours, et il montre le coût : 108 FCFA pour une heure.", "F3", [2, 3], 1, 0, 108),
 ("20 h", "Il prend son sac et ouvre la porte. Il a oublié le climatiseur.", "Il voit la porte s'ouvrir. Le climatiseur marche encore, donc il avertit Koffi en moins de 2 s.", "F1, F2", [2, 3], 1, 1, 216),
 ("20 h 01", "Il éteint le climatiseur, sort et ferme la porte.", "En 2 min au plus, il repère l'arrêt. Il ne compte plus.", "F1, F3", [2, 3], 0, 0, 216),
 ("22 h", "Il rentre et ouvre la porte.", "Il voit la porte s'ouvrir, mais le climatiseur est éteint. Il n'avertit pas.", "F1, F2", [2, 3], 0, 1, 216),
 ("22 h 30", "Avant de dormir, il veut savoir ce qu'il a dépensé.", "Il montre le coût du jour : 216 FCFA.", "F3", [3], 0, 0, 216),
 ("23 h 30", "Koffi dort.", "24 h ont passé depuis le dernier départ à zéro. Il remet le coût à zéro.", "F3", [3], 0, 0, 0),
]
SJS = json.dumps([[h, a, b, f, s, c, p, m] for h, a, b, f, s, c, p, m in SCENES], ensure_ascii=False)
page("Fonctions-et-sous-systemes.html", "Fonctions et sous-systèmes", "Raconter ce qui se passe, puis voir quelles parties du système travaillent.", [
 ("but", "Pourquoi raconter une histoire ?", "<p>Tu connais tes fonctions : F1, F2 et F3. Mais une liste ne dit pas <strong>quand</strong> elles servent, ni comment elles travaillent ensemble. Pour le voir, raconte une journée de ton client, moment par moment. Cherche ensuite quelles parties du système travaillent.</p>"),
 ("histoire", "Étape 1 · Raconter une journée", METH + "<ol><li>Choisis le début et la fin de la journée.</li><li>Coupe-la en moments. Un moment commence quand quelque chose change.</li><li>Pour chaque moment, écris ce que fait ton client, puis ce que le système doit faire.</li><li>Note les fonctions qui servent à ce moment-là.</li></ol>"
  + tab([("Moment", 16), ("Mon client", 32), ("Le système", 36), ("Fonctions", 16)], [("L'heure", "Ce qu'il fait", "Ce qu'il doit faire", "F1, F2 ou F3")])
  + encadre("retenir", "À retenir", "<p>Raconte aussi un moment où le système ne doit <strong>rien</strong> faire. Ne nomme aucun composant : si tu dessines, fais une boîte vide pour le système.</p>")
  + koffi("<p>Choisis un moment de sa journée. Le dessin montre déjà le système fini, pour t'aider à comprendre.</p><div class=\"ch\" id=\"bs\" role=\"group\" aria-label=\"Les moments de la journée\"></div><div class=\"dess\" id=\"sc\"></div><div class=\"sc\" id=\"tx\" aria-live=\"polite\"></div><p>Voici la même journée, écrite dans le tableau :</p>"
  + tab([("Moment", 12), ("Koffi", 34), ("Le système", 40), ("Fonctions", 14)], [(h, a, b, f) for h, a, b, f, *_ in SCENES])
  + "<p>À 22 h, le système ne doit pas sonner. C'est aussi important que de sonner à 20 h.</p>")),
 ("relire", "Étape 2 · Faire relire l'histoire", METH + "<p>Une autre équipe lit ton histoire et demande : « Et si… ? » Tu réponds, puis tu corriges l'histoire si elle est fausse ou incomplète. Voici trois questions utiles :</p><ul><li>Et si quelqu'un d'autre utilise le système ?</li><li>Et si deux choses arrivent presque en même temps ?</li><li>Et si le courant est coupé ?</li></ul>"
  + koffi(tab([("Et si…", 42), ("Réponse", 58)], [
   ("Et si Koffi ouvre la porte à un ami, avec le climatiseur allumé ?", "Le système sonne aussi. Koffi est d'accord, si le son est court."),
   ("Et si Koffi ouvre la porte juste après avoir éteint ?", "Le système peut encore sonner, car l'air met 1 min environ à se réchauffer. Koffi l'accepte."),
   ("Et si le courant est coupé ?", "Le système s'arrête et le coût du jour est perdu. Koffi note l'arrêt.")]))),
 ("parties", "Étape 3 · Voir quelles parties travaillent", METH + "<p>Un système Arduino a toujours quatre <strong>sous-systèmes</strong> :</p>"
  + tab([("Sous-système", 30), ("Son travail", 42), ("Où est-il ?", 28)], [("1 Alimentation", "Donner l'énergie, tout le temps", "Entre la prise et le boîtier"), ("2 Capteurs", "Observer ce qui se passe", "À l'extérieur du boîtier"), ("3 Traitement et communication", "Décider, puis agir ou montrer", "Dans le boîtier"), ("4 Boîtier", "Protéger et tenir les pièces, tout le temps", "Autour des pièces")])
  + "<p>Les capteurs sont à part, parce qu'ils se placent près de ce qu'ils observent. Pour chaque fonction, écris le travail des capteurs, puis celui du traitement et de la communication.</p>"
  + koffi(tab([("Fonction", 28), ("2 Capteurs", 32), ("3 Traitement et communication", 40)], [
   ("F1 Repérer que le climatiseur marche", "Mesurer l'air qui sort du climatiseur", "Décider : il marche, ou il est éteint"),
   ("F2 Avertir Koffi quand il sort", "Voir la porte s'ouvrir", "Avertir Koffi, seulement si le climatiseur marche"),
   ("F3 Indiquer le coût du jour", "Mesurer l'air, comme pour F1", "Compter le temps de marche, calculer le coût, le montrer")]))),
 ("questions", "Avant de continuer, demande-toi", "<ul><li>Est-ce que mon histoire va du début à la fin de la journée ?</li><li>Est-ce que chaque fonction sert dans au moins un moment ?</li><li>Est-ce qu'il y a un moment où le système ne doit rien faire ?</li><li>Est-ce qu'une autre équipe a relu mon histoire ?</li><li>Est-ce que je n'ai nommé aucun composant ?</li></ul><p><strong>Ensuite :</strong> regarde comment les <a href=\"Enonce-du-projet.html\">produits existants</a> font la même chose.</p>"),
], '<script src="koffi.js"></script><script>\n(function(){"use strict";var S=' + SJS + ''',N=["","1 Alimentation","2 Capteurs","3 Traitement et communication","4 Boîtier"];
var el=document.getElementById("sc"),svg=dessinKoffi(el),bs=document.getElementById("bs");
svg.querySelectorAll(".pc").forEach(function(g){g.removeAttribute("tabindex");g.removeAttribute("role")});
S.forEach(function(s,i){var b=document.createElement("button");b.type="button";b.textContent=s[0];b.onclick=function(){va(i)};bs.appendChild(b)});
function va(i){var s=S[i],al=s[5]&&s[6];[].forEach.call(bs.children,function(b,j){b.setAttribute("aria-pressed",i===j)});
el.classList.toggle("on",!!s[5]);el.classList.toggle("dehors",!!s[6]);el.classList.toggle("alerte",!!al);
svg.querySelector(".l1").textContent=al?"Clim en marche !":s[5]?"Clim en marche":"Pas de clim";svg.querySelector(".l2").textContent="Jour : "+s[7]+" FCFA";svg.querySelector(".temp").textContent=s[5]?"17 °C":"28 °C";
document.getElementById("tx").innerHTML="<p><strong>Koffi.</strong> "+s[1]+"</p><p><strong>Le système.</strong> "+s[2]+" ("+s[3]+")</p><p><strong>Au travail :</strong></p><div class='trav'>"+[1,2,3,4].map(function(n){var o=n===1||n===4||s[4].indexOf(n)>=0;return "<span class='k"+n+(o?" oui":"")+"'>"+N[n]+"</span>"}).join("")+"</div>"}
va(2)})();
</script>''')

# ---------- Idées ----------
def pa(x, y, t, n): c = {1: "#6B4FA0", 2: "#2F6296", 3: "#A4551F", 4: "#1E7F46"}[n]; return f'<g><circle cx="{x}" cy="{y}" r="16" fill="{c}" stroke="#fff" stroke-width="2"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="14" font-weight="700">{t}</text></g>'
def croquis(alt, plus): return (f'<div class="dess"><svg viewBox="0 0 480 300" role="img" aria-label="{alt}"><path d="M0 280H480" stroke="#14211E" stroke-width="3"/>'
 '<rect x="16" y="50" width="130" height="46" fill="#F3F6F2" stroke="#14211E" stroke-width="2"/><path d="M26 86H136" stroke="#14211E" stroke-width="3"/><text x="81" y="74" text-anchor="middle" font-size="15">Climatiseur</text>'
 '<rect x="380" y="60" width="84" height="220" fill="#F7E9DB" stroke="#14211E" stroke-width="2"/><circle cx="393" cy="180" r="4" fill="#14211E"/><text x="424" y="150" text-anchor="middle" font-size="15">Porte</text>'
 '<path d="M110 96V108H168V24H282V120" fill="none" stroke="#2F6296" stroke-width="4"/><rect x="105" y="90" width="10" height="20" fill="#2F6296"/>'
 '<rect x="246" y="120" width="96" height="64" fill="#EDF5EF" stroke="#1E7F46" stroke-width="5"/><rect x="256" y="129" width="60" height="20" fill="#CFE3C0" stroke="#14211E"/><text x="286" y="143" text-anchor="middle" font-size="11">216 FCFA</text>'
 '<path d="M290 184V236" stroke="#6B4FA0" stroke-width="4"/><rect x="275" y="236" width="30" height="24" fill="#6B4FA0"/><text x="266" y="254" text-anchor="end" font-size="14">Chargeur 5 V</text>' + plus + pa(110, 128, "2.1", 2) + pa(246, 184, "4.1", 4) + pa(238, 116, "3.6", 3) + "</svg></div>")
A = croquis("Idée A : une sonde sur le climatiseur, un contact en haut de la porte, un boîtier avec écran et buzzer à côté de la porte", '<path d="M342 160H362V46H394V56" fill="none" stroke="#2F6296" stroke-width="4"/><rect x="384" y="46" width="24" height="12" fill="#2F6296"/><circle cx="294" cy="166" r="9" fill="#14211E"/>' + pa(424, 40, "2.2", 2) + pa(330, 194, "3.5", 3))
B = croquis("Idée B : la même sonde, mais un détecteur de mouvement et une lumière rouge sur le boîtier, sans rien sur la porte", '<path d="M342 160H352" stroke="#2F6296" stroke-width="4"/><rect x="350" y="148" width="12" height="24" fill="#2F6296"/><path d="M363 154L378 134M363 160H378M363 166L378 186" stroke="#2F6296" stroke-width="2" stroke-dasharray="4 3"/><circle cx="284" cy="166" r="9" fill="#B83A33"/>' + pa(356, 126, "2.2", 2) + pa(318, 200, "3.5", 3))
def choix(n, lignes): return f'<div class="ss k{n}"><h3>{n} {SS[n]}</h3>' + tab([("Ce qu\'il faut faire", 26), ("Ce que je peux utiliser", 34), ("Ce que je vérifie", 40)], lignes) + "</div>"
OUI, NON = '<span class="oui1">Oui.</span> ', '<span class="non">Non.</span> '
page("Idees.html", "Les idées", "Choisir des composants, dessiner au moins deux idées, puis les comparer.", [
 ("but", "Du cahier des charges aux idées", "<p>Jusqu'ici, tu n'as nommé aucun composant. C'est le moment. Une idée est bonne si elle répond à tes <a href=\"Cahier-des-charges.html\">contraintes</a>, pas parce qu'elle est belle ou compliquée.</p>"
  + encadre("retenir", "Pour chaque idée, tu fais trois dessins", "<ul><li><strong>Le croquis :</strong> où se place chaque pièce.</li><li><strong>La vue en coupe :</strong> comment les pièces tiennent dans le boîtier.</li><li><strong>L'algorithme :</strong> ce que fait le programme, dans l'ordre.</li></ul>")),
 ("composants", "Étape 1 · Chercher des composants", METH + "<p>Prends un sous-système à la fois. Pour chaque travail, cherche au moins deux solutions. Vérifie-les ensuite avec tes contraintes, et note le repère.</p>"
  + tab([("Sous-système", 28), ("Exemples de solutions", 72)], [("1 Alimentation", "Chargeur 5 V, piles, batterie rechargeable"), ("2 Capteurs", "Température, lumière, humidité, mouvement, distance, contact, bouton"), ("3 Traitement et communication", "Carte Uno, écran, lumière, buzzer, moteur, pompe"), ("4 Boîtier", "Carton épais, bois, plastique réutilisé")])
  + koffi(""+ choix(1, [("Fournir l'énergie", "Un chargeur 5 V sur une prise", OUI + "Il peut rester branché 7 jours (1.2)."), ("Fournir l'énergie", "Des piles", NON + "Une carte Uno avec un écran vide quatre piles en deux jours environ (1.2).")])
  + choix(2, [("Repérer le climatiseur", "Une sonde de température dans l'air qui sort", OUI + "17 °C ou 28 °C : la différence est grande (2.1)."), ("Repérer le climatiseur", "Un appareil sur sa prise", NON + "Il toucherait au secteur (E.2)."), ("Repérer la porte", "Un contact magnétique", "À comparer dans les idées A et B (2.2)."), ("Repérer la porte", "Un détecteur de mouvement", "À comparer dans les idées A et B (2.2).")])
  + choix(3, [("Avertir Koffi", "Un buzzer", "À comparer dans les idées A et B (3.5)."), ("Avertir Koffi", "Une lumière rouge", "À comparer dans les idées A et B (3.5)."), ("Montrer le coût", "Un écran à deux lignes", OUI + "Il affiche des chiffres et des mots (3.6).")])
  + choix(4, [("Protéger les pièces", "Une boîte en carton épais", OUI + "Facile à découper, mais à placer loin de l'eau (4.3)."), ("Protéger les pièces", "Une boîte en plastique réutilisée", OUI + "Elle résiste mieux à l'eau, mais elle est plus difficile à percer (4.3).")]))),
 ("croquis", "Étape 2 · Dessiner le croquis", METH + "<ul><li>Dessine le lieu, les objets et toutes les pièces, avec leur nom.</li><li>Dessine le trajet de chaque câble.</li><li>Colle le repère de la contrainte à côté de la pièce qui y répond.</li><li>Sous le croquis, explique comment ton idée répond à chaque repère.</li></ul><p>Fais-le pour au moins deux idées vraiment différentes.</p>"
  + koffi("<div class=\"duo\"><div><h3>Idée A</h3>" + A + "<p>Un contact voit la porte s'ouvrir. Un buzzer sonne.</p></div><div><h3>Idée B</h3>" + B + "<p>Un détecteur de mouvement, à côté du boîtier, voit Koffi arriver. Une lumière rouge s'allume.</p></div></div>"
  + tab([("Repère", 20), ("Comment l'idée A y répond", 40), ("Comment l'idée B y répond", 40)], [("2.1 climatiseur", "Une sonde mesure l'air qui sort.", "Une sonde mesure l'air qui sort."), ("2.2 porte", "Un contact s'ouvre avec la porte.", "Un détecteur voit un mouvement près de la porte."), ("3.5 alerte", "Un buzzer sonne.", "Une lumière rouge s'allume sur le boîtier."), ("3.6 coût", "Un écran affiche le total en FCFA.", "Un écran affiche le total en FCFA."), ("4.1 taille", "Une boîte de 15 × 10 × 5 cm.", "Une boîte de 15 × 10 × 5 cm.")]))),
 ("coupe", "Étape 3 · Dessiner la vue en coupe", METH + "<p>Imagine que tu coupes le boîtier en deux et que tu regardes l'intérieur. Mesure les pièces, puis dessine-les à l'échelle. Écris les dimensions en cm. Vérifie ensuite :</p><ul><li>Est-ce que deux pièces se touchent ?</li><li>Par où passent les câbles ?</li><li>Est-ce que je peux brancher l'alimentation quand la boîte est fermée ?</li></ul>"
  + koffi("<p>Voici l'idée A : de face, sans son couvercle, puis de côté.</p>" + '<div class="duo coupe"><figure class="dess"><svg viewBox="0 0 480 350" role="img" aria-label="Boîtier vu de face, sans couvercle : écran en haut, buzzer à gauche, carte Uno en bas à droite"><rect x="40" y="20" width="400" height="267" fill="#EDF5EF" stroke="#1E7F46" stroke-width="12"/><rect x="140" y="42" width="252" height="92" fill="#A4551F"/><rect x="152" y="54" width="228" height="68" fill="#CFE3C0" stroke="#14211E"/><text x="266" y="94" text-anchor="middle" font-size="18">Écran</text><circle cx="115" cy="186" r="20" fill="#14211E"/><text x="115" y="226" text-anchor="middle" font-size="16">Buzzer</text><rect x="225" y="142" width="184" height="133" fill="#A4551F" stroke="#14211E"/><rect x="217" y="208" width="38" height="36" fill="#B9C4BF" stroke="#14211E"/><text x="322" y="198" text-anchor="middle" font-size="18" style="fill:#fff">Carte Uno</text><path d="M40 306V318M40 312H440M440 306V318" stroke="#14211E" stroke-width="2" fill="none"/><text x="240" y="338" text-anchor="middle" font-size="17">15 cm</text></svg></figure>'
  '<figure class="dess"><svg viewBox="0 0 300 350" role="img" aria-label="Boîtier vu de côté, en coupe : la carte est vissée au fond, l\'écran et le buzzer sont derrière le couvercle"><path fill="#1E7F46" fill-rule="evenodd" d="M80 20H213V287H80ZM90 30V277H203V30Z"/><rect x="150" y="42" width="58" height="92" fill="#A4551F"/><rect x="206" y="54" width="8" height="68" fill="#CFE3C0" stroke="#14211E"/><rect x="176" y="172" width="30" height="28" fill="#14211E"/><rect x="104" y="142" width="8" height="133" fill="#A4551F"/><rect x="112" y="208" width="20" height="36" fill="#B9C4BF"/><path d="M90 156H104M90 262H104" stroke="#14211E" stroke-width="4"/><text x="222" y="92" font-size="16">Écran</text><text x="222" y="192" font-size="16">Buzzer</text><text x="72" y="212" text-anchor="end" font-size="16">Carte</text><path d="M80 306V318M80 312H213M213 306V318" stroke="#14211E" stroke-width="2" fill="none"/><text x="146" y="338" text-anchor="middle" font-size="17">5 cm</text></svg></figure></div>')),
 ("algorithme", "Étape 4 · Écrire l'algorithme", METH + "<p>Un algorithme est écrit avec des phrases simples, pas avec du code. La carte répète ces étapes sans arrêt.</p><ul><li>Commence par ce que le système mesure.</li><li>Écris chaque décision avec <strong>Si… alors… sinon…</strong></li><li>Choisis un <strong>seuil</strong> : la valeur qui sépare deux situations.</li><li>Termine par ce que le système montre ou fait.</li></ul>"
  + koffi('<ol class="algo"><li>Mesurer la température de l\'air qui sort du climatiseur.</li><li><strong>Si</strong> elle est plus basse que 22 °C, <strong>alors</strong> le climatiseur marche. <strong>Sinon</strong>, il est éteint. (2.1)</li><li><strong>Si</strong> le climatiseur marche, <strong>alors</strong> ajouter le temps passé au coût du jour. (3.2)</li><li><strong>Si</strong> la porte vient de s\'ouvrir <strong>et si</strong> le climatiseur marche, <strong>alors</strong> sonner. (2.2, 3.1, 3.4)</li><li>Afficher l\'état du climatiseur et le coût. (3.6)</li><li><strong>Si</strong> 24 h ont passé, <strong>alors</strong> remettre le coût à zéro. (3.3)</li></ol>'
  "<p>Le seuil est 22 °C, parce que cette valeur est entre 17 °C (en marche) et 28 °C (éteint).</p>")),
 ("comparer", "Étape 5 · Comparer et choisir", METH + "<p>Mets tes idées face à tes contraintes, repère par repère. Réponds par oui ou non, avec une raison. Une idée qui échoue à une contrainte doit être corrigée ou abandonnée. Écris ensuite ton choix : « Je choisis l'idée…, parce que… »</p>"
  + koffi("<p>Les contraintes absentes du tableau ont la même réponse pour les deux idées.</p>"
  + tab([("Repère", 20), ("Idée A : contact et buzzer", 40), ("Idée B : mouvement et lumière", 40)], [("2.2 porte", OUI + "Le contact change seulement quand la porte s'ouvre.", NON + "Koffi passe près de la porte sans sortir, et le système croit qu'il sort."), ("3.5 alerte", OUI + "Il l'entend, même les mains prises.", NON + "Il regarde la porte, pas le boîtier."), ("4.4 passage", OUI + "Le câble suit le haut du mur.", OUI + "Il n'y a pas de câble vers la porte.")])
  + "<p><strong>Mon choix.</strong> Je choisis l'idée A, parce qu'elle répond à toutes mes contraintes. L'idée B est plus simple à installer, mais elle échoue aux contraintes 2.2 et 3.5. Koffi risquerait de sortir sans remarquer l'alerte.</p>")),
 ("essai", "Essaie : quelle contrainte est oubliée ?", '<p>Chaque idée oublie une contrainte de Koffi. Laquelle ?</p><div class="jeu" id="jeu"></div>'),
 ("questions", "Avant de continuer, demande-toi", "<ul><li>Est-ce que j'ai au moins deux idées vraiment différentes ?</li><li>Est-ce que chaque idée a un croquis, une vue en coupe et un algorithme ?</li><li>Est-ce que chaque pièce porte le repère de sa contrainte ?</li><li>Est-ce que j'ai additionné les prix, boîtier compris (E.1) ?</li><li>Est-ce que je dis pourquoi je garde une idée, et pourquoi je laisse l'autre ?</li></ul><p><strong>Ensuite :</strong> découpe le travail dans ton <a href=\"Organigramme-de-creation.html\">organigramme de création</a>.</p>"),
], "<script>" + JEU + '''
jeu(document.getElementById("jeu"),[["Le système marche avec quatre piles.",0,"Les piles seraient vides avant 7 jours."],["L'écran affiche seulement « 0,9 kWh ».",2,"Koffi veut lire un coût en FCFA."],["Le câble de la porte est posé par terre, devant la porte.",3,"Koffi peut marcher dessus ou tomber."],["Le système coupe lui-même le courant du climatiseur.",4,"Il serait relié au secteur : c'est dangereux."]],["1.2 durée","2.2 porte","3.6 coût","4.4 passage","E.2 sécurité"]);
</script>''')

# ---------- Plan de recherche et énoncé : les tableaux viennent des anciennes pages ----------
def anciens(f):
    t = open(f"brouillon/{f}-ancien.html", encoding="utf-8").read().replace("Arduino ou ESP32", "Arduino")
    return t, re.findall(r'<div class="tab[^"]*">.*?</table></div>', t, flags=re.S)
def extrait(t, a, b): i = t.index(a); return t[i:t.index(b, i) + len(b)]
Q, T = anciens("Plan-de-recherche")
SCH = extrait(Q, '<figure class="schema" aria-label="Les étapes de la recherche">', "</figure>")
BAR = extrait(Q, '<figure class="schema" aria-label="Consommation par appareil">', "</figure>")
ORD = lambda t: "<ol>" + "".join(f"<li>{x}</li>" for x in t) + "</ol>"
page("Plan-de-recherche.html", "Le plan de recherche", "Partir du problème d'un client, et trouver ce que le système doit faire.", [
 ("but", "Pourquoi chercher avant de construire ?", "<p>Un bon système commence par un <strong>problème à résoudre</strong> ou un <strong>besoin</strong>, pas par une carte ou un capteur. Avant de construire, tu fais une recherche pour savoir quoi faire.</p>"
  + encadre("retenir", "La règle", "<p>Pour chaque recherche, demande-toi : <strong>qu'est-ce que la réponse me dira de faire ?</strong> Si tu ne sais pas répondre, cette recherche ne te sert à rien.</p>")
  + "<p>Tu commences par écrire ton <strong>plan de recherche</strong>. Ensuite, la recherche avance en cinq étapes :</p>" + SCH.replace("je sélectionne", "tu sélectionnes")),
 ("preparer", "Étape 0 · Préparer le plan de recherche", METH + "<p>Ton plan est un tableau. Il dit <strong>ce que</strong> tu vas chercher, <strong>comment</strong>, <strong>pourquoi</strong> et <strong>quand</strong>. Écris-le <strong>avant</strong> de chercher. Il contient tes questions, jamais tes résultats.</p>"
  + tab([("Colonne", 26), ("Ce que tu écris", 74)], [
   ("Sur quoi chercher ?", "Une question précise, sans nom de composant."),
   ("Type de recherche", "<strong>RP</strong> recherche primaire, sur place, auprès du client. <strong>RS</strong> recherche secondaire, dans un document ou un site. <strong>RB</strong> brainstorming. <strong>RR</strong> réflexion."),
   ("Pourquoi ?", "Ce que la réponse te permettra de faire, puis : « Sans cette réponse, je ne peux pas… »"),
   ("Priorité", '<span class="prio p1">1</span> la réponse peut changer tout le projet, ou éviter un accident. <span class="prio p2">2</span> sans elle, le système ne rend pas service au client. <span class="prio p3">3</span> elle améliore la solution.'),
   ("Date", "La vraie date de ta recherche.")])
  + "<p>Il te manque encore les <strong>fonctions</strong> de ton système : tu ajouteras ces lignes après l'étape 3. Pour chaque site, note l'adresse et ce que tu y as appris. Vérifie que l'information est valable dans ton pays.</p>"
  + encadre("erreur", "Sécurité", "<p>N'ouvre aucun appareil et ne mesure jamais toi-même le courant du secteur. Le compteur, les étiquettes et, si besoin, un wattmètre du commerce te donnent les chiffres.</p>")
  + koffi("<p><strong>Son problème.</strong> Koffi est étudiant. Il consomme trop d'électricité dans sa chambre, et ses factures lui reviennent cher. Il aimerait un système qui l'aide à faire des économies.</p><p>Voici le plan au départ. Les numéros viendront quand le plan sera complet.</p>" + T[0])),
 ("besoins", "Étape 1 · Rechercher les besoins du client", METH + ORD(["<strong>Pose des questions ouvertes</strong>, sans proposer de solution. Observe aussi ce qui se passe vraiment.", "<strong>Écris les besoins</strong> avec la phrase « Mon client a besoin de… ». Ne devine pas, et ne pense pas encore au système.", "<strong>Classe-les</strong>, du plus important au moins important, avec une preuve."])
  + koffi("<p><strong>Mes questions.</strong> « Raconte-moi ta journée dans ta chambre. » « Qu'est-ce qui te gêne dans ta facture ? » Pendant 7 jours, Koffi note quels appareils marchent et s'il est là.</p><p><strong>Mes résultats.</strong> Je calcule l'électricité consommée par jour : puissance écrite sur l'étiquette × nombre d'heures.</p>" + BAR
  + "<p>Le climatiseur consomme presque trois quarts du total. Et il marche <strong>2 heures par jour dans une chambre vide</strong>, parce que Koffi oublie de l'éteindre en sortant.</p><p><strong>Ses besoins, du plus important au moins important :</strong></p>" + ORD(["Ne plus oublier le climatiseur quand il sort.", "Savoir ce que le climatiseur lui coûte.", "Dépenser moins en lumière."]))),
 ("possibles", "Étape 2 · Rechercher les fonctions liées aux besoins", METH + "<p>Prends chaque besoin et demande : <strong>que pourrait faire le système pour y répondre ?</strong> Note toutes les fonctions, sans choisir. Une fonction commence par un <strong>verbe</strong>.</p>"
  + koffi(T[2] + "<p>J'ai maintenant un ensemble de cinq fonctions. C'est dans cet ensemble que je vais choisir.</p>")),
 ("fonctions", "Étape 3 · Sélectionner les fonctions", METH + "<p>Pour chaque fonction, pose-toi trois questions :</p><ul><li>Répond-elle à un besoin <strong>important</strong> ?</li><li>Est-elle <strong>faisable</strong> avec un système en 5 V ?</li><li>Est-elle <strong>sans danger</strong> ?</li></ul><p>Garde <strong>trois fonctions au maximum</strong>, et numérote-les F1, F2 et F3. Montre ton choix à ton client. Ajoute ensuite une ligne à ton plan pour chaque fonction gardée.</p>" + koffi(T[3])),
 ("caracteristiques", "Étape 4 · Rechercher les caractéristiques de chaque fonction", METH + "<p>Pour chaque fonction gardée, cherche ce que tu dois savoir pour qu'elle marche bien. Ta question ne contient <strong>ni composant ni solution</strong>.</p>"
  + tab([("À éviter", 40), ("Mieux", 60)], [("Quel capteur vais-je utiliser ?", "À quoi voit-on que… ?"), ("Quel écran est le meilleur ?", "Quand et où mon client a-t-il besoin de l'information ?"), ("Quel son choisir ?", "Combien de temps a-t-on pour avertir mon client ?")]) + koffi(T[4])),
 ("ergonomie", "Étape 5 · Rechercher l'ergonomie et la sécurité", METH + "<p>Tu connais tes fonctions : tu peux <strong>préciser</strong> les questions écrites au départ.</p>"
  + tab([("Sujet", 28), ("Ce que tu cherches", 72)], [("Ergonomie", "Ce que le client peut voir, entendre et atteindre, et la place disponible."), ("Sécurité", "Les dangers autour du système : électricité, eau, chaleur, chute."), ("Énergie et budget", "La source d'énergie, la durée sans intervention, la somme à ne pas dépasser."), ("Produits existants", "Ce qui répond déjà à une partie du besoin.")])
  + koffi(tab([("Sujet", 28), ("Ce que je précise", 72)], [("Ergonomie", "Je l'observe au moment où il sort, avec son sac."), ("Sécurité", "Je regarde autour du climatiseur : prises, câbles, eau qui coule."), ("Énergie et budget", "Je cherche les prises près de la porte."), ("Produits existants", "Je cherche des produits liés à F1, F2 ou F3.")]))),
 ("plan", "Étape 6 · Terminer le plan", METH + "<p>Reprends ton plan de départ. Ajoute les lignes F1, F2 et F3, précise tes questions, puis numérote les lignes et les recherches : RP-1, RP-2, RS-1…</p>" + koffi("<p>Voici le plan complet.</p>" + T[6 if "RP-1" in T[6] else 7])),
 ("questions", "Avant de continuer, demande-toi", "<ul><li>Est-ce que j'ai écrit mon plan avant de chercher, et ajouté mes fonctions après l'étape 3 ?</li><li>Est-ce que je sais ce dont mon client a vraiment besoin ?</li><li>Est-ce que j'ai gardé trois fonctions au maximum, et est-ce que mon client est d'accord ?</li><li>Est-ce que j'ai une ligne de recherche pour chaque fonction gardée ?</li><li>Est-ce que j'ai pensé à l'ergonomie, à la sécurité, à l'énergie, au budget et aux produits existants ?</li><li>Est-ce que j'ai justifié chaque priorité avec « Sans cette réponse, je ne peux pas… » ?</li><li>Est-ce que mes questions ne nomment aucun composant ?</li></ul><p><strong>Ensuite :</strong> raconte une journée de ton client dans <a href=\"Fonctions-et-sous-systemes.html\">Fonctions et sous-systèmes</a>. À toi de jouer dans <a href=\"Projet-A.html\">Le projet, partie A</a>.</p>"),
], pied="Koffi et ses chiffres sont inventés. Les sites cités existent.")

E_, U = anciens("Enonce-du-projet")
JUST = extrait(E_, '<p>Koffi oublie souvent', "</p>"); CONC = extrait(E_, "<p><strong>Ma conclusion</strong>", "</p>"); CHG = extrait(E_, "<p>J'avais écarté", "</p>"); ENO = extrait(E_, "<p><strong>Pour qui et pourquoi.</strong>", "lui a coûté.</p>")
page("Enonce-du-projet.html", "Produits existants et énoncé", "Justifier le besoin, comparer trois produits, puis dire ce que tu vas créer.", [
 ("but", "À quoi sert cette page", "<p>Tu as fini ta <a href=\"Plan-de-recherche.html\">recherche</a>. Avant le cahier des charges, tu dois pouvoir dire <strong>pourquoi</strong> ton projet est utile, <strong>ce qui existe déjà</strong>, <strong>ce que ta solution doit respecter</strong> et <strong>ce que tu vas créer</strong>.</p>"),
 ("justifier", "Étape 1 · Justifier le besoin", METH + "<p><strong>Expliquer</strong>, c'est dire quel est le problème et d'où il vient. <strong>Justifier</strong>, c'est prouver qu'il vaut la peine d'être résolu. Réponds à cinq questions avec des faits de ta recherche, puis écris un paragraphe :</p>" + ORD(["Qui a le problème ?", "Quel est le problème, et d'où vient-il ?", "Quelle preuve ai-je ?", "Quelle est la conséquence pour cette personne ?", "Pourquoi faut-il un système ?"]) + koffi(U[0].replace("Pour Koffi", "Réponse") + "<p><strong>Ma justification.</strong> " + JUST[3:])),
 ("produits", "Étape 2 · Comparer des produits qui existent déjà", METH + "<p>Choisis trois produits <strong>différents</strong>, qui répondent chacun à une partie du besoin. Ne cherche pas le meilleur à acheter : cherche <strong>ce que chacun t'apprend</strong>. Utilise la même grille pour les trois :</p><ul><li>Ce qu'il fait, et les fonctions F1, F2, F3 auxquelles il répond.</li><li>Son ergonomie, son énergie, sa sécurité et son prix.</li><li>Sa limite pour ton client.</li><li>Ce que tu en retiens pour ton projet.</li></ul>" + koffi(U[1] + CONC + "<p><strong>Ce que l'analyse change.</strong> " + CHG[3:])),
 ("doit", "Étape 3 · Noter ce que ta solution doit respecter", METH + "<p>Relis ta recherche et tes trois produits. Pour chaque domaine, écris une phrase : « Ma solution doit… parce que… » S'il n'y a rien à dire, écris RAS (rien à signaler). Le cahier des charges ajoutera ensuite un niveau exigé et un test.</p>"
  + koffi(tab([("Domaine", 18), ("Ma solution doit…", 40), ("Parce que…", 42)], [("Énergie", "rester allumée 7 jours sans que Koffi s'en occupe", "Koffi veut bien s'en occuper une fois par semaine, pas plus."), ("Capteurs", "repérer que le climatiseur marche avant d'avertir", "une alarme qui sonne à chaque sortie finit par être ignorée."), ("Alerte", "se faire remarquer très vite, même les mains prises", "Koffi part 5 à 8 s après avoir ouvert la porte."), ("Affichage", "montrer le coût en FCFA", "un prix se comprend mieux qu'un nombre de kWh."), ("Place", "être petite et tenir à côté de la porte", "il y a peu de place dans la chambre."), ("Sécurité", "rester loin du secteur et de l'eau", "le climatiseur est branché sur le 220 V et de l'eau peut en couler."), ("Budget", "coûter 12 000 FCFA au plus", "c'est ce que Koffi peut dépenser.")]))),
 ("enonce", "Étape 4 · Écrire l'énoncé du projet", METH + "<p>L'énoncé résume ce que tu as appris et dit ce que tu vas créer. Il est <strong>court</strong>, et écrit <strong>avec tes propres mots</strong>. Il a quatre parties :</p>" + ORD(["Pour qui et pourquoi.", "Ce que ma recherche m'a appris.", "Ce que les produits m'ont appris.", "Ce que je vais créer, avec mes trois fonctions au maximum."]) + "<p>Chaque phrase vient d'une recherche ou d'un produit analysé. Ne nomme aucun composant.</p>" + koffi(ENO)),
 ("questions", "Avant de continuer, demande-toi", "<ul><li>Est-ce que je prouve le besoin avec des faits de ma recherche ?</li><li>Est-ce que j'ai analysé trois produits vraiment différents ?</li><li>Est-ce que je dis ce que chaque produit m'apprend ?</li><li>Est-ce que chaque « Ma solution doit… » a son « parce que… » ?</li><li>Est-ce que quelqu'un qui ne connaît pas mon projet comprend ce que je vais créer, et pour qui ?</li></ul><p><strong>Ensuite :</strong> mesure chaque phrase « Ma solution doit… » dans ton <a href=\"Cahier-des-charges.html\">cahier des charges</a>.</p>"),
], pied="Koffi et ses chiffres sont inventés. Les trois produits existent. Leurs prix sont ceux des sites français cités, sans la livraison, et peuvent changer.")
