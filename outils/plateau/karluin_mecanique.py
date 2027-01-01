"""Les bois et ferrures de la mine, des berlines au chevalement.

Les pièces de bois sont cotées suivant leur fil. La portée d'une poutre
prend fin à l'axe du poteau. Les frettes servent de repère aux assemblages.
"""
from karluin_sculpture import *
from karluin_remontee import barriere

MINERAI=("434553","6198a1","638396","4b635f","af8254","4d7174","333c48")
PEAU="825036"
CHOCOLAT="492e2e"
MELÈZE="c58d50"
OXYDE="733e29"
ACIER="495261"
FER_BRUNI="624c47"
FERRURE="262a35"
ÉCLAT="fcbd56"
NICKEL="95c3b4"
CHANT="ecbb74"
PIN="8b5645"
SUREAU="b24529"
PÂTE="d8c5a0"
PETROLE="335d65"


def clou(o,p,v,e=.052,col=BRONZE):
    disque(o,p,v,e,.34*e,FERRURE,FER,8)
    o.fut(p,p+v*(.69*e),e*.78,e*.65,col,LAITON,6)


def frettage(o,p,u,w,h=.21,col=FER_NOIR,plaques=True):
    v=u.cross(Y)
    o.bloc(p,(w+.063,h,w+.063),col,FER,equerre(u))
    if plaques:
        for i,j in [(u,v),(-u,-v),(v,-u),(-v,u)]:
            for s in (-1,1):
                clou(o,p+i*(.29*w*s)+j*(.5*w+.032),j,min(.09,h*.265))


def axe_bois(o,d,p,u,longueur,w,bois=PEAU,base=True):
    v=u.cross(Y)
    o.bloc(p+Y*longueur*.5,(w,longueur,w),bois,BOIS,equerre(u))
    if base:
        o.bloc(p+Y*w*.361,(w*1.23,w*.88,w*1.23),ACIER,FER,equerre(u))
    for t in (w*.82,longueur-w*.32):
        frettage(d,p+Y*t,u,w,w*.31)
    for i,j in [(u,v),(-u,-v),(v,-u),(-v,u)]:
        a=p+i*(.42*w)+j*(.506*w)
        d.poutre(a,a+Y*longueur,w*.041,melange(bois,1.43),BOIS)


def roue(o,p,u,v,r,rayons=10,dents=0,enroulement=False,bois=False):
    """Plan de la roue dans u,v. L'axe et sa goupille apparaissent des deux côtés."""
    n=u.cross(v).normalized()
    m=BOIS if bois else LAITON
    ton=CHENE if bois else BRONZE
    subdivision=max(18,rayons*4)
    for s in (-1,1):
        anneau(o,p+n*(.056*r*s),u,v,.921*r,.067*r,ACIER if enroulement else ton,
               FER if enroulement else m,subdivision)
        anneau(o,p+n*(.099*r*s),u,v,.869*r,.022*r,OR,LAITON,subdivision)
    anneau(o,p,u,v,.787*r,.036*r,FERRURE,FER,subdivision)
    if enroulement: anneau(o,p,u,v,.949*r,.047*r,CHANT,BOIS,subdivision)
    for i in range(rayons):
        a=tau*i/rayons
        q=u*cos(a)+v*sin(a)
        o.poutre(p+q*.134*r,p+q*.926*r,r*.098,ton,m,r*.084)
        for s in (-1.,1.):
            clou(o,p+q*r*.908+n*r*.12*s,n*s,r*.029,CHANT)
    for i in range(dents):
        a=tau*i/dents
        q=u*cos(a)+v*sin(a)
        z=-u*sin(a)+v*cos(a)
        o.bloc(p+q*(1.021*r),(.52*tau*r/dents,r*.148,r*.193),
               BRONZE,LAITON,(z,n,q))
    for rad,ep,c,mat in [(.229,.229,ACIER,FER),(.192,.287,ton,m),(.118,.351,FERRURE,FER),(.07,.387,OR,LAITON)]:
        disque(o,p,n,r*rad,r*ep,c,mat,12)


def charbon(o,d,t,u,longueur,largeur,r,n=48,e=.286):
    v=u.cross(Y)
    for i in range(n):
        x,z=r.uniform(-1,1),r.uniform(-1,1)
        p=t+u*(x*longueur*.458)+v*(z*largeur*.457)+Y*(e*(.75-x*x*.41-z*z*.29))
        w=e*r.uniform(.58,1.23)
        o.boule(p,(w,w*.801,w*.93),r.choice(MINERAI),ROC,5,3,.239)
        if i%7==3:
            d.fut(p,p+Y*(w*1.18)+u*r.uniform(-w,w),.3*w,.02,"67c9bd",ÉMAIL,5)


def rails(o,d,a,b,ecart=1.36,rondins=True):
    l=(b-a).length
    v=(b-a).normalized()
    u=Y.cross(v).normalized()
    if rondins:
        n=max(1,round(l/.721))
        for i in range(n):
            t=a.lerp(b,(i+.5)/n)
            o.bloc(t+Y*.018,(ecart+.312,.057,.167),melange(PEAU,.9+.2*sin(t.x)),BOIS,equerre(u))
            for s in (-1,1):
                z=t+u*(ecart*.5-.093)*s
                disque(d,z+Y*.061,Y,.028,.045,FER_BRUNI,FER,6)
    for s in (-1,1):
        p=u*(s*ecart*.5)
        for h,w,ep,k in [(.051,.128,.057,FER_BRUNI),(.09,.064,.046,ACIER),(.12,.099,.034,"948880")]:
            o.poutre(a+p+Y*h,b+p+Y*h,w,k,FER,ep)


def berline(o,d,c,p,u,r,teinte=SUREAU,minerai=True):
    """Berline de 2,36 m, quatre moyeux de bronze, volant de frein et attelage."""
    v=u.cross(Y)
    o.bloc(p+Y*.761,(2.43,.195,1.526),FERRURE,FER,equerre(u))
    c.bloc(p+Y*.877,(2.36,1.616,1.658),PIERRE,PLEIN,equerre(u))
    for s in (-1,1):
        ch=p+Y*.486+u*.777*s
        disque(o,ch,v,.083,1.81,ACIER,FER)
        for j in (-1,1):
            t=ch+v*.691*j
            disque(o,t,v,.351,.143,ACIER,FER,14)
            disque(d,t+v*.076*j,v,.262,.011,FERRURE,FER,14)
            roue(d,t+v*(.092*j),u,Y,.27,7)
        o.poutre(p+Y*.686+v*.508*s-u*1.241,p+Y*.686+v*.508*s+u*1.241,.106,CHENE,BOIS)
        disque(o,p+Y*.687+u*s*1.236,u,.078,.369,ACIER,FER)
        disque(o,p+Y*.687+u*s*1.428,u,.136,.045,FERRURE,FER)
    for a,b,w,e in [(u,v,1.152,.712),(-u,-v,1.152,.712),(-v,u,.712,1.152),(v,-u,.712,1.152)]:
        t=p+b*e+Y*.852
        for i in range(5):
            q=t+b*(i*.029)+Y*(i*.19+.095)
            o.bloc(q,(2*w+i*.058,.186,.067),melange(teinte,1.+.139*sin(i*2.013)),BOIS,equerre(a))
        for i in (-1,0,1):
            q=t+a*(i*(w-.094))+b*.051
            z=q+Y*.956+b*.126+a*.117*i
            o.poutre(q,z,.092,ACIER,FER)
            for k in (.12,.51,.89):
                clou(d,q.lerp(z,k)+b*.051,b,.036)
        q=t+Y*.947+b*.119
        o.poutre(q-a*(w+.15),q+a*(w+.15),.087,FERRURE,FER)
    t=p+u*1.443+Y*1.431+v*.349
    disque(o,t-u*.122,u,.044,.274,FER_NOIR,FER,9)
    roue(d,t,v,Y,.218,6)
    if minerai:
        o.bloc(p+Y*1.551,(2.25,.211,1.439),MINERAI[0],ROC,equerre(u))
        charbon(o,d,p+Y*1.581,u,2.14,1.285,r,61)
    else:
        o.bloc(p+Y*.886,(2.26,.092,1.45),CHENE,BOIS,equerre(u))


def rambarde(o,c,a,b,ecart=1.81,couleur=CHANT,h=1.068,*,poteau_fin=True):
    """Garde-corps à lisses, pieds et barreaux. Le contact suit la pente."""
    n=max(1,ceil((b-a).length/ecart))
    for j in range(n):
        barriere(o,c,a.lerp(b,j/n),a.lerp(b,(j+1)/n),couleur,h,.062,fin=poteau_fin and j+1==n)


def baladeuse(g,o,d,p,u=X,e=.92,teinte="ffca72",chute=.7,rayon=7.1,force=2.2):
    if chute>.01:
        disque(o,p+Y*chute*.5,Y,.021*e,chute,FERRURE,FER,6)
        anneau(d,p+Y*.36*e,u,Y,.107*e,.024*e,BRONZE,LAITON,12)
    lanterne(o,p,u,e,teinte,FER_BRUNI)
    g.eclairer(p-Y*.098,teinte,rayon,force,.037)
