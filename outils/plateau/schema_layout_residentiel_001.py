"""Schéma de diagnostic, non rendu du jeu; aucun asset réutilisable en production."""
from pathlib import Path
import argparse, html, json

COLORS={"couple":"#cfbca3","artisan":"#c9936a","guilde":"#9ea9b7","aventuriers":"#8ca49b","famille":"#c6b3cf"}
def svg(d):
    W,H=1140,10*190+35; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<rect width="100%" height="100%" fill="#f3f0e9"/>',
        '<text x="15" y="23" font-size="16" font-family="sans-serif" fill="#222">Aincrad 001 · propositions 2D / échelle adaptée à chaque coque · NON VALIDÉES EN JEU</text>']
    def text(x,y,s,size=10):out.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" font-family="sans-serif" fill="#262b2c">{html.escape(str(s))}</text>')
    def rect(x,y,w,h,fill,stroke="#6c6259",sw=.7):out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    for row,h in enumerate(d["houses"]):
        c=h["coque"];w,depth=c["w"],c["d"];base_y=35+row*190
        text(12,base_y+17,f'{c["id"]} · {c["model"]} · {h["category"]}',12)
        text(12,base_y+32,f'{w:.2f} × {depth:.2f} m · {len(h["levels"])} niv.')
        scale=min(300/w,143/depth)
        for i,l in enumerate(h["levels"]):
            X=175+i*320;Y=base_y+28
            def rr(r,fill,stroke="#6c6259",sw=.7):
                a,b,e,f=r;rect(X+(a+w/2)*scale,Y+(b+depth)*scale,(e-a)*scale,(f-b)*scale,fill,stroke,sw)
            def xy(x,z):return X+(x+w/2)*scale,Y+(z+depth)*scale
            text(X,Y-7,f'Niveau {i} · +{l["y"]:.2f} m')
            rr((-w/2,-depth,w/2,0),"#fffdfa","#574a3a",1.3)
            for p in l["rooms"]:
                rr(p["bounds"],COLORS[h["category"]])
                a,b,e,f=p["bounds"]; x,z=xy(a+.1,b+.6);text(x,z,p["role"],8)
                for m in p["placements"]:rr(m["bounds"],"#76624d","#3d362e")
                dx,dz=p["porte"];x,y=xy(dx,dz);out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.8" fill="#28835e"/>')
            rr(h["stairs"]["bounds"],"#c4d2da","#607680",1)
            for m in l["hall_mobilier"]:rr(m["bounds"],"#76624d","#3d362e")
            for b in c["bays"]:
                if b["level"]!=i:continue
                u,half,s=b["u"],b["width"]/2,b["side"]
                if s==0:x1,y1=xy(u-half,0);x2,y2=xy(u+half,0)
                elif s==2:x1,y1=xy(u-half,-depth);x2,y2=xy(u+half,-depth)
                elif s==1:x1,y1=xy(w/2,u-half);x2,y2=xy(w/2,u+half)
                else:x1,y1=xy(-w/2,u-half);x2,y2=xy(-w/2,u+half)
                out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#3280ab" stroke-width="2.5"/>')
            if i==0:
                x,y=xy(0,0);out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="#28835e"/>')
    out.append('</svg>');return '\n'.join(out)+'\n'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("entree",type=Path);p.add_argument("sortie",type=Path);a=p.parse_args()
    with a.sortie.open("x",encoding="utf-8",newline="\n") as f:f.write(svg(json.loads(a.entree.read_text("utf-8"))))
if __name__=="__main__":main()
