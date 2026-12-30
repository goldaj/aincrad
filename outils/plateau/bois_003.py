"""Les deux arbres isolés, les ruines, les grottes et les auges du 003.

Repères locaux du 003 dans la carte V1. La trémie du dédale bas correspond
à quatre mailles de terrain. Le reste des voûtes passe sous la surface.
"""

from pathlib import Path
import sys
from math import cos, sin, tau, pi, atan2, ceil

sys.path.insert(0,str(Path(__file__).resolve().parent))
from camps_003 import (plan, preparer, livrer, point, Decor, anneau, radial,
    X,Y,Z,V,BOIS,TRONC,LAMPE,LAITON,BLOC,FER,CUIVRE,GRÈS,MOUSSE,LIMBE,PETALE,
    melange,buisson,limbe,houppier,lanterne,branche,GRAVURE,VITRE,ÉTOFFE,ÉMAIL,
    TERRE,FRUIT,appui,disque,arche,panier,couronne,paroi,bande,BOIS_OMBRE,
    BOIS_MIEL,RIVE,VERT,OR,BLEU,oeil,rocher,ROC,FEU,SILEX,rempart,banquet)


def liane(o,p,v,nb,r):
    u=Y.cross(v)
    for i in range(nb):
        q=p+u*r.uniform(-.121,.122)-Y*r.uniform(.17,.36)+v*.008
        o.poutre(p,q,.022,"516233",LIMBE)
        limbe(o,p,q-p+u*.284*(-1)**i+v*.083,u*.121,melange("7f9b37",r.uniform(.71,1.31)))
        if i%4==1:
            o.boule(p+v*.103,(.046,.072,.044),"ea863e",PETALE,5,3)
        p=q


def borne(g,o,p,v,brisee=False):
    """Deux bandes gravées et un motif végétal en creux, à hauteur des yeux."""
    u=Y.cross(v)
    axe=(u,Y,v)
    h=1.19 if brisee else 2.854
    col="8a8167" if brisee else "b2a581"
    o.taille_douce(p+Y*(h*.5-.259),(1.126,h+.518,.989),col,GRÈS,axe,coupe=.169)
    appui(g,p+Y*h*.46,(1.162,h*1.127,1.039),v)
    for y in (.17,h-.29,h):
        o.bloc(p+Y*y,(1.313,.183,1.222),"6d705c" if y<h else "849752",BLOC,axe)
    for i in range(7):
        a=p+Y*(h+.068)+u*g.r.uniform(-.491,.491)+v*g.r.uniform(-.48,.482)
        buisson(o,a,.282,g.r,"a1b846",7)
    if not brisee:
        q=p+Y*1.631+v*.516
        anneau(o,q,u,Y,.342,.033,"b99a50",LAITON,16)
        for i in (-1,1):
            o.poutre(q+Y*.589,q+u*.251*i,.053,VERT,ÉMAIL)
            o.poutre(q-Y*.586,q+u*.251*i,.053,VERT,ÉMAIL)
        o.boule(q,(.117,.19,.111),"61b99e",GRAVURE)
        liane(o,p+Y*h+u*.446+v*.603,v,9,g.r)


def carrefour(g):
    for j,(x,z) in enumerate([(720,2970),(-2250,790),(940,3600),(1540,2800),(-1150,-3590)]):
        o=g.lot("Piste%d"%j)
        dx,dz=[(-5.3,-4.88),(6.47,-5.24),(5.07,-3.93),(4.36,-4.63),(6.16,-2.79)][j]
        q=g.sol(x+dx,z+dz)
        v=point(-dx,0,-dz).normalized()
        u=Y.cross(v)
        borne(g,o,q,v)
        for i in range(13):
            r=q+u*g.r.uniform(-2.384,2.493)-v*g.r.uniform(.274,1.867)
            p=g.sol(r.x,r.z)
            buisson(o,p,.618,g.r,"859542",9,i%3==0)
            if i%3==1: rocher(o,p,.517,.734,"737858",g.r,7)
        if j in (0,1):
            for i in range(3):
                d=radial(.418+i*2.39)
                r=q+Y*(2.814-i*.435)
                o.poutre(r,r+d*2.305,.231,RIVE,BOIS,.443)
                o.poutre(r+d*2.305,r+d*2.059+Y*.224,.163,OR,LAITON)
                o.poutre(r+d*2.305,r+d*2.059-Y*.224,.163,OR,LAITON)
    o=g.lot("VieilleRoute")
    p=point(2250,16.7,3700)
    v=point(-.913,0,-.407).normalized()
    u=Y.cross(v)
    for i in range(15):
        for j in range(5):
            q=p+v*(4.82-.826*i)+u*((j-2.21)*.874+.28*(i%2))
            if i+j>11 and g.r.random()<.54:
                buisson(o,q,.44,g.r,"738848",8,i%3==0)
                continue
            o.taille_douce(q-Y*.095,(.861,.234,.816),melange("8a8669",g.r.uniform(.79,1.18)),BLOC,(u,Y,v),coupe=.037)
    for s in (-1,1):
        for i in range(4):
            q=p+u*(3.48+.414*i)*s-v*(2.834*i)
            borne(g,o,q,v,brisee=i+s>1)
    for i in range(2):
        t=p-v*(4.52+i*.936)
        o.taille_douce(t+Y*(.089+.091*i),(5.11,.184*(i+1),.978),"82785c",BLOC,(u,Y,v),coupe=.052)
        appui(g,t+Y*(.089+.091*i),(5.11,.184*(i+1),.978),v)
    for j in range(134):
        q=p-v*g.r.uniform(2.3,12.77)+u*g.r.uniform(-4.3,4.23)
        buisson(o,q,.58,g.r,"9aab53",8)


def noeud(g,est):
    """Un tronc évidé. La lumière bleue se trouve seulement du côté est."""
    p=point(3200,23.7,1900) if est else point(-4020,9.3,1750)
    v=point(-.768,0.,.641).normalized() if est else -Z
    a=atan2(v.z,v.x)
    u=Y.cross(v)
    r=19. if est else 16.
    o=g.lot("ArbreDuLevant" if est else "ArbreDuCouchant")
    if est: rempart(g,o,p,v,37.31,7.193,"64684c")
    hauteur=37.351 if est else 43.124
    col="755438" if est else "705447"
    for i in range(56):
        b=a+tau*i/56
        c=a+tau*(i+1)/56
        t=radial(b)
        w=radial(c)
        seuil=i in [0,1,54,55]
        ton=melange(col,g.r.uniform(.83,1.149))
        profil=[(-.785,1.041),(3.1,.957),(8.343,.884),(15.17,.837),(22.7,.691),(35.2,.61),(44.,.58)]
        for j,((h0,r0),(h1,r1)) in enumerate(zip(profil,profil[1:])):
            if seuil and j<2: continue
            o.face([p+t*r*r0+Y*h0,p+t*r*r1+Y*h1,p+w*r*r1+Y*h1,p+w*r*r0+Y*h0],ton,TRONC)
            if j<3:
                o.face([p+w*r*r0*.74+Y*h0,p+w*r*r1*.74+Y*h1,p+t*r*r1*.74+Y*h1,p+t*r*r0*.74+Y*h0],
                       melange(ton,.717),TRONC)
        if not seuil:
            paroi(g.contact,p,r*.679,b,c,-1.,12.,"777777",BLOC)
            paroi(g.contact,p,r*.987,b,c,-1.,37.,"777777",BLOC)
        elif i in (1,54):
            d=t if i==54 else w
            o.face([p+d*r*.68-Y*.28,p+d*r*1.06-Y*.28,p+d*r*.892+Y*8.373,p+d*r*.628+Y*8.373],ton,TRONC)
            g.contact.face([p+d*r*.68-Y*.28,p+d*r*1.06-Y*.28,p+d*r*.892+Y*8.373,p+d*r*.628+Y*8.373],"777777",BLOC)
        if i%2==0 and not seuil:
            q=p+t*r
            axe=t.cross(Y)
            o.courbe([p+t*r*.62+Y*28.62,p+t*r*.773+Y*16.5,p+t*r*.916+Y*6.459,
                      q+Y*1.622,q+t*3.52+Y*.693+axe*.617,q+t*6.94+axe*1.47-Y*1.437],
                     [.614,.533,.941,1.331,.747,.19],melange(ton,.849),TRONC,8,lisser=True)
            appui(g,q+t*1.052+Y*.74,(1.843,1.944,3.862),t)
            for k in range(4):
                buisson(o,q+Y*.031+t*3.71+axe*g.r.uniform(-2.1,2.11),1.348,g.r,"6b9940",9,k==0)
        if i%3==0:
            liane(o,p+t*r*.813+Y*13.657,t,22,g.r)
    for s in (-1,1):
        q=p+v*r*.946+u*s*r*.211
        o.courbe([q-v*.891-Y*.78,q+Y*3.97,q-v*1.623+Y*7.148-u*s*1.07,p+v*r*.844+Y*8.622],
                 [.731,.571,1.26,.941],RIVE,TRONC,11,lisser=True)
        for j in range(10):
            liane(o,p+v*r*.877+Y*8.62+u*s*g.r.uniform(.12,3.91),v,g.r.randint(4,17),g.r)
    # Le nœud se retourne dans la cavité, à l'ombre de la couronne.
    q=p-v*r*.61+Y*3.29
    o.boule(q-v*.79,(2.27,3.491,2.34),BOIS_OMBRE,TRONC,12,6)
    for j in range(4):
        t=q+v*(1.284+.287*j)
        anneau(o,t,u,Y,2.383-.327*j,.413-.044*j,melange(RIVE,.801+j*.144),TRONC,28,rayon_v=3.12-.43*j)
    teinte="4ebefa" if est else "e5b460"
    disque(o,q+v*2.13,v,1.377,.243,teinte,GRAVURE,24)
    o.boule(q+v*2.37,(.667,1.043,.682),teinte,LAMPE if est else ÉMAIL,12,6)
    appui(g,q+v*.716,(4.162,6.771,3.987),v)
    for s in (-1,1):
        for j in range(4):
            t=q+u*s*(1.558+j*.415)
            o.courbe([t+Y*9.641-v*1.087-u*s*.86,t+Y*5.211,t+u*s*.54+Y*1.847+v*.671,
                      t+u*s*.761+v*1.323,t+Y*-.797+v*1.786,t+u*s*.31-Y*2.72+v*2.461,
                      t+u*s*1.41-Y*3.017+v*4.531,t+u*s*2.104-Y*3.846+v*7.434],
                     [.62,.327,.218,.193,.267,.372,.58,.208],melange("704632",1.+j*.097),TRONC,8,lisser=True)
            liane(o,t+u*s*.613+Y*5.652+v*.582,v,17+j,g.r)
            for i in range(8):
                b=t+u*s*.82+Y*g.r.uniform(-2.86,2.77)+v*1.624
                limbe(o,b,u*s*.772+Y*.597+v*.219,Y*.239,"68a45b")
        for j in range(13):
            b=q+u*(1.639+j*.426)*s+v*g.r.uniform(2.42,4.039)-Y*3.334
            buisson(o,b,g.r.uniform(.76,1.742),g.r,"6b9b48",9,j%2==0)
    for i in range(26):
        d=radial(a+.832+i*(tau-1.664)/25)
        b=p+d*r*g.r.uniform(.474,.636)
        rocher(o,b,g.r.uniform(.768,1.453),g.r.uniform(.554,2.077),"565d46",g.r)
        buisson(o,b-d*1.12,1.,g.r,"76993f",10,i%4==0)
    for j in range(15):
        d=radial(tau*j/15)
        base=p+d*(r*.601)+Y*10.628
        o.courbe([base,base-d*1.098+Y*3.251,p+d*5.611+Y*18.62,p+d*1.031+Y*21.876],
                 [.924,1.632,1.412,.79],RIVE,TRONC,9)
        liane(o,p+d*5.977+Y*18.2,-d,g.r.randint(15,35),g.r)
    disque(o,p+Y*19.74,Y,r*.889,1.57,BOIS_OMBRE,TRONC)
    couronne(g,p,int(est),hauteur,1.,"689645" if est else "9b8336","CouronneJumelle")


def vasque(g,o,q,v,w,d,h,nom):
    u=Y.cross(v)
    axe=(u,Y,v)
    o.bloc(q+Y*.179,(w,.352,d),"666857",ROC,axe)
    for s in (-1,1):
        o.bloc(q+Y*h*.5+u*(w*.5-.116)*s,(.259,h,d+.213),"888779",ROC,axe)
        o.bloc(q+Y*h*.5+v*d*.5*s,(w-.22,h,.237),"666958",SILEX,axe)
    eau=g.lot("Vasque"+nom)
    eau.bloc(q+Y*(h-.066),(w-.273,.045,d-.068),"7ed4dc",ÉMAIL,axe)
    appui(g,q+Y*h*.5,(w,h,d+.162),v)


def auges(g):
    p=point(-1954,16.4,3701)
    o=g.lot("ArdoiseBleue")
    for j in range(3):
        q=p+Z*(j-1)*3.561
        vasque(g,o,q,-X,2.087,5.522,.846+.16*j,"Auges"+str(j))
        for i in range(8):
            b=q+X*(3.51+.496*i)
            o.bloc(b+Y*(.654+i*.183),(1.14,1.26+.377*i,1.42),"777263",ROC)
            appui(g,b+Y*(.654+i*.183),(1.14,1.26+.377*i,1.42))
        for k in (-1,1):
            a=q+X*3.22+Z*.383*k
            o.poutre(a+Y*1.338,a+X*3.821+Y*4.169,.213,"504f45",ROC)
        o.fut(q+X*2.316+Y*(.727+.16*j),q+X*3.266+Y*1.33,.102,.136,"cee5bf",GRAVURE,7)
        for i in range(26):
            d=q+X*g.r.uniform(4.488,9.881)+Z*g.r.uniform(-2.563,2.414)
            rocher(o,d,1.59,g.r.uniform(1.69,5.68),"66705f",g.r,8)
            buisson(o,d-Y*.1-X*2.7,.986,g.r,"61843c",7)
    for k in (-1,1):
        borne(g,o,p+Z*6.217*k-X*2.27,-X,brisee=k<0)


def grotte(g):
    """Un abri horizontal. La courbure masque le bassin derrière l'entrée."""
    o=g.lot("GrotteBleue")
    p=point(-1331,18.,2938.)
    r=g.r
    points=[p-X*i*2.345-Z*(.058*i*i) for i in range(12)]
    for j,q in enumerate(points):
        rad=3.38+1.068*sin(pi*j/11)+.289*sin(j*2.91)
        base=[]
        for i in range(15):
            b=pi*i/14
            n=Z*cos(b)+Y*sin(b)
            a=q+n*(rad+r.uniform(-.347,.498))+Y*(1.847*sin(b)-.361)
            base.append(a)
            if j and i:
                o.face([base[i-1],base[i],prec[i],prec[i-1]],melange("474e48",r.uniform(.71,1.261)),ROC)
            if j and i in (0,3,7,10,14) and j%2==0:
                for k in range(6):
                    d=a-n*.066-X*r.uniform(-.32,.358)+Y*r.uniform(-.31,.311)
                    o.boule(d,(.553,.426,.513),r.choice(["387f55","517d42","437b58"]),MOUSSE,9,4)
                    for m in range(4):
                        limbe(o,d-n*.321,X*r.uniform(-.32,.35)-n*.262+Z*.16*sin(m),
                              X*.117,r.choice(["70c99a","7ecc8b","469b71"]),MOUSSE)
        prec=base
        for s in (-1,1):
            t=q+Z*rad*s
            appui(g,t+Y*1.623,(2.799,4.646,.518))
            o.fut(t-Z*.54*s-Y*.341,t-Z*.459*s+Y*r.uniform(.74,2.127),.549,.031,"585c52",ROC,7)
            if j>1:
                for k in range(7):
                    a=t-Z*s*r.uniform(.466,1.621)+X*r.uniform(-1.37,1.37)
                    rocher(o,a,r.uniform(.22,.58),r.uniform(.22,.689),"626752",r,6)
                    buisson(o,a-Z*.17*s,.372,r,"456e56",7)
                for k in range(6):
                    a=t-Z*s*r.uniform(.74,1.581)+X*r.uniform(-1.68,1.022)+Y*.086
                    o.boule(a,(.467,.381,.339),"577e47",MOUSSE,8,4)
                    for m in range(7):
                        b=a+radial(m*2.39)*.234+Y*.23
                        o.boule(b,(.141,.119,.133),r.choice(["538b56","7fba72","58cd95"]),MOUSSE,6,3)
        o.bloc(q+Y*6.831,(2.847,2.156,rad*2+3.582),"57564e",ROC)
        appui(g,q+Y*6.849,(2.847,1.937,rad*2+3.581))
        for i in range(4):
            a=q+Z*r.uniform(-3.512,3.519)+Y*7.772
            rocher(o,a,r.uniform(2.917,4.34),r.uniform(1.973,5.47),"757860",r)
            buisson(o,a+Y*2.918,.713,r,"789445",9)
        for s in [-1,1]:
            a=q+Z*s*(rad+1.784)
            o.bloc(a+Y*3.94,(2.899,8.483,2.747),"606450",ROC)
            rocher(o,a+Z*1.392*s,2.772,r.uniform(5.842,9.335),"797961",r)
            appui(g,a+Y*3.28,(2.688,7.833,3.159))
    a=points[-1]
    o.bloc(a-X*1.546+Y*3.292,(3.284,7.211,10.447),"504f45",ROC)
    appui(g,a-X*1.559+Y*3.292,(3.284,7.211,10.447))
    for j in range(15):
        d=a+X*.679+Z*r.uniform(-3.63,3.63)
        rocher(o,d,1.741,r.uniform(1.866,6.11),"506154",r,7)
    vasque(g,o,a+X*3.952+Z*1.243,X,2.437,3.14,.424,"Grotte")
    for s in (-1,1):
        a=p+Z*4.283*s
        for k in range(15):
            q=a+Z*r.uniform(-.437,.431)+X*r.uniform(-.242,1.319)
            rocher(o,q,.982,r.uniform(1.941,5.633),"566249",r,6)
            buisson(o,q+X*1.022,.558,r,"748933",8)
        for k in range(13):
            q=p+Y*6.141+Z*r.uniform(.079,4.64)*s+X*1.277
            liane(o,q,X,r.randint(5,16),r)


def escalier_droit(g,o,p,v,longueur,denivele,w,n,col="8e805e",mat=GRÈS):
    """Lisser seulement le contact. Le dessin garde les nez de marche."""
    u=Y.cross(v)
    axe=(u,Y,v)
    q=p+v*longueur+Y*denivele
    g.contact.face([p-u*w*.5,p+u*w*.5,q+u*w*.5,q-u*w*.5],"777777",BLOC)
    for i in range(n):
        d=p+(q-p)*(i+.5)/n
        ep=abs(denivele/n)+.189
        o.bloc(d-Y*ep*.5,(w,ep,longueur/n+.004),melange(col,g.r.uniform(.856,1.14)),mat,axe)
        if i%4==0:
            o.bloc(d-v*(longueur/n*.42)+Y*.007,(w,.017,.041),OR,LAITON,axe)
    for s in [-1,1]:
        a,b=p+u*s*(w*.5-.146),q+u*s*(w*.5-.146)
        o.poutre(a+Y*.994,b+Y*.994,.154,BOIS_MIEL,BOIS)
        for j in range(9):
            c=a.lerp(b,j/8.)
            o.poutre(c-Y*.216,c+Y*1.062,.137,RIVE,BOIS)
            disque(o,c+Y*.79,Y,.136,.107,OR,LAITON,7)
        g.contact.face([a-Y*.32,b-Y*.32,b+Y*1.057,a+Y*1.057],"777777",BLOC)


def dalle(g,o,p,w,d,y=.42,col="887b60"):
    o.bloc(p-Y*y*.5,(w,y,d),col,BLOC)
    appui(g,p-Y*y*.5,(w,y,d))


def mur(g,o,p,w,h,d,col="72624d"):
    o.bloc(p+Y*h*.5,(w,h,d),col,BLOC)
    appui(g,p+Y*h*.5,(w,h,d))


def dedale(g):
    """Deux niveaux sous la même butte. Une fenêtre précède la porte de la salle."""
    p=point(3000,14.1,-1480)
    o=g.lot("TrappeOrientale")
    r=g.r
    # Bouche et raccords latéraux de la trémie, sur le rectangle de 20 x 20 m.
    for s in (-1,1):
        dalle(g,o,p+X*(10. if s<0 else 7.5)+Z*6.25*s,20. if s<0 else 15.,7.5)
        mur(g,o,p+X*7.5+Z*2.798*s-Y*5.58,15.,9.85,.615)
        for i in range(12):
            q=p+X*(.93+i*1.51)+Z*s*r.uniform(5.437,7.371)
            rocher(o,q,r.uniform(2.917,3.645),r.uniform(5.12,9.39),"807355",r)
            buisson(o,q+Y*4.657,1.34,r,"7d9d4c",8)
            appui(g,q+Y*1.819,(1.981,5.43,4.37))
        for i in range(3):
            q=p+X*i*6.876+Z*2.331*s
            o.bloc(q-Y*.462,(.479,9.529,.412),RIVE,BOIS)
            o.poutre(q-X*.791+Y*2.97,q+Y*3.989,.215,BOIS_MIEL,BOIS)
    # Trois claveaux à dessin de feuilles sur l'entrée.
    for k in range(7):
        a=p+Y*(4.267+.35*sin(k*pi/6))+Z*(k-3)*.84
        o.taille_douce(a,(1.626,1.613,.842),"997855",BLOC,coupe=.066)
        o.bloc(a+Y*.873,(1.766,.316,.903),"748a42",MOUSSE)
        for j in range(3): buisson(o,a+Y*1.027+X*r.uniform(-.76,.77),.532,r,"7d9f3c",7)
        if k%2==0: liane(o,a-X*.89+Y*.92,-X,6,r)
    for i in range(5):
        d=p+X*(1.+i*3.352)
        o.bloc(d+Y*3.736,(.428,.344,5.665),BOIS_OMBRE,BOIS)
        o.poutre(d+Y*3.631,d+Y*2.828,.037,RIVE,FER)
        lanterne(o,d+Y*2.169,1.058,"ffc575")
    dalle(g,o,p+X*10.+Y*5.364,21.,12.77,1.319)
    for i in range(36):
        q=p+X*r.uniform(2.324,21.384)+Y*5.177+Z*r.uniform(-5.4,5.357)
        rocher(o,q,r.uniform(2.8,4.59),r.uniform(2.987,6.54),"67624a",r)
    escalier_droit(g,o,p,X,15.,-4.8,5.,32)
    # Couloir vers le second sous-sol au sud du premier palier.
    q=point(3017.5,9.3,-1480.)
    dalle(g,o,q,5.,5.)
    mur(g,o,q-Z*2.796,5.34,9.374,.596)
    mur(g,o,q+X*2.784+Z*8.116-Y*5.271,.596,14.45,22.37)
    mur(g,o,q-X*2.79+Z*9.892-Y*5.271,.596,11.513,14.813)
    mur(g,o,q+X*2.7+Z*19.873-Y*5.27,.593,9.342,5.785)
    dalle(g,o,q+Z*7.79+Y*5.728,5.07,10.79,.891)
    escalier_droit(g,o,q+Z*2.5,Z,15.,-4.8,5.,32)
    for i in range(5):
        a=q+Z*(3.28+i*3.562)-Y*(i*.994)
        o.bloc(a+Y*3.453,(5.222,.409,.473),RIVE,BOIS)
        for s in (-1,1):
            t=a+X*s*2.432
            o.bloc(t+Y*1.33,(.384,4.035,.388),BOIS_OMBRE,BOIS)
            lanterne(o,t-X*.39*s+Y*1.727,1.053,"ffcc72")
            o.poutre(t+Y*1.691,t-X*.39*s+Y*1.691,.117,RIVE,BOIS)
    # Galerie est-ouest. À l'approche, une fenêtre lumineuse puis la porte.
    b=point(3005.,4.5,-1460.)
    dalle(g,o,b,30.,5.12)
    mur(g,o,b+Z*2.828,30.5,4.97,.623)
    mur(g,o,b-X*15.25,.583,4.97,5.29)
    dalle(g,o,b+Y*5.13,30.54,5.674,.58)
    mur(g,o,b-X*12.586-Z*2.813,4.885,4.93,.634)
    mur(g,o,b-X*4.976-Z*2.813,5.229,4.93,.634)
    mur(g,o,b+X*6.655-Z*2.813,6.966,4.93,.634)
    mur(g,o,b+X*.414-Z*2.813,5.772,1.114,.634)
    mur(g,o,b+X*.414-Z*2.813+Y*3.167,5.772,1.729,.634)
    mur(g,o,b-X*8.837-Z*2.813+Y*3.284,2.74,1.53,.633)
    for y in (1.13,3.21):
        o.bloc(b+X*.416-Z*2.733+Y*y,(5.941,.16,.921),RIVE,BOIS)
    for k in range(5):
        o.bloc(b+X*(.4+(k-2)*1.354)-Z*2.67+Y*2.21,(.104,2.177,.172),BOIS_MIEL,BOIS)
    for x in (-10.012,-7.696,-2.445,3.256,8.873):
        t=b+X*x-Z*2.277
        o.bloc(t+Y*2.318,(.267,4.694,.337),BOIS_OMBRE,BOIS)
        lanterne(o,t+Z*.239+Y*1.734,.994,"ffa755")
        o.poutre(t+Y*1.718,t+Z*.323+Y*1.718,.096,RIVE,BOIS)
    # Grande pièce desservie au nord de la galerie.
    c=point(3002.5,4.5,-1470.)
    dalle(g,o,c,25.09,15.31)
    dalle(g,o,c+Y*4.675,25.14,15.19,.43)
    mur(g,o,c-Z*7.76,25.,4.633,.56)
    for s in (-1,1):
        mur(g,o,c+X*12.712*s,.574,4.641,15.4)
    for j in range(5):
        t=c+X*((j-2)*5.373)
        o.bloc(t+Y*4.081,(.397,.386,15.36),RIVE,BOIS)
        for k in (-1,1):
            a=t+Z*k*3.444
            o.poutre(a+Y*4.189,a+Y*3.068,.046,BOIS_OMBRE,FER)
            lanterne(o,a+Y*2.23,1.29,"ffbb58")
    for j in range(3):
        for k in (-1,1):
            t=c+X*(j*6.13-2.88)+Z*k*3.648
            banquet(g,o,t,Z,4.71)
    for j in range(4):
        t=c+X*(j*5.83-8.046)-Z*7.249
        o.bloc(t+Y*1.414,(4.36,2.86,.431),RIVE,BOIS)
        for h in (.358,1.148,1.925):
            o.bloc(t+Y*h+Z*.23,(4.49,.082,.64),BOIS_MIEL,BOIS)
            for k in range(9):
                q=t+X*(k-4)*.459+Z*.27+Y*(h+.052)
                o.fut(q,q+Y*.275,.151,.183,r.choice(["79572e","96854d","658263"]),ÉMAIL,7)
        appui(g,t+Y*1.36,(4.369,2.83,.682))


def main():
    mat=preparer()
    h=plan.sol(plan.lire(plan.DOSSIER/"traces.json"))
    lots={}
    for nom,fonction in [("borne",carrefour),("grotte",grotte),("auges",auges),
                         ("dedale",dedale),("levant_vert",lambda g:noeud(g,True)),
                         ("couchant",lambda g:noeud(g,False))]:
        g=Decor(nom.capitalize(),h)
        fonction(g)
        lots[nom]=g.finir(mat)
    livrer("Bois003","zumfut",lots,(3200,-1900,30),77.,("Contacts",))


if __name__=="__main__":
    main()
