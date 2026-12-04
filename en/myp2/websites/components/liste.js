/* La boîte à composants (version anglaise, MYP 2).
   - composants : tous les composants, dans l'ordre d'affichage (un fichier par composant dans ce dossier) ;
   - pages : les 4 pages du site de l'élève, et les composants de chacune (pour « Build your page »). */
window.COMPOSANTS = {
  dossier: "components/",
  composants: ["header", "menu", "footer", "text-image", "card", "video", "rule", "messages"],
  pages: [
    { titre:"🏠 Home",               composants:["header", "menu", "text-image", "footer"] },
    { titre:"🎨 My passion",         composants:["header", "menu", "card", "footer"] },
    { titre:"🤝 Our rules",          composants:["header", "menu", "rule", "footer"] },
    { titre:"💛 Messages",           composants:["header", "menu", "messages", "footer"] }
  ]
};
