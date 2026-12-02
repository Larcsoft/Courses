/* Les pages de l'unité, dans l'ordre : c'est le menu horizontal de toutes les pages.
   Passer « pret » à true quand une page est publiée. Nommer les pages Google Sites pareil. */
window.UNITE = {
  titre: "Communautés virtuelles",
  parties: [
    { id:"presentation", titre:"Présentation",          fichier:"index.html",                 pret:true  },
    { id:"activite",     titre:"Activité conceptuelle", fichier:"activite-conceptuelle.html", pret:true  },
    { id:"cours",        titre:"Cours",                 fichier:"cours.html",                 pret:true  },
    { id:"composants",   titre:"Boîte à composants",    fichier:"boite-a-composants.html",    pret:true  },
    { id:"editeur",      titre:"Éditeur",               fichier:"editeur.html",               pret:true  },
    { id:"projet",       titre:"Projet",                fichier:"projet.html",                pret:false }
  ]
};
/* Sommaire du cours (lien « Sommaire » du menu des chapitres) */
window.SOMMAIRE_COURS = "cours.html";
