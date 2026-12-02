/* La boîte à composants.
   - composants : tous les composants, dans l'ordre d'affichage (un fichier par composant dans ce dossier) ;
   - pages : les 4 pages du site de l'élève, et les composants de chacune (pour « Fabrique ta page »). */
window.COMPOSANTS = {
  dossier: "composants/",
  composants: ["en-tete", "menu", "pied", "texte-image", "carte", "video", "regle", "messages"],
  pages: [
    { titre:"🏠 Accueil",            composants:["en-tete", "menu", "texte-image", "pied"] },
    { titre:"🎨 Ma passion",         composants:["en-tete", "menu", "carte", "pied"] },
    { titre:"🤝 Nos règles",         composants:["en-tete", "menu", "regle", "pied"] },
    { titre:"💛 Messages",           composants:["en-tete", "menu", "messages", "pied"] }
  ]
};
