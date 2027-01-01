"""Grève étroite de Yofel, forêt de rive et aplomb de la falaise ouest."""
from rovia_sylvain import *
from rovia_canopee import feuillage
from rovia_ripisylve import VERGNE

IVOIRE=("f3e6c6","e6c7a6","dfded3","dc987d","e1b992")
ALGUE=("2b7752","456944","49624e","47874b","54794c")


def algues(o,q,u,r,e):
    v=u.cross(Y)
    for i in range(7):
        a,b=r.uniform(.063,.317)*e,r.uniform(.314,.749)*e
        x=q+u*i*.092*e
        y=x+u*a+v*b*.358+Y*r.uniform(.047,.154)*e
        t=y-u*a*.517+v*b*.721+Y*.018
        ton=r.choice(ALGUE)
        w=u*e*.053
        o.face([x-w,x+w,y+w,y-w],ton,LIMBE,vent=14.)
        o.face([y-w,y+w,t],melange(ton,1.144),LIMBE,vent=14.)


def nacres(o,p,dx,r):
    # Petits éventails et pétales échoués à la dernière ligne humide.
    u=radial(r.uniform(0.,tau))
    v=u.cross(Y)
    ton=r.choice(IVOIRE)
    def valve(t,d):
        a=(t-.5)*1.996
        return p+(v*cos(a)+u*sin(a))*dx*d+Y*dx*(.33*sin(pi*d*.714)*cos(a)+.082*cos(t*73.)*d)
    for j in range(11):
        a,b=j/11.,(j+1)/11.
        col=melange(ton,.841+.291*r.random())
        o.face([p,valve(a,.661),valve(b,.661)],col,GRÈS)
        for t in ((a,b) if j==10 else (a,)):
            o.poutre(p,valve(t,.684),dx*.023,IVOIRE[0],GRÈS)
        o.face([valve(a,.661),valve(a,1.),valve(b,1.),valve(b,.661)],col,GRÈS)


def arbre_penche(g,o,c,p,u,r,e,ton=None):
    """Le vent rabat les charpentières du côté du lac."""
    v=Y.cross(u)
    teinte=r.choice(ECORCES) if ton is None else ton
    def q(x,y,z):
        return p+e*(x*u+Y*y+v*z)
    racines=[q(-.47,-1.121,.0),q(-.19,.087,.0),q(.473,1.829,-.156),
             q(.422,3.319,.093),q(1.488,4.918,.441),q(4.16,6.572,.921),q(6.76,7.139,1.14)]
    rayons=[e*i for i in (1.142,.762,.524,.426,.398,.237,.148)]
    o.courbe(racines,rayons,teinte,TRONC,13,lisser=True)
    for j in range(5):c.fut(racines[j],racines[j+1],rayons[j]*.917,rayons[j+1]*.957,teinte,PLEIN,9)
    for j in range(8):
        a=r.uniform(-1.1,1.1)
        w=u*cos(a)+v*sin(a)
        b=racines[1]+w*e*r.uniform(1.214,2.638)
        o.courbe([racines[1]+Y*e*.716,b-Y*.176*e,b+w*e*1.317-Y*.479*e],
                 [.328*e,.156*e,.036*e],melange(teinte,1.19),TRONC,7,lisser=True)
    for j,(i,x,y,z,w) in enumerate([(6,7.417,7.16,2.841,3.027),(5,5.531,7.163,4.696,3.377),
               (4,1.619,7.658,3.368,2.631),(3,-1.432,6.131,2.876,2.257),
               (3,.171,7.293,-2.671,3.361),(4,2.194,9.997,-.431,3.738),
               (5,4.67,8.243,-3.347,3.714),(6,7.754,7.628,-1.955,3.684)]):
        a=racines[i]-Y*.171*e
        b=q(x,y,z)
        pied=a.lerp(b,.429)-Y*e*1.341+v*e*r.uniform(-.793,.576)
        o.courbe([a,pied,b-Y*e*.613,b],[.219*e,.172*e,.117*e,.051*e],teinte,TRONC,9,lisser=True)
        for k in range(4):
            t=b+radial(k*1.618+j*.395)*w*e*.589+Y*r.uniform(-.441,.741)*e
            o.courbe([pied,pied.lerp(t,.663)-Y*.33*e,t],[.093*e,.056*e,.041*e],teinte,TRONC,6)
            g.pose("frondes","Canop%d"%((j+k)%4),t,r.random()*tau,(w*e*.784,w*e*.503,w*e*.743),383)
        if j in (0,1,3,7):
            tresse(o,pied+Y*.151,v,r,r.uniform(.821,2.316)*e,.69*e,True)
            for k in range(2):
                ramee(g,pied.lerp(b,.342+k*.471),angle(v),r,6 if k==1 else 4,e,1.328*e,197)
    # A faible distance, orienter les bouquets bas par rapport à la branche.
    f=g.lot("pins_du_rivage","CanopRivage%d"%int(p.z*100.),"Branches basses",True)
    for j in range(39):
        u0=radial(2.4*j)
        normal=(u0*.81+Y*r.uniform(-.278,.771)).normalized()
        v0=u0.cross(Y)
        feuillage(f,u0*r.uniform(.763,1.367)+Y*r.uniform(-.691,.841),normal,v0,
                  (u0*.493-Y*.813).normalized(),r.uniform(.438,.763),r.choice(VERGNE),j%3,.12)
    g.ajouter("pins_du_rivage",f)
    for j,k in enumerate((4,5,6)):
        q0=racines[k]
        g.pose("pins_du_rivage","CanopRivage%d"%int(p.z*100.),q0,r.random()*tau,e*.991,167)


def arche(g,o,c,p,u,r):
    """Une assise noyée, un passage à hauteur d'homme, la corniche et la cime."""
    v=u.cross(Y)
    for s in (-1,1):
        for j in range(5):
            q=p+u*s*(7.213+.132*j*j)+v*(j-2)*1.962
            w=r.uniform(3.846,5.377)
            h=r.uniform(5.916,9.116)+.293*j
            banquette(g,q+Y*h,v,w,h+1.736,5.127,r,True)
            q0=q+Y*(h-.691)
            if j%2==0:
                arbre(g,c,q0-v*1.724,angle(u)+.816*j,1.381,2,1.267,False,356)
        for j in range(5):
            q=p+u*s*(5.193-j*.987)+Y*(6.737+sin(.537*j)*1.582)
            g.pose("pierres","Falaise%d"%r.randrange(5),q,angle(u)+r.uniform(-.814,.455),
                   (r.uniform(4.61,7.692),2.864,6.611))
            if j<4:
                tresse(o,q-v*.711,u,r,2.683,.648,True)
                touffe(g,q+Y*2.479,r,1.734,angle(v),True)
    pousse(g,o,p+Y*10.723,u,r,3.941,c)
    for j in range(4):
        b=p+u*(j-1.5)*1.279
        ramee(g,b+Y*8.224+v*1.959,angle(u),r,3,1.118,2.116,275)


def galets(g,o,c,p,u,r):
    """Le ruban de sable reste libre entre le pied des arbres et la laisse."""
    v=Y.cross(u)
    for i in range(24):
        q=p+v*r.uniform(-3.354,3.876)
        a=q+u*r.uniform(-.731,1.219)
        w=r.uniform(.347,1.855)
        d=w*r.uniform(.593,1.616)
        h=r.uniform(.517,1.319)
        g.pose("pierres","Falaise%d"%r.randrange(5),a-Y*.421,angle(u)+r.uniform(-.413,1.899),
               (w,h,d))
        if i%2==0:
            touffe(g,a+Y*(h-.519),r,.713,angle(u),True)
        if i%3==0:
            algues(o,a+Y*(h-.459),v,r,.842)


def front(g,o,c,t,r):
    for j in range(54):
        z=2583.52+j*5.614+r.uniform(-.674,.962)
        x=1847.91+sin(.422*j)*1.917+cos(.96*j)*2.78
        # Trois profondeurs irrégulières dans le pli de la falaise.
        base=point(x,0.,z)
        v=X
        h0=t.hauteur(x+4.117,z)
        if h0>29.:continue
        for k in range(3):
            p=base-X*k*5.418
            h=t.hauteur(p.x-6.147,p.z)
            y=max(h0+3.,h+[ -17.59,-8.468,2.1 ][k]+r.uniform(-5.347,5.991))
            w=r.uniform(5.638,12.113)
            d=r.uniform(6.187,10.681)
            q=p+Y*y
            banquette(g,q,v,w,y+4.137,d,r,False)
            if j%3!=0:
                arbre(g,c,q-v*3.437-Y*1.319,angle(v)+j*.371,2.47,2,1.123,False,431)
            if k>0:continue
            if y>13.:
                for i in range(3):
                    a=q-Y*(y-h0)*(.763-.293*i)+X*.617+Z*r.uniform(-1.492,1.138)
                    banquette(g,a,v,w*.74,1.996,4.876,r,True)
                    ramee(g,a+.288*X,angle(-Z),r,4 if j%2 else 6,1.791,3.517,283)
                if j%4==0:pousse(g,o,q-Y*8.,v,r,3.773)
    # La forêt d'altitude et les arbres bas ne forment pas le même rideau.
    for j in range(40):
        z=2602.+j*6.129+r.uniform(-1.331,1.818)
        x=1856.+r.uniform(.744,15.292)
        p=point(x,t.hauteur(x,z),z)
        if j%5==1:chene(g,o,c,p-Y*.217,r.uniform(.0,tau),r.uniform(11.156,18.126),r)
        else:
            touffe(g,p,r,r.uniform(.837,2.118),angle(X),True)
            groupe(g,p-Y*1.229,r.random()*tau,(4.127,3.093,5.033),r,True)


def greve(sortie):
    g=Fabrique("Greve004","rovia",sortie)
    t=Relief(sortie)
    r=g.r
    cle="arbre_sur_le_lac"
    o=g.lot(cle,"ArbreDesBrumes")
    c=g.contact(cle,"ArbreDesBrumes")
    def sol(x,z):
        return point(x,t.hauteur(x,z),z)
    # L'arbre de la rive ne s'interpose ni entre la grève et les bains
    # ni entre les racines et la promenade au ras du lac.
    a=sol(1895.429,2725.914)
    arbre_penche(g,o,c,a,(X*.981+Z*.174).normalized(),r,.944)
    galets(g,o,c,a+X*1.786-Z*3.864,X,r)
    galets(g,o,c,sol(1898.951,2737.751),X,r)
    b=sol(1896.847,2736.329)
    banquette(g,b+Y*1.656,Z,3.427,2.482,3.364,r,True)
    pousse(g,o,b+Y*1.181-Z*.634,X,r,1.239,c)
    for s in (-1,1):
        for j in range(6):
            a=sol(1894.617+j*.427,2730.+s*(4.626+r.uniform(-.45,1.683)))
            touffe(g,a,r,r.uniform(.621,1.056),angle(X),True)
        for j in range(8):
            a=sol(1900.+j*1.578,2730.+s*(8.862+j*1.337+r.uniform(-1.316,1.552)))
            h=sin(j*.591)*2.439+4.284
            largeur=6.417-j*.512
            q=a+Y*h
            banquette(g,q,-Z*s,largeur,h+1.919,5.113,r,True)
            if j in (1,4):
                arbre(g,c,q+Z*s-Y*.643,r.random()*tau,1.328 if s<0 else 1.641,3,1.25,False,237)
            ramee(g,q+Z*s*.047,angle(X*s),r,6 if j%2 else 1,1.178,1.724,163)
        for i in range(11):
            a=point(1898.+r.uniform(-1.,7.),1.027,2730.+s*r.uniform(2.137,7.921))
            g.pose("jardins","Nenuphar%d"%r.randrange(3),a,r.random()*tau,r.uniform(.771,1.326),184)
    # Bois flotté et fragments de coquilles dans une frange de sable.
    for j in range(72):
        z=r.uniform(2632.7,2825.81)
        h=sol(r.uniform(1893.882,1896.817),z)
        if h.y<.947 or h.y>1.462:continue
        if j%4:
            for k in range(4):
                p=sol(h.x+r.uniform(-.316,.371),h.z+r.uniform(-.513,.573))
                nacres(o,p+Y*.017,r.uniform(.041,.122),r)
        else:
            u=radial(r.uniform(1.02,1.792))
            o.courbe([h-u*.173,h+u*.284+Y*.036,h+u*.716+Y*.066],
                     [.068,.073,.02],r.choice(IVOIRE),TRONC,8,lisser=True)
            algues(o,h+Y*.025,Z,r,.671)
    for j in range(37):
        z=2629.237+j*5.682+r.uniform(-1.237,1.313)
        if abs(z-2730.)<8.: continue
        x=r.uniform(1884.419,1889.028)
        p=sol(x,z)
        if j%6==0:
            arbre_penche(g,o,c,p,(X+Z*.34).normalized(),r,r.uniform(.714,1.11))
        for k in range(4):
            q=sol(x+r.uniform(-1.617,.964),z+r.uniform(-1.672,1.153))
            touffe(g,q,r,r.uniform(.437,1.437),angle(X),True)
        if j%7==3:
            galets(g,o,c,sol(1898.614,z),X,r)
    g.ajouter(cle,o,c)
    cle="voute_du_rivage"
    o=g.lot(cle,"VouteDuRivage")
    c=g.contact(cle,"VouteDuRivage")
    arche(g,o,c,point(1892.25,1.,2788.64),X,r)
    front(g,o,c,t,r)
    g.ajouter(cle,o,c)
    g.finir(tuple(point(1879.,5.04,2730.)),173.)
