"""Les deux rives, les cercles de pierres et le belvédère au-dessus des cimes."""
from pathlib import Path
from math import sin,cos,tau,pi,sqrt,ceil,atan2
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from bois_003 import (plan,preparer,livrer,point,Decor,anneau,radial,
    X,Y,Z,V,BOIS,TRONC,LAMPE,LAITON,BLOC,FER,CUIVRE,GRÈS,MOUSSE,LIMBE,PETALE,
    melange,buisson,limbe,houppier,lanterne,branche,GRAVURE,VITRE,ÉTOFFE,ÉMAIL,
    TERRE,FRUIT,appui,disque,arche,panier,couronne,paroi,bande,BOIS_OMBRE,
    BOIS_MIEL,RIVE,VERT,OR,BLEU,oeil,rocher,ROC,FEU,vasque,liane,borne,
    escalier_droit,dalle,mur)

from maillage import Lot,CHAUX,ARDOISE
from zumfut_blender import enseigne,chapiteau,jardin,balcon
from camps_003 import fanion

MOULIN=point(645.,10.9,-2110.)
MOYEU=MOULIN+Y*17.82+Z*6.479
SUREAU=point(3990.,17.2,-620.)


def barque(g,o,q,v,col,retournee=False):
    """Cinq virures de chaque côté, bancs et membrures, l'étrave est en +v."""
    u=Y.cross(v)
    y=-Y if retournee else Y
    for i in range(17):
        t=i/8.-1.
        largeur=(1.-t*t)**.687+.026
        p=q+v*2.844*t+y*(.256*t*t+.117*t)
        ligne=[p+u*(largeur*a)+y*h for a,h in
               ((-1.,.51),(-1.031,.368),(-.962,.16),(-.768,-.054),(-.476,-.176),
                (.0,-.214),(.476,-.176),(.768,-.054),(.962,.16),(1.031,.368),(1.,.51))]
        if i:
            for j in range(len(ligne)-1):
                c=col if j in (0,9) else ("a46c3e" if j%2 else "854325")
                o.face([avant[j],ligne[j],ligne[j+1],avant[j+1]],c,BOIS)
            for k in (0,10): o.poutre(avant[k],ligne[k],.088,BOIS_MIEL,BOIS)
            o.poutre(avant[5],ligne[5],.15,BOIS_OMBRE,BOIS)
        if i%2==0:
            o.courbe([a+y*.041 for a in ligne],[.056]*len(ligne),RIVE,BOIS,5)
        if i in (0,16):
            o.fut(p-y*.263,p+y*.722,.114,.071,col,BOIS,6)
            disque(o,p+y*.729,y,.097,.083,OR,LAITON,8)
        if i in (4,8,12): o.bloc(p+y*.271,(1.966*largeur,.093,.43),BOIS_MIEL,BOIS,(u,Y,v))
        avant=ligne
    if retournee:
        for i in (-1,1):
            t=q+v*i*1.76
            o.bloc(t-Y*.891,(2.415,.173,.181),RIVE,BOIS,(u,Y,v))
            for s in (-1,1):
                a=t+u*s*.984
                o.bloc(a-Y*1.133,(.142,.68,.138),BOIS_OMBRE,BOIS,(u,Y,v))
    else:
        for s in [-1,1]:
            a=q+u*.69*s+Y*.598
            o.poutre(a-v*1.681,a+v*1.09,.076,BOIS_MIEL,BOIS)
            o.bloc(a+v*1.471,(.18,.063,.76),"ce9e5e",BOIS,(u,Y,v))
    appui(g,q-Y*.33 if retournee else q+Y*.105,(1.836,1.296 if retournee else .763,4.876),v)


def rive(g,nord):
    r=g.r
    o=g.lot("Herbiers")
    # Une ligne de marche libre au droit des deux visées de la carte.
    a=point(1230.,0,-2180.) if nord else point(-2737.,0,1110.)
    v=point(-.43,0.,-.903).normalized() if nord else -X
    u=Y.cross(v)
    for i in range(61):
        s=r.choice((-1,1))
        p=a+u*(s*r.uniform(5.3,36.))
        for j in range(61):
            q=p+v*(j-23)
            if g.sol(q.x,q.z).y<=1.58: break
        if j==60 or j==0: continue
        p=g.sol(q.x,q.z)
        if i%4==0:
            taille=r.uniform(.381,1.563)
            rocher(o,p,taille,taille*1.056,r.choice(["8e8d82","847b66","695f53"]),r,7)
            if taille>1.17: appui(g,p+Y*taille*.42,(taille*1.406,taille,taille*1.412))
        if i%4!=3:
            for k in range(14):
                b=p+radial(k*2.39)*r.uniform(.376,1.249)
                d=radial(r.random()*tau)
                h=r.uniform(.527,1.311)
                limbe(o,b,d*.276+Y*h,d.cross(Y)*.061,r.choice(["8ba853","879835","6f843e"]))
                if k%4==0:
                    t=b+Y*h+d*.147
                    o.poutre(b,t,.022,"81923b",LIMBE)
                    o.fut(t,t+Y*.294,.044,.058,"945436",BOIS,6)
        for k in range(4):
            q=p-v*r.uniform(.952,4.)+u*r.uniform(-2.516,2.24)
            b=g.sol(q.x,q.z)
            rocher(o,b,r.uniform(.066,.382),r.uniform(.089,.223),r.choice(["997e5e","bda681","726857","937e65"]),r,6)
        if i%3==1:
            t=p+v*r.uniform(2.4,8.48)+u*r.uniform(-1.7,1.7)
            b=point(t.x,1.712+r.uniform(.001,.026),t.z)
            if g.sol(t.x,t.z).y>1.43: continue
            disque(o,b,Y,r.uniform(.22,.482),.019,"61943b",LIMBE,9)
            if i%2==0:
                for j in range(8):
                    d=radial(j*2.39)
                    limbe(o,b,d*.186+Y*.161,d.cross(Y)*.079,"f5c7be",PETALE)
                o.boule(b+Y*.119,(.088,.077,.089),"eea839",PETALE,6,3)
    if nord:
        for i in range(18):
            q=point(1017.+r.uniform(-23.,20.),0.,-2204.-r.uniform(0.,19.))
            b=g.sol(q.x,q.z)
            if b.y<1.38:
                rocher(o,b,r.uniform(.57,2.724),r.uniform(.997,2.082),"8e8974",r,8)
        return
    for j in (-1,1):
        p=point(-2751.1,1.661,1110.+j*4.116)
        v=point(-.337*j,0.,.9415)
        barque(g,o,p,v,VERT if j<0 else "aa3d25")
        q=p+X*3.771+Z*j*2.773
        o.fut(q-Y*1.181,q+Y*1.222,.14,.123,RIVE,BOIS,8)
        appui(g,q+Y*.446,(.271,1.724,.26))
        disque(o,q+Y*.813,Y,.158,.22,"d5a869",ÉTOFFE,9)
        t=p+Z*j*2.791+Y*.812-X*.936
        o.courbe([t,t.lerp(q,.51)+Y*.532,q+Y*.734],[.036]*3,"ab8058",ÉTOFFE,6)


def ailes(g):
    o=g.lot("MoulinAiles")
    o.centre=MOYEU
    p=point(0.,0.,0.)
    o.fut(p-Z*.662,p+Z*.56,1.271,.836,RIVE,BOIS,14)
    disque(o,p+Z*.371,Z,.987,.267,OR,LAITON,16)
    disque(o,p+Z*.654,Z,.624,.413,BLEU,ÉMAIL,16)
    o.boule(p+Z*.847,(.346,.346,.166),OR,LAITON,10,5)
    for k in range(4):
        a=k*tau/4.+.524
        v=X*cos(a)+Y*sin(a)
        u=Z.cross(v)
        o.fut(p+v*.45,p+v*13.72,.252,.117,BOIS_OMBRE,BOIS,8)
        o.poutre(p+v*3.97+u*1.894,p+v*13.4+u*2.893-Z*.41,.114,BOIS_MIEL,BOIS)
        for j in range(12):
            t=j/11.
            q=p+v*(3.974+9.437*t)
            b=q+u*(1.894+t)-Z*.414*t
            o.poutre(q-u*.251,b+u*.161,.134,BOIS_MIEL,BOIS)
            if j:
                for m,ton in enumerate([BLEU,"fff0b2","ffda84" if j%3==1 else "ffe8b5","c06529"]):
                    lin,fin=(0.,.098,.413,.934)[m],(.098,.413,.934,1.)[m]
                    o.face([lo.lerp(hi,lin),lo.lerp(hi,fin),q.lerp(b,fin),q.lerp(b,lin)],ton,ÉTOFFE)
            lo,hi=q,b
        o.poutre(p+v*1.683,p+v*4.269+u*1.774,.178,RIVE,BOIS)
        disque(o,p+v*13.699,v,.179,.213,OR,LAITON,8)


def moulin(g):
    o=g.lot("CorpsDuMoulin")
    p=MOULIN
    for h,h2,r,r2,col,mat in [(-.42,.528,6.389,6.177,"786a56",BLOC),
                              (.528,3.8,5.972,5.399,"9c8668",BLOC),
                              (3.8,13.7,5.362,4.091,"dac79b",CHAUX),
                              (13.7,19.1,4.09,3.731,"89603e",BOIS),
                              (19.1,19.6,5.271,5.213,RIVE,BOIS),
                              (19.6,24.,5.161,2.316,"296474",ARDOISE),
                              (24.,27.638,2.312,.182,"29818a",ARDOISE)]:
        o.fut(p+Y*h,p+Y*h2,r,r2,col,mat,20,nuance=.132)
        g.contact.fut(p+Y*h,p+Y*h2,r,r2,"777777",BLOC,20)
        anneau(o,p+Y*h2,X,Z,r2,.132,BOIS_MIEL if h2<19.2 else OR,BOIS if h2<19.2 else LAITON,20)
    for j in range(20):
        a=j*tau/20.
        v=radial(a)
        o.poutre(p+v*5.387+Y*3.824,p+v*4.104+Y*13.69,.184,RIVE,BOIS)
        o.poutre(p+v*5.21+Y*19.56,p+v*2.35+Y*24.,.113,OR,LAITON)
        if j%2==1:
            oeil(o,p+v*4.872+Y*8.46,v,.834,"ffe4a3")
            o.poutre(p+v*4.624+Y*11.37,p+v*5.451+Y*13.98,.253,RIVE,BOIS)
        if j%3==0:
            buisson(o,p+v*6.319,.937,g.r,"829943",11,True)
    o.fut(p+Y*17.82,p+Y*17.82+Z*6.493,.49,.351,BOIS_OMBRE,BOIS,10)
    for k in range(10):
        a,b=k*tau/10.,(k+1)*tau/10.
        bande(o,p,4.,5.55,13.91,a,b,BOIS_MIEL)
        q=p+radial(a)*5.414+Y*13.91
        t=p+radial(b)*5.414+Y*13.91
        o.poutre(q,q+Y*1.21,.115,RIVE,BOIS)
        for h in (.35,1.1): o.poutre(q+Y*h,t+Y*h,.107,RIVE,BOIS)
    o.boule(p+Y*27.722,(.327,.519,.327),OR,LAITON,10,4)
    fanion(o,p+Y*27.86,X,"ce542c",3.41,2.376)
    q=p+Z*5.986
    o.bloc(q+Y*1.656,(2.618,3.312,.324),RIVE,BOIS)
    for i in range(-4,5):
        o.bloc(q+Y*1.481+Z*.153+X*i*.231,(.225,2.961,.186),VERT,BOIS)
    for j in (-1,1):
        lanterne(o,q+X*1.412*j+Z*.032+Y*1.673,1.17)
        disque(o,q+Z*.25+X*.211*j+Y*1.427,Z,.135,.16,OR,LAITON,8)
    chapiteau(o,q+Y*3.369,Z,3.808,1.72,"aa4628")
    appui(g,q+Y*1.531,(2.683,3.336,.577))
    ailes(g)


def hangar(g):
    o=g.lot("BarquesRetournees")
    q=MOULIN-X*16.+Z*4.
    for s in (-1,1):
        barque(g,o,q+X*s*3.7+Y*1.458,Z,"c16b2e" if s==1 else VERT,True)
        a=q+X*s*6.834
        for j in (-1,0,1):
            p=a+Z*j*5.83
            o.bloc(p+Y*2.719,(.366,5.49,.366),RIVE,BOIS)
            appui(g,p+Y*2.659,(.417,5.623,.417))
            disque(o,p+Y*.223,Y,.365,.494,"928467",GRÈS,8)
            o.poutre(p+Y*3.352,p+Y*6.095-X*s*2.12,.258,BOIS_MIEL,BOIS)
            if j: lanterne(o,p+Y*1.9+Z*j*.271,1.124)
        for j in range(24):
            t=(j+.5)/24.
            p=q+X*s*7.722*t+Y*(8.429-3.356*t)
            v=(X*7.722-Y*s*3.356).normalized()
            o.bloc(p,(.387,.224,13.703),melange("395b64",g.r.uniform(.78,1.17)),ARDOISE,(v,Z.cross(v),Z))
        for z in (-6.77,0.,6.77):
            o.poutre(q+Y*8.437+Z*z,q+X*7.773*s+Y*5.08+Z*z,.235,BOIS_MIEL,BOIS)
        for j in range(6):
            o.bloc(a+Y*(.17+.293*j),( .22,.275,11.925),BOIS_MIEL,BOIS)
        appui(g,a+Y*.85,(.22,1.702,11.921))
        for j in range(4):
            p=q-X*s*(4.97+j*.38)+Z*.46
            o.poutre(p,p+Y*3.269+X*s*.6,.093,BOIS_MIEL,BOIS)
            o.bloc(p+Y*3.269+X*s*.6,(.291,.681,.09),VERT,BOIS)
    o.bloc(q+Y*8.476,(.31,.32,13.97),BOIS_MIEL,BOIS)
    for i in range(5): panier(o,q+X*(2.*i-4.)-Z*4.34,.619,g,i%2==0)
    for i in (-1,1):
        o.poutre(q-X*7.+Y*5.26+Z*i*5.87,q+X*7.+Y*5.26+Z*i*5.87,.28,RIVE,BOIS)
    enseigne(o,q+Z*5.95+Y*4.94,Z,VERT)

def colliers(g):
    p=point(-3140.,11.,-2250.)
    for k,(x,z,rayon,n) in enumerate([(-15.,0.,11.,14),(2.,-26.,9.2,12),(14.,19.,8.6,10)]):
        o=g.lot("Pierres%02d"%k)
        c=p+X*x+Z*z
        anneau(o,c+Y*.025,X,Z,rayon*.271,.066,"918555",BLOC,36)
        for j in range(n):
            angle=tau*(j+.5)/n
            v=radial(angle)
            q=c+v*rayon
            # Les fûts et les colonnes effondrées portent une même garniture.
            casse=(j*7+k)%5==1
            borne(g,o,q,-v,casse)
            h=1.19 if casse else 2.854
            for y in (.63,.833,h-.128):
                anneau(o,q+Y*y,X,Z,.782,.068,OR if y<1. else VERT,LAITON,12)
            for i in range(5):
                d=radial(i*2.39)
                disque(o,q+d*.771+Y*.744,Y,.115,.134,VERT if i%2 else BLEU,ÉMAIL,6)
            if j%4==0:
                t=q+v*1.418
                rocher(o,t,1.58,1.211,"7e795e",g.r,8)
                for i in range(5): buisson(o,t+radial(i*1.256)*.861+Y*.887,.577,g.r,"829541",8,i%2==1)
        if k==0:
            # Deux linteaux interrompus, laissant le jour au centre du cercle.
            for j in (0,n//2):
                v=radial(tau*j/n)
                q=c+v*(rayon*cos(pi/n))
                o.taille_douce(q+Y*3.21,(6.613,.721,1.287),"92825e",GRÈS,(Y.cross(v),Y,v),coupe=.181)
                appui(g,q+Y*3.21,(6.613,.721,1.287),v)
                for i in range(10):
                    buisson(o,q+Y*3.554+Y.cross(v)*(.62*i-2.9),.67,g.r,"739342",6,i%2==0)
            for i in range(7):
                a=tau*i/7.
                v=radial(a)
                q=c+v*2.914
                o.bloc(q+Y*.021,(.31,.064,.874),VERT,ÉMAIL,(Y.cross(v),Y,v))
        for j in range(8):
            v=radial(j*tau/8.+.12)
            t=c+v*(rayon+4.31)
            if abs(t.z-p.z)<3.6 and t.x>p.x-28.: continue
            if (t-p).length>39.: continue
            o.fut(t-Y*.368,t+Y*5.36,.231,.084,"684435",TRONC,8)
            appui(g,t+Y*2.336,(.322,5.6,.322))
            for i in range(4):
                q=t+Y*(1.167+i*1.184)
                o.fut(q,q+Y*3.,1.766-.31*i,.037,["345c47","497858","5c914b","82ab52"][i],LIMBE,9,nuance=.127)


def rambarde(g,o,a,b):
    if (b-a).length<.1: return
    n=ceil((b-a).length/2.87)
    for k in range(n+1):
        p=a.lerp(b,k/n)
        o.poutre(p-Y*.072,p+Y*1.172,.152,RIVE,BOIS)
        disque(o,p+Y*.996,Y,.125,.146,OR,LAITON,8)
    for y in (.464,1.09): o.poutre(a+Y*y,b+Y*y,.168,BOIS_MIEL,BOIS)
    g.contact.face([a-Y*.33,b-Y*.33,b+Y*1.144,a+Y*1.144],"777777",BLOC)


def terrasse(g,o,p,w,d):
    appui(g,p-Y*.208,(w,.416,d))
    n=ceil(w/.415)
    for i in range(n):
        q=p+X*((i+.5)*w/n-w*.5)
        o.bloc(q-Y*.086,(w/n-.009,.172,d),melange("be8548",g.r.uniform(.78,1.06)),BOIS)
        if i%2==0:
            for s in (-1,1):
                disque(o,q+Z*(d*.5-.182)*s,Y,.041,.018,"61462c",FER,6)
    for j in (-1,1):
        o.bloc(p-Y*.348+Z*(d*.5-.18)*j,(w,.416,.274),RIVE,BOIS)
        o.bloc(p-Y*.348+X*(w*.5-.18)*j,(.289,.416,d),RIVE,BOIS)


def observatoire(g):
    o=g.lot("BalconDuSureau")
    p=SUREAU
    # Cinq rampes alternées et six paliers au-dessus du taillis.
    # Les nez de marche suivent le même profil que l'escalier du dédale.
    for i in range(5):
        h=i*5.6
        s=-1 if i%2 else 1
        q=p+Y*h+(X*12.-Z*3.8 if i%2 else X*0.)
        escalier_droit(g,o,q,X*s,12.,5.6,3.664,32,BOIS_MIEL,BOIS)
        for w in (-1,1):
            t=q+Z*1.474*w-Y*.397
            o.poutre(t,t+Y*5.6+X*s*12.,.257,RIVE,BOIS)
        if i==4: break
        t=p+X*(14. if s==1 else -2.)-Z*1.9+Y*(h+5.6)
        terrasse(g,o,t,4.,7.464)
        for sign in (-1,1):
            a=t+Z*3.617*sign
            rambarde(g,o,a-X*1.879,a+X*1.879)
        a=t+X*s*1.879
        rambarde(g,o,a-Z*3.617,a+Z*3.617)
        lanterne(o,a+Y*1.19,.86,"ffda71")
    q=p+Y*28.
    terrasse(g,o,q+X*16.5-Z*5.1,9.,14.)
    terrasse(g,o,q+X*4.-Z*8.95,16.,6.3)
    for a,b in [((-3.9,-12.),(20.9,-12.)),((-3.9,-12.),(-3.9,-5.9)),
                ((-3.9,-5.9),(12.093,-5.9)),((12.093,-5.9),(12.093,-1.691)),
                ((12.1,1.789),(20.9,1.789)),((20.9,1.789),(20.9,-12.))]:
        rambarde(g,o,q+X*a[0]+Z*a[1],q+X*b[0]+Z*b[1])
    # Les pilotis soutiennent les paliers, sans fût au milieu des accès.
    for x,z in [(-3.62,-5.32),(-3.62,1.45),(15.62,1.441),(15.62,-5.36),
                (20.48,1.48),(20.48,-11.72),(-3.61,-11.72),(9.852,-11.72),(10.982,-6.11)]:
        a=p+X*x+Z*z
        h=22.112 if (x<0 and z>0) else 27.808
        o.fut(a-Y*.32,a+Y*h,.564,.341,"6e4932",TRONC,9)
        appui(g,a+Y*h*.5,(.823,h,.823))
        for i in range(5 if h>26 else 4): disque(o,a+Y*(5.6*i+.48),Y,.578-.042*i,.254,OR,LAITON,9)
    for i in range(4):
        for s in (-1,1):
            a=p+Y*(i*5.6+.58)+X*15.61-Z*5.37
            b=a-Z*6.376
            o.poutre(a+Y*(2.344+2.344*s),b+Y*(2.344-2.344*s),.193,BOIS_MIEL,BOIS)
    for s in (-1,1):
        fanion(o,q+X*(8.+s*11.792)-Z*11.82,X,VERT,4.478,1.974)
    for j in (0,1): jardin(g,o,q+X*(17.45 if j else 5.94)-Z*(10.74 if j else 7.203),-Z if not j else Z,j)
    # Sureau en fleurs. Le bouquet s'ouvre côté est, dégageant le nord-ouest.
    a=p+X*8.34+Z*7.962
    o.fut(a-Y*.354,a+Y*32.,2.538,.727,BOIS_OMBRE,TRONC,13)
    g.contact.fut(a-Y*.362,a+Y*32.,2.546,.786,"777777",BLOC,13)
    for j in range(17):
        angle=.164+(j*2.39)%2.813
        q=branche(o,a+Y*(18.5+j*.832),angle,6.382,.639,RIVE,g.r)
        houppier(o,q,5.647,4.514,["789a47","9ba844","87bc4b"][j%3],g.r,2)
        for k in range(11):
            v=radial(g.r.random()*tau)
            t=q+v*g.r.uniform(3.1,5.15)+Y*g.r.uniform(-1.657,2.978)
            for m in range(5):
                o.boule(t+radial(m*1.256)*.52,(.46,.323,.431),"ede4bf",PETALE,5,3)
    for j in range(28):
        t=a+radial(j*2.39)*g.r.uniform(2.1,4.824)
        buisson(o,t,g.r.uniform(1.13,2.412),g.r,"819b41",10,j%3==0)
    for i in (-1,1): lanterne(o,p+Z*1.711*i+Y*1.181,.952)


def main():
    mat=preparer()
    sol=plan.sol(plan.lire(plan.DOSSIER/"traces.json"))
    lots={}
    for nom,batis in [("galets",[lambda g:rive(g,False),lambda g:rive(g,True)]),
                       ("moulin",[moulin,hangar]),("colliers",[colliers]),("sureau",[observatoire])]:
        g=Decor(nom.capitalize(),sol)
        for bati in batis: bati(g)
        lots[nom]=g.finir(mat)
    livrer("Anse","zumfut",lots,(645.,2110.,17.),83.,("Contacts",))


if __name__=="__main__":
    main()
