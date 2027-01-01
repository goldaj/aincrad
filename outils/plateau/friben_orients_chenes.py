"""Abri des Trois Chênes. Un gîte, trois loges ouvertes et les maisons sous ardoise."""
# ruff: noqa: F403,F405
from friben_orients_atelier import *


def puits(m):
    """Le sentier coupe le puits du plan. Margelle et grille affleurent sous un treuil suspendu."""
    o,d=m.o,m.d
    q=m.pied(*CHENES)
    u=radial(radians(62.))
    v=u.cross(Y)
    def pose(p,y):
        return P(p.x,q.y+.036+y*.56,p.z)
    for i in range(32):
        a,b=radial(tau*i/32),radial(tau*(i+1)/32)
        o.face([pose(q,.023),pose(q+b*1.358,.023),pose(q+a*1.358,.023)],"224644",ÉMAIL)
        o.face([pose(q+a*1.267,.034),pose(q+b*1.267,.034),pose(q+b*1.633,.034),pose(q+a*1.633,.034)],
               LIN if i%2 else BLE,GRÈS)
    for i in range(-6,7):
        a=q+u*i*.196
        l=sqrt(1.37**2-(i*.196)**2)
        o.poutre(pose(a-v*l,.049),pose(a+v*l,.049),.033,BASALTE,FER)
        a=q+v*i*.196
        o.poutre(pose(a-u*l,.044),pose(a+u*l,.044),.037,"414036",FER)
    for s in (-1,1):
        p=q+u*5.813*s
        m.bloc(p+Y*2.345,(.549,5.655,.639),NOIX,BOIS,u)
        for h,e,c in ((.196,.684,BASALTE),(.608,.22,MIEL),(3.566,.268,LIÈGE),(4.758,.312,MIEL)):
            o.bloc(p+Y*h,(.763,e,.807),c,GRÈS,equerre(u))
        o.poutre(p+Y*2.876,p-u*2.167*s+Y*4.932,.299,VEINE,BOIS)
        for t in (-1,1):
            o.poutre(p+Y*3.376,p+v*t*1.419+Y*4.921,.187,LIÈGE,BOIS)
        m.feu(p+Y*2.497+v*s*.356,u*s,.972)
    a=q+Y*4.993
    o.poutre(a-u*6.367,a+u*6.367,.418,LIÈGE,BOIS)
    couverture(o,None,a+Y*.213,u,13.964,4.063,1.951,ARDOISE_BLEUE,.773)
    b=a-Y*.679
    for s in (-1,1):
        o.poutre(a+u*.284*s,b+u*.284*s,.116,VEINE,BOIS)
    disque(o,b,u,.447,.321,MIEL,BOIS,14)
    disque(o,b,u,.116,.823,OR,LAITON,10)
    anneau(o,b,v,Y,.444,.061,NOIX,BOIS,19)
    cable(o,b+v*.419,q+u*5.78+v*.413+Y*2.248,.243,.047,LIN,15)
    o.poutre(b-v*.413,b-v*.413-Y*.543,.056,LIN,BOIS)
    seau(o,d,b-v*.413-Y*1.131,IF,.74)
    for k in (21.,151.,305.):
        a=radial(radians(k+50.))
        p=q+a*12.23
        cone(m,m.pied(p.x,p.z,.703),22.247+3.146*cos(k),5.137,1 if k!=151. else 3)


def abri(m,p,u,w,d,k):
    o=m.o
    v=u.cross(Y)
    for s in (-1,1):
        for t in (-1,1):
            a=p+u*s*(w-.362)+v*t*(d-.367)
            m.fut(a,a+Y*3.869,.256,.183,NOIX,TRONC,8)
            for x in (-u*s,-v*t):
                o.poutre(a+Y*2.719,a+x*1.156+Y*3.781,.179,MIEL,BOIS)
        a=p+u*(w-.291)*s
        barriere(m,a-v*(d-.336),a+v*(d-.322))
        banc(o,m.c,a-u*s*1.021,v,4.816,.691,.462,CHENE)
        a=p+v*s*(d-.312)
        o.poutre(a-u*w+Y*3.766,a+u*w+Y*3.766,.317,MIEL,BOIS)
    a=p-v*(d-.322)
    barriere(m,a-u*(w-.247),a+u*(w-.247))
    o.poutre(a+Y*3.762,p+v*d+Y*3.762,.163,NOIX,BOIS)
    couverture(o,None,p+Y*3.887,u,2*w+1.24,2*d+1.25,2.139,ARDOISE_BLEUE,3.349)
    for i in (-2,-1,0,1,2):
        a=p+Y*3.628+v*i*1.264
        o.poutre(a,a-Y*.571,.056,OR,FER)
        lanterne(o,a-Y*.611,u,.967,CHAUD,NOIX)
    for s in (-1,1):
        p0=p+v*(d-.583)+u*2.461*s
        m.fut(p0,p0+Y*.647,.357,.413,LIÈGE,BOIS,8)
        fleurs(o,m.d,p0+Y*.69,1.174,k+s,9)


def cuisine(m,p,u,w,d):
    o=m.o
    v=u.cross(Y)
    # L'âtre occupe un pignon. La circulation centrale dessert les deux côtés du gîte.
    a=p-u*(w-.913)
    m.bloc(a+Y*1.351,(3.143,2.766,1.171),BASALTE,GRÈS,v)
    m.bloc(a+Y*4.293,(1.576,5.897,1.165),BASALTE,GRÈS,v)
    m.bloc(a+Y*.143+u*.584,(3.368,.29,1.349),MIEL,GRÈS,v)
    o.bloc(a+Y*1.776+u*.627,(3.566,.28,.549),LIN,GRÈS,equerre(v))
    o.bloc(a+Y*.871+u*.622,(2.144,1.083,.113),"2a2326",GRÈS,equerre(v))
    for j in range(6):
        b=a+Y*.434+u*.84+v*(j-2.5)*.251
        o.fut(b,b+Y*(.381+.143*sin(j*4.)),.191,.047,"ee9638",LAMPE,7)
    for s in (-1,1):
        o.courbe([a+u*.71+v*.477*s+Y*.307,a+u*1.161+Y*.559,
                  a+u*.958+v*.367*s+Y*.433],.131,NOIX,TRONC,7)
    m.g.eclairer(a+u*1.271+Y*.811,"ff9b4e",6.321,1.574,.069)
    a=p+u*3.871-v*1.493
    t=banc(o,m.c,a,u,3.167,1.147,.793,MIEL)
    banc(o,m.c,a+v*1.198,u,2.913,.527,.452,CHENE)
    for j in (-1,0,1):
        a=t+u*j*.911
        disque(o,a+Y*.036,Y,.248,.076,LIN,ÉMAIL,12)
        disque(o,a+Y*.108+u*.31,Y,.082,.211,SAUGE,ÉMAIL,10)
        o.boule(a+Y*.142,(.193,.089,.148),OCRE,FRUIT,8,4)
        o.poutre(a+v*.313-u*.172,a+v*.312+u*.133,.034,NOIX,BOIS)
    for s in (-1,1):
        a=p+u*3.669*s-v*(d-.931)
        couchage(o,m.d,m.c,a,u,SAUGE if s>0 else CHARDON)
        barriere(m,a-v*.569-u*1.224,a-v*.569+u*1.227,.925)
    for j in (-3,-1,1,3):
        t=p+v*j*.973
        o.poutre(t+Y*3.298-u*6.18,t+Y*3.298+u*6.18,.213,VEINE,BOIS)
        a=t+Y*3.223+u*(1.747 if j>0 else -1.747)
        o.poutre(a,a-Y*.433,.058,NOIX,FER)
        lanterne(o,a-Y*.439,u,1.128,CHAUD,FER_NOIR)
        if abs(j)==1:m.g.eclairer(a-Y*.676,CHAUD,7.236,1.373)
    m.bloc(p+Y*3.546,(2*w,.198,2*d),MIEL,BOIS,u)
    pan(o,p+Y*.021,u,-v,3.484,4.122,CHARDON,ÉTOFFE)
    for i in range(3):
        etoile(o,p+Y*.033+v*(i-1)*1.194,u,-v,.539,LIN,6)


def maison(m,t,k):
    o,d=m.o,m.d
    p=P(t.x,emprise(m.sol,t),t.z)
    u=radial(t.angle)
    v=u.cross(Y)
    w,l=t.largeur*.438,t.epaisseur*.439
    refuge=chalet(t)
    h=4.318 if refuge else 3.466+1.693*(k%4==0)
    # Ajuster la hauteur du soubassement à la dalle la plus basse du quadrillage.
    bas=min(m.sol.hauteur(*t.decalage(w*i,l*j)) for i in (-1,0,1) for j in (-1,0,1))-.234
    m.bloc(p-Y*(p.y-bas)*.5,(w*2,p.y-bas,l*2),BASALTE,GRÈS,u)
    if refuge or t.sorte=="kiosque":
        for j in range(20):
            a=p+v*((j-9.5)*l*.1)
            pan(o,a+Y*.011,u,-v,2*w-.029,l*.1-.012,melange(CHENE,.925+.095*sin(j)),BOIS)
        gradins(o,m.c,[P(*q) for q in perron(m.sol,t)[:2]],2.398,bas=bas-.414,teinte=LIN,
                socle=LIÈGE,nez=MIEL,bord=.089)
    if t.sorte=="kiosque":
        abri(m,p,u,w,l,k)
        return
    col=(MUSC,LIÈGE,VEINE,NOIX,MIEL)[k%5]
    if refuge:
        m.paroi(p+v*(l-.137),u,2*w,h,.266,((-3.9,1.961,.931,2.618),(0.,2.428,0.,2.792),
                                                 (3.9,1.961,.931,2.618)),LIÈGE)
        m.paroi(p-v*(l-.137),u,2*w,h,.266,((0.,2.321,.842,2.713),),LIÈGE)
        for s in (-1,1):
            m.paroi(p+u*s*(w-.163),v,2*l,h,.317,(),LIÈGE)
        for i in (-1,1):
            m.c.bloc(p+v*(l-.137)+u*i*3.9+Y*1.783,(1.981,1.716,.132),NOIX,PLEIN,equerre(u))
        cuisine(m,p,u,w,l)
    else:
        m.bloc(p+Y*h*.5,(2*w,h,2*l),col,BOIS,u)
        a=p+v*(l+.077)+Y*1.313
        o.bloc(a,(1.936,2.612,.133),IF if k%2 else CHARDON,BOIS,equerre(u))
        cadre(o,a+v*.067,u,2.112,2.738,MIEL,BOIS,.123,.143)
        for s in (-1,1):
            disque(d,a+v*.168+u*s*.596-Y*.221,v,.077,.139,OR,LAITON,8)
    for s in (-1,1):
        a=p+u*s*w
        for i in range(round(h/.35)):
            b=a+Y*(.163+.352*i)
            o.fut(b-v*(l+.216),b+v*(l+.216),.181,.175,melange(col,.876+.18*sin(i)),TRONC,8)
        for i in (-1,1):
            b=a+u*(.19*s)+v*i*l*.471+Y*1.776
            croisee(o,d,b,-v*s,1.331,1.587,SAUGE if k%3 else OCRE,volets=1)
        for i in (-1,1):
            b=p+v*l*s+u*i*(w*.629)
            if not (refuge and s<0):
                croisee(o,d,b+v*s*.051+Y*1.779,u*s,1.829 if refuge else 1.493,1.557,
                        (LIERRE,CHARDON,SAUGE,OCRE)[k%4],volets=1)
            if i==1 and s>0:
                t0=b-v*l*s+v*(l+.173)*s
                t0=m.pied(t0.x,t0.z,.051)
                o.fut(t0,t0+Y*.616,.368,.517,OCRE,TERRE,8)
                fleurs(o,d,t0+Y*.578,.756,k,7)
        a=p+v*l*s+Y*(h-.142)
        o.poutre(a-u*(w+.194),a+u*(w+.194),.284,MIEL,BOIS)
        if refuge and s<0:
            cadre(o,a-v*.081-Y*(h-1.771),-u,2.386,1.964,NOIX,BOIS,.193,.231)
            m.c.bloc(a-Y*(h-1.763),(2.372,1.896,.094),NOIX,PLEIN,equerre(u))
        for i in range(-2,3):
            b=a+u*i*w*.421
            d.poutre(b-Y*.479,b+v*s*.446,.153,MUSC,BOIS)
    if refuge:
        for i in (-1,1):
            p0=p+v*(l+.173)+u*1.512*i
            m.feu(p0+Y*2.393,u,1.059)
        o.poutre(p+v*l+Y*3.19-u*2.141,p+v*l+Y*3.19+u*2.141,.267,CHENE,BOIS)
    else:
        p0=p+v*(l+.176)+u*1.474+Y*2.189
        lanterne(d,p0,u,.879,CHAUD,NOIX)
    couleur=("456174","43566d","5c6276","474859")[k%4]
    couverture(o,m.c,p+Y*h,u,2*w+1.117,2*l+1.418,2.978+.661*(k%3),couleur,1.572 if k%2 else 0.)
    a=p+Y*(h+1.971)+u*(-w*.537)-v*.887
    o.bloc(a,(.868,4.206,.771),BASALTE,GRÈS,equerre(u))
    o.bloc(a+Y*2.178,(1.044,.247,1.016),LIN,GRÈS,equerre(u))
    if k%3:
        a=p+Y*(h+.713)+v*(l-.417)
        o.bloc(a,(2.86,1.838,1.987),LIN,CHAUX,equerre(u))
        couverture(o,None,a+Y*.837,v,2.441,3.37,1.108,couleur)
        croisee(o,d,a+v*1.039,u,1.536,1.138,SAUGE,volets=0)


def construire(g,sol,emp):
    m=Site(g,sol,"Puits")
    puits(m)
    m.ajouter()
    for i in (-1,1):
        m=Site(g,sol,"Bourg"+("Nord" if i<0 else "Sud"))
        for k,t in enumerate(emp):
            if (t.z<CHENES[1])!=(i<0):continue
            if t.sorte=="arbre":
                cone(m,m.pied(t.x,t.z,.419),16.7,3.671,0)
            elif t.sorte!="puits":maison(m,t,k)
        m.ajouter()
