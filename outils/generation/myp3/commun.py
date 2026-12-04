"""Styles and small shared pieces for the MYP 3 lessons (mBot2 robots). Same as outils/generation/pei3/commun.py."""

STYLE = """
.fil-rouge{background:#204394;color:#fff;border-radius:var(--r);padding:14px 18px;font-weight:700;font-size:1.1rem;line-height:1.45;margin:0}
.outil{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;margin:8px 0}
.outil a,.outil div{display:block;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:14px 16px;text-decoration:none;color:inherit;border-left:5px solid #25AAE2}
.outil b{display:block;color:#204394;font-size:1.05rem;margin-bottom:4px}
.familles{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}
.familles div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px 12px;border-top:6px solid var(--c)}
.familles b{display:block;color:var(--c)}
.trois{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}
.trois>div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px;min-width:0}
.trois>div>b{display:block;color:#204394;font-size:1.05rem;margin-bottom:4px}
.prog{margin:10px 0 0;padding:8px 10px;background:#F4F6FA;border-radius:8px;font-family:var(--f-mono,Consolas,monospace);font-size:.84rem;line-height:1.5;list-style:none;overflow-x:auto}
.prog li{white-space:pre}
.prog li:first-child{color:#9A6B00;font-weight:700}
.piege{background:#FFF4E5;border-left:5px solid #25AAE2;border-radius:0 var(--r) var(--r) 0;padding:12px 16px}
.algo{margin:8px 0;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:10px}
.algo svg{width:100%;max-width:560px;height:auto;display:block;margin:auto;font-family:inherit}
.etapes-test{display:grid;gap:6px;padding-left:1.3rem}
.questions3{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}
.questions3 div{background:#fff;box-shadow:var(--ombre);border-radius:var(--r);padding:12px 14px}
.questions3 b{display:block;color:#1479AD;font-size:1.05rem}
.tableau-wrap{overflow-x:auto}
table.t{width:100%;border-collapse:collapse;background:#fff;box-shadow:var(--ombre);border-radius:var(--r);overflow:hidden}
table.t th,table.t td{padding:9px 12px;text-align:left;border-bottom:1px solid #E6E9F0;vertical-align:top}
table.t thead th{background:#204394;color:#fff;font-weight:600}
table.t td:first-child{font-weight:700}
"""

def prog(lignes):
    """Petit programme par blocs, une ligne par bloc (4 espaces = un niveau)."""
    return '<ol class="prog">' + "".join(f"<li>{l}</li>" for l in lignes) + "</ol>"
