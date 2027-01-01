"""Le port du fanal. La même pile porte deux volées et une arche ouverte en dessous."""
from rovia_fanalier import *
from rovia_lieux import JETEE_FEU,QUAI_FEU,VOUTES_FEU,TRAVEE_FEU,PALIER_FEU,sur_pile
from rovia_amarres import balise
from rovia_goulets import tresse
from rovia_pilotis import pieu,passerelle
from rovia_usco import charge

LARGEUR=5.728
MOITIE=LARGEUR*.5
H_PILE=.5*PALIER_FEU
ZEAU=JETEE_FEU[1]
CENDRE="797970"


def flanc(g,o,c,t):
    """Soubassement basaltique puis retraits successifs avant le départ des arcs."""
    a=point(*sur_pile(t))
    pied=a.copy()
    pied.y=-3.984
    centre=(pied+a)*.5
    h=a.y-pied.y
    for lot in o,c:
        lot.bloc(centre-Y*.164,(PALIER_FEU,h-.328,5.891),GRIS_BLEU,BLOC)
    if a.y>7.:
        for y,w,d,z,ton in [(.41,3.669,7.618,1.744,CENDRE),(1.389,3.473,7.571,.509,GRIS_BLEU),
                            (1.747,3.325,7.172,.274,COQUILLE),(2.336,3.073,6.712,1.006,VERT_FONCE),
                            (2.961,3.224,7.074,.243,CHAMPAGNE)]:
            p=a.copy()
            p.y=y
            o.bloc(p,(w,z,d),ton,GRÈS)
        c.bloc(point(a.x,1.243,a.z),(3.36,3.628,7.036),GRIS_BLEU,PLEIN)
        for s in (-1,1):
            p=a+Z*s*3.189
            base=p.copy()
            base.y=3.111
            m=p-Y*2.176
            if m.y>base.y:
                o.fut(base,m,.689,.488,COQUILLE,GRÈS,10)
                c.fut(base,m,.684,.501,COQUILLE,PLEIN,9)
                for k in range(ceil((m.y-base.y)/2.311)):
                    q=base+Y*k*2.311
                    d=(q.y-base.y)/(m.y-base.y)
                    disque(o,q,Y,.761-.221*d,.146,CRAIE,GRÈS,10)
                    disque(o,q+Y*.037,Y,.773-.221*d,.057,CHAMPAGNE,LAITON,10)
            o.bloc(m,(1.273,.253,1.276),GRIS_BLEU,GRÈS)
            o.bloc(m+Y*.289,(1.418,.317,1.469),CRAIE,GRÈS)
            disque(o,m+Y*.893,Y,.824,1.026,VERT_BLEU,CUIVRE,8)
            disque(o,m+Y*1.467,Y,.951,.142,CHAMPAGNE,LAITON,8)
    for lot in o,c:lot.bloc(a-Y*.226,(PALIER_FEU,.452,LARGEUR+.354),CRAIE,GRÈS)
    if t in (0,VOUTES_FEU):return
    for s in (-1,1):
        p=a+Z*s*(MOITIE-.15)
        pilier(o,p,1.184)
        for d in (-1,1):grille(o,c,p,p+X*d*H_PILE,1.177,False)
        if s==1:
            colonne(o,p,3.563,.226,COQUILLE)
            lanterne(o,p+Y*4.039,X,1.54,"ffca5c")
            c.fut(p,p+Y*3.703,.24,.214,CRAIE,PLEIN,8)
            if t%2:g.eclairer(p+Y*4.167,"ffcf96",7.31,.91)
        if t>=2:
            q=a+Z*s*(MOITIE+.741)
            ramee(g,q+Y*.153,0. if s>0 else pi,Random(593+t*361+s),t%5,1.25,1.378)


def enjambement(g,o,c,j,r):
    a=point(*sur_pile(j))-X*H_PILE
    b=point(*sur_pile(j+1))+X*H_PILE
    t=a.x-b.x
    h=b.y-a.y
    n=int(round(h/.159))
    ruban(c,a,b,Z,LARGEUR,CRAIE,PLEIN)
    # Deux peaux distinctes pour le champ de la marche et le dessous du tablier.
    o.poutre(a-Y*.473,b-Y*.473,.563,CRAIE,GRÈS,LARGEUR+.091)
    c.poutre(a-Y*.614,b-Y*.614,.148,CRAIE,PLEIN,LARGEUR+.068)
    for i in range(n):
        q=a.lerp(b,(i+.5)/n)
        o.bloc(q-Y*.173,(t/n+.012,.346,LARGEUR),r.choice(BLOCS),GRÈS)
        o.bloc(q+X*(t/n*.448)-Y*.046,(.096,.092,LARGEUR+.024),COQUILLE,GRÈS)
        for s in (-1,1):
            p=q+Z*s*(MOITIE-.148)
            if i%2==0:
                o.poutre(p,p+Y*1.21,.087,VERT_BLEU,CUIVRE)
                disque(o,p+Y*.547,Y,.078,.147,OR,LAITON,7)
            if i%5==1:pilier(o,p,1.18,grand=False)
            o.bloc(q+Z*s*1.866+Y*.003,(t/n-.047,.022,.144),VERT,ÉMAIL)
    for s in (-1,1):
        z=Z*s*(MOITIE-.15)
        grille(o,c,a+z,b+z,1.176,False)
        for y,w,col,mat in [(.496,.338,COQUILLE,GRÈS),(.793,.168,GRIS_BLEU,BLOC),
                             (.933,.165,VERT,ÉMAIL),(1.111,.128,CRAIE,GRÈS)]:
            q=z+Z*s*.191-Y*y
            o.poutre(a+q,b+q,w,col,mat,.281)
        for k in (0,1,2):
            q=a.lerp(b,(k+.5)/3.)+z+Z*s*.164
            ramee(g,q+Y*.766,.0 if s==1 else pi,r,(j+k+2)%6,.955,1.264)
    if not j:
        # La première volée reste pleine au niveau du plan d'eau.
        for lot in (o,c):
            for i in range(12):
                q=a.lerp(b,(i+.5)/12.)
                lot.bloc(point(q.x,(q.y-3.678)*.5,q.z),(t/12.+.006,q.y+2.874,LARGEUR-.061),GRIS_BLEU,BLOC)
        return
    q=a.lerp(b,.5)
    w=t*.5
    levee=3.817
    q.y=a.y-4.056
    cintre(o,q,X,Z,w,levee,.574,LARGEUR+.472,CRAIE,GRÈS,27,claveaux=True,cle=.229)
    cintre(c,q,X,Z,w,levee,.581,LARGEUR+.397,GRIS_BLEU,PLEIN,16)
    for s in (-1,1):
        e=Z*s*(MOITIE+.256)
        cintre(o,q+e,X,Z,w+.574,levee+.568,.142,.186,COQUILLE,GRÈS,26)
        cintre(o,q+e,X,Z,w+.017,levee+.009,.135,.119,VERT,ÉMAIL,26)
        # Rejoindre le rampant de la marche. Le cylindre du cintre est traversable.
        for i in range(22):
            points=[]
            for k in (i,i+1):
                u=cos(pi*k/22.)
                p=q+X*w*u
                p0=p+Y*levee*sin(pi*k/22.)
                p1=a.lerp(b,(1.-u)*.5)-Y*.486
                points.extend([p0,p1])
            f=Z*s*(MOITIE-.093)
            for lot in [o,c]:lot.face([points[i]+f for i in (0,1,3,2)],GRIS_BLEU,BLOC)
        p0=q+e+Y*(levee+.279)
        disque(o,p0,Z,.561,.412,CHAMPAGNE,LAITON,14)
        disque(o,p0+Z*s*.199,Z,.469,.074,VERT_BLEU,ÉMAIL,14)
        for k in range(8):
            v=X*sin(k*pi/4.)+Y*cos(k*pi/4.)
            u=X*cos(k*pi/4.)-Y*sin(k*pi/4.)
            x=p0+Z*s*.258
            o.face([x-u*.087,x+v*.407,x+u*.087],COQUILLE,GRÈS)
        if j>1 and s>0:
            for d in (-1,1):
                p0=q+X*d*w
                o.bloc(p0,(.677,.436,LARGEUR+.816),COQUILLE,GRÈS)
        if j>3:
            for k in range(5):
                p=a.lerp(b,(k+.5)/5.)-Y*1.06+Z*s*3.052
                tresse(o,p,X,r,r.uniform(.483,1.79),.913,True)


def soubassement(g,o,c,p,r,s):
    for obj in [o,c]:
        obj.bloc(p+X*s*3.059-Y*.311,(3.81,.622,LARGEUR+.354),CRAIE,GRÈS)
    for k in (-1,1):
        a=p+X*s*4.519+Z*k*(MOITIE-.252)
        bas=a.copy()
        bas.y=-3.996
        for obj in [o,c]:obj.fut(bas,a-Y*.415,.737,.609,CENDRE,BLOC,10)
        for h in (.963,1.161):
            disque(o,a-Y*h,Y,.869,.174,COQUILLE,GRÈS,10)
        if k*s==-1:
            for d in range(6):
                a0=p+X*s*(H_PILE+(4.582-H_PILE)*d/6.)+Z*k*(MOITIE-.344)
                b0=a0+X*s*((4.582-H_PILE)/6.)
                grille(o,c,a0,b0,1.161)
                if d%3==0:pilier(o,a0,1.173)
    for j in range(9):
        a=p+X*s*4.547+Z*(j/9.-.5)*(LARGEUR-.573)
        grille(o,c,a,a+Z*(LARGEUR-.573)/9.,1.161)
        if j%3==0:pilier(o,a,1.174)
    poterie(g,c,p+X*s*3.562-Z*s*1.791,.0,r,1.46,3)


def passage_haut(g,o,c,r):
    a=point(*sur_pile(VOUTES_FEU))
    q=a-X*1.991-Z*(MOITIE+.185)
    milieu=q-Z*11.967
    for lot in (o,c):lot.bloc(milieu-Y*.353,(5.976,.706,24.07),GRIS_BLEU,BLOC)
    for k in range(6):
        f=q-Z*(1.9+3.996*k)
        for j in (-1,0,1):
            o.bloc(f+X*j*1.983-Y*.106,(1.971,.218,3.982),r.choice(BLOCS),GRÈS)
            if j: o.bloc(f+X*j*1.839+Y*.018,(.146,.026,3.978),VERT_BLEU,ÉMAIL)
        if k<4:marqueterie(o,f+Y*.023,.081,1.303,18,[CRAIE,OR],VERT,1)
    for s in (-1,1):
        x=X*s*(2.714)
        for k in range(30):
            p=q+x-Z*.791*k
            if k%4==0:pilier(o,p,1.079)
            grille(o,c,p,p-Z*.791,1.074)
        m=q+x-Z*1.647
        n=q+x-Z*16.493
        for d in [m,n]:
            o.fut(d-Y*36.944,d-Y*.417,.975,.834,CENDRE,GRÈS,12)
            c.fut(d-Y*36.944,d-Y*.417,.943,.818,CENDRE,PLEIN,10)
            disque(o,d-Y*1.081,Y,1.092,.738,CRAIE,GRÈS,12)
            o.fut(d-Y*1.511,d-Y*1.268,.867,1.091,VERT_BLEU,ÉMAIL,12)
        p0=(m+n)*.5-Y*8.224
        cintre(o,p0,Z,X,6.522,7.049,.628,1.695,CRAIE,GRÈS,31,claveaux=True)
        cintre(c,p0,Z,X,6.522,7.049,.628,1.687,CRAIE,PLEIN,16)
        # Chaque arcade s'ouvre sur le vide. Le faîte suit la pente du quai.
        for k in range(3):
            p0=q+x-Z*(1.628+k*7.42)
            colonne(o,p0,4.817,.356,COQUILLE)
            c.fut(p0,p0+Y*4.861,.418,.398,COQUILLE,PLEIN,10)
            lanterne(o,p0+Y*5.178,Z,1.354,"ffdf73")
            if k:
                p0+=Y*4.101
                cintre(o,p0+Z*3.71,Z,X,3.465,1.824,.39,.715,CRAIE,GRÈS,21,claveaux=True)
                for i in range(7):
                    f=p0+Z*(.583+i*1.01)+Y*(.314+1.929*sin(pi*(i+.58)/7.))
                    tresse(o,f,X*s,r,r.uniform(.812,2.967),1.217,True)


def palissade(g,o,c,r):
    """Le ruban de pierre et les bancs qui relient le pont à la rose des vents."""
    a=point(*sur_pile(VOUTES_FEU))-X*1.991-Z*(MOITIE+.185+24.002)
    milieu=a-Z*4.226
    c.bloc(milieu-Y*.32,(5.976,.64,8.52),GRIS_BLEU,BLOC)
    for k in range(6):
        q=a-Z*(k+.5)*1.4087
        for j in (-1,0,1):
            o.bloc(q+X*(j*1.993)-Y*.366,(1.981,.745,1.398),r.choice(BLOCS),GRÈS)
            if j: o.bloc(q+X*(j*2.176)+Y*.013,(.107,.023,1.397),LAPIS,ÉMAIL)
        if k%2==0:
            marqueterie(o,q+Y*.018,.073,.397,12,[VERT_BLEU,COQUILLE],OR,1)
    for s in (-1,1):
        m=milieu+X*s*2.686
        for k in (-1.,1.):
            p=m+Z*k*2.87
            for lot in (o,c):lot.bloc(p-Y*.137,(1.169,1.72,2.669),GRIS_BLEU,BLOC)
            o.bloc(p+Y*.737,(1.238,.146,2.802),COQUILLE,GRÈS)
            for i in (-1,0,1):
                couleur(g,p+Z*i*.834+Y*.721,r.random()*tau,r,1.122,i%3)
        for lot in (o,c):
            lot.bloc(m-Y*.017,(.791,.919,3.051),CRAIE,GRÈS)
        o.bloc(m+Y*.436,(.913,.156,3.069),COQUILLE,GRÈS)
        for i in range(5):poterie(g,c,m+X*s*1.018+Z*(i-2)*1.461,r.random()*tau,r,1.044,i%3)
    # Faire mourir le pavage dans l'herbe après le creux d'érosion. Le
    # dessus et les filets prennent le même virage que les pas vers la cour.
    debut=a-Z*8.452
    def tracé(t):
        return debut+X*4.493*(t*t*(3.-2.*t))-Z*6.362*t-Y*.076*t**3
    for i in range(8):
        p,q=tracé(i/8.),tracé((i+1)/8.)
        ruban(c,p,q,-X,4.087,CRAIE,PLEIN)
        ruban(o,p-Y*.012,q-Y*.012,-X,4.087,GRIS_BLEU,GRÈS)
        for j in (-1,0,1):
            delta=X*(j*1.358)+Y*.006
            ruban(o,p.lerp(q,.004)+delta,p.lerp(q,.996)+delta,-X,1.349,r.choice(BLOCS),GRÈS)
        for s in (-1,1):
            delta=X*(s*1.864)+Y*.012
            ruban(o,p+delta,q+delta,-X,.076,VERT_BLEU,ÉMAIL)
            delta=X*(2.042*s)
            ruban(o,p+delta-Y*.386,q+delta-Y*.386,Y*s,.782,CRAIE,GRÈS)


def cale(g,o,c,r):
    p=point(*sur_pile(0))
    a=point(3857.,.963,863.716)
    b=point(3857.,QUAI_FEU,858.4)
    passerelle(o,c,a,b,4.993,r,piquets=False,bordure=False)
    passerelle(o,c,b,p+Z*(MOITIE+.156),4.993,r,piquets=False,bordure=False)
    for s in (-1,1):
        for d in (.0,2.717,4.718):
            m=b+X*s*2.331+Z*d-Y*d*.079
            pieu(o,m,.813,.161,prof=4.963,dore=True)
            c.fut(m-Y*.441,m+Y*.784,.171,.16,FONCE,PLEIN,10)
        a0=b+X*s*2.34-Z*3.752
        balise(g,o,c,a0,-X*s,Z,VERT_BLEU,4.875)
        p0=p+X*s*7.443+Z*5.827
        for lot in [o,c]:lot.bloc(p0-Y*.406,(10.124,.812,5.542),GRIS_BLEU,BLOC)
        o.bloc(p0-Y*.089,(10.225,.17,5.646),COQUILLE,GRÈS)
        for j in range(4):
            q=p0+X*(2*j-3.1)
            pieu(o,q+Z*2.66,.657,.151,prof=5.711)
            if j%2==0:charge(g,c,q-Z*1.226,r.random()*.156,j//2)
        q=p0+Z*3.904
        q.y=1.003
        g.pose("gondoles","Cinabre" if s==1 else "Nacre",q,pi*.5*s,1.)
        c.bloc(q+Y*.191,(5.421,.75,1.117),FONCE,PLEIN)
        cable(o,p0+X*2.963+Z*2.651+Y*.453,q+X*2.426+Y*.813,.241,.043)
        o.bloc(p0+Y*.31-Z*2.712,(10.181,.833,.391),GRIS_BLEU,BLOC)
        c.bloc(p0+Y*.31-Z*2.712,(10.189,.836,.412),GRIS_BLEU,PLEIN)
        for j in (-1,1):
            ramee(g,p0+Y*.663-Z*2.827+X*j*2.529,pi,r,(j*s)%5,1.24,.816)
    for s in (-1,1):
        for i in range(19):
            q=p+X*s*r.uniform(4.197,16.227)+Z*r.uniform(12.084,15.683)
            q.y=1.004
            g.pose("jardins","Nenuphar%d"%(i%3),q,r.random()*tau,r.uniform(.413,1.162),162)


def arcatures(sortie):
    g=Fabrique("Arcatures004","rovia",sortie)
    r=g.r
    cle="montee_du_fanal"
    o=g.lot(cle,"HuitArches")
    c=g.contact(cle,"DuFanal")
    for j in range(VOUTES_FEU+1):flanc(g,o,c,j)
    for j in range(VOUTES_FEU):enjambement(g,o,c,j,r)
    for j,s in [(0,1),(VOUTES_FEU,-1)]:soubassement(g,o,c,point(*sur_pile(j)),r,s)
    g.ajouter(cle,o,c)
    cle="port_des_vents"
    o=g.lot(cle,"JeteeDuFeu")
    c=g.contact(cle,"JeteeDuFeu")
    passage_haut(g,o,c,r)
    cale(g,o,c,r)
    palissade(g,o,c,r)
    g.ajouter(cle,o,c)
    g.finir(fanal(.0,60.,15.),92.)
