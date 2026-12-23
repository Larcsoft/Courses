/* Organigramme de création (services en séquence ou en parallèle) et plan d'action.
   Partagé par les cours Arduino, robots, base de données et sites web. À charger avec commun/organigramme.css.

   <div class="orga-ex"><script type="application/json">[["Service","tâche ; tâche","1, 2","fichier, ce qu'il représente"], …]</script></div>
       dessine un organigramme. Le numéro d'un service est sa place dans la liste.
   <div class="orga-moi" data-cle="arduino"></div>
       tableau à remplir, l'organigramme se dessine dessous. Sans data-cle, rien n'est enregistré.
   <div class="plan-moi" data-cle="arduino"></div>
       plan d'action, qui peut reprendre les services et les tâches de l'organigramme de même clé. */
(function(){
const FR={titre:'Organigramme de création',debut:'Début',fin:'Fin',par:'en parallèle',donne:'Donne : ',nom:'Sans nom',apres:', après ',et:' et ',audebut:', au début',
 soi:n=>`Le service ${n} ne peut pas s’attendre lui-même.`,absent:(a,n)=>`Le service ${a} attend le service ${n}, qui n’existe pas.`,
 boucle:'Des services s’attendent l’un l’autre : corrige la colonne « Après quels services ? ».',
 colO:['No','Service','Ses tâches, dans l’ordre','Après quels services ?','Ce qu’il donne aux autres'],aideO:['','Exemple : Design','Une tâche par ligne','Leurs numéros','Le fichier et ce qu’il représente'],
 colP:['Ordre','Service','Tâche','Séance','Qui ?','Ressources','Finie quand…'],
 vide:'Ton organigramme se dessine ici quand tu remplis le tableau.',plusS:'Ajouter un service',plusT:'Ajouter une tâche',reprendre:'Reprendre mes services et mes tâches',effacer:'Tout effacer',sur:'Appuie encore une fois pour effacer',
 rienO:'Remplis d’abord ton organigramme de création.',corrige:'Corrige d’abord ton organigramme de création.',repris:n=>n?`${n} ligne${n>1?'s':''} ajoutée${n>1?'s':''}. Complète les colonnes vides.`:'Toutes tes tâches sont déjà dans le plan.',
 garde:'Gardé sur cet ordinateur seulement. Recopie-le aussi dans ton cahier ou sur un autre support.',perdu:'Rien n’est enregistré ici : recopie ton organigramme dans ton portfolio avant de quitter la page.'};
const EN={titre:'Creation flowchart',debut:'Start',fin:'End',par:'in parallel',donne:'Gives: ',nom:'No name',apres:', after ',et:' and ',audebut:', at the start',
 soi:n=>`Service ${n} cannot wait for itself.`,absent:(a,n)=>`Service ${a} waits for service ${n}, which does not exist.`,
 boucle:'Some services are waiting for each other: correct the “After which services?” column.',
 colO:['No.','Service','Its tasks, in order','After which services?','What it gives to the others'],aideO:['','Example: Design','One task per line','Their numbers','The file and what it represents'],
 colP:['Order','Service','Task','Lesson','Who?','Resources','Finished when…'],
 vide:'Your flowchart is drawn here when you fill in the table.',plusS:'Add a service',plusT:'Add a task',reprendre:'Bring in my services and tasks',effacer:'Clear everything',sur:'Press once more to clear',
 rienO:'Fill in your creation flowchart first.',corrige:'Correct your creation flowchart first.',repris:n=>n?`${n} row${n>1?'s':''} added. Complete the empty columns.`:'All your tasks are already in the plan.',
 garde:'Kept on this computer only. Copy it into your notebook or onto another support too.',perdu:'Nothing is saved here: copy your flowchart into your portfolio before you leave the page.'};
const TX=document.documentElement.lang.startsWith('en')?EN:FR;
const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const taches=t=>String(t||'').split(/[;\n]+/).map(x=>x.trim()).filter(Boolean);
/* rang : un service vient juste après le plus tardif de ceux dont il dépend */
function rangs(R){
 const T=R.map((r,i)=>({no:i+1,s:(r[1]||'').trim(),l:taches(r[2]),g:(r[4]||'').trim(),d:[...new Set((String(r[3]||'').match(/\d+/g)||[]).map(Number))]})).filter(x=>x.s||x.l.length);
 const par=new Map(T.map(x=>[x.no,x])),pb=[];
 T.forEach(x=>{x.s=x.s||TX.nom;x.d=x.d.filter(n=>{if(n===x.no){pb.push(TX.soi(n));return false}if(!par.has(n)){pb.push(TX.absent(x.no,n));return false}return true})});
 const cours=new Set();let boucle=false;
 const rang=x=>{if(x.r)return x.r;if(cours.has(x)){boucle=true;return 1}cours.add(x);const v=1+Math.max(0,...x.d.map(n=>rang(par.get(n))));cours.delete(x);return x.r=v};
 T.forEach(rang);if(boucle)pb.push(TX.boucle);
 return{T,pb,boucle}}
function coupe(t,n){const l=[];let c='';for(let m of t.split(/\s+/)){while(m.length>n){if(c){l.push(c);c=''}l.push(m.slice(0,n-1)+'-');m=m.slice(n-1)}if(c&&(c+' '+m).length>n){l.push(c);c=m}else c=c?c+' '+m:m}if(c)l.push(c);return l}
function orga(R,id){
 const{T,boucle}=rangs(R);if(!T.length||boucle)return '';
 const N=Math.max(...T.map(x=>x.r)),par=new Map(T.map(x=>[x.no,x])),suit=new Set(T.flatMap(x=>x.d));
 const fins=T.filter(x=>!suit.has(x.no));
 T.forEach(x=>x.z=suit.has(x.no)?Math.max(...T.filter(y=>y.d.includes(x.no)).map(y=>y.r)):N+1);
 /* la colonne d'un service reste libre jusqu'à son dernier successeur : aucun lien ne traverse une case */
 const place=C=>{for(let r=1;r<=N;r++){const pris=new Set(T.filter(x=>x.r<r&&x.z>r).map(x=>x.c)),L=T.filter(x=>x.r===r),lib=[...Array(C).keys()].filter(c=>!pris.has(c));if(lib.length<L.length)return false;
  L.forEach(x=>x.v=x.d.length?x.d.reduce((s,n)=>s+par.get(n).c,0)/x.d.length:(C-1)/2);const m=L.reduce((s,x)=>s+x.v,0)/L.length;
  const ch=lib.sort((a,b)=>Math.abs(a-m)-Math.abs(b-m)||a-b).slice(0,L.length).sort((a,b)=>a-b);L.sort((a,b)=>a.v-b.v||a.no-b.no).forEach((x,i)=>x.c=ch[i])}return true};
 let C=Math.max(...Array.from({length:N},(_,i)=>T.filter(x=>x.r===i+1).length));while(!place(C))C++;
 const W=196,E=34,M=6,LH=17,cx=c=>M+c*(W+E)+W/2,larg=2*M+C*W+(C-1)*E,mid=larg/2;
 T.forEach(x=>{x.tt=coupe(x.no+'. '+x.s,19);x.b=x.l.map(t=>coupe(t,25));x.dn=x.g?coupe(TX.donne+x.g,26):[];x.pd=x.dn.length?x.dn.length*17+12:0;x.ht=12+x.tt.length*18;x.h=x.pd+x.ht+(x.b.length?x.b.reduce((s,l)=>s+l.length*LH+14,0)+(x.b.length-1)*16+20:0)});
 const cleD=x=>x.d.slice().sort((a,b)=>a-b).join(),J={};for(let r=1;r<=N;r++)J[r]=[...new Set(T.filter(x=>x.r===r).map(cleD))];J[N+1]=['fin'];
 let y=36;const Y={},Z={};for(let r=1;r<=N+1;r++){Z[r]=y;y+=46+(J[r].length-1)*14+(r<=N&&T.filter(x=>x.r===r).length>1?24:0);Y[r]=y;if(r<=N)y+=Math.max(...T.filter(x=>x.r===r).map(x=>x.h))}
 const tot=y+38,tr='fill="none" stroke="#0E1A33" stroke-width="2"',fl=`marker-end="url(#${id})"`;
 const txt=(ls,x,y,h,a)=>ls.map((s,i)=>`<text x="${x}" y="${y+i*h}" text-anchor="middle" ${a}>${esc(s)}</text>`).join('');
 const borne=(t,y)=>`<rect x="${mid-58}" y="${y}" width="116" height="34" rx="17" fill="#0E1A33"/>`+txt([t],mid,y+23,0,'font-size="16" font-weight="700" fill="#fff"');
 let s=`<svg class="orga" viewBox="0 0 ${larg} ${tot+2}" style="min-width:${Math.round(larg*.8)}px;max-width:${larg}px" role="img" aria-label="${TX.titre} : ${esc(T.map(x=>`${x.no}, ${x.s}${x.d.length?TX.apres+x.d.join(TX.et):TX.audebut}`).join(' ; '))}"><defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#0E1A33"/></marker></defs>`;
 const lien=(x1,y1,r,k,x2)=>{const v=Z[r]+16+J[r].indexOf(k)*14;s+=`<path d="M${x1} ${y1}V${v}H${x2}V${Y[r]}" ${tr} ${fl}/>`};
 T.forEach(x=>{if(!x.d.length)lien(mid,34,x.r,cleD(x),cx(x.c));x.d.forEach(n=>{const a=par.get(n);lien(cx(a.c),Y[a.r]+a.h,x.r,cleD(x),cx(x.c))})});
 fins.forEach(a=>lien(cx(a.c),Y[a.r]+a.h,N+1,'fin',mid));
 for(let r=1;r<=N;r++){const L=T.filter(x=>x.r===r);if(L.length<2)continue;const g=Math.min(...L.map(x=>x.c)),X=(cx(g)+cx(g+1))/2;s+=`<rect x="${X-52}" y="${Y[r]-29}" width="104" height="22" fill="#fff"/>`+txt([TX.par],X,Y[r]-13,0,'font-size="15" font-weight="700" fill="#0F6C9C"')}
 T.forEach(x=>{const m=cx(x.c),X=m-W/2,y0=Y[x.r],p=T.some(z=>z!==x&&z.r===x.r);
  s+=`<rect x="${X}" y="${y0}" width="${W}" height="${x.h}" fill="#E9F5FB" stroke="#0E1A33" stroke-width="2"/><rect x="${X}" y="${y0}" width="${W}" height="${x.ht}" fill="${p?'#25AAE2':'#0E1A33'}" stroke="#0E1A33" stroke-width="2"/>`+txt(x.tt,m,y0+21,18,`font-family="Archivo,sans-serif" font-size="16" font-weight="700" fill="${p?'#0E1A33':'#fff'}"`);
  let q=y0+x.ht+10;x.b.forEach((l,i)=>{const h=l.length*LH+14;if(i)s+=`<path d="M${m} ${q-16}V${q}" ${tr} ${fl}/>`;s+=`<rect x="${X+8}" y="${q}" width="${W-16}" height="${h}" fill="#fff" stroke="#6E8CA3"/>`+txt(l,m,q+LH+3,LH,'font-size="14" fill="#0E1A33"');q+=h+16});if(x.pd)s+=`<rect x="${X}" y="${y0+x.h-x.pd}" width="${W}" height="${x.pd}" fill="#fff" stroke="#0E1A33" stroke-width="2"/>`+txt(x.dn,m,y0+x.h-x.pd+20,17,'font-size="14" font-weight="700" fill="#0F6C9C"')});
 s+=borne(TX.debut,1)+borne(TX.fin,Y[N+1]);
 return `<div class="orga-cadre">${s}</svg></div>`}
/* mémoire de l'ordinateur : peut être refusée (navigation privée, page intégrée) */
const lire=k=>{try{return JSON.parse(localStorage.getItem(k))||null}catch(e){return null}};
const garder=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
const LO=[7,19,33,15,26],LP=[8,15,22,9,11,17,18];
function grille(R,cols,larg,aide,auto){
 return `<div class="orga-cadre"><table class="orga-tab"><colgroup>${larg.map(l=>`<col style="width:${l}%">`).join('')}</colgroup><thead><tr>${cols.map(c=>`<th scope="col">${c}</th>`).join('')}</tr></thead><tbody>${R.map((r,i)=>`<tr>${cols.map((c,j)=>j===0&&auto?`<td class="no">${i+1}</td>`:`<td><textarea rows="2" data-l="${i}" data-c="${j}" aria-label="${esc(c)}, ${i+1}" placeholder="${esc(aide&&i===0?aide[j]:'')}">${esc(r[j]||'')}</textarea></td>`).join('')}</tr>`).join('')}</tbody></table></div>`}
const vides=(n,c)=>Array.from({length:n},()=>Array(c).fill(''));
const ajuste=t=>{t.style.height='auto';t.style.height=t.scrollHeight+2+'px'};
/* tableau à remplir commun aux deux outils : change() est appelé après chaque saisie */
function outil(el,o){
 let R=(o.cle&&lire(o.cle))||vides(o.n,o.cols.length),sur=false;
 el.innerHTML=`<div class="orga-g"></div><p class="orga-b"><button type="button" data-a="plus">${o.plus}</button>${o.extra?`<button type="button" data-a="extra">${o.extra}</button>`:''}<button type="button" class="doux" data-a="vider">${TX.effacer}</button></p><p class="orga-dit" role="status"></p><div class="orga-vue"></div><p class="orga-note">${o.cle?TX.garde:TX.perdu}</p>`;
 const q=c=>el.querySelector(c),dire=t=>{q('.orga-dit').textContent=t};
 const change=()=>{if(o.cle)garder(o.cle,R);if(o.vue)q('.orga-vue').innerHTML=o.vue(R)};
 const dessine=()=>{q('.orga-g').innerHTML=grille(R,o.cols,o.larg,o.aide,o.auto);el.querySelectorAll('textarea').forEach(ajuste);change()};
 el.addEventListener('input',e=>{const t=e.target;if(!t.dataset.l)return;R[t.dataset.l][t.dataset.c]=t.value;ajuste(t);change()});
 el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const a=b.dataset.a,v=q('[data-a=vider]');
  if(a==='vider'){if(!sur){sur=true;v.textContent=TX.sur;return}R=vides(o.n,o.cols.length);dire('')}
  sur=false;v.textContent=TX.effacer;
  if(a==='plus')R.push(Array(o.cols.length).fill(''));
  if(a==='extra')R=o.action(R,dire);
  dessine()});
 dessine()}
function planDepuis(cle,R,dire){
 const{T,boucle}=rangs(lire('organigramme:'+cle)||[]);
 if(!T.some(x=>x.l.length)){dire(TX.rienO);return R}
 if(boucle){dire(TX.corrige);return R}
 const id=(a,b)=>(a+'|'+b).trim().toLowerCase(),P=R.filter(r=>r.some(x=>x)),vu=new Map(P.map(r=>[id(r[1],r[2]),r]));let n=0;
 T.slice().sort((a,b)=>a.r-b.r||a.no-b.no).forEach(x=>x.l.forEach(t=>{const d=vu.get(id(x.s,t));if(d){d[0]=String(x.r);return}P.push([String(x.r),x.s,t,'','','','']);n++}));
 P.sort((a,b)=>(+a[0]||99)-(+b[0]||99));dire(TX.repris(n));return P}
let num=0;
document.querySelectorAll('.orga-ex').forEach(el=>{const d=el.querySelector('script');if(!d)return;const R=JSON.parse(d.textContent).map((r,i)=>[i+1,...r]);el.insertAdjacentHTML('beforeend',orga(R,'orga-f'+(++num)))});
document.querySelectorAll('.orga-moi').forEach(el=>{const cle=el.dataset.cle,id='orga-f'+(++num);
 outil(el,{cle:cle&&'organigramme:'+cle,n:4,cols:TX.colO,larg:LO,aide:TX.aideO,auto:true,plus:TX.plusS,
  vue:R=>{const{T,pb}=rangs(R);return(pb.length?`<ul class="orga-pb">${[...new Set(pb)].map(x=>`<li>${x}</li>`).join('')}</ul>`:'')+(T.length?orga(R,id):`<p class="orga-attente">${TX.vide}</p>`)}})});
document.querySelectorAll('.plan-moi').forEach(el=>{const cle=el.dataset.cle;
 outil(el,{cle:'plan:'+cle,n:4,cols:TX.colP,larg:LP,plus:TX.plusT,extra:TX.reprendre,action:(R,dire)=>planDepuis(cle,R,dire)})});
})();
