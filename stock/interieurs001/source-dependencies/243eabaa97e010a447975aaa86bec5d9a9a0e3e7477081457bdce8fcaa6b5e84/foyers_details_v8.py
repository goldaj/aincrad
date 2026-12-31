"""Localized occupation detail. All props contained within actual host footprint;
no added Appuis/collision or route alteration. Model surfaces computed from exact
mobilier_variantes geometry; explicit support and host-size witness in META.
"""
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
from mobilier_variantes import structure
from foyers_roles import box,bowl,cup,book,roll,basket,sack,toy,fruit,garment
from foyers_roles_v6 import perfumer,acornmarks,canteenrack,leafpress
from foyers_roles_v7 import buttoncase,breadcover,gamecase
from maillage import BOIS,ÉTOFFE,ÉMAIL,LAITON,GRÈS

def folded_cloth(m,x,z,w,d,c,accent,seed):
    """Three folded surfaces, actual curved continuous patch and hem. Not cloth simulation."""
    nx,nz=12,9
    for layer in range(3):
        width=w*(1-.055*layer);depth=d*(1-.065*layer);base=layer*.022
        verts=[]
        for j in range(nz+1):
            v=j/nz;row=[]
            for i in range(nx+1):
                u=i/nx;xx=x+(u-.5)*width+.007*sin(pi*v+seed%5)*sin(pi*u);zz=z+(v-.5)*depth+.004*sin(tau*u+seed%9)*sin(pi*v)
                y=base+.017+(.006+.001*layer)*sin(2*pi*u+seed%11)*sin(pi*v)+.002*cos(3*pi*v+u)
                if layer==0:y*=min(1,(min(u,v,1-u,1-v))/.12+.3)
                row.append((xx,y,zz))
            verts.append(row)
        tone=c if layer%2==0 else accent
        for j in range(nz):
            for i in range(nx):m.face([verts[j][i],verts[j+1][i],verts[j+1][i+1],verts[j][i+1]],tone,ÉTOFFE)
        for j in (0,nz):
            for i in range(nx):
                a,b=verts[j][i],verts[j][i+1];m.face([a,b,(b[0],base,b[2]),(a[0],base,a[2])],tone,ÉTOFFE)
        for i in (0,nx):
            for j in range(nz):
                a,b=verts[j][i],verts[j+1][i];m.face([a,b,(b[0],base,b[2]),(a[0],base,a[2])],tone,ÉTOFFE)
        m.face([(x-width/2,base,z-depth/2),(x+width/2,base,z-depth/2),(x+width/2,base,z+depth/2),(x-width/2,base,z+depth/2)],tone,ÉTOFFE)
    # actual hem following last short outer edge, no stark white strip
    pts=verts[-1];m.courbe(pts,.0035,accent,ÉTOFFE,5)
def prop(m,kind,pal,seed):
    c,t=pal.ossature,pal.tissu;S=pal.sombre;L=pal.contraste
    if kind=='linen':folded_cloth(m,0,0,.28,.22,t,pal.panneau,seed)
    elif kind=='book':book(m,-.022,0,.13,S,open_=seed%2==0)
    elif kind=='basket':basket(m,0,0,c);fruit(m,-.04,.01,t,.038,y=.15);fruit(m,.035,-.01,L,.038,y=.16)
    elif kind=='box':buttoncase(m,0,0,c,t)
    elif kind=='cup':cup(m,0,0,L)
    elif kind=='sachet':sack(m,0,0,t,h=.17)
    elif kind=='souvenir':acornmarks(m,0,0,c,t)
    elif kind=='gourdes':canteenrack(m,0,0,c,t)
    elif kind=='flacons':perfumer(m,0,0,c,t)
    else:folded_cloth(m,0,0,.26,.20,pal.panneau,t,seed)
def model_surface(s):
    q=structure(s);w,p,h=s.largeur,s.profondeur,s.hauteur;t=max(.026,min(.105,min(w,p)*q['section']))
    if s.variante=='etagere':
        feet=min(.10,h*.08);step=(h-feet-t)/(q['n']-1)
        return [(feet+step*i+t,'shelf',.21 if i%2 else -.21,.065) for i in range(q['n']-1)] + [(h,'top',.21,0)]
    if s.variante=='commode':return [(h,'top',-.27,.045),(h,'top',.24,.045)]
    if s.variante=='coffre':return [(h,'top',0,.055)]
    return []
def decorate_storage(d,s,x,z,y,angle,seed,level,role):
    choices=('linen','book','basket','box','cup','sachet','souvenir','gourdes','flacons');pal=s.palette;out=[]
    for i,(surface,which,local_x,local_z) in enumerate(model_surface(s)):
        kind=choices[(seed+i*3+level*5)%len(choices)]
        # avoid tall container on low shelf: chosen geometries are .23m or less; min shelf clear >.30m
        # center y enters host by 1.5mm; local objects max half-width .145, max half-depth .14.
        # minimum x margins >.21m, z margin .105m at local_z=.065, even for cup handle.
        u=x+local_x*cos(angle)-local_z*sin(angle);v=z+local_x*sin(angle)+local_z*cos(angle)
        nom='HabitV8'+sha256(f'{seed}:{level}:{i}:{kind}'.encode()).hexdigest()[:14]
        d.serie(nom,(u,y+surface-.0015,v),angle,prop,kind,pal,seed+i)
        out.append(dict(host=s.variante,host_seed=s.graine,detail=kind,serie='Serie'+nom+'_0',host_pose=[x,y,z,angle],local=[local_x,surface,local_z],world=[u,y+surface-.0015,v],support=which,expected_embed_m=.0015))
    return out

def decorate_bed(d,s,x,z,y,angle,seed,level,role):
    q=structure(s);w,p,h=s.largeur,s.profondeur,s.hauteur
    hl=min(.51,h*.39);mh=min(.21,h*.18);cov=min(.11,h*.09);surface=hl+mh+cov
    # quilt region center p*.12, safe interior z about p*.24; rolls outside pillows and posts.
    locz=p*.235;locx=(.12 if seed%2 else -.12)*w;u=x+locx*cos(angle)-locz*sin(angle);v=z+locx*sin(angle)+locz*cos(angle);width=min(.34,w*.35)
    # base above ridges integrated in quilt by a small contact slab; only local addition, not a new cover.
    name='LingeV8'+sha256(f'{seed}:{level}:bed'.encode()).hexdigest()[:14]
    d.serie(name,(u,y+surface-.0015,v),angle,folded_cloth,0.,0.,width,.19,s.palette.contraste,s.palette.panneau,seed)
    return [dict(host=s.variante,host_seed=s.graine,detail='linge-plie',serie='Serie'+name+'_0',host_pose=[x,y,z,angle],local=[locx,surface,locz],world=[u,y+surface-.0015,v],support='quilt',expected_embed_m=.0015)]
