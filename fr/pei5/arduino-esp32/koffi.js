/* Le système de Koffi, dessiné boîtier ouvert. dessinKoffi(element, {pastilles: true}) ajoute les repères des contraintes. */
window.KOFFI = {
  ss: {1: ["Alimentation", "#6B4FA0"], 2: ["Détection et cerveau", "#2F6296"], 3: ["Action et affichage", "#A4551F"], 4: ["Boîtier", "#1E7F46"]},
  pieces: {
    chargeur: [1, "Le chargeur 5 V", "Il donne l'énergie à la carte, sans danger.", "1.1 tension et 1.2 durée"],
    sonde: [2, "La sonde de température", "Elle touche l'air qui sort du climatiseur. Si l'air est froid, le climatiseur marche.", "2.1 climatiseur"],
    contact: [2, "Le contact de la porte", "Il signale à la carte que la porte s'ouvre.", "2.2 porte"],
    carte: [2, "La carte et son programme", "Elle lit la sonde et le contact, puis décide s'il faut avertir Koffi. Elle calcule aussi le coût du jour.", "2.3 décision, 2.4 calcul et 2.5 remise à zéro"],
    buzzer: [3, "Le buzzer", "Il sonne si Koffi sort alors que le climatiseur marche.", "3.1 rapidité et 3.2 alerte"],
    ecran: [3, "L'écran", "Il montre l'état du climatiseur et le coût du jour.", "3.3 coût"],
    boite: [4, "Le boîtier", "Il protège les pièces et les tient en place. Son couvercle est retiré ici, pour voir l'intérieur.", "4.1 taille à 4.4 passage"]
  }
};
window.dessinKoffi = function(el, o){
  "use strict"; o = o || {};
  var S = KOFFI.ss, c = function(n){ return S[n][1]; };
  function piece(id, corps){
    var p = KOFFI.pieces[id];
    return '<g class="pc" data-p="' + id + '"' + (o.pastilles ? '' : ' tabindex="0" role="button" aria-label="' + p[1] + '"') + '>' + corps + '</g>';
  }
  function past(x, y, t, n){ return o.pastilles ? '<g><circle cx="' + x + '" cy="' + y + '" r="19" fill="' + c(n) + '" stroke="#fff" stroke-width="3"/><text x="' + x + '" y="' + (y + 6) + '" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">' + t + '</text></g>' : ''; }
  var broches = ""; for(var i = 0; i < 14; i++) broches += '<rect x="' + (490 + i * 10) + '" y="257" width="6" height="7" fill="#14211E"/>' + (i < 12 ? '<rect x="' + (505 + i * 10) + '" y="371" width="6" height="7" fill="#14211E"/>' : '');
  el.innerHTML = '<svg viewBox="0 0 900 500" role="' + (o.pastilles ? 'img' : 'group') + '" aria-label="Le système de Koffi, boîtier ouvert : une sonde sur le climatiseur et un contact sur la porte sont reliés à la carte. La carte commande un écran et un buzzer.">'
  + '<rect width="900" height="500" fill="#fff"/><path d="M0 478H900" stroke="#14211E" stroke-width="3"/>'
  /* porte */
  + '<g class="porte"><rect x="764" y="98" width="112" height="380" fill="#DDE6E1" stroke="#14211E" stroke-width="2"/><g class="ferme"><rect x="764" y="98" width="112" height="380" fill="#F7E9DB" stroke="#14211E" stroke-width="2"/><circle cx="782" cy="300" r="6" fill="#14211E"/></g>'
  + '<g class="ouvre"><path d="M876 98L826 116V496L876 478Z" fill="#F7E9DB" stroke="#14211E" stroke-width="2"/><circle cx="836" cy="306" r="5" fill="#14211E"/></g><text x="820" y="66" text-anchor="middle" font-size="17" font-weight="700">Porte</text></g>'
  /* climatiseur */
  + '<g class="clim"><rect x="24" y="62" width="200" height="66" rx="3" fill="#F3F6F2" stroke="#14211E" stroke-width="2"/><path d="M40 112H208" stroke="#14211E" stroke-width="4"/><text x="124" y="92" text-anchor="middle" font-size="17" font-weight="700">Climatiseur</text><circle class="led" cx="208" cy="78" r="5"/>'
  + '<g class="air" fill="none" stroke="#2F6296" stroke-width="3" stroke-linecap="round"><path d="M56 144q-8 14 0 28t0 28"/><path d="M96 144q-8 14 0 28t0 28"/><path d="M200 144q-8 14 0 28t0 28"/></g><text class="temp" x="126" y="232" text-anchor="middle" font-size="17">28 °C</text></g>'
  /* boîtier */
  + piece("boite", '<rect x="270" y="130" width="400" height="267" fill="#EDF5EF"/><path fill-rule="evenodd" d="M270 130H670V397H270ZM282 142V385H658V142Z" fill="' + c(4) + '"/><text x="470" y="424" text-anchor="middle" font-size="17">Boîtier ouvert : 15 × 10 cm</text>')
  /* capteurs */
  + piece("sonde", '<path class="fil f1" d="M150 140V152H244V30H296V258H455" fill="none" stroke="' + c(2) + '" stroke-width="5"/><rect x="143" y="118" width="14" height="34" fill="#B9C4BF" stroke="#14211E" stroke-width="2"/>')
  + piece("contact", '<path class="fil f2" d="M764 90H716V30H648V276H639" fill="none" stroke="' + c(2) + '" stroke-width="5"/><rect x="764" y="80" width="30" height="14" fill="' + c(2) + '" stroke="#14211E" stroke-width="1.5"/><rect class="aimant" x="800" y="80" width="26" height="14" fill="#B9C4BF" stroke="#14211E" stroke-width="1.5"/>')
  /* alimentation */
  + piece("chargeur", '<path d="M408 336H226V436" fill="none" stroke="' + c(1) + '" stroke-width="5"/><rect x="405" y="322" width="58" height="28" fill="' + c(1) + '"/><rect x="200" y="426" width="52" height="40" rx="4" fill="' + c(1) + '" stroke="#14211E" stroke-width="2"/><text x="190" y="452" text-anchor="end" font-size="17">Chargeur 5 V</text>')
  /* sorties */
  + piece("buzzer", '<path class="fil f3" d="M345 296H455" fill="none" stroke="' + c(3) + '" stroke-width="5"/><circle cx="345" cy="296" r="20" fill="#14211E"/><circle cx="345" cy="296" r="5" fill="#fff"/><g class="son" fill="none" stroke="' + c(3) + '" stroke-width="4" stroke-linecap="round"><path d="M320 276a32 32 0 0 0 0 40"/><path d="M308 268a46 46 0 0 0 0 56"/></g>')
  + piece("ecran", '<path class="fil f3" d="M590 240V252" stroke="' + c(3) + '" stroke-width="8"/><rect x="368" y="150" width="252" height="92" fill="' + c(3) + '" stroke="#14211E" stroke-width="2"/><rect x="380" y="162" width="228" height="68" fill="#CFE3C0" stroke="#14211E" stroke-width="2"/><text class="l1" x="390" y="190" font-size="21" font-family="JetBrains Mono,Consolas,monospace">Pas de clim</text><text class="l2" x="390" y="218" font-size="21" font-family="JetBrains Mono,Consolas,monospace">Jour : 0 FCFA</text>')
  + piece("carte", '<path d="M455 252H628L639 263V385H455Z" fill="' + c(2) + '" stroke="#14211E" stroke-width="2"/>' + broches + '<rect x="447" y="318" width="38" height="36" fill="#B9C4BF" stroke="#14211E" stroke-width="2"/><rect x="528" y="334" width="90" height="22" fill="#14211E"/><text x="556" y="304" text-anchor="middle" font-size="19" font-weight="700" fill="#fff">Carte Uno</text>')
  + past(150, 172, "2.1", 2) + past(742, 116, "2.2", 2) + past(640, 330, "2.3", 2) + past(338, 232, "3.1", 3) + past(612, 156, "3.3", 3) + past(300, 336, "1.1", 1) + past(270, 385, "4.1", 4)
  + '</svg>';
  return el.querySelector("svg");
};
