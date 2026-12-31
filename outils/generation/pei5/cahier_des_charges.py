# Génère Cahier-des-charges.html. Lancer depuis fr/pei5/arduino-esp32 : python3 ../../../outils/generation/pei5/cahier_des_charges.py
P='./'
s=open(P+'brouillon/Cahier-des-charges-ancien.html',encoding='utf8').read()
tete=s[:s.index('</head>')].replace("<title>Cahier des charges : savoir si c'est réussi</title>","<title>Le cahier des charges d'un système Arduino</title>")
assert "d'un système" in tete
css='''<style>
.a-menu .page main .txt{max-width:75ch}
.k1{--k:#6B4FA0}.k2{--k:#2F6296}.k3{--k:#A4551F}.k4{--k:#1E7F46}.k5{--k:#14211E}
.orgn{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 14px;margin:16px 0}
.orgn>*{text-align:center;padding:12px 10px;line-height:1.35}
.orgn .ens,.orgn .cir{border:2px solid #14211E;background:#fff;font-weight:700}
.orgn .ens{grid-column:2/4}
.orgn .tr{grid-column:1/-1;height:34px;padding:0;position:relative}
.orgn .tr i{position:absolute;background:#14211E}
.orgn .cir{grid-column:2/4}
.orgn .bl{border:2px solid var(--k);border-top-width:8px;background:#fff}
.orgn .bl b{display:block;color:var(--k);font-size:1.08rem}
.orgn .l1{grid-row:3/6;align-self:start}
.orgn .p1{grid-column:1}.orgn .p2{grid-column:2}.orgn .p3{grid-column:3}.orgn .p4{grid-column:4}
.fct{list-style:none;margin:0!important;padding:0!important;display:grid;gap:8px}
.fct li{border-left:8px solid var(--k);background:#F8FAF8;padding:8px 14px}
.pieu{overflow-x:auto}.pieu svg{display:block;min-width:620px;width:100%;max-width:860px;height:auto;font-family:var(--f-body)}
.ct{margin:26px 0 0}.ct h3{margin:0;padding:10px 14px;background:var(--k);color:#fff}
.ct .tab{margin:0;border-color:var(--k)}.ct th{background:#EEF3F0;color:#14211E}
.ct td:first-child{font-weight:700;color:var(--k)}
.pq{margin:0!important;padding:10px 14px;background:#F8FAF8;border:1px solid var(--k);border-top:0;max-width:none!important}
.dess{border:1.5px solid #14211E;overflow-x:auto;margin:14px 0}.dess svg{display:block;width:100%;min-width:620px;height:auto;font-family:var(--f-body)}
.dess text{fill:#14211E}.dess g>circle+text,.dess [data-p=carte] text{fill:#fff}
.dess .air,.dess .ouvre,.dess .son{visibility:hidden}.dess .led{fill:#B9C4BF}
.gl{display:none}
.jeu{display:grid;gap:10px;margin:14px 0}.jeu>div{border:1px solid var(--line);padding:12px 14px}
.jeu p{margin:0 0 8px}.jeu .ch{display:flex;flex-wrap:wrap;gap:8px}
.jeu button{font:inherit;font-size:.95rem;min-height:44px;padding:6px 14px;border:2px solid #0E4A42;background:#fff;color:#0E4A42;cursor:pointer}
.jeu button.bon{background:#1E7F46;border-color:#1E7F46;color:#fff}.jeu button.faux{border-color:#B83A33;color:#B83A33;text-decoration:line-through}
.jeu .rep{margin:8px 0 0}.jeu .rep:empty{display:none}
@media(max-width:700px){.orgn{grid-template-columns:minmax(0,1fr);gap:10px}.orgn>*{grid-column:1!important;grid-row:auto!important}.orgn .tr{display:none}.orgn .cir{border-style:dashed}.orgn .l1.p4{order:9}main>section{padding:18px 14px}.gl{display:block;font-size:.9rem;color:var(--muted)}
.ct table,.ct tbody,.ct tr,.ct td{display:block;min-width:0;width:auto}.ct thead,.ct colgroup{display:none}.ct tr{padding:10px 14px;border-bottom:1px solid var(--k)}.ct tr:last-child{border-bottom:0}.ct td{border:0!important;padding:2px 0!important}.ct td:nth-child(n+3)::before{content:attr(data-l) " : ";font-weight:700}
.evi table{min-width:0!important}.evi td,.evi th{padding:8px 6px!important}}
@media print{.jeu{display:none}}
</style>'''
def tab(n,nom,rows,pq):
    L=''.join('<tr>'+''.join(f'<td data-l="{l}">{c}</td>' for l,c in zip(('Repère','Contrainte','Niveau exigé','Test'),r))+'</tr>' for r in rows)
    return f'<div class="ct k{n}"><h3>Tableau {n} : {nom}</h3><div class="tab"><table><colgroup><col style="width:17%"><col style="width:37%"><col style="width:21%"><col style="width:25%"></colgroup><thead><tr><th>Repère</th><th>Contrainte</th><th>Niveau exigé</th><th>Test</th></tr></thead><tbody>{L}</tbody></table></div><p class="pq"><strong>J\'ai choisi ces niveaux parce que</strong> {pq}</p></div>'
T=tab(1,'Alimentation',[
('1.1 tension','Le système doit fonctionner sous une tension sans danger.','5 V au plus',"Contrôle de l'enseignant avant l'essai"),
('1.2 durée',"Le système doit rester allumé sans que Koffi s'en occupe.",'7 jours de suite','Koffi note chaque arrêt : 0 arrêt')],
"le secteur est dangereux, et Koffi veut bien s'occuper du système une fois par semaine, pas plus.")
T+=tab(2,'Capteurs',[
('2.1 climatiseur','Le système doit repérer si le climatiseur marche (F1).','10 fois sur 10, en 2 min au plus','5 allumages et 5 arrêts, au chronomètre'),
('2.2 porte',"Le système doit repérer l'ouverture de la porte (F2).",'10 fois sur 10','10 ouvertures comptées')],
"l'air sort à 17 °C quand le climatiseur marche et à 28 °C quand il est arrêté. Il change en 1 min environ. Et une seule ouverture oubliée suffit pour que Koffi parte sans être averti.")
T+=tab(3,'Traitement et communication',[
('3.1 décision',"Le système doit décider d'avertir seulement si le climatiseur marche (F2).",'0 erreur sur 20 sorties',"10 sorties climatiseur allumé. 10 sorties climatiseur éteint, 2 min après l'arrêt"),
('3.2 calcul','Le système doit calculer le coût du jour (F3).','Juste à 20 FCFA près','Comparer avec un calcul à la main pendant 3 h'),
('3.3 remise à zéro','Le système doit remettre le coût à zéro chaque jour (F3).','Toutes les 24 h, à 10 min près',"Noter l'heure de la remise à zéro 2 jours de suite"),
('3.4 rapidité',"Le système doit avertir Koffi avant qu'il soit parti (F2).","Moins de 2 s après l'ouverture de la porte",'10 sorties, au chronomètre'),
('3.5 alerte','Le système doit être remarqué par Koffi, même les mains prises (F2).','10 fois sur 10','10 essais avec Koffi et son sac'),
('3.6 coût','Le système doit montrer le coût du jour en FCFA (F3).','Trouvé en moins de 5 s','Demander le coût à Koffi 5 soirs de suite')],
"une heure de climatiseur coûte 108 FCFA. Et Koffi est parti 5 à 8 s après avoir ouvert la porte, souvent les mains prises.")
T+=tab(4,'Boîtier',[
('4.1 taille','Le boîtier doit loger la carte et tenir à côté de la porte.','15 × 10 × 5 cm au plus','Mesure à la règle'),
('4.2 accès',"Le boîtier doit s'ouvrir sans se casser.",'5 fois sur 5','Ouvrir et refermer 5 fois'),
('4.3 protection',"Le boîtier doit rester fixé, à l'abri de l'eau.",'7 jours','Vérification après 7 jours'),
('4.4 passage','Le boîtier doit être placé pour laisser le passage libre.','Aucun câble dans le passage','Contrôle dans la chambre')],
"il y a peu de place près de la porte, et de l'eau peut couler du climatiseur.")
T+=tab(5,"L'ensemble (E)",[
('E.1 budget','Le système doit respecter le budget de Koffi, boîtier compris.','12 000 FCFA au plus','Addition des prix'),
('E.2 sécurité','Le système doit rester séparé du secteur et du climatiseur.','Aucune liaison directe',"Contrôle de l'enseignant avant l'essai"),
('E.3 test global','Les quatre sous-systèmes doivent fonctionner ensemble, boîtier fermé.','10 sorties réussies sur 10','10 sorties avec le système installé'),
('E.4 besoin','Le système doit réduire le gaspillage de Koffi.','15 min par jour au plus dans la chambre vide','Koffi note ses oublis pendant 7 jours')],
"Koffi peut dépenser 12 000 FCFA, et son climatiseur marche 2 h par jour dans une chambre vide.")
def bx(x,y,c,a,b): return f'<rect x="{x-112}" y="{y-34}" width="224" height="68" fill="#fff" stroke="{c}" stroke-width="3"/><text x="{x}" y="{y-6}" text-anchor="middle" font-weight="700">{a}</text><text x="{x}" y="{y+18}" text-anchor="middle">{b}</text>'
pieu='<div class="pieu"><svg viewBox="0 0 800 390" font-size="17" fill="#14211E" role="img" aria-label="Pieuvre du sous-système Capteurs, relié au climatiseur, à la porte, à l\'alimentation, à l\'affichage et au boîtier"><g fill="none" stroke="#14211E" stroke-width="2.5"><path d="M400 190Q270 170 120 60"/><path d="M400 190Q270 210 120 290"/><path d="M400 190Q530 170 680 60"/><path d="M400 190Q530 210 680 290"/><path d="M400 190V345"/></g><ellipse cx="400" cy="185" rx="135" ry="48" fill="#2F6296"/><text x="400" y="191" text-anchor="middle" font-size="21" font-weight="700" fill="#fff">2 Capteurs</text>'+bx(120,60,'#14211E','Climatiseur',"2.1 repérer s'il marche")+bx(120,290,'#14211E','Porte',"2.2 repérer l'ouverture")+bx(680,60,'#A4551F','3 Traitement',"3.1 décider d'avertir")+bx(680,290,'#1E7F46','4 Boîtier','4.4 laisser le passage')+bx(400,345,'#6B4FA0','1 Alimentation','1.1 fournir 5 V au plus')+'</svg></div>'
M='<p class="meth">La méthode</p>'
def K(h,t="L'exemple de Koffi"): return f'<div class="koffi"><p class="titre">{t}</p>{h}</div>'
def tb(cols,rows): return '<div class="tab"><table style="min-width:0"><thead><tr>'+''.join(f'<th>{c}</th>' for c in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
S=[('projet','La fiche du projet',M+'<p>Avant de découper ton système, présente ton projet. Cette fiche ne contient ni composant, ni code.</p>'+tb(['À remplir','Ce que tu écris'],[('Nom du projet','Un nom court'),('Pour qui ?','Ton client'),('Besoin','Ce dont il a besoin, en une phrase'),('Fonctions','F1, F2 et F3, avec un verbe'),('Lieu','Où sera le système, et ce qui peut le gêner')])+K('''<div class="tab"><table style="min-width:0"><colgroup><col style="width:28%"><col></colgroup><thead><tr><th>À remplir</th><th>Réponse</th></tr></thead><tbody><tr><td>Nom du projet</td><td>Alerte clim</td></tr><tr><td>Pour qui ?</td><td>Koffi, étudiant</td></tr><tr><td>Besoin</td><td>Ne plus oublier son climatiseur allumé quand il sort, et savoir ce qu'il lui coûte</td></tr><tr><td>Fonctions</td><td>F1 Repérer que le climatiseur marche<br>F2 Avertir Koffi quand il sort<br>F3 Indiquer le coût du jour</td></tr><tr><td>Lieu</td><td>Une chambre : peu de place près de la porte, et de l'eau qui peut couler du climatiseur</td></tr></tbody></table></div>''')),
('blocs','Étape 1 · Expliquer les sous-systèmes',M+'''<p>Un système Arduino est trop grand pour un seul tableau. On le découpe en trois blocs : l'alimentation, le circuit et le boîtier. Le circuit se divise en deux : les capteurs qui observent, puis le traitement et la communication. Cela fait quatre sous-systèmes.</p><p>Les capteurs sont à part parce qu'ils se placent <strong>à l'extérieur du boîtier</strong>, près de ce qu'ils observent. Le reste du circuit est à l'intérieur.</p>
<div class="orgn"><div class="ens">E · L'ensemble : ton système</div><div class="tr"><i style="left:50%;top:0;width:2px;height:34px"></i><i style="left:12.5%;right:12.5%;top:16px;height:2px"></i><i style="left:12.5%;top:16px;width:2px;height:18px"></i><i style="right:12.5%;top:16px;width:2px;height:18px"></i></div>
<div class="bl l1 p1 k1"><b>1 Alimentation</b>La source d'énergie et son câble</div><div class="cir">Circuit</div><div class="bl l1 p4 k4"><b>4 Boîtier</b>La boîte, ses ouvertures et ses fixations</div>
<div class="tr" style="grid-column:2/4;grid-row:4"><i style="left:50%;top:0;width:2px;height:16px"></i><i style="left:24%;right:24%;top:16px;height:2px"></i><i style="left:24%;top:16px;width:2px;height:18px"></i><i style="right:24%;top:16px;width:2px;height:18px"></i></div>
<div class="bl p2 k2" style="grid-row:5"><b>2 Capteurs</b>Ce qui observe</div><div class="bl p3 k3" style="grid-row:5"><b>3 Traitement et communication</b>La carte, son programme, et ce que ton client entend et voit</div></div><p>Ces blocs sont les mêmes pour tous les projets Arduino. Tu changes seulement ce que tu écris dedans.</p>'''+K(tb(['Sous-système','Chez Koffi'],[('1 Alimentation',"L'énergie prise dans la chambre"),('2 Capteurs','Ce qui observe le climatiseur et la porte'),('3 Traitement et communication',"Ce qui décide, avertit Koffi et montre le coût"),('4 Boîtier',"Ce qui protège les pièces, à côté de la porte"),("E L'ensemble","L'alerte de Koffi, complète")]))),
('fonctions','Étape 2 · Donner la fonction principale de chacun',M+'<p>Une fonction principale commence par un verbe. Elle dit à quoi sert le sous-système, en une seule phrase.</p>'+tb(['Sous-système','Sa fonction commence souvent par'],[('1 Alimentation','Fournir…'),('2 Capteurs','Observer…, mesurer…'),('3 Traitement et communication','Décider…, puis avertir…, montrer…, arroser…'),('4 Boîtier','Protéger…, maintenir…'),("E L'ensemble",'Aider le client à…')])+K('''<ul class="fct"><li class="k1"><strong>1 Alimentation :</strong> fournir l'énergie, sans danger.</li><li class="k2"><strong>2 Capteurs :</strong> observer le climatiseur et la porte.</li><li class="k3"><strong>3 Traitement et communication :</strong> décider, puis avertir Koffi et lui montrer le coût.</li><li class="k4"><strong>4 Boîtier :</strong> protéger les composants et les maintenir en place.</li><li class="k5"><strong>E L'ensemble :</strong> aider Koffi à ne plus gaspiller.</li></ul>''')),
('pieuvre','Étape 3 · Faire la pieuvre',M+'''<ol><li>Place un sous-système au centre.</li><li>Relie-le à tout ce qui l'entoure : le client, les objets, et les autres sous-systèmes.</li><li>Sur chaque bras, écris ce qu'il doit faire. Chaque bras donne au moins une contrainte.</li></ol><p>Fais une pieuvre par sous-système.</p><aside class="encadre retenir"><p class="etiquette">À retenir</p><p>Pour chaque capteur, demande-toi toujours : d'où vient son énergie, et par où son câble entre-t-il dans le boîtier ?</p></aside>'''+K('<p>Voici la pieuvre de ses capteurs.</p><p class="gl">Fais glisser le dessin pour tout voir.</p>'+pieu)),
('contraintes','Étape 4 · Écrire les contraintes',M+'''<p>Fais un tableau par sous-système, puis un tableau pour l'ensemble. Une ligne est une contrainte :</p>'''+tb(['Repère','Contrainte','Niveau exigé','Test'],[('Un numéro et un mot : dans « 2.1 terre », 2 est le sous-système et 1 est la contrainte','Une phrase avec « doit »','Une valeur que l\'on mesure ou que l\'on compte','Comment tu vérifieras')])+'''<p>Sous chaque tableau, écris : « J'ai choisi ces niveaux parce que… », avec les résultats de ta recherche. Voici deux erreurs fréquentes, pour un arrosage automatique :</p><div class="tab evi"><table><thead><tr><th>À éviter</th><th>Pourquoi</th><th>Mieux</th></tr></thead><tbody><tr><td>Le système doit arroser assez.</td><td>« Assez » ne se mesure pas.</td><td>Un quart de litre par arrosage.</td></tr><tr><td>Le système doit avoir une pompe.</td><td>C'est déjà une solution.</td><td>Le système doit amener l'eau jusqu'à la plante.</td></tr></tbody></table></div>'''+K(T)),
('reperes','Retrouver les contraintes dans tes idées',M+'''<p>Quand tu dessines une idée, colle le numéro de la contrainte sur la pièce qui y répond. La couleur montre le sous-système. Le numéro suffit si ton dossier est en noir et blanc.</p><p>Sous ton croquis, explique chaque repère. S'il manque un repère sur ton croquis et dans ton tableau, tu as oublié une contrainte.</p>'''+K('''<p class="gl">Fais glisser le dessin pour tout voir.</p><div class="dess" id="idee"></div><div class="tab"><table style="min-width:0"><thead><tr><th>Repère</th><th>Comment mon idée y répond</th></tr></thead><tbody><tr><td>2.1 climatiseur</td><td>Une sonde mesure l'air qui sort.</td></tr><tr><td>3.4 rapidité</td><td>Un buzzer sonne dès que la porte s'ouvre.</td></tr><tr><td>4.1 taille</td><td>Tout tient dans une boîte de 15 × 10 × 5 cm.</td></tr></tbody></table></div>''')),
('essai','Essaie : à quel sous-système ?','''<p>Voici les contraintes d'un arrosage automatique. Choisis le sous-système de chacune.</p><div class="jeu" id="jeu"></div>'''),
('questions','Avant de continuer, demande-toi','''<ul><li>Est-ce que chaque fonction F1, F2 et F3 apparaît dans au moins une contrainte ?</li><li>Est-ce que chaque contrainte est une phrase avec « doit » ?</li><li>Est-ce que chaque niveau exigé se mesure ou se compte ?</li><li>Est-ce que chaque contrainte a un test ?</li><li>Est-ce que j'ai écrit sous chaque tableau « J'ai choisi ces niveaux parce que… » ?</li><li>Est-ce que j'ai un test pour l'ensemble, boîtier fermé ?</li><li>Est-ce que je n'ai nommé aucun composant ?</li></ul><p><strong>Ensuite :</strong> cherche plusieurs idées, puis compare-les à tes cinq tableaux. À la fin du projet, reprends les mêmes tableaux et ajoute une colonne « Résultat : oui ou non ».</p>''')]
menu=''.join(f'<li><a href="#{i}">{t.split(" · ")[-1]}</a></li>' for i,t,_ in S)
corps='\n'.join(f'<section id="{i}"><h2>{t}</h2>{h}</section>' for i,t,h in S)
import re
corps=re.sub(r' (?=»|[:;?!](?:\s|<|$))|(?<=«) ','\u00a0',corps)
h=tete+css+'''</head><body>
<script src="cours.js"></script><script src="../../../commun/menu-cours.js"></script>
<header class="board"><div class="board-in"><div class="pins" aria-hidden="true">'''+'<i></i>'*24+'''</div><p class="label">Arduino · La méthode</p>
<h1>Le cahier des charges</h1><p class="desc">Découper ton système en quatre sous-systèmes, puis dire ce que chacun doit réussir.</p></div></header>
<div class="page"><nav class="rail"><p>Sommaire</p><ol>'''+menu+'''</ol></nav>
<main>'''+corps+'''
<footer>Koffi, ses chiffres et ses prix sont inventés.</footer></main></div>
<script src="koffi.js"></script>
<script>
(function(){"use strict";
dessinKoffi(document.getElementById("idee"),{pastilles:true});
var N=["","Alimentation","Capteurs","Traitement et communication","Boîtier","L'ensemble"];
var Q=[["Le système doit repérer que la terre est sèche.",2,"Il observe : ce sont les capteurs."],["Le système doit résister à la pluie.",4,"Il protège les composants : c'est le boîtier."],["Le système doit marcher 14 jours pendant les vacances, sans prise.",1,"C'est une question d'énergie : c'est l'alimentation."],["Le système doit verser un quart de litre d'eau à chaque arrosage.",3,"Le programme décide, puis la pompe agit : c'est le traitement et la communication."],["Le système doit coûter 15 000 FCFA au plus.",5,"Le budget concerne tout le système : c'est l'ensemble."]];
var j=document.getElementById("jeu");
Q.forEach(function(q){var d=document.createElement("div");d.innerHTML="<p><strong>"+q[0]+"</strong></p><div class='ch'>"+[1,2,3,4,5].map(function(n){return "<button type='button' data-n='"+n+"'>"+N[n]+"</button>"}).join("")+"</div><p class='rep' role='status'></p>";
d.onclick=function(e){var b=e.target.closest("button");if(!b)return;var ok=+b.dataset.n===q[1];b.className=ok?"bon":"faux";d.querySelector(".rep").textContent=ok?"Oui. "+q[2]:"Non, essaie encore. Est-ce qu'il observe, décide ou agit, protège, donne de l'énergie, ou est-ce tout le système ?";if(ok)d.querySelectorAll("button").forEach(function(x){x.disabled=true})};j.appendChild(d)});
})();
</script>
</body></html>
'''
open(P+'Cahier-des-charges.html','w',encoding='utf8').write(h)
