import re as _re
RENOMME = {"01-site-web.html":"01-website.html","02-html.html":"02-html.html","03-css.html":"03-css.html","04-boites.html":"04-boxes.html",
 "05-composants.html":"05-components.html","06-plusieurs-pages.html":"06-several-pages.html","07-vivre-ensemble.html":"07-living-together.html",
 "08-boitier.html":"08-enclosure.html","09-tinkercad.html":"09-tinkercad.html","10-recherche.html":"10-research.html",
 "11-cahier-des-charges.html":"11-design-specification.html","activite-conceptuelle.html":"conceptual-activity.html",
 "cours.html":"course.html","projet.html":"project.html","index.html":"index.html","boite-a-composants.html":"component-box.html",
 "editeur.html":"editor.html","composants/liste.js":"components/liste.js"}
IDS = {"en-tete":"header","pied":"footer","texte-image":"text-image","carte":"card","regle":"rule","menu":"menu","video":"video","messages":"messages","squelette":"squelette"}
def POST(out):
    out = _re.sub(r'(data-(?:composants|apercu)=")([^"]*)"', lambda m: m.group(1)+" ".join(IDS.get(x,x) for x in m.group(2).split())+'"', out)
    out = out.replace("fr/pei2/sites-web/composants/","en/myp2/websites/components/").replace('"composants/images/','"components/images/')
    out = out.replace("Design PEI 2","Design MYP 2")
    return out
