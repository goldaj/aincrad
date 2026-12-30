"""Claies de roseaux, parcs flottants et fanaux de la pêcherie."""
from rovia_pecherie import *
from rovia_ripisylve import roseau
from rovia_lieux import bassin_central,ANGLE_PASSE,claie
from rovia_rivages import touffe


def lampion(o,p,e,ton):
    """Verre soufflé et cinq nœuds de fil d'or."""
    o.boule(p,(.252*e,.294*e,.252*e),ton,ÉMAIL,12,8)
    for n in range(5):
        d=radial(n*tau/5.)
        o.courbe([p+(d*.261*sin(a*pi/12.)+Y*.303*cos(a*pi/12.))*e for a in range(13)],
                 .012*e,OR,LAITON,4)
    for s in (-1,1):
        disque(o,p+Y*s*e*.28,Y,.126*e,.103*e,NOIX,BOIS,10)
        disque(o,p+Y*s*e*.281,Y,.127*e,.028*e,OR,LAITON,10)
    o.fut(p-Y*e*.354,p-Y*e*.659,.026*e,.061*e,ton,ÉTOFFE,6)


def guirlande(o,a,b,r,n,flèche=.521):
    cable(o,a,b,flèche,.028,NOIX,22)
    for i in range(n):
        t=(i+.5)/n
        x=a.lerp(b,t)-Y*(4.*t*(1.-t)*flèche)
        y=x-Y*r.uniform(.477,.833)
        o.poutre(x,y,.019,FER_NOIR,FER)
        lampion(o,y,r.uniform(.79,1.127),r.choice((LAQUE,LAQUE,JADE,OR,ECRU)))


LAQUE="be3527"


def pavois(o,p,u,r):
    a=p+Y*1.619
    o.fut(p-Y*.916,a,.118,.084,NOIX,BOIS,9)
    disque(o,a-Y*.106,Y,.121,.136,OR,LAITON,9)
    o.boule(a,(.153,.203,.153),OR,LAITON,9,6)
    drapeau(o,a-Y*.161,u,u.cross(Y),1.812,.663,LAQUE,.291)
    a-=Y*1.204
    for s in (-1,1):
        o.poutre(a,a+u*s*.664+Y*.128,.082,OR,LAITON)
        o.boule(a+u*s*.704+Y*.138,(.082,.083,.086),CRAIE,ÉMAIL,8,4)


def sechoir_souple(g,o,c,q,u,k,r):
    v=u.cross(Y)
    # Pignons arrière. Lest de pierre et traverses en chêne des séchoirs.
    for s in (-1,1):
        a=q+u*1.431*s
        o.poutre(a,a+Y*2.634,.106,NOIX,BOIS)
        disque(o,a+Y*2.571,Y,.097,.083,OR,LAITON,9)
        c.fut(a,a+Y*2.61,.088,.084,NOIX,PLEIN,7)
        o.poutre(a+Y*.643,a+v*.45,.09,ACAJOU,BOIS)
    o.poutre(q-u*1.591+Y*2.337,q+u*1.591+Y*2.337,.136,ACAJOU,BOIS)
    if k==1:
        corde(o,q-u*1.354+Y*2.277,u,v,13,2.708,1.968)
        return
    for j in range(8):
        a=q+u*(j-3.5)*.352+Y*2.33
        h=r.uniform(.458,1.764)
        b=a-Y*h
        o.poutre(a,b,.012,CORDAGE,BOIS)
        if k==0:lampion(o,b,.498,r.choice((ECRU,LAQUE,JADE)))
        else:
            for n in range(5):
                p=a.lerp(b,n*.166+.28)
                o.boule(p,(.072,.075,.069),r.choice(["df652d","e78a26",LAQUE]),FRUIT,8,5)


def rebord(g,o,c,q,u,r,k,bas=False):
    """Plates-bandes en joncs tressés percées de gouttières pour les iris."""
    v=u.cross(Y)
    longueur=5.147
    bout=2.293
    axes=equerre(u)
    for s in (-1,1):
        z=q+v*s*bout*.44
        o.fut(z-u*longueur*.5,z+u*longueur*.5,.162,.161,ACAJOU,TRONC,8)
        x=q+u*s*longueur*.465
        o.poutre(x-v*bout*.57,x+v*bout*.57,.208,PIN,BOIS)
        for t in (1,-1):
            b=z+u*t*longueur*.408
            for n in range(4):anneau(o,b+u*(.038*n),Y,v,.181,.019,CORDAGE,BOIS,10)
    o.bloc(q-Y*.069,(4.716,.195,2.022),NOIX,BOIS,axes)
    o.bloc(q+Y*.029,(4.716,.082,1.941),"60803e",MOUSSE,axes)
    c.bloc(q,(5.14,.271,2.293),NOIX,PLEIN,axes)
    for j in range(9):
        x=r.uniform(-2.087,2.087)
        a=q+u*x+v*r.uniform(-.731,.731)
        zar=atan2(u.z,u.x)+r.uniform(-.58,.58)
        if j%3==0:couleur(g,a+Y*.04,zar,r,.516 if bas else .727,(j+k)%6)
        elif j%2==1:roseau(g,a,zar,r,r.uniform(.5,.714) if bas else r.uniform(.876,1.391),k%3)
        else:touffe(g,a,r,r.uniform(.381,.69),zar,True)
    b=q+u*2.453
    pieu(o,b,.716,.097,prof=4.512,dore=True)
    c.fut(b,b+Y*.711,.102,.107,NOIX,PLEIN,8)
    if k%3==1:
        for i in range(4):
            p=b+v*.12+Y*(.807+i*.185)
            o.boule(p,(.083,.114,.082),LAQUE if i%2 else ECRU,ÉMAIL,8,5)
        o.poutre(b,b+Y*1.519,.053,PIN,BOIS)


def parc(g,o,c,p,u,w,d,r,ton):
    """Le dernier carreau s'ouvre sur le chenal des bateaux de service."""
    v=u.cross(Y)
    axes=equerre(u)
    for s in (-1,1):
        for x in (-1,1):
            q=p+u*s*(w-.211)*.5+v*x*(d-.211)*.5
            pieu(o,q,1.187,.142,prof=4.97,dore=True)
            c.fut(q-Y*.414,q+Y*1.193,.156,.143,PIN,PLEIN,9)
            if s==x:
                o.poutre(q,q+Y*2.661,.083,NOIX,BOIS)
                drapeau(o,q+Y*2.186,u*s,v,.627,.922,ton,.237)
        for q,a,b,l in [(p+u*s*w*.5,v,-u,d),(p+v*s*d*.5,u,v,w)]:
            for j in (-1,1):
                f=q+b*j*.128+Y*.037
                o.fut(f-a*l*.5,f+a*l*.5,.123,.123,NOIX if j>0 else PIN,BOIS,9)
            c.bloc(q+Y*.038,(l,.288,.479),PIN,PLEIN,equerre(a))
            n=ceil(l/1.886)
            for k in range(n):
                b0=q+a*l*(k/n-.5)
                e=b0+a*l/n
                cable(o,b0+Y*.67,e+Y*.67,.215,.024,CORDAGE,11)
                if k:
                    pieu(o,b0,.923,.074,prof=4.76,lien=False)
                    c.fut(b0,b0+Y*.93,.087,.094,NOIX,PLEIN,7)
                for j in range(3):
                    t=(j+.5)/3.
                    m=b0.lerp(e,t)+Y*(.674-.86*t*(1.-t))
                    o.fut(m-Y*.824,m,.012,.014,SABLE,BOIS,4)
                    o.boule(m,(.061,.072,.062),ton if j!=1 else ECRU,ÉMAIL,7,5)
    c.bloc(p+Y*.374,(w,.621,d),PIN,PLEIN,axes)
    for k in range(3):
        q=p+u*(k-1)*w*.247+v*.283
        g.pose("jardins","Nenuphar%d"%k,q-Y*.056,r.random()*tau,.631,204)


def maree(g,o,c,r):
    """Garder la pointe de la passe lisible pendant qu'on se rapproche de l'auberge."""
    for i in range(12):
        a=i*pi/6.+pi*.5
        u=radial(a)
        v=u.cross(Y)
        p=point(*claie(i,0.,0.))
        if i not in (1,7,10):
            # Un attribut différent d'une porte à l'autre.
            if i in (0,3,5,8,9):
                sechoir_souple(g,o,c,p+v*4.918-u*3.145,u,i%3,r)
            if i in (4,5,11):
                m=p-v*4.453
                for j in (-1,1):
                    ramee(g,m-u*j*3.312+Y*.959,a+pi,r,(j+i)%6,.798,.676)
                guirlande(o,m-u*4.732+Y*3.731,m+u*4.732+Y*3.731,r,11,.433)
            if i in (2,4,8):
                pavois(o,p+Y*(8.596 if i==4 else (9.198 if i==2 else 7.044))+v*3.889,u,r)
        if i in (1,2,5,11):
            a0=point(*claie(i,4.379,4.361))+Y*3.997
            a1=point(*claie((i+1)%12,-4.379,4.361))+Y*4.161
            guirlande(o,a0,a1,r,6,.366)
        # Chaque carré occupe une tranche du lac. Les viviers laissent
        # entièrement libres les deux ponts, leur escalier et la passe.
        b=(i+.5)*pi/6.
        tangente=radial(b+pi*.5)
        dedans=radial(b)
        centre=point(*bassin_central(0.,0.,1.068))
        if i!=4:
            p=centre+dedans*18.449
            rebord(g,o,c,p,tangente,r,i,True)
            for j in (-1,1):
                n=p+dedans*1.527+tangente*j*1.181-Y*.069
                g.pose("jardins","Nenuphar%d"%((i+j)%3),n,b,r.uniform(.597,.813),141)
        if i in (2,3,5,8,11):
            p=centre+dedans*r.uniform(52.,59.)
            parc(g,o,c,p,tangente,11.947,7.711,r,(CINABRE,LAGON,AZUR,SOUFRE,JADE)[i%5])
            rebord(g,o,c,p-dedans*5.648,tangente,r,i)
        if i in (4,6,9,10):continue
        for j in range(8):
            m=centre+dedans*r.uniform(41.831,46.291)+tangente*r.uniform(-3.188,3.346)
            g.pose("jardins","Nenuphar%d"%(j%3),m-Y*.064,r.random()*tau,r.uniform(.686,1.217),189)
    # Jardins flottants de la grande passe. Les iris de devant restent bas.
    u=radial(ANGLE_PASSE+pi*.5)
    v=radial(ANGLE_PASSE)
    centre=point(*bassin_central(0.,0.,1.069))
    for j in (-1,1):
        for i in range(3):
            p=centre+v*(46.534+6.84*i)+u*j*(6.297+i*1.213)
            rebord(g,o,c,p,v,r,1+i+j,True)
            for k in range(9):
                q=p-u*j*r.uniform(1.239,2.449)+v*r.uniform(-3.832,3.823)-Y*.065
                g.pose("jardins","Nenuphar%d"%((i+k)%3),q,r.random()*tau,r.uniform(.529,.994),215)
        p=centre+v*71.696+u*j*19.778
        parc(g,o,c,p,u,12.531,9.449,r,LAGON if j>0 else LAQUE)
        rebord(g,o,c,p+u*j*8.227,v,r,3)
    # Les mâts guident au travers de la fente. Les sablières prolongent
    # les pontons jusque sous les lames du palier bas.
    a=point(*claie(5,-4.907,-5.641))
    b=point(*claie(4,4.907,-5.641))
    for j,q in enumerate([a,b]):
        ecart=(-1 if j==0 else 1)
        pavois(o,q+Y*(4.304+.142*j),u*ecart,r)
        o.fut(q-Y*.17,q+Y*4.476,.131,.086,NOIX,BOIS,10)
        c.fut(q-Y*.288,q+Y*3.737,.124,.091,NOIX,PLEIN,8)
    guirlande(o,a+Y*4.317,b+Y*4.459,r,11,.583)
