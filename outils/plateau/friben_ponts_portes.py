"""Deux seuils intérieurs. Portes levées, contrepoids et cahiers de veille, sans occupants."""
# ruff: noqa: F403,F405
from friben_ponts_tabliers import *
from stachion_marais import roue


def mesures(i):
    s,z,w=plan.portes(i)
    b=w*.5
    a=(5.397,4.467)[i]
    return s,z,b,a,(a+b)*.5


def haut(l,i):
    o,d,c=l.o,l.d,l.c
    s,z,b,a,x=mesures(i)
    col,lit,bois=((OLIVE,CREME,CHENE),(BLEU,ARDOISE,NUIT))[i]
    y=4.+(5.831 if not i else 6.293)
    q=P(0.,y,z)
    h=2.945 if not i else 2.466
    # Intrados libre, les tympans de pierre sont construits autour du vide.
    cintre(o,q,X,Z,a,h,.497,3.291,lit,GRÈS,n=25,claveaux=True,cle=.197)
    cintre(c,q,X,Z,a,h,.571,2.964,lit,n=14)
    for k in range(24):
        r,w=k*pi/24,(k+1)*pi/24
        def v(t,f,arête):return q+X*(cos(t)*(a+.41))+Z*f*1.489+Y*(3.937 if arête else (h+.421)*sin(t))
        for t in RIVES:
            o.face([v(r,t,0),v(w,t,0),v(w,t,1),v(r,t,1)],TUF if not i else ACIER,GRÈS)
    linteau=q+Y*4.211
    l.bloc(linteau,(a*2+.123,.711,3.14),lit,GRÈS)
    for t in RIVES:
        v=Z*t
        p=linteau+v*1.587
        o.poutre(p-X*a,p+X*a,.294,col,ÉMAIL)
        for k in range(15):
            m=p+X*(k-7)*a*.136
            d.bloc(m+v*.174,(.169,.264,.141),OR,LAITON)
        for m in (-a+.447,a-.447):
            n=q+v*1.676+X*m
            l.lampe(n-Y*.446,X,1.388)
            disque(o,n+Y*.376,Y,.034,.986,bois,FER,6)
            o.poutre(n+Y*.744-v*.389,n+Y*.744,.121,bois,BOIS)
        # Écusson, anneaux de bronze et pivots. Le motif reste lisible de la cour.
        m=p-Y*.406+v*.257
        disque(o,m,v,1.351,.249,bois,BOIS,24)
        rosace(o,m+v*.178,X*t,Y,1.236,col,n=8 if not i else 11)
        anneau(d,m+v*.262,X,Y,1.282,.067,OR,LAITON,38)
        if i:
            u=m+v*.342
            disque(o,u+Y*.052,v,.328,.145,GIVRE,ÉMAIL,16)
            d.face([u+v*.088+X*x+Y*y for x,y in ((-.09,0.),(-.229,-.676),(.229,-.676),(.09,0.))],GIVRE,ÉMAIL)
        else:gland(o,d,m+v*.521,X,2.58)
    # La grille est retenue au-dessus du passage par les deux chaînes de levage.
    for j in range(17):
        x=(j-8)*(a-.266)/8
        m=q+X*x
        t=m-Y*(.784+.235*cos(j*pi/4))
        o.poutre(t,m+Y*3.958,.113,bois,FER)
        o.fut(t-Y*.341,t+Y*.036,.023,.131,OR,LAITON,6)
        for k in range(3):disque(d,t+Y*(.514+.57*k),Z,.091,.171,BRONZE,LAITON,7)
    for y0 in (0.,.616,1.281):o.poutre(q-X*a+Y*y0,q+X*a+Y*y0,.172,bois,FER)
    if i:
        for j in range(13):
            m=linteau+X*((j-6)*a*.152)
            l.bloc(m+Y*.793,(.434,.992,3.133),ARDOISE,GRÈS)
            o.fut(m+Y*1.231,m+Y*2.114,.196,.019,ACIER,FER,6)
    else:
        for t in RIVES:
            m=linteau+Z*t*1.623
            o.poutre(m+Y*.336-X*a,m+Y*.336+X*a,.121,CHENE)
            for k in range(15):
                f=m+X*a*(k-7)*.137
                poteau(o,d,c,f+Y*.277,1.159,OLIVE,.089)
            o.poutre(m+Y*1.446-X*a,m+Y*1.446+X*a,.131,BRONZE,LAITON)


def garde_haute(l,i,t):
    o,d,c=l.o,l.d,l.c
    s,z,b,a,x=mesures(i)
    w=b-a
    u=X*t
    q=P(x*t,4.,z)
    col,lit,bois=((OLIVE,CREME,CHENE),(BLEU,ARDOISE,NUIT))[i]
    # Les deux baies de contrôle traversent les tours jusqu'à la cour.
    for v in RIVES:
        p=q+u*v*(w*.5-.452)
        l.bloc(p+Y*1.749,(.904,3.662,3.),lit,BLOC)
        for j in (-1,1):
            m=p+Z*j*1.572
            l.fut(m-Y*.08,3.898,.248,lit)
            disque(o,m+Y*3.924,Y,.358,.266,col,ÉMAIL,9)
    l.bloc(q+Y*6.921,(w,6.918,3.),lit,BLOC)
    for v in RIVES:
        r=Z*v
        p=q+r*1.602
        for y in (3.631,6.93,9.614,10.204):
            o.poutre(p+Y*y-X*w*.5,p+Y*y+X*w*.5,.221,col if y==6.93 else bois,GRÈS,.261)
        cintre(o,p+Y*3.423,X,r,w*.5-.876,.931,.246,.314,BEIGE,GRÈS,n=13,claveaux=True)
        for j in (-1,0,1):
            m=p+Y*8.116+X*j*.964
            relief(o,m,(.396,1.282,.219),NUIT,FER)
            relief(d,m+r*.126,(.211,1.077,.042),GIVRE if i else "ffc279",LAMPE,coupe=.008)
            o.poutre(m-X*.304-Y*.746,m+X*.304-Y*.746,.144,SABLE,GRÈS)
        roue(o,d,p+Y*5.31,X,.824,ROUILLE if i else OLIVE)
        for j in (-1,1):
            a0=p+Y*5.321+X*j*.922+r*.234
            o.poutre(a0,a0-Y*1.124,.049,ACIER,FER)
            o.fut(a0-Y*1.389,a0-Y*.744,.174,.071,BRONZE,LAITON,8)
    l.bloc(q+Y*10.548,(w+.783,.423,4.169),BEIGE if not i else ACIER,BLOC)
    if not i:
        # Un hourd à toiture en écaille au sud, des pinacles obliques au nord.
        for a1 in RIVES:
            for a2 in RIVES:
                m=q+Y*10.742+X*a1*(w*.5-.241)+Z*a2*1.714
                poteau(o,d,c,m,2.574,CHENE)
        m=q+Y*13.321
        o.fut(m,m+Y*2.716,3.518,.168,OLIVE,ÉMAIL,8,nuance=.104,angle=pi/8)
        for j in range(8):
            w0=radial(j*pi/4+pi/8)
            o.poutre(m+w0*3.517,m+Y*2.753+w0*.137,.099,BRONZE,LAITON)
        gland(o,d,m+Y*3.119,X,2.16)
    else:
        for k in (-1,0,1):
            a0=q+Y*10.666+u*(k*1.168)
            r=a0+Y*(4.747+k*1.233)+u*(.661+k*.117)
            o.fut(a0,r,.764,.212,ACIER,FER,7,nuance=.129)
            o.fut(r-Y*.221,r+Y*1.626,.376,.027,ÉTAIN,FER,8)
            for b0 in RIVES:
                o.poutre(a0+Z*b0*.657,r+Z*b0*.273,.071,BLEU,ÉMAIL)
                d.fut(r+Z*b0*.221-Y*.116,r+Z*b0*.268+Y*.172,.146,.011,GIVRE,LAMPE,8)
        drap=q+Y*14.564+Z*s*.715
        o.poutre(drap,drap+u*2.528,.121,FERRE,FER)
        toile_tendue(o,drap,drap+u*2.428,drap+u*2.294-Y*3.472,drap-Y*3.117,
                     ROUILLE,ÉTAIN,Z*s*.539,les=4,motif=1)
    l.lampe(q+Y*2.876,X,.842)


def bureau(l,i):
    o,d,c=l.o,l.d,l.c
    s,z,b,a,x=mesures(i)
    p=P(-x,4.,z)+Z*s*8.179
    ton=BLEU if i else OLIVE
    # Cahier de passage, sceau et faisceaux de bois sous le porche latéral.
    q=p-X*4.227
    for j in RIVES:
        for t in RIVES:
            m=q+X*j*2.694+Z*t*3.522
            l.fut(m-Y*.178,3.682,.209,CREME)
            o.poutre(m+Y*2.685,m+Y*3.471-Z*t*.906,.126,CHENE,BOIS)
        m=q+X*j*2.721+Y*3.586
        o.poutre(m-Z*3.762,m+Z*3.762,.196,CHENE,BOIS)
        a0=q+Y*4.991
        b0=m+X*j*.839
        toile_tendue(o,a0-Z*3.948,a0+Z*3.948,b0+Z*3.948,b0-Z*3.948,
                     ton if j<0 else ROUILLE,SEL,-Y*.382,les=5,ralingue=.0,motif=2)
        for t in RIVES:o.poutre(a0+Z*3.948*t,b0+Z*3.948*t,.109,BRONZE,LAITON)
    o.poutre(a0-Z*4.192,a0+Z*4.192,.207,CHENE,BOIS)
    m=meuble(o,c,q+X*.106,Z,4.464,.966,.916,MIEL)
    registre(d,m,Z)
    tasse(d,m+Z*1.231,ton)
    for k in range(5):
        a0=m-Z*(.683+k*.291)
        disque(d,a0+Y*.037,Y,.119,.076,VERMEIL if k%2 else BLEU,ÉMAIL,9)
        disque(d,a0+Y*.093,Y,.066,.059,BRONZE,LAITON,7)
    for j in RIVES:
        l.lampe(q+Y*3.221+Z*j*2.378,X,1.261)
        disque(o,q+Y*4.19+Z*j*2.378,Y,.028,1.515,CHENE,FER,6)
    banc(o,d,c,q-X*1.243,Z,3.872)
    for k in range(4):
        p0=q-X*4.032+Z*(k-1.5)*1.198
        caisse(o,p0,(1.051,.804,.941),X,True)
        c.bloc(p0+Y*.413,(1.048,.831,.943),SEL,PLEIN)
    # Paires de piquets à intervalles variables. Les baies restent dégagées.
    for j in RIVES:
        for k,r in enumerate((5.277,12.041,18.212)):
            a0=P(x+1.781+k*.724,4.,z+j*r)
            poteau(o,d,c,a0,3.887 if k==1 else 2.784,ton,.187)
            h=3.884 if k==1 else 2.772
            o.poutre(a0+Y*h,a0+Y*h-X*1.155,.095,CHENE,BOIS)
            m=a0+Y*h-X*.309
            o.face([m,m-X*.821,m-X*.768-Y*1.256,m-X*.119-Y*1.376],ton,ÉTOFFE)
            for s1 in RIVES:rosace(d,m-X*.445-Y*.41+Z*.046*s1,X*s1,Y,.253,OR,n=7)
            if k!=1:poterie(l,a0+X*.991,.911,ton)


def seuil(g,i):
    l=Lot(g,"friben_garde_"+("nord" if i else "sud"),"SeuilDeLaVigie" if i else "SeuilDuMidi")
    haut(l,i)
    if i:couronne(l)
    for s in RIVES:garde_haute(l,i,s)
    bureau(l,i)
    l.ajouter()



def couronne(l):
    """Le dernier poste avant la tour porte deux flèches de suspension asymétriques."""
    o,d,c=l.o,l.d,l.c
    q=P(0.,18.233,-2900.)
    for s in RIVES:
        a=q+X*6.722*s
        b=q+X*1.448*s+Y*6.191
        o.fut(a,b,.367,.104,ACIER,FER,8)
        o.poutre(a+Y*1.362,b+Y*.23,.211,ÉTAIN,FER)
        o.poutre(a+Y*1.362,a+X*1.411*s+Y*1.581,.318,ROUILLE,FER)
        cable(o,b,a+X*s*1.233+Y*2.091,.764,.079,BRONZE)
        for k in range(10):
            t=(k+.5)/10
            p=a.lerp(b,t)
            o.poutre(p,p-Y*1.718+X*s*.242,.063,ÉTAIN,FER)
            d.fut(p-Y*1.517+X*s*.222,p-Y*1.914+X*s*.271,.132,.029,OR,LAITON,7)
        for t in RIVES:
            m=P(4.286*s,17.625,-2900.+t*1.346)
            n=P(9.872*s,7.263,-2900.+t*1.826)
            m0=P(8.102*s,12.445,-2900.+t*2.387)
            o.poutre(m,m0,.133,NUIT,FER)
            o.poutre(m0,n,.177,ACIER,FER)
            câble=m0+Z*t*.133
            cable(d,m+Z*t*.128,câble,.383,.037,OR)
            disque(o,n,Z,.227,.386,ÉTAIN,FER,9)
            o.poutre(n,P(8.092*s,6.566,-2900.+t*1.426),.172,ACIER,FER)
    m=q+Y*5.612
    anneau(o,m,X,Y,1.591,.147,ACIER,FER,32)
    anneau(o,m,X,Y,1.231,.055,OR,LAITON,32)
    for i in range(11):
        u=X*cos(i*tau/11)+Y*sin(i*tau/11)
        o.poutre(m+u*.396,m+u*1.916,.129,NUIT,FER)
        disque(d,m+u*1.421,Z,.129,.367,GIVRE,ÉMAIL,9)
    disque(o,m,Z,.473,.253,BLEU,ÉMAIL,12)


def abord(g,t,sol):
    """De la dernière travée à l'enclos. Le sol du chantier demeure la seule chaussée."""
    l=Lot(g,"friben_alentours_"+str(int(t.nord)),"MarquesDeRive"+str(int(t.nord)))
    o,d,c,r=l.o,l.d,l.c,l.r
    s,z,w=plan.portes(t.nord)
    def p(x,v,d=.0):
        a,b=x,z+v*s
        return P(a,sol.hauteur(a,b)+d,b)
    fin=145. if t.nord else 39.
    for j in RIVES:
        x=(t.libre*.5+1.336)*j
        for k in range(int((fin-17.)/2.187)):
            u=16.78+2.187*k
            a=p(x,u,-.091)
            b=p(x,u+2.187,-.091)
            o.poutre(a,b,.413,ARDOISE if t.nord else BEIGE,BLOC,.356)
            c.poutre(a,b,.405,BEIGE,PLEIN,.347)
            if k%4==0:
                q=p(x,u,-.243)
                o.fut(q,q+Y*.904,.273,.197,ÉTAIN if t.nord else CREME,GRÈS,8)
                c.fut(q,q+Y*.943,.271,.212,SEL,PLEIN,7)
                disque(o,q+Y*.892,Y,.243,.113,BLEU if t.nord else OLIVE,ÉMAIL,9)
                if k%12==0:
                    m=q+Y*2.366
                    disque(o,q+Y*1.633,Y,.096,1.443,FERRE,FER,7)
                    l.lampe(m+Y*.313,X,1.071)
            if k%7 not in (2,3,4):
                q=p(x+j*r.uniform(1.412,2.616),u,-.052)
                gerbe(o,q,r,r.uniform(.597,1.734),True,teintes=("889845","638058","637d45"),n=8)
                for i in range(3):
                    a=p(x+j*r.uniform(.688,2.973),u+r.uniform(-.863,.734),-.046)
                    e=r.uniform(.064,.289)
                    d.boule(a,(e,.531*e,.734*e),TUF if not t.nord else ARDOISE,ROC,7,4)
        if t.nord:
            for k,v in enumerate((34.,72.,109.,137.)):
                q=p(j*7.612,v,-.369)
                r0,v0=Y*4.186,X*j*1.526
                poteau(o,d,c,q,4.472,ROUILLE,.196)
                o.poutre(q+r0,q+r0+v0,.121,NUIT,FER)
                o.poutre(q+Y*3.219,q+r0+v0*.548,.079,BRONZE,LAITON)
                a=q+r0+X*.193*j
                toile_tendue(o,a,a+v0*.861,a+v0*.798-Y*2.671,a-Y*2.164,
                             ROUILLE if (j+k)%2 else BLEU,ÉTAIN,-Z*.322,les=3,motif=1)
    l.ajouter()
