"""Logette enriched future cohort: front/three-quarter accessible hero views, role stock and fine tools."""
import architecture_publique_batch as P
import architecture_logette_batch_v1 as B
from architecture_logette_assets_v3_1 import hero_logette_crafted
from architecture_logette_assets_v2 import enriched_scenic
import math
from math import cos,sin,pi


def pose_front(d,name,fn,desired,y,angle,entries,layout,required=True):
    L=B.L;lo,hi=P._lot_bounds(d,name,fn,angle);w=hi[0]-lo[0];de=hi[2]-lo[2];h=hi[1]-lo[1]
    if lo[1]<-.10 or lo[1]>.05:raise ValueError('Asset ungrounded: '+name)
    bx,bz=(lo[0]+hi[0])/2,(lo[2]+hi[2])/2;protect=[(x,z,yy)for _,_,x,z,yy,_ in entries];protect.extend(getattr(d,'_hero_side',[]))
    points=[(L.XL+(L.XR-L.XL)*i/14,L.ZL+(L.ZR-L.ZL)*j/13)for i in range(1,14)for j in range(1,13)];points=[desired]+sorted(points,key=lambda x:math.dist(desired,x));hero=name.startswith('Hero')
    front=(-sin(angle),cos(angle));side=(cos(angle),sin(angle))
    def positions(cx,cz,dirs):
        for extra in (.85,1.08,1.34,1.60,1.9):
            for dx,dz in dirs:
                ext=abs(dx)*w/2+abs(dz)*de/2; norm=math.hypot(dx,dz);dx,dz=dx/norm,dz/norm
                xx,zz=cx+(ext+extra)*dx,cz+(ext+extra)*dz
                if L.libre_station(d,xx,zz,y):yield xx,zz
    for px,pz in points:
        cx,cz=px+bx,pz+bz
        if not L.emprise_libre(d,cx,cz,y,w+.036,de+.036,h,margin=.14,protected=protect):continue
        d.plan['murs'].append([cx,cz,w+.036,de+.036,y+min(lo[1],0),hi[1]-min(lo[1],0)])
        directions=[front,(front[0]+side[0],front[1]+side[1]),(front[0]-side[0],front[1]-side[1])]
        if not hero:directions +=[side,(-side[0],-side[1]),(-front[0],-front[1])]
        pts=list(positions(cx,cz,directions));sidepts=list(positions(cx,cz,[side,(-side[0],-side[1])])) if hero else []
        d.plan['murs'].pop()
        if not pts:continue
        sx,sz=pts[0];d.serie(name,(px,y,pz),angle,lambda m:None);d.bloc((cx,y+(hi[1]+min(lo[1],0))/2,cz),(w+.036,hi[1]-min(lo[1],0),de+.036));target=(cx,y+min(h*.62,1.25),cz)
        if hero and sidepts:
            xx,zz=sidepts[0];d._hero_side=[(xx,zz,y)];d._hero_side_target=target
        return sx,sz,target,(cx,cz,w,de,h)
    del d.lots['Serie'+name]
    if required:raise ValueError('No accessible front pose '+name)
    return None

def construire(row,profile,index):
    oldhero,oldprop,oldpose=B.hero_logette,B.scenic_object,P._pose;B.hero_logette=hero_logette_crafted;B.scenic_object=enriched_scenic;P._pose=pose_front
    try:
        d=B.construire(row,profile,index+60)
        if getattr(d,'_hero_side',[]):
            x,z,y=d._hero_side[0]
            if B.L.libre_station(d,x,z,y):d.vue('hero_cote',(x,y+1.67,z),d._hero_side_target,52,0)
        return d
    finally:B.hero_logette=oldhero;B.scenic_object=oldprop;P._pose=oldpose
lancer=B.lancer
