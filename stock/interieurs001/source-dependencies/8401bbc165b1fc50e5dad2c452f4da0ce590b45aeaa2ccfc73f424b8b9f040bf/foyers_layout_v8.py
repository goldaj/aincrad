"""Role-aware local furnishing programme for independently generated shells.
No address or case allocation. Fit actual rectangular floor pieces, wall/stair
mask and already placed volumes. Architectural tronc owns native walk plan.
"""
from math import sin,cos,pi,atan2,ceil
from dataclasses import replace
from hashlib import sha256
import random,math
from foyers_roles_v3 import role,meubler,add_hero,hero
from mobilier_variantes import Palette,Meuble,choisir,placer,emprise
from mobilier_interieur import carpette
from foyers_details_v8 import decorate_storage,decorate_bed

def selection_seed(key,slot):
    return int.from_bytes(sha256(f"{key}:{slot}:residential".encode()).digest()[:4],'big')

def inside(d,x,z,y,pad=0):
    return any(abs(yy-y)<.02 and abs(x-cx)<=w/2-pad+.001 and abs(z-cz)<=dep/2-pad+.001 for cx,cz,w,dep,yy in d.plan["pieces"])

def obstacles(d,y):
    # Wall and actual furniture AABBs in player-height range.
    return [(cx,cz,w,dep) for cx,cz,w,dep,lo,h in d.plan['murs'] if lo+h>=y+.025 and lo<y+1.79]
def vol_masks(d,y):
    O=[]
    for px,py,pz,qx,qy,qz,w in d.plan['volees']:
        if abs(y-py)>.02 and abs(y-qy)>.02:continue
        O.append(((px+qx)/2,(pz+qz)/2,abs(qx-px)+2.24,abs(qz-pz)+w+1.32))
    return O
def overlap(a,b,extra=0):
    return abs(a[0]-b[0])<(a[2]+b[2])/2+extra and abs(a[1]-b[1])<(a[3]+b[3])/2+extra
def point_free(d,x,z,y,extra=0):
    if not inside(d,x,z,y):return False
    for cx,cz,w,dep in obstacles(d,y):
        if max(abs(x-cx)-w/2,0)**2+max(abs(z-cz)-dep/2,0)**2 < (.44+extra)**2:return False
    for cx,cz,w,dep in vol_masks(d,y):
        if abs(x-cx)<w/2-.59 and abs(z-cz)<dep/2-.11:return False
    return True
def candidates(d,s,y,key,slot,priority,avoid=(),grid_step=.60):
    """Finite deterministic grid, wall-aware, with open access and camera orbit."""
    pieces=[p for p in d.plan['pieces'] if abs(p[4]-y)<.02]
    xmin=min(x-w/2 for x,z,w,p,_ in pieces);xmax=max(x+w/2 for x,z,w,p,_ in pieces)
    zmin=min(z-p/2 for x,z,w,p,_ in pieces);zmax=max(z+p/2 for x,z,w,p,_ in pieces)
    rng=random.Random(selection_seed(key,slot));shift=.05+rng.random()*.15
    grid=[(xmin+.7+i*grid_step+shift,zmin+.6+j*grid_step+shift)for i in range(max(1,ceil((xmax-xmin-1.4)/grid_step)))for j in range(max(1,ceil((zmax-zmin-1.2)/grid_step)))]
    O=obstacles(d,y)+vol_masks(d,y)+list(avoid);out=[]
    for x,z in grid:
        for a in (0,pi/2,-pi/2,pi):
            b=emprise(s,x,z,a)
            # actual rectangles support all nine sample points, not just centre.
            if not all(inside(d,x+u*b[2]/2,z+v*b[3]/2,y,.04)for u,v in ((0,0),(-1,-1),(-1,1),(1,-1),(1,1),(0,1),(0,-1),(-1,0),(1,0))):continue
            if any(overlap(b,c,.105)for c in O):continue
            # clear wide aisle on ground arrival and through long room center.
            if abs(x)<b[2]/2+.72 and y==0 and z>zmax-3.1:continue
            # Front +Z local under Godot sign convention.
            nx,nz=-sin(a),cos(a)
            ux,uz=cos(a),sin(a);cx=x+nx*(s.profondeur/2+.92);cz=z+nz*(s.profondeur/2+.92)
            if not point_free(d,cx,cz,y):continue
            if any(max(abs(cx-ox)-w/2,0)**2+max(abs(cz-oz)-dep/2,0)**2 < .42**2 for ox,oz,w,dep in avoid):continue
            # Prefer scenic entry hero near one side but no arbitrary room duplicates.
            # Bed/storage back close to wall and front toward room center.
            if priority=='hero':
                sx=(1 if selection_seed(key,slot)%2 else -1)*(xmax-xmin)*.22
                tz=zmax-min(3.2,(zmax-zmin)*.38)
                score=math.dist((x,z),(sx,tz))+.22*math.dist((cx,cz),(0,zmax-2.0))+.2*rng.random()
            elif priority in ('bed','stock','bench'):
                wall_dist=min(x-xmin-b[2]/2,xmax-x-b[2]/2,z-zmin-b[3]/2,zmax-z-b[3]/2)
                score=wall_dist+.2*rng.random()+(.1 if abs(a)<.1 else 0)
                # Front must face inward more than outward.
                if math.dist((cx,cz),((xmin+xmax)/2,(zmin+zmax)/2))>math.dist((x,z),((xmin+xmax)/2,(zmin+zmax)/2))+.10:score+=2.
            else:
                sx=(1 if selection_seed(key,slot)%2 else -1)*(xmax-xmin)*.22
                tz=zmin+(zmax-zmin)*.42
                score=math.dist((x,z),(sx,tz))+.3*rng.random()
            out.append((score,x,z,a,cx,cz,b))
    return sorted(out,key=lambda q:q[0])

def furnishing(d,key,role_index,levels,*,arrival_depth=1.75,density=1.,role_resolver=role,hero_placer=add_hero):
    """Populate by narrative and room dimensions, return authored view entries.
    The architecture path solver subsequently verifies connectivity; if any
    placement fails, candidate must not be published. No doors/IDs mutated here.
    """
    r=role_resolver(role_index); entries=[]; log=[]; details=[]
    # protect stations/arrival as small blocks only for placement, not Appuis.
    for j,y in enumerate(levels):
        reserve=[]
        if j==0:reserve.extend([(0,-arrival_depth,1.08,1.08)])
        area=sum(w*t for x,z,w,t,yy in d.plan['pieces'] if abs(y-yy)<.02)
        # Multiple genuine room programmes: extra floor zones per generous shell.
        num_extra=max(0, min(4, int((int(area//27)-1)*density)))
        choices=[]
        if j==0:
            choices=[('table','hero',r.hero),('bench','bench',None),('stock','stock',None)]
            if role_index%3!=1 and density>=.60:choices.append(('table','secondary','meal'))
            if len(levels)==1:choices.append(('bed','bed',None))
        else:
            choices=[('bed','bed',None),('stock','stock',None),('table','secondary',r.private)]
            if density>=.45 and ((r.bed_w>1.3 and area>54) or ('compagnons' in r.occupants) or ('colocation' in r.occupants.lower()) or ('guilde' in r.occupants.lower())):choices.append(('bed-small','bed',None))
        for t in range(num_extra):
            choices.append((('stock','bench','table-small','bed-small')[(t+role_index+j)%4],('stock','bench','secondary','bed')[(t+role_index+j)%4],r.private if (t+role_index+j)%4==2 else None))
        for k,(kind,priority,prop) in enumerate(choices):
            slot=f"{j}:{kind}:{k}";seed=selection_seed(key,slot)
            rr=r
            if kind=='bed-small':rr=replace(r,bed='montants' if (k+j)%2 else 'alcove',bed_w=1.02 if j else 1.17);s=meubler(rr,seed,'bed')
            elif kind=='table-small':rr=replace(r,table='pied_central' if (k+j)%2 else 'treteaux',table_w=1.15,table_d=.78);s=meubler(rr,seed,'table')
            elif kind=='table' and priority!='hero':rr=replace(r,table=('pied_central','treteaux','etabli')[(role_index+j+k)%3],table_w=1.35,table_d=.85);s=meubler(rr,seed,'table')
            else:s=meubler(rr,seed,kind)
            possible=candidates(d,s,y,key,slot,priority,reserve)
            if not possible and kind=='bed' and k<3:
                # Preserve actual bed programme; finer deterministic sampling first.
                possible=candidates(d,s,y,key,slot,priority,reserve,grid_step=.30)
                if not possible and r.bed_w>1.3:
                    rr=replace(r,bed='alcove',bed_w=1.30);s=meubler(rr,seed,'bed')
                    possible=candidates(d,s,y,key,slot,priority,reserve,grid_step=.30)
                if not possible and j==1 and len(levels)==3:
                    # Intermediate level may be a private reading/side room; top sleep mandatory.
                    rr=replace(r,table='treteaux',table_w=1.1,table_d=.72);s=meubler(rr,seed,'table')
                    possible=candidates(d,s,y,key,slot,'secondary',reserve,grid_step=.30)
                    if possible:kind='table-small';priority='secondary';prop=r.private
            if not possible:
                if k<3:raise ValueError(f"{key} level {j} required {kind} no supported place")
                log.append(dict(level=j,kind=kind,status="space-limited optional omitted"));continue
            _,x,z,a,cx,cz,b=possible[0]
            series,_=placer(d,s,x,z,y,a)
            if kind=='stock':details.extend(decorate_storage(d,s,x,z,y,a,seed,j,r))
            elif kind in ('bed','bed-small'):details.extend(decorate_bed(d,s,x,z,y,a,seed,j,r))
            reserve.append((cx,cz,.94,.94))
            if priority=='hero' and j==0:
                # Preserve a narrow line of sight from the real arrival; no collision blocks generated.
                for t in (.20,.35,.50,.65,.80):reserve.append((x*t,-arrival_depth+(z+arrival_depth)*t,.38,.38))
            # Hero prop clusters exactly atop their host; add through local explicit seed.
            if prop:hero_placer(d,rr,seed,x,z,y+s.hauteur,a,kind=prop,stem=f"L{j}K{k}")
            # Properly supported private props on chest/commode only (open shelf top possible).
            if kind=='stock' and s.variante!='etagere':
                # desk-cluster size cannot fit small storage top, intentionally skip.
                pass
            # Rug under table independent of walk collider; no raised threshold or arbitrary points.
            if kind.startswith('table') and priority=='hero':
                # leave rug out of exact floor if it would overlap wall or stair.
                w=b[2]+.25;dep=b[3]+.25
                if all(inside(d,x+u*w/2,z+v*dep/2,y,.03)for u,v in ((1,1),(1,-1),(-1,1),(-1,-1))):
                    carpette(d.lot("TapisMaison","Textiles"),x,y+.003,z,w,dep,teinte=r.accent,bord=r.palette.contraste,centre=False)
            label=f"{'Accueil' if priority=='hero' else kind.title()} {j+1}.{k+1}"
            tar=(x,y+min(s.hauteur*.82,1.20),z)
            log.append(dict(level=j,kind=kind,variante=s.variante,series=series,seed=seed,position=[x,z,y,a],dimensions=[s.largeur,s.profondeur,s.hauteur],view=[cx,cz],role=prop))
            # selected dense camera/station list, no redundant station per tiny object.
            if k<3 or prop:
                entries.append((label,f"zone-{j}-{k}",cx,cz,y,tar))
    # arrival actual station looks at the hero, not blank staircase flank.
    first=next(z for z in log if z.get('role')==r.hero and z['level']==0);x,z,y,a=first['position']
    d.plan["accueil"]=arrival_depth
    d.plan["orientation_accueil"]=atan2(-x,-(z+arrival_depth))
    # Station order entry→hero→private, true threshold and authored view.
    entries.insert(0,("Seuil","entree",0,-arrival_depth,0,(x,.95,z)))
    d._occupancy_details=details
    return entries,log
