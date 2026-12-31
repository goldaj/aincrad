"""Les deux vestibules du jardin, la table de l'ouest, le salon et les chambres."""
from rovia_bureau import *
from rovia_ebeniste import boiseries_chambre,commode_du_salon,haut_du_perron
from rovia_usco import festin
from rovia_souffleurs import poire,gateau
from rovia_thermes import rouleau

BRUN_CLAIR="905439"
SIENNE="b16a4e"
CITRON="ffd560"
CHENE_GRIS="473947"
PARME="744a68"
SILENCE="314766"
FLEUR_BLEUE="7391ba"
CHINE="8db5a8"


def aile(s,x,z,j=0):
    """x augmente du jardin vers le lac, sur chacune des deux ailes."""
    return point(2610.+s*x,REZ_AILE+PAS_AILE*j,2690.+z)


def entree(g,o,c,s,r):
    # Depuis l'allée transversale, deux couloirs d'ardoise contournent les
    # haies et les tours d'angle. Le pied du vestibule est à la même cote.
    u=-Z*s
    v=X*s
    p=aile(s,39.724,55.474)
    palier(o,c,p,4.739,56.238,.264,ALBATRE)
    for z in (81.714,OUVERTURE):
        a,b=((8.977,42.048) if z>50. else (41.989,48.846))
        palier(o,c,aile(s,(a+b)*.5,z),b-a,4.772,.286,IVOIRIN)
        q=aile(s,39.724,z)
        marqueterie(o,q,1.317,.621,20,[CELADON,SILENCE],FER_DORE,1)
        marqueterie(o,q,.436,.843,16,[SILENCE,DALLE],CELADON,2)
    # Rejoindre la pelouse vers les bains sans lèvre verticale.
    a=aile(s,42.036,81.714)
    for lot in o,c:
        ruban(lot,a,a+X*s*1.114-Y*.173,-Z*s,4.749,IVOIRIN,GRÈS)
    for j in range(10):
        q=aile(s,39.724,33.164+4.772*j)
        for t in (1,-1):
            o.bloc(q+X*1.973*t+Y*.006,(.111,.024,4.771),LAPIS,ÉMAIL)
            o.bloc(q+X*2.087*t+Y*.006,(.051,.022,4.771),FER_DORE,LAITON)
        if j%2==1:
            a=q-X*s*2.841
            poterie(g,c,a+X*s*.216,.0,r,1.218,(j+2)%5)
    # Deux repères près des colonnes plutôt qu'une indication dans le ciel.
    a=aile(s,46.466,OUVERTURE)
    b=aile(s,47.356,OUVERTURE)
    for i in (-1,1):
        q=a+Z*2.614*i
        veilleuse(g,o,q-v*.179+Y*2.416,Z*s,.918)
        poterie(g,c,q-v*3.464,.0,r,1.125,1 if s<0 else 3)
        f=b+Z*2.486*i
        veilleuse(g,o,f+v*.097+Y*2.546,u,.978)
        panneaux(o,f+Z*i*1.858,u,4.337,.0)
    # Grand vestibule sur trois niveaux, garder la ligne de vue entre les
    # rampes sur le palier haut. Dans l'aile ouest, une seule montée suffit.
    palier(o,c,aile(s,57.032,22.304),19.517,23.879,.199,ALBATRE)
    t=aile(s,56.184,OUVERTURE)
    marqueterie(o,t,.031,1.942,16,[LAPIS,GIVRE],OR,1)
    marqueterie(o,t,2.073,.272,22,[FER_DORE,LAPIS],LIS,2)
    marqueterie(o,t,2.451,.217,32,[SILENCE,CELADON],OR)
    h=PAS_AILE*(4 if s>0 else 3)
    p=aile(s,57.032,10.729)
    cible=3 if s>0 else 1
    xporte=54.0
    zporte=10.729
    # Les deux seuils supérieurs débouchent au-dessus du vestibule.
    trou=(xporte-57.032,3.372,cible*PAS_AILE-.043,cible*PAS_AILE+3.717)
    mur_perce(o,c,p,X*s,19.453,h,.426,[trou],"d3c4ae",CHAUX)
    q=aile(s,xporte,zporte,cible)
    for t in (1.,-1.):
        a=q+X*1.797*t
        for sens in (-1,1):
            b=a+Z*.224*sens
            colonne(o,b,3.664,.143,ALBATRE,False)
        battant(o,c,q+X*1.573*t,-X*t,1.554,3.604,t*1.504,.146)
    o.bloc(q+Y*3.664,(3.743,.243,.957),NOYER,BOIS)
    o.bloc(q+Y*3.872,(4.118,.178,1.108),FER_DORE,LAITON)
    haut_du_perron(g,o,c,q,s,h-cible*PAS_AILE,r)
    for j in range(cible):
        x=54. if j%2==0 else 60.387
        z1,z2=(26.581,16.743) if j%2==0 else (16.743,26.581)
        a,b=aile(s,x,z1,j),aile(s,x,z2,j+1)
        volee(o,c,a,b,4.,26,2.647,PARME if s>0 else GRENAT)
        if j+1==cible:continue
        zc=z2+(-1.819 if j==0 else 1.819)
        palier(o,c,aile(s,57.188,zc,j+1),10.648,3.641,.386,IVOIRIN)
        for xf in (51.976,62.433):
            limon(o,c,aile(s,xf,zc-1.818,j+1),aile(s,xf,zc+1.818,j+1))
        zf=z2+(-3.527 if j==0 else 3.527)
        for z,xa,xb in [(zf,51.975,62.433),(z2,55.939,58.438)]:
            limon(o,c,aile(s,xa,z,j+1),aile(s,xb,z,j+1))
        tapis(o,aile(s,57.184,zc,j+1),Z,2.113,9.12,PARME)
        for xj in (52.246,62.126):
            a=aile(s,xj,zc+(1.341 if j else .0))
            colonne(o,a,PAS_AILE*(j+1)-.351,.271,NACRE,True)
            c.fut(a,a+Y*(PAS_AILE*(j+1)-.326),.379,.312,NACRE,PLEIN,9)
    # Palier commun avec le retour de la vraie salle.
    palier(o,c,aile(s,57.032,13.711,cible),19.446,6.073,.408,ALBATRE)
    for a0,b0 in [(47.483,51.927),(56.037,66.611)]:
        limon(o,c,aile(s,a0,16.606,cible),aile(s,b0,16.606,cible))
    tapis(o,aile(s,54.,13.755,cible),X,2.647,5.971,PARME if s>0 else GRENAT)
    for dx in (49.518,59.648,64.113):
        armoire(o,c,aile(s,dx,11.239,cible),X,2.667,4,r)
    for t in (-1,1):
        # Les fenêtres hautes de ce côté donnent sur les toits des tours.
        x=57.032+9.681*t
        a=aile(s,x,21.338)
        for j in range(2 if s>0 else 1):
            q=a+Y*(j*8.01)
            sens=Z*t*s
            fenetre(o,q+Y*.872,sens,3.648,4.24,2.267,True,j)
            for k in (-1.,1.):
                veilleuse(g,o,q+Z*2.711*k+Y*3.234,sens,1.04)
    for z in (30.113,18.717):
        a=aile(s,57.328,z)
        lustre(g,o,a+Y*(h-5.548),5.326,1.148,8)
    for lot in o,c:
        lot.bloc(aile(s,57.032,22.721)+Y*(h-.17),(19.403,.34,23.696),NACRE,GRÈS)
    # Le mur de fond ferme la montée sous le premier palier. Le volume
    # sous les premières marches est coffré, comme le limon du hall.
    o.bloc(aile(s,54.,21.81)+Y*.671,(3.914,1.344,3.181),NOYER,BOIS)
    c.bloc(aile(s,54.,21.81)+Y*.671,(3.914,1.344,3.181),NOYER)
    for k in (-1,1):
        a=aile(s,57.032+3.611*k,33.832)
        fenetre(o,a+Y*.848,-X,4.166,5.117,3.144,True,0)
        veilleuse(g,o,a-X*2.449*k+Y*3.221,-X,1.081)
        if s>0:fenetre(o,a+Y*9.711,-X,4.166,4.587,2.981,True,1)
    g.eclairer(aile(s,52.875,28.715)+Y*3.864,"ffe3af",9.446,2.622,.133)


def ecrin(o,c,s):
    j=1 if s<0 else 3
    # Pièce terminée au grand tableau de façade côté est, deux ailes de
    # 19,45 m de large. Les cloisons ne traversent aucune fenêtre réelle.
    p=aile(s,57.032,-13.598,j)
    palier(o,c,p,19.48,48.711,.434,MARBRE)
    h=8.494 if s<0 else 4.117
    palier(o,c,p+Y*(h+.193),19.462,48.168,.193,ALBATRE)
    for z in (10.311,-37.559):
        o.bloc(aile(s,57.032,z,j)+Y*(h-.224),(19.586,.328,.429),FER_DORE,LAITON)
    return h



def service(g):
    """Le service de chaque couvert est projeté sur la même porcelaine."""
    for k in range(3):
        o=g.lot("porcelaines","Service%d"%k,"Table",True)
        a=X*.0
        # Dessous peint, assiette et filet cernant la faïence du bord.
        disque(o,Y*.014,Y,.197,.025,GIVRE,ÉMAIL,17)
        o.fut(Y*.014,Y*.035,.193,.229,NACRE,ÉMAIL,19)
        disque(o,Y*.036,Y,.213,.019,ALBATRE,ÉMAIL,20)
        anneau(o,Y*.041,X,Z,.224,.011,[FER_DORE,LAPIS,CELADON][k],ÉMAIL,21)
        anneau(o,Y*.049,X,Z,.164,.005,OR,LAITON,21)
        # Couteau à virole, fourchette, cuillère, verre sur pied et lin.
        for s in (-1,1):
            t=X*(.278*s)+Y*.019+Z*.018
            o.taille_douce(t+Z*.091,(.038,.033,.179),NOYER,BOIS,coupe=.008)
            o.bloc(t,(.043,.035,.027),OR,LAITON)
            if s>0:
                o.bloc(t-Z*.101,(.046,.012,.191),NACRE,FER)
            else:
                o.bloc(t-Z*.057,(.019,.017,.114),NACRE,FER)
                o.bloc(t-Z*.112,(.053,.011,.029),NACRE,FER)
                for i in range(3):
                    o.bloc(t-Z*.158+X*(i-1)*.021,(.007,.009,.071),NACRE,FER)
        a=X*.291-Z*.264
        disque(o,a+Y*.006,Y,.068,.011,FER_DORE,LAITON,10)
        o.fut(a,a+Y*.111,.012,.009,NACRE,ÉMAIL,9)
        o.fut(a+Y*.11,a+Y*.187,.023,.074,PARME,ÉMAIL,12)
        o.fut(a+Y*.187,a+Y*.236,.074,.064,"873846",ÉMAIL,12)
        anneau(o,a+Y*.236,X,Z,.067,.006,OR,LAITON,13)
        p=Y*.061
        o.taille_douce(p,(.146,.035,.297),[LAPIS,MOYEU,PARME][k],ÉTOFFE,coupe=.012)
        for t in (1,-1):o.bloc(p+Y*.017+Z*t*.112,(.148,.005,.014),JONQUILLE,ÉTOFFE)
        o.bloc(p+Y*.021,(.153,.014,.049),FER_DORE,LAITON)
        rosace(o,p+Y*.034,X,Z,.036,NACRE,ÉMAIL,6)
        g.ajouter("porcelaines",o)
        o=g.lot("sieges_de_table","SiegeLac%d"%k,"Table",True)
        chaise(o,g.contact("sieges_de_table","Gabarit"),a*.0,X,[LAPIS,MOYEU,PARME][k],k==2)
        g.ajouter("sieges_de_table",o)


def place_assise(g,c,p,u,k):
    v=u.cross(Y)
    g.pose("sieges_de_table","SiegeLac%d"%k,p,atan2(u.z,u.x),1.,144)
    c.bloc(p+Y*.279,(.651,.561,.576),NOYER,PLEIN,equerre(u))
    c.bloc(p-v*.296+Y*.971,(.667,.766,.135),NOYER,PLEIN,equerre(u))


def candelabre(g,o,p,u,e=1.,feu=False):
    a=p+Y*.431*e
    for z,b,t in [(.031,.076,.157),(.14,.042,.083),(.467,.078,.096)]:
        disque(o,p+Y*z*e,Y,t*e,b*e,FER_DORE,LAITON,11)
    o.fut(p+Y*.03*e,a+Y*.22*e,.051*e,.027*e,OR,LAITON,11)
    for s in (-1,0,1):
        q=a+u*(s*.284*e)+Y*(.226 if not s else .079)*e
        if s:o.courbe([a,a+u*s*.201*e-Y*.16*e,q-u*s*.021*e-Y*.153*e,q],.022*e,OR,LAITON,7)
        disque(o,q,Y,.088*e,.032*e,OR,LAITON,11)
        o.fut(q,q+Y*.233*e,.039*e,.037*e,PAPIER,ÉTOFFE,9)
        o.boule(q+Y*.281*e,(.018*e,.051*e,.018*e),OPALE[6],LAMPE,9,6)
    if feu:g.eclairer(a+Y*.559*e,"ffb65c",3.674,1.411,.226)


def buffet(g,o,c,p,u,r):
    v=u.cross(Y)
    axes=equerre(u)
    meuble(o,c,p,u,3.951,.891,.984,NOYER)
    for j in range(4):
        a=p+u*.927*(j-1.5)
        o.taille_douce(a+Y*.499,(.899,.774,.864),CERISE,BOIS,axes,coupe=.024)
        disque(o,a+Y*.646+v*.439,v,.056,.084,OR,LAITON,11)
        if j==0:
            candelabre(g,o,a+Y*.986,u,1.082)
        elif j==1:
            gateau(o,a+Y*.987,u,r,.301)
        elif j==2:
            for k in range(7):
                disque(o,a+Y*(1.021+.042*k),Y,.243,.05,ALBATRE,ÉMAIL,15)
                anneau(o,a+Y*(1.043+.042*k),u,v,.239,.009,CELADON,ÉMAIL,15)
        else:
            disque(o,a+Y*1.013,Y,.321,.056,FER_DORE,LAITON,15)
            for k in range(6):
                d=radial(k*pi/3.)
                poire(o,a+Y*1.036+d*.197,d,r,.081)
            poire(o,a+Y*1.039,u,r,.124)


def banquet(g,o,c):
    s=-1
    r=g.r
    h=ecrin(o,c,s)
    def p(x,z,y=.0):return aile(s,x,z,1)+Y*y
    a=p(57.4,-12.941)
    tapis(o,a,X,7.621,29.77,LAQUE,True)
    # Trois tables jointes, quarante places.
    for j in range(3):
        t=a+Z*((j-1)*7.143)
        meuble(o,c,t,Z,7.141,2.411,.831,AMBRE,tablette=False)
        o.taille_douce(t+Y*.848,(2.441,.062,7.143),GIVRE,ÉTOFFE,coupe=.019)
        o.bloc(t+Y*.884,(.593,.011,7.136),MOYEU,ÉTOFFE)
        for k in (-1,1):
            o.bloc(t+Y*.889+X*.248*k,(.043,.014,7.136),OR,ÉTOFFE)
            o.bloc(t+Y*.691+X*1.207*k,(.052,.389,7.118),GIVRE,ÉTOFFE)
            o.bloc(t+Y*.567+X*1.238*k,(.021,.031,7.118),OR,ÉTOFFE)
        for i in range(6):
            q=t+Z*((i-2.5)*1.192)
            for k in (-1,1):
                assise=q+X*k*1.677
                if i==4:assise+=X*k*.129
                place_assise(g,c,assise,-Z*k,j%2)
                g.pose("porcelaines","Service%d"%((i+j)%3),q+Y*.882+X*k*.851,k*(-pi*.5),1.,118)
        candelabre(g,o,t+Y*.892,Z,1.047,True)
        for dz in (-2.384,2.384):
            q=t+Y*.892+Z*dz
            disque(o,q+Y*.052,Y,.279,.087,OR,LAITON,14)
            o.fut(q+Y*.08,q+Y*.372,.19,.077,LAPIS,ÉMAIL,12)
            for i in range(10):
                w=radial(i*.628)
                b=q+Y*r.uniform(.485,.789)+w*r.uniform(.171,.284)
                o.poutre(q+Y*.296,b,.013,"436344",BOIS)
                rosace(o,b,Y.cross(w),(Y-w*.373).normalized(),r.uniform(.062,.113),
                       r.choice([GIVRE,SIENNE,MOYEU,JONQUILLE]),ÉTOFFE,7)
    for s0 in (-1,1):
        for k in (-1,1):
            place_assise(g,c,a+Z*11.257*s0+X*.427*k,-X*s0,2)
            g.pose("porcelaines","Service1",a+Z*10.257*s0+Y*.883+X*.427*k,.0 if s0>0 else pi,1.,118)
    for x in (51.677,62.386):
        for z in (-33.183,-24.313,-15.439,-6.563,2.311):
            q=p(x,z)
            colonne(o,q,h-.186,.411,IVOIRIN,True)
            c.fut(q,q+Y*h,.501,.463,NACRE,PLEIN,10)
            o.bloc(q+Y*8.227,(1.338,.457,1.226),NACRE,GRÈS)
            veilleuse(g,o,q+X*(.537 if x>56. else -.537)+Y*2.589,-Z if x>56. else Z,.759)
        o.bloc(p(x,-13.7,h-.241),(.418,.471,48.114),OR,LAITON)
    for j in range(6):
        q=p(57.032,-33.183+8.87*j,h-.331)
        if j==5:q.z=2699.967
        o.bloc(q,(19.496,.413,.556),CERISE,BOIS)
        for s0 in (-1,1):
            o.bloc(q+Z*s0*.146-Y*.226,(19.413,.068,.041),OR,LAITON)
    for i in (4,7,8,9,10):
        z=jour_aile(i)
        q=p(66.627,z)
        for t in (-1,1):
            ribambelle(o,q+Z*t*2.127+X*.143,-Z,X,1.093,7.954,MOYEU,-t*.727)
        o.poutre(q+Z*2.631+X*.193+Y*8.043,q-Z*2.631+X*.193+Y*8.043,.119,OR,LAITON)
    for z in (-28.73,-21.301,-13.867,-6.428,.991,8.43):
        q=p(47.464,z)
        fenetre(o,q+Y*1.312,Z,2.81,3.873,2.451,True,0)
        for t in (-1,1):
            colonne(o,q+Z*t*1.926,7.641,.217,ALBATRE,True)
        panneaux(o,q,Z,7.39,.0)
    for z in (-25.571,-12.941,-.311):
        lustre(g,o,p(57.032,z,h-4.126),3.905,1.389,12)
    for z in (-24.29,-9.736,4.118):buffet(g,o,c,p(48.369,z),Z,r)
    for x in (51.073,62.991):
        buffet(g,o,c,p(x,-36.933),X,r)
    marqueterie(o,p(57.032,-32.578),1.231,2.12,18,[LAPIS,CELADON],FER_DORE,1)
    marqueterie(o,p(57.032,5.817),1.547,1.876,20,[CORAIL,LAPIS],GIVRE,2)
    a=p(57.032,-37.569)
    arc(o,a+Y*2.267+Z*.428,X,Z,3.618,4.721,.314,.371,NACRE,18)
    rose(o,a+Y*4.716+Z*.616,X,2.311,13)
    for i in (1,-1):
        veilleuse(g,o,a+X*3.367*i+Y*2.937+Z*.368,X,1.172)
    g.eclairer(p(57.032,4.187,4.246),"ffd4af",9.128,2.742)



def coussin(o,p,u,w,d,h,col,ganse=OR):
    """Deux faces garnies et un filet pincé au bord du coussin."""
    v=u.cross(Y)
    n=24
    def contour(k,large):
        a,b=cos(k*tau/n),sin(k*tau/n)
        return (u*(abs(a)**.472*(1. if a>0 else -1.)*w*.5)+
                v*(abs(b)**.472*(1. if b>0 else -1.)*d*.5))*large
    t=[p+contour(i,1.) for i in range(n)]
    for s in (-1,1):
        for i in range(n):
            def couche(j):
                return [p+contour(k,.672)+Y*(h*s*.421) for k in (j,j+1)]
            a,b=couche(i)
            o.face([t[i],t[(i+1)%n],b,a],col,ÉTOFFE)
            o.face([a,b,p+Y*h*s*.499],col,ÉTOFFE)
    o.courbe(t+[t[0]],.013,ganse,ÉTOFFE,6)


def lit(g,o,c,p,u,r,ton):
    v=u.cross(Y)
    axes=equerre(u)
    meuble(o,c,p,u,2.382,3.073,.519,CERISE,tablette=False)
    o.taille_douce(p+Y*.643,(2.392,.328,3.071),GIVRE,ÉTOFFE,axes,coupe=.084)
    c.bloc(p+Y*.627,(2.39,.347,3.072),CITRON,PLEIN,axes)
    for i in (-1,1):
        q=p+u*.536*i-v*.973+Y*.893
        coussin(o,q,u,1.017,.694,.239,GIVRE,ton)
        coussin(o,q+v*.338+Y*.089,u,.794,.479,.196,ton)
        for j in (-1,1):
            t=p+u*i*1.193+v*j*1.517
            o.fut(t,t+Y*2.941,.091,.068,NOYER,BOIS,10)
            c.fut(t,t+Y*2.991,.091,.081,NOYER,PLEIN,8)
            for y in (.16,.591,1.239,2.713,2.948):
                disque(o,t+Y*y,Y,.106,.086,OR,LAITON,10)
            o.boule(t+Y*3.114,(.11,.16,.11),FER_DORE,LAITON,9,7)
        ribambelle(o,p+u*i*1.276-v*.943+Y*.176,-v*i,u*i,1.234,2.71,ton,.568*i)
    a=p-v*1.477
    o.bloc(a+Y*.906,(2.423,1.183,.147),NOYER,BOIS,axes)
    c.bloc(a+Y*1.136,(2.421,.817,.137),NOYER,PLEIN,axes)
    o.taille_douce(a+Y*1.212+v*.116,(2.131,.467,.114),ton,ÉTOFFE,axes,coupe=.044)
    t=p+v*.492
    o.taille_douce(t+Y*.821,(2.486,.119,2.073),ton,ÉTOFFE,axes,coupe=.061)
    for i in (-1,1):
        o.bloc(t+u*i*1.229+Y*.639,(.055,.456,2.07),ton,ÉTOFFE,axes)
        for z in (.17,.248):
            o.bloc(t+v*i*(1.031-z)+Y*.884,(2.474,.012,.033),JONQUILLE,ÉTOFFE,axes)
    rosace(o,t+Y*.894,u,v,.391,GIVRE,ÉTOFFE,12)
    o.taille_douce(p+Y*2.963,(2.712,.136,3.362),ton,ÉTOFFE,axes,coupe=.031)
    o.bloc(p+Y*2.871,(2.721,.081,3.384),OR,LAITON,axes)
    for i in (-1,1):
        q=p+v*1.583*i
        for j in range(7):
            a=q+u*(j-3)*.361+Y*2.901
            o.face([a-u*.181,a+u*.181,a-Y*.288],ton,ÉTOFFE)
            disque(o,a-Y*.271,Y,.046,.09,FER_DORE,LAITON,7)
    for i in (-1,1):
        q=p+u*1.95*i-v*.868
        meuble(o,c,q,u,.831,.879,.777,EBENE)
        if i==-1:candelabre(g,o,q+Y*.797,u,.733,True)
        else:livre_ouvert(o,q+Y*.797,u,r,.842)


def chambre(g,o,c,x,ton,orient):
    r=g.r
    def p(i,z,y=.0):return aile(1,x+i,z,3)+Y*y
    lit(g,o,c,p(.0,-34.889),X,r,ton)
    boiseries_chambre(g,o,c,p,ton,orient,r)
    for sx in (-1,1):
        a=p(sx*3.112,-37.498)
        veilleuse(g,o,a+Y*2.673,X,.776)
        ribambelle(o,a+Z*.193,X,Z,1.411,3.729,ton,sx*.395)
    q=p(0.,-37.552)
    o.bloc(q+Y*2.419,(3.921,3.352,.183),NOYER,BOIS)
    rosace(o,q+Y*2.013+Z*.133,X,Y,.816,FER_DORE,LAITON,13)
    # La coiffeuse, le banc du bout du lit et les effets pliés.
    t=p(-3.856*orient,-25.112)
    u=-Z*orient
    v=X*orient
    meuble(o,c,t,u,2.217,.891,.861,CERISE,tablette=False)
    disque(o,t-v*.362+Y*1.763,v,.682,.096,LAPIS,ÉMAIL,26)
    anneau(o,t-v*.271+Y*1.763,u,Y,.678,.092,FER_DORE,LAITON,28)
    for j in range(3):
        q=t+u*(.29-.261*j)+Y*.862
        o.fut(q,q+Y*(.171+.018*j),.063,.043,r.choice([CELADON,PARME,CHINE]),ÉMAIL,10)
        disque(o,q+Y*(.181+.019*j),Y,.05,.036,OR,LAITON,10)
    chaise(o,c,t+v*1.106,-u,ton,False)
    armoire(o,c,p(orient*4.219,-19.184),-u,3.431,5,r)
    q=p(.0,-32.596)
    meuble(o,c,q,X,1.953,.739,.493,CERISE,tablette=False)
    for j in range(3):
        rouleau(o,q+X*(j-1)*.566+Y*.492,X,.9,IVOIRIN,ton)
    for i,z in enumerate((-16.527,-23.729,-31.49)):
        q=p(.0,z,3.986)
        o.bloc(q,(8.996,.153,.437),CERISE,BOIS)
        for s in (-1,1):
            o.bloc(q+Z*s*.133-Y*.081,(8.993,.046,.042),OR,LAITON)
        if i<2:
            q-=Y*.517
            disque(o,q+Y*.222,Y,.297,.449,FER_DORE,LAITON,11)
            o.boule(q,(.34,.384,.34),OPALE[6],LAMPE,10,7)
            g.eclairer(q-Y*.389,"ffdaae",6.413,1.325,.039)
    tapis(o,p(.0,-21.529),X,3.21,13.314,GRENAT if orient>0 else PARME,True)
    marqueterie(o,p(.0,-30.139),.847,1.461,22,[ton,CHINE],FER_DORE,2)
    for i in (-1,1):
        a=p(4.393*orient,jour_aile(4)+2.292*i)
        ribambelle(o,a,-Z*orient,-X*orient,1.171,3.926,ton,-i*.432*orient)


def sejour(g,o,c):
    def p(x,z,y=.0):return aile(1,x,z,3)+Y*y
    h=ecrin(o,c,1)
    r=g.r
    # Une cloison centrale ne va que jusqu'au seuil des chambres. Les
    # deux portes débouchent dans le même séjour, sur la verrière du lac.
    mur_perce(o,c,p(57.032,-25.712),Z,24.227,h,.271,(),GIVRE)
    mur_perce(o,c,p(57.032,-13.674),X,19.373,h,.344,
               [(-4.762,2.267,-.048,3.221),(4.762,2.267,-.048,3.221)],"dbb784")
    for x,k in ((52.27,-1),(61.794,1)):
        a=p(x,-13.674)
        chambre(g,o,c,x,MOYEU if k>0 else LAPIS,k)
        for j in (-1,1):
            b=a+X*j*1.251
            battant(o,c,a+X*j*1.067,-X*j,1.041,3.132,j*1.523,.122)
            for s in (-1.,1.):colonne(o,b+Z*s*.199,3.241,.137,ALBATRE,False)
        o.bloc(a+Y*3.221,(3.112,.167,.971),NOYER,BOIS)
        ecusson(o,a+Y*3.541+Z*.429,X,Z,.332,k)
        veilleuse(g,o,a+X*k*1.694+Z*.346+Y*2.134,X,.641)
        tapis(o,p(x,-8.178),X,2.517,10.629,PARME,True)
    armoire(o,c,p(57.032,-13.119),X,4.647,5,r)
    commode_du_salon(g,o,c,p,r)
    # Salon et table basse sur une mosaïque à l'étoile du lac.
    t=p(59.371,1.19)
    for d,w,m in [(.071,1.673,2),(1.867,.521,1),(2.414,1.821,2),(4.414,.386,1)]:
        marqueterie(o,t,d,w,24,[SILENCE,CELADON,LAPIS],JONQUILLE,m)
    meuble(o,c,t,X,2.199,1.234,.594,NOYER,tablette=False)
    livre_ouvert(o,t+Y*.603-X*.426,X,r,1.118)
    gateau(o,t+Y*.603+X*.548,X,r,.221)
    for s in (-1,1):
        a=t+Z*s*2.038
        meuble(o,c,a,X,3.337,1.052,.343,CERISE,tablette=False)
        q=a+Z*.428*s+Y*.717
        o.bloc(q,(3.343,.723,.181),CERISE,BOIS)
        c.bloc(q,(3.339,.756,.284),CERISE,PLEIN)
        for k in (-1,0,1):
            f=a+X*k*1.074
            coussin(o,f+Y*.443,X,1.039,.921,.211,CHINE)
            o.taille_douce(f+Y*.791+Z*s*.294,(1.026,.653,.197),LAPIS,ÉTOFFE,coupe=.067)
            rosace(o,f+Y*.81+Z*s*.183,X,Y,.17,FER_DORE,ÉTOFFE,9)
        for k in (-1,1):
            f=a+X*k*1.698+Y*.536
            o.taille_douce(f,(.187,.467,1.031),CERISE,BOIS,coupe=.042)
            o.taille_douce(f+Y*.221,(.202,.113,1.043),CHINE,ÉTOFFE,coupe=.039)
        chaise(o,c,t+X*2.159*s,Z*s,SILENCE)
    for i in (7,8,9,10):
        z=jour_aile(i)
        q=p(66.597,z)
        for s in (-1.,1.):
            a=q+Z*2.387*s
            ribambelle(o,a,-Z,-X,1.227,3.952,LAPIS,-s*.543)
        o.poutre(q+Z*2.774+Y*3.994,q-Z*2.774+Y*3.994,.067,OR,LAITON)
        if i>7:poterie(g,c,q-Z*2.893-X*.516,.0,r,.938,1)
    # Les frises distinguent le vestibule et le coin lecture.
    for z in (-12.724,-6.961,-1.208,4.546,10.119):
        q=p(57.032,z,h-.097)
        o.bloc(q,(19.519,.211,.326),NOYER,BOIS)
        for k in (-1,1):o.bloc(q-Y*.11+Z*.117*k,(19.484,.052,.044),FER_DORE,LAITON)
    for i in range(4):
        q=p(47.466,6.372-i*5.829)
        if i in (0,2):armoire(o,c,q+X*.371,-Z,3.632,5,r)
        else:
            fenetre(o,q+Y*.637,-Z,2.041,1.971,1.119,True,i)
            panneaux(o,q,-Z,5.723,.0)
        veilleuse(g,o,q+Z*2.037+Y*2.734,-Z,.8)
    for x,z in [(57.922,-8.99),(59.371,1.56),(54.416,7.366)]:
        q=p(x,z,3.559)
        disque(o,q+Y*.261,Y,.231,.524,FER_DORE,LAITON,11)
        disque(o,q+Y*.067,Y,.534,.211,OR,LAITON,24)
        o.boule(q,(.416,.291,.416),OPALE[6],LAMPE,15,7)
        g.eclairer(q-Y*.479,"ffda99",6.973,1.971)


def ailes(sortie):
    g=Fabrique("Ailes004","rovia",sortie)
    service(g)
    for s in (-1,1):
        cle,nom=("office_de_la_table","VestibuleOuest") if s<0 else ("degres_du_levant","VestibuleEst")
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        entree(g,o,c,s,g.r)
        g.ajouter(cle,o,c)
    for cle,nom,fonction in [("salle_du_couvert","Banquet",banquet),("trois_pieces","Sejour",sejour)]:
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        fonction(g,o,c)
        g.ajouter(cle,o,c)
    g.finir(tuple(aile(1,0,11.,1)),143.)
