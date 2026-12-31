"""Prospective recovered commerce composition; V1 exact placement guard and A* unchanged.
Only station preference, front/side and attached decorative occupation differ.
"""
import math
from math import pi,cos,sin,ceil
import commerce_v1 as C
import commerce_v3 as V3

def placement(*args,**kwargs):
    global XL,XR,ZL,ZR,D,free_station,poser_auto
    XL,XR,ZL,ZR,D=C.XL,C.XR,C.ZL,C.ZR,C.D
    free_station=C.free_station;poser_auto=C.poser_auto
    return _native_placement(*args,**kwargs)

def _native_placement(d,nom,fn,preferred,y,entries,caption,*,orient=0.,required=True):
    # Build the actual series mesh once and search poses before placing any collision surface.
    lot=d.lot('Serie'+nom,'Séries');fn(lot)
    if nom=='Rangement1':private_top(lot)
    pts=lot.sommets
    if not pts:raise ValueError('empty geometry '+nom)
    candidates=[];axes=[orient,orient+pi/2] if abs((orient%pi)-(pi/2))<.2 else [orient,orient+pi/2]
    # Preserve material/identity and explicit corridor; only translation and 90 degree yaw vary.
    for aa in axes:
        c,s=cos(aa),sin(aa);world=[(u*c+zb*s,y+yb,u*s-zb*c)for u,zb,yb in pts]
        lo=[min(q[k]for q in world)for k in range(3)];hi=[max(q[k]for q in world)for k in range(3)]
        if lo[1]<y-.015 or lo[1]>y+.025:raise ValueError('support '+nom+' '+str(lo[1]-y))
        # Dense deterministic .38m candidate grid, preferred point included.
        xmin=XL-lo[0]+.25;xmax=XR-hi[0]-.25;zmin=ZL-lo[2]+.25;zmax=ZR-hi[2]-.25
        if xmin>xmax or zmin>zmax:continue
        xs=[xmin+(xmax-xmin)*i/max(1,ceil((xmax-xmin)/.38))for i in range(max(1,ceil((xmax-xmin)/.38))+1)]
        zs=[zmin+(zmax-zmin)*i/max(1,ceil((zmax-zmin)/.38))for i in range(max(1,ceil((zmax-zmin)/.38))+1)]
        candidates.extend((math.dist((x,z),preferred)+(.65 if aa!=orient else 0),x,z,aa,lo,hi)for x,z in [(max(xmin,min(preferred[0],xmax)),max(zmin,min(preferred[1],zmax))),*((x,z)for x in xs for z in zs)])
    # Same-height rooms, stair openings and stairs, previous furniture, station corridors.
    for _,x,z,a,lo,hi in sorted(candidates,key=lambda v:v[0]):
        minx,maxx=x+lo[0]-.025,x+hi[0]+.025;minz,maxz=z+lo[2]-.025,z+hi[2]+.025
        if y==0 and maxz> -2.35 and minx<.95 and maxx>-.95:continue
        if not all(any(abs(yy-y)<.02 and abs(xx-cx)<=w/2+.001 and abs(zz-cz)<=dep/2+.001 for cx,cz,w,dep,yy in d.plan['pieces'])for xx,zz in ((minx,minz),(minx,maxz),(maxx,minz),(maxx,maxz),(x,z))):continue
        if any((abs(y-py)<.02 or abs(y-qy)<.02) and minx<max(px,qx)+1.25 and maxx>min(px,qx)-1.25 and minz<max(pz,qz)+w/2+.66 and maxz>min(pz,qz)-w/2-.66 for px,py,pz,qx,qy,qz,w in d.plan['volees']):continue
        if any(lo0+h>y+.015 and lo0<hi[1]+.015 and minx<cx+w/2+gap and maxx>cx-w/2-gap and minz<cz+dep/2+gap and maxz>cz-dep/2-gap for i,(cx,cz,w,dep,lo0,h) in enumerate(d.plan['murs']) for gap in (.24 if i<d._commerce_arch_murs else .58,)):continue
        if any(abs(ey-y)<.02 and minx-.72<ex<maxx+.72 and minz-.72<ez<maxz+.72 for _,_,ex,ez,ey,_ in entries):continue
        # Candidate point 0.72m from an actual side, central preference and view toward hero.
        sx=(minx+maxx)/2;sz=(minz+maxz)/2
        station=[(sx,minz-.76),(sx,maxz+.76),(minx-.76,sz),(maxx+.76,sz)]
        station=sorted(station,key=lambda q:(-((-sin(a)*(q[0]-sx)+cos(a)*(q[1]-sz))/max(1e-12,math.hypot(q[0]-sx,q[1]-sz))),abs(q[0]),abs(q[1]+D*.35)))
        ok=[q for q in station if free_station(d,*q,y,.04)]
        if not ok:continue
        xx,zz=ok[0];box=poser_auto(d,nom,lambda unused:None,x,z,y,a)
        target=(sx,y+min(1.25,max(.48,(box[1][1]-box[0][1])*.61)),sz)
        entries.append((caption,nom.lower(),xx,zz,y,target))
        return (sx,sz,target)
    # Failed optional furniture has no scene/pose; remove only its empty-plan prototype.
    del d.lots['Serie'+nom]
    if required:raise ValueError('no supported accessible pose '+nom+' at '+str(y))
    return None


def top_at(m,x,z):
    verts=[(p[0],p[2],-p[1])for p in m.sommets];heights=[]
    for face in m.faces:
        for i in range(1,len(face)-1):
            a,b,c=(verts[j]for j in (face[0],face[i],face[i+1]));u=b[0]-a[0];v=c[0]-a[0];w=b[2]-a[2];t=c[2]-a[2];det=u*t-v*w
            if abs(det)<1e-12:continue
            p=((x-a[0])*t-v*(z-a[2]))/det;q=(u*(z-a[2])-(x-a[0])*w)/det
            if p>=-1e-7 and q>=-1e-7 and p+q<=1+1e-7:heights.append(a[1]+p*(b[1]-a[1])+q*(c[1]-a[1]))
    return max(heights)if heights else None

def private_top(m):
    if not m.sommets:return False
    top=max(v[2]for v in m.sommets);xs=[v[0]for v in m.sommets];zs=[-v[1]for v in m.sommets];cx=(min(xs)+max(xs))/2;cz=(min(zs)+max(zs))/2
    for dx,dz in ((0,0),(-.16,0),(.16,0),(0,.08)):
        x,z=cx+dx,cz+dz;ys=[top_at(m,x+u,z+v)for u in (-.11,0,.11)for v in (-.075,0,.075)]
        if any(v is None for v in ys)or max(ys)-min(ys)>.002 or top-max(ys)>.08:continue
        y=min(ys)-.001
        if C.V%3==0:
            for i in range(2):C.plank(m,x,y+.017+i*.029,z,.22-i*.024,.034,.15,C.IVORY if i else C.ACC,C.ÉTOFFE,.008)
            C.plank(m,x,y+.066,z,.029,.006,.15,C.SEC,C.ÉTOFFE,.002)
        elif C.V%3==1:
            C.plank(m,x,y+.017,z,.22,.034,.15,C.DARK,C.ÉTOFFE,.006);C.plank(m,x,y+.041,z,.198,.013,.132,C.IVORY,C.ÉTOFFE,.003);C.plank(m,x,y+.052,z,.22,.010,.15,C.ACC,C.ÉTOFFE,.003)
            for t in (-1,1):C.plank(m,x+t*.064,y+.059,z,.012,.004,.145,C.WARM,C.ÉTOFFE,.001)
        else:
            C.plank(m,x,y+.035,z,.22,.07,.15,C.WARM,C.BOIS,.010);C.plank(m,x,y+.077,z,.218,.019,.147,C.ACC,C.BOIS,.006);C.plank(m,x,y+.047,z+.077,.037,.021,.008,C.DARK,C.LAITON,.003)
        return True
    return False

def display(m,w,d,h,kind):
    if kind=='vitrine':
        # Open stepped sale display; canopy no longer hides the work.
        C.legs(m,w,d,h-.11,C.V%3);C.plank(m,0,h-.055,0,w,.11,d,C.WOOD,C.BOIS,.026)
        C.plank(m,0,h+.062,-d*.24,w*.88,.125,d*.40,C.DARK,C.BOIS,.012)
        for x in (-w*.45,w*.45):C.plank(m,x,h+.045,-d*.24,.038,.09,d*.43,C.WARM,C.BOIS,.006)
        for count,z,y,scale,seed in ((4,d*.20,h+.001,.77,C.V),(4,-d*.24,h+.124,.72,C.V+7)):C.stock_row(m,w*.78,y,z,count,seed,scale)
        for x in (-w*.28,w*.28):C.plank(m,x,h-.056,d*.50+.008,.26,.04,.016,C.DARK,C.BOIS,.004);C.plank(m,x,h-.056,d*.50+.018,.2,.027,.005,C.IVORY,C.ÉTOFFE,.002)
        return
    C._finish_base_display(m,w,d,h,kind)
    ys=(.15,h*.37,h*.64)if kind in ('rayonnage','tiroirs','cabinet','casiers')else(h-.055,)
    for i,y in enumerate(ys):
        x=(.11 if (i+C.V)%2 else -.11)*w
        C.plank(m,x,y,d/2+.005,min(.32,w*.22),.037,.012,C.DARK,C.BOIS,.003);C.plank(m,x,y,d/2+.013,min(.26,w*.18),.025,.004,C.IVORY,C.ÉTOFFE,.001)
        for j in range(3):C.plank(m,x+(j-1)*.040,y,d/2+.016,.011,.010,.003,C.ACC,C.ÉTOFFE,.001)

def apparatus(m,w,d,h,typ):
    V3._finish_base_app(m,w,d,h,typ)
    y=.849;z=d*.17;C.plank(m,0,y+.016,z,.32,.034,.20,C.DARK,C.BOIS,.007)
    if typ in ('sewing','binding','weaving','wrapping'):
        C.plank(m,-.06,y+.042,z,.15,.020,.11,C.SEC,C.ÉTOFFE,.005);C.plank(m,.063,y+.053,z,.081,.046,.09,C.IVORY,C.ÉTOFFE,.010)
        m.courbe([(-.095,y+.036,z+.06),(0,y+.04,z+.07),(.10,y+.036,z+.025)],.003,C.ACC,C.ÉTOFFE,6)
    elif typ in ('turning','workbench','sorting'):
        C.plank(m,-.055,y+.054,z,.072,.044,.096,C.WARM,C.BOIS,.007);C.plank(m,.062,y+.046,z-.02,.091,.028,.068,C.ACC,C.BOIS,.005);m.poutre((-.12,y+.040,z+.067),(.10,y+.040,z+.067),.006,C.IVORY,C.BOIS)
        for x in (-.045,.0,.046):C.plank(m,x,y+.062,z-.055,.028,.007,.027,C.WARM,C.BOIS,.001)
    else:
        C.plank(m,-.045,y+.037,z,.16,.008,.12,C.IVORY,C.ÉTOFFE,.002)
        for j in range(3):C.plank(m,-.045+(j-1)*.04,y+.042,z,.012,.004,.063,C.ACC,C.ÉTOFFE,.001)
        m.poutre((.056,y+.043,z-.044),(.125,y+.043,z+.055),.007,C.DARK,C.BOIS)

def with_finish(fn,row,profile,cle=None):
    place,disp,app=C.make_room_item,C.display,V3.apparatus_v3
    C._finish_base_display=disp;V3._finish_base_app=app;C.make_room_item=placement;C.display=display;V3.apparatus_v3=apparatus
    try:return fn(row,profile,cle)
    finally:C.make_room_item=place;C.display=disp;V3.apparatus_v3=app;del C._finish_base_display,V3._finish_base_app
