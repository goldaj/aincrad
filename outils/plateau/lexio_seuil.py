"""Le grand éventail des marches de Lexio, ses ateliers et l'approche du portail.

Les deux escaliers extérieurs appartiennent au belvédère du 007. Seule
la porte dans l'axe est à l'aplomb du débouché du 006. Unités en mètres.
"""
from math import atan2, cos, pi, sin, tau
from random import Random

from fabrique_blender import (
    BLOC, BOIS, CUIVRE, FER, FRUIT, GRÈS, LAITON,
    PLEIN, ROOT, TERRE, TRONC, VITRE, X, Y, Z, ÉMAIL, ÉTOFFE, Fabrique, anneau,
    cable, cintre, disque, feuille, lanterne, melange, pale,
    point, radial, rosace)
from relief_jeu import Relief
from gradins_blender import balustrade, gradins, parcours
from karluin_rue import pot,gerbe,baril
from lexio_seuil_ombrage import BANQUE,FIN,composer,fleurir,lots,planter,poser
from stachion_auberge import bouquet, meuble, relief, tasse
from stachion_rues import socle
from voilure_blender import toile_tendue

from lexio_seuil_plan import ALTIER, AXE, DALLE, LARGEUR, PALIER, PAVAGE, SORTIE, VOLÉE, monde

DONNEES=ROOT/"docs/cartes/007-v1/donnees"
CLE="marches_lexio"
O=point(*monde(0.,0.,0.))
V=point(SORTIE[0],0.,SORTIE[1])
U=Y.cross(V)
SABLE,CRAIE,OCRE,TAUPE="d8b27f","fde6ba","bd794c","856343"
OR,GIVRE,AZUR,CYAN="e3a442","bbe5c0","164654","259788"
LAQUE,CEDRE,PÊCHE,FEU="753421","a25433","ef9d59","ffde85"
TUILES,BRONZE,NUIT="c34c29","986133","26323a"
PAVÉS=("d8b983","e5c898","e7c68e","edd5af","dbb184","d1b288")
CÔTÉS=(-1,1)


def P(x=0.,y=0.,z=0.):
    return O+U*x+V*z+Y*y


def éventail(o,d,p,u,r,teintes,*,h=1.,montant=.043):
    """Nacre découpée et bombée entre deux rayons. Les UV suivent chaque pli.

    Les lacunes en fin de branche ouvrent de vraies vues entre les lames.
    Les deux faces extérieures convergent vers la même fine bordure.
    """
    v=u.cross(Y)
    n=len(teintes)
    def extr(a):
        return u*cos(a)+Y*(h*sin(a))
    def q(t,f):
        # Trois nervures de part et d'autre du sommet, chaque lobe est distinct.
        a=(i+t)*pi/n
        return p+extr(a)*(r*f)+v*(r*.091*sin(t*pi)*sin(f*pi*.9))
    for j in range(n+1):
        m=extr(j*pi/n)
        o.fut(p+m*(.085*r),p+m*(.964*r),montant*1.65,montant,OR,LAITON,8)
        d.fut(p+m*r*.955,p+m*r*.996,montant*1.9,montant*.36,AZUR,ÉMAIL,7)
    for i,ton in enumerate(teintes):
        motif=GIVRE if i%2 else PÊCHE
        def cote(t):
            return .942+.077*sin(t*pi)**.57
        def rang(t):
            return (.14,.336,.382,.529,.812,cote(t)-.049,cote(t))
        for k in range(8):
            a,b=k/8,(k+1)/8
            A,B=rang(a),rang(b)
            for j in range(len(A)-1):
                if j==3 and k in (3,4): continue
                uv=[(a,A[j]),(a,A[j+1]),(b,B[j+1]),(b,B[j])]
                o.face([q(x,y) for x,y in uv],(AZUR,motif,ton,ton,motif,AZUR)[j],ÉMAIL,uv)
        for j in (2,4,6):
            ligne=[q(t/12,rang(t/12)[j]) for t in range(13)]
            o.courbe(ligne,montant*(.56 if j!=6 else .91),OR,LAITON,6,lisser=True)
        # Suspension réelle de la rosette dans la découpe.
        b=q(.5,.714)
        d.fut(q(.5,.502),b,montant*.34,montant*.36,OR,LAITON,6)
        d.fut(b,q(.5,.827),montant*.36,montant*.34,OR,LAITON,6)
        disque(d,b,v,r*.012,montant*1.61,OR,LAITON,7)
        for côté in CÔTÉS:
            a=b+v*côté*montant*.792
            m=extr((i+.5)*pi/n).normalized()
            rosace(d,a,m.cross(v)*(-côté),m,r*.055,CRAIE,ÉMAIL,7,OR)
        for x in (.21,.79):
            d.courbe([q(x,j*.056+.432) for j in range(7)],montant*.23,OR,LAITON,5)
    disque(o,p,v,r*.194,montant*6.4,AZUR,ÉMAIL,28)
    for s in CÔTÉS:
        t=p+v*s*montant*3.2
        anneau(o,t,u,Y,r*.181,montant*.91,OR,LAITON,32)
        rosace(d,t+v*s*.012,u*s,Y,r*.154,FEU,ÉMAIL,n,OR)


def battants(o,d,c):
    """Vantaux à lames rapportées. Les carrés de l'étage inférieur deviennent rayons."""
    q=P(0.,.015,-.211)
    socle(o,c,q+Y*1.68,(3.78,3.54,.34),NUIT,BOIS,U)
    for t in CÔTÉS:
        u,v=U*t,V*t
        p=q+v*.176
        for s in CÔTÉS:
            a=p+u*s*.928
            for j in range(8):
                relief(o,a+u*((j-3.5)*.229)+Y*1.712,(.225,3.407,.068),
                       melange(LAQUE,1.+.129*cos(3.13*j+.85*s)),BOIS,u)
            for x in (-.857,.857):
                relief(o,a+u*x+Y*1.703+v*.052,(.136,3.382,.102),CEDRE,BOIS,u)
            for h in (.172,.631,2.902,3.316):
                relief(o,a+Y*h+v*.069,(1.585,.13,.076),CEDRE,BOIS,u)
                relief(d,a+Y*h+v*.111,(1.71,.017,.024),OR,LAITON,u)
                for x in (-.852,.852):
                    disque(d,a+u*x+Y*h+v*.117,v,.044,.032,OR,LAITON,8)
            for j in range(3):
                for k in range(3):
                    b=a+u*(s*.191+(j-1)*.349)+Y*(1.807+(k-1)*.44)+v*.057
                    i,r=(u+Y)*.7071,(Y-u)*.7071
                    pale(d,b,i,r,.218,.218,BRONZE,LAITON)
                    pale(d,b+v*.005,i,r,.161,.161,AZUR,ÉMAIL)
                    disque(d,b+v*.014,v,.027,.029,OR,LAITON,6)
            for h in (1.061,2.586):
                b=a+Y*h+v*.071
                relief(d,b+u*s*.246,(1.294,.129,.054),NUIT,FER,u)
                for j in range(5):
                    disque(d,b+u*s*(.768-.244*j)+v*.036,v,.026,.023,OR,LAITON,7)
                for sign in CÔTÉS:
                    d.courbe([b+u*s*(.457-j*.056)+Y*(sign*.135*sin(j*pi*.125)) for j in range(9)],
                             .024,BRONZE,LAITON,6)
            b=p+u*s*.364+Y*1.644
            disque(o,b+v*.069,v,.151,.093,AZUR,ÉMAIL,16)
            anneau(d,b+v*.119,u,Y,.134,.016,OR,LAITON,18)
            disque(d,b+v*.165,v,.059,.171,BRONZE,LAITON,8)
            anneau(o,b+v*.197-Y*.102,u,Y,.114,.021,OR,LAITON,21)
        a=p+Y*3.438
        disque(o,a+Y*.099+v*.02,v,.316,.131,AZUR,ÉMAIL)
        rosace(d,a+v*.089+Y*.099,u,Y,.291,FEU,ÉMAIL,7,OR)
    q=P(0.,3.384,-.211)
    cintre(o,q,U,V,.08,.08,1.835,.328,AZUR,ÉMAIL,n=30)
    for t in CÔTÉS:
        éventail(o,d,q+V*t*.225,U*t,1.809,[CYAN,PÊCHE,GIVRE,FEU,GIVRE,PÊCHE,CYAN],montant=.017)
        cintre(o,q+V*t*.747,U,V,1.84,1.84,.202,.143,OCRE,GRÈS,n=25,claveaux=True)
        anneau(o,q+V*t*.837,U,Y,1.887,.042,OR,LAITON,31,0.,pi)
    cintre(o,q,U,V,1.834,1.834,.535,1.49,SABLE,GRÈS,n=25,claveaux=True,cle=.08)
    for s in CÔTÉS:
        for i in range(8):
            a,b=i*.282,(i+1)*.282
            haut=3.384+max(0.,2.287**2-a*a)**.5
            socle(o,None,P(s*(a+b)*.5,(5.725+haut)*.5,-.211),
                  (.282,5.725-haut,1.24),SABLE,BLOC,U)
        for t in CÔTÉS:
            o.fut(P(1.919*s,0.,-.211+t*.762),P(1.919*s,3.40,-.211+t*.762),.116,.115,OCRE,GRÈS)
            for h in (.256,.376,3.195,3.32):
                disque(o,P(1.919*s,h,-.211+t*.762),Y,.158,.091,OR,LAITON,12)


def colonne(o,d,c,p,h,e=1.,*,claire=False):
    """Ordre des bornes d'ombrage, du soubassement à la naissance."""
    f=CRAIE if claire else SABLE
    if c is not None:
        c.fut(p-Y*.045,p+Y*h,.289*e,.238*e,f,PLEIN,8)
    o.fut(p+Y*.23*e,p+Y*(h-.26*e),.247*e,.202*e,f,GRÈS,14,nuance=.077)
    for y,r,t,teinte in ((.09,.354,.22,OCRE),(.23,.318,.106,f),(.32,.276,.066,OR),
                         (.436,.257,.142,AZUR),(.539,.28,.044,OR)):
        disque(o,p+Y*y*e,Y,r*e,t*e,teinte,GRÈS if teinte in (f,OCRE) else ÉMAIL,12)
    for y,r,t,col in ((.04,.367,.118,CRAIE),(.161,.323,.126,OCRE),
                      (.245,.286,.065,OR),(.31,.254,.096,AZUR),(.384,.254,.044,OR)):
        disque(o,p+Y*(h-y*e),Y,r*e,t*e,col,GRÈS if col in (CRAIE,OCRE) else ÉMAIL,12)
    for k in range(12):
        v=radial(k*pi/6)
        d.poutre(p+v*.241*e+Y*.554*e,p+v*.199*e+Y*(h-.388*e),.018*e,CRAIE,GRÈS)
        d.fut(p+Y*(h-.572*e)+v*.213*e,p+Y*(h-.203*e)+v*.275*e,.009*e,.051*e,OR,LAITON,5)


def balcon(g,o,d,c):
    """Une terrasse accessible sur la porte. Deux passages sous les volées."""
    for s in CÔTÉS:
        for i,x in enumerate((2.647,7.559)):
            p=P(x*s)
            socle(o,c,p+Y*2.761,(1.018,5.691,2.426),SABLE,BLOC,U)
            for h,t,l,ton in ((.24,.586,1.203,OCRE),(.573,.132,1.106,CRAIE),
                              (3.364,.152,1.147,OCRE),(5.409,.141,1.13,CRAIE)):
                relief(o,p+Y*h,(l,t,2.614),ton,GRÈS,U,.027)
            for j in range(8):
                relief(o,p+Y*(.773+.606*j),(1.046,.043,2.457),TAUPE,BLOC,U)
            for t in CÔTÉS:
                a=p+V*t*1.221
                colonne(o,d,c,a,3.349,1.014)
                for k,rayon,ton in ((0,.441,AZUR),(1,.344,CYAN)):
                    disque(o,a+Y*4.454+V*t*(.041+k*.099),V,rayon,.139,ton,ÉMAIL)
                rosace(d,a+Y*4.454+V*t*.212,U*t,Y,.337,FEU,ÉMAIL,7,OR)
                for h in (3.646,5.14):
                    relief(d,a+Y*h,(.91,.121,.254),CRAIE,GRÈS,U)
                if i: continue
                q=a+V*t*.691+Y*3.018
                o.poutre(a+Y*3.38,q+Y*.36,.076,BRONZE,LAITON)
                o.poutre(a+Y*3.25,q+Y*.36,.047,BRONZE,LAITON)
                lanterne(o,q,U,1.29,FEU,NUIT)
                g.eclairer(q,"ffbf70",4.29,1.16)
        p=P(5.103*s,3.339)
        cintre(o,p,U,V,1.922,1.436,.62,2.419,OCRE,BLOC,n=19,claveaux=True,cle=.06)
        cintre(c,p,U,V,1.923,1.44,.55,2.42,SABLE,n=11)
        for t in CÔTÉS:
            cintre(o,p+V*t*1.238,U,V,1.931,1.461,.213,.136,CRAIE,GRÈS,n=19,claveaux=True)
        for i in range(-10,11):
            a=abs(i)*.185+.085
            h=3.339+1.903*(1.-(a/2.475)**2)**.5
            socle(o,None,P(s*5.103+i*.185,(h+5.592)*.5),(.185,5.592-h,2.244),SABLE,BLOC,U)
        # La paroi basse s'arrête à la naissance de la première volée.
        escalier=[P(s*AXE,h,z) for z,h in VOLÉE]
        gradins(o,c,escalier[:2],LARGEUR,bas=None,teinte=CRAIE,socle=OCRE,nez=SABLE,bord=.187)
        gradins(o,c,escalier[1:],LARGEUR,bas=16.714,teinte=CRAIE,socle=SABLE,nez=OCRE,bord=.187)
        a,b=escalier[:2]
        x=U*(LARGEUR*.5)
        c.face([a-x-Y*.466,a+x-Y*.466,b+x-Y*.466,b-x-Y*.466],OCRE)
        for t in CÔTÉS:
            tour=list(parcours(escalier))
            balustrade(o,c,tour,t*1.528,pierre=SABLE,metal=AZUR,main=OR,rythme=2.61)
            m=P(s*AXE+t*1.47,2.28,5.37)
            cintre(o,m,V,-U,3.314,.946,.296,.352,SABLE,GRÈS,n=18,claveaux=True)
            cintre(c,m,V,-U,3.314,.946,.296,.352,SABLE,n=12)
            anneau(o,m+U*t*.198,V,Y,3.348,.042,OR,LAITON,30,0.,pi,1.01)
            for z,h in ((1.761,5.444),(8.952,2.85)):
                colonne(o,d,c,P(s*AXE+t*1.469,0.,z),h,1.027)
            for j in range(19):
                z=2.041+(j+.5)*.352
                bas=2.28+1.219*(1.-((z-5.37)/3.568)**2)**.5
                haut=ALTIER-.336-(z-1.5)*(ALTIER-PALIER)/7.95
                if haut>bas:
                    socle(o,None,P(s*AXE+t*1.47,(haut+bas)*.5,z),(.273,haut-bas,.352),OCRE,BLOC,U)
            for k in range(8):
                z=10.172+k*.914
                h=PALIER-max(z+.364-11.31,0.)*(PALIER-DALLE)/7.95-.272
                if h<.264: continue
                a=P(s*AXE+t*1.649,.16,z)
                relief(o,a+Y*h*.5,(.113,h,.808),OCRE,GRÈS,U)
                relief(o,a+Y*h*.5+U*t*.04,(.092,h*.864,.658),SABLE,GRÈS,U)
                if h>1.16:
                    disque(o,a+Y*h*.567+U*t*.093,U,.244,.029,AZUR,ÉMAIL,14)
                    rosace(d,a+Y*h*.567+U*t*.119,-V*t,Y,.195,CRAIE,ÉMAIL,7,OR)
            relief(o,P(s*AXE+t*1.645,.113,14.07),(.202,.208,9.43),TAUPE,GRÈS,U)
        q=P(s*AXE,3.184,5.088)
        o.fut(q+Y*.274,q+Y*1.111,.029,.029,BRONZE,FER,6)
        lanterne(o,q,U,1.24,FEU)
        g.eclairer(q,"ffd795",3.42,.84)
    socle(o,c,P(0.,ALTIER-.221),(16.20,.442,3.),SABLE,GRÈS,U)
    for t in CÔTÉS:
        for y,h,prof,ton in ((5.513,.071,2.696,LAQUE),(5.672,.078,3.085,AZUR),
                              (5.819,.096,3.171,CRAIE)):
            relief(o,P(0.,y,t*prof*.47),(16.2,h,.238),ton,GRÈS,U)
        for k in range(-21,22):
            p=P(k*.368,5.536,t*1.393)
            relief(o,p,(.244,.228,.32),OCRE,GRÈS,U)
            relief(d,p+V*t*.162,(.137,.128,.021),OR,LAITON,U)
        balustrade(o,c,list(parcours([P(x*t,ALTIER,z) for x,z in [(8.,1.43),(8.,-1.388),(5.27,-1.388)]])),
                   0.,pierre=SABLE,metal=AZUR,main=OR)
    balustrade(o,c,list(parcours([P(x,ALTIER,1.435) for x in (-4.541,4.541)])),
               0.,pierre=SABLE,metal=AZUR,main=OR,rythme=3.35)
    socle(o,c,P(0.,ALTIER+.421,-1.157),(10.655,.874,.661),OCRE,GRÈS,U)
    relief(o,P(0.,ALTIER+.846,-1.157),(10.809,.128,.814),CRAIE,GRÈS,U)
    p=P(0.,ALTIER+.947,-1.289)
    éventail(o,d,p,U,5.126,[CYAN,GIVRE,PÊCHE,FEU,PÊCHE,GIVRE,CYAN],h=1.179,montant=.068)
    for s in CÔTÉS:
        # Deux mâts de contrepoids marquent l'extrémité des balconnets.
        a=P(s*6.954,ALTIER,-1.099)
        colonne(o,d,c,a,2.882,1.09,claire=True)
        lanterne(o,a+Y*3.438,U,1.545,FEU)
        b=a+Y*2.871
        o.fut(b+Y*.666,b+Y*1.637,.376,.052,CYAN,CUIVRE,9)
        disque(o,b+Y*1.641,Y,.083,.162,OR,LAITON)
        cable(o,b+Y*1.592,p+(U*(s*cos(2*pi/7))+Y*(1.179*sin(2*pi/7)))*4.846,.689,.022,BRONZE,14)
        disque(o,p+U*s*4.542+Y*.03,Y,.372,.226,AZUR,ÉMAIL)
        for j in range(3):
            disque(o,p+U*s*(1.843+j*.898)+Y*.026,Y,.129,.182,OR,LAITON,8)


def rosace_au_sol(o,q,u,r,n):
    """Pavage radial en tesselles jointives, sans relief saillant dans le passage."""
    v=u.cross(Y)
    def a(x,f,haut=0.):return q+(u*cos(x)+v*sin(x))*f*r+Y*haut
    disque(o,q-Y*.008,Y,r,.016,AZUR,BLOC,n*8)
    for k in range(n):
        def t(x,f,y=.003):return a((k+x)*tau/n,f,y)
        for i in range(4):
            for f,g,ton in ((.935,.992,OR),(.778,.902,CRAIE if (k+i)%2 else SABLE)):
                o.face([t(x,y) for x,y in ((i/4,f),(i/4,g),((i+1)/4,g),((i+1)/4,f))],ton,ÉMAIL)
        o.face([t(.317,.854,.006),t(.50,.9,.006),t(.683,.854,.006),t(.5,.8,.006)],TUILES,ÉMAIL)
        for j in CÔTÉS:
            o.face([t(0.,.068),t(.346*j,.319),t(0.,.743)],CYAN if j==1 else GIVRE,ÉMAIL)
            o.face([t(.50,.362),t(.5+j*.195,.574),t(.50,.698)],FEU if j==1 else PÊCHE,ÉMAIL)
    disque(o,q+Y*.002,Y,r*.131,.008,OR,LAITON,n*2)
    disque(o,q+Y*.007,Y,r*.101,.004,TUILES,ÉMAIL,n*2)


def esplanade(o,d,c,r):
    a,b,p,q=PAVAGE
    socle(o,c,P((a+b)*.5,DALLE-.112,(q+p)*.5),(b-a,.224,q-p),TAUPE,BLOC,U)
    for j in range(33):
        n=20
        for i in range(n+(j%2)):
            x=max(0.,i-.5*(j%2))
            y=min(n,i+1.-.5*(j%2))
            pale(o,P(a+(x+y)*.56,DALLE+.003,p+.8*(j+.5)),U,-V,
                 1.12*(y-x)-.016,.786,r.choice(PAVÉS),BLOC)
    for s in CÔTÉS:
        for x,ton,l in ((4.104,OCRE,.421),(3.806,AZUR,.087),(4.396,AZUR,.087)):
            pale(o,P(s*x,DALLE+.007,9.20),U,-V,l,26.398,ton,ÉMAIL)
        for j in range(33):
            t=P(s*4.104,DALLE+.010,p+.8*(j+.5))
            pale(d,t,U,-V,.284,.26,CRAIE,ÉMAIL)
            pale(d,t+Y*.002,(U-V)*.707,-(V+U)*.707,.162,.162,CYAN,ÉMAIL)
        for x in (-1,1):
            pale(o,P(s*8.331,DALLE+.006,9.20)+U*x*.113,U,-V,.102,26.399,OCRE,GRÈS)
    for z,rad,n in ((2.331,1.596,9),(10.343,3.376,14),(20.,2.11,7)):
        rosace_au_sol(o,P(0.,DALLE+.009,z),U,rad,n)
    for s in CÔTÉS:
        a=P(s*AXE,DALLE+.01,20.828)
        rosace_au_sol(d,a,U,1.074,7)
        rosace_au_sol(d,P(8.617*s,DALLE+.01,5.02),U,1.494,7)


def construire(racine,nom="SeuilLexio"):
    g=Fabrique(nom,"lexio",racine)
    c=g.contact(CLE,"MarchesClaires")
    o=g.lot(CLE,"PorteDesLames")
    d=g.lot(CLE,"ProcheLamesEtClous")
    battants(o,d,c)
    balcon(g,o,d,c)
    sol=g.lot(CLE,"ParvisDesRosaces")
    esplanade(sol,d,c,g.r)
    g.ajouter(CLE,o,d,sol,c)
    composer(g)
    mobilier(g)
    contour(g)
    from lexio_seuil_route import bords
    bords(g,Relief(racine,"lexio"))
    for ligne,bank in enumerate((BANQUE,FIN)):
        i=0
        for ob in g.lots[bank]:
            if not ob.name.startswith("Appuis"):i+=1
            ob.location=(14.*(i%8),-17.*(i//8+ligne*4),0.)
    g.finir(P(0.,3.4,5.),35.,appuis=[BANQUE])


def orienter(g,nom,p,u,e=1.,distance=0):
    poser(g,nom,p,atan2(u.z,u.x),e,distance)


def fût(o,d,c,p,h,col):
    c.fut(p-Y*.417,p+Y*h,.176,.088,CEDRE,PLEIN,7)
    o.fut(p-Y*.497,p+Y*.453,.28,.219,SABLE,BLOC,9)
    o.fut(p+Y*.37,p+Y*(h+.16),.146,.092,CEDRE,BOIS,9)
    for y,r,t,ton in ((.377,.234,.072,OCRE),(.514,.203,.148,col),(.629,.194,.038,OR),
                      (h-.24,.148,.175,col),(h-.378,.155,.029,OR),(h+.083,.127,.148,OR)):
        disque(o,p+Y*y,Y,r,t,ton,ÉMAIL,9)
    for a0 in (0.,pi):
        d.courbe([p+Y*(.627+.91*j/21)+radial(j*.74+a0)*.144 for j in range(22)],.012,OR,LAITON,5)


def mobilier(g):
    r=Random(70833)
    n=Y*0.
    o,d,c=lots(g,"FeuDesPergolas")
    fût(o,d,c,n,3.682,CYAN)
    q=Y*3.462
    o.poutre(q-Z*.258,q+Z*.997,.129,LAQUE)
    o.courbe([q-Y*.836,q-Y*.383+Z*.205,q+Z*.772-Y*.044],.056,BRONZE,LAITON,6)
    lanterne(o,q-Y*.442+Z*.901,X,1.479,FEU,NUIT)
    o.fut(q+Y*.322,q+Y*.805,.143,.017,OR,LAITON,8)
    for t in CÔTÉS:
        a=q+X*t*.044+Z*.303-Y*.15
        d.face([a,a+Z*.371,a+Z*.371-Y*.409,a+Z*.181-Y*.668,a-Y*.411],CYAN,ÉTOFFE,
               [(0.,1.),(1.,1.),(1.,.32),(.5,0.),(0.,.32)],vent=[0,0,.052,.09,.052])
    g.ajouter(BANQUE,o,c)
    g.ajouter(FIN,d)
    o,d,c=lots(g,"JarresDesMarches")
    disque(c,Y*.362,Y,.378,.762,SABLE,PLEIN,8)
    o.fut(n-Y*.183,Y*.126,.412,.419,SABLE,GRÈS,10)
    pot(o,Y*.123,.476,.808,CYAN,True,12)
    for k in range(12):
        u=radial(k*pi/6)
        a=Y*.511+u*.481
        rosace(d,a,Y.cross(u),Y,.117,CRAIE,ÉMAIL,6)
    for s in CÔTÉS:anneau(o,Y*.762+X*s*.374,X,Y,.16,.03,OR,LAITON,12)
    gerbe(o,Y*.895,r,1.986,False,n=18)
    gerbe(d,Y*.915,r,2.739,True,n=9)
    g.ajouter(BANQUE,o,c)
    g.ajouter(FIN,d)
    o,d,c=lots(g,"AssiseDuBord")
    c.bloc(Y*.175,(2.43,.579,.716),SABLE)
    c.bloc(Y*.719-Z*.297,(2.422,.58,.103),SABLE)
    for s in CÔTÉS:
        a=X*.947*s
        o.bloc(a+Y*.075,(.246,.662,.609),OCRE,BLOC)
        relief(o,a+Y*.35,(.301,.116,.731),CRAIE,GRÈS)
        o.poutre(a-Z*.274+Y*.327,a-Z*.335+Y*1.03,.099,CEDRE)
        for z in (-.31,.277):
            disque(d,a+Y*.173+Z*z,Z,.069,.061,OR,LAITON,8)
    for j in range(5):
        relief(o,Y*.439+Z*.136*(j-2),(2.447,.066,.131),CEDRE)
    for j in range(3):
        q=Y*(.623+.147*j)-Z*(.294+.012*j)
        relief(o,q,(2.412,.136,.075),CEDRE)
        for s in CÔTÉS:
            disque(d,q+X*1.123*s+Z*.046,Z,.016,.018,OR,LAITON,7)
    for j in range(-4,5):rosace(d,Y*.763+X*.214*j-Z*.253,X,Y,.081,FEU)
    g.ajouter(BANQUE,o,c)
    g.ajouter(FIN,d)
    for k,col in enumerate((CYAN,TUILES)):
        o,d,c=lots(g,"TenteDuVent"+str(k))
        h=3.116
        a,b=2.621,1.965
        for s in CÔTÉS:
            for t in CÔTÉS:
                q=X*s*a+Z*t*b
                fût(o,d,c,q,h,col)
                u=q+Y*(h-.086)
                o.poutre(u-Y*.721,u-X*s*.887,.092,CEDRE)
                o.poutre(u-Y*.649,u-Z*t*.766,.116,CEDRE)
                o.fut(u+Y*.164,u+Y*.669,.133,.019,BRONZE,LAITON,9)
            o.poutre(X*s*a-Z*(b+.189)+Y*h,X*s*a+Z*(b+.189)+Y*h,.162,LAQUE)
            q=Y*(h+.039)+Z*b*s
            o.poutre(q-X*(a+.188),q+X*(a+.188),.154,LAQUE)
            o.poutre(q-X*a,q+Y*1.327,.113,LAQUE)
            o.poutre(q+X*a,q+Y*1.327,.113,LAQUE)
            o.poutre(q,q+Y*1.327,.126,CEDRE)
            disque(o,q+Y*.359+Z*s*.054,Z,.306,.132,AZUR,ÉMAIL)
            rosace(d,q+Y*.359+Z*s*.125,X*s,Y,.246,CRAIE,ÉMAIL,7,OR)
            haut=Y*(h+1.423)+X*.087*s
            bas=Y*(h+.076)+X*(a+.191)*s
            e=Z*(b+.334)
            toile_tendue(o,haut-e,haut+e,bas+e,bas-e,CRAIE,col,-Y*.266,les=7,hauteur=11,motif=2)
            for i in range(-6,7):
                m=bas+Z*(i*.352)
                d.face([m-Z*.175,m+Z*.175,m+Z*.174-Y*.211,m-Y*.364,m-Z*.174-Y*.211],
                       col if i%2 else CRAIE,ÉTOFFE,
                       [(0.,1.),(1.,1.),(1.,.4),(.5,0.),(0.,.4)],vent=[0.,0.,.068,.114,.068])
        o.poutre(Y*(h+1.418)-Z*2.444,Y*(h+1.418)+Z*2.444,.215,BRONZE)
        o.poutre(Y*h+X*a,Y*h-X*a,.104,LAQUE)
        for s in CÔTÉS:
            q=Y*(h-.473)+X*1.991*s
            lanterne(d,q,X,1.038,FEU)
            d.fut(q+Y*.284,q+Y*.481,.022,.021,BRONZE,FER,5)
        g.ajouter(BANQUE,o,c)
        g.ajouter(FIN,d)


def promenade(g,o,d,c):
    """Trois portées divergent comme les nervures du grand éventail."""
    def q(i,s):
        return P(s*(5.73+.343*i*i),5.64+.411*sin(i*1.72+s*.37),22.28+i*3.97)
    for i in range(4):
        for s in CÔTÉS:
            a=q(i,s)
            p=P(0.,0.,0.)+U*(5.73+.343*i*i)*s+V*(22.28+i*3.97)
            fût(o,d,c,p,a.y-p.y,AZUR)
            if i>0:
                o.poutre(q(i-1,s),a,.116,LAQUE)
                for k in range(1,9):
                    b=q(i-1,s).lerp(a,k/9.)-Y*.023
                    t=.336+.469*sin(k*pi/9)
                    o.face([b-V*.159,b+V*.16,b-Y*t],(CYAN,TUILES,FEU,CRAIE)[(i+k)%4],ÉTOFFE,
                           [(.0,.0),(1.,.0),(.5,1.)],vent=[0.,0.,.132])
            else:
                o.fut(a,a+Y*.733,.149,.032,BRONZE,LAITON,8)
            if i<=1:
                b=a-U*s*.775
                o.poutre(a,b,.123,CEDRE)
                o.poutre(a-Y*.638,b+U*s*.072,.077,CEDRE)
                lanterne(o,b-Y*.574,U,1.718,FEU)
                d.fut(b,b-Y*.179,.021,.022,OR,LAITON,6)
        a,b=q(i,-1),q(i,1)
        if i==3:
            cable(o,a,b,1.417,.043,CEDRE,n=29)
            for k in range(1,15):
                f=k/15.
                p=a.lerp(b,f)-Y*5.668*f*(1.-f)
                l=.343+.323*abs(cos(k*pi/3.5))
                d.fut(p,p-Y*l,.016,.018,BRONZE,FER,5)
                disque(d,p-Y*l,V,.143,.056,AZUR,ÉMAIL,10)
                rosace(d,p-Y*l-V*.036,-U,Y,.117,FEU,ÉMAIL,7)
            continue
        x,y=q(i+1,-1),q(i+1,1)
        s=i%2
        if s:a,b,x,y=b,a,y,x
        # Fente de lumière entre deux lés, avec vraie retombée concave.
        t=.668 if s else .757
        m=a.lerp(b,t)
        n=x.lerp(y,t-.183)
        for A,B,C,D,ton,filet,creux in (
                (a,m,n,x,CRAIE,CYAN,.736),
                (m.lerp(b,.083),b,y,n.lerp(y,.081),PÊCHE,CRAIE,.446)):
            toile_tendue(o,A.lerp(D,.023),B.lerp(C,.023),C.lerp(B,.023),D.lerp(A,.023),
                         ton,filet,-Y*creux,les=7,hauteur=13,motif=1)
        o.fut(a,b,.039,.037,BRONZE,FER,6)


def contour(g):
    cle="jardin_marches"
    o=g.lot(cle,"MarchandDeSenteurs")
    c=g.contact(cle,"JardinDesBalcons")
    d=g.lot(cle,"ProcheBrinsDesSenteurs")
    promenade(g,o,d,c)
    décor(g,o,d,c)
    for s in CÔTÉS:
        for i,(x,z) in enumerate(((4.994,2.638),(5.916,7.548),(8.766,11.156),
                                  (9.17,18.761),(9.311,-2.496),(10.027,21.411))):
            orienter(g,"JarresDesMarches",P(x*s,DALLE,z),U,(.871,.841,1.174)[i%3],147)
        for x,z in ((10.,14.818),(10.33,1.074),(12.614,23.049),(17.914,-3.124)):
            orienter(g,"AssiseDuBord",P(s*x,DALLE if x<11. else 0.,z),V*s)
        for x,z in ((9.689,-3.037),(10.176,8.231),(10.392,20.676),(7.244,41.316)):
            orienter(g,"FeuDesPergolas",P(s*x,DALLE if x<11. and z<22. else 0.,z),V*s)
    g.ajouter(cle,o,d,c)
    arbres=[(-14.,-4.1,1,1.123),(15.,-8.,0,.901),(-19.1,14.4,0,.941),(16.71,17.74,2,1.195),
            (10.121,26.42,0,.984),(-11.21,26.541,1,1.012),(-6.34,37.,0,.886),(8.01,37.64,1,.945),
            (-11.6,44.27,2,1.01),(13.37,41.48,2,1.067),(-23.73,-3.,2,1.04),(24.17,6.6,1,1.149),
            (-24.124,8.422,2,1.188),(21.422,-14.4,2,1.211),(-5.4,-12.,0,1.113),(6.3,-13.7,1,1.024),
            (-15.99,32.14,2,.941),(17.73,34.4,2,.874),(-27.77,18.5,1,1.011),(29.72,26.,0,.906),
            (14.,-26.,2,.966),(9.,-31.2,0,.936),(-6.,-27.,1,1.033),(-22.,-18.,2,1.11)]
    r=Random(708044)
    for i,(x,z,k,e) in enumerate(arbres):
        planter(g,k,P(x,0.,z),r.random()*tau,e)
        for j in range(11):
            a=2.39996*j+i
            l=r.uniform(.834,2.694)
            b,h=x+l*cos(a),z+l*sin(a)
            if abs(b)<5.48 or abs(b)<11.615 and -4.6<h<22.86:continue
            fleurir(g,(i+j*i+j//2)%4,P(b,0.,h),a,r.uniform(.748,1.172))
    for s in CÔTÉS:
        for j in range(4):
            q=P(s*(5.73+.343*j*j),0.,22.28+j*3.97)
            for i in range(8):
                t=q+V*r.uniform(-.761,.893)+U*s*r.uniform(.127,1.149)
                if (t-O).dot(V)>22.665:fleurir(g,(i+j)%4,t,i,r.uniform(.88,1.209))


def flacon(d,p,h,ton):
    for y,z,a,b,col,mat in ((0.,.079,.226,.261,OR,LAITON),(.077,.506,.248,.273,ton,VITRE),
                            (.506,.719,.273,.113,ton,VITRE),(.719,.884,.113,.124,ton,ÉMAIL),
                            (.799,.904,.149,.153,OR,LAITON),(.904,1.,.112,.125,TAUPE,BOIS)):
        d.fut(p+Y*y*h,p+Y*z*h,a*h,b*h,col,mat,9)
    disque(d,p+Y*.29*h,Y,.272*h,.101*h,CRAIE,GRÈS,9)


def distillerie(g,o,d,c,p,u):
    """Le bouilleur des fleurs d'agrumes. L'atelier s'ouvre sur trois côtés."""
    v=u.cross(Y)
    orienter(g,"TenteDuVent1",p,u)
    peint=(AZUR,TUILES,CYAN,"65884a","75608a","ad4157")
    table=meuble(o,c,p-v*1.382,u,4.478,.861,.922,CEDRE)
    # Trois cerclages suivent le galbe de la cuve battue.
    a=table-u*.983
    disque(o,a+Y*.08,Y,.423,.157,NUIT,FER)
    for h,z,r,t,col in ((.109,.261,.303,.427,CEDRE),(.261,.582,.427,.416,TUILES),
                        (.582,.723,.416,.314,OCRE),(.723,.929,.314,.229,OCRE),
                        (.929,1.05,.229,.072,SABLE)):
        o.fut(a+Y*h,a+Y*z,r,t,col,CUIVRE,24,nuance=.093)
    for y,r in ((.142,.374),(.32,.43),(.583,.419),(.753,.3),(.93,.229),(1.046,.102)):
        disque(o,a+Y*y,Y,r,.039,OR,LAITON,24)
    for j in range(16):
        t=radial(j*pi/8)
        d.fut(a+Y*.756+t*.292,a+Y*.929+t*.228,.007,.011,OR,LAITON,5)
        disque(d,a+Y*.561+t*.412,t,.016,.028,BRONZE,LAITON,7)
    for s in CÔTÉS:
        anneau(d,a+u*.425*s+Y*.487,u,Y,.105,.021,BRONZE,LAITON,12)
        disque(d,a+v*.419*s+Y*.443,v,.092,.032,NUIT,FER,10)
        disque(d,a+v*.438*s+Y*.443,v,.073,.009,CRAIE,ÉMAIL,10)
        d.poutre(a+v*.445*s+Y*.433,a+v*.445*s+Y*.494-u*.039,.009,LAQUE,FER)
    b=table+u*.554
    disque(o,b+Y*.192,Y,.326,.385,AZUR,ÉMAIL)
    disque(o,b+Y*.374,Y,.338,.036,OR,CUIVRE)
    disque(o,b+Y*.398,Y,.306,.02,CYAN,VITRE)
    # Col-de-cygne, puis quatre tours du serpentin sur son montant.
    o.fut(b,b+Y*1.277,.037,.033,NUIT,FER,9)
    serpentin=[a+Y*1.026,a+Y*1.232,a+Y*1.411+u*.061,a+Y*1.504+u*.251,
               b+Y*1.504-u*.434,b+Y*1.419-u*.267]
    for j in range(65):
        t=j*pi/8
        serpentin.append(b+Y*(1.305-j*.0134)-u*(.21*cos(t))+v*.21*sin(t))
    serpentin += [b+v*.344+Y*.464-u*.196,b+v*.369+Y*.423,b+v*.387+Y*.374]
    o.courbe(serpentin,.027,PÊCHE,CUIVRE,8,lisser=True)
    for j in range(5):disque(d,serpentin[j],Y,.052,.04,OR,LAITON,9)
    flacon(d,b+v*.384,.326,GIVRE)
    g.eclairer(a+Y*.657+v*1.016+u*.568,"ffd398",3.41,1.04)
    for j in range(2):
        for k in range(4):
            q=table+u*(1.096+k*.251)+v*(j*.26-.11)
            flacon(d,q,.338+.057*((j+k)%3),peint[(k+3*j)%6])
    bouquet(o,d,table-u*1.833,1.186)
    for t in CÔTÉS:
        q=p+u*1.96*t+v*1.043
        a=meuble(o,c,q,v,1.716,.827,.722,LAQUE)
        for j in range(3):
            b=a+v*(j-1)*.52
            if t==1:
                pot(o,b,.214,.248,peint[2*j],True)
                gerbe(d,b+Y*.207,Random(762+j),.823,True,n=9)
            else:
                disque(o,b+Y*.046,Y,.227,.088,OCRE,TERRE)
                disque(d,b+Y*.095,Y,.205,.016,CYAN,ÉMAIL)
                for k in range(9):
                    x=b+radial(k*2.39)*(.141*(k/9.)**.5)+Y*(.174-.046*(k/9.))
                    d.boule(x,(.051,.045,.051),("fea32b","c5b439","f66a34")[j],FRUIT,6,3)
        a=p+u*t*2.463-v*.471
        baril(o,a,.856,.379)
        disque(c,a+Y*.431,Y,.364,.866,TAUPE,PLEIN,8)
        tasse(d,a+Y*.847,peint[t])
        orienter(g,"JarresDesMarches",p+v*2.387+u*2.825*t,u,.938,121)
    # Claustra et petits cartons de séchage, fixés au revers du comptoir.
    socle(o,c,p-v*2.159+Y*1.473,(4.948,2.966,.08),AZUR,BOIS,u)
    for i in range(-10,11):
        q=p-v*2.212+u*.231*i
        relief(o,q+Y*1.467,(.217,2.896,.065),CEDRE if i%2 else LAQUE,BOIS,u)
        for t in CÔTÉS:
            disque(d,q+Y*(1.448+t*1.267)-v*.039,v,.018,.024,OR,LAITON,7)
    for y in (.491,1.97,2.746):relief(o,p-v*2.256+Y*y,(5.164,.106,.096),LAQUE,BOIS,u)
    for i in (-1,0,1):
        a=p-v*2.319+u*1.471*i+Y*1.241
        pale(o,a,-u,Y,1.268,1.214,CRAIE,ÉTOFFE)
        for x in CÔTÉS:
            relief(o,a+Y*x*.611,(1.292,.059,.055),OR,LAITON,u)
        for k in range(5):
            w=(u*cos(k*2.399)+Y*sin(k*2.399))
            rosace(d,a+w*.342-v*.009,-u,Y,.165,peint[(k+i)%6],ÉMAIL,7)
        rosace(d,a-v*.006,-u,Y,.208,AZUR,ÉMAIL,7)
    for i in (-1,1):
        a=p-v*2.103+u*.613*i
        for j in range(2):
            q=a+Y*(1.574+j*.485)
            pale(d,q,u,Y,.779,.363,CRAIE,ÉTOFFE)
            for k in (-1,1):
                rosace(d,q+u*.205*k+v*.005,u,Y,.145,peint[(j+i+k)%6],ÉMAIL,6)
            for x in CÔTÉS:disque(d,q+u*.351*x+Y*.136+v*.008,v,.016,.017,OR,LAITON,7)
    for k in range(3):
        q=p-v*1.933+Y*(1.324+k*.489)
        relief(o,q,(4.948,.067,.298),CEDRE,BOIS,u)
        for t in CÔTÉS:
            relief(o,q+u*t*1.976-Y*.097,(.053,.168,.247),BRONZE,FER,u)
            for i in range(4):
                z=q+u*t*(2.271-i*.228)+Y*.037
                flacon(d,z,.246+.041*((i+k)%3),peint[(i+k+t)%6])
    for t in CÔTÉS:
        relief(o,p+u*t*1.976-v*2.061+Y*1.496,(.082,3.068,.083),CEDRE,BOIS,u)
    for k in range(-4,5):
        a=p+u*.51*k+v*1.973+Y*3.097
        l=.242+.211*cos(k*1.468)
        d.fut(a,a-Y*l,.007,.007,BRONZE,FER,5)
        flacon(d,a-Y*(l+.214),.214,peint[k%len(peint)])
    for k in range(3):
        a=p-v*2.802+u*(k-1)*1.311
        socle(o,c,a+Y*.247,(1.243,.532,.826),TAUPE,BOIS,u)
        relief(o,a+Y*.516,(1.302,.083,.891),CEDRE,BOIS,u)
        for j in range(6):
            b=a+u*(j%3-1)*.399+v*(j//3-.5)*.424+Y*.552
            pot(d,b,.158,.205,peint[k],False,7)
            gerbe(d,b+Y*.172,Random(138+k+j),.86,True,n=7)


def bassin(g,o,d,c,p,u):
    """Deux vasques à sept becs. Les filets d'eau s'arrêtent dans chaque coupe."""
    v=u.cross(Y)
    disque(c,p+Y*.309,Y,2.053,.737,SABLE,PLEIN,28)
    o.fut(p-Y*.098,p+Y*.117,2.304,2.228,OCRE,GRÈS,28)
    o.fut(p+Y*.117,p+Y*.543,1.938,2.005,AZUR,ÉMAIL,28)
    disque(o,p+Y*.142,Y,2.071,.078,CRAIE,GRÈS,28)
    disque(o,p+Y*.555,Y,2.094,.109,SABLE,GRÈS,28)
    disque(o,p+Y*.614,Y,1.872,.022,"449e9c",VITRE,42)
    anneau(o,p+Y*.618,u,v,1.995,.096,CRAIE,GRÈS,42)
    disque(c,p+Y*1.696,Y,.423,2.678,SABLE,PLEIN,8)
    o.fut(p+Y*.623,p+Y*2.883,.291,.126,OCRE,GRÈS,12)
    for h,r,bas,saillie in ((1.461,1.026,.627,.582),(2.445,.616,1.466,.252)):
        q=p+Y*h
        o.fut(q-Y*.403,q-Y*.198,r*.37,r*.676,CRAIE,GRÈS,21)
        o.fut(q-Y*.198,q-Y*.021,r*.676,r,CYAN,ÉMAIL,21)
        disque(o,q-Y*.018,Y,r,.031,"5dc5c5",VITRE,21)
        anneau(o,q,u,v,r,.043,OR,LAITON,28)
        for j in range(7):
            a=u*cos(j*tau/7)+v*sin(j*tau/7)
            b=a.cross(Y)
            t=q+a*r
            o.fut(t-a*.121,t+a*.106,.073,.057,BRONZE,LAITON,8)
            points=[t+a*(.086+saillie*k/10)-Y*(h-bas+.011)*(k/10)**2 for k in range(11)]
            o.courbe(points,[.038-.0016*k for k in range(11)],"93daca",VITRE,6,lisser=True)
            d.courbe([x+b*.021 for x in points],.006,"e1ffed",ÉMAIL,4)
            for k in (0,1):
                anneau(d,points[-1]+Y*(.011+.002*k),a,b,.081+.079*k,.008,"dbf5e1",ÉMAIL,11,
                       depart=.33,fin=5.787)
    disque(o,p+Y*2.872,Y,.235,.127,OR,LAITON,12)
    o.boule(p+Y*3.119,(.292,.377,.292),AZUR,ÉMAIL,12,6)
    for j in range(14):
        a=u*cos(j*tau/14)+v*sin(j*tau/14)
        o.fut(p+Y*2.831+a*.149,p+Y*3.331+a*.419,.073,.014,OR,LAITON,6)
        rosace(d,p+a*1.992+Y*.358,Y.cross(a),Y,.167,FEU,ÉMAIL,7)
    # Les deux demi-couronnes laissent le passage libre dans l'axe du jardin.
    for t in CÔTÉS:
        poses=[]
        for i in range(6):
            a=(i-2.5)*.394
            w=(v*sin(a)+u*cos(a))*t
            q=p+w*4.793
            colonne(o,d,c,q,3.293,.938,claire=True)
            poses.append((q+Y*3.293,w))
            if i in (0,5):
                orienter(g,"JarresDesMarches",q+w*1.06,Y.cross(w),1.041,119)
            if i in (1,4):
                q=q+Y*2.944-w*.54
                o.poutre(q+Y*.307,q+w*.521+Y*.307,.086,LAQUE)
                lanterne(o,q,Y.cross(w),1.126,FEU)
        for j,((a,t1),(b,t2)) in enumerate(zip(poses,poses[1:])):
            for f in (-.473,.554):o.poutre(a+t1*f,b+t2*f,.128,LAQUE)
            for i in range(4):
                h=(i+.215)/4
                q=a.lerp(b,h)+Y*.126
                k=t1.lerp(t2,h)
                o.poutre(q-k*.812,q+k*.841,.102,CEDRE)
                if i%2==0:
                    gerbe(d,q+k*.527,Random(813+j*4+i),1.366,True,n=9)
                    o.courbe([q+k*.509,q+k*.644-Y*.313,q+k*.62-Y*.696],.017,"657036",TRONC,4)
                    for n in range(5):
                        z=q+k*.649-Y*(.122+n*.134)
                        feuille(d,z,(b-a)*.122*(-1)**n+Y*.037,k*.089,"8aaa4e")
        for j in (1,3):
            a,w=poses[j]
            b,r=poses[j+1]
            orienter(g,"AssiseDuBord",(a+b)*.5-Y*3.293-(w+r)*.325,
                     -Y.cross((w+r).normalized()),.814,144)


def décor(g,o,d,c):
    for s in CÔTÉS:
        q=P(s*16.873,0.,5.)
        disque(o,q-Y*.081,Y,5.854,.207,SABLE,BLOC,36)
        disque(c,q-Y*.081,Y,5.854,.207,SABLE,PLEIN,36)
        q+=Y*.0225
        for rayon in (3.918,4.633,5.568):
            anneau(o,q,U,V,rayon,.026,OCRE,ÉMAIL,47)
        for i in range(14):
            a=radial(tau*i/14)
            z=q+a*5.173+Y*.004
            pale(d,z,a,Y.cross(a),.362,.416,CYAN,ÉMAIL)
            pale(d,z+Y*.002,a,Y.cross(a),.275,.329,SABLE,ÉMAIL)
        if s<0:distillerie(g,o,d,c,q,-V)
        else:bassin(g,o,d,c,q,V)
