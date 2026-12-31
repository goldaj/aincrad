"""Maisons des verriers du premier méandre.

Dans tout le village, u suit la faîtière, v = u × Y sort de la façade
ouverte sur le puits. Le corps, le pan de bois et les détails de verrerie
sont séparés. Les dimensions utiles des maisons ouvertes restent en mètres.
"""
from fabrique_blender import *
from rovia_palais import caisse_fleurs,stores
from rovia_sylvain import feuille_dor
from rovia_ramees import ramee,arbre,couleur,poterie

TERRASSE=20.542
OUEST=point(-3390.,TERRASSE,-1820.)
MURS=("f7dea7","f7e9ca","f1d8ac","d99368","9ab6ae","d7b573","f3ede1","edbc93","eac680","cf835e","bba873","c7a679")
PANS=("733e28","69392b","70402f","854e32","5f4231","5e3734","77513b","74513a","78382d","773529","955839","7a4427")
VOLETS=("417269","3e847e","3f7381","566e48","8c4739","345c77","bc583c","598367","327175","9f4f38","657a53","466775")
PENTES=("56797d","ad4f32","9c4431","3c6b71","ac513b","42656e","466d73","a25d3d","944132","9c4a34","537477","b5683c")
VERRERIE=("49797e","4bb497","457aab","cc8750","f0c855","ab4530","76457a","427f5f")
ARDOISES=("8c948c","947a5e","958573","b69f81","a59880","b59877")
PRUNE="594032"
CHARBON="3b3028"
PAN="844829"
IVOIRE_PUIS="f2d594"
OCRE="c99955"
ORME="ae6839"
PALE="e8eee0"
AZUR="3f8d90"
LAGON="206262"
PIERRE="d4b992"
BAS="92785c"
BRIQUE="a3523b"
TUYAU="6b5843"
BLEU="568692"
VERRE="78cbbe"
VEINE="dfaa53"


def local(x,z,h=.0):
    return OUEST+X*x+Z*z+Y*h


def verre(o,p,v,teinte,d=.076):
    """Le souffle retient une bulle au bout du col, avec un filet de métal."""
    lot=getattr(o,"souffle",o)
    lot.fut(p+Y*d*.748,p+Y*d*1.72,d*.429,d*.227,teinte,ÉMAIL,9)
    lot.boule(p,(d,d*1.248,d),teinte,ÉMAIL,12 if d>.1 else 8,8 if d>.1 else 5)
    disque(o,p+Y*d*1.741,Y,d*.352,d*.183,OR,LAITON,8)
    if lot is o:o.boule(p+Y*d*.787+v*d*.704,(d*.201,d*.263,d*.216),PALE,LAMPE,5,3)


def chassis(o,detail,p,u,l,h,ton,bois,r,mode=0,traversant=False):
    """Traverse de verre coloré, meneau et deux petits vantaux de bois."""
    v=u.cross(Y)
    axes=(u,Y,v)
    q=p+Y*h*.5
    if not traversant:
        o.bloc(q,(l+.181,h+.21,.16),CHARBON,BOIS,axes)
        o.bloc(q+v*.083,(l-.127,h-.115,.025),"67858d",VITRE,axes)
    else:
        for x in (-.496,.496):
            o.bloc(q+u*(l*x)-v*.094,(.123,h+.111,.367),bois,BOIS,axes)
        o.bloc(p+Y*h-v*.124,(l+.084,.136,.328),bois,BOIS,axes)
        o.bloc(p-v*.117,(l+.066,.069,.336),bois,BOIS,axes)
    o.bloc(p-Y*.081+v*.059,(l+.432,.17,.452),PIERRE,GRÈS,axes)
    o.bloc(p+Y*(h+.111)+v*.048,(l+.333,.179,.261),bois,BOIS,axes)
    for x in (-.496,.496):
        o.bloc(q+u*(l*x)+v*.066,(.106,h+.117,.148),ton,BOIS,axes)
    a=p+Y*h*.715+v*.136
    o.bloc(a,(l,.084,.093),bois,BOIS,axes)
    o.bloc(q+v*.113,(.073,h,.092),bois,BOIS,axes)
    if detail is None:return
    # Verre teinté enchâssé au-dessus du petit bois.
    for j in range(4):
        t=a+u*(j-1.5)*(l*.232)+Y*h*.136
        detail.bloc(t,(l*.229,.215*h,.027),r.choice(VERRERIE),ÉMAIL,axes)
        detail.poutre(t+v*.018+Y*h*.102,t+v*.018-Y*h*.101,.024,VEINE,LAITON)
        if j==1 or j==2:
            q0=t+v*.043
            detail.face([q0-u*l*.067,q0+Y*h*.094,q0+u*l*.067,q0-Y*h*.094],OCRE,LAITON)
    for j in (-1,1):
        a=q+u*l*.242*j+v*.118-Y*h*.142
        detail.bloc(a,(.024,h*.69,.027),OCRE,BOIS,axes)
        for k in (-1,1):
            detail.bloc(a+Y*h*.108*k,(l*.433,.031,.048),bois,BOIS,axes)
    if mode==2: return
    for s in (-1,1):
        a=q+v*.069+u*s*(l*.766+.118)
        detail.bloc(a,(l*.469,h,.114),ton,BOIS,axes)
        if mode==0:
            for j in range(7):
                detail.bloc(a+v*.086+Y*h*(j-3)*.116,(l*.362,h*.086,.081),
                            melange(ton,.891+.12*cos(j*3.13)),BOIS,axes)
        else:
            for x in (-.117,.117):
                detail.bloc(a+u*l*x+v*.072,(l*.224,h-.088,.059),melange(ton,1.+x),BOIS,axes)
            detail.poutre(a-u*s*l*.191-Y*h*.316+v*.111,a+u*s*l*.191+Y*h*.316+v*.111,.074,bois,BOIS)
        for y in (-.357,.357):
            t=a+v*.134+Y*y*h
            detail.bloc(t,(l*.421,.062,.032),CHARBON,FER,axes)
            for x in (-.168,.168): disque(detail,t+u*l*x+v*.024,v,.027,.029,OR,LAITON,6)


def dormant(o,d,p,u,r,ton,bois,w=1.891,h=2.76,ouvert=False):
    v=u.cross(Y)
    axes=(u,Y,v)
    t=p+Y*h
    for s in (-1,1):
        a=p+u*s*(w*.5+.132)
        o.bloc(a+Y*h*.5,(.247,h,.519),bois,BOIS,axes)
        o.bloc(a+Y*.341,(.336,.741,.611),BAS,BLOC,axes)
        o.bloc(a+Y*(h-.219),(.337,.162,.613),OCRE,GRÈS,axes)
        d.bloc(a+Y*1.292+v*.278,(.104,1.138,.061),ton,BOIS,axes)
    o.bloc(t,(w+.724,.376,.616),bois,BOIS,axes)
    d.bloc(t+v*.341,(w+.604,.073,.102),VEINE,LAITON,axes)
    for s in (-1,1):
        t0=p+u*w*.501*s
        gauche=-v if ouvert else -u*s
        avant=u*(-s) if ouvert else v
        axe=equerre(gauche)
        q=t0+gauche*w*.249+Y*h*.457+avant*.089
        o.bloc(q,(w*.491,h*.932,.149),ton,BOIS,axe)
        for j in range(4):
            a=q+gauche*(j-1.5)*w*.116+avant*.083
            d.bloc(a,(w*.113,h*.843,.041),melange(ton,.87+.219*r.random()),BOIS,axe)
        for y in [.178,.678,.917]:
            b=q+Y*h*(y-.477)+avant*.131
            d.bloc(b,(w*.461,.119,.086),bois,FER,axe)
            for j in (-1,0,1):
                disque(d,b+gauche*j*w*.162+avant*.049,avant,.042,.037,OR,LAITON,6)
        b=q+gauche*w*.153+avant*.149-Y*.081
        anneau(d,b,gauche,Y,.103,.024,VEINE,LAITON,12)
        disque(d,b+Y*.119,avant,.074,.079,OR,LAITON,8)
        f=q+Y*.809+avant*.144
        d.face([f-gauche*.296,f+Y*.234,f+gauche*.296,f-Y*.234],AZUR,ÉMAIL)
        d.boule(f+avant*.033,(.079,.081,.084),VEINE,LAITON,7,3)

def rampant(o,d,p,u,w,l,h,t,bois,roux,r,corniche=.677,façade=True,cheminée=True):
    """Le gouttereau regarde la rue. Un léger retroussis casse chaque pan."""
    v=u.cross(Y)
    mat=TUILE if roux else ARDOISE
    longueur=w+corniche*2.
    demi=l*.5+corniche
    def pan(s,x,k):
        creux=.457*(k*(1.-k)) if demi>2 else .17*k*(1.-k)
        bord=(x/longueur*2.)**4
        return p+v*s*(1.-k)*demi+u*x+Y*(k*h-creux+.119*bord)
    for s in (-1,1):
        for j in range(4):
            k1=j*.25
            k2=(j+1)*.25
            for i in range(4):
                x0=longueur*(i-2)*.25
                x1=longueur*(i-1)*.25
                a,b,c,f=pan(s,x0,k1),pan(s,x1,k1),pan(s,x1,k2),pan(s,x0,k2)
                uv=[(x0*.369,k1*demi*.431),(x1*.369,k1*demi*.431),
                    (x1*.369,k2*demi*.431),(x0*.369,k2*demi*.431)]
                o.face([a,b,c,f],t,mat,uv)
                if j==0 or i in (0,3):
                    o.face([q-Y*.125 for q in (f,c,b,a)],bois,BOIS)
        for i in range(4):
            x0,x1=longueur*(i-2)*.25,longueur*(i-1)*.25
            a,b=pan(s,x0,0.),pan(s,x1,0.)
            o.poutre(a-Y*.089,b-Y*.089,.192,bois,BOIS,.123)
            d.poutre(a+v*s*.027,b+v*s*.027,.059,OCRE,GRÈS)
            if s==1:
                a,b=pan(s,x0,1.),pan(s,x1,1.)
                o.fut(a,b,.127,.127,melange(t,1.116),mat,8)
        m=max(6,round(longueur/.295))
        for i in range(m):
            x=(i+.5-m*.5)*longueur/m
            # Les premières tuiles ont un profil, les rangs plus hauts
            # suivent la matière à l'échelle de la maison.
            a=pan(s,x,.0)
            b=pan(s,x,.339/demi)
            d.fut(a+v*.046*s,b,.068,.054,melange(t,.846+.194*r.random()),mat,5)
            if i%2==0 and abs(x)<w*.5:
                d.poutre(a-v*corniche*s-Y*.626,a-Y*.106-v*.076*s,.105,bois,BOIS)
        if façade:
            t0=p+u*s*(w*.5)
            for k in (-1,1):
                for i in range(4):
                    b=pan(k,s*w*.5,i*.25)
                    a=pan(k,s*w*.5,(i+1)*.25)
                    o.face([t0+v*k*(1.-i*.25)*demi-Y*.17,b,a,t0+v*k*(.75-i*.25)*demi-Y*.17],
                           IVOIRE_PUIS,CHAUX)
            for j in range(7):
                x=(j-3)*.214
                t1=t0+u*s*.041+v*x*demi
                o.bloc(t1+Y*h*(1.-abs(x))*.484,(.14,max(.16,h*(1.-abs(x))-.097),.157),bois,BOIS,equerre(u))
                if j in [1,5]:
                    d.poutre(t1-u*s*.013,t1-v*x*demi*.46+Y*h*.547,.123,bois,BOIS)
        for k in (-1,1):
            for i in range(4):
                a=pan(s,k*longueur*.5,i*.25)
                b=pan(s,k*longueur*.5,(i+1)*.25)
                o.poutre(a,b,.192,bois,BOIS)
                d.poutre(a+Y*.093,b+Y*.093,.061,melange(t,1.16),mat)
    if cheminée:
        p0=p+u*r.choice([-1.,1.])*w*.319-v*demi*.371
        h0=h+.384
        o.bloc(p0+Y*h0*.5,(.823,h0,1.127),r.choice(ARDOISES),BLOC,equerre(u))
        for e,q0 in [(1.116,h0-.311),(1.,h0)]:
            o.bloc(p0+Y*q0,(e,.113,1.32),OCRE,GRÈS,equerre(u))
        for i in range(2):
            a=p0+Y*h0+v*(i-.5)*.622
            o.fut(a,a+Y*.77,.193,.247,BRIQUE,TERRE,10)
            disque(o,a+Y*.761,Y,.28,.138,BRIQUE,TERRE,10)
            disque(d,a+Y*.831,Y,.217,.021,CHARBON,GRÈS,10)


def logette(o,d,p,u,r,teinte,bois,couverture,roux,w=2.633):
    v=u.cross(Y)
    t=p-v*.714+Y*.693
    axes=(u,Y,v)
    o.bloc(t,(w,1.386,2.411),teinte,CHAUX,axes)
    for s in (-1,1):
        o.bloc(t+u*w*.458*s+v*1.164,(.144,1.503,.242),bois,BOIS,axes)
    q=p+Y*.178+v*.554
    chassis(o,d,q,u,w*.443,.923,bleu_chassis(teinte),bois,r,2)
    rampant(o,d,t+Y*.749,v,2.377,w,1.482,couverture,bois,roux,r,.279,True,False)


def bleu_chassis(teinte):
    return BLEU if teinte!=MURS[2] else LAGON


def galerie(o,d,p,u,w,bois,ton,r,serre=False):
    """Balustre ajouré, courbe de bois, deux jambettes et poutre sculptée."""
    v=u.cross(Y)
    axes=(u,Y,v)
    p0=p+v*.66
    o.bloc(p0-Y*.129,(w,.244,1.398),bois,BOIS,axes)
    o.bloc(p0+v*.623-Y*.084,(w+.133,.198,.312),ton,BOIS,axes)
    n=ceil(w/1.968)
    for i in range(n+1):
        a=p+u*(i/n-.5)*w
        b=a+v*1.298
        o.poutre(a-Y*1.018,b-Y*.173,.179,bois,BOIS)
        o.bloc(b+Y*.546,(.182,1.153,.187),bois,BOIS,axes)
        d.bloc(b+Y*(1.171),(.237,.093,.233),OCRE,GRÈS,axes)
        if i<n:
            for j in range(5):
                t=b+u*(j+.5)*w/(5.*n)
                if j%2==0:
                    d.bloc(t+Y*.522,(.116,.876,.083),ton,BOIS,axes)
                else:
                    d.poutre(t+Y*.101-u*.186,t+Y*.936+u*.181,.073,ton,BOIS)
                    d.poutre(t+Y*.101+u*.186,t+Y*.936-u*.181,.073,ton,BOIS)
            if serre or i%3==0:
                q=b+u*w/(2*n)+v*.211+Y*.418
                caisse_fleurs(d,q,u,r.choice(("ec5d47","f6c55e","ede7c8","eb94a9")),r,8,w/(n*1.119))
    for h in (.113,1.029):
        o.bloc(p+v*1.298+Y*h,(w+.184,.137,.159),bois,BOIS,axes)
    for j in (-1,1):
        q=p+u*w*.496*j
        for h in (.113,1.029): d.poutre(q+Y*h,q+v*1.31+Y*h,.119,bois,BOIS)
        for i in range(4):
            b=q+v*(i+.33)*.324
            d.bloc(b+Y*.568,(.071,.938,.086),bois,BOIS,axes)

def beffroi(o,d,p,u,k,r,taille=1.):
    """Lanternon vitré au-dessus du four ou de la chambre de séchage."""
    v=u.cross(Y)
    n=8
    for y,h,ra,rb,mat,ton in [(-1.5,1.975,1.436,1.441,BLOC,PIERRE),(.45,.327,1.56,1.47,BOIS,PRUNE),
                              (.711,1.674,1.416,1.381,VITRE,BLEU),(2.34,.317,1.619,1.62,BOIS,PAN),
                              (2.59,.316,2.079,1.768,ARDOISE,LAGON),(2.906,1.238,1.797,.617,ARDOISE,BLEU),
                              (4.132,.936,.629,.114,ARDOISE,LAGON),(5.031,.54,.138,.068,LAITON,OR)]:
        a=p+Y*y*taille
        o.fut(a,a+Y*h*taille,ra*taille,rb*taille,ton,mat,n)
    for i in range(n):
        t=tau*i/n
        a=(u*cos(t)+v*sin(t))*taille
        o.poutre(p+a*1.41+Y*taille*.546,p+a*1.368+Y*taille*2.568,.178*taille,PRUNE,BOIS)
        d.courbe([p+a*2.079+Y*taille*2.593,p+a*1.784+Y*taille*2.941,
                  p+a*.617+Y*taille*4.141,p+Y*taille*5.193],.048*taille,OR,LAITON,6)
    d.boule(p+Y*taille*5.616,(.184,.279,.184),OCRE,LAITON,8,4)


def dimensions(k):
    return 3.769+(3.23 if k not in [3,5,8,11] else 0.), [4.1,3.8,4.7,4.44,3.9,5.2,4.83,4.33,4.,4.7,3.97,5.864][k]


def pans_hauts(o,d,p,u,k,r,w=14.,l=10.4):
    v=u.cross(Y)
    h,h0=dimensions(k)
    axes=(u,Y,v)
    bois=PANS[k]
    ton=VOLETS[k]
    roux=k in [1,2,4,7,8,9]
    teinte=MURS[k]
    q=p+Y*3.769
    if h>4.:
        w+=.492
        l+=.526
        o.bloc(q+Y*1.521,(w,3.487,l),teinte,CHAUX,axes)
        for t,e,c in [(-.201,.267,bois),(.253,.142,OCRE),(.436,.161,bois),(3.069,.237,bois)]:
            o.bloc(q+Y*t,(w+.244,e,l+.208),c,BOIS,axes)
        for i in range(4):
            a=radial(pi*.5*i)
            a=u*a.x+v*a.z
            b=a.cross(Y)
            largeur,profondeur=(w,l) if i%2==0 else (l,w)
            c=q+b*(profondeur*.5+.036)
            nb=4 if i%2==0 else 3
            for j in range(nb+1):
                t=c+a*(largeur*(j/nb-.5))
                o.bloc(t+Y*1.562,(.222,3.221,.218),bois,BOIS,equerre(a))
                d.poutre(t-b*.421-Y*.893,t-Y*.163+b*.183,.183,bois,BOIS)
                if j<nb:
                    t0=t+a*largeur/(2.*nb)
                    if j==0 or j+1==nb or i%2==1:
                        for s in (-1,1):
                            start=t0+a*s*(largeur/(nb*2)-.154)+Y*.506
                            o.poutre(start,start+Y*1.193-a*s*.428,.099,bois,BOIS)
                    if i%2==1 and k%3==0 and j==1:
                        o.poutre(t+Y*.582,t+a*largeur/nb+Y*2.932,.126,bois,BOIS)
                        o.poutre(t+Y*2.932,t+a*largeur/nb+Y*.582,.126,bois,BOIS)
                    else:
                        chassis(o,d,t0+Y*.923,a,1.372,1.693,ton,bois,r,(k+i+j)%3)
                    for s in (-1,1):
                        start=t0+a*s*(largeur/(nb*2)-.124)+Y*2.91
                        d.poutre(start,start-Y*.636-a*s*.527,.116,bois,BOIS)
        if k not in (2,7):
            gal=1.67 if k in [0,1,6] else 1.33
            galerie(o,d,q+v*l*.501,u,w*gal*.455,bois,ton,r,k%2==1)
        if k==2 or k==7:
            for j in (-1,1):
                b=q+v*(l*.5+.296)+u*w*.122*j+Y*.748
                caisse_fleurs(d,b,u,"e95f45",r,8,2.31)
    # toiture de la largeur réelle du dernier niveau
    fait=p+Y*(h-.098)
    rampant(o,d,fait,u,w,l,h0,PENTES[k],bois,roux,r,.713,True,k%4!=3)
    for s in (-1,1):
        a=fait+u*(w*.5+.061)*s
        chassis(o,d,a+Y*h0*.263,-v*s,1.117,1.411,ton,bois,r,2)
    if k in (0,1,4,5,7,9,10):
        for s in (-1,1):
            t=fait+u*w*.247*s+v*l*.349+Y*(h0*.191)
            logette(o,d,t,u,r,teinte,bois,PENTES[k],roux)
    else:
        t=fait+v*l*.393+Y*(h0*.099)
        logette(o,d,t,u,r,teinte,bois,PENTES[k],roux,3.87 if k in (2,3,8) else 4.313)
    if k in (1,5,8,10):
        beffroi(o,d,fait+Y*(h0+.023)+u*w*(.0 if k==1 else -.172),u,k,r,.774 if k==10 else .896)


def entresol(o,d,p,u,k,r,w=14.,l=10.4):
    v=u.cross(Y)
    teinte=MURS[k]
    axes=equerre(u)
    bois=PANS[k]
    ton=VOLETS[k]
    o.bloc(p+Y*1.641,(w,4.096,l),PIERRE if k%4==0 else teinte,BLOC if k%4==0 else CHAUX,axes)
    for h,e,c,dep,mat in [(.305,.864,BAS,.11,BLOC),(.746,.141,PIERRE,.221,GRÈS),
                           (3.311,.312,bois,.24,BOIS),(3.612,.18,OCRE,.509,BOIS)]:
        o.bloc(p+Y*h,(w+dep,e,l+dep),c,mat,axes)
    for i in range(4):
        a=radial(pi*.5*i)
        a=u*a.x+v*a.z
        b=a.cross(Y)
        largeur,prof=(w,l) if i%2==0 else (l,w)
        q=p+b*(prof*.5+.069)
        n=5 if i%2==0 else 3
        for j in range(n+1):
            t=q+a*(largeur*(j/n-.5))
            o.bloc(t+Y*1.88,(.221,3.51,.264),bois,BOIS,equerre(a))
            o.bloc(t+Y*.472,(.367,.886,.404),BAS,BLOC,equerre(a))
            if j<n:
                t0=t+a*largeur/(2.*n)
                if i==0 and j==2:
                    dormant(o,d,t0,a,r,ton,bois)
                    continue
                if k%2==1 and i%2==1 and j==1:
                    d.poutre(t+Y*.764,t+a*(largeur/n)+Y*3.29,.116,bois,BOIS)
                elif i!=0 or j!=0 or k%2==0:
                    chassis(o,d,t0+Y*1.149,a,1.371 if i else 1.587,1.566,ton,bois,r,2)
        if i==0:
            b1=q-a*2.53+Y*2.74
            d.poutre(b1,b1+b*1.183,.079,PRUNE,FER)
            d.poutre(b1-Y*.514,b1+b*.883,.063,ORME,BOIS)
            lanterne(d,b1+b*1.039-Y*.416,a,1.18)
            if k%3==0:
                stores(d,q+Y*3.07,a,5.826,1.628,ton,r,.379)
            elif k%3==1:
                stores(d,q+a*4.21+Y*2.884,a,4.356,1.374,ton,r,.282)
            else:
                q0=q-a*5.18+b*.274+Y*.994
                caisse_fleurs(d,q0,a,r.choice(["df745a","dd9456"]),r,8,1.961)


def pans(sortie):
    g=Fabrique("Pans004","rovia",sortie)
    for k in range(12):
        o=g.lot("colombages","PanBas%d"%k,"Pans",True)
        d=g.lot("ferrures","EtainBas%d"%k,"Verriers",True)
        t=g.lot("pignons","PanHaut%d"%k,"Pentes",True)
        m=g.lot("faiences","EtainHaut%d"%k,"Eclats",True)
        r=Random(471011+k)
        entresol(o,d,Y*.0,X,k,r)
        pans_hauts(t,m,Y*0.,X,k,r)
        for cle,a in [("colombages",o),("ferrures",d),("pignons",t),("faiences",m)]:
            g.ajouter(cle,a)
    g.finir((0.,2.9,0.),22.)
