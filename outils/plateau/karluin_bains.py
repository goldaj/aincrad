"""Une salle de bains au nord du pays des ruines.

Les pieds anglais servent uniquement aux cotes intérieures. La toiture
ajourée, le perron et la galerie de service sont des choix du projet.
Le jardin s'appuie sur le bois qui borde la cuve dans le manga.
"""
from karluin_tasses import *
from karluin_chute import jet
from karluin_ouvrages import baie as jour
from karluin_paliers import escalier_pierre
from karluin_verger import planter,brassee
from karluin_fete import garnir, BORDURES
from karluin_bains_plan import (
    ANGLE,RUE,SALLE,BASSIN,EAU,LARGEUR,PROFONDEUR,BAIE,
    COTE_A,COTE_B,JARDIN,RIVE,AXE,PERRON,MARCHES,cote,
)


U=radial(ANGLE)
V=U.cross(Y)
L=LARGEUR*.5
H=PROFONDEUR*.5
CEDRES=("926341","b67648","784f37","885048","ac7044","bc8b5b")
SECS=("683e32","74493b","885643","724937")
LUMEN="ffcc87"
LAITON_DOUX="b58e5f"
INDIGO="2e4960"
DOUCINE="46555c"
AGATHE="408786"
PERLE="b8e3c9"
CALCITE="e6d3ac"
GRANITE=("8c8983","8e999b","909999","9ba09d","93928c","a2a3a2","ada39b")
VOLCAN=("405158","40575b","4c6066","425862","496363","455458")
AZUR=("476866","568184","528482","619b93","619894","438082")
PAYS=("38713f","508c41","659940","427f41","346943","568738")
JARDIN_SEC=("8a9e3f","58884d","698e37","829647","447c3b","679b58")


def p(x,z,h=SALLE):
    return point(*cote(x,z,h))


def dalle(o,d,c,x1,x2,z1,z2,h,teintes,r,format=.762):
    n=max(1,round((x2-x1)/format))
    m=max(1,round((z2-z1)/format))
    l,e=(x2-x1)/n,(z2-z1)/m
    t=p((x1+x2)*.5,(z1+z2)*.5,h)
    bloc(o,c,t-Y*.139,(x2-x1,.278,z2-z1),DOUCINE,GRÈS,U,0.)
    # Les joints laissent apparaître l'assise continue. Les nuances et
    # les veines suivent la pierre et ne changent pas le contact.
    for i in range(n):
        for j in range(m):
            q=p(x1+(i+.5)*l,z1+(j+.5)*e,h)
            moellon(d,q-Y*.061,l-.009,.144,e-.011,U,r.choice(teintes),.028,
                    i*3+j,GRÈS)


def granit(g,o,d,c,eau,jets,poli,r):
    # Le plan clair et la pierre volcanique emploient le même module
    # de 0,762 m. Les deux bandes résiduelles sont sous les margelles.
    dalle(o,poli,c,-L,L,RIVE,H,SALLE,GRANITE,r)
    dalle(o,poli,c,-L,L,-H,JARDIN,SALLE,GRANITE,r)
    dalle(o,poli,c,-L,COTE_A,JARDIN,RIVE,SALLE,GRANITE,r)
    dalle(o,poli,c,COTE_B,L,JARDIN,RIVE,SALLE,GRANITE,r)
    dalle(o,poli,c,COTE_A,COTE_B,JARDIN,RIVE,BASSIN,AZUR,r,.383)
    escalier_pierre(o,d,c,MARCHES,VOLCAN,r,rives=(),bord=.019)
    palier=p((COTE_A+COTE_B)*.5,AXE,EAU)
    pale(eau,palier,U,-V,COTE_B-COTE_A,RIVE-JARDIN,"558c86",vent=1.)
    for i,tr in enumerate(MARCHES):
        a,b=point(*tr.debut),point(*tr.fin)
        for k in range(tr.marches):
            t=a.lerp(b,k/tr.marches)
            d.bloc(t+Y*.006,(.073,.016,RIVE-JARDIN-.017),CALCITE,GRÈS,equerre(U))
    for x,z,w,axe in [((COTE_A+COTE_B)*.5,RIVE,(COTE_B-COTE_A),U),
                      ((COTE_A+COTE_B)*.5,JARDIN,COTE_B-COTE_A,-U),
                      (COTE_A,AXE,RIVE-JARDIN,-V)]:
        v=axe.cross(Y)
        q=p(x,z)
        # Le bord du mur à l'ouest est à x négatif, hors du bassin.
        if x==COTE_A: v=-U
        bloc(o,c,q+v*.132-Y*.364,(w,.751,.271),DOUCINE,BLOC,axe,.012)
        n=ceil(w/.779)
        for j in range(n):
            t=q+axe*w*((j+.5)/n-.5)
            assise(d,t+v*.112+Y*.009,(w/n-.008,.079,.337),r.choice(VOLCAN),GRÈS,axe,.016)
            for k in (0,1,2):
                t0=t-v*.011-Y*(.137+.217*k)
                d.bloc(t0,(w/n-.011,.214,.016),r.choice(AZUR),ÉMAIL,equerre(axe))
        t=q+v*.348
        d.bloc(t+Y*.013,(w,.017,.08),LAITON_DOUX,LAITON,equerre(axe))
    # Robinets en bois et bronze aux deux angles du fond.
    for z in (-2.706,-1.03):
        t=p(-3.247,z)
        bloc(o,c,t+Y*.276,(.33,.572,.338),SECS[1],BOIS,U,.034)
        d.bloc(t+Y*.617+U*.196,(.827,.137,.247),SECS[3],BOIS,equerre(U))
        disque(d,t+Y*.603+U*.625,U,.093,.132,BRONZE,LAITON,10)
        d.fut(t+Y*.631+U*.668,t+Y*.53+U*.668,.083,.113,LAITON_DOUX,LAITON,10)
        roue(d,t+Y*.773,V,U,.144,5)
        disque(d,t+Y*.741,Y,.033,.234,BRONZE,LAITON,9)
        a=t+Y*.534+U*.668
        b=point(a.x,EAU,a.z)
        jet(jets,a,b,U,.437,portee=.033,ton=PERLE)
        for w in (.131,.186,.277): anneau(d,b+U*.033+Y*.004,U,V,w,.006,PERLE,ÉMAIL,17)


def cloison(o,d,c,t,u,l,h,r,bas=False):
    v=u.cross(Y)
    bloc(o,c,t+Y*h*.5,(l,h,.197),SECS[2],BOIS,u,.0)
    n=ceil(l/.211)
    for i in range(n):
        q=t+u*l*((i+.5)/n-.5)
        for s in (-1,1):
            o.bloc(q+Y*h*.5+v*s*.112,(l/n-.009,h-.012,.048),
                   r.choice(CEDRES),BOIS,equerre(u))
    for y in (.202,.418,h-.174) if bas else (.238,h-.217):
        o.bloc(t+Y*y,(l+.077,.163,.377),SECS[0],BOIS,equerre(u))
        d.bloc(t+Y*y,(l-.011,.047,.397),LAITON_DOUX,LAITON,equerre(u))


def claustra(o,d,c,t,u,l,h,bas,r):
    v=u.cross(Y)
    cloison(o,d,c,t,u,l,bas,r,True)
    n=max(2,round(l/1.211))
    for i in range(n+1):
        q=t+Y*bas+u*l*(i/n-.5)
        o.bloc(q+Y*(h-bas)*.5,(.113,h-bas,.164),r.choice(SECS),BOIS,equerre(u))
        if i==n: break
        for j in range(1,6):
            t0=q+u*(l/n*j/6.)
            d.bloc(t0+Y*(h-bas)*.5,(.034,h-bas,.051),CEDRES[i%6],BOIS,equerre(u))
        for j in (0,1):
            q0=q+Y*(h-bas)*(.21+.48*j)
            o.bloc(q0+u*l/n*.5,(l/n,.058,.099),SECS[1],BOIS,equerre(u))
            disque(d,q0+u*l/n*.5+v*.063,v,.073,.023,LAITON_DOUX,LAITON,8)
    for y in (bas,h-.12):
        o.bloc(t+Y*y,(l,.147,.311),SECS[2],BOIS,equerre(u))
    c.bloc(t+Y*(h+bas)*.5,(l,h-bas,.114),PIERRE,PLEIN,equerre(u))


def charpente(g,o,d,c,r):
    # Dans l'axe du palier, l'ouverture ne coupe ni la galerie
    # intérieure ni les chaises sur le côté sud.
    porte=1.927
    for a,b in [(-H,BAIE-porte*.5),(BAIE+porte*.5,H)]:
        l=b-a
        cloison(o,d,c,p(L+.173,(a+b)*.5),-V,l,4.087,r)
    q=p(L+.139,BAIE)
    bloc(o,c,q+Y*3.411,(porte,1.386,.324),SECS[0],BOIS,-V,.019)
    for s in (-1,1):
        a=q+V*s*(porte*.5+.021)
        o.bloc(a+Y*1.364,(.174,2.781,.525),SECS[0],BOIS,equerre(V))
        for y in (.127,2.466):
            d.bloc(a+Y*y,(.211,.141,.574),BRONZE,LAITON,equerre(V))
    cloison(o,d,c,p(0.,H+.172),U,LARGEUR+.673,4.081,r,True)
    claustra(o,d,c,p(-L-.16,0.),V,PROFONDEUR+.647,4.081,1.519,r)
    claustra(o,d,c,p(0.,-H-.174),U,LARGEUR+.616,4.081,1.696,r)
    for i in range(5):
        x=(i-2)*L*.5
        for s in (-1,1):
            t=p(x,s*(H+.085))
            o.bloc(t+Y*1.972,(.28,4.21,.303),SECS[i%4],BOIS,equerre(U))
            o.poutre(t+Y*3.12,t+Y*4.143-V*s*1.067,.207,SECS[(i+2)%4],BOIS,.229)
            t=p(x,s*(H-.077))
            for y in (.26,2.716,3.519):
                d.bloc(t+Y*y,(.313,.103,.119),BRONZE,LAITON,equerre(U))
        t=p(x,0.)
        o.bloc(t+Y*4.044,(.314,.369,PROFONDEUR+1.123),SECS[2],BOIS,equerre(U))
        for s in (-1,1):
            o.poutre(t+V*s*(H+.371)+Y*3.861,t+Y*5.942,.234,SECS[0],BOIS,.257)
        for s in (-1,1):
            a=t+Y*4.172+V*s*1.277
            o.poutre(a,a+Y*1.213,.118,SECS[2],BOIS)
        if i in (1,3):
            for s in (-1,1):
                q=t+V*s*1.856+Y*3.031
                baladeuse(g,o,d,q,U,1.369,LUMEN,.993,5.417,1.769)
    # Couverture de terre cuite à deux pans et voliges visibles de la salle.
    toit(o,d,p(0.,0.,SALLE+4.064),U,LARGEUR+.694,PROFONDEUR+.834,1.871,"82544b",r)
    for s in (-1,1):
        a=p(0.,s*4.167,SALLE+4.067)
        b=p(0.,0.,SALLE+5.881)
        for i in range(18):
            q=a.lerp(b,(i+.5)/18.)
            axe=(b-a).normalized()
            n=axe.cross(U).normalized()
            d.bloc(q-Y*.13,(LARGEUR+.357,.068,.246),CEDRES[i%6],BOIS,(U,n,axe))
        for t in (o,c): t.poutre(a,b,.203,SECS[3],BOIS,LARGEUR+.673)
        q=p(0.,s*4.751,SALLE+3.696)
        o.bloc(q,(LARGEUR+1.018,.228,.331),SECS[2],BOIS,equerre(U))
        d.bloc(q-V*s*.093+Y*.047,(LARGEUR+1.138,.067,.381),LAITON_DOUX,LAITON,equerre(U))


def palme(o,p,u,e,r,k):
    # La feuille s'ouvre en éventail le long d'un rachis arqué.
    # Les folioles se replient de part et d'autre de la nervure.
    v=u.cross(Y)
    def nerf(t):
        return p+e*(Y*(1.071*t-.714*t*t)+u*t*.893+v*sin(t*4.86)*.074)
    o.courbe([nerf(i/11.) for i in range(12)],
             [e*(.018-i*.00136) for i in range(12)],PAYS[(3+k)%6],BOIS,5)
    for i in range(14):
        t=.19+i*.057
        a,b=nerf(t),nerf(t+.054)
        for s in (-1,1):
            w=(.093+.206*sin(t*pi))*e
            q=(a+b)*.5+(v*s*.917+u*.616-Y*(.251+.346*t))*w
            m=a.lerp(q,.42)+Y*.065*e
            teinte=melange(r.choice(PAYS),1.173-.254*t)
            for x,y,z in [(a,m,b),(b,m,q),(a,q,m)]:
                o.face([x,y,z] if s<0 else [z,y,x],teinte,ÉMAIL)
                o.face([z,y,x] if s<0 else [x,y,z],melange(teinte,.793),ÉMAIL)


def terrasse(g,o,d,f,c,r):
    # Une bande de granit sépare les eaux et les tiges. Les plantes
    # de la salle passent sous les chevrons, même dans les coins.
    for j in range(5):
        t=p(-3.724+1.814*j,-3.577)
        q=t+Y*.23
        bloc(o,c,q,(1.812,.463,.492),SECS[(2+j)%4],BOIS,U,.022)
        for y in (.16,.453):
            assise(d,t+Y*y,(1.784,.062,.561),LAITON_DOUX,LAITON,U,.012)
        for k in range(4):
            q0=t+Y*.477+U*(k-1.5)*.394
            brassee(f,q0,r.uniform(.483,.697),JARDIN_SEC,r,.576,12)
        for k in range(2 if j in (0,4) else 1):
            q0=t+U*(.389-.832*k)+Y*.316
            e=r.uniform(1.063,1.493)+.231*(j%2)
            v=radial(r.uniform(.0,tau))
            t0=q0+Y*e+v*.193
            o.courbe([q0,q0+Y*e*.49+v*.113,t0],[.088,.074,.053],BRONZE,TRONC,8)
            for l in range(8):
                a=q0.lerp(t0,(l+1)/9.)+v*.016
                couronne(d,a,.085,.023,SECS[l%4],BOIS,9)
            for i in range(8):
                u=radial(i*2.39+k*1.61)
                if u.dot(V)<-.25: u=(u+V*1.339).normalized()
                palme(d,t0,u,r.uniform(.837,1.261),r,i)
        if j%2==0:
            s=p(-3.31+j*1.717,-3.407)
            g.eclairer(s+Y*.774,"b3e195",2.131,.641)
            for i in range(4):
                t=s+Y*r.uniform(.713,.947)+U*(i-1.5)*.233+V*.027
                d.boule(t,(.087,.077,.081),r.choice(("f0b22c","f19c37","cd672e")),FRUIT,9,6)
    for j in range(7):
        q=p(-4.937+j*1.661,-5.514)
        if j%3!=1:
            planter(g,(j+2)%6,q-Y*(SALLE-RUE),1.33*j,.413,1)
        else:
            garnir(g,q-Y*(SALLE-RUE),U,j%3,.781,True)


def corbeille(o,q,u,r,k,fruits=True):
    v=u.cross(Y)
    poterie(o,q,[(.0,.147),(.037,.193),(.126,.229),(.158,.217),(.146,.19),(.018,.138)],
            CEDRES[k%6],BOIS,14)
    for i in range(6):
        w=.149+.082*min(1.,i/4.)
        anneau(o,q+Y*(.013+.026*i),X,Z,w,.009,SECS[i%4],BOIS,14)
    for s in (-1,1):
        anneau(o,q+u*s*.216+Y*.151,v,Y,.067,.013,SECS[2],BOIS,12)
    disque(o,q+Y*.094,Y,.191,.026,"50402f",TERRE,14)
    if fruits:
        for i in range(12):
            q0=q+Y*(.142+(.081 if i>7 else 0.))+radial(i*2.357)*(.131 if i<8 else .067)
            col=r.choice(("f6aa41","d68531","f4bf41","a1b33a"))
            o.boule(q0,(.063,.059,.061),col,FRUIT,11,7)
            o.boule(q0+Y*.046,(.016,.021,.014),PAYS[i%6],ÉMAIL,7,5)
    else:
        for i in range(23):
            u0=radial(i*2.3917)
            v0=u0.cross(Y)
            t=q+Y*.107+u0*.116
            b=t+Y*r.uniform(.087,.178)+u0*.197
            a=t.lerp(b,.47)+Y*.031
            o.face([t,a-v0*.047,b,a+v0*.048],PAYS[i%6],ÉMAIL)
            o.poutre(t,b,.007,JARDIN_SEC[i%6],BOIS)


def linge(g,o,d,c,r):
    for i in range(5):
        q=p(-2.436+i*1.205,3.349)
        chaise(o,d,c,q,U,SECS[i%4],(INDIGO,AGATHE,"806858")[i%3])
        if i%2==0:
            for j in range(3):
                t=q+Y*(.554+.073*j)
                o.taille_douce(t,(.379,.087,.243),("828f8a","c5c6b7","dfd9c6")[j],
                               ÉTOFFE,equerre(U),coupe=.025)
                d.bloc(t-V*.126,(.28,.031,.011),AGATHE,ÉTOFFE,equerre(U))
        else:
            corbeille(d,q+Y*.521,U,r,i,i==1)
    for s in (-1,1):
        t=p(3.479*s,3.343)
        bloc(o,c,t+Y*.347,(1.277,.697,.596),SECS[1],BOIS,U,.043)
        bloc(o,c,t+Y*.731,(1.403,.104,.704),CEDRES[4],BOIS,U,.032)
        corbeille(d,t+Y*.794-U*.316,U,r,s,s<0)
        verseuse(d,t+Y*.791+U*.359,U,1.19,AGATHE if s>0 else CALCITE)
        for j in range(4):
            q=t+U*(j-1.5)*.298-V*.332
            d.bloc(q+Y*.366,(.056,.626,.057),SECS[2],BOIS,equerre(U))
            disque(d,q-V*.043+Y*.514,V,.033,.077,BRONZE,LAITON,10)
    q=p(0.,3.574)
    for y in (1.667,2.533):
        o.bloc(q+Y*y,(7.727,.084,.257),CEDRES[3],BOIS,equerre(U))
        for k in (-3,-1,1,3):
            t=q+Y*y+U*k
            d.poutre(t+V*.094-Y*.182,t-V*.074,.059,SECS[0],BOIS)
    for j in range(13):
        t=q+U*(j-6)*.536+Y*1.711
        if j%2:
            verseuse(d,t,U,.776,(AGATHE,INDIGO,CALCITE)[j%3])
        else:
            for i in range(2+j%3):
                a=t+Y*.077*i
                poterie(d,a,[(.0,.067),(.012,.06),(.081,.128),(.094,.147)],CALCITE,ÉMAIL,12)
                anneau(d,a+Y*.086,U,V,.141,.007,AGATHE,ÉMAIL,12)
    # Quelques plantes pendues tête en bas. Les brins se détachent du bois.
    for j in range(7):
        t=q+U*(j-3)*1.138+Y*3.476
        d.poutre(t,t-Y*.49,.011,BRONZE,LAITON)
        for k in range(15):
            b=t-Y*.398
            a=radial(k*2.399)
            v=a.cross(Y)
            e=b-Y*r.uniform(.166,.397)+a*.083
            d.poutre(b,e,.008,JARDIN_SEC[k%6],BOIS)
            w=(b+e)*.5
            d.face([b,w+v*.064,e,w-v*.07],PAYS[(k+j)%6],ÉMAIL)
            if k%4==0: d.boule(e,(.032,.071,.032),("685e95","b698bd")[j%2],ÉMAIL,6,5)


def porche(g,o,d,c,r):
    escalier_pierre(o,d,c,PERRON,GRANITE,r,bord=.18)
    l=5.229-L
    bloc(o,c,p(L+l*.5,BAIE)-Y*.538,(l,1.076,2.526),DOUCINE,BLOC,U,.0)
    # Le socle masque les réserves laissées par la cuve surélevée.
    for s in (-1,1):
        bloc(o,c,p(0.,s*H)-Y*.558,(2.*L+.627,1.16,.632),VOLCAN[1],BLOC,U,.021)
        bloc(o,c,p(L*s,0.)-Y*.55,(.599,1.131,2.*H+.677),VOLCAN[3],BLOC,U,.011)
        for k in range(13):
            q=p((k-6)*.754,s*(H+.307))-Y*.457
            moellon(d,q,.741,.627,.11,U,r.choice(GRANITE),.051,k)
            if k%4==0:
                t=q+V*s*.201
                o.bloc(t+Y*1.841,(.319,5.047,.298),SECS[k%3],BOIS,equerre(U))
                d.bloc(t+Y*.751,(.419,.121,.394),BRONZE,LAITON,equerre(U))
        t=p(L+.593,BAIE+s*1.346)
        bloc(o,c,t+Y*1.047,(.297,3.719,.297),SECS[3],BOIS,U,.029)
        bloc(o,c,t-Y*.649,(.514,.877,.513),VOLCAN[0],BLOC,U,.046)
        for y in (.22,.391,2.411,2.69):
            o.bloc(t+Y*y,(.373,.081,.382),LAITON_DOUX,LAITON,equerre(U))
        t0=t+U*.324+Y*2.087
        o.poutre(t0+Y*.739-U*.317,t0+Y*.739+U*.119,.07,SECS[1],BOIS)
        baladeuse(g,o,d,t0,V,1.196,LUMEN,.741,5.733,1.393)
        # Petites tentures aux deux extrémités, en retrait du passage.
        t0=t+U*.21+Y*2.667
        flamme(o,t0,-V,U,.477,1.054,AGATHE if s>0 else INDIGO,OR,.162)
        t0=p(4.867,s*2.947,RUE)
        garnir(g,t0,-V,12 if s<0 else 13,.676)
    t=p(5.347,BAIE)
    for k in range(17):
        q=t+V*(k-8)*.217+Y*2.963
        o.poutre(q-U*.677+Y*.344,q+U*1.296,.116,CEDRES[k%6],BOIS,.214)
        d.poutre(q-U*.638+Y*.41+V*.094,q+U*1.289+Y*.067+V*.094,.049,BRONZE,CUIVRE)
    o.bloc(t+Y*2.764,(.313,.183,3.712),SECS[3],BOIS,equerre(U))
    # Trois remous émaillés sur la traverse, sans texte ajouté au jeu.
    t+=Y*2.716+U*.252
    o.bloc(t,(.144,.398,1.273),INDIGO,ÉMAIL,equerre(U))
    for j in range(3):
        q=t+V*(j-1)*.351+U*.083
        anneau(d,q,V,Y,.134,.019,LAITON_DOUX,LAITON,14)
        o.boule(q,(.049,.076,.057),AGATHE,ÉMAIL,9,6)
    for j in range(5):
        t=p(-4.37,-2.698+j*1.362)
        d.bloc(t+Y*1.887,(.113,.131,.28),SECS[1],BOIS,equerre(U))
        if j in (0,4): baladeuse(g,o,d,t+Y*2.37,V,1.241,LUMEN,1.651,4.274,1.316)


def vapeur(f,r):
    # Les nappes disparaissent sur les bords comme à proximité du
    # regard. La profondeur reste celle des dalles et du bois opaques.
    for i in range(11):
        t=p(-2.431+(i%5)*1.018,-2.29+(i%3)*.517,EAU)
        u=radial(i*2.4)
        l=r.uniform(.913,1.78)
        h=r.uniform(.797,1.269)
        f.face([t-u*l*.5,t+u*l*.5,t+u*l*.5+Y*h,t-u*l*.5+Y*h],
               CALCITE,PLEIN,uv=[(.0,.0),(1.,.0),(1.,1.),(.0,1.)],vent=i+1.)
    # Un fin voile horizontal reste lisible depuis les marches.
    for i in range(3):
        a,b=p(-2.628+i*1.278,-2.927,EAU+.181+i*.071),p(-.118+i*1.278,-.783,EAU+.181+i*.071)
        f.face([a,a+U*2.51,b,b-U*2.51],CALCITE,PLEIN,
               uv=[(.0,.0),(1.,.0),(1.,1.),(.0,1.)],vent=i+13.)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550781)
    cle="bains"
    o,c=paire(g,cle,"PerronEtGranit")
    d=g.lot(cle,"DallesPolies")
    eau=g.lot("buee","NappeBain")
    f=g.lot("buee","VapeurBain")
    poli=g.lot(cle,"GranitHumide")
    jets=g.lot("buee","NappeJets")
    granit(g,o,d,c,eau,jets,poli,r)
    charpente(g,o,d,c,r)
    porche(g,o,d,c,r)
    vapeur(f,r)
    g.ajouter(cle,o,d,c,poli)
    g.ajouter("buee",eau,jets,f)
    cle="aromates"
    o,c=paire(g,cle,"Sieges")
    d=g.lot(cle,"ProcheLinge")
    linge(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    cle="palmes"
    o,c=paire(g,cle,"JardinDesHerbes")
    d=g.lot(cle,"ProchePalmes")
    f=g.lot(cle,"CanopBains")
    terrasse(g,o,d,f,c,r)
    g.ajouter(cle,o,d,f,c)
    g.finir(p(0.,0.,29.),13.11,appuis=["futaie","plantations",BORDURES])
