"""Optional second wall detail: original woven textile panels with local physical
support and shape variation. No collider, no layout mutation, no new address.
Only wall segments not used by V4 plaques and away from furniture/door apertures.
"""
from hashlib import sha256
from math import sin,cos,pi,tau
import interieurs_001_batch_tronc as T
from foyers_roles import box
from maillage import BOIS,ÉTOFFE,LAITON

from foyers_walltextiles_v14 import textile as textile_v14

def textile(m,w,h,mode,pal,accent,seed):
    textile_v14(m,w,h,mode,pal,accent,seed)
    # Hidden backing, 59mm depth; -55mm..+4mm, overlapping V14 bracket by 6mm.
    # 200mm wall nominal thickness; no Appuis/collider/route mutation.
    for side in (-1,1):m.bloc((side*(w*.5-.045),h*.5,-.0255),(.063,.100,.059),pal.ossature,BOIS)

def decorate_textiles(d,r,seed):
    walls=d.plan['murs'];out=[];plaq=d._production_meta.get('wall_plaques',[])
    for lev,y in enumerate(T.LEVELS):
        opts=[];used={p['wall_index']for p in plaq if p['level']==lev}
        for i,(cx,cz,w,dep,lo,h)in enumerate(walls):
            if i in used or lo>y+.05 or lo+h<y+2.35:continue
            if abs(cz-T.FRONT)<.001 and abs(dep-.20)<.001:a=pi;span=w
            elif abs(cz-T.BACK)<.001 and abs(dep-.20)<.001:a=0;span=w
            elif abs(cx-(T.CX-T.X))<.001 and abs(w-.20)<.001:a=-pi/2;span=dep
            elif abs(cx-(T.CX+T.X))<.001 and abs(w-.20)<.001:a=pi/2;span=dep
            else:continue
            if span<1.10:continue
            normal=(-sin(a),cos(a));x=cx+normal[0]*.099;z=cz+normal[1]*.099;yy=y+1.79;ww=min(span-.22,.68+.13*((seed+i+lev)%3));hh=.63+.12*((seed+lev+i)%3)
            # Furniture collision check uses entire cloth span, not just center.
            lx,lz=cos(a),sin(a);blocked=False
            for j,(xx,zz,bw,bd,bot,height)in enumerate(walls):
                if j==i or bot+height<=yy-hh*.5-.02 or bot>=yy+hh*.5+.08:continue
                if min(bw,bd)<=.22:continue
                for off in (-.43,-.21,0,.21,.43):
                    px=x+lx*ww*off+normal[0]*.07;pz=z+lz*ww*off+normal[1]*.07
                    if max(abs(px-xx)-bw/2,0)**2+max(abs(pz-zz)-bd/2,0)**2<.15**2:blocked=True;break
                if blocked:break
            if blocked:continue
            if any((p['pose'][0]-x)**2+(p['pose'][2]-z)**2<1.20**2 for p in plaq if p['level']==lev):continue
            score=int.from_bytes(sha256(f'{seed}:{lev}:{i}:textile'.encode()).digest()[:2],'big')
            opts.append((score,x,z,yy,a,ww,hh,i))
        if not opts:continue
        _,x,z,yy,a,w,h,i=min(opts);mode=(seed+i+lev)%3;lot=d.lot('TapisseriesFoyerV14','Textiles')
        with lot.repere(x,yy,z,a):textile(lot,w,h,mode,r.palette,r.accent,seed+lev)
        out.append(dict(level=lev,wall_index=i,shape=mode,width=w,height=h,pose=[x,yy,z,a],support_brackets=[[-w*.5+.045,h*.5],[w*.5-.045,h*.5]],expected_embed_m=.055,backing_depth_m=.059,backing_overlap_m=.006))
    return out
