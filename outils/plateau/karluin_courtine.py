"""Les trois portes et la ceinture éventrée du vieux château de Karluin.

La silhouette assise sur la hauteur vient du témoin chinois. Le jeu de
piles, les flèches gainées d'ardoise et les écus des fondeurs sont originaux.
"""
from karluin_vieux import *
from karluin_vieux_plan import NORD,SUD,EST,OUEST
from karluin_verger import planter,brassee

ARDOISES=("273345","223443","232938","363144","414358","223743")
AILE="b39977"
ECUS=(GRENAT,VERDIGRIS,"573055","734731")
PENTES=("334344","495046","596545","768556","6f6954")


def fleche(o,d,p,w,h,r,brisee=False):
    # La dalle du 006 est à 108,44 m. Garder de l'air au-dessus du
    # fleuron de 3,486 m, même du côté haut de la terrasse.
    h=min(h,105.614-p.y-3.486)
    if h<4.: raise ValueError("Couronnement trop près de la dalle")
    a=16
    for j in range(5):
        e=h/5.
        bas=p+Y*e*j
        r0=w*(1.-j/5.)**1.25
        r1=w*(1.-(j+1)/5.)**1.25
        if brisee and j>1: break
        o.fut(bas,bas+Y*e,r0+.268,r1+.067,r.choice(ARDOISES),ARDOISE,a)
        couronne(o,bas+Y*.037,r0+.35,.191,OR_FANE if not j else VERDIGRIS,CUIVRE,a)
        for k in range(0,a,2):
            u=radial(tau*k/a)
            t=bas+u*(r0+.311)
            q=bas+Y*e+u*(r1+.103)
            o.poutre(t,q,.159,VERDIGRIS,CUIVRE)
            if j==0:
                g=t.lerp(q,.341)+u*.12
                n=Y.cross(u)
                o.bloc(g,(w*.267,1.709,.721),SUIE,ARDOISE,equerre(n))
                baie(o,g+u*.36-Y*.717,n,w*.116,1.213,ETAIN,r.choice(VERRE),LAMPE)
                o.poutre(g+u*.41+n*.69+Y*.673,g+u*.41+Y*1.434,.149,OR_FANE,LAITON,.723)
                o.poutre(g+u*.41-n*.69+Y*.673,g+u*.41+Y*1.434,.149,OR_FANE,LAITON,.723)
    if brisee:
        for i in range(11):
            a=radial(i*tau/11.)
            o.poutre(p+a*w,p+Y*h*r.uniform(.416,.72)+a*w*.283,.233,CHOCOLAT,BOIS)
        return
    q=p+Y*h
    disque(o,q+Y*.849,Y,.13,2.452,BRONZE,LAITON,10)
    o.boule(q+Y*.237,(.463,.733,.461),OR_FANE,LAITON,12,8)
    o.fut(q+Y*1.94,q+Y*3.486,.241,.011,OR,LAITON,10)


def ronde(g,o,d,c,p,w,h,r,i,toit=True):
    # Le noyau sombre se lit à grande distance. Les façades prennent
    # ensuite leur rythme de contreforts et de croisées à meneaux.
    o.fut(p-Y*1.11,p+Y*h,w,w-.418,r.choice(LITS),BLOC,24)
    c.fut(p-Y*1.11,p+Y*h,w+.086,w-.327,PIERRE,PLEIN,24)
    for y,r0,r1,ep,ton in [(.0,w+1.53,w+.23,3.682,MORTIER),
             (3.344,w+.39,w+.39,.566,ETAIN),(h-3.78,w-.44,w+.72,1.651,MORTIER),
             (h-2.419,w+.78,w+.71,2.341,LITS[3]),(h-.274,w+.81,w+.91,.422,ETAIN)]:
        o.fut(p+Y*y,p+Y*(y+ep),r0,r1,ton,BLOC,24)
        if y<h-4.: c.fut(p+Y*y,p+Y*(y+ep),r0-.06,r1-.06,PIERRE,PLEIN,24)
    n=round(h/9.619)
    for j in range(12):
        v=radial(j*tau/12.)
        u=Y.cross(v)
        q=p+v*w
        for k in range(n):
            h0=4.446+(h-8.377)/n*k
            t=q+Y*h0-v*(h0/h*.413-.089)
            if j%3 or k%2:
                e=r.random()
                baie(o,t,u,1.174,(h-8.377)/n*.684,ETAIN,r.choice(VERRE) if e<.526 else SUIE,
                     LAMPE if e<.526 else VITRE,.046,8)
                d.bloc(t+v*.046,(1.446,.184,.491),CHAINE[(k+j)%4],GRÈS,equerre(u))
            else:
                o.bloc(t+Y*1.679,(.237,2.891,.16),SUIE,FER,equerre(u))
                d.bloc(t+Y*2.176+v*.11,(.739,.196,.146),SUIE,FER,equerre(u))
        if j%3==0:
            t=q+Y*(h-5.041)+v*.771
            o.poutre(t-v*1.364,t,.169,FER_BRUNI,FER)
            flamme(o,t,u,v,1.871,r.uniform(5.17,10.367),ECUS[i%4],AILE,.293)
            if j%2==0:
                lierre(d,q+Y*3.549+v*.451,u,v,r,3.547,2.99,PENTES)
        if toit or r.random()<.57:
            t=q+v*.373+Y*h
            o.bloc(t+Y*1.131,(w*.314,2.243,.873),r.choice(LITS),BLOC,equerre(u))
            o.bloc(t+Y*2.211,(w*.341,.263,1.007),ETAIN,GRÈS,equerre(u))
        if j%2:
            t=q+v*.194
            o.poutre(t,t+Y*(h-2.37)-v*.396,.538,BAZAN,BLOC,1.131)
    if toit:
        b=p+Y*h
        disque(o,b+Y*1.362,Y,w*.693,2.854,BAZAN,BLOC,16)
        fleche(o,d,b+Y*2.714,w*.852,w*r.uniform(2.07,3.213),r,i==3)


def cadran(o,d,p,u,k):
    v=u.cross(Y)
    disque(o,p,v,3.622,.674,MEULE,GRÈS,24)
    disque(o,p+v*.298,v,3.36,.259,SUIE,ÉMAIL,36)
    q=p+v*.465
    for a,e,tons in [(3.344,.067,BRONZE),(2.768,.063,AILE),(2.56,.021,OR),
                     (1.93,.164,VERDIGRIS),(.694,.197,OR_FANE)]:
        anneau(o,q,u,Y,a,e,tons,LAITON,36)
    for i in range(48):
        a=pi*i/24.
        r=u*cos(a)+Y*sin(a)
        w=q+r*3.03
        o.poutre(w-r*.176,w+r*.171,.062 if i%4 else .114,LUMIERE,
                 LAMPE if i%4==0 else LAITON)
        if i%4==0:
            t=q+r*2.303
            disque(o,t,v,.184,.154,OR_FANE,LAITON,8)
            disque(d,t+v*.071,v,.123,.143,ECUS[k],ÉMAIL,8)
    for j in range(2):
        a=(.813,2.137)[j]+k
        r=u*cos(a)+Y*sin(a)
        w=q+v*(.176+j*.211)
        t=w+r*(1.799+j*.867)
        o.poutre(w-r*.621,t,.139,OR,LAITON)
        o.boule(t,(.152,.152,.152),LUMIERE,FEU,8,6)
    o.fut(q,q+v*.872,.549,.301,OR_FANE,LAITON,10)
    disque(d,q+v*.886,v,.276,.079,LUMIERE,LAMPE,9)


def herse(g,o,d,c,p,u,r,k):
    v=u.cross(Y)
    l,h=15.8,20.481
    arc(g,o,d,c,p,u,l,h,6.917,r,lampe=2,large=True)
    t=p+Y*13.994
    for j in range(-6,7):
        a=t+u*j*1.109
        b=a-Y*r.uniform(2.73,6.231)
        o.poutre(a+Y*2.91,b,.246,FER_NOIR,FER)
        o.fut(b,b-Y*.921,.247,.043,ETAIN,FER,6)
        d.bloc(a-Y*2.724,(.442,.263,.421),OR_FANE,LAITON,equerre(u))
    for j in (-1,1):
        a=t-Y*2.439+v*j*.117
        o.poutre(a-u*8.46,a+u*8.46,.261,FER_BRUNI,FER)
        for i in range(13):
            disque(d,a+u*(i-6)*1.109+v*j*.123,v,.103,.119,BRONZE,LAITON,8)
    t=p+Y*h
    bloc(o,c,t+Y*2.634,(28.663,5.291,7.823),LITS[4],BLOC,u,.11)
    for s in (-1,1):
        a=t+v*s*3.934
        cadran(o,d,a+Y*1.332,u*s,k)
        merlons(o,None,a+Y*5.31,u*s,27.71,2.141,.732,MORTIER,11,r=r,pertes=.129)
        for j in (-1,1):
            t0=a+u*(8.539*j)
            o.bloc(t0+Y*.476,(2.196,4.782,1.218),ETAIN,BLOC,equerre(u))
            flamme(o,t0+v*s*1.022+Y*2.339,u*s,v*s,1.871,7.621,ECUS[k],OR_FANE,.297)
            for i in (-1,1):
                q=t0+u*(2.003*i)+Y*.749
                baie(o,q,u*s,.876,2.831,ETAIN,VERRE[3],LAMPE,0.,10)
        for i in range(7):
            a=p+Y*16.81+u*(i-3)*2.141+v*s*3.679
            if (i+k)%3==0: lierre(d,a,u*s,v*s,r,3.11,2.544,PENTES)
    for i in (-1,1):
        a=p+u*i*18.77
        ronde(g,o,d,c,a,6.75,(39.61 if k==0 else 31.782)+i*1.862,r,k*2+int(i>0),
              toit=k==0 or i<0)
        t=p+u*i*9.926+v*5.123
        colonne(o,c,t,1.176,4.306,MORTIER,False,14)
        brasier(g,o,c,t+Y*4.113,1.72,k==1)
        for j in range(3):
            t0=p+v*(3.74-j*3.743)+u*i*8.098
            colonne(o,None,t0,.491,10.644,MEULE,False,10,True)
            lanterne_des_cours(g,o,d,t0-u*i*.476+Y*3.24,v*i,j,.984,k==1,j==1)
    for s in (-1,1):
        for j in range(11):
            q=p+v*((j-5)*1.269)+u*5.06*s+Y*.011
            o.bloc(q,(.712,.029,1.25),ARDOISES[j%5],BLOC,equerre(u))
            disque(d,q+Y*.019,Y,.154,.023,OR_FANE,LAITON,9)

def ruine(o,d,c,a,b,haut,r):
    """Le lit d'attente et les deux pans de la brèche ont une vraie épaisseur."""
    u=(b-a).normalized()
    v=u.cross(Y)
    n=ceil((b-a).length/2.107)
    l=(b-a).length/n
    for i in range(n):
        t=a.lerp(b,(i+.5)/n)
        h=max(.381,round((haut*(1.-((i+.5)/n)**1.471)+r.uniform(-1.7,1.3))/.719)*.719)
        bloc(o,c,t+Y*(h*.5-.24),(l+.017,h+.48,4.114),r.choice(LITS),BLOC,u,.087)
        for k in range(3):
            q=t+v*((k-1)*1.359)+Y*(h+r.uniform(-.041,.16))
            moellon(o,q,l*r.uniform(.713,.999),.592,r.uniform(.81,1.513),u,
                     r.choice(CHAINE),.179,i*3+k)
        for s in (-1,1):
            t0=t+v*s*2.091
            for j in range(max(1,round(h/.88))):
                q=t0+Y*(j+.5)*.844
                moellon(d,q,l-.051,.849,r.uniform(.273,.388),u,r.choice(LITS),.084,i+7*j)
            if i%2==0:
                lierre(d,t0+Y*h,u*s,v*s,r,h*.741,1.637,PENTES,3)
            for k in range(3):
                q=t0+v*s*r.uniform(.57,3.376)+u*r.uniform(-1.,1.)
                h0=r.uniform(.216,.643)
                w=r.uniform(.364,1.664)
                moellon(d,q+Y*.326*h0,w,h0,w*.71,radial(tau*r.random()),r.choice(LITS),.147,k)


def rempart(g,o,d,c,a,b,h,r,indice):
    u=(b-a).normalized()
    v=u.cross(Y)
    l=(b-a).length
    p=a.lerp(b,.5)
    chassis(o,d,c,p,u,l,h,4.366,r,meurtrieres=True)
    for s in (-1,1):
        merlons(o,None,p+v*s*1.847+Y*h,u,l,2.127,.916,BAZAN,r=r,pertes=.231)
    n=max(1,round(l/12.14))
    for j in range(n):
        t=a.lerp(b,(j+.5)/n)
        for s in (-1,1):
            q=t+v*s*2.324
            o.bloc(q+Y*(h*.449),(1.682,h*.921,1.689),LITS[j%6],BLOC,equerre(u))
            o.bloc(q+Y*2.081,(2.142,4.399,2.41),MORTIER,BLOC,equerre(u))
            for y in (1.16,4.314,h*.858):
                o.bloc(q+Y*y,(2.356,.391,2.646),MEULE,GRÈS,equerre(u))
            if (j+indice+s)%3==0:
                q0=q+v*1.148*s+Y*(h*.893)
                flamme(o,q0,u*s,v*s,1.913,h*.416,ECUS[(j+indice)%4],AILE,.344)
                chaine(d,q0+u*.779,q0+u*.779-Y*h*.46,.084)
                lanterne_des_cours(g,o,d,q+v*1.204*s+Y*2.623,u*s,j,1.48,j%2==1)
            else:
                q0=q+v*1.244*s+Y*(h*.871)
                lierre(d,q0,u*s,v*s,r,h*.553,2.061,PENTES,3)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550606)
    cle="herses"
    o,c=paire(g,cle,"Portes")
    d=g.lot(cle,"ProchePortes")
    for k,(x,z,a,b) in enumerate(ARCS):
        herse(g,o,d,c,point(x,COUR,z),point(a,0.,b),r,k)
    g.ajouter(cle,o,d,c)
    cle="courtine"
    o,c=paire(g,cle,"Courtine")
    d=g.lot(cle,"ProcheCourtine")
    def repere(x,z):
        return point(x,COUR,z)
    tour_de_garde(g,o,d,c,repere(OUEST,SUD),13.97,27.34,3,False,True)
    tour_de_garde(g,o,d,c,repere(EST,NORD),13.13,23.64,2,False,True)
    ronde(g,o,d,c,repere(EST,SUD),8.389,41.814,r,3,True)
    ronde(g,o,d,c,repere(OUEST,NORD),9.327,34.213,r,4,False)
    for j,(x,z,t,y,h) in enumerate([
            (1231.,SUD,1268.,SUD,16.414),(1307.,SUD,1340.,SUD,12.82),
            (OUEST,3598.,OUEST,3553.,19.418),(OUEST,3506.,OUEST,3442.,17.816),
            (EST,3492.,EST,3524.,16.942),(EST,3569.,EST,3598.,15.4),
            (1180.,NORD,1231.,NORD,18.678),(1296.,NORD,1340.,NORD,14.211)]):
        rempart(g,o,d,c,repere(x,z),repere(t,y),h,r,j)
    for x,z,t,y,h in [(1268.,SUD,1281.,SUD,16.),(1307.,SUD,1293.,SUD,13.4),
                       (EST,3524.,EST,3544.,17.),(EST,3569.,EST,3558.,13.)]:
        ruine(o,d,c,repere(x,z),repere(t,y),h,r)
    for j,(x,z) in enumerate([(1192.,3569.),(1315.,3582.),(1321.,3449.),(1192.,3468.),
                              (1327.,3522.),(1299.,3473.),(1211.,3482.),(1278.,3587.)]):
        planter(g,j%6,repere(x,z),j*.661,.821+j*.068,3 if j%3 else 4)
    g.ajouter(cle,o,d,c)
    g.finir(repere(1260.,3520.)+Y*17.,135.,appuis=["futaie","plantations"])
