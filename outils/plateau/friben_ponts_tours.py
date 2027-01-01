"""Trois détours praticables. Chambre basse, loge des pesées et passerelle de vigie."""
# ruff: noqa: F403,F405
from friben_ponts_tabliers import *
from stachion_marais import roue,tresse,lunette


def travée(l,a,b,e,profil):
    o,c=l.o,l.c
    t=gradins(o,c,[a,b],e,teinte=BOULEAU if profil else CREME,
              socle=NUIT if profil else BEIGE,nez=ÉTAIN if profil else OLIVE,
              pente=.101,hauteur=.156,bord=.136,bas=None)
    for s in RIVES:
        balustrade(o,c,t,(e*.5-.154)*s,pierre=ARDOISE if profil else TUF,
                   metal=BLEU if profil else LAGON,main=ÉTAIN if profil else CHENE,
                   rythme=3.19,colonnes=True)
        for k in range(3):
            p=a.lerp(b,(k+.5)/3)+X*s*(e*.5-.482)
            pieu(l,p,.367,profil)
            o.poutre(p-Y*1.892,a.lerp(b,(k+.94)/3)+X*s*(e*.5-.482)-Y*.417,.192,CHENE,BOIS)
        if profil:
            p=a+X*(e*.5-.355)*s-Y*.664
            q=b+X*(e*.5-.355)*s-Y*.664
            o.poutre(p,q,.283,NUIT,FER)


def chambre(g,t):
    l=Lot(g,"friben_crique","ChambreDeLEtiage")
    o,d,c=l.o,l.d,l.c
    def p(x,z,h=plan.HALLE):return P(*t.passage(x,h,z))
    def bas(x,z):return p(x,z,plan.CRIQUE)
    # Le palier ouest dessert les deux bras d'une seule boucle.
    m=p(-13.406,-17.015)
    dalle(l,m,15.433,8.874)
    garde(l,p(-20.881,-21.219),p(-5.964,-21.219))
    garde(l,p(-20.968,-20.97),p(-20.968,-12.914))
    for a,b in ((-20.791,-19.036),(-15.582,-11.919),(-8.455,-6.031)):
        garde(l,p(a,-12.758),p(b,-12.758))
    for a in (-19.934,-7.314):
        for b in (-13.763,-20.591):pieu(l,p(a,b),.727)
    banc(o,d,c,p(-13.067,-20.155),X,4.087)
    poterie(l,p(-19.847,-19.643),1.142,LAGON)
    poterie(l,p(-7.215,-19.798),1.105,CORAIL)
    for a in (-10.211,-17.316):travée(l,p(a,-12.614),bas(a,9.671),3.161,False)
    # Radier de la jauge. Une grille sous les pieds laisse voir le niveau de la nappe.
    h=plan.CRIQUE
    for a,b,r,v in ((-21.176,-15.217,9.621,25.298),(-12.312,-7.237,9.621,25.298),
                    (-15.217,-12.312,9.621,15.591),(-15.217,-12.312,20.979,25.298)):
        dalle(l,bas((a+b)*.5,(r+v)*.5),b-a,v-r)
    m=bas(-13.764,18.285)
    c.bloc(m-Y*.073,(2.931,.146,5.422),FERRE,PLEIN)
    for i in range(24):
        q=m+Z*(i-11.5)*.223
        o.bloc(q-Y*.074,(2.948,.148,.093),ACIER,FER)
        for s in RIVES:disque(d,q+X*1.341*s+Y*.006,Y,.019,.016,OR,LAITON,6)
    for i in range(7):
        o.bloc(m+X*(i-3)*.463-Y*.153,(.072,.132,5.481),FERRE,FER)
    for a in (-20.697,-7.733):
        garde(l,bas(a,9.832),bas(a,24.947))
        for b in (10.886,16.98,24.652):pieu(l,bas(a,b),.439)
    garde(l,bas(-20.482,25.032),bas(-7.903,25.032))
    garde(l,bas(-15.518,9.847),bas(-12.038,9.847))
    # Les repères gradués descendent sous l'eau, entre les deux verticaux du treuil.
    for j in range(3):
        q=bas(-20.349,15.614+j*2.166)
        o.fut(q-Y*3.1,q+Y*2.48,.088,.068,OLIVE,ÉMAIL,9)
        for k in range(19):
            u=q+Y*(.172+.112*k)
            disque(d,u,Y,.111,.038,OR if k%4 else NACRE,LAITON,8)
            if k%4==0:o.poutre(u,u+Z*.263,.043,OR,LAITON)
        c.fut(q,q+Y*2.486,.117,.103,SEL,PLEIN,7)
    a=bas(-19.317,19.293)
    for s in RIVES:
        poteau(o,d,c,a+X*.476*s,3.669,LAGON)
        o.poutre(a+X*.471*s+Y*1.943,a+X*.471*s+Y*3.358-Z*.846,.129,MIEL,BOIS)
    o.poutre(a-X*.864+Y*3.58,a+X*.861+Y*3.58,.212,CHENE,BOIS)
    roue(o,d,a+Y*1.478,Z,1.128,LAGON)
    c.bloc(a+Y*1.484,(.748,2.503,2.367),CHENE,PLEIN)
    for i in range(4):tresse(o,bas(-8.713,15.091+i*1.326),.483,.81+i*.039,MIEL)
    # Une travée cintrée en retour cache la vue de l'escalier jusqu'à mi-descente.
    for b in (10.791,15.441,20.113,24.742):
        q=bas(-13.764,b)
        for s in RIVES:
            a=q+X*5.782*s
            l.fut(a,3.17,.237)
            o.poutre(a+Y*3.225-Z*2.286,a+Y*3.225+Z*2.286,.19,CHENE,BOIS)
        cintre(o,q+Y*3.166,X,Z,5.779,2.724,.272,.336,BEIGE,GRÈS,n=20,claveaux=True)
        if b in (10.791,20.113):
            l.lampe(q+Y*4.793,X,1.44)
            disque(o,q+Y*5.511,Y,.026,.81,CHENE,FER,6)
    for i in range(15):
        a,b=i*pi/15,(i+1)*pi/15
        def arc(k,z):return bas(-13.764+6.097*cos(k),z)+Y*(3.174+3.066*sin(k))
        if i not in (2,3,7,11,12):
            o.face([arc(a,10.629),arc(b,10.629),arc(b,24.894),arc(a,24.894)],
                   OLIVE if i%2 else CREME,TOILE)
        o.poutre(arc(a,10.567),arc(a,24.943),.063,OR,LAITON)
    l.ajouter()


def loge(g,t):
    l=Lot(g,"friben_loge","LogeDesPesees")
    o,d,c=l.o,l.d,l.c
    def p(x,z):return P(*t.passage(x,plan.HALLE,z))
    m=p(12.689,13.63)
    dalle(l,m,13.973,12.432)
    for s in RIVES:
        a=m+Z*s*6.013
        garde(l,a-X*6.637,a+X*6.549)
        for i in (-1,0,1):
            pieu(l,a+X*i*5.764,.758)
        b=m+Z*s*5.127
        for i in (-1,0,1):
            l.fut(b+X*i*5.849,4.178,.276)
        c1=b+Y*4.175-X*5.964
        o.poutre(c1,c1+X*11.939,.224,CHENE,BOIS)
        for j in RIVES:
            cintre(o,b+X*2.924*j+Y*4.186,X,Z,2.924,1.139,.199,.348,CREME,GRÈS,n=13)
        a=m+Y*6.643
        b=m+Y*4.627+Z*s*6.327
        toile_tendue(o,a-X*6.568,a+X*6.568,b+X*6.568,b-X*6.568,
                     OLIVE if s==1 else LAGON,NACRE,-Y*.374,les=9,ralingue=.0,motif=1)
        for j in range(9):
            x=(j-4)*1.631
            o.poutre(a+X*x,b+X*x,.163,CHENE,BOIS)
        o.poutre(b-X*6.615,b+X*6.615,.152,BRONZE,LAITON)
        for j in range(19):
            p1=b+X*((j-9)*.666)
            o.face([p1-X*.327,p1+X*.327,p1-Y*.419],OR if j%2 else OLIVE,ÉTOFFE)
    o.poutre(a-X*6.714,a+X*6.714,.229,CHENE,BOIS)
    garde(l,p(19.436,7.912),p(19.436,19.383))
    # Fléau, doubles balances en cuivre et petites boîtes de poids.
    a=meuble(o,c,p(16.387,13.216),Z,7.476,1.023,1.137,MIEL)
    for s in RIVES:
        m=a+Z*1.682*s
        disque(o,m+Y*.758,Y,.067,1.614,CHENE,BOIS)
        o.poutre(m-Z*1.43+Y*1.441,m+Z*1.43+Y*1.689,.087,OR,LAITON)
        for i in RIVES:
            y=m+Z*i*1.269+Y*(1.566+i*.11)
            for k in range(3):d.poutre(y,y-Y*1.078+radial(k*tau/3)*.361,.011,OR,LAITON)
            o.fut(y-Y*1.227,y-Y*1.078,.194,.393,BRONZE,LAITON,10)
            for k in range(3):disque(d,y-Y*1.004+Z*(k-1)*.142,Y,.066,.132,ÉTAIN,FER,9)
    registre(d,a,Z)
    for i in range(5):baril(o,p(18.329,10.471+1.173*i),.979,.432)
    banc(o,d,c,p(9.711,8.744),X,3.551)
    for z in (10.634,16.648):
        l.lampe(p(12.443,z)+Y*4.208,X,1.483)
        disque(o,p(12.443,z)+Y*5.062,Y,.029,1.588,CHENE,FER,7)
    for x in (8.928,10.432):poterie(l,p(x,18.134),1.112,LAGON)
    l.ajouter()



def croix(g,t):
    l=Lot(g,"friben_fauxpont","VigieDesLacs")
    o,d,c=l.o,l.d,l.c
    def p(x,z,y=plan.VIGIE):return P(*t.passage(x,y,z))
    def haut(x,z):return p(x,z,plan.TOIT)
    # Les volées tournent aux deux extrémités d'une vraie passerelle haute.
    for s in RIVES:
        def local(x,z):return p(s*x,-s*z)
        m=local(8.341,34.614)
        dalle(l,m,7.292,7.587,True)
        garde(l,local(4.986,38.17),local(11.733,38.17),True)
        garde(l,local(11.766,37.927),local(11.766,31.032),True)
        garde(l,local(4.972,31.084),local(6.624,31.084),True)
        garde(l,local(10.646,31.084),local(11.477,31.084),True)
        for z in (31.46,37.748):
            for x in (5.844,11.331):pieu(l,local(x,z),.584,True)
        l.lampe(local(11.137,36.798)+Y*2.888,Z,1.072)
        poteau(o,d,c,local(11.137,37.302),3.542,ACIER)
        o.poutre(local(11.137,36.71)+Y*3.294,local(11.137,37.364)+Y*3.294,.096,FERRE,FER)
        a,b=local(8.64,30.866),haut(8.64*s,-3.417*s)
        travée(l,a,b,3.664,True)
        for j in range(4):
            q=a.lerp(b,(j+.62)/4)
            x=q+X*s*1.643
            z=q-X*s*1.643
            u=x+Y*4.257
            v=z+Y*4.257
            for m1 in (x,z):
                poteau(o,d,c,m1,4.267,BLEU,.126)
                o.poutre(m1+Y*3.382,q+Y*4.227,.097,ÉTAIN,FER)
            o.poutre(u,v,.148,NUIT,FER)
            if j%2:cable(d,u-Y*.211,v-Y*.211,.317,.023,OR,11)
            else:
                q0=q+Y*3.456
                lanterne(o,q0,X,.984,GIVRE,NUIT)
                disque(d,q0+Y*.573,Y,.023,.541,ACIER,FER,6)
    # La route de 8 m reste libre sous le vide central.
    m=haut(0.,0.)
    dalle(l,m,22.941,6.927,True,.652)
    for s in RIVES:
        garde(l,haut(11.238*s,-3.139),haut(11.238*s,3.139),True)
        garde(l,haut(-11.019*s,-3.248*s),haut(6.503*s,-3.248*s),True)
        garde(l,haut(10.748*s,-3.246*s),haut(11.161*s,-3.246*s),True)
        a=haut(6.11*s,2.669*s)
        lunette(l,a,-X*s)
        banc(o,d,c,haut(8.577*s,2.273*s),X,2.336)
        for t0 in RIVES:
            pied=haut(10.682*s,2.779*t0)
            pieu(l,pied,.826,True)
            ancre=haut(5.773*s,2.779*t0)
            pieu(l,ancre,.604,True)
            o.poutre(ancre-Y*4.67,pied-Y*.504,.329,ACIER,FER)
            o.poutre(pied-Y*4.67,ancre-Y*.504,.269,NUIT,FER)
            if s<0:o.poutre(ancre-Y*.359,haut(-5.773*s,2.779*t0)-Y*.351,.229,ACIER,FER)
        o.poutre(haut(-10.882,2.76*s)-Y*.815,haut(10.882,2.76*s)-Y*.815,.519,ACIER,FER)
        # Diagonales et pendentif de la vigie visibles depuis le chemin de garde.
        z=Z*s*2.946
        q=m+z
        for t0 in RIVES:
            o.poutre(q-X*5.511*t0-Y*3.792,q-Y*.871,.473,NUIT,FER)
            o.poutre(q-X*5.711*t0-Y*.812,q-X*1.621*t0-Y*1.676,.271,ROUILLE,FER)
            p0=q+X*t0*3.137
            poteau(o,d,c,p0,4.526,NUIT,.198)
            disque(o,p0+Y*4.726,Y,.286,.421,BLEU,ÉMAIL,9)
            o.fut(p0+Y*4.871,p0+Y*6.266,.237,.011,ÉTAIN,FER,8)
        cintre(o,q+Y*4.47,X,Z,3.143,1.935,.272,.219,ARDOISE,FER,n=17)
        rosace(o,q+Z*s*.133+Y*6.544,X*s,Y,.466,BLEU,n=9)
    disque(o,m+Y*.009,Y,2.322,.021,NUIT,FER,32)
    for j in range(16):
        w=radial(j*pi/8)
        chevron(d,m+w*1.277+Y*.024,w,w.cross(Y),.917,.198,GIVRE if j%2 else BLEU)
    rosace(o,m+Y*.055,X,-Z,.669,ROUILLE,n=8)
    q=m-Y*2.721
    anneau(o,q,X,Y,1.014,.098,ÉTAIN,FER,31)
    disque(o,q+Y*1.541,Y,.074,1.223,BRONZE,LAITON,10)
    l.lampe(q,X,1.891)
    l.ajouter()
