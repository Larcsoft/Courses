/* Les pages du site Arduino & ESP32, dans l'ordre : c'est le menu horizontal de toutes les pages.
   Passer « pret » à true quand une page est publiée. Nommer les pages Google Sites pareil. */
window.UNITE = {
  titre: "Arduino & ESP32",
  parties: [
    { id:"sommaire",    titre:"Sommaire",                  fichier:"index.html",                    pret:true },
    { id:"atelier",     titre:"1 · Préparer", fichier:"Preparer-ton-atelier.html",     pret:true },
    { id:"decouverte",  titre:"2 · Découvrir", fichier:"Atelier-Arduino-ESP32.html",  pret:true },
    { id:"composant",   titre:"3 · Un composant", fichier:"Apprivoiser-un-composant.html", pret:true },
    { id:"plan",        titre:"4 · Plan de recherche", fichier:"Plan-de-recherche.html",        pret:true }
  ]
};
