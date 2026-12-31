"""Optional bedroom/reading rugs, thin physical woven geometry and original motifs.
Only existing supported floor pieces, feasible footprint, no additional collision.
No address selection. Materials and outline vary role/seed.
"""
from hashlib import sha256
from math import sin,cos,pi,tau
import interieurs_001_batch_tronc as T
from foyers_layout_v8 import inside,obstacles,vol_masks,overlap
from maillage import ÉTOFFE

def rug(m,w,d,mode,pal,accent,seed):
    n=48;pts=[]
    # outline modes actual rectangle-rounded, ellipse or scalloped oval
    for i in range(n):
        a=i*tau/n;s,c=sin(a),cos(a)
        if mode==0:
            x=(1 if c>=0 else -1)*abs(c)**.33*w/2;z=(1 if s>=0 else -1)*abs(s)**.33*d/2
        else:
            scale=1 if mode==1 else 1-.045*sin(8*a)**2;x=w*.5*c*scale;z=d*.5*s*scale
        pts.append((x,z))
    # wedges with real woven relief and geometric border, not a floating plane.
    radii=(.0,.22,.48,.73,.89,1.)
    for j in range(len(radii)-1):
        r0,r1=radii[j:j+2]
        for i in range(n):
            x,z=pts[i];xx,zz=pts[(i+1)%n]
            tone=pal.tissu
            if j==4:tone=pal.ossature
            elif j==3:tone=accent if (i//3+seed)%2 else pal.panneau
            elif j==2:tone=pal.sombre if (i//6)%2 else pal.tissu
            elif j==1:tone=accent if (i//4+seed)%3==0 else pal.tissu
            # Weld-equivalent coordinates shared by adjacent rings/sectors.
            yh=lambda r,k:.005+.0015*sin((k%n)*pi/4)*sin(pi*r)
            if r0==0:m.face([(0,.005,0),(xx*r1,yh(r1,i+1),zz*r1),(x*r1,yh(r1,i),z*r1)],tone,ÉTOFFE)
            else:m.face([(x*r0,yh(r0,i),z*r0),(xx*r0,yh(r0,i+1),zz*r0),(xx*r1,yh(r1,i+1),zz*r1),(x*r1,yh(r1,i),z*r1)],tone,ÉTOFFE)
    for i in range(n):
        x,z=pts[i];a,b=pts[(i+1)%n];m.face([(x,.005,z),(a,.005,b),(a,.001,b),(x,.001,z)],pal.ossature,ÉTOFFE);m.face([(0,.001,0),(x,.001,z),(a,.001,b)],pal.sombre,ÉTOFFE)

def decorate_rugs(d,r,seed):
    out=[];used=[];log=d._production_meta.get('placements',[])
    for lev,y in enumerate(T.LEVELS):
        if lev==0:continue
        candidates=[q for q in log if q.get('level')==lev and q.get('kind')in ('bed','bed-small','table','table-small') and 'view'in q]
        for q in candidates:
            vx,vz=q['view'];px,pz,_,ang=q['position'];nx,nz=-sin(ang),cos(ang);ux,uz=cos(ang),sin(ang)
            for k,(w,dep) in enumerate(((1.04,.68),(.84,.54),(.72,.46))):
                x,z=vx+nx*.06,vz+nz*.06
                bw=w if abs(cos(ang))>.7 else dep;bd=dep if abs(cos(ang))>.7 else w
                b=(x,z,bw,bd)
                if any(overlap(b,c,.04)for c in obstacles(d,y)+vol_masks(d,y)):continue
                if any(overlap(b,c,.04)for c in used):continue
                if not all(inside(d,x+u*bw*.5,z+v*bd*.5,y,.04)for u,v in ((0,0),(-1,-1),(-1,1),(1,-1),(1,1),(0,1),(1,0),(-1,0),(0,-1))):continue
                lot=d.lot('TapisPrivesV15','Textiles');mode=(seed+lev+k)%3
                with lot.repere(x,y,z,ang):rug(lot,w,dep,mode,r.palette,r.accent,seed+lev)
                out.append(dict(level=lev,pose=[x,y,z,ang],dimensions=[w,dep],mode=mode,footprint=b,max_visual_height=.0065));used.append(b);break
            else:continue
            break
    return out
