"""De la trouée entre deux bannières à la rotonde du levant.

Les toiles suivent les cinquante emprises de la carte. Les véritables
ouvertures donnent dans les bains, la tente des repas et le pavillon du fond.
"""
import sys
from pathlib import Path
from math import cos, sin, tau, pi, atan2, ceil

sys.path.insert(0,str(Path(__file__).resolve().parent))
from zumfut_blender import (plan, preparer, livrer, point, Decor, anneau, radial,
    X,Y,Z,V,BOIS,TRONC,LAMPE,LAITON,BLOC,FER,CUIVRE,GRÈS,MOUSSE,LIMBE,PETALE,
    melange,buisson,limbe,houppier,lanterne,branche,GRAVURE,VITRE,ÉTOFFE,ÉMAIL,
    TERRE,FRUIT,appui,disque,arche,panier,couronne,paroi,bande,BOIS_OMBRE,
    BOIS_MIEL,RIVE,VERT,OR,BLEU,oeil)
from sylve_blender import rocher
from maillage import ROC, FEU, SILEX

SUD=point(2096,16,2920)
RIVE_EST=point(-890,17.4,1710)
NORD=point(2560,12.2,-2560)
BASE=point(-380,14.7,580)
BAINS=point(2107,16,2908)


def fanion(o,p,v,teinte,h=4.,w=1.228):
    u=Y.cross(v)
    o.fut(p-Y*.17,p+Y*h,.107,.079,BOIS_OMBRE,BOIS,8)
    o.fut(p+Y*h,p+Y*(h+.469),.179,.006,OR,LAITON,6)
    haut=p+Y*(h-.139)+v*.127
    o.poutre(haut-u*w*.621,haut+u*w*.621,.094,OR,LAITON)
    for i in range(10):
        a,b=i*.1,(i+1)*.1
        def lisiere(t):
            return haut+u*(t-.5)*w+v*(.176*sin(t*8.351))
        s,t=lisiere(a),lisiere(b)
        x=s-Y*(1.747+.477*abs(a-.5))
        y=t-Y*(1.747+.477*abs(b-.5))
        o.face([s,x,y,t],melange(teinte,.84+.212*sin(i*.81)),ÉTOFFE)
        o.face([x,y,y+Y*.093,x+Y*.093],OR,ÉTOFFE)
    q=haut-Y*1.407+v*.207
    for s in (-1,1):
        for i in [0,1]:
            a=q+Y*(.25*i+.05)
            limbe(o,a,u*s*w*.355+Y*(.413+i*.102),Y*.212-u*s*.059,OR,LAITON)
    o.poutre(q,q+Y*1.048,.038,OR,LAITON)


def tente(g,o,p,v,r,col,kind=""):
    """Bandeaux et coutures entre cercles. Les pans se replient au seuil."""
    ouverte=bool(kind)
    n=24 if ouverte else 16
    h=2.576 if ouverte else 1.77+r*.16
    a0=atan2(v.z,v.x)
    u=Y.cross(v)
    bord=melange(col,1.426)
    b=.756*r
    rayons=[(r+.09,-.1),(r,.19),(r*.939,h-.13),(r*1.046,h),(r*.795,h+b*.18),
            (r*.526,h+b*.38),(r*.219,h+b*.71),(.124,h+b)]
    o.fut(p,p+Y*(h+b+.16),.143,.092,BOIS_OMBRE,BOIS,10)
    o.boule(p+Y*(h+b+.16),(.155,.192,.155),OR,LAITON,8,4)
    if ouverte:
        appui(g,p+Y*1.91,(.256,3.98,.256))
    else:
        g.contact.fut(p-Y*.25,p+Y*h,r*.99,r*.934,"777777",BLOC,12)
    for i in range(n):
        a=a0+tau*i/n
        c=a0+tau*(i+1)/n
        x,y=radial(a),radial(c)
        ton=melange(col,(.97,.777,1.099,.92)[i%4])
        porte=i in (0,n-1)
        for j,((ra,ya),(rb,yb)) in enumerate(zip(rayons,rayons[1:])):
            if j<3 and porte: continue
            t=ton if j not in (0,2,6) else ("c59657" if j==2 else bord)
            o.face([p+x*ra+Y*ya,p+x*rb+Y*yb,p+y*rb+Y*yb,p+y*ra+Y*ya],t,ÉTOFFE)
            if j>2 and i%2==0:
                o.poutre(p+x*ra+Y*ya,p+x*rb+Y*yb,.032,melange(bord,1.396),ÉTOFFE)
        if not porte:
            if ouverte:
                paroi(g.contact,p,r*.974,a,c,-.15,h,"777777",BLOC)
            a1=p+x*r*1.047+Y*h
            a2=p+y*r*1.047+Y*h
            a3=a1.lerp(a2,.5)-Y*.342
            o.face([a1,a3,a2],bord,ÉTOFFE)
            o.face([a3,a1,a1+Y*.038,a3+Y*.038],OR,ÉTOFFE)
            o.poutre(p+x*r*1.009+Y*.23,p+x*r*.942+Y*h,.034,bord,ÉTOFFE)
        if i%4==2:
            q=p+x*(r+.542)
            o.poutre(p+x*r*1.041+Y*h,q+Y*.14,.028,"c4a878",ÉTOFFE)
            o.fut(q,q+Y*.27,.074,.044,BOIS_OMBRE,BOIS,6)
    w=sin(tau/n)*r
    for s in (-1,1):
        q=p+u*s*w+v*r*cos(tau/n)
        t=q+Y*h
        o.fut(q-Y*.13,t+Y*.123,.067,.065,BOIS_MIEL,BOIS,8)
        o.face([q-u*.12*s,q+Y*1.054+u*s*.15,t-u*s*w,t+u*s*.16],bord,ÉTOFFE)
        o.poutre(t,t-u*s*w,.157,OR,LAITON)
        if ouverte:
            appui(g,q+Y*1.26,(.16,2.52,.164),v)
            o.poutre(q+Y*1.41,q+v*.264+Y*1.41,.087,RIVE,BOIS)
            lanterne(o,q+v*.241+Y*1.43,.839,"ffac54")
    if not ouverte:
        q=p+v*r*.887
        o.face([q-u*w,q-u*w+Y*h,q+u*w+Y*h,q+u*w],"3d253d",ÉTOFFE)
        return
    if kind=="Bain": bains(g,o,p,v)
    elif kind=="Repas": banquet(g,o,p+u*.881,v,r)
    else:
        banquet(g,o,p-v*1.536,v,r)
        for s in [-1,1]:
            b=p+u*s*3.072
            o.bloc(b+Y*.239,(1.223,.413,3.022),"533446",ÉTOFFE,(u,Y,v))
            o.bloc(b-v+Y*.548,(1.031,.277,.493),"dfba6d",ÉTOFFE,(u,Y,v))
            appui(g,b+Y*.283,(1.249,.577,3.032),v)


def banquet(g,o,p,v,r):
    u=Y.cross(v)
    axe=(u,Y,v)
    w=1.122*r
    o.bloc(p+Y*.916,(w,.116,1.311),BOIS_MIEL,BOIS,axe)
    for s in (-1,1):
        o.bloc(p+u*s*(w*.5-.26)+Y*.418,(.177,.88,1.01),RIVE,BOIS,axe)
        q=p+v*s*.954
        o.bloc(q+Y*.451,(w,.124,.44),RIVE,BOIS,axe)
        for t in (-1,1):
            o.bloc(q+u*t*(w*.5-.29)+Y*.21,(.201,.421,.392),BOIS_OMBRE,BOIS,axe)
        appui(g,q+Y*.226,(w,.52,.437),v)
        for j in range(4):
            q=p+u*(j-1.5)*w*.213+v*s*.389+Y*.974
            disque(o,q+Y*.017,Y,.182,.039,"e7dfb0",ÉMAIL,12)
            o.fut(q+u*.222,q+u*.222+Y*.163,.056,.077,"b76c3e",TERRE,9)
    appui(g,p+Y*.453,(w,.976,1.291),v)
    panier(o,p+Y*.979,.299,g)


def bains(g,o,p,v):
    u=Y.cross(v)
    axe=(u,Y,v)
    for j in range(16):
        # Tapis courts et peaux longues aux bords déchiquetés.
        a=tau*j/16
        b=tau*(j+1)/16
        ton=["b5895b","855244","cdab7b","905f45"][j%4]
        bande(o,p,.093,3.932,.043,a,b,ton,ÉTOFFE)
        for k in range(17):
            t=a+(b-a)*g.r.random()
            q=p+radial(t)*g.r.uniform(1.7,3.79)+Y*.052
            o.face([q,q+radial(t)*.083+Y*.06,q+radial(t+.43)*.146],
                   melange(ton,g.r.uniform(.76,1.34)),ÉTOFFE)
    # Poêle devant le mât. La paroi de la cuve et ses anses restent à l'écart de l'entrée.
    q=p+v*.817+u*.446
    o.fut(q,q+Y*1.24,.479,.393,"493e40",FER,12)
    for h in (.18,.988,1.227): disque(o,q+Y*h,Y,.493,.068,"c37537",CUIVRE,14)
    o.bloc(q+v*.402+Y*.624,(.552,.691,.131),"ff7d24",LAMPE,axe)
    for i in range(5):
        d=q+v*.507+u*(i-2)*.103
        o.poutre(d+Y*.28,d+Y*.99,.044,"473944",FER)
    o.courbe([q+Y*1.19,q+Y*2.52,p+v*.39+Y*3.21,p+v*.39+Y*5.912],.124,"544347",FER,9)
    appui(g,q+Y*.642,(.947,1.345,.928),v)
    for i in range(10):
        a=q+v*.477+u*g.r.uniform(-.211,.211)+Y*.283
        o.fut(a,a+Y*g.r.uniform(.318,.641),.085,.009,"ffb43d",FEU,5)
    b=p-u*1.684-v*1.02
    eau=g.lot("VasqueBains")
    disque(eau,b+Y*.86,Y,1.412,.048,"8ccec6",ÉMAIL,32)
    for j in range(36):
        d=radial(tau*j/36)
        o.bloc(b+d*1.42+Y*.544,(.244,1.013,.126),melange(BOIS_MIEL,.894+.198*sin(j)),BOIS,(Y.cross(d),Y,d))
    for h in (.153,.78,1.04):
        anneau(o,b+Y*h,X,Z,1.48,.045,RIVE,FER,36)
    g.contact.fut(b,b+Y*1.042,1.47,1.47,"777777",BLOC,32)
    for i in range(4):
        q=p+u*(2.03+i*.285)+v*.27
        o.bloc(q+Y*.594,(.322,1.135,.725),RIVE,BOIS,axe)
        for j in range(3):
            o.bloc(q+Y*(1.217+j*.094),(.275,.091,.614),("ffdc9d","9c747a","f1d0a6")[j],ÉTOFFE,axe)
    appui(g,p+u*2.471+v*.27+Y*.597,(1.246,1.31,.735),v)
    lanterne(o,p-u*.74+Y*2.441,1.182)
    o.poutre(p-u*.74+Y*3.212,p-u*.74+Y*5.169,.043,RIVE,FER)


def feu(g,o,p,taille=1.):
    for i in range(16):
        v=radial(tau*i/16)
        rocher(o,p+v*.869*taille,.244*taille,.268*taille,"74645b",g.r,5)
        if i%4==0:
            o.fut(p-v*.642*taille+Y*.173,p+v*.63*taille+Y*.25,.144*taille,.162*taille,BOIS_OMBRE,TRONC,7)
        a=p+v*g.r.uniform(.071,.59)*taille+Y*.194
        o.fut(a,a+Y*g.r.uniform(.37,1.021)*taille,.23*taille,.009,"ff8634" if i%2 else "ffd962",FEU,6)
    g.contact.fut(p,p+Y*.659,1.07*taille,.844*taille,"777777",BLOC,14)
    for s in (-1,1):
        o.poutre(p+X*1.27*s,p+X*.772*s+Y*2.43,.106,RIVE,TRONC)
    o.poutre(p-X*1.16+Y*2.312,p+X*1.16+Y*2.312,.121,RIVE,TRONC)
    anneau(o,p+Y*1.535,X,Y,.429,.027,"40383a",FER,20)
    o.poutre(p+Y*1.966,p+Y*2.312,.031,"40383a",FER)
    o.boule(p+Y*1.26,(.476,.352,.476),"51484a",FER,12,6)
    disque(o,p+Y*1.543,Y,.399,.037,"c87e42",CUIVRE)


def rempart(g,o,p,v,rayon,haut,teinte,clairiere=False):
    """Les tronçons laissent libre la tangente de la piste du levant."""
    n=48
    a0=atan2(v.z,v.x)
    def base(i):
        d=radial(a0+tau*i/n)
        r=rayon
        if clairiere and d.x<-.15 and d.z<-.15:
            r-=2.497*sin(pi*max(0.,min(1.,(i-1)/11)))
        return p+d*r
    for i in range(1,n-1):
        a,b=base(i),base(i+1)
        u=(a-p).normalized()
        w=(b-p).normalized()
        t=(b-a).normalized()
        h=haut*(.71+.241*cos(3.43+i*.411)+g.r.uniform(-.17,.37))
        col=melange(teinte,g.r.uniform(.73,1.173))
        lignes=[]
        for j,(d,y) in enumerate(((0.,-2.2),(.296,h*.31),(.657,h*.86),(1.39,h))):
            q=a+u*d+Y*y
            r=b+w*d+Y*y
            lignes.append((q,r))
            if j:
                x,z=lignes[-2]
                o.face([x,z,r,q],melange(col,.7+.134*j),ROC)
        o.face([q,r,r+w*2.9,q+u*2.9],melange("829353",g.r.uniform(.72,1.137)),MOUSSE)
        for x,d in [(a,u),(b,w)]:
            for (r0,r1),(t0,t1) in zip(lignes,lignes[1:]):
                q0=r0 if d==u else r1
                q1=t0 if d==u else t1
                o.face([q0,q1,q1+d*2.97,q0+d*2.97],melange(col,.879),ROC)
        o.face([a+u*3.1-Y*2.4,b+w*3.1-Y*2.4,r+w*2.9,q+u*2.9],col,ROC)
        appui(g,(a+b)*.5+(u+w)*.743+Y*(h*.5-1.026),((b-a).length+.195,h+2.,2.941),(u+w).normalized())
        for j in range(5):
            q=a.lerp(b,g.r.random())+u*g.r.uniform(1.43,3.98)+Y*h
            buisson(o,q,g.r.uniform(.46,1.31),g.r,"769339",7)
        if i%3==0:
            rocher(o,a+u*1.644+Y*h,1.91,g.r.uniform(.74,1.88),col,g.r,7)
        if i%2==1:
            a+=u*.33+Y*(h*.736)
            for k in range(11):
                c=a+t*.19*sin(k+i)-Y*.342-u*.059
                o.poutre(a,c,.052,"547039",LIMBE)
                limbe(o,a,t*.412*(-1)**k-Y*.459-u*.09,t*.171,"74953b")
                a=c


def derriere(g,o,centre,rayon,hauteur):
    """Pierres de soutènement sous la clôture du promontoire, vers la rivière."""
    for k in range(23):
        x=(k-11)*3.736
        p=centre+X*x-Z*(rayon+.052*(11-abs(k-11))**2)
        q=g.sol(p.x,p.z)
        h=max(hauteur,p.y-q.y+1.)
        o.bloc(p-Y*h*.46,(3.814,h+1.4,4.158),"796454",ROC)
        o.bloc(p+Y*.29,(3.826,.509,4.42),"7e8d4a",MOUSSE)
        appui(g,p-Y*h*.473,(3.814,h+1.13,4.17))
        rocher(o,p-Z*1.0-Y*1.003,2.14,1.97,"716459",g.r)
        for j in range(4): buisson(o,p+Y*.565+X*(j-.5)*.732,.692,g.r,"719e4c",7)


def palissade(g,o,p,r,a,b,col):
    n=ceil((b-a)*r/.548)
    for i in range(n):
        angle=a+(b-a)*i/n
        v=radial(angle)
        d=radial(angle+(b-a)/n)
        q=p+v*r
        h=2.24+.177*sin(i*2.37)
        ton=melange(col,.9+.14*sin(i*.499))
        o.fut(q-Y*.41,q+Y*h,.288,.259,ton,TRONC,6)
        o.fut(q+Y*h,q+Y*(h+.637),.266,.018,BOIS_MIEL,BOIS,6)
        if not i%9:
            nb=min(9,n-i)
            w=radial(a+(b-a)*(i+nb)/n)
            x=p+w*r
            for y in (.481,1.995):
                o.poutre(q+v*.296+Y*y,x+w*.296+Y*y,.166,BOIS_OMBRE,BOIS)
        g.contact.face([q-Y*1.55,q+Y*(h+.52),p+d*r+Y*(h+.52),p+d*r-Y*1.55],"777777",BLOC)


def interieur(g,p,numero):
    o=g.lot(["ToilesPourpres","TentesRive","TaillisNord"][numero])
    for i,(motif,x,z,w,t,a) in enumerate(plan.lire(plan.MONDE/"zumfut.json")["batiments"]):
        q=point(x,p.y,z)
        if motif!="tente" or (q-p).length>47: continue
        v=(p-q).normalized()
        role=""
        if q==BAINS: role="Bain"
        if x==2099 and z==2903: role="Repas"
        if x==2114 and z==2920: role="Fond"
        ton=["421c44","475e70","9b6447"][numero]
        couleur=melange(ton,g.r.uniform(.774,1.26))
        tente(g,o,q,v,w*.5,couleur,role)
    distance=6.273 if numero==0 else 8.64
    feu(g,o,p+(Z if numero==0 else X)*distance,.862 if numero==0 else 1.262)
    for i in range(5):
        d=radial(i*2.39)
        q=p+(Z if numero==0 else X)*distance+d*2.382
        axe=(Y.cross(d),Y,d)
        o.bloc(q+Y*.256,(1.913,.487,.524),BOIS_MIEL,BOIS,axe)
        appui(g,q+Y*.256,(1.913,.487,.524),d)
    if numero==0:
        fanion(o,p+X*7.6-Z*3.28,-X,"302031",6.91,2.1)
        for s in [-1,1]:
            q=point(2060,16,2920+s*3.15)
            fanion(o,q,-X,"1c1524",5.,1.31)
            appui(g,q+Y*2.02,(.224,4.23,.223))
            for j in range(6):
                a=q+X*((6.73+j*1.204) if s<0 else (4.08+j*1.38))+Z*s*.663
                a.y=16.
                h=4.172+.88*cos(j*.68+s)
                o.taille_douce(a+Y*(h*.38),(1.54,h*1.34,2.43),"776758",ROC,coupe=.19)
                o.bloc(a+Y*(h*1.057),(1.57,.196,2.52),"788743",MOUSSE)
                appui(g,a+Y*(h*.38),(1.547,h*1.34,2.427))
                for k in range(8):
                    buisson(o,a+Y*(h*1.079)+X*g.r.uniform(-.71,.71)+Z*g.r.uniform(-1.16,1.16),.539,g.r,"819b4c",6)
            if s==1:
                for j in range(4):
                    a=q+Z*2.79+X*(.77+j*1.433)
                    rocher(o,a,2.63,4.38+1.934*cos(j*2.742),"776754",g.r)
                    appui(g,a+Y*1.61,(3.518,4.273,3.01))
        rempart(g,o,p,-X,24.8,8.48,"827461",True)
        for k in range(40):
            a=k*tau/40
            v=radial(a)
            if v.x<-.94 or (v.x<-.1 and v.z<-.16): continue
            q=p+v*g.r.uniform(26.,29.6)
            rocher(o,q,g.r.uniform(2.559,5.46),g.r.uniform(5.62,10.48),"787255",g.r,8)
            q=p+v*23.63
            for i in range(6):
                buisson(o,q+v.cross(Y)*g.r.uniform(-1.765,1.764),g.r.uniform(.324,1.511),g.r,"6b8637",7,i==0)
            q=p+v*30.4
            if k%2==0:
                o.fut(q-Y*.27,q+Y*14.864,.683,.405,RIVE,TRONC,8)
                appui(g,q+Y*6.51,(1.196,13.43,1.196))
                for j in range(5):
                    d=branche(o,q+Y*(8.23+j*1.421),j*2.39,5.613,.344,RIVE,g.r)
                    houppier(o,d,5.16,4.76,"779745" if j%2==0 else "97a73b",g.r,1)
        for s in (-1,1):
            q=point(2060.,16.,2920.+s*3.15)
            for k in range(18):
                a=q+Z*s*g.r.uniform(.304,1.659)-X*g.r.uniform(.276,2.38)
                buisson(o,a,g.r.uniform(.61,1.293),g.r,"638338",7,k%7==0)
            for i in range(3):
                q=point(2081.+i*9.,16,2920.+s*4.68)
                o.fut(q-Y*.136,q+Y*1.04,.102,.084,RIVE,BOIS,8)
                lanterne(o,q+Y*1.04,.881,"ffcc78")
                appui(g,q+Y*.712,(.242,1.563,.242))
        for x,z in [(2086.,2933.),(2105.,2925.),(2085.,2907.),(2092.,2912.)]:
            q=point(x,16,z)
            o.bloc(q+Y*.439,(1.152,.874,1.054),"ab7046",BOIS)
            for s in [-1,1]:
                o.poutre(q-X*.522+Y*.823-Z*s*.541,q+X*.522-Z*s*.541,.082,RIVE,BOIS)
            panier(o,q+Y*.88,.467,g)
            appui(g,q+Y*.477,(1.165,.966,1.068))
    elif numero==1:
        for i in (0,1):
            a,b=(0.,pi*.5-.083) if i==0 else (pi*.5+.083,pi)
            palissade(g,o,p,46.8,a,b,"935130")
        for s in (-1,1):
            # Les parties droites rejoignent la falaise du fond.
            q=p+X*46.611*s
            for j in range(71):
                t=q-Z*j*.58
                o.fut(t-Y*.34,t+Y*2.54,.313,.28,"865939",TRONC,7)
                o.fut(t+Y*2.54,t+Y*2.974,.28,.012,"b4874e",BOIS,7)
            appui(g,q-Z*20.55+Y*1.24,(.559,3.12,41.14))
            fanion(o,p+Z*46.6+X*3.8*s,Z,"324458",4.92)
        derriere(g,o,p,41.,6.055)
        arche(g,o,p+Z*46.75,Z,6.097,4.269,BLEU)
    else:
        for i in range(13):
            v=radial(tau*i/13)
            if v.z>.56 and v.x<0: continue
            q=p+v*20.5
            fanion(o,q,-v,"84432c",4.356,1.236)
            appui(g,q+Y*1.963,(.237,4.138,.231))
            for s in (1,-1): panier(o,q+v.cross(Y)*s*.91,.482,g)


def promontoire(g):
    o=g.lot("Promontoire")
    a=atan2(45.,37.)
    v=radial(a)
    palissade(g,o,BASE,38.5,a+.095,a+tau-.095,"695233")
    arche(g,o,BASE+v*38.54,v,5.91,4.28,"607138")
    for j in range(7):
        d=radial(j*tau/7-.456)
        if d.dot(v)>.83: continue
        q=BASE+d*23.93
        # Une couverture de branches et des réserves dans la cour de la crête.
        axe=(Y.cross(d),Y,d)
        for k in (-1,1):
            for s in (-1,1):
                p=q+axe[0]*2.74*k+d*1.769*s
                o.fut(p,p+Y*3.89,.152,.106,BOIS_OMBRE,TRONC,8)
                appui(g,p+Y*1.91,(.272,3.87,.271))
        for i in range(12):
            p=q+axe[0]*(i-5.5)*.53+Y*3.831
            o.bloc(p,(.536,.186,4.69),melange("647848",g.r.uniform(.74,1.34)),BOIS,axe)
            buisson(o,p+Y*.119,.82,g.r,"748f3e",8)
        for i in range(4):
            p=q+axe[0]*(i-1.5)*1.31+d*.513
            o.bloc(p+Y*.511,(1.187,1.071,1.255),BOIS_MIEL,BOIS,axe)
            for k in (-1,1):
                o.poutre(p-d*.661+axe[0]*.558*k,p-d*.661-axe[0]*.558*k+Y*1.027,.073,RIVE,BOIS)
            appui(g,p+Y*.511,(1.187,1.071,1.255),d)
    fanion(o,BASE-X*4.05,v,"426237",8.612,2.1)
    feu(g,o,BASE-Z*7.22)


def main():
    mat=preparer()
    h=plan.sol(plan.lire(plan.DOSSIER/"traces.json"))
    lots={}
    for i,(p,nom) in enumerate([(SUD,"camp_sud"),(RIVE_EST,"camp_rive"),(NORD,"camp_nord")]):
        g=Decor(nom.capitalize(),h)
        interieur(g,p,i)
        if i==1: promontoire(g)
        lots[nom]=g.finir(mat)
    livrer("Camps003","zumfut",lots,(2096,-2920,17),51.,("Contacts",))


if __name__=="__main__":
    main()
