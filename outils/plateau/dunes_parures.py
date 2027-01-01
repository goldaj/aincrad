"""Travail du cuivre et des émaux pour la tour du désert."""
from itertools import pairwise
from fabrique_blender import (
    BLOC, CHAUX, CUIVRE, FER, GRÈS, IVOIRE, LAITON, LAMPE, Lot, X, Y, Z, anneau, atan2, cintre, cos,
    disque, equerre, melange, pale, pi, point, radial, sin, tau, ÉMAIL,
)
from granit_blender import q, cap, guide

NUIT="233244"
BLEU="405c74"
ETAIN="739096"
JAUNE="e6b968"
VERRE="9ce2eb"


def sceau(o,p,u,v,r,metal,lumiere):
    """Les cinq pointes du couvercle sont serties dans un écrou de cuivre."""
    w=u.cross(v)
    disque(o,p,w,.889*r,.062*r,NUIT,FER,10)
    anneau(o,p+w*.034*r,u,v,r,r*.047,metal,CUIVRE,25)
    anneau(o,p+w*.067*r,u,v,.778*r,r*.019,JAUNE,LAITON,25)
    for i in range(5):
        a=tau*i/5
        d=u*sin(a)+v*cos(a)
        e=u*cos(a)-v*sin(a)
        s=p+w*(r*.106)
        pied=s+d*(.107*r)
        bout=s+d*(.947*r)
        for k in (-1,1):
            t=s+d*(.353*r)+e*(k*.196*r)
            o.face([pied,bout,t] if k<0 else [t,bout,pied],JAUNE if k>0 else metal,LAITON)
            o.poutre(bout,t,.022*r,lumiere,LAMPE)
        disque(o,s+d*(.673*r),w,.053*r,.046*r,lumiere,ÉMAIL,7)
    disque(o,p+w*(.158*r),w,.222*r,.182*r,metal,CUIVRE,10)
    o.fut(p+w*(.241*r),p+w*(.383*r),.146*r,.044*r,lumiere,LAMPE,5)



def embleme(o,n,p,u,r,metal,lumiere):
    """Donner au linteau et au battant le même signe de niveau."""
    if n==10:
        sceau(o,p,u,Y,r,metal,lumiere)
        return
    v=u.cross(Y)
    disque(o,p,v,.939*r,.098*r,NUIT,FER,10)
    anneau(o,p+v*(r*.047),u,Y,r,r*.047,metal,CUIVRE,25)
    anneau(o,p+v*(r*.068),u,Y,r*.804,r*.024,JAUNE,LAITON,25)
    def pt(x,y,z=.113):
        return p+(x*u+y*Y+z*v)*r
    def ligne(*pts,clair=False):
        for a,b in pairwise(pts):
            o.poutre(pt(*a),pt(*b),r*(.042 if clair else .067),
                     lumiere if clair else JAUNE,LAMPE if clair else LAITON)
    if n==1:
        ligne((-.452,.518),(.452,.518),(-.452,-.518),(.452,-.518),(-.452,.518))
        ligne((-.197,-.368),(0.,-.223),(.197,-.368),clair=True)
    elif n==2:
        for i in range(2):
            x,y=i*.36-.18,i*.32-.16
            ligne((x-.316,y-.317),(x+.316,y-.317),(x+.316,y+.317),
                  (x-.316,y+.317),(x-.316,y-.317),clair=i==1)
    elif n==3:
        for j in range(3):
            ligne(*[(i*.176,.267*(j-1)+.083*sin(i*1.436)) for i in range(-3,4)],clair=j==1)
    elif n==4:
        disque(o,pt(0,0),v,r*.252,r*.093,lumiere,LAMPE,10)
        for i in range(8):
            ligne(*[(a*sin(tau*i/8),a*cos(tau*i/8)) for a in (.37,.662)])
    elif n==5:
        for i in range(5):
            p0=pt(.487*sin(tau*i/5),.487*cos(tau*i/5))
            o.bloc(p0,(r*.236,r*.236,r*.081),lumiere if i==0 else JAUNE,
                   LAMPE if i==0 else LAITON,equerre(u))
    elif n==6:
        ligne((-.519,-.413),(-.519,.027),(-.188,.027),(-.188,.421),
              (.188,.421),(.188,.027),(.519,.027),(.519,-.413))
        ligne((-.389,-.313),(.389,-.313),clair=True)
    elif n==7:
        for i,k in enumerate((.429,.629)):
            anneau(o,pt(0,-.183),u,Y,k*r,.031*r,lumiere if i else JAUNE,
                   LAMPE if i else LAITON,13,fin=pi)
        ligne((-.583,-.353),(.579,-.353))
        ligne((0,-.29),(.157,.466))
    elif n==8:
        ligne((-.686,0),(0,.369),(.686,0),(0,-.369),(-.686,0))
        disque(o,pt(0,0),v,r*.147,r*.106,lumiere,LAMPE,8)
    else:
        for j,k in enumerate((.427,.682)):
            ligne(*[(k*sin(tau*i/5),k*cos(tau*i/5)) for i in range(6)],clair=j==0)


def portique(o,n,pierre,metal,lumiere):
    h=(2.72,2.77,2.593,2.912,2.616,3.019,2.67,2.862,3.11)[n-1]
    for s in (-1,1):
        p=X*(s*1.365)
        o.taille_douce(p+Y*h*.5,(.296,h,.433),pierre,BLOC,coupe=.056)
        o.fut(p+Y*.341+Z*.181,p+Y*(h-.17)+Z*.181,.081,.064,metal,FER,9)
        for y in (.16,h-.173):
            o.bloc(p+Y*y,(.456,.321,.618),metal,FER)
            o.bloc(p+Y*(y+.156),(.503,.037,.657),JAUNE,LAITON)
        for z in (-.241,.241):
            o.bloc(p+Z*z+Y*.636,(.056,.457,.069),lumiere,LAMPE)
            o.bloc(p+Z*z+Y*(h-.622),(.089,.49,.051),JAUNE,LAITON)
    if n in (1,2,6):
        o.bloc(Y*(h+.139),(3.061,.292,.583),metal,CUIVRE)
        for s in (-1,1):
            for i in range(3 if n==6 else 2):
                o.bloc(Y*(h-.105-.17*i)+X*((.993+.082*i)*s),(.417-.085*i,.174,.519),pierre,BLOC)
        if n==2:
            for i in range(5):
                o.taille_douce(X*(i-2)*.533+Y*(h+.57),(.484,.62,.433),ETAIN,FER)
        else:
            for i in range(1,8):
                p=Y*(h+.139)+X*(i-4)*.287
                o.bloc(p,(.074,.146,.632),lumiere if i%2 else NUIT,LAMPE if i%2 else ÉMAIL)
    else:
        levee=.692+(n%3)*.204
        cintre(o,Y*h,X,Z,1.182,levee,.267,.441,pierre,BLOC,13,claveaux=True,cle=.062)
        for z in (-.228,.228):
            cintre(o,Y*h+Z*z,X,Z,1.238,levee+.056,.039,.045,metal,LAITON,13)
            cintre(o,Y*h+Z*z,X,Z,1.359,levee+.177,.028,.034,lumiere,LAMPE,13)
    for s in (-1,1):
        p=Z*(s*.321)+Y*(h+.223 if n in (1,2,6) else h+levee+.164)
        embleme(o,n,p,X*s,.246,metal,lumiere)


def veilleuse(o,n,metal,lumiere):
    """Pointe de quartz enchâssée dans un étrier ouvert."""
    p=Z*.177
    o.bloc(Z*.047,(.311,.821,.101),NUIT,FER)
    o.poutre(-Y*.386,Y*.064+p,.065,metal,CUIVRE)
    for s in (-1,1):
        disque(o,p+Y*(.287*s),Y,.174,.114,metal,LAITON,6)
        o.fut(p+Y*(.344*s),p+Y*(.513*s),.114,.013,JAUNE,LAITON,6)
    o.fut(p-Y*.263,p+Y*.286,.111,.139,lumiere,LAMPE,5+n%3)
    for i in range(4):
        t=p+radial(tau*i/4)*.149
        o.fut(t-Y*.259,t+Y*.274,.013,.013,metal,FER,6)


def tablette(o,n):
    ton=("b67539","7788a0","b79969","648887")[n]
    o.taille_douce(Z*.05+Y*.837,(1.094,1.667,.134),NUIT,GRÈS)
    o.bloc(Z*.114+Y*.836,(.976,1.498,.061),ton,ÉMAIL)
    for s in (-1,1):
        o.bloc(X*(s*.449)+Z*.16+Y*.846,(.036,1.451,.041),JAUNE,LAITON)
    for y in (.163,1.528):
        o.bloc(Z*.166+Y*y,(.917,.026,.057),JAUNE,LAITON)
    sceau(o,Z*.159+Y*1.028,X,Y,.324,ton,VERRE)
    for i in range(n+2):
        o.bloc(Z*.158+Y*(.288+i*.064),(.547-.069*i,.028,.043),NUIT,CUIVRE)


def banque(mat,plans):
    objets=[]
    def lot(nom):
        o=Lot(nom,groupe="Ornements")
        objets.append(o)
        return o

    guide(lot("Sillage"))
    for j,ton in enumerate(("906345","82685b","587482")):
        o=lot("Plinthe"+str(j))
        o.bloc(Z*.047+Y*.163,(1.,.317,.124),ton,BLOC)
        o.bloc(Z*.074+Y*.391,(1.,.137,.142),NUIT,FER)
        o.bloc(Z*.093+Y*.463,(1.,.027,.121),JAUNE,LAITON)
    for j,ton in enumerate((BLEU,"8d5b41")):
        o=lot("Frise"+str(j))
        for y,w,e,t in ((-.152,.305,.382,ton),(-.346,.112,.235,NUIT),(-.451,.066,.148,JAUNE)):
            o.bloc(Z*e*.463+Y*y,(1.,w,e),t,FER if t==NUIT else BLOC)
        o=lot("Nervure"+str(j))
        o.taille_douce(Y*2.5+Z*.084,(.284,5.,.226),ton,BLOC,coupe=.047)
        for y in (.63,4.35):
            o.bloc(Y*y+Z*.092,(.382,.201,.363),ETAIN,FER)
        for s in (-1,1):
            o.bloc(X*(.071*s)+Y*2.5+Z*.193,(.032,3.59,.036),JAUNE,LAITON)
    for j in range(4):
        tablette(lot("Tablette"+str(j)),j)
    for t in plans:
        d=t["plan"]
        n=d["numero"]
        if n<10:
            portique(lot("Portique"+str(n)),n,d["pierre"],d["metal"],d["lueur"])
            veilleuse(lot("Veilleuse"+str(n)),n,d["metal"],d["lueur"])
    for j in (0,1):
        o=lot("Lapis"+str(j))
        y=1.327 if not j else 2.739
        o.bloc(Z*.037+Y*y,(1.,.317,.079),"2b5665" if not j else BLEU,ÉMAIL)
        for s in (-1,1):
            o.bloc(Z*.079+Y*(y+.156*s),(1.,.037,.048),JAUNE,LAITON)
        for s in (-1,1):
            o.poutre(Y*y+Z*.084+X*(.484*s),Y*(y+.104)+Z*.084,.031,ETAIN,CUIVRE)
            o.poutre(Y*y+Z*.084+X*(.484*s),Y*(y-.104)+Z*.084,.031,JAUNE,LAITON)
    o=lot("Emaille")
    o.taille_douce(Z*.082+Y*1.912,(.24,2.964,.221),BLEU,GRÈS,coupe=.056)
    for y in (.651,1.323,2.272,3.257):
        o.bloc(Z*.108+Y*y,(.314,.137,.248),JAUNE,LAITON)
    sceau(o,Z*.224+Y*2.293,X,Y,.291,ETAIN,VERRE)
    o.fut(Z*.204+Y*2.691,Z*.204+Y*3.121,.031,.019,"649297",LAMPE,6)
    return [o.finir(mat) for o in objets]


def decoupe(g,a,b,couleur):
    """Les deux fentes occidentales se répondent. La baie est donne sur l'eau."""
    if abs(a.x-b.x)>.001:
        return False
    source=abs(a.x-4.5)<.001
    vif=source or min(abs(a.x+10.3),abs(a.x+15.778))<.001
    z,r=(5.833,1.778) if source else (1.763,1.131)
    if not vif or not min(a.z,b.z)<z-r<z+r<max(a.z,b.z):
        return False
    u=(b-a).normalized()
    v=u.cross(Y)
    p=point(a.x,0,z)
    axes=equerre(u)
    bas,haut=1.036,2.284
    for A,B,h0,h1 in ((a,p-u*r,0,g.h),(p+u*r,b,0,g.h),(p-u*r,p+u*r,0,bas),
                      (p-u*r,p+u*r,haut,g.h)):
        g.base.face([A+Y*h0,B+Y*h0,B+Y*h1,A+Y*h1],couleur,CHAUX)
    for y in (bas,haut):
        g.s.bloc(p+Y*y,(r*2+.321,.156,.468),ETAIN,FER,axes)
        g.s.bloc(p+Y*y+v*.241,(r*2+.332,.039,.037),JAUNE,LAITON,axes)
    for s in (-1,1):
        g.s.taille_douce(p+u*(s*r)+Y*1.65,(.137,1.277,.311),g.metal,GRÈS,axes)
    if source:
        for i in (-2,-1,1,2):
            t=p+u*(.547*i)
            g.s.fut(t+Y*bas,t+Y*haut,.026,.019,ETAIN,CUIVRE,8)
    return True


def impostes(g):
    o=g.s
    p=Y*4.178
    for i in range(10):
        u=radial(tau*i/10)
        v=u.cross(Y)
        a=p+u*1.787
        y=.745+.361*cos(i*4*pi/5)
        o.fut(a+Y*(g.h-p.y),a-Y*y,.036,.034,ETAIN,FER,7)
        o.fut(a+Y*.336,a-Y*(y-.173),.087,.136,g.metal,CUIVRE,8)
        o.fut(a-Y*(y-.196),a-Y*y,.122,.247,JAUNE,LAITON,8)
        disque(o,a-Y*y,Y,.172,.037,g.lueur,LAMPE,8)
        o.poutre(a,p+Y*.606,.054,g.metal,CUIVRE)
        for k in range(4):
            q0=u*(1.747+k*.253)+Y*.011
            pale(o,q0,v,u,.222-.034*k,.186,JAUNE if k==1 else g.metal,LAITON)
    anneau(o,p,X,Z,1.791,.077,g.metal,CUIVRE,30)
    sceau(o,p+Y*.446,X,Z,1.102,g.metal,g.lueur)
    g.feu(p-Y*1.17,g.lueur,7.88,2.345)


def cubes(g):
    o=g.s
    p=point(0,.012,-17)
    for i in range(12):
        a=pi*(i+.504)/12
        u=radial(-a)
        v=u.cross(Y)
        for j in range(2):
            b=p+u*(1.538+.574*j)
            o.bloc(b,(.509,.018,.361+.133*j),IVOIRE if (i+j)%3 else "edcc96",GRÈS,equerre(u))
    for k in (-1,1):
        b=point(-7+1.173*k,3.456,8-.619*k)
        axes=equerre(radial(.283*k))
        o.taille_douce(b,(1.292,1.296,1.291),"b58965",GRÈS,axes,coupe=.088)
        for i in range(4):
            v=radial(.283*k+i*pi/2)
            u=Y.cross(v)
            sceau(o,b+v*.655,u,Y,.448,g.metal,g.lueur)
            a=b+v*.445+u*.44
            o.fut(a+Y*.566,point(a.x,g.h,a.z),.018,.021,ETAIN,FER,6)
        o.bloc(b-Y*.656,(1.099,.044,1.096),g.lueur,LAMPE,axes)
        g.feu(b-Y*1.031,g.lueur,5.626,1.447)
    g.feu(p+Y*2.345,g.lueur,6.771,2.013)


def citerne(g):
    o=g.s
    for x,z,w,d,y in ((3.338,5.833,2.331,4.217,2.476),(-13.039,1.763,5.492,2.262,2.281)):
        p=point(x,0,z)
        o.bloc(p+Y*y,(w,.177,d),BLEU,BLOC)
        o.bloc(p+Y*.998,(w,.129,d),NUIT,BLOC)
        for s in (-1,1):
            o.bloc(p+Z*(s*d*.502)+Y*1.689,(w,1.639,.146),BLEU,BLOC)
    o.bloc(point(2.16,1.637,5.833),(.187,1.732,4.372),NUIT,GRÈS)
    pale(o,point(3.355,1.079,5.833),Z,X,4.092,2.112,"267592",ÉMAIL)
    a=point(2.441,1.936,5.833)
    o.fut(a-X*.195,a+X*.082,.096,.124,ETAIN,FER,8)
    for s in (-1,1):
        p=a-X*.174+Z*(.907*s)-Y*.166
        sceau(o,p,-Z,Y,.512,"729ab3","3a768f")
        for j in range(4):
            q0=p+Z*(s*.191*j)
            o.poutre(q0-Y*.615,q0-Y*(.168+.053*j),.051,JAUNE,LAITON)
    o.courbe([a+X*(.075+.688*t)-Y*(.856*t*t) for t in (0.,.2,.4,.6,.8,1.)],
             .024,VERRE,LAMPE,7,lisser=True)
    for k in range(4):
        anneau(o,a+X*.759-Y*.848,X,Z,.129+.119*k,.009,"8cd9e7",ÉMAIL,17)
    g.feu(point(3.25,1.972,5.774),VERRE,4.222,1.686)
    g.feu(point(-12.422,1.99,1.729),g.lueur,5.477,1.221)


def puits(g):
    for (x,z,r),boucle in zip(((0,-11,1.706),(0,7,1.952)),g.b["trappes"][1:]):
        p=point(x,0,z)
        for a,b in pairwise(boucle):
            g.s.face([q(a,g.h),q(b,g.h),q(b,8.967),q(a,8.967)],g.pierre,BLOC)
        disque(g.s,p+Y*8.962,Y,r+.031,.069,g.lueur,LAMPE,48)
        for y in (g.h-.141,g.h+.515,8.707):
            anneau(g.s,p+Y*y,X,Z,r-.09,.086,g.metal,FER,48)
        for i in range(12):
            u=radial(tau*i/12)
            g.s.poutre(p+Y*8.823,p+u*r+Y*8.674,.071,g.metal,FER)
            g.s.poutre(p+u*(r-.491)+Y*.013,p+u*(r+.367)+Y*.013,.023,g.metal,LAITON,.061)
        g.feu(p+Y*4.665,g.lueur,8.854,4.663)
        anneau(g.s,p+Y*.017,X,Z,r,.023,ETAIN,LAITON,48)


NICHES=((0,-20.5,X),(18.5,-5,Z),(13.5,8,Z),(0,18,-X),(-13,9,-Z))
MIROIRS=((3.5,-2.262,Z,2.214),(3.5,.861,Z,3.319),(.615,2.5,-X,4.217))


def reserve(n,p):
    sites=NICHES if n==5 else MIROIRS if n==8 else ()
    return any((point(x,0,z)-p).length<2.31 for x,z,*_ in sites)


def niches(g):
    o=g.s
    for i,(x,z,u) in enumerate(NICHES):
        v=u.cross(Y)
        p=point(x,2.145,z)
        axes=equerre(u)
        o.bloc(p+v*.063,(2.57,2.57,.133),NUIT,BLOC,axes)
        for k in (-1,1):
            o.taille_douce(p+u*(1.334*k)+v*.208,(.217,2.888,.381),g.pierre,BLOC,axes)
            o.bloc(p+Y*(1.334*k)+v*.197,(2.513,.237,.396),g.pierre,BLOC,axes)
            o.bloc(p+u*(1.19*k)+v*.236,(.059,2.402,.225),JAUNE,LAITON,axes)
            o.bloc(p+Y*(1.19*k)+v*.235,(2.287,.064,.24),JAUNE,LAITON,axes)
        g.c.bloc(p+v*.198,(2.9,2.872,.368),NUIT,BLOC,axes)
        t=(i+1)*pi/5
        a,b=u*cos(t)+Y*sin(t),-u*sin(t)+Y*cos(t)
        sceau(o,p+v*.177,a,b,.959,g.metal,g.lueur)
        g.feu(p+v*.783,g.lueur,5.749,1.746)


def nef(g):
    for i in range(5):
        a=point(1,0,-1.742-i*.883)
        for j in range(3):
            y=g.h-.569-i*.239-j*.382
            g.s.bloc(a+Y*y,(2.565-j*.334,.447,.64),g.pierre if j<2 else NUIT,BLOC)
            g.s.bloc(a+Y*(y-.231),(2.522-j*.338,.029,.054),g.lueur,LAMPE)
        for s in (-1,1):
            p=a+X*(s*1.193)
            g.s.bloc(p+Y*.093,(.113,.088,.728),g.lueur,LAMPE)
            if i%2==0:
                g.feu(p+Y*.376-X*(s*.147),g.lueur,3.614,.887)
    # Poutres de la salle basse aux quatre passages.
    for i in range(9):
        x=(i-4)*.881
        g.s.bloc(point(x,2.875,12.),(.851,.531,6.04),g.pierre if i%2 else BLEU,BLOC)
        if i%2:
            g.s.bloc(point(x,2.598,12.),(.084,.032,5.876),g.lueur,LAMPE)
    g.feu(point(0,2.26,12.),g.lueur,6.09,1.517)


def cadran(g):
    for z,r in ((5.,2.068),(14.,2.595)):
        p=point(-5,.014,z)
        for i in range(21):
            a=pi*(i+.48)/21
            u=radial(-a)
            for k in range(2):
                distance=r-.353*k
                if i==19 and k==1:
                    continue
                g.s.bloc(p+u*distance,(.303,.019,distance*.141),
                         "186189" if (k+i)%2 else "5394ad",ÉMAIL,equerre(u))
            g.s.poutre(p+u*(r-.205),p+u*(r-.79 if i%5==0 else r-.586),.026,JAUNE,LAITON)
        for j in range(6):
            if j!=4:
                g.s.bloc(p+X*((j-2.5)*.597),(.574,.018,.114),g.metal,LAITON)
        y=p+Y*3.721
        g.s.fut(y+Y*1.649,y-Y*.832,.341,.015,g.metal,CUIVRE,5)
        for k in range(5):
            u=radial(tau*k/5)
            g.s.poutre(y+u*1.439+Y*1.976,y+u*.14,.031,ETAIN,FER)
        anneau(g.s,y,X,Z,1.277,.035,VERRE,LAMPE,32)
        g.feu(y-Y*.662,g.lueur,6.731,2.546)


def miroirs(g):
    o=g.s
    p=point(1.279,0,.587)
    g.c.bloc(p+Y*g.h*.5,(.799,g.h,.789),NUIT,BLOC)
    o.taille_douce(p+Y*g.h*.5,(.783,g.h,.783),BLEU,ÉMAIL,coupe=.13)
    for i in range(4):
        u=radial(pi*i/2)
        v=u.cross(Y)
        o.fut(p+v*.417+Y*.192,p+v*.417+Y*5.84,.071,.047,JAUNE,LAITON,8)
        sceau(o,p+v*.514+Y*2.347,u,Y,.268,g.metal,g.lueur)
    for y in (.244,5.8):
        o.bloc(p+Y*y,(1.107,.457,1.107),ETAIN,FER)
    for x,z,u,h in MIROIRS:
        v=u.cross(Y)
        a=point(x,0,z)
        axes=equerre(u)
        o.bloc(a+v*.06+Y*h*.5,(1.894,h,.129),"577c90",ÉMAIL,axes)
        for s in (-1,1):
            o.fut(a+u*(s*.866)+v*.194,a+u*(s*.866)+v*.194+Y*h,
                  .118,.092,ETAIN,CUIVRE,9)
            o.bloc(a+u*(s*.656)+v*.134+Y*h*.5,(.025,h,.039),g.lueur,LAMPE,axes)
        cintre(o,a+v*.216+Y*h,u,v,.763,.759,.191,.267,g.metal,LAITON,11,claveaux=True)
        g.feu(a+Y*(h-.214)+v*.732,g.lueur,4.645,1.207)
    for ix in range(8):
        for iz in range(8):
            b=point((ix-3.5)*.844,.005,(iz-3.5)*.844-1.)
            pale(o,b,Z,X,.829,.829,"506c80" if (ix+iz)%2 else "688899",ÉMAIL)


def pentagones(g):
    o=g.s
    points=[radial(tau*i/5-pi/2)*3.212 for i in range(5)]
    for i,(a,b) in enumerate(pairwise(points+[points[0]])):
        p=(a+b)*.5
        u=(b-a).normalized()
        v=u.cross(Y)
        o.bloc(p+Y*4.616,(3.757,2.806,.216),NUIT,FER,equerre(u))
        for t in (3.321,5.921):
            o.bloc(p+Y*t,(3.757,.074,.297),JAUNE,LAITON,equerre(u))
        sceau(o,p+Y*4.602+v*.137,u,Y,1.021,g.metal,g.lueur)
        for k in range(i+1):
            disque(o,p+Y*3.562+v*.152+u*((k-i*.5)*.217),v,.056,.076,g.lueur,LAMPE,6)
        o.fut(a+Y*3.071,a+Y*g.h,.109,.064,ETAIN,FER,9)
        o.poutre(a+Y*.016,b+Y*.016,.021,g.metal,LAITON,.121)
    g.feu(Y*3.212,g.lueur,8.231,3.414)


def chambre(g):
    """Cinq pointes au plafond. Le cercle du colimaçon reste entièrement libre."""
    o=g.lot("VoieLactee")
    h=g.h
    rayons=[radial(tau*i/5-pi/2) for i in range(5)]
    argent="91a4b9"
    lueur="b9dcf3"
    for i,(a,b) in enumerate(pairwise(g.b["limites"][0])):
        a,b=q(a),q(b)
        u=(b-a).normalized()
        v=u.cross(Y)
        p=(a+b)*.5
        axes=equerre(u)
        # Chaque pan reçoit sa grande table mate et ses cannelures latérales.
        for y,w,e,t in ((.394,.77,.353,BLEU),(.864,.108,.438,ETAIN),
                        (13.967,.523,.296,BLEU),(15.523,1.56,.711,NUIT)):
            o.bloc(p+Y*y+v*(e*.374),((b-a).length-.124,w,e),t,BLOC,axes)
        g.c.bloc(p+v*.112+Y*.42,((b-a).length,.872,.321),BLEU,BLOC,axes)
        for k in range(-4,5):
            m=p+u*(2.741*k)
            y=11.578-.649*abs(k)
            o.bloc(m+Y*(y*.5+1.)+v*.052,(2.671,y,.104),melange(g.pierre,.938-.071*abs(k)),BLOC,axes)
            if k:
                o.taille_douce(m+Y*(y*.5+1.)+v*.165,(.361,y,.237),BLEU,GRÈS,axes,coupe=.084)
                o.bloc(m+Y*(y*.5+1.)+v*.286,(.063,y-.337,.037),argent,LAITON,axes)
            for s in (-1,1):
                o.bloc(m+Y*1.472+u*(s*1.025)+v*.117,(.207,.826,.059),NUIT,FER,axes)
        for s in (-1,1):
            t=p+u*(s*4.388)+v*.117
            o.fut(t+Y*1.054,t+Y*9.382,.257,.152,NUIT,FER,10)
            o.fut(t+Y*2.845+v*.203,t+Y*6.546+v*.203,.047,.021,"668cad",LAMPE,7)
            o.poutre(t+Y*9.368,p+Y*12.642+v*.127,.331,NUIT,BLOC)
        sceau(o,p+Y*7.151+v*.229,u,Y,2.214,BLEU,"6f99b2")
        g.feu(p+v*3.661+Y*6.415,"779dd2",9.44,2.622)
        # Raccord du dessin au joint des cinq parois.
        d=rayons[i]
        e=d.cross(Y)
        pointe=d*(26.3*.78)+Y*(h-.231)
        milieu=d*11.168+Y*(h-.724)
        racine=d*6.316+Y*(h-.441)
        for s in (-1,1):
            f=radial(tau*(i+s*.5)/5-pi/2)
            coude=f*(26.3*.78*cos(2*pi/5)/cos(pi/5))+Y*(h-.496)
            for tri,ton in (([pointe,milieu,coude],argent if s>0 else "657c9b"),
                            ([milieu,racine,coude],BLEU if s>0 else "557793")):
                if s<0:
                    tri.reverse()
                o.face(tri,ton,ÉMAIL)
            o.poutre(coude,pointe,.176,argent,FER)
            o.poutre(coude-Y*.092,pointe-Y*.092,.072,lueur,LAMPE)
            o.poutre(coude,racine,.104,ETAIN,CUIVRE)
            o.poutre(coude-Y*.073,racine-Y*.073,.038,"719bbb",LAMPE)
            o.poutre(d*5.647+Y*.015,f*8.647+Y*.015,.019,ETAIN,FER,.054)
            o.poutre(f*8.647+Y*.017,d*19.716+Y*.017,.022,ETAIN,FER,.079)
            for j in range(9):
                t=d*(9.727+1.027*j)+e*((.171+.163*(8-j))*s)+Y*(h-.841+.044*j)
                disque(o,t,Y,.119-.007*j,.046,"819dba",LAMPE,6)
        o.poutre(milieu-Y*.034,pointe-Y*.048,.065,lueur,LAMPE)
        o.poutre(milieu,racine,.118,argent,CUIVRE)
        for j in range(4):
            t=d*(5.937+j*.621)+Y*(h-.578)
            o.fut(t,t-Y*(1.171-.152*j),.173,.024,argent,FER,5)
            disque(o,t-Y*(1.116-.152*j),Y,.073,.131,"6c91aa",LAMPE,5)
        g.feu(d*9.724+Y*12.936,"8cbded",12.824,3.519)
    # Les deux pentagrammes suivent exactement l'ordre et les rayons du lecteur.
    for j,k in enumerate((.78,.6084)):
        pts=[rayons[i]*(26.3*k)+Y*(h-.932-.109*j) for i in (0,2,4,1,3,0)]
        for a,b in pairwise(pts):
            o.poutre(a,b,.063 if not j else .045,lueur if not j else "749cbf",LAMPE)
            disque(o,a,Y,.137,.106,argent,CUIVRE,5)
    # Anneaux décentrés sur l'échappée haute de l'escalier.
    for r,y,e,t,m in ((4.644,h-.176,.129,BLEU,FER),(4.617,h-.342,.028,lueur,LAMPE),
                      (5.466,.023,.032,ETAIN,FER),(13.477,.024,.036,ETAIN,FER)):
        anneau(o,Y*y,X,Z,r,e,t,m,80)
    g.feu(point(0,7.636,9.361),g.lueur,14.812,3.245)
    g.feu(point(0,7.138,-7.442),"82a1c8",14.162,2.56)



def frises_rondes(g):
    """Réserver les interruptions de la couronne aux vraies brèches du plan."""
    salles=[(point(x,0,z),w*.5,style) for x,z,w,h,style in g.d["pieces"]
            if style in ("rot","up","down")]
    for boucle in g.b["limites"]:
        for a,b in pairwise(boucle):
            A,B=q(a),q(b)
            l=(B-A).length
            if not .13<l<.55:
                continue
            p=(A+B)*.5
            u=(B-A).normalized()
            for centre,r,style in salles:
                if max(abs((A-centre).length-r),abs((B-centre).length-r))>.002:
                    continue
                no=round(atan2((p-centre).z,(p-centre).x)*24/pi+.5)%48
                if no%4==0 and style=="rot":
                    g.pose("Emaille",p,cap(u))
                g.pose("Lapis"+str(int(style!="rot")),p,cap(u),(l,1.,1.))
                break


def decoration(g):
    if g.n<10:
        frises_rondes(g)
    (impostes,cubes,citerne,puits,niches,nef,cadran,miroirs,pentagones,chambre)[g.n-1](g)
