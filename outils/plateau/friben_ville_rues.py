"""Une façade à la fois, tournée vers l'extérieur de la paroi intérieure."""
# ruff: noqa: F403,F405
from friben_ville_atelier import *
from karluin_rue import vantail


def commerce(g,k):
    nom="EchoppeFriben"+str(k)
    o=g.lot(BOUTIQUES,nom,modele=True)
    d=g.lot(ORNEMENTS,"Proche"+nom,modele=True)
    l=1.247+.117*(k%4)
    h=2.052+.143*(k%3)
    ton=(INDIGO,GRENAT,CHENE,"586a42",PETROLE,MIEL,PRUNE,SCHISTE,MERISIER,VELOURS,BRAISE,MENTHE)[k]
    p=P(0.,0.,.031)
    vantail(o,p,X,l,h,ton,OR if k%3 else GRIS,7,k%4==0)
    for s in (-1,1):
        a=p+X*(l*.5+.114)*s+Y*h*.5
        o.bloc(a,(.174,h,.293),CALCAIRE if k%2 else CHENE,GRÈS if k%2 else BOIS)
        for t in (.167,h-.189):
            o.bloc(a+Y*(t-h*.5),(.244,.232,.341),PALE,GRÈS)
            disque(d,a+Y*(t-h*.5)+Z*.179,Z,.054,.043,OR,LAITON,6)
    if k%3<2:
        t=p+Y*h
        cintre(o,t,X,Z,l*.5+.08,.554,.136,.284,TENDRE,ROC,9)
        for i in range(9):
            def arc(j):
                return t+Z*.113+X*(l*.5+.103)*cos(pi*j/9)+Y*.572*sin(pi*j/9)
            o.face([t+Z*.112,arc(i),arc(i+1)],AMB if k%2 else FER_FONCE,LAMPE if k%2 else FER)
            d.poutre(t+Z*.149,arc(i)+Z*.032,.036,BRONZE,LAITON)
    else:
        o.bloc(p+Y*(h+.13),(l+.581,.276,.422),MIEL,BOIS)
        o.bloc(p+Y*(h+.344),(l+.751,.159,.58),CHENE,BOIS)
    if k in (0,1,3,4,8):
        t=p+Z*.096+Y*1.521
        o.bloc(t,(l*.584,.401,.048),AMB,LAMPE)
        cadre(o,t+Z*.023,X,l*.578,.409,CHENE,BOIS,.057,.058)
        for j in range(-2,3):
            d.bloc(t+Z*.056+X*l*j*.11,(.029,.412,.043),BRONZE,LAITON)
    t=p+X*(l*.5+.574)+Y*2.013+Z*.073
    disque(o,t,Z,.314,.161,ton,ÉMAIL,12)
    disque(o,t+Z*.089,Z,.287,.044,BRONZE,LAITON,12)
    disque(o,t+Z*.119,Z,.247,.037,SOMBRE,BOIS,12)
    if k<7:
        # Gobelet, pain et louches signalent les maisons de bouche.
        a=t+Z*.159
        if k%3==0:
            o.bloc(a,(.199,.263,.077),TUF,BOIS)
            anneau(d,a+X*.106,X,Y,.083,.022,AMB,LAITON,9)
        elif k%3==1:
            d.boule(a,(.194,.087,.063),MIEL,BOIS,8,4)
            for s in (-1,0,1):
                d.bloc(a+Z*.058+X*.057*s+Y*.037,(.019,.087,.026),CREME,BOIS)
        else:
            for s in (-1,1):
                disque(o,a+X*.093*s+Y*.047,Z,.063,.078,OR,LAITON,7)
                o.poutre(a+X*.093*s,a+X*.093*s-Y*.143,.035,OR,LAITON)
    else:
        chevron(o,t+Z*.153,X,Y,.156,.188,OR)
        chevron(o,t+Z*.187,X,Y,.097,.122,CIEL)
    g.ajouter(BOUTIQUES,o)
    g.ajouter(ORNEMENTS,d)
    return nom


def enseignes(g):
    noms=[commerce(g,k) for k in range(12)]
    compte=bouche=0
    for j in range(2,13):
        y=niveau(j)
        m=Lot(g,"metiers"+str((j-2)//3),"Seuils"+str(j))
        o=m.o
        vides=list(galerie(j))
        if j==12:
            vides.append((98.,160.))
        for a,b in creux(0.,360.,vides):
            cloison(m,9.288,a,b,y,y+(4.826 if j==12 else 3.809),TEINTES[j%7],.216,5.)
            for h,e,col in ((.167,.229,SCHISTE),(2.997,.193,MERISIER)):
                pts=anneaux(9.424,a,b,ceil((b-a)/6.),y+h)
                for q,t in zip(pts,pts[1:]):
                    o.poutre(q,t,e,col,GRÈS,.141)
        for k in range(12):
            a=(k+.5)*30.+m.r.uniform(-3.741,3.719)
            if any(u-10.513<a<v+10.513 for u,v in vides): continue
            t=radians(a-90.)
            p=rayon(9.411,a,y)
            repas=compte%5<3
            f=(j*3+k*5)%7 if repas else 7+(j*2+k*3)%5
            g.pose(BOUTIQUES,noms[f],p,t)
            g.pose(ORNEMENTS,"Proche"+noms[f],p,t,1.,37)
            compte+=1
            bouche+=repas
            if (k+j)%5==1:
                g.eclairer(p+Y*1.873+direction(a)*.507,"ffc17c",4.494,1.121,.017)
        for k in range(6):
            a=k*60.+6.789
            if j==12 and 95.<a<162.:continue
            u=Y.cross(direction(a))
            q=rayon(11.163 if j==12 else 13.602,a,y+2.821)
            if j==12:
                # Appliques en dessous des bords de trémie, hors seuils.
                if a<5. or 60.<a<90. or 205.<a<229. or 333.<a<353.: continue
                q=rayon(9.476,a,y+2.867)
                if any(b-1.<a<c+1. for b,c in vides):continue
                m.feu(q,u,.833,1.364)
            else:
                o.poutre(q,q+Y*.987,.049,MERISIER,BOIS)
                lanterne(o,q,-u,.781,AMB,FER_FONCE)
                if k%2==0:
                    g.eclairer(q-Y*.173,FEUX[1],6.872,1.317,.026)
        # Les linteaux guident aussi quand la lumière du jour vient à manquer.
        for a,b in galerie(j):
            t=(a+b)*.5
            v=direction(t)
            q=rayon(9.442,t,y+2.912)
            u=Y.cross(v)
            e=9.441*sin(radians((b-a)*.5))
            o.bloc(q,(2*e+.362,.237,.317),MERISIER,BOIS,equerre(u))
            disque(o,q+v*.176,v,.217,.138,BRONZE,LAITON,10)
            disque(o,q+v*.261,v,.127,.067,OR,LAITON,8)
            for s in (-1,1):
                p=rayon(9.402,a-.617 if s==1 else b+.617,y)
                o.bloc(p+Y*1.473,(.193,2.967,.282),MERISIER,BOIS,equerre(u))
                for h in (.248,2.572):
                    o.bloc(p+Y*h,(.256,.143,.327),BRONZE,LAITON,equerre(u))
            if j in (7,9,10,11,12):
                m.feu(rayon(9.473,a-1.773,y+2.141),Y.cross(direction(a-1.773)),.773,1.722)
        if j==12:
            m.feu(rayon(11.423,12.,y+2.262),-Y.cross(direction(12.)),.811,1.164)
            g.eclairer(rayon(9.307,-14.,y+2.137),FEUX[0],5.829,1.281)
            for h,e,c in ((.296,.196,SILEX),(2.816,.138,PALE)):
                pts=anneaux(11.403,6.51,61.99,14,y+h)
                for p,q in zip(pts,pts[1:]):
                    o.poutre(p,q,e,c,GRÈS,.148)
        m.ajouter()
    if compte<=100:
        raise ValueError(f"{compte} échoppes, revoir le calepinage")
    print(compte,"échoppes dont",bouche,"de bouche")
