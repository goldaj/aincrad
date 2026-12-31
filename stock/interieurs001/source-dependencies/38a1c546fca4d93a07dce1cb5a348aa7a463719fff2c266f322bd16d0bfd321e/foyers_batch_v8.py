"""Orchestrate one original dwelling from an already reserved exact inventory row.
This module has no address selection or remote mutation. Caller supplies a seed
and approved role_index, ties input to registry outside the renderer.
"""
from pathlib import Path
import math,json,sys,os
from hashlib import sha256
from foyers_roles_v8 import role,fingerprint,add_hero
from foyers_layout_v8 import furnishing,point_free
import interieurs_001_batch_tronc as T

def colors(r,index):
    # Coherent palette family, separate floor/wall/wood value and hue, not cloning
    # every room. Pastel plaster on upper story, warm stone at threshold.
    def mix(a,b,t):
        v=lambda h:tuple(int(h[k:k+2],16)for k in (0,2,4));return ''.join(f"{round(x*(1-t)+y*t):02x}" for x,y in zip(v(a),v(b)))
    p=r.palette
    walls=(mix(p.contraste,r.accent,.20),mix(p.contraste,p.tissu,.30),mix(p.contraste,p.panneau,.18))
    fl=(mix(p.contraste,p.sombre,.45),mix(p.contraste,p.ossature,.35),mix(p.contraste,p.panneau,.18),mix(p.contraste,p.sombre,.29))
    up=(mix(p.panneau,p.sombre,.24),p.panneau,mix(p.panneau,p.ossature,.29),mix(p.panneau,p.contraste,.16))
    return walls,p.ossature,fl,up

def lighting(d,role_index,role_resolver=role):
    r=role_resolver(role_index);xmin,xmax,zmin,zmax=T.XL,T.XR,T.ZL,T.ZR
    for j,y in enumerate(T.LEVELS):
        height=T.LEVELS[j+1]-y if j+1<len(T.LEVELS) else T.U
        underside=y+height-(.306 if j+1<len(T.LEVELS) else .152)
        plafond=underside+.004
        locations=[(xmin+(xmax-xmin)*u,zmin+(zmax-zmin)*v)for u,v in ((.22,.25),(.78,.25),(.30,.75),(.72,.74))]
        if (xmax-xmin)*(zmax-zmin)>150:locations.extend([(xmin+(xmax-xmin)*.50,zmin+(zmax-zmin)*.48)])
        for k,(x,z) in enumerate(locations):
            # no lantern under a staircase opening or in a flight volume
            if j<len(T.VOLS):
                a,b,zz,w=T.VOLS[j]
                if min(a,b)-.14<x<max(a,b)+.14 and abs(z-zz)<w/2+.24:continue
            if j>0:
                a,b,zz,w=T.VOLS[j-1]
                if min(a,b)-.14<x<max(a,b)+.14 and abs(z-zz)<w/2+.24:continue
            T.suspension(d,x,z,plafond-.48,plafond,taille=.38+.025*((role_index+j+k)%4),teinte=('ffdab0','ffe5c7','f8d3aa')[(role_index+j)%3],niveau=1.9+.20*((j+k)%3),rayon=5.1)
    # Palette-level ambience, explicit. Real shader only native QA decides.
    d.plan["eclairage"]={"fond":r.palette.contraste,"ambiant":r.palette.contraste,"energie":.31+(.025*(role_index%3)),"brume":r.palette.panneau,"densite":.002,"lueur":.39}

def construire(profile,role_index,seed,max_attempts=5,role_resolver=role,hero_placer=add_hero,fingerprinter=fingerprint):
    r=role_resolver(role_index);spec=T.MaisonSpec.from_row(profile);last=None
    for attempt in range(max_attempts):
        v=seed+attempt*1543
        try:
            wall,bois,floor,upper=colors(r,role_index)
            T.configurer_coque(spec,v,wall,bois,layout=f"foyer-{role_index%5}")
            d=T.Interieur(spec.id,r.title,r.title,spec.seuil,spec.dehors,ambiance="artisan",recul=2.40)
            d.plan.update(court=r.title,superpose=True,largeur_entree=.88,largeur_sortie=.88,portee=3.5,accueil=1.75,regard=-.19,axe=[[0.,0.],[0.,-1.75]])
            T.coque_batch(d,wall,bois,floor,upper,lambris=.65+.11*(role_index%4),mat=T.GRÈS if role_index%3!=2 else T.BOIS)
            entries,log=furnishing(d,spec.origin+str(v),role_index,T.LEVELS,arrival_depth=1.75,density=(1.,1.,.75,.50,.30)[attempt],role_resolver=role_resolver,hero_placer=hero_placer)
            lighting(d,role_index,role_resolver)
            T.chemin(d,entries,T.VOLS);d.verifier()
            # Extra front-oblique camera witnesses on each level, accessible from an
            # authored station by analytically checked horizontal segment. Never force.
            optional=[]; seen=set()
            for v in log:
                if 'position' not in v or v['level'] in seen and v.get('role')!=r.hero:continue
                if v['kind']!='stock' and v.get('role')!=r.hero:continue
                x,z,y,a=v['position'];w,dep,h=v['dimensions'];orig=v['view'];nx,nz=-math.sin(a),math.cos(a);ux,uz=math.cos(a),math.sin(a)
                for side in (-1,1):
                    q=(x+nx*(dep/2+1.00)+side*ux*.65,z+nz*(dep/2+1.00)+side*uz*.65)
                    steps=max(1,math.ceil(math.dist(orig,q)/.12))
                    if not all(T.libre_station(d,orig[0]+(q[0]-orig[0])*i/steps,orig[1]+(q[1]-orig[1])*i/steps,y,.42) for i in range(steps+1)):continue
                    key=f"detail-front-{v['level']}-{len(optional)}";d.vue(key,(q[0],y+1.67,q[1]),(x,y+(min(h-.15,1.27) if v['kind']=='stock' else h),z),52,int(y>0));optional.append(key)
                    if v['kind']=='stock':seen.add(v['level'])
                    break
            d._production_meta={"attempt":attempt,"effective_seed":v,"role":fingerprinter(role_index,seed),"placements":log,"route_points":len(d.plan["parcours"]),"occupancy_details":d._occupancy_details,"optional_front_views":optional}
            from foyers_batch_v4 import decorate
            d._production_meta['wall_plaques']=decorate(d,r,seed)
            for k in ('fond','ambiant','brume'):
                h=d.plan['eclairage'][k]
                if not isinstance(h,str):h=''.join(f'{min(255,max(0,round(float(x)*255))):02x}' for x in h[:3])
                assert len(h)==6 and all(c in '0123456789abcdefABCDEF' for c in h)
                d.plan['eclairage'][k]=h
            d.verifier()
            return d
        except ValueError as e:last=e;print("RETRY",spec.origin,attempt,str(e),flush=True)
    raise ValueError(f"{spec.origin}: no valid fit after {max_attempts} attempts: {last}")

def export_one(cle,profile,role_index,seed,sortie,source_module):
    # Interieurs.fabriquer loads the declarative Python module's construire().
    import interieurs_001_blender as atelier
    from ensembles_blender import SCENES
    sortie=Path(sortie)
    scene=cle.upper();atelier.RECETTES[cle]=(scene,source_module);SCENES[scene]="interieurs_001"
    plan=atelier.fabriquer(cle,sortie)
    f=sortie/"jeu/monde/interieurs_001_additions"/(cle+".json");f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
    return plan
