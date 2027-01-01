"""Optional physically supported upholstered/linen accessory for bare benches.
Only trestle bench top, exact dimensions and direct local support witness in
existing occupancy_details metadata. No additional Appuis or addresses.
"""
from hashlib import sha256
from math import sin,cos,tau,pi
from maillage import ÉTOFFE
from foyers_details_v8 import folded_cloth

def seat_accessory(m,w,d,mode,pal,seed):
    if mode==0:
        folded_cloth(m,0.,0.,w,d,pal.tissu,pal.panneau,seed)
        return
    h=.036+.004*(seed%3)
    rx=w*.46;rz=d*.46
    # Soft dome rests at top with <2mm intended insertion; perimeter piping.
    m.boule((0,h*.53,0),(rx,h*.56,rz),pal.tissu,ÉTOFFE,28,12)
    pts=[]
    for i in range(41):
        a=i*tau/40;pts.append((rx*.985*cos(a),h*.53,rz*.985*sin(a)))
    m.courbe(pts,.0035,pal.panneau if mode==1 else pal.contraste,ÉTOFFE,6)
    # Subtle button depression impression with a tiny textile tuft, not separate floating disc.
    if mode==2:m.boule((0,h*1.065,0),(.012,.006,.012),pal.panneau,ÉTOFFE,12,6)

def decorate_seats(d,r,seed):
    out=[]
    for q in d._production_meta.get('placements',[]):
        if q.get('kind')!='bench' or q.get('variante')!='treteaux_banc':continue
        x,z,y,a=q['position'];w,dep,h=q['dimensions'];lev=q['level'];s=q['seed'];locx=(.18 if s%2 else -.18)*w;locz=.025;pw=min(.36,w*.36);pd=min(.26,dep*.62);mode=(s+seed)%3
        px=x+locx*cos(a)-locz*sin(a);pz=z+locx*sin(a)+locz*cos(a);name='AssiseV17'+sha256(f'{s}:{seed}:{mode}'.encode()).hexdigest()[:14]
        d.serie(name,(px,y+h-.0015,pz),a,seat_accessory,pw,pd,mode,r.palette,s)
        out.append(dict(host=q['variante'],host_seed=s,detail='coussin-doux' if mode else 'linge-de-banc',serie='Serie'+name+'_0',host_pose=[x,y,z,a],local=[locx,h,locz],world=[px,y+h-.0015,pz],support='bench-top',expected_embed_m=.0015))
    return out
