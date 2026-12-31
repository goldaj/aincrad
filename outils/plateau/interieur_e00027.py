"""E00027 - Logis des sonorités de bois, invention non canonique, silencieuse."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00027";ID=100027;SCENE="E00027";NOM="Logis des sonorités de bois"
W,D=18.368711033,10.354758444;H,H2=4.371527615,3.638065529
ANCHOR=(2401.148156433,1209.857635193);NORMAL=(-.560494484,.828158157)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6d9bb";MAUVE="867189";PRUNE="5a4d64";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b57b5f";FERNOIR="44413f";PIERRE="c4b197"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("b49b87","baa58e","c5ae98","bd9d85","ac917d")
def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f4d18c",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)
class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:super().verifier()
        finally:self.plan["id"]=ID

def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/3.737
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+4+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and ((cote,n,i) in {(0,0,0),(0,0,4),(2,0,0),(2,0,3),(3,0,1),(3,0,0),(0,1,1),(0,2,3),(2,1,3),(2,2,0),(1,1,0),(1,2,1)}):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          MAUVE if n==0 else TERRE)
def tremie(d,y,x0,x1,z0,z1,ton):
    sol(d,X0,X1,z1,Z0,y=y,teintes=ton)
    sol(d,X0,x0,z0,z1,y=y,teintes=ton)
    sol(d,x1,X1,z0,z1,y=y,teintes=ton)
    sol(d,X0,X1,Z1,z0,y=y,teintes=ton)
    m=d.lot("BalustresRosacesEtPin","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.494788878,3.207580605,ferme=True,modele="Sonorites",couleur=PRUNE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE if n else "ead9c5",bois=MAUVE if n==0 else TERRE,lambris=1.04 if n==0 else .76,ep=.19)
    sol(d,X0,-2.8,Z1,Z0,teintes=PLANCHES)
    sol(d,-2.8,2.8,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.56,.52))
    sol(d,2.8,X1,Z1,Z0,teintes=("b49b77","c4ae8a","bb9e7a","c7b698"))
    mid=(Z1+Z0)/2;dl=Z0-Z1
    mur(d,-2.8,mid,dl,H-.33,a=pi/2,cloison=True,ep=.18,bois=MAUVE,lambris=.94,
        baies=[huis(1.83,1.94,2.54,modele="Atelier"),huis(-2.10,1.84,2.53,modele="Reserve")])
    # Grand salon au rez, hauteur habillée de charpentes et d'ornements.
    pied=-1.60;sommet=6.50;ZA=-8.50;ZB=-5.85;e=.87
    tremie(d,H,pied,sommet,ZA-e,ZA+e,PLANCHES)
    escalier(d,pied,sommet,ZA,1.54,H,n=23,ouvert=False,retour=None,couleur=MAUVE)
    tremie(d,H+H2,pied,sommet,ZB-e,ZB+e,PLANCHES)
    escalier(d,sommet,pied,ZB,1.54,H+H2,bas=H,n=20,ouvert=False,retour=None,couleur=TERRE)
    # Panneaux de la cage ornés en relief mince, au-dehors de la main courante.
    m=d.lot("DecorCordesSoubassement","Charpente")
    for z,y,hh,a in ((ZA,0,H,0),(ZB,H,H2,pi)):
        for i in range(7):
            u=i*.97+.85;x=(pied+u if a==0 else sommet-u)
            h=hh*u/(sommet-pied)
            if h>.6:
                m.bloc((x,y+h*.34,z+.827),(.54,h*.42,.044),melange(MAUVE,.85+.05*i),BOIS)
                pts=[(x-.25+k*.062,y+h*.33+.063*sin(k*.86+i),z+.86) for k in range(9)]
                m.courbe(pts,.012,PIN,BOIS,6)
    poutres(d,X0,X1,ZA+e+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.88,aisseliers=True)
    poutres(d,X0,X1,ZB+e+.15,Z0,H+H2-.30,fermer=False,ton=NOYER,portee=1.84,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+2*H2-.18,fermer=True,ton=NOYER,portee=1.77,aisseliers=False)
    # L'étage 1 contient cabinet privé et salon haut; étage 2 chambres distinctes.
    for n,y in ((1,H),(2,H+H2)):
        mur(d,-2.8,mid,dl,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=MAUVE if n==1 else TERRE,lambris=.73,
            baies=[huis(1.83,1.70,2.36,modele=f"Cabinet{n}"),huis(-2.03,1.70,2.36,modele=f"Arriere{n}")])
        mur(d,(X0-2.8)/2,-5.22,-2.8-X0,H2-.20,y=y,cloison=True,ep=.18,bois=TERRE,lambris=.73,
            baies=[huis(1.56,1.55,2.34,modele=f"PassagePrivé{n}")])
        mur(d,2.9,-2.47,4.58,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=TERRE,lambris=.76,
            baies=[huis(.13,1.70,2.34,modele=f"Salon{n}")])

def instrument(m,ton,forme):
    """Instrument imaginaire acoustique : caisse facettée, manche, cordes visuelles.
    Aucun accord, aucune mélodie ni son généré."""
    w=.26 if forme==0 else .205
    h=.43 if forme==0 else .51
    contour=[(0,-h),(-w*.68,-h*.86),(-w,-h*.44),(-w*.83,-h*.06),(-w*.57,h*.20),(-w*.78,h*.47),(-w*.56,h*.80),(0,h),
             (w*.56,h*.80),(w*.78,h*.47),(w*.57,h*.20),(w*.83,-h*.06),(w,-h*.44),(w*.68,-h*.86)]
    front=[(u,v,.078) for u,v in contour];back=[(u,v,-.078)for u,v in contour]
    for i in range(len(contour)):
        j=(i+1)%len(contour)
        m.face([back[i],back[j],front[j],front[i]],melange(NOYER,.95+.11*(i%3)),BOIS)
        # triangles form ribs and smooth front/back surfaces.
        m.face([(0,0,.088),front[i],front[j]],melange(ton,.90+.13*(i%3)),BOIS)
        m.face([(0,0,-.087),back[j],back[i]],NOYER,BOIS)
        m.poutre((front[i][0]*.91,front[i][1]*.95,.091),(front[j][0]*.91,front[j][1]*.95,.091),.008,PIN,BOIS)
    m.taille_douce((0,h+.25,.03),(.083,.58,.095),NOYER,BOIS,coupe=.012)
    m.bloc((0,h+.25,.086),(.076,.57,.018),PRUNE,BOIS)
    m.taille_douce((0,h+.54,.025),(.11,.18,.09),NOYER,BOIS,coupe=.028,k=2)
    for k in (-1,1):
        for j in range(3):
            y=h+.49+j*.042
            m.poutre((k*.038,y,.026),(k*.077,y,.026),.019,CUIVRE,LAITON)
            m.boule((k*.078,y,.026),(.034,.024,.021),PIN,BOIS,10,5)
    m.disque(0,.085,.092,.080,PRUNE,BOIS,22,.009)
    cercle(m,(0,.085,.101),(1,0,0),(0,1,0),.087,.009,CUIVRE,LAITON,20)
    m.bloc((0,-h*.58,.11),(w*.73,.047,.061),NOYER,BOIS)
    for i in range(4):
        u=(i-1.5)*.014
        m.poutre((u,-h*.60,.144),(u*.82,h+.59,.112),.003,CORDE,LAITON)
    if forme:
        for i in (-1,1):
            m.courbe([(i*.11,-.22,.101),(i*.15,-.13,.101),(i*.11,-.05,.101)],.014,PRUNE,BOIS,7)
def stand(m,ton,forme):
    # Support posé, orienté vers salle ; instrument haut n'est jamais suspendu dans le passage.
    for k in (-1,1):
        m.poutre((k*.29,0,.20),(k*.20,.52,-.10),.063,NOYER,BOIS)
        m.poutre((k*.29,0,-.23),(k*.17,.53,-.10),.063,NOYER,BOIS)
    m.poutre((-.23,.16,.17),(.23,.16,.17),.053,NOYER,BOIS)
    m.bloc((0,.41,-.09),(.18,.75,.12),NOYER,BOIS)
    with m.repere(0,.68,.01):instrument(m,ton,forme)
def poser_instrument(d,x,z,y,a,ton,forme):
    d.bloc((x,y+1.01,z),(.64,2.02,.62))
    d.serie("InstrumentSupport"+ton+str(forme),(x,y,z),a,stand,ton,forme)

def atelier_lutherie(d):
    m=d.lot("EtabliCourbesLutherie","Mobilier")
    with place(d,m,-5.66,-3.12,0,3.34,1.31,1.01,0):
        for s in (-1,1):
            for k in (-1,1):
                m.taille_douce((s*1.41,.43,k*.46),(.22,.84,.19),NOYER,BOIS,coupe=.042)
            m.poutre((s*1.40,.25,-.46),(s*1.40,.25,.46),.14,PIN,BOIS)
        m.bloc((0,.28,0),(3.1,.12,1.12),NOYER,BOIS)
        m.taille_douce((0,.92,0),(3.33,.18,1.31),PIN,BOIS,coupe=.031)
        # Plaque de bois brute et petite maquette de caisse ; outils analogiques.
        m.bloc((-.65,1.031,-.04),(1.05,.065,.51),LIN,BOIS)
        m.boule((-.65,1.10,-.04),(.39,.085,.20),PIN,BOIS,19,9)
        m.bloc((-.15,1.10,-.04),(.46,.076,.085),NOYER,BOIS)
        for j in range(4):
            u=.54+j*.18
            m.poutre((u,1.036,-.32),(u-.045,1.036,.02),.019,FERNOIR,FER)
            m.boule((u-.045,1.038,.02),(.032,.024,.071),NOYER,BOIS,10,6)
        for i in range(3):
            m.poutre((-.93+i*.16,1.08,.40),(-.70+i*.16,1.08,.26),.018,PIN,BOIS)
        vase(m,1.31,1.02,.16,.17,TERRE,anse=True)
        for s in (-1,1):
            with m.repere(s*.91,.348,0):panier(m,.28,.32,anse=True,charge="pommes",teinte=CORDE)
    m=d.lot("TabouretLuthierTresse","Mobilier")
    with place(d,m,-5.66,-4.58,0,.65,.65,.63,0):
        for i in range(4):
            a=i*tau/4+.48
            m.poutre((.25*cos(a),.02,.25*sin(a)),(.22*cos(a),.48,.22*sin(a)),.067,NOYER,BOIS)
        profil(m,0,.48,0,[(0,.25),(.068,.31),(.10,.29)],PIN,BOIS,15)
        for j in range(5):
            r=.22-j*.032
            pts=[(r*cos(i*tau/24),.591+.004*sin(i*1.2),r*sin(i*tau/24)) for i in range(25)]
            m.courbe(pts,.012,LIN,ÉTOFFE,6,cap=False)

def etagere(m,ton,genre):
    w=2.45
    m.taille_douce((0,.18,0),(w,.35,.72),NOYER,BOIS,coupe=.035)
    m.bloc((0,1.35,-.32),(w-.17,1.96,.07),NOYER,BOIS)
    for s in (-1,1):
        m.taille_douce((s*1.12,1.20,-.26),(.18,2.38,.22),PIN,BOIS,coupe=.034)
        m.taille_douce((s*1.12,1.20,.31),(.18,2.38,.19),PIN,BOIS,coupe=.034)
    for y in (.40,1.01,1.63,2.34):
        m.taille_douce((0,y,0),(w,.12,.72),PIN,BOIS,coupe=.022)
        m.bloc((0,y,.36),(w-.11,.037,.031),CUIVRE,LAITON)
    if genre==0:
        # rangées de cahiers fictifs, volumes irréguliers et des vides;
        # pas de notes musicales ni texte d'un livre existant.
        for k in range(3):
            y=.47+k*.61
            for j in range(8):
                if (j+2*k)%7==0:continue
                u=(j-3.5)*.27;h=.32+.10*sin(j*1.3+k)
                m.taille_douce((u,y+h*.5,-.05),(.18,h,.48),(ton,TERRE,LIN,NOYER)[(j+k)%4],BOIS,coupe=.015)
                for i in range(2):
                    m.bloc((u,y+h*(.32+.3*i),.197),(.13,.027,.014),CUIVRE,LAITON)
def casier_tissu(m,ton):
    for k in range(3):
        m.taille_douce((0,.039+k*.064,0),(.38-.02*k,.065,.37-.018*k),melange(ton,.94+.06*k),ÉTOFFE,coupe=.023)
        m.bloc((0,.041+k*.064,.184-.009*k),(.29,.011,.012),MAUVE,ÉTOFFE)
def casier_panier(m,ton):
    profil(m,0,0,0,[(0,.095),(.05,.13),(.15,.16),(.18,.165)],ton,BOIS,14)
    for k in range(4):
        r=.119+k*.015;y=.037+k*.043
        pts=[(r*cos(i*tau/20),y+.008*sin(i*1.57),r*sin(i*tau/20)) for i in range(21)]
        m.courbe(pts,.012,melange(ton,1.08 if k%2 else .86),ÉTOFFE,5,cap=False)
    for i in range(12):
        a=i*tau/12
        m.poutre((.10*cos(a),.018,.10*sin(a)),(.168*cos(a),.18,.168*sin(a)),.009,NOYER,BOIS)
    for j in range(3):
        a=j*tau/3
        m.boule((.072*cos(a),.20,.072*sin(a)),(.061,.049,.058),LIN if j%2 else TERRE,ÉMAIL,11,6)
def placer_etagere(d,x,z,y,a,ton,genre):
    w=2.45;prof=.72;c,s=abs(cos(a)),abs(sin(a))
    d.bloc((x,y+1.20,z),(w*c+prof*s,2.40,w*s+prof*c))
    d.serie("EtagereSonorites"+ton+str(genre),(x,y,z),a,etagere,ton,genre)
    if genre:
        for k in range(3):
            for j in range(4):
                u=(j-1.5)*.51;v=.47+k*.61
                px=x+u*cos(a);pz=z+u*sin(a)
                if (j+k)%2:
                    couleur=LIN if j%2 else ton
                    d.serie("LingeCasier"+couleur,(px,y+v,pz),a,casier_tissu,couleur)
                else:
                    d.serie("PanierCasier"+CORDE,(px,y+v,pz),a,casier_panier,CORDE)

def fauteuil(m,ton,forme):
    w=.88 if forme else .96
    for s in (-1,1):
        for k in (-1,1):
            m.taille_douce((s*w*.42,.26,k*.35),(.14,.51,.14),NOYER,BOIS,coupe=.034)
        m.courbe([(s*w*.45,.45,.36),(s*w*.48,.74,.15),(s*w*.43,.78,-.31)],.051,NOYER,BOIS,8)
        m.poutre((s*w*.44,.47,-.34),(s*w*.44,1.23,-.38),.072,PIN,BOIS)
    m.taille_douce((0,.47,0),(w,.17,.80),NOYER,BOIS,coupe=.028)
    m.boule((0,.60,.015),(w*.43,.13,.35),ton,ÉTOFFE,19,9)
    m.boule((0,.94,-.30),(w*.42,.34,.15),ton,ÉTOFFE,20,10)
    for j in range(5):
        u=((j+.5)/5-.5)*w*.77
        m.boule((u,.98,-.161),(.022,.028,.018),CUIVRE,BOIS,10,5)
def siege(d,x,z,y,a,ton,forme):
    d.bloc((x,y+.57,z),(1.10,1.14,1.10))
    d.serie("FauteuilRosace"+ton+str(forme),(x,y,z),a,fauteuil,ton,forme)
def table_basse(d,x,z,y):
    m=d.lot("TableBasseRosaceMarqueterie","Mobilier")
    with place(d,m,x,z,y,1.34,1.34,.71,0):
        for i in range(3):
            a=i*tau/3+.26
            m.courbe([(.47*cos(a),.035,.47*sin(a)),(.24*cos(a),.32,.24*sin(a)),(.46*cos(a),.58,.46*sin(a))],.086,NOYER,BOIS,9)
        profil(m,0,.58,0,[(0,.61),(.08,.67),(.133,.62)],PIN,BOIS,16)
        for j in range(10):
            a=j*tau/10
            pts=[(.13*cos(a),.719,.13*sin(a)),(.39*cos(a-.14),.719,.39*sin(a-.14)),(.53*cos(a),.719,.53*sin(a)),(.39*cos(a+.14),.719,.39*sin(a+.14))]
            m.face(pts,MAUVE if j%2 else TERRE,BOIS)
        with m.repere(0,.722,0):panier(m,.23,.26,anse=True,charge="pommes",teinte=CORDE)
def pupitre(d,x,z,y,a):
    m=d.lot("PupitreInclineSansNotation","Mobilier")
    with place(d,m,x,z,y,.94,.79,1.45,a):
        for k in (-1,1):
            m.poutre((k*.31,.04,.22),(0,.88,0),.076,NOYER,BOIS)
            m.poutre((k*.31,.04,-.24),(0,.88,0),.076,NOYER,BOIS)
        m.poutre((0,.65,0),(0,1.33,-.15),.077,NOYER,BOIS)
        # support incliné avec deux pages vierges et équerres; aucune partition.
        pts=[(-.39,1.07,.23),(.39,1.07,.23),(.39,1.43,-.14),(-.39,1.43,-.14)]
        m.face(pts,PIN,BOIS);back=[(u,v-.023,w-.019)for u,v,w in pts];m.face(list(reversed(back)),NOYER,BOIS)
        for i in range(4):j=(i+1)%4;m.face([pts[i],back[i],back[j],pts[j]],NOYER,BOIS)
        m.poutre((-.41,1.07,.245),(.41,1.07,.245),.055,NOYER,BOIS)
        for s in (-1,1):
            corners=[(s*.035,1.10,.212),(s*.32,1.10,.212),(s*.32,1.38,-.085),(s*.035,1.38,-.085)]
            m.face(corners,LIN,ÉTOFFE)

def rosace(d,x,y,z,a,r,ton):
    m=d.lot("RosacesMuralesAjour","Décors")
    with m.repere(x,y,z,a):
        m.disque(0,0,.021,r,NOYER,BOIS,26,.046)
        cercle(m,(0,0,.058),(1,0,0),(0,1,0),r*.87,.017,CUIVRE,LAITON,28)
        for j in range(12):
            q=j*tau/12
            pts=[(r*.16*cos(q),r*.16*sin(q),.065),(r*.55*cos(q-.12),r*.55*sin(q-.12),.065),(r*.71*cos(q),r*.71*sin(q),.067),(r*.55*cos(q+.12),r*.55*sin(q+.12),.065)]
            m.face(pts,ton if j%2 else LIN,BOIS)
        m.boule((0,0,.081),(r*.11,r*.11,.025),CUIVRE,BOIS,14,7)
def frise(d,x,y,z,a,w):
    m=d.lot("FriseCourbesEtRosaces","Décors")
    with m.repere(x,y,z,a):
        for i in range(6):
            u=((i+.5)/6-.5)*w
            m.taille_douce((u,0,0),(w/6-.018,.24,.051),PIN,BOIS,coupe=.014)
            pts=[(u-.10+k*.033,.065*sin(k*.92+i),.038) for k in range(7)]
            m.courbe(pts,.013,PRUNE,BOIS,6)

def lit(d,x,z,y,a,grand,ton):
    m=d.lot("LitRosaceTeteArrondie","Mobilier")
    w=1.76 if grand else 1.15;L=2.12 if grand else 1.94
    with place(d,m,x,z,y,w+.17,L+.15,1.39,a):
        for s in (-1,1):
            for k in (-1,1):
                h=1.31 if k<0 else .72
                m.taille_douce((s*w*.49,h*.5,k*L*.47),(.15,h,.15),NOYER,BOIS,coupe=.032)
                m.boule((s*w*.49,h+.04,k*L*.47),(.10,.12,.10),PIN,BOIS,12,7)
            m.taille_douce((s*w*.48,.32,0),(.15,.26,L),NOYER,BOIS,coupe=.03)
        m.bloc((0,.45,0),(w-.1,.22,L-.15),LIN,ÉTOFFE)
        for j in range(7):
            u=((j+.5)/7-.5)*w*.91
            m.boule((u,.60,L*.21),(w*.072,.087,L*.245),melange(ton,.89+.12*sin(j*1.2)),ÉTOFFE,16,8)
        for s in (-1,1):
            m.boule((s*w*.22,.625,-L*.27),(w*.205,.135,.26),IVOIRE,ÉTOFFE,18,9)
        m.taille_douce((0,.89,-L*.47),(w+.07,.72,.125),NOYER,BOIS,coupe=.036,k=2)
        cercle(m,(0,.92,-L*.47+.073),(1,0,0),(0,1,0),.21,.016,CUIVRE,LAITON,18)
        for j in range(7):
            q=j*tau/7
            m.poutre((0,.92,-L*.47+.077),(.15*cos(q),.92+.15*sin(q),-L*.47+.077),.013,CUIVRE,LAITON)
        m.bloc((0,.59,L*.48),(w+.07,.28,.13),MAUVE,BOIS)
def commode(d,x,z,y,a):
    m=d.lot("CommodeCourbesMauve","Mobilier")
    with place(d,m,x,z,y,1.99,.70,1.13,a):
        m.taille_douce((0,.51,0),(1.94,.95,.66),PIN,BOIS,coupe=.041,k=2)
        m.taille_douce((0,1.035,0),(2.0,.185,.70),NOYER,BOIS,coupe=.025)
        for j in range(3):
            h=.30+j*.28
            for s in (-1,1):
                m.taille_douce((s*.44,h,.347),(.84,.24,.06),MAUVE,BOIS,coupe=.027)
                cercle(m,(s*.44,h,.393),(1,0,0),(0,1,0),.044,.009,CUIVRE,LAITON,12)
        with m.repere(-.48,1.13,0):linge(m,.64,.41,3)
        vase(m,.51,1.13,-.09,.28,TERRE,anse=True)

def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisRosacesBriqueMauve","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.013,0),(w,.026,l),LIN,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.06),.033,0),(.048,.014,l-.05),ton,ÉTOFFE)
            m.bloc((0,.033,s*(l*.5-.06)),(w-.15,.014,.067),ton,ÉTOFFE)
        for i in range(3):
            for j in range(4):
                u=(i-1)*w*.28;v=(j-1.5)*l*.21
                for k in range(5):
                    a=k*tau/5
                    pts=[(u,.041,v),(u+.19*cos(a-.16),.041,v+.17*sin(a-.16)),(u+.25*cos(a),.041,v+.21*sin(a)),(u+.19*cos(a+.16),.041,v+.17*sin(a+.16))]
                    m.face(pts,ton if k%2 else TERRE,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison de la cité, E00027",ANCHOR,NORMAL,ambiance="ferme",recul=2.15)
    d.plan.update(court="Sonorités de bois",superpose=True,largeur_entree=1.04,largeur_sortie=1.02,portee=2.97,accueil=2.12,
        axe=[[0,0],[0,-2.12],[0,-4.65]],eclairage={"fond":"d8c6b7","ambiant":"e7ddcd","energie":.45,"brume":"c6bcb5","densite":.0024,"lueur":.35})
    architecture(d)
    atelier_lutherie(d)
    placer_etagere(d,-7.70,-7.4,0,-pi/2,MAUVE,1)
    poser_instrument(d,-7.44,-1.23,0,pi,PIN,0)
    poser_instrument(d,-6.32,-1.20,0,pi,TERRE,1)
    rosace(d,-2.67,2.40,-1.17,-pi/2,.45,TERRE)
    frise(d,-2.67,2.18,-5.08,-pi/2,1.39)
    siege(d,5.2,-1.30,0,pi,MAUVE,0)
    siege(d,6.91,-3.52,0,-pi/2,TERRE,1)
    table_basse(d,5.0,-3.20,0)
    pupitre(d,7.22,-1.24,0,pi)
    placer_etagere(d,7.96,-6.55,0,pi/2,MAUVE,0)
    poser_instrument(d,6.20,-5.7,0,0,TERRE,0)
    rosace(d,8.94,2.46,-5.15,pi/2,.47,MAUVE)
    tapis(d,0,-3.2,0,2.27,4.10,MAUVE)
    tapis(d,5.3,-3.0,0,3.51,3.62,TERRE)
    # Niveau intermédiaire : salon d'étude privé et coffre de manuscrits fictifs.
    placer_etagere(d,-7.36,-1.0,H,pi,MAUVE,0)
    pupitre(d,-5.74,-2.85,H,pi)
    poser_instrument(d,-6.95,-3.72,H,0,PIN,1)
    poser_instrument(d,-7.27,-7.63,H,0,TERRE,0)
    placer_etagere(d,-7.33,-8.79,H,0,TERRE,1)
    siege(d,5.5,-1.48,H,pi,TERRE,0)
    siege(d,7.30,-3.60,H,-pi/2,MAUVE,1)
    table_basse(d,5.48,-3.22,H)
    tapis(d,-5.95,-3.04,H,2.70,2.53,MAUVE)
    tapis(d,5.52,-2.97,H,2.72,2.91,TERRE)
    rosace(d,3.03,H+2.28,-.90,-pi/2,.29,MAUVE)
    # Dernier niveau : séjour calme et couchage, palettes différentes.
    lit(d,-6.45,-1.94,H+H2,pi,True,MAUVE)
    commode(d,-8.15,-3.70,H+H2,-pi/2)
    lit(d,-6.88,-8.22,H+H2,0,False,TERRE)
    placer_etagere(d,-8.15,-7.08,H+H2,-pi/2,MAUVE,1)
    lit(d,5.93,-1.88,H+H2,pi,True,TERRE)
    commode(d,8.25,-3.85,H+H2,pi/2)
    pupitre(d,6.02,-8.72,H+H2,0)
    poser_instrument(d,7.63,-8.78,H+H2,0,PIN,0)
    tapis(d,-5.21,-3.88,H+H2,2.50,1.63,TERRE)
    tapis(d,0,-3.20,H+H2,2.49,4.1,MAUVE)
    # Lumières en zones, divers art directions visibles sans saturation nocturne.
    for x,z,y,plafond,ton,r,energie in [(-5.65,-3.0,0,H,"f4e3bc",5.5,1.85),(-6.31,-7.15,0,H,"ffd9a9",4.55,1.72),
        (0,-3.6,0,H,"f2e6cc",5.65,1.82),(5.7,-3.23,0,H,"efddc4",5.5,1.76),(7.15,-6.5,0,H,"f2dfc5",4.4,1.65),
        (-6.22,-3.25,H,H+H2,"f0e2c0",4.80,1.72),(-6.44,-7.14,H,H+H2,"f5dcba",4.6,1.65),
        (0,-3.05,H,H+H2,"eadfd1",5.25,1.62),(5.75,-3.0,H,H+H2,"e9d8bd",5.0,1.72),
        (-6.25,-3.15,H+H2,H+2*H2,"f5e1c7",4.76,1.72),(-6.65,-7.36,H+H2,H+2*H2,"f2d8be",4.45,1.66),
        (0,-3.26,H+H2,H+2*H2,"e8dcce",5.35,1.60),(5.82,-3.18,H+H2,H+2*H2,"f4dab9",4.75,1.68),
        (6.0,-8.2,H+H2,H+2*H2,"eadabf",4.3,1.58)]:
        suspension(d,x,z,plafond-.94,plafond-.22,taille=.43,rayon=r,niveau=energie,teinte=ton,mouvement=.42)
    stations=[("Entrée",0,-2.12,0),("Atelier",-3.55,-3.12,0),("Réserve",-5.50,-7.4,0),
      ("Salon",3.42,-3.2,0),("Collection",6.32,-4.65,0),("Pied volée",-2.25,-8.5,0),
      ("Palier",7.36,-8.5,H),("Étude",-4.52,-3.12,H),("Cahiers",-5.22,-7.35,H),("Salon haut",3.83,-3.15,H),
      ("Seconde volée",7.36,-5.85,H),("Galerie haute",-2.25,-5.85,H+H2),("Chambre",-4.42,-3.45,H+H2),
      ("Chambre arrière",-4.75,-7.5,H+H2),("Repos Est",3.9,-3.25,H+H2),("Lecture haute",5.84,-7.15,H+H2)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    vues=[("entree",0,-2.12,0,0,1.4,-5.8,73),("atelier",-3.55,-3.12,0,-5.66,1.22,-3.12,74),
      ("reserve",-5.5,-7.4,0,-7.7,1.3,-7.4,70),("salon",3.42,-3.2,0,5.0,.95,-3.2,74),
      ("collection",6.32,-4.65,0,7.96,1.45,-6.55,72),("montee",-2.25,-8.5,0,3.4,2.9,-8.5,74),
      ("palier",7.36,-8.5,H,3.72,H+1.1,-5.5,74),("etude",-4.52,-3.12,H,-5.74,H+1.15,-2.85,72),
      ("cahiers",-5.22,-7.35,H,-7.78,H+1.4,-8.70,73),("salon-haut",3.83,-3.15,H,5.48,H+.93,-3.22,74),
      ("seconde-montee",7.36,-5.85,H,1.0,H+2.2,-5.85,74),("galerie-haute",-2.25,-5.85,H+H2,0,H+H2+1.12,-3.2,73),
      ("chambre",-4.42,-3.45,H+H2,-6.45,H+1.12+H2,-1.94,74),("chambre-arriere",-4.75,-7.5,H+H2,-6.88,H+H2+1.12,-8.22,73),
      ("repos-est",3.90,-3.25,H+H2,5.93,H+H2+1.11,-1.88,74),("lecture-haute",5.84,-7.15,H+H2,6.02,H+H2+1.15,-8.72,72),
      ("sortie",0,-3.5,0,0,1.3,-.1,70)]
    for nom,x,z,y,tx,ty,tz,f in vues:d.vue(nom,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.12],[-2.15,-3.3],[-3.55,-3.3],[-3.55,-3.12],[-3.55,-4.85],[-3.72,-7.3],[-5.5,-7.4],[-3.72,-7.3],[-2.15,-7.3],[0,-4.7],[3.42,-3.2],[3.42,-4.82],[6.32,-4.65],[3.42,-4.82],[0,-5.4],[-2.25,-5.4],[-2.25,-8.5],[-1.6,-8.5,0],[6.5,-8.5,4.371527615],[7.36,-8.5,4.371527615],[7.36,-5.85,4.371527615],[7.36,-4.7,4.371527615],[3.83,-4.7,4.371527615],[3.83,-3.15,4.371527615],[2.18,-2.4,4.371527615],[-2.1,-3.3,4.371527615],[-4.52,-3.12,4.371527615],[-2.1,-3.3,4.371527615],[-2.1,-7.23,4.371527615],[-5.22,-7.35,4.371527615],[-2.1,-7.23,4.371527615],[-2.1,-3.3,4.371527615],[2.18,-2.4,4.371527615],[3.83,-3.15,4.371527615],[3.83,-4.7,4.371527615],[7.36,-4.7,4.371527615],[7.36,-5.85,4.371527615],[6.5,-5.85,4.371527615],[-1.6,-5.85,8.009593144],[-2.25,-5.85,8.009593144],[-2.1,-3.3,8.009593144],[-4.42,-3.45,8.009593144],[-2.1,-3.3,8.009593144],[-2.1,-7.23,8.009593144],[-4.75,-7.5,8.009593144],[-2.1,-7.23,8.009593144],[-2.1,-3.3,8.009593144],[2.18,-2.4,8.009593144],[3.9,-3.25,8.009593144],[7.38,-4.52,8.009593144],[7.38,-7.15,8.009593144],[5.84,-7.15,8.009593144],[7.38,-7.15,8.009593144],[7.38,-4.52,8.009593144],[3.9,-3.25,8.009593144],[2.18,-2.4,8.009593144],[-2.1,-3.3,8.009593144],[-2.25,-5.85,8.009593144],[-1.6,-5.85,8.009593144],[6.5,-5.85,4.371527615],[7.36,-5.85,4.371527615],[7.36,-8.5,4.371527615],[6.5,-8.5,4.371527615],[-1.6,-8.5,0],[-2.25,-8.5],[-2.25,-5.4],[0,-5.4],[0,-2.12]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00027");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
