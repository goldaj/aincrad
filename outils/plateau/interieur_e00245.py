"""E00245 - Maison des champignons de cueillette. Invention non canonique."""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau,hypot,sqrt,exp,atan2,isfinite
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE,ÉMAIL
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
from maillage import CUIVRE,melange,rgb
from profils import tour
from mathutils import Vector
from mathutils.bvhtree import BVHTree
CLE="e00245";SCENE="E00245";ID=100245
H=3.916239003;U=3.180857482;B=6.84;F=-7.80;R=-.19
SEUIL=(2291.791033936,1312.272806091);DEHORS=(-.567412685,.823433570)
NOYER="554c3c";BOISF="b2a183";BRUN="82715e";CUIR="906950";OR="bd9867";OMBRE="4c6455";LIN="d3c5a5";INDIGO="607478";CREME="e5d6b6";VERT="637c60";FERF="4b4945";NOIR=NOYER
MINI_CHAUX="cbb994";MINI_TUILE="9b5840";MINI_PIERRE="959088"
CONTACTS=[]
def pose_sur(m,x,y,z,a,f,args,appui,plafond=None):
    """Aligner la face du pied généré sur le haut mesuré du support.
    y est la pose ancienne, conservée pour chiffrer avant/après. La
    translation verticale ne modifie ni empreinte xz, ni normales, ni pose
    du meuble, ni collision. Un rayon haut trop serré échoue explicitement.
    """
    origine=m.base[2][1] if m.base else 0.
    appui+=origine
    if plafond is not None:plafond+=origine
    debut=len(m.sommets)
    with m.repere(x,y,z,a):f(m,*args)
    coords=m.sommets[debut:]
    assert coords,"objet vide"
    bas=min(q[2] for q in coords);haut=max(q[2] for q in coords)
    delta=appui-bas
    for i in range(debut,len(m.sommets)):
        q=m.sommets[i]
        m.sommets[i]=(q[0],q[1],q[2]+delta)
    nouveau=min(q[2] for q in m.sommets[debut:])
    nouveau_haut=max(q[2] for q in m.sommets[debut:])
    if abs(nouveau-appui)>1e-6:raise ValueError("appui")
    marge=plafond-nouveau_haut if plafond is not None else None
    if marge is not None and marge<.015:raise ValueError(f"{m.nom} {f.__name__} marge rayon {marge:.5f}")
    CONTACTS.append(dict(mesh=m.nom,objet=f.__name__,x=x,z=z,appui=appui,gap_avant=bas-appui,gap_apres=nouveau-appui,haut=nouveau_haut,jeu_superieur=marge))
def planche(m,centre,w,l,t=.08,c=BOISF):
    x,y,z=centre
    for j in range(5):
        zz=z+(j-2)*l/5
        m.taille_douce((x,y,zz),(w,t,l/5-.004),melange(c,.94+.08*sin(j*1.9)),BOIS,k=0,coupe=.012)
        for s in (-1,1):
            m.fut((x+s*(w*.42),y+t*.5-.004,zz),(x+s*(w*.42),y+t*.5+.002,zz),.014,.014,NOYER,BOIS,10)


ROUGE="9e5e47";POMME="b4ab92";ROUILLE="ae6f4a";FUMEE="726c88";IVOIRE="c4beaa";ENCRE="333f43";PIERRE="848576"

ACTOR_LOD=1.0
def ell(m,p,r,c,mat=BOIS,n=28,k=16,seed=0):
    """Ellipsoïde vrai, normales analytiques, variation de surface continue."""
    n=max(14,round(n*ACTOR_LOD));k=max(8,round(k*ACTOR_LOD))
    def pt(i,j):
        a=j*tau/n;b=pi*i/k
        return Vector((p[0]+r[0]*sin(b)*cos(a),p[1]+r[1]*cos(b),p[2]+r[2]*sin(b)*sin(a)))
    def face(ids):
        poly=[pt(*idx) for idx in ids]
        normal=[Vector(((v.x-p[0])/r[0]**2,(v.y-p[1])/r[1]**2,(v.z-p[2])/r[2]**2)).normalized() for v in poly]
        if (poly[1]-poly[0]).cross(poly[2]-poly[0]).dot(sum(normal,Vector()))<0:
            poly.reverse();normal.reverse();ids=tuple(reversed(ids))
        m.face(poly,c,mat,tons=[melange(c,.98+.018*sin(idx[0]*.91+seed)*cos(idx[1]*.83)) for idx in ids],normales=normal)
    for j in range(n):
        face(((0,j),(1,j),(1,j+1)))
        for i in range(1,k-1):face(((i,j),(i+1,j),(i+1,j+1),(i,j+1)))
        face(((k-1,j),(k,j),(k-1,j+1)))




from collections import Counter
def radial_cap(rx,rz,crown,*,rim=0.0,thickness=.015,flutes=20,flute_depth=.009,radial=80,rings=8,ripple=.015,splay=0.0):
    vals=(rx,rz,crown,rim,thickness,flute_depth,ripple,splay)
    if not all(type(v) in(float,int) and isfinite(v) and abs(v)<=100 for v in vals):raise ValueError("finite metric parameters")
    if min(rx,rz,crown,thickness)<=1e-5 or crown<=rim:raise ValueError("positive radii/crown/thickness and crown > rim")
    if not 0<=ripple<=.22 or not 0<=splay<=.40 or not 0<=flute_depth<=thickness:raise ValueError("limited modulation")
    if type(flutes) is not int or not 4<=flutes<=48:raise ValueError("flutes")
    if type(radial) is not int or not 16<=radial<=256 or radial<3*flutes:raise ValueError("radial resolution >= 3 per flute")
    if type(rings) is not int or not 3<=rings<=32:raise ValueError("rings")
    v=[];f=[];tags=[]
    def add(x):v.append(x);return len(v)-1
    def face(q,tag):f.append(q);tags.append(tag)
    def pt(r,a,top):
        shape=1+ripple*cos(7*a+.5)*r*r+splay*sin(a)
        x=rx*r*shape*cos(a);z=rz*r*shape*sin(a)
        y=rim+(crown-rim)*max(0,1-r**1.75)+ripple*crown*r*r*sin(5*a)
        if not top:y-=thickness*(.60+.40*(1-r))+flute_depth*sin(pi*r)**.5*(.5+.5*cos(flutes*a))**4
        return x,y,z
    grids=[]
    for top in (True,False):
        center=add(pt(0,0,top));cols=[]
        for i in range(1,rings+1):cols.append([add(pt(i/rings,j*tau/radial,top))for j in range(radial)])
        tag="top" if top else "underside"
        for j in range(radial):
            k=(j+1)%radial
            q=(center,cols[0][k],cols[0][j]);face(q if top else q[::-1],tag)
            for i in range(rings-1):
                a,b=cols[i],cols[i+1];q=(a[j],a[k],b[k],b[j]);face(q if top else q[::-1],tag)
        grids.append(cols)
    a,b=grids[0][-1],grids[1][-1]
    for j in range(radial):
        k=(j+1)%radial
        face((a[j],a[k],b[k],b[j]),"rim")
    # Verify consistently paired edges; reverse entire shell if volume negative.
    edge=Counter((a,b)for q in f for a,b in zip(q,q[1:]+q[:1]))
    if any(n!=1 or edge[b,a]!=1 for(a,b),n in edge.items()):raise ValueError("non-manifold winding")
    vol=0.
    for q in f:
        a=v[q[0]]
        for j in range(1,len(q)-1):
            b,c=v[q[j]],v[q[j+1]]
            vol+=(a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]))/6
    if vol<0:f=[q[::-1]for q in f];vol=-vol
    if vol<=0 or not isfinite(vol):raise ValueError("nonpositive volume")
    return v,f,tags


# Trois silhouettes fictives de champignons, sans conseil de culture/consommation.
# Ambiance de serre bois, ardoise et bacs; détail d'ombre sous les chapeaux.
SPEC=((.166,.149,.069,.235,0.0,0.085,"ad7950","d3b798","c6b28d"),
      (.202,.106,.052,.150,.29,.12,"77939a","bacbc4","bcbca7"),
      (.103,.109,.124,.248,.055,.10,"d1b281","e3d2a8","c9bf9f"))
MUSH_LOG=[]
def champignon(m,genre=0,scale=1.0,detail=True):
    rx,rz,crown,h,splay,ripple,cap_col,gill_col,stem_col=SPEC[genre%3]
    rx*=scale;rz*=scale;crown*=scale;h*=scale
    thick=.019*scale;flute=.011*scale
    # Fût réel, pied plus évasé, gorge variant selon silhouette.
    rstem=(.030 if genre==0 else .024 if genre==1 else .029)*scale
    profil_stem=[(0,rstem*.95),(.014*scale,rstem*1.11),(h*.17,rstem*1.05),(h*.44,rstem*.71),(h*.72,rstem*.79),(h-.006*scale,rstem*.96),(h+.007*scale,rstem*.9)]
    tour(m,(0,0,0),profil_stem,stem_col,GRÈS,26 if detail else 16,boucher=True,nuance=.048)
    if detail:
        # Fines stries longitudinales qui épousent le profil porteur, non
        # cylindres isolés. Leurs bases pénètrent le fût de moins d'1 mm.
        for j in range(7):
            a=j*tau/7+.08*sin(j)
            points=[]
            for y,r in profil_stem[1:-1]:
                rr=r-.0004*scale;aa=a+.055*sin(y/h*pi)
                points.append((rr*cos(aa),y,rr*sin(aa)))
            m.courbe(points,.0017*scale,melange(stem_col,.91+.045*sin(j)),GRÈS,7,lisser=True)
    n=72 if detail else 40;nr=8 if detail else 5;fl=24 if detail else 12
    verts,faces,tags=radial_cap(rx,rz,crown,rim=0,thickness=thick,flutes=fl,flute_depth=flute,radial=n,rings=nr,ripple=ripple,splay=splay)
    # Déplacement du chapeau afin que son dessous central joigne le fût.
    off=h-crown+thick
    # Vrai contour modelé, lissage des peaux par normales géométriques sommées.
    norms=[Vector((0,0,0))for q in verts]
    for face in faces:
        a,b,c=(Vector(verts[i])for i in face[:3]);norm=(b-a).cross(c-a)
        if len(face)==4:
            d=Vector(verts[face[3]]);norm+=(c-a).cross(d-a)
        for i in face:norms[i]+=norm
    norms=[q.normalized()if q.length>1e-10 else Vector((0,1,0))for q in norms]
    colors=[]
    with m.repere(0,off,0,0):
        for face,tag in zip(faces,tags):
            q=[verts[i]for i in face]
            color=cap_col if tag=="top" else gill_col
            tons=[]
            for x,y,z in q:
                r=min(1.,hypot(x/rx,z/rz));ang=atan2(z,x)
                # Variations de ton organiques à petite échelle, non anneaux
                # répétés ; chapeau ambre, ardoise ou crème selon silhouette.
                if tag=="top":fac=.96+.045*sin(ang*7+3*r)*sin(9*r+.3*genre)+.035*cos(ang*3+13*r)
                elif tag=="underside":fac=.93+.045*cos(fl*ang)*(1-r)+.045*r
                else:fac=.91+.06*sin(5*ang+r)
                tons.append(melange(color,fac))
            m.face(q,tons[0],GRÈS,tons=tons,normales=[norms[i]for i in face])
        # Veines courtes et minuscules taches en relief tangent au vrai profil.
        if detail:
            for j in range(9):
                a=j*2.399963;r=.24+.60*((j*7)%9)/9
                shape=1+ripple*cos(7*a+.5)*r*r+splay*sin(a)
                x=rx*r*shape*cos(a);z=rz*r*shape*sin(a)
                y=(crown)*max(0,1-r**1.75)+ripple*crown*r*r*sin(5*a)
                # Petites ponctuations quasi affleurantes, forme aplatie.
                ell(m,(x,y-.001*scale,z),(.0045*scale,.0032*scale,.0052*scale),melange(cap_col,.77+.11*sin(j)),GRÈS,n=14,k=8,seed=j)
    MUSH_LOG.append({"genre":genre,"scale":scale,"detail":detail,"cap_vertices":len(verts),"cap_faces":len(faces),"join_y":h})

def cap_lamelles(m,genre=1,scale=.89):
    """Cap retourné dans son berceau de présentation, dessous visible."""
    rx,rz,crown,h,splay,ripple,cap_col,gill_col,stem_col=SPEC[genre]
    rx*=scale;rz*=scale;crown*=scale;thick=.019*scale
    v,f,t=radial_cap(rx,rz,crown,thickness=thick,flutes=24,flute_depth=.011*scale,radial=72,rings=8,ripple=ripple,splay=splay)
    # Berceau textile ajusté, base plane. Le sommet du chapeau retourné
    # touche son centre : la lèvre irrégulière reste visible au-dessus.
    m.taille_douce((0,.026,0),(.44,.052,.29),BRUN,BOIS,k=0,coupe=.035)
    ell(m,(0,.075,0),(.195,.034,.113),LIN,ÉTOFFE,n=34,k=16)
    ybase=.109+max(q[1]for q in v)
    # Trois appuis rembourrés sur le berceau : contact avec la surface
    # supérieure retournée à r=.52, pas un unique point instable.
    for j in range(3):
        a=j*tau/3+.21;r=.52
        shape=1+ripple*cos(7*a+.5)*r*r+splay*sin(a)
        x=rx*r*shape*cos(a);z=-rz*r*shape*sin(a)
        top=ybase-(crown*(1-r**1.75)+ripple*crown*r*r*sin(5*a))
        m.taille_douce((x,top-.021,z),(.054,.044,.048),LIN,ÉTOFFE,k=0,coupe=.013)
    v=[(x,ybase-y,-z)for x,y,z in v]
    norms=[Vector((0,0,0))for q in v]
    for face in f:
        a,b,c=(Vector(v[i])for i in face[:3]);norm=(b-a).cross(c-a)
        if len(face)==4:norm+=(c-a).cross(Vector(v[face[3]])-a)
        for i in face:norms[i]+=norm
    for face,tag in zip(f,t):
        col=cap_col if tag=="top" else gill_col
        m.face([v[i]for i in face],col,GRÈS,normales=[norms[i].normalized()for i in face])
    MUSH_LOG.append({"genre":genre,"scale":scale,"detail":True,"sample":"inverted","cap_vertices":len(v),"cap_faces":len(f)})
def coupe(m,genre=0):
    # Témoin de forme en coupe, modèle non destiné à être consommé : profil
    # réel du chapeau visible, veines radiales sur la surface concave.
    champignon(m,genre,.78,True)

def bac_sol(m,w,l,h=.31,ton=BRUN):
    # Plateau de cueillette décoratif, lattes et cadres biseautés, terre
    # stylisée humide avec relief discret. Pas de procédure de culture.
    m.taille_douce((0,.052,0),(w,.104,l),NOYER,BOIS,k=0,coupe=.022)
    for x in (-w*.5+.04,w*.5-.04):
        m.taille_douce((x,h*.5,0),(.080,h,l),ton,BOIS,k=2,coupe=.014)
    for z in (-l*.5+.04,l*.5-.04):
        m.taille_douce((0,h*.5,z),(w-.15,h,.08),ton,BOIS,k=0,coupe=.014)
    for x in (-w*.39,w*.39):
        for z in (-l*.5+.085,l*.5-.085):
            m.taille_douce((x,h*.5,z),(.095,h+.025,.065),NOYER,BOIS,k=1,coupe=.013)
    # Substrat sculpté sombre, de relief millimétrique (plancher d'appui
    # y inchangé, implantation des pieds volontairement enfoncée de 0..8mm).
    # La première itération avait une surface lisse comme un plateau vide.
    y=h-.055;ww,ll=w-.19,l-.19
    m.bloc((0,y-.046,0),(ww,.090,ll),"594737",GRÈS)
    nx,nz=24,14
    def soil(i,j):
        x=(i/nx-.5)*ww;z=(j/nz-.5)*ll;v=.004+.003*sin(i*1.7+j*.93)+.002*cos(i*2.31-j*1.27)
        return x,y+max(0.,v),z
    def sol_normal(i,j):
        dx=Vector(soil(min(nx,i+1),j))-Vector(soil(max(0,i-1),j))
        dz=Vector(soil(i,min(nz,j+1)))-Vector(soil(i,max(0,j-1)))
        return dz.cross(dx).normalized()
    def sol_color(i,j):
        return melange("65513e",.94+.045*sin(i*.77+j*.91)+.025*cos(i*1.53-j*.81))
    for i in range(nx):
        for j in range(nz):
            for ids in (((i,j),(i,j+1),(i+1,j+1)),((i,j),(i+1,j+1),(i+1,j))):
                p=[soil(*q)for q in ids];c=[sol_color(*q)for q in ids]
                m.face(p,c[0],GRÈS,tons=c,normales=[sol_normal(*q)for q in ids])
    for j in range(32):
        x=ww*.46*sin(j*2.399963);z=ll*.46*cos(j*2.399963*1.17)
        if abs(x)<.30 and abs(z)<.20:continue
        # petits copeaux aux proportions différentes, pas de gros galets.
        m.taille_douce((x,y+.006,z),(.026+.017*sin(j*.7),.014,.019+.009*cos(j)),melange("78634c",.92+.10*sin(j)),BOIS,k=0,coupe=.004)
    return y

def racine_pose(m,genre,x,z,fac,detail,y):
    # Implantation à hauteur de substrat, pied mesuré au lieu de poser
    # arbitrairement en hauteur. Les mottes ne traversent pas les chapeaux.
    pose_sur(m,x,y,z,.18*sin(genre+x+z),champignon,(genre,fac,detail),y)

def groupe_bac(m,genre=0,detail=False,w=1.30,l=.72):
    y=bac_sol(m,w,l,.31)
    poses=((-w*.23,-.08,1.02),(.06,.12,.77),(w*.24,-.11,.88))
    for j,(x,z,sc)in enumerate(poses):
        racine_pose(m,genre,x,z,sc,detail,y)
    # Un petit exemplaire en coin et une étiquette à tige plantée (sans texte).
    racine_pose(m,genre,w*.33,.18,.39,False,y)
    xx=-w*.34;zz=l*.31
    m.poutre((xx,y-.04,zz),(xx,y+.24,zz),.027,NOYER,BOIS)
    m.taille_douce((xx,y+.225,zz+.018),(.16,.10,.03),LIN,BOIS,k=0,coupe=.014)
    m.courbe([(xx-.050*cos(j*pi/16),y+.232+.029*sin(j*pi/16),zz+.036)for j in range(17)],.0035,OMBRE,BOIS,7,lisser=True)
    m.poutre((xx,y+.194,zz+.036),(xx,y+.232,zz+.036),.006,OMBRE,BOIS)

def table_boisee(m,w,l,h,ton=BOISF):
    for x in (-w*.43,w*.43):
        for z in (-l*.37,l*.37):
            m.taille_douce((x,h*.43,z),(.17,h*.83,.17),NOYER,BOIS,k=1,coupe=.029)
            m.taille_douce((x,.065,z),(.21,.13,.21),BRUN,BOIS,k=1,coupe=.018)
        m.poutre((x,.25,-l*.37),(x,.25,l*.37),.10,BRUN,BOIS)
    m.poutre((-w*.43,.24,0),(w*.43,.24,0),.115,NOYER,BOIS)
    planche(m,(0,h-.06,0),w,l,.12,ton)

def table_cueillette(m):
    # Trois exemplaires de référence en bacs différents, chapeaux dissemblables.
    table_boisee(m,3.54,1.50,1.02)
    for j,x in enumerate((-1.15,0,1.15)):
        pose_sur(m,x,1.02,.04,.05*(j-1),groupe_bac,(j,True,1.08,.88),1.02)
    for j,x in enumerate((-1.14,0,1.14)):
        m.taille_douce((x,.72,.707),(1.02,.29,.075),OMBRE,BOIS,k=0,coupe=.025)
        m.courbe([(x-.12,.72,.76),(x-.07,.66,.80),(x+.07,.66,.80),(x+.12,.72,.76)],.018,OR,LAITON,10,lisser=True)
    # Traces d'usure de bois localisées : rayures fines en bordure, pas de
    # couleur globale répétée sur chaque meuble.
    for i in range(12):
        x=-1.52+i*.27;m.courbe([(x,1.023,-.63),(x+.055,1.024,-.60),(x+.11,1.023,-.565)],.0024,melange(BOISF,.73),BOIS,6,lisser=True)

def etagere_bacs(m):
    w=3.12;l=.86
    for x in (-w*.47,w*.47):
        for z in (-l*.38,l*.38):
            m.taille_douce((x,1.11,z),(.14,2.22,.14),NOYER,BOIS,k=1,coupe=.025)
            m.taille_douce((x,.06,z),(.19,.12,.19),BRUN,BOIS,k=1,coupe=.017)
    for y in (.22,.94,1.67):
        planche(m,(0,y,0),w,l,.09,BOISF)
    for row,y in enumerate((.265,.985,1.715)):
        for i,x in enumerate((-.78,.78)):
            pose_sur(m,x,y,.01,.015*(i*2-1),groupe_bac,((row+i)%3,False,1.38,.69),y, (y+.66 if row<2 else None))
    for x in (-w*.45,w*.45):
        m.poutre((x,.23,-l*.41),(x,2.17,-l*.41),.09,BRUN,BOIS)
    # Barrages de tablette vissés au bois, pas d'obstacle devant chapeaux.
    for y in (.17,.89,1.62):
        m.taille_douce((0,y,.443),(3.10,.10,.058),OMBRE,BOIS,k=0,coupe=.013)

def panier(m,r=.29,h=.23,ton="b29c71",detail=True):
    # Panier tressé réel : douelles souples, enroulements et anse épaissie.
    for j in range(22):
        a=j*tau/22;x=r*cos(a);z=r*sin(a)
        pts=[(.70*x,0,.70*z),(.88*x,h*.42,.88*z),(x,h,z)]
        m.courbe(pts,.012,melange(ton,.9+.14*((j%3)/2)),BOIS,8,lisser=True)
    nn=88 if detail else 66
    for i in range(8):
        t=i/7;rad=r*(.70+.30*t)
        pts=[(rad*cos(a),(h*t)+.004*cos(22*a+i*pi),rad*sin(a))for a in [j*tau/nn for j in range(nn+1)]]
        m.courbe(pts,.012,melange(ton,.95+.05*sin(i*1.7)),BOIS,8 if detail else 6,cap=False,lisser=True)
    tour(m,(0,0,0),[(0,r*.68),(.016,r*.72),(.025,r*.68)],ton,BOIS,36,boucher=True)
    m.courbe([(r*cos(pi-i*pi/32),h+r*.91*sin(pi-i*pi/32),0)for i in range(33)],.022,ton,BOIS,12,lisser=True)

def plan_sortie(m):
    table_boisee(m,3.15,1.48,.96,BRUN)
    # Paniers vides et lot récolté de trois morphologies; bacs de tri distincts.
    pose_sur(m,-.92,.96,-.04,.18,panier,(.32,.24,"b29b6f"),.96)
    y=.96
    # Plateau bas porte-produit, chapeaux à petite taille et formes distinctes.
    m.taille_douce((.72,y+.052,0),(1.41,.104,1.02),NOYER,BOIS,k=0,coupe=.032)
    m.taille_douce((.72,y+.105,0),(1.31,.026,.92),LIN,ÉTOFFE,k=0,coupe=.016)
    for i,(x,z,genre)in enumerate(((.30,-.19,0),(1.06,-.16,2))):
        pose_sur(m,x,y+.118,z,.3*i,champignon,(genre,.86,True),y+.118)
    pose_sur(m,.70,y+.118,.19,.12,cap_lamelles,(1,.89),y+.118)
    # Couteau de cuisine décoratif non fonctionnel remplacé par spatule bois,
    # pince à ramasser et pinceau de nettoyage de texture.
    m.poutre((-.17,.97,.45),(.19,.97,.55),.026,BRUN,BOIS)
    ell(m,(.27,.978,.56),(.10,.024,.044),BOISF,BOIS,n=20,k=12)
    m.taille_douce((0,.31,0),(2.84,.085,.88),BOISF,BOIS,k=0,coupe=.018)
    for x in (-.81,.81):
        pose_sur(m,x,.3525,.0,.08,panier,(.28,.21,"b29b6f",False),.3525,.90)

def coffre_substrat(m):
    for x in (-1.30,1.30):
        for z in (-.29,.29):
            m.taille_douce((x,.10,z),(.14,.20,.14),NOYER,BOIS,k=1,coupe=.021)
    for j,x in enumerate((-.86,0,.86)):
        m.taille_douce((x,.46,0),(.80,.65,.76),BRUN,BOIS,k=0,coupe=.039)
        for z in (-.38,.38):
            m.bloc((x,.45,z),(.66,.56,.035),OMBRE,BOIS)
        m.taille_douce((x,.84,0),(.84,.15,.80),BOISF,BOIS,k=0,coupe=.028)
        m.courbe([(x-.18,.48,.42),(x-.10,.37,.45),(x+.10,.37,.45),(x+.18,.48,.42)],.019,OR,LAITON,10,lisser=True)
        for i in range(4):m.poutre((x-.30,.25+i*.12,.409),(x+.30,.25+i*.12,.409),.012,BRUN,BOIS)
    # Pots de service creux et linges sur supports horizontaux.
    for x in (-.86,.86):
        pose_sur(m,x,.915,.0,.0,panier,(.24,.19,"ae9b77",False),.915)
    for i in range(3):
        m.taille_douce((0,.94+i*.038,.02),(.63,.043,.48),LIN if i%2==0 else VERT,ÉTOFFE,k=0,coupe=.019)
        m.poutre((-.28,.95+i*.038,.265),(.28,.95+i*.038,.265),.004,OMBRE,ÉTOFFE)


def lampe(m):
    # Laiton patiné, diffuseur en verre opaque/fictif avec nervures de support.
    tour(m,(0,0,0),[(0,.11),(.025,.134),(.055,.122),(.13,.062),(.24,.047),(.26,.088)],OR,LAITON,34,boucher=True,nuance=.025)
    tour(m,(0,.26,0),[(0,.14),(.026,.154),(.17,.115),(.23,.075),(.24,.077),(.24,.064),(.22,.067),(.16,.104),(.02,.139)],"b9c9b5",VITRE,38)
    for i in range(6):
        a=i*tau/6
        m.courbe([(.141*cos(a),.28,.141*sin(a)),(.118*cos(a),.43,.118*sin(a)),(.075*cos(a),.495,.075*sin(a))],.006,OR,LAITON,9,lisser=True)
    cercle(m,(0,.495,0),(1,0,0),(0,0,1),.077,.007,OR,LAITON,40)

def lit_cueilleur(m):
    # Couchage double en bois clair brun, panneau feuillage géométrique
    # fictif. Assemblage visible et textile drapé avec ourlet.
    for x in (-.90,.90):
        for z in (-1.04,1.04):
            m.taille_douce((x,.28,z),(.15,.56,.15),NOYER,BOIS,k=1,coupe=.020)
            m.taille_douce((x,.59,z),(.17,.12,.17),BRUN,BOIS,k=1,coupe=.026)
            m.boule((x,.69,z),(.08,.07,.08),BOISF,BOIS,18,12)
    m.taille_douce((0,.43,0),(1.98,.25,2.27),BRUN,BOIS,k=0,coupe=.027)
    m.taille_douce((0,.61,0),(1.86,.24,2.16),CREME,ÉTOFFE,k=0,coupe=.057)
    m.taille_douce((0,.99,-1.06),(1.87,.71,.13),NOYER,BOIS,k=0,coupe=.035)
    for i,x in enumerate((-.58,0,.58)):
        m.taille_douce((x,1.01,-.986),(.51,.52,.034),OMBRE,BOIS,k=1,coupe=.022)
        pts=[(x, .86+j*.035,-.958)for j in range(10)]
        m.courbe(pts,.008,OR,BOIS,8,lisser=True)
        for k in (-1,1):
            m.courbe([(x,1.01,-.957),(x+k*.095,1.07,-.957),(x+k*.16,1.16,-.957)],.011,OR,BOIS,8,lisser=True)
    m.courbe([(-.90,1.32,-1.06),(-.56,1.40,-1.06),(0,1.48,-1.06),(.56,1.40,-1.06),(.90,1.32,-1.06)],.056,BOISF,BOIS,12,lisser=True)
    # Couverture en laine fermée : gonflant sur matelas, chant de 8 mm. Le matelas atteint
    # y=.730, x=+/-0.93, z=+/-1.08 ; ajouter lignes exactement à ses bords
    # afin que l'interpolation du drapé ne traverse jamais sa surface.
    nx,nz=32,30
    xs=sorted(set((i/nx-.5)*1.99 for i in range(nx+1))|{-.93,.93})
    zs=sorted(set(-.30+j/nz*1.41 for j in range(nz+1))|{1.08})
    def p(i,j,under=False):
        x=xs[i];z=zs[j]
        u=(x/.1+9.95)*nx/19.9;v=(z+.30)*nz/1.41
        # 0.749m minimum en tout point du plateau avant épaisseur.
        base=.761+.012*sin(u*.91+v*.24)*sin(pi*v/nz)
        side=max(0,(abs(x)-.93)/.065);foot=max(0,(z-1.08)/.03)
        # Le drapé ne commence qu'après les limites effectives. Max au coin
        # au lieu de sommer deux chutes, pour ne pas traverser le cadre.
        drape=max(side,foot)
        y=base-.105*drape**1.4
        # Dessous en appui sur mattress top (1 mm de contact voulu),
        # puis fondu vers 8 mm seulement une fois hors de son bord.
        if under:y-=.008+(base-.008-.729)*(1-min(1,drape))
        return x,y,z
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            col=VERT if ((i+2*j)//7)%3 else OMBRE
            if (i<2 or i>=len(xs)-3 or j>=len(zs)-3):col=LIN
            col=melange(col,.96+.04*sin(i*.31+j*.40))
            m.face([p(i,j),p(i,j+1),p(i+1,j+1),p(i+1,j)],col,ÉTOFFE)
            m.face([p(i,j,True),p(i+1,j,True),p(i+1,j+1,True),p(i,j+1,True)],melange(col,.91),ÉTOFFE)
    # Chant fermé, bord surpiqué aux deux longs côtés et au pied.
    edges=[[(0,j) for j in range(len(zs)-1,-1,-1)],[(i,0) for i in range(len(xs))],[(len(xs)-1,j) for j in range(len(zs))],[(i,len(zs)-1) for i in range(len(xs)-1,-1,-1)]]
    for edge in edges:
        for a,b in zip(edge,edge[1:]):m.face([p(*b),p(*b,True),p(*a,True),p(*a)],LIN,ÉTOFFE)
    for i in (0,len(xs)-1):m.courbe([p(i,j) for j in range(len(zs))],.007,LIN,ÉTOFFE,8,lisser=True)
    m.courbe([p(i,len(zs)-1) for i in range(len(xs))],.007,LIN,ÉTOFFE,8,lisser=True)
    for x in (-.45,.45):
        ell(m,(x,.78,-.67),(.39,.115,.26),CREME,ÉTOFFE,n=32,k=18)
    # Coussin rectangulaire moelleux plus petit, au pied latéral.
    ell(m,(.59,.78,.62),(.20,.07,.14),LIN,ÉTOFFE,n=28,k=16)

def chevet(m):
    table_boisee(m,.92,.78,.72,BRUN)
    m.taille_douce((0,.53,.352),(.80,.26,.08),OMBRE,BOIS,k=0,coupe=.021)
    m.courbe([(-.10,.53,.4),(-.059,.49,.43),(.059,.49,.43),(.10,.53,.4)],.014,OR,LAITON,10,lisser=True)
    pose_sur(m,-.18,.72,-.03,0,lampe,(),.72)
    # Carnet à couverture souple et feuille ouverte gravée stylisée.
    m.taille_douce((.19,.736,.06),(.33,.032,.42),OMBRE,BOIS,k=0,coupe=.007)
    for j in range(3):m.taille_douce((.19,.759+j*.004,.06),(.31,.004,.39),LIN,ÉTOFFE,k=0,coupe=.0018)
    for i in range(6):m.poutre((.07,.774,-.06+i*.038),(.26,.774,-.06+i*.038),.0026,BRUN,ÉTOFFE)

def bol(m,r=.14,h=.077,ton=CREME):
    tour(m,(0,0,0),[(0,r*.44),(.014,r*.61),(h*.45,r*.87),(h,r),(h+.009,r*.94),(h-.006,r*.83),(.023,r*.57),(.015,.006)],ton,GRÈS,38,boucher=True,nuance=.033)

def cruche(m):
    tour(m,(0,0,0),[(0,.11),(.021,.116),(.11,.166),(.19,.168),(.26,.129),(.31,.08),(.355,.078),(.363,.09),(.37,.08),(.365,.065),(.33,.062),(.21,.105),(.025,.008)],"919783",ÉMAIL,44,boucher=True,nuance=.046)
    m.courbe([(.133,.27,0),(.22,.28,0),(.248,.19,0),(.169,.10,0)],.025,"919783",ÉMAIL,12,lisser=True)

def linge_cueilleur_plie(m,x,y,z,w,l,ton):
    """Linge réellement replié à trois couches, bord arrondi et ourlets
    fins. La couche supérieure a la tessellation la plus détaillée."""
    for k in range(3):
        n,jj=(12,12) if k<2 else (22,20)
        wx=w*(1-.055*k);lz=l*(1-.035*k);xc=x+.012*k;zc=z-.010*k
        def p(i,j):
            u=i/n;v=j/jj
            xx=xc+wx*(u-.5)+.004*sin(9*v+k)*sin(pi*u)
            zz=zc+lz*(v-.5)+.004*sin(7*u+k)*sin(pi*v)
            yy=y+.026+.025*k+.006*sin(4*pi*u+.30*sin(pi*v)+k)*sin(pi*u)*sin(pi*v)
            yy+=.005*max(0.,1-v/.15)**2
            return xx,yy,zz
        col=melange(ton,1-.08*k)
        for i in range(n):
            for j in range(jj):m.face([p(i,j),p(i,j+1),p(i+1,j+1),p(i+1,j)],col,ÉTOFFE)
        bord=[(i,0)for i in range(n+1)]+[(n,j)for j in range(1,jj+1)]+[(i,jj)for i in range(n-1,-1,-1)]+[(0,j)for j in range(jj-1,0,-1)]
        for idx,a in enumerate(bord):
            b=bord[(idx+1)%len(bord)];aa,bb=p(*a),p(*b)
            m.face([aa,bb,(bb[0],bb[1]-.026,bb[2]),(aa[0],aa[1]-.026,aa[2])],melange(ton,.85-.05*k),ÉTOFFE)
        m.courbe([(p(i,jj)[0],p(i,jj)[1]+.002,p(i,jj)[2]-.004-.0015*sin(i*.7))for i in range(n+1)],
                 .0035,OMBRE if k==1 else melange(ton,.65),ÉTOFFE,6,lisser=True)


def rouleau_linge_panier(m,x,y,z,l,r,ton):
    # Linge privé en vrai rouleau spiralé ouvert, ancré au fond du panier.
    N=96;A=tau*2.25
    def p(i,v,thick=0):
        t=A*i/N;rad=r*(.16+.84*i/N)+thick
        return (x+rad*cos(t+pi),y+r+rad*sin(t+pi),z+v*l*.5)
    for i in range(N):
        m.face([p(i,-1),p(i+1,-1),p(i+1,1),p(i,1)],ton,ÉTOFFE)
        for side in (-1,1):
            q=[p(i,side),p(i,side,-.004),p(i+1,side,-.004),p(i+1,side)]
            m.face(q if side==1 else q[::-1],melange(ton,.80),ÉTOFFE)
    for side in (-1,1):m.courbe([p(i,side,.001)for i in range(N+1)],.0026,melange(ton,.70),ÉTOFFE,6,lisser=True)


def oiseau_souvenir(m,x,y,z):
    # Petit oiseau sculpté sur socle, objet personnel plutôt qu'échantillon.
    m.taille_douce((x,y+.010,z),(.120,.020,.11),NOYER,BOIS,k=0,coupe=.008)
    for u in (-.023,.023):
        m.fut((x+u,y+.020,z),(x+u,y+.045,z),.010,.009,OR,LAITON,14)
    ell(m,(x,y+.079,z),(.045,.044,.058),BOISF,BOIS,n=20,k=14,seed=3)
    ell(m,(x,y+.120,z+.036),(.031,.029,.031),BOISF,BOIS,n=20,k=14,seed=7)
    for side in (-1,1):ell(m,(x+side*.026,y+.083,z-.009),(.022,.031,.042),OMBRE,BOIS,n=18,k=10,seed=side)
    m.fut((x,y+.120,z+.061),(x,y+.119,z+.087),.014,.003,OR,LAITON,12)
    m.courbe([(x,y+.070,z-.035),(x,y+.095,z-.070),(x,y+.100,z-.086)],.014,NOYER,BOIS,10,lisser=True)
    for side in (-1,1):ell(m,(x+side*.026,y+.128,z+.049),(.005,.005,.005),NOYER,BOIS,n=14,k=8)


def portion_cuite(m,x,z,s):
    # Surface de bouillon et morceaux visibles sous la lèvre du bol.
    m.fut((x,.933,z),(x,.950,z),.071,.081,"9a764c" if s==0 else "ac9269",GRÈS,38)
    for i,c in enumerate(("ad9b77","98724d","cfaa70","7c8b55","b08154")):
        a=i*tau/5+.33;rx=.044*cos(a);rz=.038*sin(a)
        ell(m,(x+rx,.952+.004*sin(i),z+rz),(.017+.004*(i%2),.010,.016),c,BOIS,n=16,k=10,seed=i)
    # Petites herbes déposées, pas de réutilisation des modèles chapeau.
    for i in range(3):
        a=i*tau/3+.12
        u=x+.024*cos(a);v=z+.025*sin(a)
        m.poutre((u,.962,v),(u+.018*cos(a+.6),.961,v+.016*sin(a+.6)),.004,VERT,BOIS)


def pain_coupe(m,x,z,s):
    # 2 morceaux coupés avec croûte et mie, sur une courte planche.
    m.taille_douce((x,.917,z),(.17,.014,.15),NOYER,BOIS,k=0,coupe=.009)
    m.taille_douce((x-.042,.949,z-.014),(.078,.050,.105),"a77a44",BOIS,k=1,coupe=.019)
    m.taille_douce((x+.042,.938,z+.017),(.063,.028,.091),"c19759",BOIS,k=1,coupe=.013)
    m.taille_douce((x+.042,.954,z+.017),(.052,.006,.078),"e0c392",BOIS,k=0,coupe=.009)
    for j in (-1,1):
        m.poutre((x-.05,.974,z-.014+j*.022),(x-.014,.974,z-.019+j*.022),.004,"d4ad71",BOIS)


def repas(m):
    table_boisee(m,1.88,1.22,.91,BOISF)
    for x in (-.51,.51):
        z=.89 if x<0 else -.89
        for dx in (-.22,.22):
            for dz in (-.19,.19):
                m.taille_douce((x+dx,.23,z+dz),(.068,.46,.068),BRUN,BOIS,k=1,coupe=.012)
        m.taille_douce((x,.485,z),(.54,.075,.45),BOISF,BOIS,k=0,coupe=.035)
        m.taille_douce((x,.54,z),(.49,.08,.42),VERT,ÉTOFFE,k=0,coupe=.035)
        s=1 if z>0 else -1
        for dx in (-.22,.22):
            m.poutre((x+dx,.44,z+s*.20),(x+dx,1.04,z+s*.23),.071,BRUN,BOIS)
        m.taille_douce((x,.94,z+s*.235),(.48,.16,.07),BOISF,BOIS,k=0,coupe=.022)
    for s,x in enumerate((-.46,.46)):
        z=.26 if x<0 else -.26
        pose_sur(m,x,.91,z,0,bol,(.14,.074,"a7b5a2" if s else CREME),.91)
        portion_cuite(m,x,z,s)
        pain_coupe(m,x,z+(.18 if x<0 else -.18),s)
        m.poutre((x+.18,.921,z-.08),(x+.18,.921,z+.10),.011,BRUN,BOIS)
        ell(m,(x+.18,.925,z+.125),(.026,.009,.038),BOISF,BOIS,n=20,k=12)
    pose_sur(m,0,.91,.01,.40,cruche,(),.91)
    # Linge de table plié asymétrique et bord cousu.
    m.taille_douce((.67,.931,.40),(.36,.042,.28),LIN,ÉTOFFE,k=0,coupe=.013)
    m.poutre((.51,.953,.54),(.83,.953,.54),.004,OMBRE,ÉTOFFE)

def coffre_prive(m):
    for x in (-.68,.68):
        for z in (-.31,.31):
            m.taille_douce((x,.09,z),(.14,.18,.14),NOYER,BOIS,k=1,coupe=.025)
    m.taille_douce((0,.39,0),(1.55,.61,.83),BRUN,BOIS,k=0,coupe=.042)
    m.taille_douce((0,.76,0),(1.59,.17,.88),BOISF,BOIS,k=0,coupe=.039)
    for x in (-.50,.50):
        m.taille_douce((x,.43,.423),(.36,.43,.045),OMBRE,BOIS,k=0,coupe=.022)
        m.face([(x-.12,.43,.45),(x,.57,.45),(x+.12,.43,.45),(x,.29,.45)],OR,BOIS)
    m.courbe([(-.18,.43,.458),(-.1,.35,.49),(.1,.35,.49),(.18,.43,.458)],.023,OR,LAITON,10,lisser=True)
    linge_cueilleur_plie(m,-.37,.845,.02,.58,.43,LIN)
    # Même panier et même enveloppe physique conservés, mais usage domestique
    # désormais visible grâce au linge roulé et au souvenir sculpté.
    pose_sur(m,.44,.845,.01,.0,panier,(.24,.19,"b29b6f"),.845)
    rouleau_linge_panier(m,.44,.870,.01,.30,.087,VERT)
    oiseau_souvenir(m,.06,.845,.249)

def buffet_prive(m):
    table_boisee(m,1.92,.82,.91,BRUN)
    for x in (-.56,.0,.56):
        m.taille_douce((x,.52,.37),(.50,.62,.06),OMBRE,BOIS,k=0,coupe=.022)
        m.disque(x,.52,.42,.032,OR,LAITON,18,.012)
    pose_sur(m,-.52,.91,.01,.15,cruche,(),.91)
    for x in (.12,.51):pose_sur(m,x,.91,.01,0,bol,(.15,.079,CREME),.91)
    # Une petite plante ornementale en pot, distincte du commerce.
    tour(m,(.76,.91,-.14),[(0,.08),(.02,.09),(.12,.12),(.14,.12),(.15,.11),(.12,.09),(.02,.055)],"8b8274",GRÈS,28,boucher=True)
    for j in range(6):
        a=j*tau/6
        m.courbe([(.76,.99,-.14),(.76+.08*cos(a),1.11,-.14+.06*sin(a)),(.76+.12*cos(a),1.21,-.14+.10*sin(a))],.014,VERT,ÉTOFFE,9,lisser=True)

def tapis(m,x,y,z,w,l,ton):
    m.bloc((x,y+.016,z),(w,.032,l),ton,ÉTOFFE)
    for i in range(5):
        xx=x+(i-2)*w*.15
        for j in range(4):
            zz=z+(j-1.5)*l*.21
            m.face([(xx-.075,y+.034,zz),(xx,y+.034,zz-.095),(xx+.075,y+.034,zz),(xx,y+.034,zz+.095)],LIN,ÉTOFFE)
    for s in (-1,1):
        m.bloc((x,y+.034,z+s*l*.43),(w,.004,.093),OMBRE,ÉTOFFE)
        for i in range(max(1,int(w/.11))):
            xx=x+(i+.5-int(w/.11)/2)*w/max(1,int(w/.11))
            m.poutre((xx,y+.018,z+s*l*.5),(xx+.008*sin(i),y+.015,z+s*(l*.5+.075)),.008,LIN,ÉTOFFE)


def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"bcc7b8",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"a4b8af",VITRE)
class BaieCueille(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Maison des champignons de cueillette","Cite8, porte des cueilleurs",SEUIL,DEHORS,ambiance="boutique",recul=1.48)
    d.plan.update(superpose=True,court="Cueilleurs",largeur_entree=1.48,largeur_sortie=1.48,portee=2.93,accueil=1.38,orientation_accueil=atan2(-2.95,.99),regard=atan2(-.18,hypot(2.95,.99)),eclairage={"fond":"a4b7a9","ambiant":"d7d2bb","energie":.27,"brume":"bcc6ab","densite":.0024,"lueur":.32})
    sx,sy,sz=.853888879,1.022783756,.781034479
    for level,y,height,clr,lambris in ((0,0,H-.22,"c6c7aa",.96),(1,H,U-.22,"ded4bc",.77)):
        for side in range(4):
            span=14.208710946 if side%2==0 else 7.997793066;scale=sx if side%2==0 else sz
            n=5 if side==0 else 4 if side==2 else 2
            baies=[]
            for j in range(n):
                u=-(j+.5-n/2)*span/n
                if level==0 and side==0 and j==n//2:
                    baies.append(huis(0,1.929788866,2.804473060,ferme=True,modele="PorteCueille",couleur=NOYER));continue
                typ="clos" if (j+8*4+side*5+level*3)%11==3 else "depoli"
                wy=(1.937 if level==0 else 3.829+1.548)*sy-y
                baies.append(BaieCueille(u,min(1.37*scale,span/n*.426),wy,(1.481 if level==0 else 1.376)*sy,typ,f"Cueille{level}{side%2}{typ.title()}",OMBRE))
            ox,oz,w,a=((0,R,2*B,pi),(B,(R+F)/2,R-F,pi/2),(0,F,2*B,0),(-B,(R+F)/2,R-F,-pi/2))[side]
            mur(d,ox,oz,w,height,y=y,a=a,baies=baies,ton=clr,bois=NOYER,lambris=lambris,ep=.19)
    # Fermeture intérieure de la jonction paroi/plafond : Pans ancien
    # H+U-.22, sous-face Solives H+U-.152, 68 mm de vide réel.
    # Joint de 2 mm vers le pan et 5 mm vers la sous-face. Pièce visible
    # haute, pas de nouvel Appuis/plan (hors capsule joueur debout).
    bas=H+U-.222;haut=H+U-.147;yc=(bas+haut)*.5
    crown=d.lot("Pans")
    # Tronçons francs entre faces intérieures ; les retours touchent
    # sans chevauchement de leurs faces de chant.
    for zz in (R,F):
        crown.bloc((0,yc,zz),(2*B-.186,haut-bas,.186),"ded4bc",CHAUX)
    for xx in (-B,B):
        crown.bloc((xx,yc,(R+F)*.5),(.186,haut-bas,R-F+.186),"ded4bc",CHAUX)
    # Couloir central de dalles d'ardoise ; deux zones de bois surélevées
    # visuellement (sol collision unique coplanaire), lumière douce de serre.
    sol(d,-B,-1.35,F,R,mat=GRÈS,teintes=("8c9080","929684","a0a18b","96927e"),module=(.60,.53),joindre=.012)
    sol(d,-1.35,1.35,F,R,mat=GRÈS,teintes=("747e78","7c857d","858f85"),module=(.45,.65),joindre=.012)
    sol(d,1.35,B,F,R,mat=GRÈS,teintes=("b0a58e","a9a08c","b6ae97"),module=(.63,.54),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    x0,x1,z=3.55,-3.55,-6.60
    galerie(d,adr,(x0,x1,z,1.48),teinte=OMBRE,lames=("c3b394","b6a386","bcb092","b39f81"))
    d.plan["vues"]["montee"][0]=4.52;d.plan["vues"]["descente"][0]=-4.52
    def meuble(n,xyz,a,f,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;vertices=d.lots["Serie"+n].sommets;c,s=cos(a),sin(a)
        pts=[(x+c*u+s*w,y+h,z+s*u-c*w)for u,w,h in vertices]
        mn=[min(q[i]for q in pts)for i in range(3)];mx=[max(q[i]for q in pts)for i in range(3)]
        assert y-.04<=mn[1]<=y+.04,(n,mn,y)
        mn[0]-=.014;mn[2]-=.014;mx[0]+=.014;mx[2]+=.014;mn[1]=min(mn[1],y)
        d.bloc(tuple((x+y)/2 for x,y in zip(mn,mx)),tuple(y-x for x,y in zip(mn,mx)))
        d.repere(station[0],station[1],station[2],y)
    meuble("TableCueilleurs",(2.95,0,-2.36),-.12,table_cueillette,("Échantillons",2.95,-1.05))
    meuble("EtagereBacs",(-6.02,0,-3.50),-pi/2,etagere_bacs,("Bacs",-4.80,-3.50))
    meuble("TriCueilleurs",(-2.85,0,-3.10),0,plan_sortie,("Tri",-2.85,-1.70))
    meuble("CoffreSubstrat",(6.0,0,-4.45),pi/2,coffre_substrat,("Réserve",4.72,-4.45))
    tapis(d.lot("TapisCueilleurs"),2.95,0,-1.05,2.38,1.24,OMBRE)
    # Logis inversé par rapport à la boutique: couchage orienté vers le centre,
    # table et buffet à gauche, aucune pièce recopiée.
    meuble("LitCueilleur",(3.65,H,-3.20),pi/2,lit_cueilleur,("Logis",1.94,-3.20))
    meuble("ChevetCueilleur",(5.55,H,-1.73),0,chevet,("Chevet",4.49,-1.73))
    meuble("CoffrePrive",(5.77,H,-4.87),pi/2,coffre_prive,("Linge",4.52,-4.87))
    meuble("RepasCueilleur",(-3.65,H,-3.15),0,repas,("Repas",-2.20,-3.15))
    meuble("BuffetCueilleur",(-5.83,H,-4.56),-pi/2,buffet_prive,("Buffet",-4.59,-4.82))
    tapis(d.lot("TapisLogis"),1.94,H,-3.20,1.13,2.45,VERT)
    tapis(d.lot("TapisRepas"),-3.65,H,-3.15,2.42,2.62,OMBRE)
    for x,z,e,col in ((2.95,-2.36,1.65,"f1e7c7"),(-4.80,-3.50,1.38,"d8e6d2"),(-2.85,-3.10,1.54,"f4e4cb"),(4.72,-4.45,1.19,"d1e4ce"),(0,-4.25,1.15,"e3dec1")):
        suspension(d,x,z,H-.72,H-.282,taille=.36,teinte=col,niveau=e,rayon=4.5)
    for x,z,e in ((3.65,-3.20,1.34),(4.49,-1.73,1.16),(4.52,-4.87,1.12),(-3.65,-3.15,1.45),(-4.59,-4.56,1.23),(0,-3.58,1.10)):
        suspension(d,x,z,H+U-.60,H+U-.19,taille=.34,teinte="f5dfbd",niveau=e,rayon=4.4)
    for nom,pos,target,fov,level in (
        ("arrivee",(0,1.67,-1.38),(2.95,1.49,-2.37),68,0),
        ("echantillons",(2.95,1.67,-.76),(2.95,1.39,-2.36),78,0),
        ("chapeau_ambre",(1.81,1.67,-1.05),(1.80,1.49,-2.31),38,0),
        ("chapeau_ardoise",(2.95,1.67,-1.05),(2.95,1.49,-2.31),38,0),
        ("chapeau_creme",(4.09,1.67,-1.05),(4.10,1.51,-2.31),38,0),
        ("culture_general",(-3.72,1.67,-1.32),(-5.95,1.38,-3.50),68,0),
        ("bacs",(-4.80,1.67,-3.50),(-6.02,1.37,-3.50),71,0),
        ("bac_detail",(-4.78,1.67,-3.50),(-5.97,1.22,-3.56),39,0),
        ("lamelles",(-2.15,1.67,-1.70),(-2.15,1.20,-2.91),35,0),
        ("tri",(-2.85,1.67,-1.10),(-2.85,1.18,-3.10),78,0),
        ("panier",(-3.77,1.67,-1.70),(-3.77,1.24,-3.14),40,0),
        ("coupe",(-2.13,1.67,-1.70),(-2.13,1.44,-3.10),42,0),
        ("reserve",(4.72,1.67,-4.45),(6.0,1.03,-4.45),68,0),
        ("logis_general",(1.30,H+1.67,-1.28),(3.65,H+.89,-3.20),72,1),
        ("lit",(1.94,H+1.67,-3.20),(3.65,H+.85,-3.20),68,1),
        ("chevet",(4.49,H+1.67,-1.73),(5.55,H+.88,-1.73),67,1),
        ("linge",(4.52,H+1.67,-4.87),(5.77,H+.91,-4.87),66,1),
        ("repas",(-2.20,H+1.67,-3.15),(-3.65,H+1.05,-3.15),68,1),
        ("buffet",(-4.59,H+1.67,-4.82),(-5.83,H+1.05,-4.56),65,1),
    ):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.38],[0,-.98],[2.95,-.98],[2.95,-1.05],[0,-1.05],[0,-4.45],[4.72,-4.45],[4.72,-5.50],[4.52,-5.50],[4.52,-6.60],[3.55,-6.60],[-3.55,-6.60,H],[-4.52,-6.60,H],[-4.52,-5.50,H],[-4.59,-4.82,H],[-4.59,-5.18,H],[-2.20,-5.18,H],[-2.20,-3.15,H],[-2.20,-1.15,H],[1.94,-1.15,H],[4.49,-1.15,H],[4.49,-1.73,H],[4.49,-1.15,H],[1.94,-1.15,H],[1.94,-3.20,H],[1.94,-4.87,H],[4.52,-4.87,H],[1.94,-4.87,H],[1.94,-5.48,H],[-4.52,-5.48,H],[-4.52,-6.60,H],[-3.55,-6.60,H],[3.55,-6.60],[4.52,-6.60],[4.52,-5.50],[0,-5.50],[0,-4.45],[-4.80,-4.45],[-4.80,-3.50],[-4.80,-1.70],[-2.85,-1.70],[0,-1.38]]
    return d

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1]);mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats)for o in piece.lots.values()];exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001";livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,7.0),15.0,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print("CONTACTS",json.dumps(CONTACTS,ensure_ascii=False),flush=True)
    print("MUSHROOMS",json.dumps(MUSH_LOG),flush=True)
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
