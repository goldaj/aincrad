"""Les trois ports de marche et le tablier suspendu de la vasque des pluies."""
from rovia_rivages import *
from rovia_pilotis import pieu, passerelle
from rovia_negoces import fardage


LIEGE="984d35"
ARDOISE_BLEUE="30566b"
TURQUOISE="42988e"
ECAILLE="789ea1"
PIERRE="d2c8a9"


def corde(o,p,u,v,n=12,longueur=2.873,hauteur=1.829):
    """Filet en losanges. Les lisières restent tenues par les deux montants."""
    k=round(n*hauteur/longueur)
    def pt(i,j):
        a,b=i/n,j/k
        return p+u*longueur*a-Y*(b*hauteur+.17*sin(pi*a))+v*(sin(a*pi)*.211*sin(2.414*b))
    for j in range(k):
        for i in range(n):
            a,c=pt(i,j),pt(i+1,j+1)
            b,d=pt(i+1,j),pt(i,j+1)
            o.poutre(a,c,.013,CORDAGE,BOIS)
            o.poutre(b,d,.013,"b69c71",BOIS)
    for i in range(n):
        o.poutre(pt(i,k),pt(i+1,k),.029,FONCE,BOIS)
        if i%2==0:
            q=pt(i,0)
            o.boule(q,(.091,.074,.073),"da9b4e" if i%4==0 else IVOIRE,BOIS,6,3)


def balise(g,o,c,p,u,v,ton,haut=3.671):
    """Traverse courbe, feu à facettes et fanion de l'embarcadère."""
    a=p+Y*haut
    o.fut(p-Y*.59,a+Y*.23,.132,.093,FONCE,TRONC,10)
    c.fut(p-Y*.18,a,.137,.109,FONCE,PLEIN,9)
    for h in (.09,.31,haut-.261,haut+.197):
        disque(o,p+Y*h,Y,.166,.057,OR,CUIVRE,9)
    o.courbe([a-Y*.317,a-u*.791,a-u*1.013-Y*.081],[.087,.058,.039],FONCE,BOIS,7)
    o.poutre(a-Y*.982,a-u*.616-Y*.081,.07,CHENE,BOIS)
    o.boule(a+Y*.341,(.117,.181,.117),OR,CUIVRE,9,5)
    o.poutre(a-u*.89-Y*.493,a-u*.89,.021,FER_NOIR,FER)
    t=a-u*.89-Y*.846
    lanterne(o,t,u,1.076,"ffda77")
    g.eclairer(t,"ffc571",7.3,1.143)
    o.poutre(a-Y*.544,a+u*.881-Y*.544,.067,CHENE,BOIS)
    for k in range(7):
        def bord(t):
            q=a-Y*.571+u*(.092+.682*t)
            return q,q+v*.176*sin(2.53*pi*t)-Y*(1.733-.31*sin(pi*t))
        q0,b0=bord(k/7)
        q1,b1=bord((k+1)/7)
        o.face([q0,q1,b1,b0],ton if k!=3 else ECRU,ÉTOFFE)


def auvent(g,o,c,p,u,v,ton,r,style):
    # La plateforme est déportée du côté de l'anse. La rampe d'abordage
    # reste accessible dans les deux sens, y compris au niveau du premier étal.
    for j in range(27):
        q=p+v*(j-13)*.261
        o.bloc(q-Y*.046,(4.61,.14,.254),r.choice([CHENE,"8f5933","aa6841"]),BOIS,equerre(u))
    c.bloc(p-Y*.119,(4.613,.262,7.067),FONCE,PLEIN,equerre(u))
    for s in (-1,1):
        for k in (-1,1):
            q=p+u*s*2.013+v*k*3.161
            pieu(o,q,3.319,.113,prof=3.176,dore=True)
            c.fut(q-Y*.46,q+Y*3.36,.137,.137,CHENE,PLEIN,9)
            o.poutre(q+Y*2.241,q+Y*3.109-u*s*.773,.094,CHENE,BOIS)
            o.poutre(q+Y*2.273,q+Y*3.109-v*k*.883,.111,CHENE,BOIS)
        o.poutre(p+u*s*2.014+Y*3.114-v*3.573,p+u*s*2.014+Y*3.114+v*3.573,.212,FONCE,BOIS)
    if style==17:
        for i in range(2):
            q=p+u*2.076-v*3.024+v*3.062*i
            corde(o,q+Y*2.841,v,u,10,3.034,1.941)
            cable(o,q+Y*2.868,q+Y*2.868+v*3.045,.172,.028,FONCE)
        for j in range(11):
            a=p+v*.66*(j-5)
            o.poutre(a-u*2.553+Y*3.248,a+u*2.532+Y*3.248,.118,CHENE,BOIS)
    else:
        for j in range(14):
            z=(j-7)*.529
            a=p+v*z
            for s in (-1,1):
                q=a+Y*4.29
                b=a+Y*3.046+u*(s*2.565)
                teinte=ton if j%2 else ECRU
                if style==15:
                    o.poutre(q,b,.136,FONCE,BOIS)
                    for k in range(6):
                        t=q.lerp(b,k/6)
                        h=q.lerp(b,(k+1)/6)
                        o.face([t,t+v*.536,h+v*.536,h],r.choice(["af5029","bd652d","cb7848"]),TUILE)
                    if j%4==1:
                        ramee(g,b+Y*.041-v*.083,angle(v)+pi*(s>0),r,k=4,largeur=.535,chute=.67)
                else:
                    t=q.lerp(b,.55)-Y*.239
                    for a0,b0 in [(q,t),(t,b),(b,b-Y*.291)]:
                        o.face([a0,a0+v*.534,b0+v*.534,b0],teinte,ÉTOFFE)
        o.poutre(p+Y*4.272-v*3.921,p+Y*4.272+v*3.919,.183,FONCE,BOIS)
    fardage(g,c,p+u*1.16-v*1.871,angle(v),0 if style==17 else 4,1.017)
    fardage(g,c,p+u*1.21+v*1.407,angle(v),2 if style==13 else 5,1.131)
    poterie(g,c,p-u*1.79-v*2.434,angle(u),r,1.221,k=1)
    g.pose("gondoles",["Cinabre","Nacre","Ardoise"][{13:0,15:1,17:2}[style]],
           point(p.x,1.,p.z)+u*3.446,angle(-u),1.,243)


def port(g,t,i,k):
    b=Bief(t,i)
    cle=("ponton_du_sud","ponton_du_pin","ponton_des_filets")[k]
    o=g.lot(cle,"CharpenteDAcces%d"%i)
    c=g.contact(cle,"Quai%d"%i)
    r=Random(7083220+451*i)
    couleur=["b84435","b68652",ARDOISE_BLEUE][k]
    deb,fin,w=[(7.384,41.914,3.17),(13.71,74.62,3.686),(14.36,69.912,3.09)][k]
    a,v,u=b.au(deb)
    z=b.position(fin)
    a.y=1.021 if i in (13,17) else 1.132
    z.y=[1.149,2.088,1.141][k]
    v=z-a
    v.y=0.
    longueur=v.length
    v.normalize()
    u=Y.cross(v)
    # La partie centrale du quai reste hors de l'eau. L'extrémité basse
    # qui la relie au fil du chenal fait moins d'une marche.
    q=a.lerp(z,.117)
    q.y=1.417
    m=a.lerp(z,.725)
    m.y=q.y
    passerelle(o,c,a,q,w,r,liens=False,piquets=False,bordure=False)
    passerelle(o,c,q,m,w,r,liens=False,pas=3.846,bordure=False,profond=4.738)
    passerelle(o,c,m,z,w,r,liens=False,bordure=False,profond=3.322,depart_partage=True)
    for s in (1.,-1.):
        balise(g,o,c,q+u*s*(w*.5-.289),u*s,v,couleur,3.726)
        for j in range(3):
            p=q.lerp(m,.126+j*.278)+u*s*(w*.5+.227)
            if s==-1 and j==1: continue
            poterie(g,c,p-u*.49*s,angle(-u),r,1.159 if i!=17 else .846,k=[1,3,2][k])
            if s==1:
                fardage(g,c,p+v*1.681-u*s*.66,angle(v),j+1,.736)
    auvent(g,o,c,q.lerp(m,.456)-u*(w*.5+2.254),-u,-v,couleur,r,i)
    # Terminer le muret par des gradins jardinés avant la première pente.
    for s in (-1,1):
        for n in range(8):
            b0=z+u*s*r.uniform(3.811,8.411)+v*r.uniform(-3.,14.1)
            h=t.hauteur(b0.x,b0.z)
            if h>9.: continue
            point_eau=point(b0.x,1.,b0.z)
            h=max(.283,h-1.)+r.uniform(.764,2.314)
            souche=point_eau+Y*h
            banquette(g,souche,-v,2.3,h+1.281,3.63,r,n%2==1)
            if n%4==0:
                pousse(g,o,souche-v*.337,-v,r,1.431)
            if h<1.6:
                g.pose("jardins","Nenuphar2",point_eau-v*1.91,k,.71,135)
    g.ajouter(cle,o,c)

def berges_pluies(g,t,o,c,r):
    """Deux buttes, le socle schisteux ouvert en deux et ses rideaux."""
    centre=point(-3860.,1.,-86.)
    for j in range(24):
        a=j*tau/24
        v=radial(a)
        u=Y.cross(v)
        q=avancer(t,centre,v,1.,531.)
        if abs(q.x+3898.)<18.: continue
        d=r.uniform(2.1,14.4)
        for k in range(4):
            w=r.uniform(3.43,10.87)
            h=r.uniform(3.6,17.)
            a0=q+u*(k-1.6)*w*.73-v*d*.791
            banquette(g,a0+Y*h,-v,w*1.12,h+2.843,d,r,k==1)
            if k%2==1:
                pousse(g,o,a0+Y*h+v*1.41,-v,r,r.uniform(.79,2.184))
        if j in (0,1,7,10,19,23):
            h=r.uniform(18.,34.5)
            b=q-v*4.226
            for i in range(-2,3):
                a0=b+u*i*3.911
                banquette(g,a0+Y*(h+.4*sin(i*3.46)),-v,6.771,h+2.446,14.836,r,True)
                if i%2==0:
                    pousse(g,o,a0+Y*h+v*1.631,-v,r,3.126)
            projetee(g,b-v*2.351,angle(-v),h,9.42,4.538,r)
            rideau(g,b+u*6.834-v*1.69,angle(-v),h,2.378,4.162,r,False)
            g.pose("torrents","Brumisation",b-v*5.36+Y*2.173,a,(16.517,5.183,7.354),399)
    # Les dalles qui accueillent les pylônes sont ancrées au fond du lac.
    for i in (0,1):
        p=t.plan["voies"][15][(181,196)[i]]
        base=point(p[0],.83,p[1])
        for s in (-1,1):
            q=base+X*s*3.594
            banquette(g,q+Y*4.517,-Z if i else Z,6.84,6.776,6.117,r,True)
            pousse(g,o,q+Y*4.617,X*s,r,2.121)
            for k in range(7):
                lily=q+X*s*r.uniform(2.6,6.4)+Z*r.uniform(-3.7,3.7)
                g.pose("jardins","Nenuphar%d"%r.randrange(3),lily+Y*.17,k,.927,94)


def portique(g,o,c,p,u,v,r):
    """Piles jumelles, deux selles et un médaillon de cuivre ajouré."""
    for s in (-1,1):
        q=p+u*s*2.191
        a=q.y
        for y,h,w,d,ton,mat in [
                (-a-.652,a+.34,2.282,3.118,"93897c",BLOC),(-.352,1.121,2.641,3.27,"d4c6a9",GRÈS),
                (.714,.193,2.295,3.275,TURQUOISE,CUIVRE),(.903,.371,2.011,2.979,IVOIRE,GRÈS),
                (1.24,10.118,1.341,2.03,"bab494",BLOC),(11.3,.227,1.619,2.462,IVOIRE,GRÈS),
                (11.52,.38,1.791,2.614,ARDOISE_BLEUE,GRÈS),(11.86,.159,1.942,2.798,OR,CUIVRE),
                (11.99,2.467,1.372,1.986,"e0d7b8",CHAUX),(14.41,.481,1.663,2.341,TURQUOISE,CUIVRE)]:
            o.bloc(q+Y*(y+.5*h),(w,h,d),ton,mat,equerre(u))
        c.bloc(q+Y*.571,(2.565,a*2.,3.026),FONCE,PLEIN,equerre(u))
        for t in (.0,1.):
            a0=q+Y*(14.87+1.794*t)
            for j in range(4):
                a=pi*.25+pi*.5*j
                r0=1.727-.36*t
                b=a0+(u*cos(a)+v*sin(a))*r0
                d=a0+(u*cos(a+pi*.5)+v*sin(a+pi*.5))*r0
                o.face([a0+Y*(3.92-1.576*t),b,d],TURQUOISE if j%2==0 else "477979",CUIVRE)
                o.poutre(b,a0+Y*(3.92-1.576*t),.057,OR,LAITON)
        o.boule(q+Y*19.004,(.227,.286,.227),OR,CUIVRE,10,6)
        o.fut(q+Y*19.11,q+Y*20.17,.094,.018,OR,CUIVRE,8)
        for k in (-1,1):
            a0=q+v*1.032*k
            o.bloc(a0+Y*6.642,(.731,9.66,.127),"d9d4be",GRÈS,equerre(u))
            o.bloc(a0+Y*6.541,(.449,9.116,.162),ARDOISE_BLEUE,ÉMAIL,equerre(u))
            for j in range(6):
                rosace(o,a0+v*k*.102+Y*(2.473+j*1.412),u,Y,.179,OR,CUIVRE,5)
            b=q+v*1.396*k
            ramee(g,b+Y*11.947,angle(u)+pi*(k==1),r,k=4,largeur=.733,chute=1.875)
            o.poutre(a0+Y*4.647,b+Y*4.647+v*.49*k,.096,FER_NOIR,FER)
            lanterne(o,b+Y*4.099+v*.46*k,u,1.169)
            g.eclairer(b+Y*4.076+v*.72*k,"ffd193",7.,1.16)
    cintre(o,p+Y*6.966,u,v,1.536,2.655,.733,1.86,"c4b998",BLOC,19,claveaux=True,cle=.117)
    o.bloc(p+Y*11.541,(5.836,.621,1.526),"bdb798",GRÈS,equerre(u))
    for j in (-1,1):
        z=p+v*.947*j
        cintre(o,z+Y*6.941,u,v,1.492,2.629,.154,.089,OR,LAITON)
        ramee(g,z+Y*11.956,angle(u)+pi*(j==1),r,k=6,largeur=1.387,chute=1.076)
    anneau(o,p+Y*10.459,u,Y,.817,.076,TURQUOISE,CUIVRE,26)
    rosace(o,p+Y*10.459,u,Y,.826,OR,LAITON,7)


def pont_des_pluies(g,t):
    """Le fil du tablier épouse la courbe du chemin de randonnée.
    Les câbles suivent une parabole sous la charge des traverses régulières.
    """
    cle="arche_des_pluies"
    o=g.lot(cle,"Suspentes")
    c=g.contact(cle,"ArcheDePluie")
    r=Random(3163709)
    b=Bief(t,15)
    a0=b.s[179]
    a1=b.s[198]
    pied=b.s[181]
    tete=b.s[196]
    delta=tete-pied
    def porte(d):
        return min(1.,max(.0,(d-pied)/delta))
    def axe(d):
        y=19.263-.419*(d-a0)/(a1-a0)
        f=porte(d)
        return b.position(d)+Y*(y-1.-13.114*f*(1.-f))
    def haut(d):
        f=porte(d)
        if d<pied: return 1.02+11.974*(d-a0)/(pied-a0)
        if d>tete: return 1.02+11.974*(a1-d)/(a1-tete)
        return 12.994-43.9*f*(1.-f)
    bords=[]
    n=ceil((a1-a0)/.289)
    for i in range(n+1):
        d=a0+i*(a1-a0)/n
        x=axe(d)
        v=(axe(d+.27)-axe(d-.27)).normalized()
        u=Y.cross(v).normalized()
        if i<n:
            z=axe(d+(a1-a0)/n)
            w=r.uniform(3.461,3.537)
            o.bloc((x+z)*.5-Y*.066,(w,.124,(z-x).length-.013),
                   r.choice(["ad7950","ac7040","9d6742","9c653f","a77145"]),BOIS,(u,v.cross(u),v))
        if i%3==0 or i==n:
            def lignes(x,u):
                return [x-u*1.71,x+u*1.71]
            l,h=lignes(x,u)
            if bords:
                h0,h1=bords
                c.face([h0,l,h,h1],CHENE,PLEIN)
                for q,q1 in [(h0,l),(h1,h)]:
                    o.poutre(q-Y*.173,q1-Y*.173,.266,LIEGE,BOIS,.232)
                    o.poutre(q+Y*.066,q1+Y*.066,.132,CHENE,BOIS,.147)
                    o.poutre(q+Y*1.069,q1+Y*1.069,.079,FONCE,BOIS,.108)
                    c.poutre(q+Y*.494,q1+Y*.494,.986,CHENE,PLEIN,.113)
            bords=l,h
            for q in (l,h):
                o.poutre(q-Y*.176,q+Y*1.153,.086,LIEGE,BOIS)
        if i%6==0:
            o.poutre(x-Y*.257-u*2.142,x-Y*.257+u*2.142,.212,FONCE,BOIS)
            for s in (-1,1):
                q=x+u*s*1.972
                o.poutre(q-Y*.216,q+Y*haut(d),.042,FER_NOIR,FER)
                disque(o,q-Y*.173,Y,.094,.164,OR,CUIVRE,6)
                if i%36==0 and pied+3.<d<tete-3.:
                    o.bloc(q+Y*.77,(.531,.319,1.151),LIEGE,BOIS,equerre(u))
                    couleur(g,q+Y*.847,angle(v),r,.592,3 if s>0 else 4)
                    o.bloc(q+Y*1.031,(.497,.057,1.204),OR,CUIVRE,equerre(u))
                if i%84==0 and pied+5.<d<tete-5.:
                    o.poutre(q+Y*.586,q+Y*2.215,.063,FONCE,BOIS)
                    lanterne(o,q+Y*2.588,u,.82,"ffdf88")
                    g.eclairer(q+Y*2.66,"ffd99a",6.4,.861)
    for s in (-1.,1.):
        sections=[]
        for i in range(161):
            d=a0+(a1-a0)*i/160
            _,v,u=b.au(d)
            sections.append(axe(d)+Y*haut(d)+u*s*1.972)
        for k in (-1,1):
            o.courbe([p+X*.063*k for p in sections],.087,FER_NOIR,FER,8,lisser=True)
    for d in [pied,tete]:
        _,v,u=b.au(d)
        portique(g,o,c,axe(d),u,v,r)
    berges_pluies(g,t,o,c,r)
    g.ajouter(cle,o,c)


def amarres(sortie):
    g=Fabrique("Amarres004","rovia",sortie)
    t=Relief(sortie)
    for k,i in enumerate((13,15,17)):
        port(g,t,i,k)
    pont_des_pluies(g,t)
    g.finir((-3899.,22.,-18.),63.)
