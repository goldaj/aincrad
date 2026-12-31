"""Optional second wall detail: original woven textile panels with local physical
support and shape variation. No collider, no layout mutation, no new address.
Only wall segments not used by V4 plaques and away from furniture/door apertures.
"""
from hashlib import sha256
from math import sin,cos,pi,tau
import interieurs_001_batch_tronc as T
from foyers_roles import box
from maillage import BOIS,ÉTOFFE,LAITON

def textile(m,w,h,mode,pal,accent,seed):
    # actual solid brackets behind rail, back intersects wall plane by 3mm
    for s in (-1,1):
        box(m,(s*(w*.5-.045),h*.5,.030),(.063,.100,.064),pal.ossature,BOIS)
        box(m,(s*(w*.5-.045),h*.5,.061),(.07,.058,.027),pal.metal,LAITON)
    m.poutre((-w*.5-.04,h*.5,.073),(w*.5+.04,h*.5,.073),.022,pal.ossature,BOIS)
    # Shape variations: broad loom-striped textile, taper pennant, forked textile banner.
    NX,NY=16,18
    pts=[]
    for j in range(NY+1):
        v=j/NY;row=[]
        for i in range(NX+1):
            u=i/NX
            taper=(1-.40*v) if mode==1 else 1.
            x=(u-.5)*w*taper
            y=h*.5-v*h
            if mode==2:y+=.19*h*(1-abs(2*u-1))*v*v*v
            z=.072+(.009+.003*(mode%2))*sin((4+seed%3)*pi*u+v*.45)*sin(pi*v)+.002*cos(3*pi*v+u)
            row.append((x,y,z))
        pts.append(row)
    for j in range(NY):
        for i in range(NX):
            a,b,c,d=pts[j][i],pts[j+1][i],pts[j+1][i+1],pts[j][i+1]
            tone=pal.tissu
            if mode==0 and (i//2)%4==0:tone=accent
            elif mode==1 and (j//3)%3==1:tone=accent
            elif mode==2 and (abs(i-NX/2)+abs(j-NY/2))%6<1:tone=accent
            m.face([a,b,c,d],tone,ÉTOFFE);m.face([(d[0],d[1],d[2]-.004),(c[0],c[1],c[2]-.004),(b[0],b[1],b[2]-.004),(a[0],a[1],a[2]-.004)],tone,ÉTOFFE)
    for row in (pts[0],pts[-1]):
        for a,b in zip(row,row[1:]):m.face([a,b,(b[0],b[1],b[2]-.004),(a[0],a[1],a[2]-.004)],pal.contraste,ÉTOFFE)
    for i in (0,-1):
        for j in range(NY):
            a,b=pts[j][i],pts[j+1][i];m.face([a,b,(b[0],b[1],b[2]-.004),(a[0],a[1],a[2]-.004)],pal.contraste,ÉTOFFE)
    # folded edge/hem follows mesh, avoids rigid white strip.
    m.courbe(pts[-1],.005,pal.panneau,ÉTOFFE,6)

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
        out.append(dict(level=lev,wall_index=i,shape=mode,width=w,height=h,pose=[x,yy,z,a],support_brackets=[[-w*.5+.045,h*.5],[w*.5-.045,h*.5]],expected_embed_m=.003))
    return out
