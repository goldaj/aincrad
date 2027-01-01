"""E00012 — Maison aux Rosettes. Original unknown home, 3 floors.
Translate the validated blueprint into the native Interieur/Facade lot contract.
Native stair deliberately enlarged to meet 0.258 m tread and 1.173 m width,
without moving its street threshold or reducing its circulation. The 1st floor
is a linen cabinet + library (no bed); the 2nd floor is the bedroom + study.
"""
from pathlib import Path
import json,math,random
from interieurs_001_blender import Interieur,losange,cadre,cercle
from voilage_tableau import BaieCourte
from charpente_logis import huis,mur,sol,poutres,garde,escalier,suspension,lame,NOYER,CIDRE,OR,BOIS_NOIR,BRONZE,CHENE
from math import pi,cos
from maillage import BOIS,CHAUX,GRÈS,BLOC,ÉTOFFE,LAITON,FER,ÉMAIL,PLEIN,GRAVURE,melange

CLE='e00012'; ORIGIN='E00012'; ENTRANCE=100012
SEUIL=(2514.929728498,1185.679349976); DEHORS=(.034550642,-.999402948)
W=11.638755274;D=8.086069256;HEIGHTS=(3.881231597,3.230032183,3.230032183);DOOR=(1.580744406,2.847829018)
# Dark oak, ochre, ivory, blue-black slate and hammered brass.
OAK='4c3025';LIGHT='ae7b51';WALNUT='68422b';IVORY='e0cba6';STONE='817b71';OCHRE='bd8442';BRASS='b88b4c';INK='38474d';RED='75422d';LINEN='d2c19b'
MAT={'chene_noir':(OAK,BOIS),'chaux_beige':(IVORY,CHAUX),'pierre_grise':(STONE,GRÈS),'tissu_ocre':(OCHRE,ÉTOFFE),'laiton':(BRASS,LAITON),'verre':('659e9a',ÉMAIL)}
Y=(0.,HEIGHTS[0],sum(HEIGHTS[:2]));TOP=sum(HEIGHTS)
# Native escalier t/n≥.258; 22 rises for 3.881 m: run 5.720m, 18 in upper run.
STAIR=(-4.2499,-7.8361,1.4701,-6.5661); STAIRCZ=(STAIR[1]+STAIR[3])/2; STAIRW=1.27


def area(q):return (q[2]-q[0])*(q[3]-q[1])
def split_rect(a,b):
    if min(a[2],b[2])-max(a[0],b[0])<=1e-5 or min(a[3],b[3])-max(a[1],b[1])<=1e-5:return [a]
    u,v=max(a[0],b[0]),min(a[2],b[2]);s,t=max(a[1],b[1]),min(a[3],b[3])
    return [q for q in [(a[0],a[1],u,a[3]),(v,a[1],a[2],a[3]),(u,a[1],v,s),(u,t,v,a[3])] if q[2]-q[0]>.008 and q[3]-q[1]>.008]
def center(r):return ((r[0]+r[2])/2,(r[1]+r[3])/2)


def validate_native(d):
    # The historical Interieur.verifier restricts IDs to 1001..1099. Do not
    # mutate it; enforce the original geometric contract with the new reserved ID.
    p=d.plan
    assert p['format']=='aincrad.interieur/1' and p['id']==ENTRANCE and p['pieces'] and p['vues']
    assert abs(sum(v*v for v in p['dehors'])-1)<1e-4
    for k in ('pieces','murs'):
        for a,b,w,q,*v in p[k]:assert min(w,q)>0, (k,a,b,w,q)
    for key,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),key
    assert len(p['volees'])==2 and all(v[-1]>=1.173 for v in p['volees'])
    assert set(round(x[4],6) for x in p['pieces'])==set(round(v,6) for v in Y)


def color(part):return MAT.get(part.get('material'),(OAK,BOIS))


def ellipse(o,x,y,z,w,h,depth,tone,mat,*,profile='carre',taper=.75,n=16,bowl=False):
    """Lathe geometry rather than a box for ceramic bowls and turned legs."""
    if bowl:
        cuts=[(-.5,.67),(-.38,.88),(-.16,1.),(.38,1.),(.5,.91),(.5,.75),(.33,.80),(-.20,.62),(-.32,.55)]
    elif profile in ('tourne','fuseau'):
        cuts=[(-.5,.70),(-.43,1.),(-.31,.83),(-.24,.60),(.03,taper),(.28,.65),(.39,1.),(.5,.80)]
    else: cuts=[(-.5,.92),(-.43,1.),(.43,1.),(.5,.89)]
    rings=[[(x+w*.5*r*math.cos(2*math.pi*j/n),y+fy*h,z+depth*.5*r*math.sin(2*math.pi*j/n)) for j in range(n)] for fy,r in cuts]
    for i,(a,b) in enumerate(zip(rings,rings[1:])):
        for j in range(n):o.face([a[j],b[j],b[(j+1)%n],a[(j+1)%n]],melange(tone,.93+.065*math.sin(j*1.73+i*.7)),mat)
    o.face(rings[0][::-1],tone,mat);o.face(rings[-1],tone,mat)


def rosette(o,x,y,z,r,*,tone=BRASS,mat=LAITON):
    # Raised petalled relief, 8 tapered petals around a small beaded boss.
    for j in range(8):
        a=j*math.tau/8;u,v=math.cos(a),math.sin(a);tangent=(-v,u)
        q=(x+r*.94*u,y+r*.94*v,z+.012);left=(x+r*.38*u+r*.14*tangent[0],y+r*.38*v+r*.14*tangent[1],z+.017);right=(x+r*.38*u-r*.14*tangent[0],y+r*.38*v-r*.14*tangent[1],z+.017)
        o.face([left,q,right,(x+r*.18*u,y+r*.18*v,z+.025)],tone,mat)
    o.boule((x,y,z+.016),(r*.34,r*.34,.028),tone,mat,10,5)


def seam_panel(o,x,y,z,w,h,part):
    """Recessed timber panels with brass nail heads and geometric marquetry."""
    if min(w,h)<.14:return
    thin=.018;pole=z+.003
    cadre(o,x,y,pole,w*.86,h*.82,thin,LIGHT,profondeur=.013)
    for s in (-1,1):
        o.boule((x+s*w*.33,y+h*.28,pole+.012),(.021,.021,.012),BRASS,LAITON,8,4)
    rosette(o,x,y,pole+.012,min(w,h)*.18,tone=BRASS)


def cloth(o,x,y,z,w,d,ton=OCHRE):
    """Quiet woven quilt/runner with folded ridges and separate tiny tassels."""
    nx,nz=12,16
    def q(i,j):
        u=i/nx;v=j/nz
        return (x+w*(u-.5),y+.009+.005*math.sin(i*1.35+j*.59)+.007*math.cos(v*math.tau*3),z+d*(v-.5))
    for i in range(nx):
        for j in range(nz):
            c=LIGHT if i in (0,1,nx-2,nx-1) or j in (0,1,nz-2,nz-1) else ton
            if i>=3 and i<nx-3 and j>=3 and j<nz-3 and (i+j)%7==0:c=RED
            o.face([q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)],melange(c,.94+.08*math.sin(i*2.7+j*.9)),ÉTOFFE)
    for s in (-1,1):
        for i in range(17):
            u=x+w*((i+.5)/17-.5)
            o.fut((u,y+.005,z+s*d/2),(u+.009*math.sin(i),y+.005,z+s*(d/2+.033)),.008,.005,LINEN,ÉTOFFE,5)


def decorative_detail(o,item,rng):
    # Props stay inside the horizontal envelope so no new navigation obstruction.
    w,d,h=item['size'];kind=item['kind']
    if kind in ('table','bureau'):
        cloth(o,0,h+.006,0,w*.66,d*.68,INK if kind=='bureau' else OCHRE)
        if kind=='table':
            # Hand-thrown shallow brass plate and small pottery cup on tabletop.
            ellipse(o,-w*.22,h+.035,d*.10,w*.24,.06,d*.31,BRASS,LAITON,profile='bol',bowl=True,n=18)
            ellipse(o,w*.19,h+.105,-d*.13,.13,.20,.13,'7b9b92',ÉMAIL,profile='bol',bowl=True,n=16)
        else:
            # Folded blank parchment, inkwell, and quill — no protected image/text.
            o.bloc((0,h+.034,0),(w*.43,.020,d*.54),LINEN,ÉTOFFE)
            ellipse(o,w*.23,h+.09,-d*.21,.086,.14,.086,INK,ÉMAIL,n=12)
            o.fut((-w*.19,h+.050,d*.1),(-w*.03,h+.069,-d*.05),.011,.006,BRASS,LAITON,7)
    if kind=='lit':
        cloth(o,0,h*.555,d*.18,w*.86,d*.53,OCHRE)
        # Folded linen band across the foot of the quilt.
        cloth(o,0,h*.58,d*.36,w*.83,d*.10,LINEN)
        # A hand-carved high headboard and turned posts, distinct from the
        # pantry panels. Keep additions within the original floor footprint.
        for side in (-1,1):
            x=side*w*.425
            ellipse(o,x,h*.62,-d*.458,.108,h*.71,.108,WALNUT,BOIS,profile='tourne',n=16)
            o.boule((x,h*.985,-d*.458),(.126,.108,.126),BRASS,LAITON,10,5)
            ellipse(o,x,h*.24,d*.46,.106,h*.48,.106,WALNUT,BOIS,profile='fuseau',n=16)
            o.boule((x,h*.49,d*.46),(.108,.087,.108),BRASS,LAITON,10,5)
        seam_panel(o,0,h*.69,-d*.418,w*.72,h*.42,{})

    if kind=='bibliotheque':
        # Engraved pilaster ornament over the existing structure, not identical extra shelves.
        for s in (-1,1):rosette(o,s*w*.42,h*.87,d*.488,min(.06,w*.055))


def furniture(d,item,index,y):
    # One editable lot per original furniture instance; dimensions from blueprint.
    name=f"Mobilier{index:03d}";o=d.lot(name,'Meubles originaux');x,_,z=item['position'];w,q,h=item['size'];angle=-math.radians(item['yaw_deg']);rng=random.Random(f'{ORIGIN}|{index}|{item["kind"]}')
    with o.repere(x,y,z,angle):
        for p in item['mesh']['parts']:
            u,v,t=p['center'];a,b,c=p['size'];tone,mat=color(p);prim=p['primitive']
            if prim in ('box','rounded_box'):
                if prim=='rounded_box':o.taille_douce((u,v,t),(a,b,c),tone,mat,k=max(range(3),key=lambda j:(a,b,c)[j]),coupe=min(.032,min(a,b,c)*.23))
                else:o.bloc((u,v,t),(a,b,c),tone,mat)
                if p.get('motif') and p['label'] in ('panneau','vantail_cadre','tiroir'):
                    seam_panel(o,u,v,t+c/2+.006,a,b,p)
            elif prim in ('cylinder','lathe'):
                ellipse(o,u,v,t,a,b,c,tone,mat,profile=p.get('profile','carre'),taper=p.get('taper',.76),n=20 if prim=='lathe' else 12,bowl=(prim=='lathe' and item['kind']=='lavoir'))
            else:raise ValueError(f'Unsupported primitive in E00012: {prim}')
        decorative_detail(o,item,rng)
    # Existing plan obstacle convention: bounding boxes of actual furniture.
    box=item['bbox']; d.bloc(((box[0]+box[2])/2,y+h/2,(box[1]+box[3])/2),(box[2]-box[0],h,box[3]-box[1]))



class Baie(BaieCourte):
    # Ces travées longent les degrés, des cloisons ou le mobilier intégré.
    fixes = frozenset("E12W"+code for code in "004 021 022 104 120 121 122 204 222".split())


def shell_wall(d,key,y,h,scale):
    sx,sy,sz=scale
    x,z,l,a=key
    case=0 if a==math.pi else 2 if a==0 else 1 if a<0 else 3
    ground=y<.1
    nominal=16.64 if case in (0,2) else 10.24
    count=max(2,round(nominal/3.87));count=count+int(count%2==0) if case==0 else count
    if case in (1,3):count=2
    pas=l/count;level=0 if ground else 1 if y<6.0 else 2
    windows=[]
    for i in range(count):
        u=(i+.5)*pas-l/2
        if case==0 and ground and i==count//2:
            windows.append(huis(0,DOOR[0],DOOR[1],ferme=True,modele='E12Entree',couleur=OAK));continue
        ww=min(1.37,nominal/count*.426)*(sx if case in (0,2) else sz)
        wh=(1.481 if ground else 1.376)*sy;cy=(1.937 if ground else 1.548)*sy
        # Exterior facade Cite5 has intermittent closed shutters; distinguish sealed and lit windows.
        typ='clos' if (i+5*4+case*5+level*3)%11==3 else 'jour'
        windows.append(Baie(u,ww,cy,wh,typ,f'E12W{level}{case}{i}',INK if level==2 else OAK))
    mur(d,x,z,l,h,y=y,a=a,baies=windows,ton=IVORY if level!=2 else 'dec5a1',mat=CHAUX,ep=.16,bois=OAK,lambris=.78 if level!=2 else .62,lisse=True)


def room_walls(d,r,y,height,shell):
    x0,z0,x1,z1=r['rect'];mx,mz=center(r['rect']);door=r['door'];dx,dz=door['point'];ep=.13
    # Native window sill projects inward by 0.3m; retain full door clearance.
    if y==Y[1] and door['side']=='east' and dz> -1.: dz=-1.72
    # Wall centres are inside the room; the blueprint hall retains its full width.
    sides=[('west',x0+ep/2,mz,z1-z0,-math.pi/2),('east',x1-ep/2,mz,z1-z0,math.pi/2),('rear',mx,z0+ep/2,x1-x0,0.),('front',mx,z1-ep/2,x1-x0,math.pi)]
    # Do not double the outside shell; existing façade bays have their own frames.
    skip={'west':abs(x0-shell[0])<.001,'east':abs(x1-shell[2])<.001,'rear':abs(z0-shell[1])<.001,'front':abs(z1-shell[3])<.001}
    for side,x,z,l,a in sides:
        if skip[side]:continue
        # Reserve open lintel width and remove the decorative solid rail at the door.
        doors=[]
        if door['side']==side:
            u=(dx-x)*math.cos(a)+(dz-z)*math.sin(a)
            doors=[huis(u,door['width']+.02,min(2.42,height-.30),couleur=OAK)]
        mur(d,x,z,l,height,y=y,a=a,baies=doors,ton=IVORY,mat=CHAUX,ep=ep,bois=OAK,lambris=.66,lisse=True,cloison=True)

        # Hall face is finished as carefully as the rooms: carved oak panels
        # over a woven blue-grey inset, and slender hammer-beaten brass rosettes.
        if side in ('east','west'):
            wall_art=d.lot('GalerieOrnements','Meubles originaux')
            with wall_art.repere(x,y,z,a+math.pi):
                for u in (-1.20,1.20):
                    if doors and abs(u+doors[0].u)<1.02:continue
                    w=.58 if y<.1 else .46;h=.94 if y<6. else .71
                    wall_art.taille_douce((u,1.62,ep/2+.033),(w,h,.066),WALNUT,BOIS,coupe=.012)
                    wall_art.bloc((u,1.62,ep/2+.073),(w*.76,h*.78,.024),INK,ÉTOFFE)
                    cadre(wall_art,u,1.62,ep/2+.091,w*.86,h*.88,.028,LIGHT,profondeur=.019)
                    rosette(wall_art,u,1.62,ep/2+.10,.13,tone=BRASS)


# Local native-compatible variant, derived from pinned charpente_logis.escalier.
def escalier_ouvert_surpassage(d, x0, x1, z, w, y, *, bas=0.0, n=None, ouvert=False, retour=-1, couleur=CHENE):
    """Monter de x0 à x1, trémie incluse. Retour de galerie au nord (-1), au sud (+1) ou aux deux côtés (0)."""
    if y <= bas or retour not in (-1, 0, 1, None):
        raise ValueError("Volée invalide")
    sens = 1 if x1 > x0 else -1
    t = abs(x1 - x0)
    h = y - bas
    if not n:
        n = round(h / 0.177)
    if t / n < 0.258 or h / n > 0.202 or w < 1.173:
        raise ValueError("Volée trop raide ou étroite")
    m = d.lot("Degres", "Charpente")
    d.rampe((x0, bas + 0.001, z), (x1, y + 0.001, z), w)
    with m.repere(x0, bas, z, 0 if sens > 0 else pi):
        pas = t / n
        for i in range(n):
            u = pas * (i + 0.5)
            v = (i + 1) * h / n
            lame(m, (u - 0.013, v - 0.03, 0.0), (pas + 0.028, 0.061, w - 0.017), couleur)
            m.bloc(
                (u - pas * 0.5 + 0.011, v - h / (2 * n) - 0.042, 0),
                (0.046, h / n - 0.021, w - 0.061),
                NOYER,
                BOIS,
            )
            m.bloc((u - pas * 0.5 - 0.027, v - 0.021, 0), (0.009, 0.021, w - 0.032), CIDRE, BOIS)
            for s in (-1, 1):
                m.disque(u - pas * 0.5 + 0.033, v - 0.097, s * (w * 0.5 - 0.024), 0.017, OR, LAITON, 8, 0.013)
        for s in (-1, 1):
            v = s * (w * 0.5 - 0.058)
            if not ouvert:
                m.face([(0, 0, v), (t, 0, v), (t, h, v)], BOIS_NOIR, BOIS)
                for i in range(1, n):
                    k = h * i / n
                    m.bloc(
                        ((i + 0.5) * pas, k * 0.476, v),
                        (pas - 0.006, k * 0.957, 0.046),
                        melange(NOYER, 1.0 + 0.093 * cos(i * 4.22)),
                        BOIS,
                    )
            for k, ep, c in [
                (-0.106, 0.198, NOYER),
                (0.132, 0.052, couleur),
                (0.944, 0.065, BRONZE),
                (1.021, 0.096, couleur),
            ]:
                m.poutre((0, k, v), (t, k + h, v), ep, c, BOIS if c != BRONZE else LAITON, ep * 0.97)
            for i in range(n + 1):
                k = i / n
                if i % 7 == 0 or i == n:
                    m.taille_douce((t * k, h * k + 0.509, v), (0.119, 1.228, 0.12), NOYER, BOIS)
                    m.boule((t * k, h * k + 1.141, v), (0.071, 0.083, 0.071), BRONZE, LAITON, 10, 5)
                else:
                    for j in (0, 0.5):
                        a = (i - 0.5 + j) / n
                        m.bloc((a * t, a * h + 0.578, v), (0.052, 0.798, 0.051), couleur, BOIS)
            d.bloc(
                ((x0 + x1) / 2, bas + (h + 1.14) * 0.5, z + sens * v), (t + 0.075, h + 1.122, 0.096), plan=False
            )
            if s * sens == retour or retour == 0:
                with m.repere(t * 0.5, h, v):
                    garde(m, t)
        # The upper open stair cannot terminate in a solid full-height
        # cross-support above the lower flight. Use a short cross beam in the
        # thickness of its landing, transferring force to lateral stringers.
        m.bloc((t - .05, h - .18, 0), (.101,.20,w), NOYER, BOIS)
        d.bloc((x1 - sens*.05, y-.18,z),(.101,.20,w),plan=False)
        # Le palier d'une mezzanine ouverte ne surplombe pas le pied de la volée.
        if retour is not None:
            with m.repere(0, h, 0, pi * 0.5):
                garde(m, w)
            d.bloc((x0, y + 0.524, z), (0.104, 1.051, w), plan=False)

def construire(blueprint_path=None):
    b=json.loads(Path(blueprint_path or Path(__file__).with_name('e00012_blueprint.json')).read_text(encoding='utf-8'));assert b['origin']==ORIGIN and b['status']=='blueprint_checked' and b['stairs']['topology']=='straight_x'
    d=Interieur(ENTRANCE,'Maison aux Rosettes','Porte de la Maison aux Rosettes',SEUIL,DEHORS,ambiance='auberge',recul=2.9)
    d.plan.update(court='Maison rosettes',largeur_entree=DOOR[0]*.5+.25,largeur_sortie=DOOR[0]*.5+.30,accueil=.92,portee=3.45,regard=-.045,superpose=True)
    d.plan['axe']=[[0.,0.],[0.,-.92],[2.603,-.92],[2.603,-5.875]]
    shell=tuple(b['shell']);midz=(shell[1]+shell[3])/2
    # The native roof can be above the interior ceiling; no exterior mass is altered.
    walls=[(0.,-.08,W-.16,math.pi),(0.,-D+.08,W-.16,0.),(-W/2+.08,midz,D-.16,-math.pi/2),(W/2-.08,midz,D-.16,math.pi/2)]
    sx=W/16.64;sy=HEIGHTS[1]/3.11;sz=D/10.24
    item_index=0
    for level,lev in enumerate(b['levels']):
        y=Y[level];height=HEIGHTS[level];rooms=lev['rooms']
        for key in walls:shell_wall(d,key,y,height,(sx,sy,sz))
        # Keep the contiguous entrance floor; upper storeys cut the corrected trémie.
        floor=[shell] if level==0 else split_rect(shell,STAIR)
        for i,r in enumerate(rooms):
            room=tuple(r['rect']);floor=[q for p in floor for q in split_rect(p,room)]
            tones=('955f40','a57850','846149','b1825b') if level else ('a76b43','b18453','916447','be945e')
            sol(d,*[room[j] for j in (0,2,1,3)],y=y,teintes=tones,mat=BOIS,module=(1.71,.19),joindre=.004)
            room_walls(d,r,y,height,shell)
            # Exposed, carved ceiling joists only over enclosed rooms and outside the stair void.
            poutres(d,room[0]+.10,room[2]-.10,room[1]+.10,room[3]-.10,y+height-.28,fermer=False,ton=OAK,portee=1.6,aisseliers=False)
            # L'ancienne solive du salon/bibliotheque/cabinet s'arretait a 100 mm du mur exterieur.
            # Ajouter les tenons de fixation derriere ses extremites et consoles, ne pas refaire les poutres.
            if abs(room[2]-shell[2])<.001:
                m=d.lot('Solives','Charpente'); zlo,zhi=room[1]+.10,room[3]-.10; t=zhi-zlo; n=max(1,round(t/1.6)); inner=W/2-.16
                for k in range(n):
                    zz=zlo+(k+.5)*t/n
                    for end,yy,dy,dz,tone in ((room[2]-.10,y+height-.28-.093,.16,.13,OAK),(room[2]-.10+.0225,y+height-.28-.179,.13,.16,NOYER)):
                        # 5 mm de recouvrement de chaque support; la face principale reste intacte.
                        # Decaler de 2 mm la surface arriere des deux tenons (console 7 mm,
                        # poutre 5 mm dans la pierre) : aucune face coplanaire dupliquée.
                        profondeur=.007 if dy<.15 else .005
                        m.bloc(((end-.005+inner+profondeur)/2,yy,zz),(inner+profondeur-end+.005,dy,dz),tone,BOIS)
            if level==0:label=['Cuisine et salle commune','Salon du foyer'][i]
            elif level==1:label=['Lingerie et rangements','Bibliothèque tranquille'][i]
            else:label=['Chambre aux rosettes','Cabinet d’écriture'][i]
            cx,cz=center(room);d.repere(label,cx,cz,y)
            for item in r['furniture']:
                item_index+=1;furniture(d,item,item_index,y)
            # Thin handwoven rug only over open central ground, avoiding any blocked furniture envelope.
            rug=d.lot(f'Tapis{level}{i}','Textiles');cloth(rug,cx,y+.016,cz,min(1.02,(room[2]-room[0])*.42),min(1.36,(room[3]-room[1])*.36),INK if i else OCHRE)
            # Light sources are attached above clear station centres.
            suspension(d,cx,cz,y+height-.69,y+height-.27,taille=.43 if i else .55,teinte='ffcf88',niveau=2.22 if i else 2.45,rayon=5.1,mouvement=.44)
            for station in r['stations']:
                u,v=station['point'];d.repere(station['kind'].replace('_',' ').capitalize(),u,v,y)
            # Camera strictly inside a reserved room aisle, target furniture on one side.
            target=r['furniture'][0]['position'] if r['furniture'] else [cx+1,0,cz]
            # View from a walking aisle near the open door, not a close-up at the middle.
            dp=r['door']['point'];vx,vz=cx,cz
            if r['door']['side']=='rear':vx,vz=dp[0],dp[1]+.53
            elif r['door']['side']=='west':vx,vz=dp[0]+.59,dp[1]
            elif r['door']['side']=='east':vx,vz=dp[0]-.55,dp[1]
            if level==1 and i==0:
                # Voir d'un même regard le meuble à rosettes et la baie.
                d.vue('piece_1_0',(-1.82,y+1.66,-3.18),(-2.87,y+1.35,-.73),74,niveau=level)
                continue
            d.vue(f'piece_{level}_{i}',(vx,y+1.66,vz),(cx*.48+target[0]*.52,y+1.28,cz*.25+target[2]*.75),74,niveau=level)
        for q in floor:
            if area(q)<.001:continue
            if level==0:sol(d,q[0],q[2],q[1],q[3],y=y,teintes=('7e7568','918679','b19d80','675e54'),mat=GRÈS,module=(.65,.43),joindre=.009)
            else:sol(d,q[0],q[2],q[1],q[3],y=y,teintes=('805338','976444','68472e','b17a4f'),mat=BOIS,module=(2.18,.24),joindre=.004)
        # One lantern each hall, high above the clear circulation rather than under a flight.
        # Au dernier niveau, prolonger seulement la tige et le capuchon metallique de 24 mm:
        # leur sommet atteint TOP-.195 (5 mm dans le plafond). Corps et lumiere inchangés.
        suspension(d,2.603,-3.3,y+height-.68,y+height-(.196 if level==2 else .22),taille=.44,teinte='ffdbab',niveau=1.76,rayon=4.8,mouvement=.37)
        d.repere('Palier' if level else 'Galerie centrale',2.603,-5.85,y)
    # Upper exposed rails only on long edges. Their collision is outside each run.
    for level in (1,2):
        y=Y[level]
        for z in (STAIR[1]-.055,STAIR[3]+.055):
            rail=d.lot(f'GardePalier{level}{int(z< -7)}','Charpente')
            with rail.repere((STAIR[0]+STAIR[2])/2,y,z):garde(rail,STAIR[2]-STAIR[0],barre=OAK)
            d.bloc(((STAIR[0]+STAIR[2])/2,y+.53,z),(STAIR[2]-STAIR[0],1.06,.105),plan=False)
        # Lower end at top level is a fall edge, close it (not an exit from the lower flight).
        if level==2:
            rail=d.lot('GardeSommetOuest','Charpente')
            with rail.repere(STAIR[0]-.055,y,STAIRCZ,math.pi/2):garde(rail,STAIRW,barre=OAK)
            d.bloc((STAIR[0]-.055,y+.53,STAIRCZ),(.105,1.06,STAIRW),plan=False)
    for level,n in enumerate((22,18)):
        (escalier if level==0 else escalier_ouvert_surpassage)(d,STAIR[0],STAIR[2],STAIRCZ,STAIRW,Y[level+1],bas=Y[level],n=n,ouvert=level>0,retour=None,couleur='946047')
    # Ceiling covers the full house; clear above second-floor stair arrival.
    d.lot('Plafond','Charpente').bloc((0,TOP-.10,midz),(W-.32,.20,D-.32),'70462d',BOIS)
    d.bloc((0,TOP-.10,midz),(W-.32,.20,D-.32),plan=False)
    d.vue('entree',(0,1.66,-.91),(1.30,1.52,-5.75),65)
    d.vue('escalier',(-5.17,1.66,-7.11),(-1.32,2.64,STAIRCZ),72)
    d.vue('palier2',(2.603,Y[2]+1.66,-5.86),(2.603,Y[2]+1.36,-1.7),65,niveau=2)
    # Parcours prospectif de 26 stations, trois niveaux et deux volees, retour au seuil.
    # Capsule statique .31 x 1.79, appui reel et pas .05: les quatre approches pied de volee restent a valider dans le jeu.
    d.plan["parcours"]=[[0, -0.92, 0.0], [-0.3, -5.4, 0.0], [-0.6, -5.55, 0.0], [-1.2, -5.55, 0.0], [-1.5, -5.25, 0.0], [-2.2274, -1.49, 0.0], [-2.0901, -2.4728, 0.0], [-2.46485, -2.68325, 0.0], [-2.8538, -3.868, 0.0], [-3.4323, -1.7768, 0.0], [-1.35, -5.4, 0.0], [-1.2, -5.55, 0.0], [2.603, -5.85, 0.0], [4.05, -5.55, 0.0], [4.35, -5.25, 0.0], [4.4515, -4.1742, 0.0], [4.47125, -2.68325, 0.0], [4.3007, -1.0875, 0.0], [4.35, -5.25, 0.0], [4.05, -5.55, 0.0], [-4.35, -6.15, 0.0], [-4.65, -6.45, 0.0], [-4.9499, -7.2011, 0.0], [-4.2499, -7.2011, 0], [1.4701, -7.2011, 3.881231597], [2.1701, -7.2011, 3.881231597], [2.603, -5.85, 3.881231597], [3.75, -5.55, 3.881231597], [4.05, -4.65, 3.881231597], [4.47125, -2.68325, 3.881231597], [4.5478, -1.1512, 3.881231597], [3.9, -5.4, 3.881231597], [3.6, -5.55, 3.881231597], [3.15, -5.55, 3.881231597], [-0.45, -1.95, 3.881231597], [-2.4709, -1.4312, 3.881231597], [-2.46485, -2.68325, 3.881231597], [-1.8963, -4.015, 3.881231597], [-2.9346, -4.384, 3.881231597], [-1.05, -1.95, 3.881231597], [-0.75, -1.8, 3.881231597], [-0.3, -2.1, 3.881231597], [-0.3, -5.4, 3.881231597], [-0.6, -5.55, 3.881231597], [-4.5, -6.15, 3.881231597], [-4.9499, -7.2011, 3.881231597], [-4.2499, -7.2011, 3.881231597], [1.4701, -7.2011, 7.11126378], [2.1701, -7.2011, 7.11126378], [2.603, -5.85, 7.11126378], [3.0, -3.3, 7.11126378], [3.45, -3.15, 7.11126378], [4.2498, -3.9236, 7.11126378], [5.0484, -3.932, 7.11126378], [4.47125, -2.68325, 7.11126378], [4.6044, -1.5694, 7.11126378], [3.6, -2.85, 7.11126378], [-0.6, -5.55, 7.11126378], [-2.1, -5.55, 7.11126378], [-2.4, -5.1, 7.11126378], [-1.5089, -1.3111, 7.11126378], [-1.8, -2.25, 7.11126378], [-2.46485, -2.68325, 7.11126378], [-2.9683, -2.6357, 7.11126378], [-3.0407, -3.7377, 7.11126378], [-2.0025, -4.193, 7.11126378], [-2.4, -5.25, 7.11126378], [-2.1, -5.55, 7.11126378], [1.65, -6.15, 7.11126378], [2.1, -6.9, 7.11126378], [2.1701, -7.2011, 7.11126378], [1.4701, -7.2011, 7.11126378], [-4.2499, -7.2011, 3.881231597], [-4.9499, -7.2011, 3.881231597], [-4.5, -6.15, 3.881231597], [-0.6, -5.55, 3.881231597], [-0.3, -5.4, 3.881231597], [-0.3, -2.1, 3.881231597], [-0.75, -1.8, 3.881231597], [-1.05, -1.95, 3.881231597], [-2.9346, -4.384, 3.881231597], [-1.8963, -4.015, 3.881231597], [-2.46485, -2.68325, 3.881231597], [-2.4709, -1.4312, 3.881231597], [-0.45, -1.95, 3.881231597], [3.15, -5.55, 3.881231597], [3.6, -5.55, 3.881231597], [3.9, -5.4, 3.881231597], [4.5478, -1.1512, 3.881231597], [4.47125, -2.68325, 3.881231597], [4.05, -4.65, 3.881231597], [3.75, -5.55, 3.881231597], [2.603, -5.85, 3.881231597], [2.1701, -7.2011, 3.881231597], [1.4701, -7.2011, 3.881231597], [-4.2499, -7.2011, 0], [-4.9499, -7.2011, 0.0], [-4.65, -6.45, 0.0], [-4.35, -6.15, 0.0], [4.05, -5.55, 0.0], [4.35, -5.25, 0.0], [4.3007, -1.0875, 0.0], [4.47125, -2.68325, 0.0], [4.4515, -4.1742, 0.0], [4.35, -5.25, 0.0], [4.05, -5.55, 0.0], [2.603, -5.85, 0.0], [-1.2, -5.55, 0.0], [-1.35, -5.4, 0.0], [-3.4323, -1.7768, 0.0], [-2.8538, -3.868, 0.0], [-2.46485, -2.68325, 0.0], [-2.0901, -2.4728, 0.0], [-2.2274, -1.49, 0.0], [-1.5, -5.25, 0.0], [-1.2, -5.55, 0.0], [-0.6, -5.55, 0.0], [-0.3, -5.4, 0.0], [0, -0.92, 0.0]]
    validate_native(d)
    return d
