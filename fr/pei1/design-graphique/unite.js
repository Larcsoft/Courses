/* Les pages de l'unité, dans l'ordre : c'est le menu horizontal de toutes les pages.
   Passer « pret » à true quand une page est publiée. Nommer les pages Google Sites pareil. */
window.UNITE = {
  titre: "Expression des émotions",
  parties: [
    { id:"presentation", titre:"Présentation",          fichier:"index.html",                 pret:true  },
    { id:"activite",     titre:"Activité conceptuelle", fichier:"activite-conceptuelle.html", pret:false },
    { id:"cours",        titre:"Cours",                 fichier:"cours.html",                 pret:true  },
    { id:"projet",       titre:"Projet",                fichier:"projet.html",                pret:false }
  ]
};
/* Sommaire du cours (lien « Sommaire » du fil des chapitres) */
window.SOMMAIRE_COURS = "cours.html";
