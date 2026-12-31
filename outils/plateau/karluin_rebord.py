"""Les deux socles incurvés, la plate-forme et ses trois tables en fonte.

Interprétation de la terrasse du Blink & Brink, alignée sur la ruelle de
la V1. La ville basse reste sous le plancher. La terrasse encadre la vue
sur la vallée voilée de nuages à l'ouest.
"""
from karluin_ruelle import *
from karluin_tasses import gueridon, bougie, plat, tasse, verseuse, croissant, PORCELAINE

BLEU_PAON="316978"
OR_PALE="ddc588"
AMBRE="a24c33"
GRENAT="823447"
FUT="52536c"
FLEURS=("d09e52","bcc343","71823e","5b8355","2a5451")
SOCLE="68617a"
DEBUT=321.
BORD=303.5
ECART=8.793
ENTRE=14.492
AXE=311.564
TABLES=[(317.217,-3.563),(313.296,2.788),(307.721,-2.945)]


def renflement(o,c,d,s):
    """Les grandes piles montent dans la sous-face de pierre du 006."""
    p=lieu(AXE,BAS-.241,ENTRE*s)
    h0=TABLE-p.y
    etapes=[(0.,4.861),(1.074,5.057),(1.294,4.981),(1.811,4.57),
            (2.12,4.593),(2.347,4.241),(7.13,4.253),(9.114,4.684),
            (9.582,5.071),(10.382,5.143),(12.611,5.729),
            (14.904,6.821),(17.437,8.925),(18.941,9.948),
            (h0-.595,10.423),(h0-.173,10.432),(h0+.229,10.114),
            (h0+.507,9.729),(h0+.843,9.657),(h0+1.092,9.08),
            (h0+1.782,8.604),(h0+2.436,7.956),(h0+3.611,7.473),
            (h0+4.237,6.983),(h0+4.45,7.019),(h0+4.916,6.484),
            (h0+5.687,5.977),(h0+9.201,5.083),(h0+11.831,4.914),
            (h0+22.113,4.414),(h0+41.336,4.053),(h0+53.142,4.594),
            (h0+58.345,5.412),(h0+61.871,6.913),(h0+65.771,10.41),
            (h0+68.273,11.156),(h0+78.374,11.36)]
    n=56
    for j,((y,a),(z,b)) in enumerate(zip(etapes,etapes[1:])):
        ton=(MURS[2],SOCLE,FUT,CALADES[1],MURS[1],MURS[4])[j%6] if j<25 else FUT
        bande=j in (1,4,8,14,17,23,26,32)
        m=LAITON if bande else GRÈS
        if bande: ton=BRONZE
        for obj in (o,c):
            obj.fut(p+Y*y,p+Y*z,a,b,ton,m,n if obj is o else 32)
        # Joints dans la masse, dans le sens des claveaux.
        if z-y>.379 and j<29:
            for k in range(28):
                u=radial(tau*(k+.5*(j%2))/28.)
                d.poutre(p+u*a+Y*y,p+u*b+Y*z,.034,melange(ton,.61),BLOC)
    for y,r,t,teinte in ((1.02,5.,.12,BRONZE),(9.91,5.143,.164,FUT),
                         (h0-.056,10.464,.093,OR_PALE),(h0+.703,9.723,.118,FUT),
                         (h0+1.164,9.099,.089,OR_PALE),(h0+4.119,7.141,.089,BRONZE),
                         (h0+5.593,6.113,.13,BRONZE),(h0+61.781,6.932,.161,BRONZE)):
        anneau(o,p+Y*y,X,Z,r,t,teinte,LAITON,61)
    r=Random(550821+s)
    for k in range(21):
        a=tau*k/21.
        v=radial(a)
        u=Y.cross(v)
        q=p+Y*(h0+1.451)+v*8.944
        disque(o,q,v,.314,.271,BRONZE,LAITON,12)
        rosace(d,q+v*.151,u,Y,.261,BLEU_PAON if k%2 else PORPHYRE,ÉMAIL,7,OR_PALE)
        t=p+v*5.973+Y*(h0+5.739)
        for obj in (o,d):
            w=.248 if obj is o else .063
            col=SOCLE if obj is o else BOUTON
            b=.0 if obj is o else .238
            obj.courbe([t+v*b,p+v*(5.108+b)+Y*(h0+9.201),
                        p+v*(4.931+b)+Y*(h0+11.831),p+v*(4.477+b)+Y*(h0+22.113),
                        p+v*(4.123+b)+Y*(h0+41.336),p+v*(4.637+b)+Y*(h0+53.142),
                        p+v*(5.563+b)+Y*(h0+58.345),p+v*(7.139+b)+Y*(h0+61.871)],
                        w,col,GRÈS if obj is o else LAITON,9)
        if k%3==s%3:
            q=p+v*7.622+Y*(h0+3.488)
            ronce(d,q,u,v,r.uniform(1.379,2.284),r,.022,NIDS)
        # Socle rattrapé sous la plateforme. Les nervures suivent le galbe.
        o.courbe([p+v*4.292+Y*2.013,p+v*4.318+Y*7.113,p+v*5.228+Y*10.381,
                  p+v*6.834+Y*14.907,p+v*9.101+Y*17.439,p+v*10.339+Y*(h0-.781)],
                  (.197,.268,.334,.421,.577,.673),SOCLE,GRÈS,10)
    for k in (-1,1):
        a=p+Y*(h0+21.471)+X*3.073*k-Z*s*3.764
        v=(X*k-Z*s).normalized()
        flamme(o,a,Y.cross(v),v,3.74,11.12,GRENAT if k<0 else BLEU_PAON,OR_PALE,.211)
        q=a+v*.071+Y*.212
        frise(d,q,Y.cross(v),v,4.28,.411,REFLET,PORPHYRE,12)


def sous_face(g,o,d,c,r):
    e=DEBUT-BORD
    x=(DEBUT+BORD)*.5
    p=lieu(x,BAS)
    h=TABLE-BAS
    voute(o,c,p,Z,13.775,9.371,7.911,e,h-.55,FUT,28,.832)
    for s in (-1,1):
        t=p+Z*7.84*s
        mur(o,c,t,X,e,h-.42,1.92,SOCLE,11,.52,r)
        for k in range(3):
            q=t+X*(k-1)*6.67
            colonne(o,c,q-Z*s*.958, .591,9.287,CALADES[1],False,14,True)
            if s==1:
                cintre(o,p+Y*9.367+X*(k-1)*6.67,Z,-X,6.617,7.65,.336,.416,CALADES[3],GRÈS,26)
        q=t-X*e*.5
        colonne(o,c,q,.919,9.371,MURS[3],False,20,True)
        applique(g,o,d,q+Y*4.391-X*1.103,Z,1.983,LUMIERE,2.782)
        flamme(o,q+Y*14.113-X*1.327,Z,-X,1.43,7.443,SOIE,REFLET,.21)
        x0=lieu(BORD-.367,TABLE-.548)
        for j in range(3):
            frise(d,x0-Y*.343*j,Z,-X,17.356,.291,(BOUTON,NACRE,CALADES[1])[j],PORPHYRE,28)
    for x1 in (304.414,311.913,318.607):
        t=lieu(x1,TABLE-5.181,.0)
        baladeuse(g,o,d,t,X,2.384,COUCHER[0],2.171,14.861,3.271)
    for k in range(-5,6):
        t=lieu(BORD-.294,TABLE-.788,k*1.431)
        o.poutre(t,t+X*.393-Y*.682,.263,CALADES[6],GRÈS)
        if k%3==0: lierre(d,t+Y*.406,Z,-X,r,4.118,2.116,NIDS,3)


def balustre(o,d,c,p,u,l,r):
    """Fonte à deux volutes et médaillons clairs à hauteur d'appui."""
    v=u.cross(Y)
    n=ceil(l/1.741)
    bloc(o,c,p+Y*.093,(l,.189,.31),CALADES[4],GRÈS,u,.022)
    c.bloc(p+Y*.62,(l,1.178,.128),PIERRE,PLEIN,equerre(u))
    for j in range(n+1):
        q=p+u*(l*(j/n-.5))
        o.bloc(q+Y*.641,(.075,1.127,.075),FONTE,FER,equerre(u))
        for y in (.212,.332,1.016,1.227):
            disque(o,q+Y*y,Y,.084,.093,BRONZE if y<1.17 else FER_BRUNI,FER,9)
        d.boule(q+Y*1.329,(.091,.119,.091),BRONZE,LAITON,10,5)
        if j==n: continue
        t=q+u*.5*l/n+Y*.669
        anneau(o,t,u,Y,.291,.022,FONTE,FER,22)
        anneau(d,t,u,Y,.264,.009,BRONZE,LAITON,22)
        for s in (-1,1):
            p1=t+u*.257*s
            o.poutre(t-u*.312*s-Y*.371,t-u*.312*s+Y*.387,.034,FONTE,FER)
            disque(d,t+v*s*.016,v,.086,.029,BOUTON,LAITON,12)
            rosace(d,t+v*s*.037,u*s,Y,.137,FONTE,FER,6,OR_PALE)
            for k in (-1,1):
                f=[(0.,-.314),(.23,-.224),(.27,.076),(.198,.248),(.094,.22),(.079,.118),(.142,.079)]
                courbe=[p1+u*s*(x+.181)+Y*k*y for x,y in f]
                d.courbe(courbe,.021,FONTE,FER,7)
                d.boule(courbe[-1],(.032,.032,.032),BOUTON,LAITON,6,4)
        for k in range(3):
            a=u*cos(k*2.094)+Y*sin(k*2.094)
            d.poutre(t+a*.211,t-a*.211,.013,FONTE,FER)
    for y,h,e,teinte in ((.294,.037,.119,FONTE),(1.01,.041,.09,FONTE),(1.148,.067,.153,FONTE),(1.189,.028,.167,BRONZE)):
        o.bloc(p+Y*y,(l+.035,h,e),teinte,FER if teinte==FONTE else LAITON,equerre(u))


def terrasse(g,o,d,c,r):
    x=.5*(BORD+DEBUT)
    p=lieu(x,TABLE)
    assiette(o,c,p,X,DEBUT-BORD,2.*ECART,.624,CALADES[5])
    pavement(o,d,p,X,DEBUT-BORD,2.*ECART,r)
    balustre(o,d,c,lieu(BORD+.121,TABLE),Z,2.*ECART,r)
    for s in (-1,1):
        balustre(o,d,c,lieu(319.854,TABLE,8.679*s),X,2.346,r)
        # Rebord de la corniche, ronces et fleurs sur le joint des colonnes.
        for j in range(24):
            a=pi*.251+j*(pi*.534/23.)
            v=point(-cos(a),.0,-s*sin(a))
            u=Y.cross(v)
            t=lieu(AXE,TABLE,ENTRE*s)+v*(10.132+r.uniform(-.082,.131))
            gerbe(d,t+Y*r.uniform(.001,.12),r,r.uniform(.81,1.764),True,FLEURS,13)
            if j%5==1:
                t0=t-v*.146
                disque(o,t0+Y*.171,Y,.283,.329,FUT,GRÈS,13)
                disque(d,t0+Y*.351,Y,.258,.021,BRONZE,LAITON,17)
                lanterne(o,t0+Y*.579,u,.817,COUCHER[j%4])
        t=lieu(304.191,TABLE,5.483*s)
        pot(o,t,.472,.782,BLEU_PAON,True,16)
        c.bloc(t+Y*.381,(.912,.799,.887),PIERRE)
        gerbe(d,t+Y*.663,r,2.348,True,FLEURS,27)
        t0=lieu(BORD+.118,TABLE,6.291*s)
        disque(o,t0+Y*1.129,Y,.077,2.352,FONTE,FER,10)
        applique(g,o,d,t0+Y*2.281,-Z,1.071,COUCHER[1],.823)
    # Trois ensembles seulement. Réserver le débouché du restaurant et
    # la bande devant le garde-corps. La table sud ouvre sur le ciel.
    for j,(a,b) in enumerate(TABLES):
        t=lieu(a,TABLE+.024,b)
        u=radial((.36,.74,-.458)[j])
        v=u.cross(Y)
        tissu=(GRENAT,BLEU_PAON,GRENAT)[j]
        gueridon(o,d,c,t,u,r,FONTE,tissu,True,(-u,u),False)
        q=t+Y*.799
        for i in range(16):
            p=q+radial(i*tau/16.)*.437
            disque(d,p,Y,.011,.011,OR_PALE,LAITON,6)
        for k in (-1,1):
            plateau=q+u*.338*k
            plat(d,plateau,.117,NACRE,tissu,16)
            tasse(d,plateau+Y*.011,v*k,tissu if k>0 else NACRE,k<0)
        p=q+v*.283
        if j==1:
            plat(d,p,.183,PORCELAINE,tissu,18)
            croissant(d,p+Y*.012,u,r,.883)
        else:
            verseuse(d,p,v,1.033,NACRE if j==0 else GRENAT)
        p=q-v*.273
        bougie(d,p,1.091,LUNE)
        g.eclairer(p+Y*.253,"ffaa5f",1.82,.591,.069)
        p=q-v*.059-u*.097
        pot(d,p,.076,.146,BLEU_PAON,True,14)
        gerbe(d,p+Y*.118,r,.472,True,FLEURS,9)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550601)
    cle="piles"
    o,c=paire(g,cle,"Piles")
    d=g.lot(cle,"ProchePiles")
    for s in (-1,1): renflement(o,c,d,s)
    sous_face(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    cle="rebord"
    o,c=paire(g,cle,"Rebord")
    d=g.lot(cle,"ProcheRebord")
    terrasse(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    g.finir(lieu(315.,TABLE+2.55),32.)
