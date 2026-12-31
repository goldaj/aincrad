"""Corrective extension of pinned batch tronc v1. V1 remains unchanged.
Only explicit adaptive stair run, centering and narrow Rue interior aperture jambs.
Native QA remains mandatory. Runtime engine's floor_max_angle=48° is not a QA verdict.
"""
import math
from dataclasses import replace
import interieurs_001_batch_tronc as T
from interieurs_001_batch_tronc import MaisonSpec,Interieur,libre_station,emprise_libre,station_proche,poser_auto,chemin
BASE_SHA='f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'


def __getattr__(name):return getattr(T,name)


def configurer_coque(s,seed,colors,bois,layout='axes'):
    # Same shell parameters as V1; explicit initialization allows recovery after a refused V1 run.
    import re
    state=dict(MODEL=s.model,CLE=s.origin.lower(),SCENE=s.origin.upper(),ID=s.id,VARIANTE=int(re.search(r'\d+$',s.model).group()),SEUIL=s.seuil,DEHORS=s.dehors,W=s.w,D=s.d,H=s.ground,U=s.upper,SX=s.sx,SY=s.sy,SZ=s.sz,DW=s.dw,DH=s.dh,CX=-s.door_x,LAYOUT=layout,BOIS_FENETRE=bois)
    X=s.w/2-.16; front=-.10;back=-s.d+.16;cx=state['CX'];xl=cx-X+.091;xr=cx+X-.091;zl=back+.091;zr=front-.091;levels=tuple([0.,s.ground]+([s.ground+s.upper]if s.count==3 else []));vols=[]
    for i,y in enumerate(levels[:-1]):
        rise=levels[i+1]-y;target=max(5.5,rise*1.78);maxrun=xr-xl-2.60;run=min(target,maxrun)
        # If needed, allow only a conservative 32° physical stair slope, not the native maximum 48°.
        if run<rise/math.tan(math.radians(32.0)) or run<5.0:raise ValueError('Insufficient horizontal run within 32 degree bound')
        z=zl+1.55 if i==0 else zr-min(3.25,max(2.0,(zr-zl)*.32))
        if i and z-vols[0][2]<2.65:z=vols[0][2]+2.65
        if z>zr-1.10:raise ValueError('Not enough width for separated stair flights')
        # Protect native landing .72 + route AABB capsule .395 + .1m wall allowance.
        lo,hi=xl+1.25+run/2,xr-1.25-run/2
        if lo>hi:raise ValueError('No valid landing centre')
        mid=max(lo,min(hi,cx+(-.3 if seed%2 else .3)));p,q=mid-run/2,mid+run/2
        if (seed+i)%2:p,q=q,p
        vols.append((p,q,z,1.48 if s.w<14 else 1.56))
    state.update(X=X,FRONT=front,BACK=back,XL=xl,XR=xr,ZL=zl,ZR=zr,LEVELS=levels,VOLS=tuple(vols))
    for k,v in state.items():setattr(T,k,v)
    return {'level_y':levels,'vols':tuple(vols),'interior':(xl,xr,zl,zr),'layout':layout}


def coque_batch(d,*args,**kwargs):
    # V1 coque uses its own module globals. Only the facade adapter is overridden
    # for the construction call, then restored; no persistent engine state.
    orig=T.fenetres_batch;orig_vol=T.vol_et_garde
    def adapt_steps(d,vol,bas,haut,bois,n):
        run=abs(vol[1]-vol[0]);maxn=math.floor(run/.258+1e-10);minn=math.ceil((haut-bas)/.202-1e-10)
        if maxn<minn:raise ValueError('Native stair treads cannot fit')
        return orig_vol(d,vol,bas,haut,bois,max(minn,min(n,maxn)))
    def clipped(level,side):
        # Avoid recursion inside fenetres_v2 by computing V1 list, then explicitly clip.
        bays=orig(level,side);result=[]
        for f in bays:
            if T.MODEL.startswith('Rue') and side==0 and level==0 and f.modele.startswith('Vitrine'):
                lo,hi=f.u-f.w/2,f.u+f.w/2;bound=T.X-.007;nlo=max(lo,-bound);nhi=min(hi,bound)
                if lo<nlo-.12 or hi>nhi+.12 or nhi-nlo<.70:raise ValueError('Storefront interior aperture needs manual validation')
                f=replace(f,u=(nlo+nhi)/2,w=nhi-nlo)
            result.append(f)
        return result
    T.fenetres_batch=clipped;T.vol_et_garde=adapt_steps
    try:return T.coque_batch(d,*args,**kwargs)
    finally:T.fenetres_batch=orig;T.vol_et_garde=orig_vol
