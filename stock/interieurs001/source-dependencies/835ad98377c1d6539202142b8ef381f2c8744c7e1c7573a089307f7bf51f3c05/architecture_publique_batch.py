"""Deterministic batch implementation; exact per-address data in thin recipe modules."""
from pathlib import Path
import json,sys,math,random,hashlib,os
from math import cos,sin,pi,ceil
import interieurs_001_batch_tronc as T
from architecture_publique_assets import hero,wood_table,lit_simple,scenic_object
from interieurs_001_blender import Interieur
from mobilier_variantes import Meuble,Palette,choisir,fabriquer,signature_structure
from charpente_logis import mur,huis,suspension
from maillage import BOIS,GRÈS,ÉTOFFE,CHAUX


def _lot_bounds(d,name,fn,angle):
    obj=d.lot('Serie'+name,'Séries');fn(obj);pts=obj.sommets;assert pts and obj.faces
    c,s=cos(angle),sin(angle);xyz=[(u*c+zb*s,yb,u*s-zb*c) for u,zb,yb in pts]
    lo=tuple(min(v[i] for v in xyz) for i in range(3));hi=tuple(max(v[i] for v in xyz) for i in range(3));return lo,hi


def _pose(d,name,fn,desired,y,angle,entries,layout,required=True):
    lo,hi=_lot_bounds(d,name,fn,angle);w=hi[0]-lo[0];de=hi[2]-lo[2];h=hi[1]-lo[1]
    if lo[1]<-.10 or lo[1]>.05:raise ValueError(f'Asset {name} has ungrounded base {lo[1]}')
    # Bounding centre adjustments, grid searches exact measured extent. Protect existing stations and arrival.
    bx,bz=(lo[0]+hi[0])/2,(lo[2]+hi[2])/2
    protect=[(x,z,yy) for _,_,x,z,yy,_ in entries];
    points=[(T.XL+(T.XR-T.XL)*i/14,T.ZL+(T.ZR-T.ZL)*j/13) for i in range(1,14) for j in range(1,13)]
    points=[desired]+sorted(points,key=lambda p:math.dist(desired,p))
    for px,pz in points:
        cx,cz=px+bx,pz+bz
        if not T.emprise_libre(d,cx,cz,y,w+.036,de+.036,h,margin=.14,protected=protect):continue
        # Place conservative actual box, then undo if viewpoint unavailable.
        prev=len(d.plan['murs']);d.plan['murs'].append([cx,cz,w+.036,de+.036,y+min(lo[1],0),hi[1]-min(lo[1],0)])
        try:sx,sz=T.station_proche(d,cx,cz,y,w,de,preferred=(layout+len(entries))%8)
        except ValueError:
            d.plan['murs'].pop();continue
        d.plan['murs'].pop();d.serie(name,(px,y,pz),angle,lambda m:None)
        d.bloc((cx,y+(hi[1]+min(lo[1],0))/2,cz),(w+.036,hi[1]-min(lo[1],0),de+.036));return (sx,sz,(cx,y+min(h*.62,1.25),cz),(cx,cz,w,de,h))
    del d.lots['Serie'+name]
    if required:raise ValueError(f'No safe placement for {name} dims {w,de,h}')
    return None


def construire(row,profile,index):
    spec=T.MaisonSpec.from_row(row);seed=spec.id*29+index*127; rng=random.Random(seed)
    title,court,role,typ,what,stock,second,n,mid,accent,cream,shadow,layout=profile;col=(n,mid,accent,cream,shadow)
    hue=(cream,melange_color(cream,.92),melange_color(cream,1.025));floor=(melange_color(mid,1.09),melange_color(mid,.96),melange_color(mid,1.15));up=(melange_color(mid,1.10),melange_color(mid,.93),melange_color(mid,1.02))
    cfg=T.configurer_coque(spec,seed,hue,n,layout);levels=cfg['level_y'];vols=cfg['vols'];w,d=spec.w,spec.d;sign=-1 if seed%2 else 1
    front=min(1.82,max(1.30,spec.d*.19));d0=Interieur(spec.id,title,'Porte de '+court,spec.seuil,spec.dehors,ambiance='logis' if layout=='cabinet' else 'boutique',recul=2.1)
    d0.plan.update(court=court,superpose=True,largeur_entree=max(.48,spec.dw/2-.16),largeur_sortie=max(.48,spec.dw/2-.16),portee=3.30,accueil=front,regard=0.,orientation_accueil=0.,eclairage={'fond':melange_color(cream,.87),'ambiant':cream,'energie':.26+.02*(index%7),'brume':melange_color(cream,.96),'densite':.0012+.0002*(index%4),'lueur':.31+.02*(index%6)})
    T.coque_batch(d0,hue,n,floor,up,lambris=.65+(index%5)*.11,mat=GRÈS if index%3 else BOIS)
    # Distinct internal separation if clear away from stairs: short non-through screen walls at alternating levels.
    # Full wall partitions are optional, only built when footprint admits two circulation lanes.
    arrival=(0.,-front); entries=[('Entrée','entree',*arrival,0.,(0.,1.1,-front-1.6))]
    def add(name,key,fn,desired,y,angle=0,required=True):
        res=None
        for trial_angle in (angle,angle+pi/2,angle+pi):
            res=_pose(d0,key.capitalize()+str(spec.id),fn,desired,y,trial_angle,entries,index,False)
            if res:break
        if not res and required:raise ValueError('Unable to fit required '+key)
        if res:
            x,z,target,measure=res;entries.append((name,key,x,z,y,target));return measure
        return None
    # Hero arithmetic dimensions metric. Different actual silhouette and role object geometry.
    hW=min(2.4,max(1.74,w*.17));hD=min(1.28,max(.76,d*.11));tall=typ in ('casiers','bibliotheque','racks','scene','archives','vitrine','exposition','cadres','orientation','niches','carte_mur','barre')
    if tall:hD=.70+.05*(index%4)
    if typ in ('rond','octogone','orbe'):hW=hD=min(1.74,max(1.48,w*.11))
    desired=(sign*w*.24,-d*.36); ang=(0 if layout in ('axes','atelier','theatre','parvis') else pi/2 if index%2 else pi)
    hero_bounds=add(court,'hero',lambda m:hero(m,profile,index,hW,hD,col),desired,0,ang)
    hx,hz,hw,hd,hh=hero_bounds; target=entries[-1][-1]
    entries[0]=('Entrée','entree',*arrival,0.,target); dx=target[0];dz=target[2]+front
    d0.plan['orientation_accueil']=math.atan2(-dx,-dz);d0.plan['regard']=math.atan2(target[1]-1.67,math.hypot(dx,dz))
    pal=Palette(n,mid,shadow,'ba9864',accent,cream)
    def mod(name,key,fam,dims,ordinal,desired,y,angle=0,required=True,prop=None):
        s=choisir(fam,*dims,seed+ordinal*19,pal)
        def shape(m):
            fabriquer(m,s)
            if prop and fam=='table':
                for j in range(2):scenic_object(m,prop,(j-.5)*dims[0]*.39,dims[2]-.001,0,index+j,col)
        return add(name,key,shape,desired,y,angle,required)
    # Ground social/public function: role secondary station, seating and storage. Different configurations.
    g1=(-sign*w*.29,-d*.34);g2=(sign*w*.30,-d*.60);g3=(-sign*w*.29,-d*.67)
    if layout=='theatre':
        mod('Assises groupées','banc1','banc',(2.05,.62,.94),1,g1,0,pi/2)
        mod('Réserve décor','reserve','rangement',(1.50,.62,1.70),2,g3,0,0)
        mod('Préparation de scène','preparation','table',(1.65,.78,.88),3,g2,0,0,prop=second)
    elif layout in ('galerie','cabinet'):
        mod('Consultation','consultation','table',(1.58,.82,.86),1,g1,0,pi/2,prop=what)
        mod('Réserve thématique','reserve','rangement',(1.60,.66,1.74),2,g2,0,0)
        mod('Assise de lecture','banc1','banc',(1.62,.58,.96),3,g3,0,pi/2)
    elif layout in ('axes','atelier'):
        mod('Table de travail secondaire','consultation','table',(1.74,.81,.89),1,g1,0,pi/2,prop=second)
        mod('Rangement de matériel','reserve','rangement',(1.36,.63,.93),2,g2,0,0)
        mod('Banc des visiteurs','banc1','banc',(1.58,.56,.58),3,g3,0,pi/2)
    else:
        mod('Table partagée','consultation','table',(1.58,1.04,.87),1,g1,0,0,prop=second)
        mod('Assise de rencontre','banc1','banc',(1.75,.65,.95),2,g2,0,pi/2)
        mod('Desserte domestique','reserve','rangement',(1.40,.64,.98),3,g3,0,0)
    # One or two upper storeys, household/private or additional activity. Each floor has real distinct furnishings.
    for lv,y in enumerate(levels[1:],1):
        if not lv%2 or layout in ('atelier','theatre','axes') and len(levels)==3 and lv==1:
            mod('Archives ou travail au calme','atelier'+str(lv),'table',(1.62,.84,.86),10+lv,(sign*w*.25,-d*.25),y,0,prop=what)
            mod('Réserve personnelle','coffre'+str(lv),'rangement',(1.25,.62,.93),14+lv,(-sign*w*.26,-d*.44),y,pi/2)
            mod('Assise privée','siege'+str(lv),'banc',(1.24,.53,.90),18+lv,(sign*w*.26,-d*.68),y,0)
        else:
            add('Lit du gardien ou du foyer','lit'+str(lv),lambda m:lit_simple(m,1.30+(index%3)*.10,2.1,col,seed+lv),(-sign*w*.27,-d*.27),y,pi/2 if index%2 else 0)
            mod('Repas du foyer','repas'+str(lv),'table',(1.46,.86,.82),21+lv,(sign*w*.25,-d*.25),y,0,prop='tasses')
            mod('Textiles et effets personnels','coffre'+str(lv),'rangement',(1.26,.62,.90),24+lv,(sign*w*.27,-d*.62),y,pi/2)
            mod('Assise privée','siege'+str(lv),'banc',(1.22,.54,.91),27+lv,(-sign*w*.25,-d*.60),y,0)
    # Lamps engage actual full ceiling or intermediate floor underside; no floating mounts.
    for lv,y in enumerate(levels):
        ceiling=(levels[lv+1]-.306 if lv+1<len(levels) else y+spec.upper-.152)
        for xx,zz in ((T.XL+.23*(T.XR-T.XL),T.ZL+.55*(T.ZR-T.ZL)),(T.XL+.77*(T.XR-T.XL),T.ZL+.72*(T.ZR-T.ZL))):
            if lv+1<len(levels) and min(vols[lv][0],vols[lv][1])-.12<xx<max(vols[lv][0],vols[lv][1])+.12 and abs(zz-vols[lv][2])<vols[lv][3]/2+.12:continue
            suspension(d0,xx,zz,ceiling-.61,ceiling+.003,taille=.43+(index%4)*.03,teinte='f1d5ac',niveau=2.15+.12*(index%5),rayon=4.2,mouvement=.12)
    T.chemin(d0,entries,vols)
    # Additional closeup from verified accessible stations, each independently named.
    for _,key,x,z,y,target in entries[1:]:d0.vue('detail_'+key,(x,y+1.67,z),target,48,0)
    d0.verifier();return d0


def melange_color(hexcol,f):
    return ''.join(f'{max(0,min(255,round(int(hexcol[i:i+2],16)*f))):02x}' for i in (0,2,4))


def lancer(cle,scene,row,profile,index):
    import interieurs_001_blender as atelier
    from ensembles_blender import SCENES
    sortie=Path(sys.argv[sys.argv.index('--')+1]);SCENES[scene]='interieurs_001';atelier.RECETTES[cle]=(scene,'interieur_'+cle)
    plan=atelier.fabriquer(cle,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(cle+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
