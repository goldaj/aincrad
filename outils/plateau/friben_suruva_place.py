"""La rose du midi s'inscrit au sol et se lit dans le ciel, au-dessus des axes libres."""
# ruff: noqa: F403,F405
from friben_suruva_atelier import *
from friben_suruva_rues import bouquet


def pave(g,carte):
    """Les boucles de ville se raccordent au disque central et s'effacent sous l'avenue."""
    groupes={}
    for famille,k,pts,l in rayons(carte):
        if famille!="rues":
            continue
        r=l*.5
        h=SOL+(.012 if k<6 else .023)
        axe=[P(x,h,z) for x,z in pts]
        normales=[]
        for i,p in enumerate(axe):
            v=axe[min(i+1,len(axe)-1)]-axe[max(0,i-1)]
            if k>=6 and i in (0,len(axe)-1):v=axe[1]-axe[-2]
            normales.append(Y.cross(v).normalized())
        for i,(p,q) in enumerate(zip(axe,axe[1:])):
            u,v=normales[i:i+2]
            if k<6:
                if i==0:continue
                if i==1:p=p.lerp(q,.098)
            a=(p+q)*.5
            case=f"{int((a.x+460.)//188)}{int((a.z-1230.)//188)}"
            if case not in groupes:
                groupes[case]=g.lot("suruva_paves_"+case,"SuruvaChaussee"+case)
            o=groupes[case]
            o.face([p-u*r,q-v*r,q+v*r,p+u*r],"aa9b84" if k<6 else "928779",GRÈS)
            for s in (-1,1):
                a=p+Y*.006
                b=q+Y*.006
                for d,w,c in ((r-.178,.151,LIN),(r-.351,.086,NOIX)):
                    x=s*d
                    o.face([a+u*(x-w),b+v*(x-w),b+v*(x+w),a+u*(x+w)],c,GRÈS)
                if k<6:
                    for m in range(1,13):
                        f=m/13.
                        c=p.lerp(q,f)+Y*.004
                        t=u.lerp(v,f)
                        pan(o,c+t*s*1.167,t,Y.cross(t),1.498,.061,"746655",GRÈS)
    for case,o in groupes.items():
        g.ajouter("suruva_paves_"+case,o)


def couronne(o,p,r,l,teinte,n=80):
    pts=[radial(tau*i/n) for i in range(n+1)]
    for a,b in zip(pts,pts[1:]):
        o.face([p+a*(r-l),p+b*(r-l),p+b*r,p+a*r],teinte,ÉMAIL)


def rose(m):
    o,d=m.o,m.d
    q=P(0.,PARVIS,1700.)
    m.fut(q-Y*.245,q,46.096,46.096,"b79774",GRÈS,80)
    for i in range(80):
        a,b=radial(tau*i/80.),radial(tau*(i+1)/80.)
        for k,r in enumerate((6.,11.7,22.,34.,42.,45.864)):
            t=(2.65,6.,11.7,22.,34.,42.)[k]
            p=q+Y*.003
            c=melange(("bfa67d","ded0ad","cab795","dbcaac","b89c82","d2bf98")[k],
                      1.+.041*cos(1.572*i+k))
            o.face([p+a*t,p+b*t,p+b*r,p+a*r],c,GRÈS)
        v=radial(tau*(i+.5)/80)
        u=Y.cross(v)
        if i%5==2:
            for k in range(8):
                p=q+v*(7.071+3.516*k)+Y*.009
                o.face([p-u*.562,p+v*1.647,p+u*.562,p-v*1.647],VERTDEGRIS if k%2 else NOIX,ÉMAIL)
        if i%2==0:
            p=q+v*43.791+Y*.009
            pan(d,p,u,-v,1.321,.627,NOIX,ÉMAIL)
    for r,l,c in ((2.989,.332,CIEL),(3.274,.231,VERTDEGRIS),(5.784,.14,NOIX),(6.143,.21,OR),
                  (11.755,.217,VERTDEGRIS),(11.997,.083,IF),(22.216,.348,"8d7863"),
                  (34.139,.169,NOIX),(41.997,.53,VERTDEGRIS),(42.378,.223,OR),(45.841,.27,IF)):
        couronne(o,q+Y*.014,r,l,c)
    disque(o,q+Y*.007,Y,2.677,.009,IF,ÉMAIL,60)
    etoile(o,q+Y*.019,radial(radians(1.95)),radial(radians(-88.05)),2.55,LIN,12,.49)
    couronne(o,q+Y*.022,1.128,.104,OR,48)
    disque(o,q+Y*.021,Y,.811,.012,"70d8d5",LAMPE,24)
    for j in range(24):
        v=radial(tau*j/24.+radians(1.95))
        u=Y.cross(v)
        p=q+v*4.486+Y*.018
        o.face([p-v*.986,p-u*.517,p+v*1.196,p+u*.517],OR if j%3 else CIEL,ÉMAIL)
        o.face([p+u*.013+Y*.004,p+v*1.134+Y*.004,p+u*.473+Y*.004],NOIX,ÉMAIL)


def jardin(m,s):
    o,d,r=m.o,m.d,m.r
    q=P(23.*s,PARVIS,1675.7)
    m.fut(q,q+Y*.711,3.966,3.893,BASALTE,GRÈS,20)
    disque(o,q+Y*.741,Y,4.087,.219,LIN,GRÈS,20)
    disque(o,q+Y*.867,Y,3.721,.039,IF,TERRE,20)
    for j in range(17):
        u=radial(tau*j/17)
        p=q+u*3.179+Y*.914
        bouquet(o,d,p,r.uniform(.81,1.547),j+s,9)
    for j in range(6):
        u=radial(1.9*j)
        p=q+Y*.815+u*1.377
        h=r.uniform(5.551,8.398)
        t=p+Y*h+u*1.469
        o.fut(p,t,.268,.108,NOIX,TRONC,8)
        o.boule(t,(1.644,2.296,1.644),"84a749" if s<0 else "be8058",LIMBE,8,6)
        for i in range(5):
            a=radial(2.4*i)
            b=t+a*1.448+Y*r.uniform(-1.112,1.16)
            d.boule(b,(.813,1.049,.77),r.choice(("879947","bbc954","709655") if s<0
                                                  else ("d69046","aa7245","ce6d54")),LIMBE,6,4)
        disque(o,p+Y*.741,Y,.317,.103,OR,LAITON,10)
    colonne(m,q,12.433,.444,LIN)
    fleche(o,q+Y*12.332,.941,3.373,VERTDEGRIS)
    return q+Y*12.146


def astrolabe(m):
    """Un anneau de bronze sur quatre tirants, au-dessus de la rose de six mètres."""
    o,d=m.o,m.d
    q=P(0.,PARVIS+9.537,1700.)
    for s in (-1,1):
        p=jardin(m,s)
        a=q+X*s*2.319+Y*2.062
        b=P(18.*s,PARVIS+11.583,1708.41)
        for t in (p,b):
            cable(o,a,t,1.267,.067,NOIX,16)
            for j in range(1,5):
                x=j/5.
                z=a.lerp(t,x)-Y*(4.*1.267*x*(1.-x))
                disque(o,z-Y*.222,Y,.058,.452,NOIX,FER,6)
                o.boule(z-Y*.444,(.146,.212,.146),OR,LAITON,8,4)
    for r,e,c in ((3.131,.097,OR),(2.828,.14,VERTDEGRIS),(2.55,.064,"8de6da")):
        anneau(o,q,X,Y,r,e,c,LAMPE if r<2.6 else LAITON,48)
    a=(X+Y*.379).normalized()
    anneau(o,q,a,Z,3.313,.079,BRONZE,LAITON,44)
    anneau(o,q,Z,(Y+X*.618).normalized(),2.051,.077,OR,LAITON,40)
    o.fut(q-Y*3.041,q+Y*3.734,.052,.054,OR,LAITON,8)
    o.boule(q,(.718,.718,.718),"7fd2d3",LAMPE,20,11)
    for i in range(24):
        u=X*cos(tau*i/24)+Y*sin(tau*i/24)
        p=q+u*2.963
        o.fut(p-Z*.133,p+Z*.133,.096,.096,LIN,LAITON,7)
        if not i%3:
            o.poutre(p,p+u*.528,.089,OR,LAITON)
            for s in (-1,1):
                bourgeon(d,p+u*.632+Z*s*.051,u,u.cross(Z)*s,.864)
    m.g.eclairer(q,"77dce8",6.4,1.837)


def construire(g,carte):
    pave(g,carte)
    m=Lot(g,"rose","Rose")
    rose(m)
    astrolabe(m)
    m.ajouter()
