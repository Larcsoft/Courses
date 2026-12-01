/* La boîte à composants : les groupes et les composants, dans l'ordre d'affichage.
   Un composant = un fichier dans ce dossier (commentaire de présentation + <style> + HTML).
   Passer « pret » à true quand le fichier existe ; « nom » sert seulement pour ceux qui ne sont pas prêts. */
window.COMPOSANTS = {
  dossier: "composants/",
  groupes: [
    { id:"toutes", titre:"Pour toutes les pages", composants:[
      { id:"en-tete", pret:true }, { id:"menu", pret:true },
      { id:"pied", nom:"Pied de page", pret:false }, { id:"bouton", nom:"Bouton", pret:false } ]},
    { id:"passion", titre:"Pour la page de ta passion", composants:[
      { id:"carte", pret:true },
      { id:"galerie", nom:"Galerie d'images", pret:false }, { id:"citation", nom:"Citation ou témoignage", pret:false }, { id:"etapes", nom:"Étapes d'un tutoriel", pret:false } ]},
    { id:"anti-harcelement", titre:"Pour la page anti-harcèlement", composants:[
      { id:"regle", pret:true },
      { id:"que-faire", nom:"« Que faire si… » (sans JavaScript)", pret:false }, { id:"aide", nom:"Encadré « Besoin d'aide ? »", pret:false }, { id:"messages", nom:"Mur de messages bienveillants", pret:false } ]}
  ]
};
