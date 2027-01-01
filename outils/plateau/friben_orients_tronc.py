"""Une alvéole habitable en lisière du fût, une chambre suspendue au creux du bois."""
# ruff: noqa: F403,F405
from friben_orients_atelier import *


def q(x,h,z):
    return P(CENTRE_TRONC[0]+x,h,CENTRE_TRONC[1]+z)


def r(r,a,h):
    return P(*rayon(r,a,h))


def rayon_de_fut(t,h):
    """Le profil change aux nœuds communs pour garder les nervures jointives."""
    return (16.88+.604*sin(9*t+.017*h)+.424*cos(17*t-.041*h)+.231*sin(31*t)
            +max(.0,24.-h)*.126-max(.0,h-41.)*.188)


def enveloppe(m):
    o,d,rng=m.o,m.d,m.r
    # Les ouvertures correspondent à des bandes entières, sans face devant un passage.
    hauteurs=(12.,15.88,21.79,26.741,32.45,37.28,41.59,48.771,55.252,63.14,71.682)
    def ouvert(i,k):
        i%=60
        if i in (0,1,58,59):
            return k in (0,1,4)
        return (i in (11,12,29,30,44,45) and k in (1,2) or
                i in (16,17,31,32,41,42,51,52) and k in (4,5) or
                k==6 and i%9 in (0,1,2))
    def joint(i,k):
        t=tau*i/60
        h=hauteurs[k]
        a=rayon_de_fut(t,h)
        b=min(13.517+.261*cos(7*t+h*.044),a-1.566)
        return r(a,i*6.,h),r(b,i*6.,h)
    for i in range(60):
        t=tau*(i+.5)/60
        v=radial(t)
        co=rng.choice(TRONCS)
        for k in range(len(hauteurs)-1):
            if ouvert(i,k):continue
            a,b=joint(i,k)
            c,e=joint(i+1,k)
            f,l=joint(i,k+1)
            g,j=joint(i+1,k+1)
            m.face([a,f,g,c],melange(co,rng.uniform(.916,1.08)),TRONC)
            m.face([b,e,j,l],melange(LIÈGE,rng.uniform(.836,1.121)),TRONC)
            if ouvert(i-1,k):m.face([a,b,l,f],MIEL,TRONC)
            if ouvert(i+1,k):m.face([c,g,j,e],MIEL,TRONC)
            if k==0 or ouvert(i,k-1):m.face([a,c,e,b],MUSC,TRONC)
            if k==9 or ouvert(i,k+1):m.face([f,l,j,g],OCRE,TRONC)
            # Les écailles s'élargissent près de la souche.
            for s in (-1,1):
                p=a.lerp(c,.5+s*.159)
                t0=f.lerp(g,.569+s*.29)
                b0=p.lerp(t0,.317)+v*rng.uniform(.136,.456)
                t1=p.lerp(t0,.828)+v*rng.uniform(.104,.44)
                axes=[p+v*.071,b0,t1,t0+v*.016]
                o.courbe(axes,(.029,.186,.121,.023),melange(co,1.+s*.23),TRONC,5)
            if k in (0,1,2,4,5,6):
                d.poutre(b-v*.041,l-v*.044,.074,MUSC,TRONC)
        if i%2==0 and 14<=i<=51:
            p0=r(15.531,6.*i,28.27+3.719*cos(t*13))
            a=q(0.,0.,0.)+radial(6*i*pi/180)*rng.uniform(23.2,34.8)
            a=m.pied(a.x,a.z,.362)
            b=p0.lerp(a,.439)-Y*3.108+X*.927
            c=p0.lerp(a,.759)-Y*2.894
            c.y=max(c.y,m.sol.hauteur(c.x,c.z)+.711)
            o.courbe([p0,b,c,a],(2.731,2.146,1.213,.621),co,TRONC,9,lisser=True)
            for x,y,e,f in ((p0,b,2.717,2.091),(b,c,2.091,1.184),(c,a,1.184,.522)):
                m.c.fut(x,y,e,f,co,PLEIN,8)
            for k in (1,2):
                t=a+Y.cross(v)*k*1.1
                t=m.pied(t.x,t.z)
                fleurs(o,d,t,rng.uniform(1.,1.617),i+k,7)
    m.fut(q(0.,54.71,0.),q(0.,71.658,0.),12.741,10.891,MUSC,TRONC,34)
    # Le feuillage ne forme pas un couvercle plein. Les branches percent les bouquets.
    for i in range(25):
        v=radial(i*2.39996)
        u=Y.cross(v)
        h=38.841+i*1.441
        e=rng.uniform(.826,1.224)*(1.-max(0.,h-62.)*.038)
        p=q(0.,h,0.)+v*9.748
        seq=[p,p+v*7.339*e+Y*3.674,p+v*12.247*e+Y*8.371+u*2.419,
             p+v*21.271*e+Y*10.476+u*3.282,p+v*25.359*e+Y*13.924]
        o.courbe(seq,(2.532,1.871,1.336,.717,.216),co if i%2 else LIÈGE,TRONC,9,lisser=True)
        for k in (2,3,4):
            a=seq[k]
            if k!=4:
                t=a+u*(8.154 if k==2 else -5.517)+Y*4.141
                o.courbe([a,t-Y*2.511,t],(.866,.476,.127),MUSC,TRONC,6)
                a=t
            e0=min(rng.uniform(4.932,7.592)*e,(95.386-a.y)*.65)
            o.boule(a,(e0*.867,e0*.607,e0*.897),CIMES[i%3][k%3],LIMBE,8,5)
            bouquet(m.canop,a,e0*1.171,CIMES[i%3],rng,106)
        if i%2:
            p=seq[2]
            for k in range(3):
                a=p+v*k*1.143
                b=a-Y*rng.uniform(6.886,16.554)+u*.879
                o.courbe([a,a.lerp(b,.6)+v*.586,b],(.157,.085,.063),LIERRE,TRONC,6)
                for j in range(17):
                    t=a.lerp(b,(j+.71)/18.)+v*(.538*sin((j+1)*pi/18))
                    feuille(d,t,u*.49*(-1)**j-Y*.481,v*.201,CIMES[1][j%3])
    for j in range(8):
        a=q(0.,78.692,0.)+radial(j*pi/4)*9.018
        o.courbe([q(0.,69.715,0.),a-Y*3.619,a+Y*3.181],(1.945,1.161,.316),MUSC,TRONC,8)
        o.boule(a,(7.812,6.103,7.419),CIMES[1][j%3],LIMBE,9,6)
        bouquet(m.canop,a,10.718,CIMES[1],rng,143)


def helice(m):
    o,d=m.o,m.d
    centre=q(0.,0.,0.)
    ligne=volée()
    for i,(a,b) in enumerate(zip(ligne,ligne[1:])):
        p,t=P(*a),P(*b)
        v,w=(p-centre-Y*p.y).normalized(),(t-centre-Y*t.y).normalized()
        h=LARGEUR*.5
        a,b,c,e=p-v*h,t-w*h,t+w*h,p+v*h
        m.c.face([a,b,c,e],CHENE)
        u=Y*(t.y-p.y)*.5
        o.face([a+u,b-u,c-u,e+u],melange(MIEL,m.r.uniform(.904,1.096)),BOIS)
        o.face([b+u,c+u,c-u,b-u],VEINE,BOIS)
        o.poutre(b-u,c-u,.049,LIN,BOIS,.057)
        o.face([a-Y*.273,e-Y*.273,c-Y*.273,b-Y*.273],MUSC,BOIS)
        for x,z in ((a,b),(e,c)):
            o.poutre(x-Y*.109,z-Y*.109,.253,NOIX,BOIS,.19)
            barriere(m,x,z,poteaux=False)
            if i%3==0:
                o.poutre(x,x+Y*1.137,.129,VEINE,BOIS)
                disque(d,x+Y*1.136,Y,.093,.132,OR,LAITON,7)
        if i%8==4:
            g=e+v*1.467
            o.poutre(a-Y*.351,g-Y*.346,.277,VEINE,BOIS)
            o.poutre(e-Y*2.112+v*1.291,p-Y*.417,.219,MIEL,BOIS)
            if i%16==4:
                s=e+Y*2.114
                o.poutre(e,s+Y*.321,.121,NOIX,BOIS)
                m.feu(s,-Y.cross(v),1.116)
    for i in range(32):
        a,b=324.+3.*i,327.+3.*i
        p,t,q0,k=r(9.3765,a,ALVEOLE),r(9.3765,b,ALVEOLE),r(13.974,b,ALVEOLE),r(13.974,a,ALVEOLE)
        m.face([p,t,q0,k],MIEL,BOIS)
        o.face([p-Y*.353,k-Y*.353,q0-Y*.353,t-Y*.353],MUSC,BOIS)
        o.poutre(p-Y*.193,t-Y*.193,.377,NOIX,BOIS,.256)
        if not (9<=i<15):
            barriere(m,p,t,poteaux=i%2==0)
        if i%4==0:
            o.poutre(p-Y*.426,k-Y*.425,.271,VEINE,BOIS)
            o.poutre(k-Y*3.317,p-Y*.427,.3,NOIX,BOIS)
    barriere(m,r(9.3765,60.,ALVEOLE),r(13.461,60.,ALVEOLE))
    barriere(m,r(12.326,324.,ALVEOLE),r(13.462,324.,ALVEOLE))

def accueil(m):
    o,d=m.o,m.d
    centre=q(0.,ENTREE,0.)
    m.fut(centre-Y*1.168,centre,15.38,15.38,CHENE,BOIS,72)
    for k in range(48):
        z=(k-23.5)*.546
        x=sqrt(13.473**2-z*z)
        pan(o,q(0.,ENTREE+.011,z),X,-Z,2.*x,.537,melange(MIEL,m.r.uniform(.711,1.103)),BOIS)
        for t in (-1,1):
            p=q(t*x*.631,ENTREE+.018,z)
            disque(d,p,Y,.037,.011,NOIX,FER,6)
    a,b=rues_tronc(m.sol)["seuil"][:2]
    gradins(o,m.c,[P(*a),P(*b)],3.714,bas=13.346,bord=.092,teinte=LIN,
            socle=VEINE,nez=MIEL,pente=.071,dalles=.368)
    for t in (-1,1):
        p=q(16.733,ENTREE,t*2.914)
        m.fut(p-Y*.677,p+Y*6.539,.394,.326,NOIX,BOIS,9)
        for h in (.28,.587,5.246,6.182):
            disque(o,p+Y*h,Y,.421,.127,OR,CUIVRE,9)
        m.feu(p+Y*2.513+X*.342,-Z,1.277)
        for j in (0,1,2):
            x=17.416+j*1.167
            t0=m.pied(x+CENTRE_TRONC[0],CENTRE_TRONC[1]+t*(4.241+j*.364))
            o.fut(t0-Y*.173,t0+Y*.758,.451,.676,SAUGE,ÉMAIL,10)
            fleurs(o,d,t0+Y*.73,1.518,j,9)
    cintre(o,q(16.746,ENTREE+5.046,0.),Z,-X,2.573,2.571,.446,.519,MIEL,BOIS,24,claveaux=True)
    for t in (1,-1):
        a=q(16.746,ENTREE+4.801,2.907*t)
        b=q(21.31,ENTREE+3.319,2.467*t)
        o.poutre(a,b,.129,NOIX,BOIS)
        cable(o,a-Y*2.986,b,.266,.037,LIN,10)
    for j in range(9):
        a=q(16.746,ENTREE+4.801,(j-4)*.658)
        b=q(21.31,ENTREE+3.319,(j-4)*.543)
        col=LIN if j%2 else IF
        for sign in (-1,1):
            t=[a+Z*.329,b+Z*.275,b-Z*.275,a-Z*.329]
            o.face(t if sign>0 else t[::-1],col,TOILE)
        o.face([b+Z*.275,b-Z*.275,b-Y*.404],col,TOILE)
    # Le collecteur de résine, en vue depuis le seuil.
    for j in range(6):
        a=143.+j*14.
        v=radial(radians(a))
        u=Y.cross(v)
        p=r(7.573,a,ENTREE)
        o.fut(p,p+Y*.751,.55,.708,VEINE,BOIS,13)
        m.c.fut(p,p+Y*.763,.56,.708,NOIX,PLEIN,10)
        for h in (.233,.661):
            anneau(o,p+Y*h,X,Z,.547+h*.221,.043,NOIX,FER,13)
        disque(o,p+Y*.769,Y,.63,.043,"d68327",ÉMAIL,13)
        g=p+Y*1.192
        t=r(13.637,a,ENTREE+1.714)
        o.poutre(g,t,.774,LIÈGE,BOIS,.193)
        for sign in (-1,1):
            o.poutre(g+u*.323*sign,t+u*.323*sign,.126,MIEL,BOIS,.264)
        o.poutre(g+Y*.113,t+Y*.113,.429,OR,ÉMAIL,.054)
        o.fut(g+Y*.127,p+Y*.754,.038,.049,AMBRE,ÉMAIL,8)
        if j in (1,4):
            p0=p+v*1.437+u*.691
            o.poutre(p0,p0+Y*3.314,.14,NOIX,BOIS)
            m.feu(p0+Y*2.83,-u,1.171)
    for a in (89.,106.,242.,262.,285.,305.):
        p=r(6.99,a,ENTREE)
        u=Y.cross(radial(radians(a)))
        banc(o,m.c,p,u,1.627,.539,.429,CHENE)
    # Un volet de sûreté sous les premières marches, aucun renfoncement à hauteur de tête.
    for i,(p,t) in enumerate(zip(volée(),volée()[1:])):
        if i>=17:break
        p,t=P(*p),P(*t)
        a=p-(p-q(0.,p.y,0.)).normalized()*1.474
        b=t-(t-q(0.,t.y,0.)).normalized()*1.474
        aa,bb=a.copy(),b.copy()
        aa.y=bb.y=ENTREE-.043
        m.face([aa,bb,b,a],MUSC,BOIS)
        if i==16:
            v=(t-q(0.,t.y,0.)).normalized()
            m.face([bb,bb+v*4.217,b+v*4.217,b],LIÈGE,BOIS)


def loge(m):
    o,d=m.o,m.d
    h=ALVEOLE
    p=q(0.,h,0.)
    m.fut(p-Y*.486,p,5.063,5.183,VEINE,BOIS,24)
    disque(o,p+Y*.011,Y,4.918,.017,MIEL,BOIS,24)
    anneau(o,p-Y*.247,X,Z,5.174,.097,OR,CUIVRE,24)
    for i in range(1,23):
        a,b=r(5.,15.*i,h),r(5.,15.*(i+1),h)
        barriere(m,a,b)
        if i%3:continue
        v=radial(radians(i*15))
        t=a+Y*4.112
        o.poutre(a-Y*.491,t,.232,MUSC,BOIS)
        m.c.fut(a,a+Y*4.112,.139,.139,NOIX,PLEIN,8)
        b0=p+Y*23.+v*10.88
        o.poutre(t,t-v*2.116+Y*1.312,.122,NOIX,BOIS)
        cable(o,t,b0,.228,.082,LIN,14)
        for u in (-1,1):
            cable(o,a-Y*.296,t+Y.cross(v)*.263*u,.073,.069,OR,10)
        for k in range(8):
            c=t.lerp(b0,k*.119+.013)-Y*(.212*sin(k*pi/8.))
            disque(d,c,Y,.14,.133,OR,LAITON,8)
    # Les tirants convergent vers la souche supérieure.
    a=p+Y*4.151
    for j in range(24):
        v,w=radial(tau*j/24),radial(tau*(j+1)/24)
        col=IF if j%4 else LIN
        points=[a+v*5.628,a+w*5.628,a+w*2.524+Y*.789,a+v*2.524+Y*.789]
        for face in (points,[points[-1],points[-2],a+Y*2.52]):
            o.face(face,col,TOILE)
            o.face(face[::-1],col,TOILE)
        o.poutre(points[0],points[-1],.081,MIEL,BOIS)
        o.poutre(points[-1],a+Y*2.52,.083,MIEL,BOIS)
    m.bloc(q(7.164,h-.167,0.),(5.194,.334,2.56),CHENE,BOIS)
    for t in (-1,1):
        barriere(m,q(4.876,h,1.214*t),q(9.434,h,1.214*t))
        for j in range(16):
            p0=q(4.996+j*.277,h+.011,.636*t)
            pan(d,p0,X,-Z,.264,1.253,MIEL if j%2 else VEINE,BOIS)
    couchage(o,d,m.c,q(-.427,h,3.319),X,IF)
    banc(o,m.c,q(-2.446,h,-2.496),X,2.328,.977,.838,CHENE)
    seau(o,d,q(-3.872,h,-.772),SAUGE,.844)
    for j in range(4):
        t=q(-2.609+j*.016,h+.888+j*.091,-2.423)
        d.bloc(t,(.566,.089,.373),LIN if j%2 else BLE,TOILE,equerre(radial(.27*j)))
        disque(d,q(-2.103+j*.184,h+.884+j*.021,-2.296),Y,.076,.087+j*.042,SAUGE,ÉMAIL,8)
    for s in (-1,1):
        u=X*s
        a=q(.017,h+2.787,s*4.956)
        m.feu(a,-u,.946)
        o.poutre(a-Y*.223,a+Y*1.457,.114,VEINE,BOIS)
    # Le passage traverse l'écorce et aboutit au balcon extérieur.
    m.bloc(q(16.156,h-.18,0.),(8.294,.36,4.928),CHENE,BOIS)
    for t in (-1,1):
        a=q(20.106,h,2.332*t)
        barriere(m,a,q(13.011,h,2.332*t))
        p0=q(17.188,h,2.277*t)
        o.poutre(a-Y*.368,p0-Y*3.161,.34,MIEL,BOIS)
        o.poutre(p0,p0+Y*3.74,.166,VEINE,BOIS)
        m.feu(p0+Y*2.362,-Z,.942)
    barriere(m,q(20.106,h,-2.332),q(20.106,h,2.332))
    cintre(o,q(17.198,h+2.727,0.),Z,X,2.133,1.479,.246,.31,MIEL,BOIS,18)


def construire(g,sol):
    m=Site(g,sol,"Tronc")
    enveloppe(m)
    m.ajouter()
    m=Site(g,sol,"Galerie")
    accueil(m)
    helice(m)
    loge(m)
    ambre(m)
    m.ajouter()

def ambre(m):
    """Les volumes lumineux suivent la cage et rendent la chambre repérable depuis le perron."""
    o,d,g=m.o,m.d,m.g
    t=q(0.,ALVEOLE-.533,0.)
    for j in range(12):
        v=radial(j*pi/6.)
        u=Y.cross(v)
        o.poutre(t+v*5.115,t-Y*1.897,.199,MIEL,BOIS)
        b=t+v*4.944-Y*.588
        o.poutre(b,b+Y*.584,.057,NOIX,BOIS)
        lanterne(o,b,u,1.243,AMBRE,NOIX)
        if j%2==0:
            s=r(8.367,j*30.,ENTREE+.022)
            disque(o,s,Y,.353,.067,OR,CUIVRE,12)
            disque(o,s+Y*.034,Y,.237,.067,AMBRE,LAMPE,12)
            g.eclairer(s+Y*.71,"fed07a",8.743,1.497,.011)
            g.eclairer(b+v*1.162-Y*.466,"ffe1a3",11.87,2.51,.012)
    for e in (1.21,2.55,3.876):
        anneau(o,t-Y*(1.923-.376*e),X,Z,e,.113,OR,LAITON,27)
    # Trois cercles décalés de gouttes de résine sous la poutre maîtresse.
    for i in range(21):
        v=radial(i*2.3999)
        u=Y.cross(v)
        e=.476+(i%7)*.441
        a=t+v*e-Y*(1.781-.336*e)
        b=a-Y*(6.413-.756*e+.521*sin(i))
        cable(o,a,b,.217,.048,OR,6)
        o.fut(b,b-Y*.257,.166,.345,OR,LAITON,8)
        o.fut(b-Y*.224,b-Y*1.059,.314,.161,CHAUD if i%2 else AMBRE,LAMPE,8)
        o.fut(b-Y*.958,b-Y*1.361,.187,.041,BRONZE,LAITON,8)
        for k in (-1,1):
            d.poutre(b+u*.318*k-Y*.206,b+u*.171*k-Y*.967,.034,NOIX,FER)
    for h,e in ((26.522,3.728),(19.838,3.163),(35.297,2.13)):
        g.eclairer(q(0.,h,0.),"ffce89",19.639 if h<30 else 9.442,e,.021)
    for i in range(6):
        a=24.+(i+.5)*50.
        v=radial(radians(a))
        s=r(9.468,a,ENTREE+(i+.5)*(ALVEOLE-ENTREE)/6.+2.217)
        o.poutre(s-Y*1.318,s+Y*.347,.083,VEINE,BOIS)
        m.feu(s,Y.cross(v),1.179)
        g.eclairer(s+v*1.996,"ffd587",9.918,1.972)
    for s in (-1,1):
        m.feu(q(13.346,ENTREE+2.592,3.19*s),Z,1.236)
        m.feu(q(13.321,ALVEOLE+2.492,2.817*s),Z,1.051)
        b=q(7.139,ALVEOLE,1.153*s)
        o.poutre(b,b+Y*2.336,.099,MIEL,BOIS)
        m.feu(b+Y*1.973,-X*s,.858)
    # Le milieu du volume reste libre jusqu'à six mètres au-dessus des visiteurs.
    g.eclairer(q(9.836,17.625,0.),"ffca7b",10.681,2.311)
    g.eclairer(q(10.49,35.04,0.),"ffda98",11.091,1.943)
