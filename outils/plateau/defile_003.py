"""Du lac aux deux versants. La faille garde l'axe de la V1 ouvert."""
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

import numpy as np


def bande_roche(g,o,avant,apres,tons,contact=True):
    """Le profil sert à la fois au front dessiné et au contact."""
    for k,ton in enumerate(tons):
        pts=[avant[k],apres[k],apres[k+1],avant[k+1]]
        for j in (1,2):
            q=[pts[0],pts[j],pts[j+1]]
            if contact:
                g.contact.face(q,"777777",BLOC)
            o.face(q,melange(ton,g.r.uniform(.882,1.103)),ROC)


def chaine(g):
    r=g.r
    gris=["504c48","736854","827460","afa380","a49570",
          "827a65","635946","4b4746"]
    # Faille ponctuelle à X = -2090. Les deux lèvres entrent dans le défilé.
    for s,fin in ((1,4919),(-1,-4919)):
        x0=-2090+16*s
        n=ceil(abs(fin-x0)/16)
        for i in range(n+1):
            if i%16==0: o=g.lot("Crete%s%03d"%("Est" if s>0 else "Ouest",i))
            x=x0+(fin-x0)*i/n
            z=(2.7*sin(x*.016)+3.6*sin(x*.092))*min(i/4,1.)
            p=g.sol(x,z)
            pente=sin(.0037*x+1.9)+.55*cos(x*.016)
            h=min(r.uniform(91.,99.),p.y+23.+5.71*pente+r.uniform(-4.9,5.6))
            affaissement=max(0.,(abs(x)-4820.)/99.)
            h+=(22.-h)*affaissement
            w=r.uniform(10.73,15.46)
            axe=point(-.71 if i==0 else r.uniform(-.135,.19),0,1)
            # Les faces plongent sous le relief, même si la pente change entre
            # deux échantillons. Les arêtes des extrémités rejoignent le parapet.
            q=point(x,h,z)+axe*r.uniform(-3.,3.)
            pts=[]
            for j,(a,b) in enumerate([(-1.,0),(-.86,.19),(-.76,.55),(-.4,.84),(.0,1),
                                      (.23,.93),(.67,.61),(.796,.287),(1.,0)]):
                v=point(x,p.y-17,z).lerp(q,b)+axe*(a*w)
                if i not in (0,n) and j not in (0,8): v+=X*r.uniform(-2.836,2.638)
                pts.append(v)
            if i: bande_roche(g,o,precedent,pts,gris)
            if i==0 or i==n:
                o.face(pts,"827560",ROC)
                g.contact.face(pts,"777777",BLOC)
            if i not in (0,n) and i%3==0:
                rocher(o,q-Y*2.7,r.uniform(4.6,8.4),min(99.5-h+2.7,r.uniform(3.478,7.452)),"827e68",r,6)
            precedent=pts


def levres(g):
    r=g.r
    axe=plan.lire(plan.MONDE/"zumfut.json")["axe"]
    # Ordonner les échantillons sud-nord. On conserve les sinuosités dès
    # l'entrée et on écarte les parois d'au moins 50 m au rayon des sources.
    xz=np.array([(z,x) for x,z in axe if -640<z<526][::-1])
    assert np.all(np.diff(xz[:,0])>0)
    for s in (-1,1):
        for i,z in enumerate(range(430,-576,-5)):
            if i%28==0: o=g.lot("Pli%s%03d"%("Est" if s>0 else "Ouest",i))
            x=float(np.interp(z,xz[:,0],xz[:,1]))
            delta=max(.03,min(1.,(430-z)/122.,(575+z)/114.))
            w=11.823+3.377*sin(.046*z)+2.32*cos(.013*z+s)+r.uniform(-1.3,1.54)
            # Raccord arrondi avant et après le bassin.
            d=abs(z+170.)
            if d<70:
                w=max(w,(-2040.-x)*s+sqrt(max(0.,1.-(d/70.)**2))*53.)
            if z in (-5,0,5): w=10.4
            x+=s*w
            v=X*s
            p=g.sol(x,z)
            q=g.sol(x+s*15.,z)
            h=p.y+delta*(31.5+5.23*sin(z*.039+s)+9.01*cos(z*.016)+r.uniform(-4.,5.174))
            h=min(95.6,max(h,q.y+4.*delta))
            dz=h-p.y
            pts=[p+v*.63-Y*9.39,p+v*r.uniform(-.65,.3)+Y*(dz*.097),
                 p+v*(-.52)+Y*(dz*.31),p+v*1.832+Y*(dz*.369),
                 p+v*1.163+Y*(dz*.592),p+v*3.381+Y*(dz*.641),
                 p+v*2.623+Y*(dz*.93),p+v*4.29+Y*dz,p+v*9.08+Y*(dz*.968),
                 p+v*15.465+Y*(dz*.717),q+v*6.415-Y*13.]
            if i:
                bande_roche(g,o,precedent,pts,["6b5648","9b805b","968457","88644d","98885c",
                                              "ae885c","c3ae79","929354","797459","735644"])
            if i in (0,201):
                o.face(pts,"796748",ROC)
                g.contact.face(pts,"777777",BLOC)
            if delta>.6:
                bloc=r.uniform(.5,1.53)
                if i%2:
                    rocher(o,p-v*.546,bloc,bloc*1.45,"876d54",r,7)
                if i%3==2:
                    a=p-v*.15
                    # Dalles moins claires au pied, grès clair et plantes en hauteur.
                    k=r.uniform(.262,.84)
                    o.fut(a-Y*2.,a+Y*(dz*k),1.914,.966,"887458",ROC,6,nuance=.112)
                    g.contact.fut(a-Y*2.,a+Y*(dz*k),1.91,.96,"777777",BLOC,6)
                if d<93 or i%5==1:
                    b=pts[3] if i%3 else pts[5]
                    rocher(o,b-Y*.241,2.07,.72,"676d35",r,7)
                    for j in range(3):
                        buisson(o,b+Z*(j-1)*.92,.963,r,"879b35",7,True)
                    liane(o,b-v*1.632,-v,r.randint(8,21),r)
                if d<79 and i%3==1:
                    buisson(o,p-v*1.7,1.89,r,"6b8639",14,True)
                if i%7 in (1,2,4,5):
                    a=p-v*r.uniform(.491,1.384)
                    rocher(o,a,r.uniform(1.08,1.678),r.uniform(1.66,4.582),"7d6554",r,8)
                    for j in range(6):
                        b=a+Z*r.uniform(-2.427,2.565)-v*r.uniform(.612,1.727)
                        q=g.sol(b.x,b.z)
                        rocher(o,q,r.uniform(.36,1.142),r.uniform(.489,1.162),"906f52",r,7)
                        if j%2==0: buisson(o,q+Y*.406,.761,r,"76893e",7,True)
            precedent=pts


def rayon(g,o,p,v,w,h):
    u=Y.cross(v)
    q=p+Y*h+v*(h*.378)
    o.face([p-u*w,p+u*w,q+u*.36*w,q-u*.36*w],"ffe6a4",BLOC,
           uv=[(0.,0.),(1.,0.),(1.,1.),(0.,1.)])


def filet(o,p,q,w,secondes,depart=0.,u=X,n=17):
    # Les UV suivent le temps de vol, avec une accélération constante.
    for i in range(n+1):
        t=i/n
        b=p.lerp(q,t)+Y*((p.y-q.y)*t*(1.-t))
        b+=u*.041*sin(2.84*b.z+p.x)
        largeur=w*(1.-t*.183+.079*sin(8.*t+p.x))
        a,c=b-u*largeur,b+u*largeur
        moment=depart+secondes*t
        if i:
            o.face([d,e,c,a],"b0e8e4",LIMBE,
                   uv=[(0.,ancien),(1.,ancien),(1.,moment),(0.,moment)])
        ancien=moment
        d,e=a,c


def source(g,o,j,x,z,r):
    p=point(x,29.6,z)
    a=g.lot("VasqueDesSources%d"%j)
    eau=g.lot("Chute003Source%d"%j)
    mousse=g.lot("Ecume003Source%d"%j)
    veines=g.lot("VoilesSource%d"%j)
    n=27
    h=p+Y*.414
    direction=radial(2.51 if j==0 else j*1.629+.48)
    b=h+direction*(r-.41)
    for i in range(n+1):
        u=radial(i*tau/n)
        q=h+u*r*(1.+.093*cos(i*tau/n*3.)+.043*sin(i*tau/n*7.))
        if i:
            a.face([h,q,t],"6da07d",LIMBE)
            o.face([q-Y*.222,t-Y*.222,t-Y*.694,q-Y*.694],"5a6554",ROC)
        if i<n:
            rr=g.r.uniform(.612,1.026)
            rocher(o,q-Y*.446,rr,rr*1.135,g.r.choice(["6d7360","7d755f","888563"]),g.r,8)
            if i%2: buisson(o,q+u*.402-Y*.101,g.r.uniform(.693,1.126),g.r,"578334",7,i%3==1)
            if i%3==2: liane(o,q+Y*.316-u*.54,-u,2,g.r)
        t=q
    # Le sol depuis la berge reste praticable hors de la margelle.
    g.contact.fut(p-Y*.27,h+Y*.114,r+.39,r+.15,"777777",BLOC,24)
    rocher(o,b-Y*.524,2.068,2.149,"64644d",g.r,9)
    appui(g,b+Y*.586,(2.75,2.03,2.65),direction)
    buisson(o,b+direction*.29+Y*1.533,1.58,g.r,"96ae3f",11,True)
    base=b-direction*.832+Y*1.451
    for i in range(6):
        u=Y.cross(direction)
        depart=base+u*((i-2.5)*.177)
        fin=depart-Y*1.503-direction*g.r.uniform(1.364,1.77)
        filet(eau,depart,fin,g.r.uniform(.075,.141),.554,u=u,n=9)
        mousse.boule(fin+Y*.118,(.38,.149,.271),"8dc4c4",LIMBE,6,3)
    rayon(g,veines,p,direction,5.387,21.749)
    for i in range(45):
        v=radial(g.r.uniform(0.,tau))
        t=h-Y*.356+v*(r+g.r.uniform(1.,3.4))
        buisson(o,t,g.r.uniform(.381,1.1),g.r,g.r.choice(["80a840","597f3a","8c9f49"]),7,i%4==0)


def cuvette(g):
    o=g.lot("Margelles")
    for j,(x,z,r) in enumerate([(-2065.,-165.,5.321),(-2016.,-170.,6.083),
                              (-2035.,-204.,4.745),(-2072.,-149.,3.086),(-2017.,-144.,4.279)]):
        source(g,o,j,x,z,r)
    for j,(x,z) in enumerate([(-2076.,-159.),(-2011.,-189.),(-2049.,-214.),(-2008.,-152.),
                              (-2068.,-144.),(-2068.,-154.),(-2032.,-130.)]):
        p=g.sol(x,z)
        o.fut(p-Y*.39,p+Y*6.12,.477,.134,"625035",TRONC,8)
        appui(g,p+Y*2.738,(.714,6.,.714))
        for i in range(8):
            q=branche(o,p+Y*(2.84+i*.432),i*2.39+j,2.516,.183,RIVE,g.r)
            houppier(o,q,2.816,1.874,"87ac37" if i%2 else "acb839",g.r,1)
            if i%2: liane(o,q+Z*2.11,Z,16,g.r)
        for i in range(13):
            buisson(o,p+radial(i*2.39)*2.,.84,g.r,"639335",7,i%2==1)

def miroir(g):
    # Suivre seulement les triangles de la retenue. La nappe ne doit
    # rencontrer ni le lac à +1,68 m ni un creux sec derrière la digue.
    a=g.lot("VasqueHaute")
    vus=set()
    a_faire=[(-3080,480)]
    while a_faire:
        x,z=a_faire.pop()
        if (x,z) in vus or z>530: continue
        vus.add((x,z))
        if g.sol(x,z).y>=19.68: continue
        assert -3170<x< -2940 and 160<z<=530,(x,z)
        for u,w in [(0,10),(0,-10),(10,0),(-10,0),(10,-10),(-10,10)]:
            a_faire.append((x+u,z+w))
    for x,z in vus:
        if z>=530: continue
        p=point(x,19.68,z)
        if any((x+u,z+v) in vus and g.sol(x+u,z+v).y<19.68 for u in (0,10) for v in (0,10)):
            a.face([p,p+Z*10.,p+(X+Z)*10.,p+X*10.],"508884",LIMBE)


def embruns(g):
    r=g.r
    o=g.lot("BecDeLaChute")
    mousse=g.lot("Ecume003Lac")
    eau=g.lot("Chute003Lac")
    air=g.lot("VoilesDuLac")
    miroir(g)
    # Trois rideaux dans des plans distincts. La hauteur de la retenue
    # impose la durée de chute. On varie la vitesse horizontale à la lèvre.
    # Un noyau relié sous les lames plus légères du bord.
    for j in range(27):
        t=j/26.
        h=19.675-t*t*18.36
        z=529.945+t*10.446
        w=9.79-2.283*t+.671*sin(9.*t)
        a,b=point(-3080.-w,h,z),point(-3080.+w,h,z)
        if j: eau.face([lo,hi,b,a],"aee9ff",LIMBE,
                       uv=[(0.,(j-1)*.074),(1.,(j-1)*.074),(1.,j*.074),(0.,j*.074)])
        lo,hi=a,b
    for i in range(66):
        x=-3080.+(i-32.5)*.298
        base=point(x,19.678,529.91)
        delta=12.8+1.66*sin(x*1.71)+r.uniform(-1.41,1.63)
        fin=point(x+.988*cos(x*.926),1.43,529.91+delta)
        temps=sqrt(2.*(base.y-fin.y)/9.81)
        w=r.uniform(.164,.35)
        filet(eau,base,fin,w,temps,n=26)
        if i%3==0:
            b=fin+Z*r.uniform(1.38,4.35)
            filet(eau,base+Y*.037,b,w*.34,temps,n=22)
        for j in range(3):
            q=fin+X*r.uniform(-.234,.23)+Y*r.uniform(.213,.782)+Z*r.uniform(-.27,1.48)
            mousse.boule(q,(r.uniform(.58,1.37),r.uniform(.29,.782),r.uniform(.61,1.784)),
                         "819da1",LIMBE,7,3)
        if i%3==1:
            rayon(g,air,fin+Z,radial(i*2.39),3.49,r.uniform(3.017,6.118))
    # Les assises s'enfoncent dans le talus, sous les filets et sur les côtés.
    for i in range(-14,15):
        s=-1 if i<0 else 1
        x=-3080+i*3.263
        j=abs(i)
        d=1.054*min(10,j-2)+r.uniform(-1.,1.)
        p=point(x,.7,533.514+d)
        h=17.462+r.uniform(-.85,.739) if j<=3 else r.uniform(20.,27.643)+3.6*sin(i*.88)
        couleur=r.choice(["685e56","706658","76634e","67655d"])
        o.fut(p-Y*6.166,p+Y*h,r.uniform(4.5,6.2),3.07,couleur,ROC,7,nuance=.14)
        g.contact.fut(p-Y*6.166,p+Y*h,4.887,3.012,"777777",BLOC,7)
        if j>3:
            rocher(o,p+Y*h,3.179,1.324,"637839",r,8)
            for k in range(4):
                t=p+Y*h+radial(k*2.482)*1.8
                buisson(o,t,2.4,r,"83a13c",10,k%2==1)
            for k in range(6):
                a=p+Y*(h+.564)+Z*2.871+X*r.uniform(-1.87,1.87)
                liane(o,a,Z,r.randint(10,31),r)
        for k in range(r.randint(1,5)):
            t=r.uniform(.09,.84)
            q=p+Y*h*t+Z*(3.951-1.11*t)+X*r.uniform(-1.106,1.66)
            rocher(o,q,r.uniform(1.34,2.4),r.uniform(1.,2.08),"5e7444" if k%2 else "756c60",r,7)
            if j>3:
                buisson(o,q+Y*.685,1.479,r,"73963c",9,k==1)
                if k%2: liane(o,q+Z*1.713,Z,14,r)
    for k in range(38):
        s=1 if k%2==0 else -1
        x=-3080+s*r.uniform(11.053,28.685)
        p=g.sol(x,r.uniform(546.,557.))
        taille=r.uniform(.429,2.05)
        rocher(o,p,taille,taille*1.263,"82755f",r,8)
        if taille>1.3:
            appui(g,p+Y*taille*.5,(taille*1.246,taille*1.36,taille*1.184))
            buisson(o,p+Y*taille,taille*.98,r,"548444",10,k%2==0)
    for i in range(26):
        z=r.uniform(216.,488.)
        x=-3055.+(-1 if i%2 else 1)*sqrt(max(0.,1.-((z-323.)/117.)**2))*89.
        if z>430.: x=-3080.+(-1 if i%2 else 1)*16.
        p=g.sol(x,z)
        rocher(o,p,3.715,1.74,"617045",r)
        for j in range(7):
            buisson(o,p+Y*1.56+radial(j*2.39)*2.,2.759,r,"61864f",6,j==1)


def main():
    mat=preparer()
    sol=plan.sol(plan.lire(plan.DOSSIER/"traces.json"))
    lots={}
    for nom,batis in [("arete",[chaine]),("passe",[levres]),("cuvette_verte",[cuvette]),("voile",[embruns])]:
        g=Decor(nom.capitalize(),sol)
        for bati in batis: bati(g)
        lots[nom]=g.finir(mat)
    livrer("Defile","zumfut",lots,(-2040,170,32.),204.,("Contacts",))


if __name__=="__main__":
    main()
