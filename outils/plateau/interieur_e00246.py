"""E00246: atelier fictif des cerfs-volants et fanions. Aucun modèle importé."""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau,sqrt,exp,atan2
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE,ÉMAIL,melange
from charpente_logis import Baie,huis,mur,sol,suspension,croisee
from boutiques import galerie
from surfaces import verifier_surfaces
from profils import tour
from mathutils import Vector
CLE="e00246";SCENE="E00246";ID=100246
H=4.096267866;U=3.160355511;B=6.70;F=-8.40;R=-.19
SEUIL=(2094.251886597,1312.724016418);DEHORS=(-.541561492,.840661139)
CHENE="846645";ERABLE="c5a77a";MIEL="b68d4c";BRONZE="b39258";NOIR="5c503e";BLEU="366d74";VERT="748363";TUILE="a76046";LIN="d7c8a9";ROUGE="ad5948";SOLEIL="c7a24f";ENCRE="354e50";IVOIRE="e4d7ae"
CONTACTS=[]
def pose(m,x,y,z,a,f,args,appui,plafond=None):
    n=len(m.sommets)
    with m.repere(x,y,z,a):f(m,*args)
    coords=m.sommets[n:]; assert coords
    bas=min(q[2] for q in coords);haut=max(q[2] for q in coords);delta=appui-bas
    for i in range(n,len(m.sommets)):
        q=m.sommets[i];m.sommets[i]=(q[0],q[1],q[2]+delta)
    if plafond is not None and haut+delta>plafond-.008:raise ValueError("objet dépasse le dégagement")
    CONTACTS.append([m.nom,f.__name__,bas,appui,delta,haut+delta])
def bois(m,p,dim,c=ERABLE,grain=True):
    """Planche à arêtes usées, veines longitudinales discrètes gravées sur face supérieure."""
    x,y,z=p;w,h,l=dim
    m.taille_douce(p,dim,c,BOIS,k=1,coupe=min(.016,h*.18,w*.12,l*.12))
    if grain and h>.035 and w>.15 and l>.12:
        for i in range(3):
            xx=x+(i-1)*w*.22
            pts=[(xx+.011*sin(2*pi*j/15+i)+.005*sin(4*pi*j/15),y+h*.5+.0004,z-l*.43+.86*l*j/15) for j in range(16)]
            m.courbe(pts,min(.0018,w*.008),melange(c,.86+.045*i),BOIS,5,lisser=True)
def tenon(m,x,y,z,t=.04):
    m.fut((x,y,z-.007),(x,y,z+.004),t*.50,t*.50,CHENE,BOIS,14)
def plateau(m,w,l,y,ton=ERABLE):
    for j in range(5):bois(m,((j-2)*w/5,y-.046,0),(w/5-.004,.092,l),melange(ton,.93+.035*j))
    for x in (-w*.42,w*.42):
        for z in (-l*.39,l*.39):
            m.taille_douce((x,(y-.09)*.5,z),(.11,y-.09,.12),CHENE,BOIS,k=1,coupe=.022)
            m.taille_douce((x,.16,z),(.15,.16,.15),NOIR,BOIS,k=1,coupe=.022)
        m.taille_douce((x,.26,0),(.085,.14,l*.84),CHENE,BOIS,k=0,coupe=.015)
    for z in (-l*.40,l*.40):
        m.taille_douce((0,y-.145,z),(w*.88,.12,.10),MIEL,BOIS,k=1,coupe=.019)
        for x in (-w*.37,w*.37):tenon(m,x,y-.145,z+.053)
def cloth(m,pts,c,mat=ÉTOFFE,thick=.009):
    """Maillage fermé double peau sur tissu tendu, face +Z, épaisseur réelle."""
    # pts points CCW vus depuis +Z; centre drapé plus saillant.
    n=len(pts);centre=Vector((sum(p[0] for p in pts)/n,sum(p[1] for p in pts)/n,sum(p[2] for p in pts)/n+.026))
    rings=5
    def vert(j,k):return centre.lerp(Vector(pts[j]),k/rings)+Vector((0,0,.011*sin(pi*k/rings)*sin(3*tau*j/n)))
    for j in range(n):
        k=(j+1)%n; col=melange(c[j%len(c)],.96+.04*sin(j*1.7))
        for dz,back in ((0,False),(-thick,True)):
            off=Vector((0,0,dz))
            f=[centre+off,vert(j,1)+off,vert(k,1)+off]
            m.face(f[::-1] if back else f,col,mat)
            for r in range(1,rings):
                f=[vert(j,r)+off,vert(j,r+1)+off,vert(k,r+1)+off,vert(k,r)+off]
                m.face(f[::-1] if back else f,col,mat)
        a,b=Vector(pts[j]),Vector(pts[k]);v=Vector((0,0,-thick))
        m.face([a,b,b+v,a+v],melange(c[j%len(c)],.86),mat)
    return centre
def kite(m,kind,scale=1.0,tail=True):
    """Trois vrais patrons: losange, hirondelle, fleur rayonnée."""
    if kind==0:
        shape=[(.0,.83),(-.58,.16),(-.35,-.28),(0,-.77),(.35,-.28),(.58,.16)]
        cols=[SOLEIL,LIN,ROUGE,ROUGE,LIN,SOLEIL];border=ROUGE
    elif kind==1:
        shape=[(0,.64),(-.35,.27),(-.76,.39),(-.59,-.18),(-.32,-.37),(0,-.61),(.32,-.37),(.59,-.18),(.76,.39),(.35,.27)]
        cols=[IVOIRE,BLEU,BLEU,VERT,VERT,LIN,VERT,BLEU,BLEU,IVOIRE];border=BLEU
    else:
        shape=[((.69 if i%2==0 else .52)*cos(pi/2+i*tau/12),(.69 if i%2==0 else .52)*sin(pi/2+i*tau/12))for i in range(12)]
        cols=[TUILE,SOLEIL]*6;border=SOLEIL
    pts=[(x*scale,y*scale,.012*cos(i*2.7)*scale) for i,(x,y) in enumerate(shape)]
    centre=cloth(m,pts,cols)
    # Les nervures suivent l'envers du tissu plutôt qu'une ligne arbitraire.
    for i,p in enumerate(pts):
        if kind==0 and i not in (0,1,3,5):continue
        if kind==1 and i not in (0,2,5,8):continue
        # Bois légèrement flexible, chevauche centre et coutures.
        curve=[(centre.x,centre.y,centre.z-.020),tuple(Vector(p).lerp(centre,.45)-Vector((0,0,.022))), (p[0],p[1],p[2]-.009)]
        m.courbe(curve,.010*scale,ERABLE,BOIS,8,lisser=True)
    m.courbe(pts+[pts[0]],.008*scale,border,ÉTOFFE,8,lisser=True)
    for j,(a,b) in enumerate(zip(pts,pts[1:]+pts[:1])):
        for t in range(1,10):
            p=Vector(a).lerp(Vector(b),t/10); q=p.lerp(centre,.022)
            m.courbe([(p.x,p.y,p.z+.005),(q.x,q.y,q.z+.005)],.0017*scale,IVOIRE,ÉTOFFE,5)
    # Motif central peint en appliqué courbe, pas d'emblème protégé.
    # Rosette cousue directement à la toile: interpolation barycentrique de la peau réelle.
    rr=.13*scale
    def surf(x,y):
        def ztri(a,b,c):
            den=(b.y-c.y)*(a.x-c.x)+(c.x-b.x)*(a.y-c.y)
            if abs(den)<1e-12:return None
            u=((b.y-c.y)*(x-c.x)+(c.x-b.x)*(y-c.y))/den
            v=((c.y-a.y)*(x-c.x)+(a.x-c.x)*(y-c.y))/den
            if min(u,v,1-u-v)<-1e-7:return None
            return u*a.z+v*b.z+(1-u-v)*c.z
        def v(j,k):return centre.lerp(Vector(pts[j]),k/5)+Vector((0,0,.011*sin(pi*k/5)*sin(3*tau*j/len(pts))))
        for j in range(len(pts)):
            k=(j+1)%len(pts)
            for tri in [(centre,v(j,1),v(k,1))]+[(v(j,i),v(j,i+1),v(k,i+1))for i in range(1,5)]+[(v(j,i),v(k,i+1),v(k,i))for i in range(1,5)]:
                z=ztri(*tri)
                if z is not None:return z
        raise ValueError("broderie hors toile")
    for j in range(28):
        a,b=j*tau/28,(j+.62)*tau/28
        path=[]
        for t in (a,(a+b)/2,b):
            x=centre.x+rr*cos(t);y=centre.y+rr*sin(t);path.append((x,y,surf(x,y)+.0015))
        m.courbe(path,.0017,IVOIRE,ÉTOFFE,6,lisser=True)
    if tail:
        y0=min(p[1] for p in pts);z0=pts[min(range(len(pts)),key=lambda i:pts[i][1])][2]
        path=[(.08*scale*sin(i*.56),y0-i*.033*scale,z0+.025*sin(i*.44)) for i in range(18)]
        m.courbe(path,.007*scale,LIN,ÉTOFFE,8,lisser=True)
        for i in (4,9,14):
            x,y,z=path[i]
            p=[(x-.12*scale,y+.045*scale,z),(x,y,z+.016),(x-.10*scale,y-.055*scale,z),(x,y-.012,z+.018),(x+.10*scale,y-.055*scale,z),(x+.12*scale,y+.045*scale,z)]
            # Deux rubans cousus, un pli central, doubles faces.
            for tri in ((0,1,2),(3,4,5)):
                f=[p[j]for j in tri];g=[(u,v,w-.004)for u,v,w in f];m.face(f,border,ÉTOFFE);m.face(g[::-1],border,ÉTOFFE)
                for j in range(3):m.face([f[j],f[(j+1)%3],g[(j+1)%3],g[j]],border,ÉTOFFE)
def bobine(m,r=.13,h=.23,c=BLEU):
    tour(m,(0,0,0),[(0,r),(.028,r),(.034,r*.69),(h-.034,r*.69),(h-.028,r),(h,r)],MIEL,BOIS,32,boucher=True)
    # Couches de fil en relief, base des brides sur le noyau mesuré.
    for i in range(18):
        yy=.040+(h-.080)*i/17
        cercle(m,(0,yy,0),(1,0,0),(0,0,1),r*.72,.008,melange(c,.93+.05*sin(i*1.6)),ÉTOFFE,28)
    m.courbe([(r*.70,.06,-.02),(r*.85,.045,.02),(r*.95,.02,.08)],.005,c,ÉTOFFE,7,lisser=True)
def rouleau(m,w=.62,c=BLEU,r=.13):
    # Axe X; vrai ourlet spiralé aux deux extrémités, plusieurs couches.
    m.fut((-w*.5,r,0),(w*.5,r,0),r,r,c,ÉTOFFE,36)
    for x in (-w*.5+.006,w*.5-.006):
        m.courbe([(x,max(.004,r+(.012+(r-.012)*i/110)*cos(8*pi*i/110)),(.012+(r-.012)*i/110)*sin(8*pi*i/110))for i in range(111)],.0035,LIN,ÉTOFFE,6,lisser=True)
    for x in (-w*.32,w*.32):
        m.courbe([(x,max(.008,r+(r+.004)*cos(i*tau/48)),(r+.004)*sin(i*tau/48))for i in range(49)],.008,MIEL,ÉTOFFE,8,lisser=True)
def rack(m):
    """Porte-présentoir quatre jambes, deux lisses, attaches et trois héros."""
    for x in (-1.88,1.88):
        for z in (-.21,.21):
            bois(m,(x,.19,z),(.24,.38,.31),CHENE,False)
        bois(m,(x,1.39,-.15),(.135,2.38,.14),ERABLE)
        m.poutre((x,.37,.31),(x,1.18,-.15),.085,MIEL,BOIS)
        for y in (.63,2.36):tenon(m,x,y,-.066,.054)
    for y in (.58,2.34):bois(m,(0,y,-.15),(3.72,.13,.14),CHENE,False)
    for kind,x in enumerate((-1.20,0,1.22)):
        scl=(.69,.75,.73)[kind];top=(.83,.64,.69)[kind]*scl;cy=2.16-top
        with m.repere(x,cy,.011):kite(m,kind,scl)
        m.courbe([(x,2.39,-.075),(x,2.25,.04),(x,2.16,.016)],.009,BRONZE,LAITON,8,lisser=True)
    # Petite palette d'échantillons de toile attachée au montant.
    for i,c in enumerate((LIN,ROUGE,BLEU,VERT)):
        x=-1.87+i*.075
        m.bloc((x,.82,.055),(.065,.19,.012),c,ÉTOFFE)
def assembly(m):
    plateau(m,2.72,1.40,1.01,ERABLE)
    # Cerf-volant en cours posé horizontalement sur gabarit, demi-toile et nervures visibles.
    # Patron losange en XZ, genou haut au-dessus du massif, appui cadre à 1.01.
    xz=[(0,-.56),(-.60,0),(0,.54),(.60,0)]
    y=1.027
    for a,b in zip(xz,xz[1:]+xz[:1]):
        m.courbe([(a[0],y,a[1]),((a[0]+b[0])/2,y+.011,(a[1]+b[1])/2),(b[0],y,b[1])],.020,MIEL,BOIS,10,lisser=True)
    m.courbe([(0,y,-.56),(0,y+.024,0),(0,y,.54)],.019,CHENE,BOIS,10,lisser=True)
    m.courbe([(-.60,y,0),(0,y+.038,0),(.60,y,0)],.017,MIEL,BOIS,10,lisser=True)
    for i in range(10):
        a=i/10;b=(i+1)/10
        x1=-.60*a;x2=-.60*b;z1=-.56*(1-a);z2=-.56*(1-b)
        for seg in range(5):
            f=seg/5;g=(seg+1)/5
            q=[(x1,y+.036+.009*sin(pi*f),z1*f),(x2,y+.036+.009*sin(pi*f),z2*f),(x2,y+.036+.009*sin(pi*g),z2*g),(x1,y+.036+.009*sin(pi*g),z1*g)]
            # éviter faces dégénérées au centre
            if (Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[0])).length>1e-8:m.face(q,SOLEIL if seg<3 else LIN,ÉTOFFE)
    # Demi-patron papier libre, réglet bois graduations réelles, aiguille décorative et fil.
    bois(m,(-.95,1.016,.26),(.52,.012,.50),LIN,False)
    for i in range(5):
        m.courbe([(-1.16,1.024,.12+i*.045),(-.84+i*.035,1.024,.12+i*.045)],.002,ENCRE,ÉTOFFE,5)
    m.taille_douce((.95,1.029,-.27),(.17,.032,.63),CHENE,BOIS,k=0,coupe=.007)
    for i in range(8):
        m.bloc((.92,1.046,-.52+i*.066),(.048 if i%2 else .086,.003,.006),LIN,BOIS)
    pose(m,.95,1.01,.37,0,bobine,(.11,.16,ROUGE),1.01)
    m.courbe([(-.90,1.02,-.25),(-.98,1.028,-.08),(-.91,1.025,.02)],.004,BRONZE,LAITON,8)
    cercle(m,(-.91,1.021,-.245),(1,0,0),(0,0,1),.027,.007,BRONZE,LAITON,14)
def textile(m):
    # Range rouleaux vertical en compartiments bas, petit meuble aux angles chanfreinés.
    w=2.54
    for x in (-1.20,1.20):
        bois(m,(x,1.06,0),(.13,2.12,.66),CHENE,False)
    for y in (.16,.75,1.34,2.08):
        bois(m,(0,y,0),(w,.10,.65),ERABLE)
    for y,row in ((.21,(BLEU,LIN,ROUGE)),(.80,(VERT,SOLEIL,BLEU)),(1.39,(TUILE,LIN))):
        for j,c in enumerate(row):
            x=(j-(len(row)-1)/2)*.78
            pose(m,x,y,0,0,rouleau,(.62 if j%2==0 else .57,c,.12+.008*(j%2)),y)
    for x in (-1.20,1.20):
        for y in (.16,.75,1.34,2.08):tenon(m,x,y,.34)
    # Petit échantillon de fanion sur traverse, avec véritable ourlet.
    for j,c in enumerate((SOLEIL,VERT,TUILE)):
        x=(j-1)*.52
        pts=[(x-.18,1.99,.36),(x+.18,1.99,.36),(x+.14,1.77,.38),(x,1.67,.42),(x-.14,1.77,.38)]
        cloth(m,pts,[c,c,LIN]);m.courbe(pts+[pts[0]],.006,c,ÉTOFFE,7)
def spoolbench(m):
    # Tiroirs avec poignées, bobines de fil et gabarits en cerceau.
    plateau(m,2.02,.76,.96,MIEL)
    for x in (-.55,.55):
        bois(m,(x,.70,.34),(.88,.22,.07),CHENE,False)
        m.courbe([(x-.11,.71,.38),(x-.07,.67,.405),(x+.07,.67,.405),(x+.11,.71,.38)],.013,BRONZE,LAITON,8,lisser=True)
    for j,c in enumerate((LIN,ROUGE,BLEU,VERT)):
        pose(m,-.63+j*.38,.96,.04,0,bobine,(.10+.014*(j%2),.20+.025*(j%3),c),.96)
    for x in (-.72,.06):
        cercle(m,(x,1.012,-.19),(1,0,0),(0,0,1),.11,.012,ERABLE,BOIS,32)
    m.bloc((.72,.971,-.13),(.36,.022,.28),LIN,ÉTOFFE)
    for i in range(3):
        m.courbe([(.56+i*.03,.986,-.22),(.64+i*.03,.986,-.12),(.78+i*.03,.986,-.04)],.004,ROUGE,ÉTOFFE,6)
def lamp(m):
    tour(m,(0,0,0),[(0,.11),(.025,.12),(.06,.085),(.21,.045),(.23,.075)],CHENE,BOIS,28,boucher=True)
    tour(m,(0,.22,0),[(0,.145),(.025,.154),(.195,.082),(.205,.080),(.205,.063),(.186,.064),(.02,.135),(0,.13)],LIN,ÉTOFFE,44)
    for y,r in ((.235,.15),(.425,.08)):cercle(m,(0,y,0),(1,0,0),(0,0,1),r,.006,ROUGE,ÉTOFFE,40)
    for i in range(8):
        a=tau*i/8;m.poutre((.149*cos(a),.24,.149*sin(a)),(.080*cos(a),.42,.080*sin(a)),.008,MIEL,BOIS)
def bowl(m,r=.13,h=.075,c=VERT):
    tour(m,(0,0,0),[(0,r*.5),(.018,r*.64),(h*.4,r*.83),(h*.83,r),(h,r*.96),(h+.006,r*.88),(h-.008,r*.79),(h*.5,r*.60),(.017,.010)],c,GRÈS,36,boucher=True,nuance=.045)
    cercle(m,(0,h,.0),(1,0,0),(0,0,1),r*.91,.003,LIN,ÉMAIL,35)
def served(m,c,r=.13):
    bowl(m,r,.075,c)
    # Bouillon sous lèvre, éléments ancrés dans surface de soupe.
    m.fut((0,.042,0),(0,.057,0),r*.62,r*.70,"b88951",GRÈS,32)
    for i in range(5):
        a=i*2.41;m.boule((r*.35*cos(a),.060,r*.35*sin(a)),(.020,.009,.014),"717944" if i%2 else "c3a16b",GRÈS,12,8)
def cup(m,c=TUILE):
    tour(m,(0,0,0),[(0,.055),(.013,.066),(.050,.069),(.129,.077),(.143,.078),(.145,.065),(.132,.061),(.035,.044),(.018,.012)],c,GRÈS,36,boucher=True)
    m.courbe([(.061,.115,0),(.107,.112,0),(.116,.075,0),(.095,.046,0),(.067,.041,0)],.012,c,GRÈS,11,lisser=True)
def journal(m,open_=True):
    m.taille_douce((0,.014,0),(.36,.028,.30),NOIR,BOIS,k=0,coupe=.012)
    if open_:
        for s in (-1,1):
            for i in range(6):
                x=s*.081;y=.027+i*.002
                m.taille_douce((x,y,0),(.163,.006,.285),melange(LIN,.96+.006*i),ÉTOFFE,k=0,coupe=.004)
            for i in range(5):
                m.courbe([(s*.031,.042,-.10+i*.039),(s*.145,.042,-.10+i*.039)],.0018,ENCRE,ÉTOFFE,5)
        m.courbe([(0,.045,-.145),(0,.045,.145)],.004,ROUGE,ÉTOFFE,7)
    else:
        m.taille_douce((0,.040,0),(.33,.020,.28),LIN,ÉTOFFE,k=0,coupe=.004)
        m.taille_douce((0,.056,0),(.36,.012,.30),BLEU,BOIS,k=0,coupe=.008)
        m.bloc((.10,.066,-.03),(.05,.009,.19),ROUGE,ÉTOFFE)
def bed(m):
    # Différent des lits précédents : pieds tronconiques, dossier bas cintré, drap côtelé.
    for x in (-.82,.82):
        for z in (-1.07,1.07):
            tour(m,(x,0,z),[(0,.085),(.04,.10),(.10,.075),(.30,.056),(.44,.082),(.47,.092)],CHENE,BOIS,24,boucher=True)
    for x in (-.85,.85):bois(m,(x,.36,0),(.11,.23,2.20),MIEL,False)
    for z in (-1.06,1.06):bois(m,(0,.36,z),(1.72,.23,.10),CHENE,False)
    bois(m,(0,.45,0),(1.74,.07,2.14),ERABLE,False)
    m.taille_douce((0,.575,0),(1.68,.22,2.10),LIN,ÉTOFFE,k=2,coupe=.078)
    # Couette souple cousue : relief et bord irrégulier, l'épaisseur descend hors matelas.
    # Le plateau du matelas est à .685; peau supérieure >= .698 dans son empreinte.
    nx,nz=48,46
    def q(u,v,under=False):
        x=(u-.5)*1.90
        z=-.646+1.624*v+.019*sin(2*pi*u+.17)*v+.010*sin(5*pi*u)*(1-v)
        # Replis amples, affaissements et compression du textile, sans motif aléatoire par facette.
        h=.719+.024*sin(3*pi*u+.4)*sin(pi*v)+.012*sin(6*pi*v+.6)*sin(pi*u)
        h+=.015*exp(-((v-.13)/.13)**2)*cos(3*pi*u+.7)
        t=max(0.,(abs(x)-.840)/.110)
        drop=t*t*(.135+.021*sin(5*pi*v+u*.8)+.010*cos(11*pi*v))
        y=max(.698,h)-drop
        return Vector((x,y-(.012 if under else 0),z))
    def qn(u,v,under=False):
        e=.0001
        a=q(min(1,u+e),v,under)-q(max(0,u-e),v,under)
        b=q(u,min(1,v+e),under)-q(u,max(0,v-e),under)
        n=b.cross(a).normalized()
        return -n if under else n
    for i in range(nx):
        for j in range(nz):
            ids=((i/nx,j/nz),(i/nx,(j+1)/nz),((i+1)/nx,(j+1)/nz),((i+1)/nx,j/nz))
            # Même vocabulaire bleu/vert/or; pièces cousues, pas une surface imprimée.
            col=BLEU if 4<=i<nx-4 and 4<=j<nz-4 else SOLEIL
            if col==BLEU and (j//6+i//12)%4==0:col=VERT
            for under in (False,True):
                ii=ids[::-1] if under else ids
                m.face([q(*a,under)for a in ii],col,ÉTOFFE,normales=[qn(*a,under)for a in ii])
    contour=[(i/nx,0)for i in range(nx+1)]+[(1,j/nz)for j in range(1,nz+1)]+[(i/nx,1)for i in range(nx-1,-1,-1)]+[(0,j/nz)for j in range(nz-1,0,-1)]
    for a,b in zip(contour,contour[1:]+contour[:1]):m.face([q(*a),q(*b),q(*b,True),q(*a,True)],TUILE,ÉTOFFE)
    m.courbe([q(*a)+Vector((0,.001,0))for a in contour+[contour[0]]],.005,LIN,ÉTOFFE,8,lisser=True)
    # Coutures fines qui suivent le drapé, légèrement enfoncées dans l'épaisseur textile.
    for u in (4/nx,16/nx,28/nx,40/nx,44/nx):
        m.courbe([q(u,j/nz)+Vector((0,.0018,0))for j in range(4,nz-3)],.0024,VERT,ÉTOFFE,7,lisser=True)
    for v in (4/nz,10/nz,22/nz,34/nz,42/nz):
        m.courbe([q(i/nx,v)+Vector((0,.0018,0))for i in range(4,nx-3)],.0024,VERT,ÉTOFFE,7,lisser=True)
    # Deux oreillers mous rectangulaires aux coins arrondis, formes et plis individualisés.
    # Paramétrage radial fermé, normales continues calculées sur chacune des deux peaux.
    def oreiller(cx,cz,rx,rz,a,h,phase):
        n=64;nr=15; cy=.727
        def p(r,t,top):
            co,si=cos(t),sin(t)
            px=rx*r*(1 if co>=0 else -1)*abs(co)**.61
            pz=rz*r*(1 if si>=0 else -1)*abs(si)**.61
            # Coutures arrondies, creux central peu profond et petits plis aux coins.
            bulge=(max(0.,1-r*r))**.61
            wrinkle=.010*r*r*(1-r)*sin(9*t+phase)+.006*r*(1-r)*cos(5*t-phase)
            y=cy+(h*bulge*(1-.12*exp(-(r/.24)**2))+wrinkle if top else -.043*bulge)
            return Vector((cx+cos(a)*px-sin(a)*pz,y,cz+sin(a)*px+cos(a)*pz))
        def norm(r,t,top):
            if r<1e-6:return Vector((0,1 if top else -1,0))
            e=.0001
            dr=p(min(1,r+e),t,top)-p(max(0,r-e),t,top)
            dt=p(r,t+e,top)-p(r,t-e,top)
            v=dt.cross(dr).normalized()
            return v if top else -v
        for top in (True,False):
            for k in range(n):
                t0=tau*k/n;t1=tau*(k+1)/n
                for j in range(nr):
                    r0=j/nr;r1=(j+1)/nr
                    ids=[(r0,t0),(r0,t1),(r1,t1),(r1,t0)] if j else [(0,t0),(r1,t1),(r1,t0)]
                    # Ordre radial donnant +Y; peau inférieure inversée.
                    if not top:ids.reverse()
                    m.face([p(r,t,top)for r,t in ids],IVOIRE,ÉTOFFE,normales=[norm(r,t,top)for r,t in ids])
        seam=[p(1,2*pi*k/n,True)for k in range(n+1)]
        m.courbe(seam,.005,LIN,ÉTOFFE,8,lisser=True)
        for k in range(0,n,3):
            t=tau*k/n
            a0=p(.962,t,True);b0=p(.990,t,True)
            m.courbe([a0+Vector((0,.001,0)),b0+Vector((0,.001,0))],.0016,LIN,ÉTOFFE,6,lisser=True)
    oreiller(-.39,-.855,.340,.182,-.036,.123,.3)
    oreiller(.39,-.850,.328,.179,.045,.112,1.8)
    for x in (-.86,.86):bois(m,(x,.91,-1.11),(.13,.96,.14),CHENE,False)
    m.courbe([(-.88+1.76*i/40,1.17+.17*sin(pi*i/40),-1.11)for i in range(41)],.063,ERABLE,BOIS,15,lisser=True)
    for i in range(4):
        x=(i-1.5)*.4;bois(m,(x,.92,-1.11),(.365,.43,.075),MIEL,False)
        m.courbe([(x-.12,.94,-1.067),(x,.99,-1.067),(x+.12,.94,-1.067)],.009,BLEU,BOIS,8)
def chevet(m):
    plateau(m,.80,.62,.68,MIEL)
    bois(m,(0,.48,.29),(.64,.22,.06),CHENE,False)
    m.courbe([(-.08,.48,.328),(0,.445,.35),(.08,.48,.328)],.012,BRONZE,LAITON,8)
    pose(m,-.18,.68,-.06,0,lamp,(),.68)
    pose(m,.20,.68,.08,0,cup,(BLEU,),.68)
def chest(m):
    for x in (-.61,.61):
        for z in (-.30,.30):bois(m,(x,.11,z),(.12,.22,.12),CHENE,False)
    bois(m,(0,.41,0),(1.48,.57,.72),MIEL,False);bois(m,(0,.75,0),(1.56,.09,.80),ERABLE)
    for x in (-.49,.49):
        m.bloc((x,.43,.365),(.065,.53,.013),BRONZE,LAITON)
        for y in (.21,.62):m.disque(x,y,.38,.023,NOIR,FER,14,.01)
    m.courbe([(-.13,.46,.38),(-.09,.40,.42),(.09,.40,.42),(.13,.46,.38)],.019,BRONZE,LAITON,10,lisser=True)
    pose(m,-.36,.795,.035,0,rouleau,(.55,ROUGE,.10),.795)
    pose(m,.42,.795,.03,.10,journal,(False,),.795)
def bench(m):
    # Banc de déshabillage: assise cousue, pieds tournés, étoffe repliée.
    for x in (-.58,.58):
        for z in (-.17,.17):
            tour(m,(x,0,z),[(0,.062),(.03,.078),(.09,.046),(.29,.046),(.36,.065)],CHENE,BOIS,24,boucher=True)
    bois(m,(0,.37,0),(1.44,.09,.46),MIEL,False)
    m.taille_douce((0,.477,0),(1.35,.124,.43),ROUGE,ÉTOFFE,k=2,coupe=.048)
    for x in (-.39,.39):
        m.courbe([(x,.536,z) for z in (-.16,-.08,0,.08,.16)],.003,LIN,ÉTOFFE,6)
    def shawl(m):
        # Trois vrais plis relevés à l'extrémité, ourlets, épaisseur de surface.
        nx,nz=20,14
        for layer in range(3):
            y=.017+layer*.010
            def q(i,j):
                u=i/nx;v=j/nz
                xx=(u-.5)*(.53-layer*.045)+.007*sin(v*pi*2+layer)
                zz=(v-.5)*(.27-layer*.022)+.009*sin(u*3*pi)
                yy=y+.006*sin(u*5*pi)*sin(v*pi)
                return (xx,yy,zz)
            for i in range(nx):
                for j in range(nz):
                    f=[q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)]
                    m.face(f,melange(BLEU,.92+.045*layer+.020*cos(i*.6)),ÉTOFFE)
                    g=[(a,b-.012,c)for a,b,c in f];m.face(g[::-1],BLEU,ÉTOFFE)
            contour=[(i,0)for i in range(nx+1)]+[(nx,j)for j in range(1,nz+1)]+[(i,nz)for i in range(nx-1,-1,-1)]+[(0,j)for j in range(nz-1,0,-1)]
            for a,b in zip(contour,contour[1:]+contour[:1]):
                x,y,z=q(*a);u,v,w=q(*b);m.face([(x,y,z),(u,v,w),(u,v-.012,w),(x,y-.012,z)],BLEU,ÉTOFFE)
            m.courbe([q(*a)for a in contour+[contour[0]]],.003,LIN,ÉTOFFE,6,lisser=True)
    def pouch(m):
        m.taille_douce((0,.105,0),(.29,.21,.17),MIEL,ÉTOFFE,k=2,coupe=.06)
        m.taille_douce((0,.192,.025),(.28,.047,.155),CHENE,ÉTOFFE,k=2,coupe=.02)
        m.courbe([(-.11,.16,.081),(0,.14,.105),(.11,.16,.081)],.007,LIN,ÉTOFFE,8)
        m.disque(0,.15,.106,.019,BRONZE,LAITON,20,.009)
        m.courbe([(-.10,.195,0),(-.07,.27,-.015),(.07,.27,-.015),(.10,.195,0)],.010,CHENE,ÉTOFFE,10,lisser=True)
    pose(m,-.32,.539,.00,0,shawl,(),.539)
    pose(m,.40,.539,.015,.1,pouch,(),.539)
def tableau(m):
    # Souvenir privé d'un vol au crépuscule: paysage géométrique inventé.
    bois(m,(0,0,-.008),(.89,.64,.035),CHENE,False)
    m.bloc((0,0,.019),(.78,.54,.008),"b2bfae",ÉTOFFE)
    m.face([(-.38,-.24,.025),(-.38,-.03,.025),(-.09,.11,.025),(.12,-.14,.025),(.38,.02,.025),(.38,-.24,.025)],VERT,ÉTOFFE)
    m.face([(-.38,-.24,.027),(-.18,-.13,.027),(.06,-.22,.027),(.38,-.06,.027),(.38,-.24,.027)],BLEU,ÉTOFFE)
    m.disque(.22,.15,.026,.057,SOLEIL,ÉTOFFE,32,.004)
    m.face([(-.12,.15,.029),(-.19,.08,.029),(-.12,.01,.029),(-.05,.08,.029)],ROUGE,ÉTOFFE)
    m.courbe([(-.12,.01,.031),(-.10,-.04,.031),(-.14,-.08,.031)],.002,IVOIRE,ÉTOFFE,5)
    for x in (-.43,.43):m.taille_douce((x,0,.025),(.048,.64,.052),MIEL,BOIS,k=1,coupe=.008)
    for y in (-.30,.30):m.taille_douce((0,y,.025),(.84,.045,.052),MIEL,BOIS,k=1,coupe=.008)
def seat(m,x,z,c):
    for dx in (-.20,.20):
        for dz in (-.20,.20):m.taille_douce((x+dx,.23,z+dz),(.085,.46,.085),CHENE,BOIS,k=1,coupe=.017)
    m.taille_douce((x,.49,z),(.49,.12,.49),c,ÉTOFFE,k=2,coupe=.040)
    for dx in (-.21,.21):m.poutre((x+dx,.47,z+.23),(x+dx,.96,z+.23),.065,MIEL,BOIS)
    m.courbe([(x-.26,.93,z+.23),(x,.99,z+.23),(x+.26,.93,z+.23)],.055,CHENE,BOIS,12,lisser=True)
def meal(m):
    plateau(m,1.64,.88,.90,MIEL)
    for x in (-.49,.49):seat(m,x,.69,BLEU if x<0 else VERT)
    m.taille_douce((0,.908,0),(.40,.016,.79),LIN,ÉTOFFE,k=1,coupe=.006)
    pose(m,-.47,.90,.04,0,served,(VERT,.13),.90)
    pose(m,.47,.90,.04,0,served,(TUILE,.14),.90)
    pose(m,-.62,.90,-.25,0,cup,(BLEU,),.90)
    pose(m,.62,.90,-.25,0,cup,(LIN,),.90)
    bois(m,(0,.925,-.19),(.31,.035,.28),CHENE,False)
    for i in range(3):
        m.taille_douce((-.09+i*.09,.973,-.19),(.072,.062,.17),("ba874b","c49b58","d2b178")[i],GRÈS,k=2,coupe=.022)
    for s in (-1,1):
        m.courbe([(s*.30,.91,.16),(s*.30,.911,-.10)],.010,ERABLE,BOIS,8)
        m.boule((s*.30,.918,.19),(.028,.009,.049),ERABLE,BOIS,18,8)
def desk(m):
    plateau(m,1.56,.76,.93,ERABLE)
    seat(m,0,.65,ROUGE)
    pose(m,-.50,.93,-.14,0,lamp,(),.93)
    pose(m,.21,.93,.01,-.08,journal,(True,),.93)
    # petite maquette de fanion domestique sur base aplatie, souvenir du couple.
    m.taille_douce((.61,.945,-.24),(.22,.03,.19),MIEL,BOIS,k=1,coupe=.009)
    m.poutre((.61,.96,-.24),(.61,1.28,-.24),.023,MIEL,BOIS)
    pts=[(.62,1.25,-.235),(.82,1.22,-.23),(.76,1.10,-.225),(.62,1.14,-.235)]
    cloth(m,pts,[BLEU,SOLEIL]);m.courbe(pts+[pts[0]],.004,LIN,ÉTOFFE,6)
def tapis(m,x,y,z,w,l,colour=BLEU):
    m.taille_douce((x,y+.016,z),(w,.032,l),colour,ÉTOFFE,k=0,coupe=.012)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.055),y+.033,z),(.038,.004,l-.08),SOLEIL,ÉTOFFE)
        for i in range(max(1,round(w/.075))):
            xx=x+(i+.5-max(1,round(w/.075))/2)*w/max(1,round(w/.075))
            m.courbe([(xx,y+.019,z+s*l*.5),(xx+.008*sin(i),y+.009,z+s*(l*.5+.075))],.006,LIN,ÉTOFFE,6)
    for j in range(4):
        z0=z+(j-1.5)*l/5
        for s in (-1,1):
            m.face([(x,y+.034,z0),(x+s*.21,y+.034,z0+.12),(x+s*.31,y+.034,z0),(x+s*.21,y+.034,z0-.12)],MIEL,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"b8c2bd",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"a8b8b2",VITRE)
from charpente_logis import point
class BaieVent(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Atelier des ailes de toile","Cite6, cerfs-volants et fanions",SEUIL,DEHORS,ambiance="boutique",recul=1.46)
    d.plan.update(superpose=True,court="Ailes de toile",largeur_entree=1.46,largeur_sortie=1.46,portee=2.90,accueil=1.40,eclairage={"fond":"a0a9aa","ambiant":"e7dbc8","energie":.27,"brume":"a6b5b1","densite":.002,"lueur":.32})
    sx,sy,sz=.835555576,1.016191483,.839655147
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dccfb7",.72),(1,H,U-.22,"c8cebd",.84)):
        for cote in range(4):
            n=5 if cote==0 else 4 if cote==2 else 2
            width=13.903644785 if cote%2==0 else 8.598068701;scale=sx if cote%2==0 else sz
            baies=[]
            for i in range(n):
                u=-(i+.5-n/2)*width/n
                if cote==0 and niveau==0 and i==n//2:continue
                typ="clos" if (i+6*4+cote*5+niveau*3)%11==3 else "depoli"
                wy=(1.937 if niveau==0 else 4.031+1.548)*sy-y
                baies.append(BaieVent(u,min(1.37*scale,width/n*.426),wy,(1.481 if niveau==0 else 1.376)*sy,typ,f"Vent{niveau}{int(cote%2)}"+typ.title(),VERT))
            if cote==0 and niveau==0:baies.append(huis(0,1.888355602,2.786397045,ferme=True,modele="PorteVent",couleur=CHENE))
            ox,oz,w,a=((0,R,2*B,pi),(B,(R+F)/2,R-F,pi/2),(0,F,2*B,0),(-B,(R+F)/2,R-F,-pi/2))[cote]
            mur(d,ox,oz,w,ht,y=y,a=a,baies=baies,ton=col,bois=CHENE,lambris=lambris,ep=.19)
    # Cap mural sous plafond dès V1. 5 mm de recouvrement local, sans Appuis.
    bot=H+U-.225;top=H+U-.147;cy=(bot+top)/2;ht=top-bot
    m=d.lot("Pans")
    for zz in (R,F):m.bloc((0,cy,zz),(2*B,ht,.19),"c8cebd",CHAUX)
    for xx in (-B,B):m.bloc((xx,cy,(R+F)/2),(.19,ht,R-F),"c8cebd",CHAUX)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("b0b1a3","bfc0b0","a5ab9e","c0b49a"),module=(.82,.59),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(3.80,-3.80,-7.12,1.50),teinte=MIEL,lames=("b49970","c2a883","ab9672","b9a17c"))
    # Seuil et palier des vues sont à l'extérieur de l'enveloppe de volée.
    d.plan["vues"]["montee"][0]=4.94;d.plan["vues"]["descente"][0]=-4.94
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz
        # Precision du collider: AABB des sommets réellement transformés, marge 16 mm.
        pts=[(x+cos(a)*q[0]+sin(a)*q[1],y+q[2],z+sin(a)*q[0]-cos(a)*q[1]) for q in d.lots["Serie"+n].sommets]
        lo=[min(q[i]for q in pts)-.016 for i in range(3)];hi=[max(q[i]for q in pts)+.016 for i in range(3)]
        lo[1]=max(y,lo[1])
        if n=="LitAiles":
            # Boîte V7 native, conservée à l'identique ; nouveaux textiles intégralement dedans.
            centre=(-3.360004738569259,H+1.418999997138977/2,-3.684999995231628)
            taille=(1.9417030758857723,1.418999997138977,2.382000143051147)
            assert all(centre[i]-taille[i]/2<=lo[i]+1e-8 and hi[i]<=centre[i]+taille[i]/2+1e-8 for i in range(3))
            d.bloc(centre,taille)
        else:
            d.bloc(tuple((v+w)/2 for v,w in zip(lo,hi)),tuple(w-v for v,w in zip(lo,hi)))
        d.repere(station[0],station[1],station[2],y)
    meuble("AilesExposees",(4.82,0,-2.72),pi/2,rack,(4.10,2.68,.92),("Ailes",3.42,-2.72))
    meuble("GabaritAssemblage",(-3.04,0,-2.91),0,assembly,(2.81,1.23,1.48),("Assemblage",-3.04,-1.45))
    meuble("TissusVent",(-5.71,0,-5.30),-pi/2,textile,(2.65,2.15,.82),("Toiles",-4.51,-5.30))
    meuble("BobinesVent",(5.46,0,-5.67),pi/2,spoolbench,(2.10,1.25,.82),("Fils",4.25,-5.67))
    tapis(d.lot("TapisBoutique"),.13,0,-2.15,1.67,2.88,VERT)
    meuble("LitAiles",(-3.36,H,-3.68),0,bed,(1.96,1.54,2.35),("Logis",-1.92,-3.68))
    meuble("ChevetAiles",(-5.30,H,-3.23),0,chevet,(.85,1.16,.66),("Chevet",-5.30,-2.36))
    meuble("CoffreAiles",(-5.62,H,-5.50),-pi/2,chest,(1.61,1.10,.85),("Linge",-4.48,-5.50))
    meuble("RepasAiles",(3.53,H,-2.82),0,meal,(1.73,1.20,1.95),("Repas",3.53,-1.47))
    meuble("BureauAiles",(5.37,H,-5.18),pi/2,desk,(1.70,1.39,1.92),("Carnet",3.72,-5.18))
    meuble("BancPriveAiles",(-3.36,H,-2.03),0,bench,(1.60,.78,.50),("Banc",-2.23,-2.03))
    with d.lot("TableauPrive").repere(-1.43,H+1.69,R-.153,pi):tableau(d.lots["TableauPrive"])
    tapis(d.lot("TapisCouple"),-1.98,H,-3.53,1.06,2.48,BLEU)
    tapis(d.lot("TapisRepas"),3.53,H,-2.82,2.20,2.68,VERT)
    for y,ceil,poses in ((0,H-.26,((4.1,-2.72,1.42),(-3.04,-2.91,1.55),(-4.65,-5.3,1.08),(4.36,-5.67,1.22),(0,-4.01,1.18))),
                          (H,H+U-.25,((-3.36,-3.68,1.25),(-4.52,-3.23,1.10),(-4.48,-5.50,.95),(3.53,-2.82,1.47),(3.72,-5.18,1.20),(0,-3.65,1.08)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.40,ceil,taille=.32,teinte="f9e3b9",niveau=e,rayon=4.35)
    # Arrivée réelle orientée vers la collection et non le flanc escalier.
    d.plan["orientation_accueil"]=-atan2(4.82,1.32)
    for nom,pos,target,fov,level in (
        ("arrivee",(0,1.67,-1.40),(4.82,1.56,-2.72),70,0),
        ("collection",(2.40,1.67,-2.72),(4.82,1.57,-2.72),78,0),
        ("losange",(3.12,1.67,-3.92),(4.82,1.65,-3.92),50,0),
        ("hirondelle",(3.12,1.67,-2.72),(4.82,1.61,-2.72),50,0),
        ("fleur",(3.12,1.67,-1.50),(4.82,1.60,-1.50),50,0),
        ("assemblage",(-2.10,1.67,-1.45),(-3.04,1.11,-2.91),69,0),
        ("ouvrage",(-3.04,1.67,-1.45),(-3.04,1.04,-2.91),53,0),
        ("toiles",(-3.80,1.67,-5.30),(-5.71,1.12,-5.3),70,0),
        ("fils",(4.25,1.67,-5.67),(5.46,1.01,-5.67),65,0),
        ("logis_general",(0,H+1.67,-1.75),(-3.36,H+.90,-3.68),76,1),
        ("logis",(-1.92,H+1.67,-3.68),(-3.36,H+.79,-3.68),71,1),
        ("chevet",(-5.30,H+1.67,-2.36),(-5.3,H+.76,-3.23),58,1),
        ("linge",(-4.48,H+1.67,-5.50),(-5.62,H+.84,-5.50),61,1),
        ("banc",(-2.23,H+1.67,-2.03),(-3.36,H+.58,-2.03),65,1),
        ("souvenir",(-1.43,H+1.67,-1.65),(-1.43,H+1.69,R-.153),48,1),
        ("repas",(3.53,H+1.67,-1.47),(3.53,H+.96,-2.82),65,1),
        ("carnet",(3.72,H+1.67,-5.18),(5.37,H+.98,-5.18),62,1),
        ("joint",(0,H+1.67,-3.50),(-5.90,H+U-.18,-7.95),67,1),
    ):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.40],[3.42,-1.40],[3.42,-2.72],[3.42,-5.15],[4.25,-5.15],[4.25,-5.67],[4.25,-7.12],[4.94,-7.12],[3.8,-7.12],[-3.8,-7.12,H],[-4.94,-7.12,H],[-4.48,-7.12,H],[-4.48,-5.90,H],[-4.48,-5.50,H],[-4.48,-5.90,H],[-1.92,-5.90,H],[-1.92,-3.68,H],[-1.92,-2.03,H],[-2.23,-2.03,H],[-1.92,-2.03,H],[-1.92,-1.27,H],[-5.30,-1.27,H],[-5.30,-2.36,H],[-5.30,-1.27,H],[1.80,-1.27,H],[3.53,-1.47,H],[1.80,-1.47,H],[1.80,-5.18,H],[3.72,-5.18,H],[1.80,-5.18,H],[1.80,-5.90,H],[-4.48,-5.90,H],[-4.48,-7.12,H],[-4.94,-7.12,H],[-3.80,-7.12,H],[3.8,-7.12],[4.94,-7.12],[4.25,-7.12],[4.25,-5.67],[1.17,-5.67],[-4.51,-5.67],[-4.51,-5.30],[-4.51,-5.67],[-1.14,-5.67],[-1.14,-1.45],[-3.04,-1.45],[0,-1.40]]
    return d
def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1]);mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats)for o in piece.lots.values()];exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001";livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,7),15.,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print("CONTACTS",json.dumps(CONTACTS,ensure_ascii=False),flush=True)
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
