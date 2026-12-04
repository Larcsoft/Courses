"""Traduction segment par segment d'une page HTML (texte entre balises de bloc + attributs textuels)."""
import re, sys, json, html
BLOC = r"p|li|td|th|h[1-6]|div|section|figcaption|figure|summary|details|label|button|option|select|dt|dd|dl|title|ul|ol|table|thead|tbody|tr|header|nav|main|aside|article|footer|blockquote|text|tspan|svg|g|br|hr|img|input|textarea|pre|caption|meta|link|head|body|html|style|script|iframe|form|rect|circle|path|line|ellipse|polyline|polygon|defs|marker|use|title|desc|foreignObject|span|a|strong|em|b|i|code|sup|sub|mark|u|small|kbd|abbr|s|q"
INLINE = {"span","a","strong","em","b","i","code","sup","sub","mark","u","small","kbd","abbr","s","q","br"}
TAG = re.compile(r"(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|</?([a-zA-Z][a-zA-Z0-9]*)\b[^>]*>)", re.S)
ATTR = re.compile(r'\b(alt|title|aria-label|data-menu|data-explication|data-options|data-titre|placeholder|data-indice|data-reponse|content)="([^"]*)"')
def tokens(s):
    out=[]; pos=0
    for m in TAG.finditer(s):
        out.append(("txt", s[pos:m.start()])); out.append(("tag", m.group(0), (m.group(2) or "").lower())); pos=m.end()
    out.append(("txt", s[pos:])); return out
def runs(s):
    """Fusionne texte + balises inline en segments ; renvoie liste (kind, raw)."""
    res=[]; cur=""
    for t in tokens(s):
        if t[0]=="txt" or (t[2] in INLINE and not t[1].startswith("<!--")):
            cur+=t[1]
        else:
            if cur: res.append(("seg",cur)); cur=""
            res.append(("tag",t[1]))
    if cur: res.append(("seg",cur))
    return res
def lettres(x): return re.search(r"[A-Za-zÀ-ÿ]{2,}", re.sub(r"<[^>]+>","",x))
def extraire(s):
    segs=[]
    for k,r in runs(s):
        if k=="seg" and lettres(r):
            st=r.strip()
            if st not in segs: segs.append(st)
        if k=="tag":
            for m in ATTR.finditer(r):
                if m.group(1) in ("content",) : continue
                if lettres(m.group(2)) and m.group(2) not in segs: segs.append(m.group(2))
    return segs
def appliquer(s, d):
    manque=[]
    out=[]
    for k,r in runs(s):
        if k=="seg" and lettres(r):
            st=r.strip()
            if st in d: r=r.replace(st, d[st],1)
            else: manque.append(st)
        elif k=="tag" and not r.startswith(("<script","<style","<!--")):
            def f(m):
                v=m.group(2)
                if m.group(1)!="content" and lettres(v):
                    if v in d: return f'{m.group(1)}="{d[v]}"'
                    manque.append(v)
                return m.group(0)
            r=ATTR.sub(f,r)
        out.append(r)
    return "".join(out), manque
if __name__=="__main__":
    if sys.argv[1]=="x":
        for x in extraire(open(sys.argv[2],encoding="utf-8").read()): print(repr(x))

RENOMME = {"01-elements.html":"01-elements.html","02-typographie.html":"02-typography.html","03-couleur.html":"03-colour.html",
 "04-composition.html":"04-composition.html","05-images.html":"05-images.html","06-paint-net.html":"06-paint-net.html",
 "07-mise-en-page.html":"07-layout.html","08-infographie.html":"08-infographic.html","09-recherche.html":"09-research.html",
 "10-cahier-des-charges.html":"10-design-specification.html","activite-conceptuelle.html":"conceptual-activity.html",
 "cours.html":"course.html","projet.html":"project.html","index.html":"index.html"}
def traduire(src, listefile, dest, extra=()):
    s=open(src,encoding="utf-8").read()
    segs=extraire(s)
    ns={}; exec(open(listefile,encoding="utf-8").read(), ns); EN=ns["EN"]
    if len(EN)!=len(segs):
        for i,(a,b) in enumerate(zip(segs,EN)): print(i, a[:50], "=>", b[:50])
        raise SystemExit(f"{len(segs)} segments, {len(EN)} traductions")
    d=dict(zip(segs,EN)); d.update({"vrai":"vrai","faux":"faux"})
    out,manque=appliquer(s,d)
    assert not manque, manque[:5]
    out=out.replace('<html lang="fr">','<html lang="en">')
    for a,b in ns.get("RENOMME", RENOMME).items(): out=out.replace(f'"{a}"',f'"{b}"').replace(f'"{a}#',f'"{b}#')
    for a,b in list(ns.get("EXTRA",[]))+list(extra):
        assert a in out, ("EXTRA absent", a[:60]); out=out.replace(a,b)
    if "POST" in ns: out=ns["POST"](out)
    open(dest,"w",encoding="utf-8").write(out); print("écrit", dest)
if __name__=="__main__" and sys.argv[1]=="a":
    traduire(sys.argv[2], sys.argv[3], sys.argv[4])
