"""Wave 4 parameterized residential build. Reuses V3 core and adds supported
domestic plaques on solid segments only. No walk collider/door/route changes.
"""
from foyers_batch_v3 import construire as build,export_one
from foyers_roles_v4 import role,add_hero,fingerprint,box
import interieurs_001_batch_tronc as T
from hashlib import sha256
from math import sin,cos,pi,tau
from maillage import BOIS,ÉTOFFE,LAITON,PLEIN
from interieurs_001_blender import losange

def panel(m,w,h,accent,pal,mode,seed):
    # local back z = -0.002, embedded in wall proper; front z ~.05.
    box(m,(0,0,.020),(w,h,.044),pal.sombre)
    box(m,(0,0,.044),(w-.052,h-.052,.009),pal.contraste,ÉTOFFE)
    for s in (-1,1):
        m.bloc((s*(w/2-.022),0,.053),(.044,h,.018),pal.ossature,BOIS)
        m.bloc((0,s*(h/2-.022),.053),(w-.088,.044,.018),pal.ossature,BOIS)
    if mode==0:
        for i in range(5):
            x=(i-2)*w*.148;y=h*.10*sin(i*.8+seed%5)
            losange(m,x,y,.048,w*.051,h*.13,accent,BOIS,.014)
    elif mode==1:
        for j in range(3):
            y=(j-1)*h*.19
            for i in range(3):
                x=(i-1)*w*.18
                m.boule((x,y,.054),(w*.043,h*.045,.012),accent if (i+j)%2 else pal.ossature,BOIS,10+(seed%3)*2,5)
    elif mode==2:
        for i in range(6):
            x=(i-2.5)*w*.13
            m.poutre((x,-h*.19,.053),(x+w*.05,h*.19,.053),.019,accent if i%2 else pal.tissu,ÉTOFFE)
    elif mode==3:
        for k in range(8):
            a=k*tau/8;x=w*.19*cos(a);y=h*.21*sin(a)
            m.boule((x,y,.057),(w*.052,h*.047,.016),accent if k%2 else pal.metal,BOIS,12,6)
            m.poutre((0,0,.052),(x,y,.052),.010,pal.ossature,BOIS)
    else:
        for i in range(4):
            x=(i-1.5)*w*.18
            for s in (-1,1):m.poutre((x,0,.054),(x+s*w*.045,s*h*.21,.054),.016,accent,BOIS)
        m.poutre((-w*.3,0,.054),(w*.3,0,.054),.017,pal.ossature,BOIS)

def decorate(d,r,seed):
    walls=d.plan['murs'];out=[]
    for lev,y in enumerate(T.LEVELS):
        opts=[]
        for i,(cx,cz,w,dep,lo,h)in enumerate(walls):
            if lo>y+.05 or lo+h<y+2.25:continue
            if abs(cz-T.FRONT)<.001 and abs(dep-.20)<.001:angle=pi;span=w
            elif abs(cz-T.BACK)<.001 and abs(dep-.20)<.001:angle=0;span=w
            elif abs(cx-(T.CX-T.X))<.001 and abs(w-.20)<.001:angle=-pi/2;span=dep
            elif abs(cx-(T.CX+T.X))<.001 and abs(w-.20)<.001:angle=pi/2;span=dep
            else:continue
            if span<.76:continue
            normal=(-sin(angle),cos(angle));x=cx+normal[0]*.099;z=cz+normal[1]*.099;yy=y+1.62
            ww=min(span-.16,.90+.18*((seed+i+lev)%3));hh=.56+.07*((seed+lev+i)%3)
            # Ignore architectural wall's own native slab, but refuse nearby furnishings.
            blocked=False
            for j,(xx,zz,bw,bd,bot,height)in enumerate(walls):
                if j==i or (bot+height<=yy-hh*.5) or bot>=yy+hh*.5:continue
                if max(abs(x-xx)-bw/2,0)**2+max(abs(z-zz)-bd/2,0)**2<.22**2 and min(bw,bd)>.22:blocked=True;break
            if blocked:continue
            # Choose alternating wall faces, prefer arrival-visible in lower room.
            score=(0 if angle==0 else .30 if abs(angle)==pi/2 else .65)+(int.from_bytes(sha256(f"{seed}:{i}:{lev}".encode()).digest()[:2],'big')/65535.)*.8
            opts.append((score,x,z,yy,angle,ww,hh,i))
        if not opts:continue
        sorted_opts=sorted(opts);q=sorted_opts[0];_,x,z,yy,a,w,h,i=q;mode=(seed+lev+i)%5
        lot=d.lot("PlaquesFoyerV4","Ornements")
        with lot.repere(x,yy,z,a):panel(lot,w,h,r.accent,r.palette,mode,seed+lev)
        out.append(dict(level=lev,wall_index=i,shape=mode,width=w,height=h,pose=[x,yy,z,a],motif=r.motif))
    return out

def construire(profile,role_index,seed,max_attempts=5):
    d=build(profile,role_index,seed,max_attempts,role_resolver=role,hero_placer=add_hero,fingerprinter=fingerprint)
    d._production_meta['wall_plaques']=decorate(d,role(role_index),seed)
    d.verifier()
    return d
