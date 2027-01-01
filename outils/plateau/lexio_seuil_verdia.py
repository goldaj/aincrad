"""Le métier des vents à Verdia. Un pont d'observation et des vergers ouverts sur la prairie."""
from math import cos, sin, tau, pi, hypot
from random import Random

from fabrique_blender import (
    BLOC, BOIS, CUIVRE, FER, FRUIT, GRÈS, LAITON, PLEIN, ROC, TERRE,
    Y,ÉMAIL,ÉTOFFE, anneau, cable, cintre, disque,
    lanterne, melange, pale, point, radial, rosace)
from gradins_blender import balustrade,gradins,parcours
from karluin_rue import gerbe,pot
from stachion_auberge import bouquet,meuble,registre,relief,tasse
from stachion_rues import socle
from voilure_blender import toile_tendue
from relief_jeu import Relief

from lexio_seuil import (
    AZUR,BRONZE,CEDRE,CRAIE,CYAN,FEU,GIVRE,LAQUE,NUIT,OR,OCRE,PÊCHE,SABLE,
    TAUPE,TUILES,colonne,flacon,orienter,rosace_au_sol)
from lexio_seuil_ombrage import BANQUE,fleurir,planter,poser
from lexio_seuil_plan import (
    ÉTAGE,AXE_PONT,PORTÉE,RIVE,DEMI_LARGEUR,escalier,sites,
    sol_local,position,suspension,FLEUR,SOUBASSEMENT,CYLINDRE,GRENIER,corbeille,meules)

RUBIS="b13830"
ÉPIS="e8aa3b"
LAVANDE="8362a0"
PRUNE="553956"
SAUGE="6d9e67"
ROSE="d45160"
SOIE=(CYAN,GIVRE,ÉPIS,PÊCHE,TUILES,ROSE,LAVANDE)


class Jardin:
    def __init__(self,g,site,cle,nom):
        self.g,self.rep,self.cle=g,site,cle
        self.o=g.lot(cle,nom)
        self.d=g.lot(cle,"Proche"+nom)
        self.c=g.contact(cle,nom)
        self.v=point(site.u[0],0.,site.u[1])
        self.u=Y.cross(self.v)

    def pied(self,x,z,plus=0.):
        return self.p(x,sol_local(self.rep,x,z)+plus,z)

    def p(self,x,y,z):
        return point(*position(self.rep,x,y,z))

    def finir(self):
        self.g.ajouter(self.cle,self.o,self.d,self.c)


def pilotis(j,x,z,h):
    p=j.pied(x,z,-.247)
    q=j.p(x,h,z)
    o,d,c=j.o,j.d,j.c
    l=(q-p).length
    if l<.318:raise ValueError((x,z,"Pied hors sol"))
    o.fut(p,p+Y*.497,.332,.264,OCRE,BLOC,9)
    o.fut(p+Y*.316,q,.236,.182,LAQUE,BOIS,9)
    c.fut(p,q,.283,.178,LAQUE,PLEIN,7)
    for a in (p+Y*.497,q-Y*.172):
        disque(o,a,Y,.254,.118,BRONZE,LAITON,9)
        disque(d,a-Y*.113,Y,.231,.051,PÊCHE,LAITON,9)
    return p,q


def degré(j,t):
    o,d,c,u,v=j.o,j.d,j.c,j.u,j.v
    volée=escalier(j.rep,t)
    pts=[j.p(*q) for q in volée]
    z=t*RIVE
    trajet=gradins(o,c,pts,DEMI_LARGEUR*2.,teinte="d49a5e",socle=LAQUE,nez=OR,
                   bas=None,bord=.161)
    for s in (-1,1):
        balustrade(o,c,trajet,s*(DEMI_LARGEUR-.119),pierre=OCRE,metal=AZUR,
                   main=BRONZE,rythme=2.61,colonnes=False,bornes=True)
        for a,b in zip(pts,pts[1:]):
            w=v*s*(DEMI_LARGEUR-.118)
            o.poutre(a+w-Y*.392,b+w-Y*.392,.195,LAQUE)
            for i in range(1,8):
                q=a.lerp(b,i/8)+w
                o.fut(q+Y*.207,q+Y*.909,.021,.022,AZUR,FER,6)
                if i%2:disque(d,q+Y*.688,Y,.043,.082,OR,LAITON,7)
        for i in (0,2):
            a,b=pts[i],pts[i+1]
            for k in ((.556,.94) if i==0 else (.074,.538,.97)):
                q=a.lerp(b,k)
                x=volée[i][0]+k*(volée[i+1][0]-volée[i][0])
                p,m=pilotis(j,x,z+1.348*s,q.y-.378)
                for r in (-1,1):
                    l=min(.881,(m-p).length*.379)
                    o.poutre(m-Y*l,m+u*r*l*.913+Y*(.096+.309*r*l),.114,CEDRE)
        for r,q in enumerate((pts[0],pts[1],pts[2])):
            a=q+v*s*(DEMI_LARGEUR-.119)
            if r==1 or r==2 and t*s<0:continue
            o.fut(a+Y*.994,a+Y*1.375,.079,.067,BRONZE,LAITON,8)
            lanterne(d,a+Y*1.671,u,1.083,FEU)
    for a,b in zip(pts,pts[1:]):
        x=v*DEMI_LARGEUR
        c.face([a-x-Y*.466,a+x-Y*.466,b+x-Y*.466,b-x-Y*.466],TAUPE)
    q=j.p(AXE_PONT,ÉTAGE,z)
    socle(o,c,q-Y*.242,(6.06,.484,6.56),CEDRE,BOIS,u)
    for i in range(-10,11):
        a=q+v*.312*i
        pale(o,a+Y*.004,u,-v,6.046,.305,melange(OCRE,1.+.117*sin(i*2.84)),BOIS)
        for s in (-1,1):
            disque(d,a+Y*.008+u*(2.727*s),Y,.016,.014,BRONZE,FER,7)
    rosace_au_sol(d,q+Y*.012,u,1.393,7)
    # Trois garde-corps. La quatrième face dessert la passerelle ou la volée.
    a,b=2.926,3.187
    for ligne in (((-a,-1.69),(-a,-b),(-1.68,-b)),((1.68,-b),(a,-b),(a,b),(-a,b),(-a,1.69))):
        balustrade(o,c,list(parcours([q+u*x+v*(t*y) for x,y in ligne])),0.,
                   pierre=SABLE,metal=AZUR,main=OR,rythme=2.571,colonnes=False)
        for (x1,y1),(x2,y2) in zip(ligne,ligne[1:]):
            n=max(1,round(hypot(x1-x2,y1-y2)/.332))
            for k in range(1,n):
                m=q+u*(x1+(x2-x1)*k/n)+v*(t*(y1+(y2-y1)*k/n))
                o.fut(m+Y*.18,m+Y*.928,.028,.021,AZUR,FER,5)
    for s in (-1,1):
        for r in (-1,1):
            p,m=pilotis(j,AXE_PONT+s*2.226,z+2.647*r,ÉTAGE-.319)
            for w in (-u*s,-v*r):
                o.poutre(m-Y*1.427,m+w*1.488,.187,CEDRE)
            o.fut(m+Y*.18,m+Y*4.974,.157,.099,LAQUE,BOIS,9)
            c.fut(m,m+Y*4.534,.144,.097,LAQUE,PLEIN,7)
            for h in (1.077,3.374,4.271,4.964):disque(o,m+Y*h,Y,.166,.137,OR,LAITON,9)
        a=q+u*s*2.226
        o.poutre(a-v*2.854+Y*3.243,a+v*2.854+Y*3.243,.167,CEDRE)
        o.poutre(q-u*2.423+v*s*2.647+Y*3.154,q+u*2.423+v*s*2.647+Y*3.154,.121,LAQUE)
        lanterne(d,q+u*s*2.226+Y*2.801,v,1.273,FEU)
    a=q+u*2.226+Y*4.31
    b=q-u*2.226+Y*3.344
    w=v*2.647
    toile_tendue(o,a+w,a-w,b-w,b+w,CRAIE if t>0 else PÊCHE,
                 CYAN if t>0 else RUBIS,Y*.964,les=9,hauteur=13,motif=1)
    for r in (-1,1):
        m=a+v*2.647*r
        câble=m-u*1.899-Y*.38
        o.courbe([m,câble+Y*.321,b+v*2.647*r],.028,OR,LAITON,6)
    j.g.eclairer(q+Y*2.788,"ffbb72",5.417,1.131)
    orienter(j.g,"AssiseDuBord",q+u*2.284,v,.788,156)
    # Sous le plancher, un établi à l'abri des intempéries.
    a=j.pied(AXE_PONT+1.397,z)
    h=a.y+.921
    b=meuble(o,c,a,v,3.24,.921,.897,CEDRE)
    for s in (-1,1):
        for r in (-1,1):
            m=j.pied(AXE_PONT+1.397+s*.372,z+r*1.538)
            disque(o,m+Y*.017,Y,.126,.284,TAUPE,GRÈS,8)
    registre(d,b,v)
    for r in (-1,1):
        a=b+v*1.068*r
        if r==1:bouquet(o,d,a,.961)
        else:
            for i in range(3):flacon(d,a+v*(i-1)*.254,.347,SOIE[i+2*t])
        tasse(d,b+v*.568*r+u*.181,AZUR)


def passerelle(j):
    u,v,o,d,c=j.u,j.v,j.o,j.d,j.c
    points=[j.p(*q) for q in suspension()]
    trajectoire=gradins(o,c,points,2.*DEMI_LARGEUR,bas=None,teinte=OCRE,socle=LAQUE,
                       pente=.512,bord=.09,nez=SABLE)
    for t in (-1,1):
        chaînes=[]
        for i,p in enumerate(points):
            f=(i-9)/9
            a=p+u*t*(DEMI_LARGEUR-.071)
            b=a+Y*(1.343+1.714*f*f)
            chaînes.append(b)
            if i%2==0:
                o.poutre(a-Y*.139,b,.113,LAQUE)
                disque(o,b+Y*.031,Y,.129,.072,OR,LAITON,9)
                if i%4==0:
                    disque(o,a+Y*.603+u*.036*t,u,.207,.142,AZUR,ÉMAIL,12)
                    rosace(d,a+Y*.603-u*.052*t,Y.cross(-u*t),Y,.16,FEU,ÉMAIL,7)
            else:
                o.fut(a+Y*.169,b,.028,.028,BRONZE,FER,6)
            if i==0:continue
            q=points[i-1]+u*t*(DEMI_LARGEUR-.071)
            o.poutre(q+Y*.981,a+Y*.981,.088,CEDRE)
            o.poutre(q+Y*.246,a+Y*.246,.081,LAQUE)
            c.face([q-Y*.041,a-Y*.041,a+Y*1.052,q+Y*1.052],CEDRE)
            for k in range(1,4):
                z=q.lerp(a,k*.25)
                d.fut(z+Y*.207,z+Y*.985,.018,.021,BRONZE,FER,6)
        o.courbe(chaînes,.076,OCRE,BOIS,8,lisser=True)
        for k in (-1,1):
            o.courbe([p+u*(.059*k) for p in chaînes],.024,BRONZE,LAITON,6)
    for i,(a,b) in enumerate(zip(points,points[1:])):
        x=u*DEMI_LARGEUR
        c.face([a-x-Y*.466,a+x-Y*.466,b+x-Y*.466,b-x-Y*.466],LAQUE)
        for k in range(4):
            q=a.lerp(b,k/4)+Y*.003
            p=a.lerp(b,(k+.951)/4)+Y*.003
            o.face([q-x,p-x,p+x,q+x],melange(OCRE,1.+.179*sin((i*4+k)*1.919)),BOIS)
        for t in (-1,1):
            b0=a+u*(t*1.419)
            b1=b+u*(t*1.419)
            o.poutre(b0-Y*.439,b1-Y*.439,.203,LAQUE)
            if i%3==0 and t>0:
                o.poutre(b0-Y*.394,b0-u*t*2.849-Y*.394,.157,CEDRE)
                disque(d,b0-Y*.526,Y,.088,.048,OR,LAITON,8)
    for r in (-1,1):
        p=j.p(AXE_PONT,ÉTAGE+1.022,r*PORTÉE)
        for t in (-1,1):
            a=p+u*(DEMI_LARGEUR-.071)*t+Y*2.037
            b=j.p(AXE_PONT+t*2.226,ÉTAGE+3.073,r*(RIVE+2.647))
            cable(o,a,b,.246,.044,BRONZE)


def voiles(o,d,p,u,r,palette):
    """Rouet fixe. Longerons déportés, toile bombée et vrais intervalles entre les ailes."""
    v=u.cross(Y)
    n=len(palette)
    for s in (-1,1):
        q=p+v*s*.051*r
        anneau(o,q,u,Y,r*.948,r*.009,LAQUE,BOIS,84)
        anneau(o,q,u,Y,r*.297,r*.013,BRONZE,LAITON,49)
    for j,col in enumerate(palette):
        def direction(f):
            a=(j+f+.151)*tau/n
            return u*cos(a)+Y*sin(a)
        def A(x,y):
            # Sur le bord d'attaque la toile est prise entre deux éclisses.
            l=.159+.791*y
            a=x*(.426+.304*y)+.144*y*y
            h=.051*(1.-2.*x)+.094*sin(pi*x)*sin(pi*y)
            return p+direction(a)*l*r+v*(h*r)
        m=direction(0.)
        o.fut(p+m*r*.061,p+m*r*.958,r*.019,r*.007,OCRE,BOIS,9)
        for t in (0.,1.):
            o.courbe([A(t,k/14) for k in range(15)],r*.009,LAQUE,BOIS,6,lisser=True)
            a=A(t,0.)
            o.poutre(a,p+m*r*.119,r*.014,BRONZE,FER)
            b=A(t,1.)
            o.poutre(b,b+v*(t*2-1)*r*.102,r*.017,OCRE)
            disque(o,b,v,r*.017,r*.039,OR,LAITON,8)
        for i in range(8):
            for k in range(11):
                uv=[(x/8,y/11) for x,y in ((i,k),(i+1,k),(i+1,k+1),(i,k+1))]
                liseré=i in (0,7) or k in (0,1,7,9,10) or (k==8 and i%2==0)
                o.face([A(x,y) for x,y in uv],CRAIE if liseré else melange(col,1.+.069*cos(i*2.31)),
                       ÉTOFFE,uv,vent=[.156*sin(x*pi)*sin(y*pi) for x,y in uv])
        for k in (0.,1.,.276,.643):
            o.courbe([A(i/8,k) for i in range(9)],r*.0048,OR,LAITON,5)
        for i in range(5):
            a=direction(i*.19)*r*.951+p
            d.poutre(a-v*r*.058,a+v*r*.058,r*.006,OR,LAITON)
    disque(o,p,v,r*.145,r*.239,AZUR,ÉMAIL,28)
    for s in (-1,1):
        a=p+v*r*.127*s
        disque(o,a,v,r*.106,r*.053,CYAN,ÉMAIL,21)
        anneau(o,a,u,Y,r*.144,r*.013,OR,LAITON,28)
        rosace(d,a+v*r*.029*s,u*s,Y,r*.119,FEU,ÉMAIL,n,OR)


def rouet(j):
    o,d,c,u,v=j.o,j.d,j.c,j.u,j.v
    h=21.14
    m=j.p(29.48,h,0.)
    voiles(o,d,m,v,7.248,SOIE)
    a=j.p(32.16,h,0.)
    o.fut(m-u*1.39,a+u*1.471,.327,.319,BRONZE,LAITON,14)
    disque(o,m-u*1.386,u,.473,.218,LAQUE,BOIS,14)
    disque(o,m-u*1.491,u,.328,.085,OR,LAITON,14)
    for t in (-1,1):
        b=a+u*t*1.021
        disque(o,b,u,.667,.364,LAQUE,BOIS,14)
        disque(o,b+u*.196*t,u,.574,.059,BRONZE,LAITON,14)
        for s in (-1,1):
            q=j.pied(32.16+1.284*t,s*5.893,-.216)
            o.fut(q,q+Y*.896,.714,.572,SABLE,BLOC,8)
            o.poutre(q+Y*.524,b,.498,CEDRE)
            c.poutre(q,b,.557,TAUPE)
            f=q.lerp(b,.443)
            m=q.lerp(b,.691)
            for p in (f,m):
                o.poutre(p-u*.343,p+u*.343,.437,LAQUE)
                disque(d,p+u*t*.351,u,.163,.093,OR,LAITON,9)
            if s==1:o.poutre(f-u*t*.131,f-v*(s*6.564)-u*t*.131,.214,OCRE)
            o.poutre(f,m-v*(s*3.643),.189,CEDRE)
            if t==1:o.poutre(f,f-u*2.316,.214,LAQUE)
        a0=b-u*.196*t
        o.fut(a0,a0-Y*1.541,.143,.122,BRONZE,FER,9)
        disque(o,a0-Y*1.495,Y,.243,.317,OCRE,CUIVRE)
        anneau(o,a0-Y*1.934,v,Y,.336,.042,OR,LAITON,16)
    # Deux poulies et leur courroie à l'arrière du bâti.
    a=j.p(33.714,h,0.)
    b=j.p(33.714,14.24,0.)
    o.poutre(j.pied(33.714,0.,-.246),b,.386,LAQUE)
    c.poutre(j.pied(33.714,0.,-.246),b,.406,LAQUE)
    for q in (a,b):
        disque(o,q,u,.843,.238,LAQUE,BOIS,21)
        disque(o,q+u*.129,u,.617,.131,OR,LAITON,21)
        disque(o,q+u*.231,u,.146,.328,BRONZE,FER,12)
        for i in range(7):
            m=(v*cos(i*tau/7)+Y*sin(i*tau/7))*.423
            disque(d,q+m+u*.206,u,.079,.053,AZUR,ÉMAIL,8)
    for t in (-1,1):
        o.poutre(a+v*t*.828,b+v*t*.828,.076,NUIT,FER,.161)
    orienter(j.g,"JarresDesMarches",j.pied(32.71,2.619),v,.876,134)


def corbeilles(j):
    u,v,o,d,c=j.u,j.v,j.o,j.d,j.c
    q=j.p(FLEUR,SOUBASSEMENT,0.)
    def rayon(a):
        return u*cos(a*pi/6)+v*sin(a*pi/6)
    r=CYLINDRE/cos(pi/12)
    bras=[]
    for i in range(12):
        w=rayon(i+.5)
        t=w.cross(Y)
        p=q+r*w
        p1=q+r*rayon(i+1.5)
        for lot in (c,o):
            lot.face([q,p1,p],SABLE if i%2 else CRAIE,BLOC)
            lot.face([p,p1,p1-Y*1.443,p-Y*1.443],OCRE,BLOC)
        o.poutre(p-Y*.168,p1-Y*.168,.122,SABLE)
        a=q+w*5.623
        h=3.517+.514*sin(i*pi/2)
        colonne(o,d,c,a,h,.888)
        b=a+Y*h
        e=q+w*1.171+Y*5.826
        o.poutre(b+w*.645,e,.126,LAQUE)
        bras.append((b,e,w))
        o.poutre(b-Y*.704,b-w*.921+Y*((5.826-h)*.207),.088,CEDRE)
        a0=q+w*5.378
        if i not in (2,8,11,5):
            p0=q+rayon(i+1)*5.109
            orienter(j.g,"AssiseDuBord",p0,-Y.cross(rayon(i+1)),.909,184)
        if i%2==0:
            pot(o,a0-w*.497,.333,.673,CYAN,True,9)
            gerbe(d,a0-w*.497+Y*.647,Random(762+i),1.389,n=17)
            disque(c,a0-w*.497+Y*.325,Y,.319,.653,OCRE,PLEIN,8)
    for i,((a,b,w),(e,f,t)) in enumerate(zip(bras,bras[1:]+bras[:1])):
        o.poutre(a,e,.106,CEDRE)
        o.poutre(b,f,.132,BRONZE)
        toile_tendue(o,b,b.lerp(f,.92),e.lerp(a,.044)+t*.558,a+w*.558,SOIE[i%7],CRAIE,
                     Y*(.451+.192*(i%2)),.116,les=5,hauteur=10,motif=i%3)
        if i%2==0:
            a0=a.lerp(b,.476)-Y*.946
            o.fut(a0,a.lerp(b,.476),.022,.022,BRONZE,FER,6)
            lanterne(d,a0-Y*.387,u,1.441,FEU,NUIT)
    for h in (5.819,6.073):anneau(o,q+Y*h,u,v,1.175,.078,OR,LAITON,36)
    for i in range(12):
        a,b,w=bras[i]
        o.poutre(b,b+Y*.357,.089,LAQUE)
    rosace_au_sol(o,q+Y*.009,u,3.988,12)
    for a,b in (corbeille(j.rep)[:2],corbeille(j.rep)[2:][::-1]):
        t=gradins(o,c,[j.p(*a),j.p(*b)],3.186,teinte=CRAIE,socle=OCRE,nez=PÊCHE,bas=10.)
        for k in (-1,1):
            balustrade(o,c,t,1.489*k,pierre=SABLE,metal=AZUR,main=OR,
                       rythme=2.678,colonnes=False,bornes=True)
    j.g.eclairer(q+Y*3.643,"ffe5ab",6.138,1.352)


def prairie(j):
    """L'axe de la clairière reste libre de la roue à la tente, y compris au pied."""
    r=Random(708406)
    for i,(x,z) in enumerate(((-16.,-21.),(-22.,21.),(-29.,-13.),(14.,21.),(34.,-12.),
                               (-7.81,-32.),(12.,35.),(14.,-31.),(-6.48,33.),(-33.,13.))):
        planter(j.g,(1,0,2)[i%3],j.pied(x,z),i*1.317,r.uniform(.824,1.124))
    for k in (-1,1):
        for i in range(4):
            q=j.pied(-12.86-i*3.931,k*(12.483+.339*i))
            orienter(j.g,"JalonDuVent"+str(i%3),q,-j.v,.921,161)
        for i in range(2):
            q=j.pied(6.249+4.543*i,k*6.858)
            orienter(j.g,"FeuDesPergolas",q,j.v)
        for i in range(3):
            q=j.pied(-32.71-i*1.31,k*4.667)
            orienter(j.g,"JarresDesMarches",q,j.v,r.uniform(.853,1.16),152)
    for i in range(38):
        # Trois bandes de fleurs inégales filent dans la direction du vent.
        z=-37.+1.97*i
        for t in (-1,1):
            for m in range(2):
                x=t*(8.818+6.05*m+sin(.217*z+m*3.589)*2.153)
                if abs(z)<5.4 or abs(abs(z)-RIVE)<2.956 and t==1:continue
                k=(m+int(z*.05+i*.012)+t)%4
                for a in range(3):
                    q=j.pied(x+r.uniform(-1.416,1.762),z+r.uniform(-.857,.857))
                    if hypot(q.x-j.rep.x,q.z-j.rep.z)>42.:continue
                    poser(j.g,"BouquetPiste"+str(k),q,r.random()*tau,r.uniform(.753,1.33),137,78)
            if abs(z)>17.1 and abs(z)<29.:
                for i0 in range(4):
                    x=t*(19.+i0*2.311)
                    q=j.pied(x,z+r.uniform(-1.241,1.361))
                    fleurir(j.g,i0%3,q,i0*1.7,r.uniform(.958,1.321))
    # Les appuis minces partent de la cote locale des triangles de relief.
    for i in range(16):
        for t in (-1,1):
            a=1.899*i
            x=t*(18.88+8.41*abs(sin(a)))
            z=(16.64+2.015*cos(a))*(-1)**i
            fleurir(j.g,i%4,j.pied(x,z),a,.857+.173*sin(a))


def moulin(j):
    degré(j,-1)
    degré(j,1)
    passerelle(j)
    rouet(j)
    corbeilles(j)
    prairie(j)
    j.finir()


def tour(j,t):
    """Silo à fond conique, monté sur six jambes de force et relié à la bascule."""
    u,v,o,d,c=j.u,j.v,j.o,j.d,j.c
    q=j.p(-13.638,GRENIER,8.314*t)
    h=6.672+t*.862
    for i in range(6):
        w=u*cos(i*tau/6)+v*sin(i*tau/6)
        a=q+w*1.346
        b=q+w*.932+Y*1.832
        o.poutre(a,b,.173,LAQUE)
        disque(o,a+Y*.114,Y,.224,.239,TAUPE,BLOC,8)
        d.poutre(a+Y*.821,a+w*.122+Y*1.661,.068,BRONZE,FER)
    disque(c,q+Y*h*.5,Y,1.494,h,TAUPE,PLEIN,12)
    o.fut(q+Y*.371,q+Y*1.622,.417,1.427,OCRE,BLOC,18)
    o.fut(q+Y*1.621,q+Y*h,1.431,1.517,SABLE,GRÈS,18)
    o.fut(q+Y*h,q+Y*(h+1.068),1.868,.753,CYAN,CUIVRE,18,nuance=.17)
    o.fut(q+Y*(h+1.068),q+Y*(h+1.490),.691,.631,LAQUE,BOIS,14)
    o.fut(q+Y*(h+1.431),q+Y*(h+2.227),.881,.037,TUILES,CUIVRE,18)
    for k,r,teinte in ((.389,.436,BRONZE),(1.593,1.487,LAQUE),(1.784,1.486,OR),
                       (2.813,1.496,CYAN),(h-.921,1.561,TUILES),(h-.819,1.592,OR),
                       (h,1.891,OCRE),(h+1.047,.782,OR),(h+1.458,.872,BRONZE)):
        disque(o,q+Y*k,Y,r,.118,teinte,ÉMAIL,18)
    for i in range(18):
        w=u*cos(i*tau/18)+v*sin(i*tau/18)
        a=w.cross(Y)
        o.poutre(q+w*1.417+Y*1.663,q+w*1.509+Y*h,.089,CEDRE)
        q0=q+w*1.492+Y*(h-1.715)
        if i%2==0:
            relief(o,q0,(.331,.743,.181),LAQUE,BOIS,a)
            relief(o,q0+w*.113,(.246,.589,.079),NUIT,FER,a)
            for k in range(4):relief(d,q0+w*.169+Y*(k-1.5)*.136,(.267,.046,.079),CEDRE,BOIS,a)
        else:
            disque(o,q0+w*.079,w,.207,.092,CYAN,ÉMAIL,11)
            rosace(d,q0+w*.132,Y.cross(w),Y,.173,CRAIE,ÉMAIL,7)
        o.poutre(q+w*1.857+Y*h,q+w*.737+Y*(h+1.063),.071,OR,LAITON)
        if i%3==0:
            o.poutre(q+w*1.634+Y*h,q+w*1.465+Y*(h-.673),.126,LAQUE)
    disque(o,q+Y*(h+2.216),Y,.098,.218,OR,LAITON,8)
    a=q+Y*(h+2.332)
    o.fut(a,a+Y*1.653,.042,.026,BRONZE,FER,6)
    b=a+Y*1.592
    toile_tendue(o,b,b+v*2.444+Y*.223,b+v*2.346-Y*.241,b-Y*.716,
                 TUILES if t>0 else CYAN,CRAIE,u*t*.371,.279,les=6,hauteur=10,motif=1)
    # La chute de grain vient percer la tôle au-dessus des meules.
    b=j.p(-13.183,GRENIER+2.912,3.012*t)
    a=q+Y*(h-.131)
    o.fut(a,b,.417,.311,BRONZE,CUIVRE,12)
    for i in range(1,6):
        p=a.lerp(b,i/6)
        disque(d,p,(a-b).normalized(),.414-i*.01,.072,OR,LAITON,12)
    for s in (-1,1):
        a=q+v*1.843*s
        o.fut(a+Y*.037,a+Y*.522,.372,.482,OCRE,TERRE,11)
        disque(c,a+Y*.25,Y,.393,.539,OCRE,PLEIN,8)
        disque(o,a+Y*.522,Y,.514,.074,BRONZE,LAITON,11)
        for k in range(38):
            t0=k/38.
            b=a+radial(k*2.399)*(.389*t0**.5)+Y*(.721-.122*t0)
            d.boule(b,(.074,.042,.061),ÉPIS if k%4 else PÊCHE,FRUIT,5,3)


def chambre(j):
    u,v,o,d,c=j.u,j.v,j.o,j.d,j.c
    h=GRENIER
    q=j.p(-13.591,h,0.)
    socle(o,c,q-u*1.808+Y*1.647,(.308,3.313,10.421),OCRE,BLOC,u)
    for r in (-1,1):
        w=q+u*.247+v*5.046*r
        socle(o,c,w+Y*1.512,(4.21,3.094,.262),SABLE,BLOC,u)
        for k in range(6):
            relief(o,w+v*r*.136+Y*(.331+.427*k),(4.19,.065,.132),OCRE,BLOC,u)
        for s in (-1,1):
            t=w+u*1.922*s
            relief(o,t+Y*1.584,(.272,3.244,.328),LAQUE,BOIS,u)
        t=w+v*r*.158+Y*1.681
        disque(o,t,v,.723,.219,AZUR,ÉMAIL,21)
        rosace(d,t+v*r*.118,u*r,Y,.647,FEU,ÉMAIL,7)
    for k in (-1,0,1):
        a=q+u*2.164+v*k*3.871
        colonne(o,d,c,a,2.932,.987,claire=True)
        if k:
            b=q+v*2.236*k
            disque(o,b+Y*.129,Y,1.022,.249,OCRE,BLOC,16)
            disque(o,b+Y*.396,Y,.833,.352,SABLE,GRÈS,19)
            disque(o,b+Y*.614,Y,.864,.111,TAUPE,ROC,19)
            disque(o,b+Y*.681,Y,.804,.051,"d3904e",TERRE,19)
            disque(c,b+Y*.376,Y,.939,.804,SABLE,PLEIN,12)
            o.fut(b+Y*.652,b+Y*3.411,.118,.137,LAQUE,BOIS,9)
            o.poutre(b+Y*1.081-u*.899,b+Y*1.081+u*.899,.117,BRONZE,FER)
            for s in (-1,1):
                m=b+Y*1.076+u*s*.537
                disque(o,m,u,.389,.417,TAUPE,ROC,17)
                disque(o,m+u*s*.241,u,.229,.092,CEDRE,BOIS,11)
                disque(d,m+u*s*.313,u,.141,.064,OR,LAITON,7)
                for i in range(11):
                    t=v*cos(i*tau/11)+Y*sin(i*tau/11)
                    d.poutre(m+t*.389+u*.188,m+t*.389-u*.188,.019,OCRE,ROC)
            j.g.eclairer(b+u*.932+Y*1.998,"ffdb96",3.319,.83)
            a=b+Y*2.514
            disque(o,a,Y,.626,.141,CEDRE,BOIS)
            for i in range(17):
                n=radial(i*tau/17)
                relief(d,a+n*.657,(.131,.149,.12),OCRE,BOIS,n)
            o.fut(a+Y*.076,a+Y*.536,.211,.531,CEDRE,BOIS,9)
        else:
            m=meuble(o,c,q-u*1.172,v,1.974,.842,.671,CEDRE)
            registre(d,m,v)
            flacon(d,m+v*.661,.381,CYAN)
            tasse(d,m-v*.623,OCRE)
            j.g.eclairer(q+Y*2.371,"ffdda7",5.66,1.873)
    for s in (-1,1):
        a=q+u*2.162+Y*2.933+v*1.966*s
        cintre(o,a,v,-u,1.723,.551,.218,.332,LAQUE,BOIS,14)
        q0=q+v*4.344*s
        o.poutre(q0-u*2.019+Y*2.959,q0+u*2.497+Y*2.959,.143,CEDRE)
    for y in (1.292,2.056,2.746):
        relief(o,q-u*1.637+Y*y,(.247,.114,9.801),LAQUE,BOIS,u)
        for k in range(9):disque(d,q-u*1.51+v*1.153*(k-4)+Y*y,u,.034,.037,OR,LAITON,7)
    for t in (-1,1):
        a=q+Y*4.117
        b=q+u*t*2.583+Y*3.063
        for i in range(18):
            r=v*(i-8.5)*.61
            pale(o,(a+b)*.5+r,(b-a).normalized(),v,(b-a).length,.611,
                 melange(TUILES,.947+.151*sin(i*3.626)),TERRE)
            o.poutre(a+r+v*.289,b+r+v*.289,.061,OCRE,TERRE)
        o.poutre(b-v*5.529,b+v*5.529,.139,LAQUE)
    o.poutre(q+Y*4.115-v*5.712,q+Y*4.115+v*5.712,.171,BRONZE)
    for t in (-1,1):
        p=q+v*t*5.211
        o.face([p-u*2.456+Y*3.051,p+u*2.456+Y*3.051,p+Y*4.103],SABLE,BLOC)
        disque(d,p+v*t*.016+Y*3.511,v,.271,.063,CYAN,ÉMAIL,14)
    for i in range(-2,3):
        q0=q+v*(i*2.239)+u*2.481
        o.poutre(q0-v*.712+Y*3.041,q0+v*.712+Y*3.041,.071,BRONZE)
        a=q0+Y*2.746
        d.fut(q0+Y*3.021,a+Y*.211,.028,.021,BRONZE,FER,6)
        lanterne(d,a,v,.793,FEU)


def minoterie(j):
    u,v,o,d,c=j.u,j.v,j.o,j.d,j.c
    q=j.p(-12.026,GRENIER,0.)
    socle(o,c,q-Y*1.684,(7.24,3.368,23.66),SABLE,BLOC,u)
    for i in range(-9,10):
        w=q+u*3.624+v*i*1.209
        relief(o,w-Y*1.647,(.127,3.249,1.138),OCRE,BLOC,u)
        relief(o,w-Y*1.767+u*.061,(.171,2.567,.922),SABLE,GRÈS,u)
        if i%3==0:
            disque(o,w-Y*1.049+u*.184,u,.343,.094,AZUR,ÉMAIL,16)
            rosace(d,w-Y*1.049+u*.241,-v,Y,.272,FEU,ÉMAIL,7)
            for k in (-1,1):
                relief(d,w-Y*1.771+u*.158+v*k*.206,(.054,.672,.138),LAQUE,BOIS,u)
        else:
            a=w+u*.156-Y*1.153
            relief(o,a,(.067,1.171,.601),LAQUE,BOIS,u)
            relief(o,a+u*.036,(.051,1.014,.487),NUIT,FER,u)
            for k in range(7):
                relief(d,a+u*.069+Y*(k-3)*.131,(.108,.061,.49),OCRE,BOIS,u)
            relief(o,a+u*.052-Y*.666,(.319,.193,.741),SABLE,GRÈS,u)
            gerbe(d,a+u*.129-Y*.557,Random(738+i),.916,n=9)
        pale(o,q+v*1.243*i+Y*.006,u,-v,7.236,1.225,SABLE if i%2 else CRAIE,BLOC)
    a=q+u*3.591
    relief(o,a-Y*.168,(.439,.301,23.755),OCRE,GRÈS,u)
    balustrade(o,c,list(parcours([a-v*11.811,a+v*11.811])),0.,pierre=OCRE,metal=AZUR,
               main=OR,rythme=2.664,colonnes=False,bornes=True)
    for i in range(-34,35):
        q0=a+v*(.331*i)
        o.fut(q0+Y*.213,q0+Y*.881,.025,.023,CYAN,FER,6)
    for t in (-1,1):
        tour(j,t)
        p=q+v*11.83*t
        relief(o,p-u*2.166+Y*.162,(2.86,.357,.309),OCRE,GRÈS,u)
        p=j.p(-10.556,GRENIER,9.643*t)
        rosace_au_sol(o,p+Y*.018,u,.941,7)
    chambre(j)
    pts=[j.p(*q) for q in meules(j.rep)]
    for s,volée in ((-1,pts[:5]),(1,pts[5:][::-1])):
        p=volée[2]
        socle(o,c,p-Y*.687,(2.53,1.374,2.53),SABLE,BLOC,u)
        rosace_au_sol(o,p+Y*.011,u,.901,7)
        for tronçon in (volée[:2],volée[3:]):
            t=gradins(o,c,tronçon,2.53,teinte=CRAIE,socle=OCRE,nez=SABLE,bas=13.12)
            for k in (-1,1):
                balustrade(o,c,t,1.176*k,pierre=SABLE,metal=AZUR,main=OR,
                           rythme=2.975,colonnes=False,bornes=True)
        for a,b in ((p+v*s*1.178+u*1.173,p+v*s*1.178-u*1.176),
                    (p+v*s*1.178-u*1.176,p-v*s*1.174-u*1.176)):
            balustrade(o,c,list(parcours([a,b])),0.,pierre=SABLE,metal=AZUR,main=OR,bornes=False)
        for x,z in ((7.38,21.),(11.66,17.63),(12.147,8.011),(8.774,1.946)):
            planter(j.g,1 if x>9. else 2,j.pied(x,z*s),1.287*x,.978)
        for x,z in ((-12.31,19.719),(-14.67,15.358),(-14.741,25.214)):
            planter(j.g,2,j.pied(x,z*s),2.72*s*x,.967)
        orienter(j.g,"FeuDesPergolas",j.pied(-5.914,s*18.771),-v)
    r=Random(708381)
    for i in range(68):
        z=i*.933-31.71
        for t in (-1,1):
            x=(6.427+r.uniform(0.,3.82))*t
            if t<0:
                x=-5.61-.612*abs(sin(z))
                if abs(z)>18.528:continue
            poser(j.g,"BouquetPiste"+str(i%4),j.pied(x,z),i*2.343,r.uniform(.748,1.064),118,72)
    j.finir()


def construire(racine,nom="VerdiaLexio"):
    from fabrique_blender import Fabrique
    g=Fabrique(nom,"lexio",racine)
    relief=Relief(racine,"lexio")
    a,b=sites(relief)
    moulin(Jardin(g,a,"moulin_verdia","RouetDesSeptVoiles"))
    minoterie(Jardin(g,b,"silos_verdia","MeulesDuVent"))
    g.finir(point(a.x,14.,a.z),66.,appuis=[BANQUE])
