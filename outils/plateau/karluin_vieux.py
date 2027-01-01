"""Les voûtes du château de Karluin, de la herse aux ateliers enfouis.

Bandeaux de fonte, lits de blocs jaunis et petits jours en cuivre. Un
profil de passage peut servir de poterne, d'arc de décharge ou de fenêtre.
"""
from karluin_paliers import *
from karluin_vieux_plan import COUR, CLEFS, CLOCHE, LOGE, RUE, ARCS, GRANDE, DESCENTE, ROTONDE
from karluin_bastion import tour as tour_de_garde

BAZAN="393744"
SUIE="222433"
MORTIER="62545b"
ETAIN="8d8584"
LUMIERE="ffc279"
SEL_BLEU="8ce4e2"
PAVES=("54495c","645c68","7e7273","6e6575","5b5163","473f50")
LITS=("45424e","554b53","4e5168","3d3c4b","373848","56505a","474960")
CHAINE=("ceb88c","968575","ad9682","9a8b81")
VERRE=("964834","e59953","78413b","ea9041","f8c477","562544","576477")
OR_FANE="b39467"
GRENAT="6e263b"
VERDIGRIS="316163"
ECORCE="463237"
MEULE="afa091"


def lanterne_des_cours(g,o,d,p,u,k=0,e=1.,froid=False,actif=True):
    v=u.cross(Y)
    q=p+v*.646*e
    o.poutre(p-v*.116*e+Y*.683*e,q+v*.127*e+Y*.683*e,.089*e,FER_NOIR,FER)
    d.poutre(p-v*.113*e+Y*.131*e,q-v*.067*e+Y*.681*e,.041*e,OR_FANE,LAITON)
    disque(o,p+Y*.441*e,v,.164*e,.084*e,FER_NOIR,FER,10)
    disque(o,q+Y*.436*e,Y,.022*e,.489*e,BRONZE,LAITON,7)
    col=SEL_BLEU if froid else VERRE[(1,3,4)[k%3]]
    lanterne(d,q,u,e,col,FER_NOIR)
    if actif: g.eclairer(q+v*.343*e,col,8.17*e,2.142*e,.031)


def chaine(d,a,b,rayon=.112,n=None,teinte=FER_BRUNI):
    v=(b-a).normalized()
    u=v.cross(X if abs(v.x)<.61 else Z).normalized()
    w=u.cross(v)
    n=n or max(2,round((b-a).length/(rayon*2.71)))
    h=(b-a).length/n
    for j in range(n):
        p=a.lerp(b,(j+.5)/n)
        anneau(d,p,u if j%2 else w,v,rayon,.232*rayon,teinte,FER,10,rayon_v=h*.676)


def nervures(o,d,p,u,l,h,tons,jour=False):
    v=u.cross(Y)
    for s in (-1,1):
        a=p+u*s*(l*.5-.212)
        disque(o,a+Y*h*.5,Y,.142,h,tons[1],GRÈS,9)
        for t in (0.,h-.197):
            d.bloc(a+Y*(t+.094),(.427,.188,.406),tons[0],GRÈS,equerre(u))
    if jour:
        baie(o,p+Y*.711,u,l*.574,h*.74,tons[1],VERRE[3],LAMPE,0.,10)
        for j in (-1,1):
            t=p+u*j*l*.103+v*.116+Y*.722
            d.poutre(t,t+Y*(h*.674),.067,FER_NOIR,FER)


def arc(g,o,d,c,p,u,l,h,e,r,*,lampe=0,large=False):
    """Le vide a pour largeur l. Les deux culées sont en dehors de ce vide."""
    v=u.cross(Y)
    b=.207*l+.538
    f=min(h*.324,l*.486)
    y=h-f-b*.726
    if y<=2.31: raise ValueError((l,h))
    voute(o,c,p,u,l,y,f,e,h,BAZAN,n=17,bande=min(.619,b*.24))
    for k in (-1,1):
        q=p+u*k*((l+b)*.5)
        bloc(o,c,q+Y*h*.5,(b,h,e),r.choice(LITS),BLOC,u,.061)
        for t,j,ep in [(.348,.696,.566),(.843,.294,.311),(y-.38,.197,.49),
                       (y-.089,.291,.648),(h-.297,.451,.631),(h-.04,.137,.845)]:
            bloc(o,c,q+Y*t,(b+ep,j,e+ep),ETAIN if t>.7 else MORTIER,GRÈS,u,.026)
        for s in (-1,1):
            a=q+v*s*(e*.5)
            nervures(o,d,a+Y*1.034,u*s,b,y-1.534,CHAINE,large)
            if lampe and (lampe==2 or k==s):
                lanterne_des_cours(g,o,d,a+Y*min(3.49,y-.13),u*s,s+k,1.441 if large else .919,
                                    froid=(k*s<0))
    for s in (-1,1):
        q=p+v*s*(e*.5+.146)+Y*y
        cintre(d,q,u,v,.5*l-.186,f-.176,.129,.277,OR_FANE,LAITON,24)
        for j in range(13):
            a=(j+.5)*pi/13.
            t=q+u*(l*.5+.193)*cos(a)+Y*(f+.193)*sin(a)+v*s*.057
            disque(d,t,v,.153 if large else .089,.134,OR_FANE,LAITON,9)
        t=q+Y*(f+.301)+v*s*.171
        disque(o,t,v,.238 if not large else .586,.122,VERDIGRIS,ÉMAIL,12)
        rosace(d,t+v*s*.082,u*s,Y,.184 if not large else .523,OR,LAITON,7)


def tablier(o,d,c,p,u,l,e,r,tons=PAVES,contact=True):
    v=u.cross(Y)
    if contact: bloc(o,c,p-Y*.436,(l,.872,e),tons[0],BLOC,u,0.)
    coutures(d,p,u,l,e,tons,r,pas=2.14)
    for s in (-1,1):
        a=p+u*s*(l*.5-.387)+Y*.011
        o.bloc(a,(.64,.027,e),SUIE,BLOC,equerre(u))
        for i in (-1,1):
            d.bloc(a+u*i*.224+Y*.011,(.053,.019,e),OR_FANE,LAITON,equerre(u))
        n=max(1,round(e/2.87))
        for i in range(n):
            q=a+v*e*((i+.5)/n-.5)+Y*.019
            d.face([q+v*.419,q-u*.196,q-v*.419,q+u*.196],OR_FANE,ÉMAIL)


def chassis(o,d,c,p,u,l,h,ep,r,baies=False,meurtrieres=False):
    """Parement de mur avec retours irréguliers et chaînage de calcaire."""
    v=u.cross(Y)
    bloc(o,c,p+Y*(h*.5-.264),(l,h+.528,ep),r.choice(LITS),BLOC,u,0.)
    for y,saillie,levee,ton in [(.334,.46,.812,BAZAN),(.871,.327,.276,ETAIN),
            (1.144,.141,.231,MORTIER),(h-.789,.217,.43,MORTIER),
            (h-.364,.479,.341,ETAIN),(h-.083,.531,.159,BAZAN)]:
        o.bloc(p+Y*y,(l+.021,levee,ep+saillie),ton,GRÈS,equerre(u))
    n=max(1,round(l/6.292))
    for k in (-1,1):
        a=p+v*k*(ep*.5)
        for j in range(n):
            q=a+u*l*((j+.5)/n-.5)
            if baies:
                baie(o,q+Y*(h*.414),u*k,l/n*.213,h*.396,ETAIN,
                     r.choice(VERRE) if j%5 else SUIE,LAMPE if j%3 else VITRE,.129,8)
            elif meurtrieres:
                d.bloc(q+Y*3.1+v*k*.091,(.321,2.346,.191),SUIE,FER,equerre(u))
                d.bloc(q+Y*3.439+v*k*.105,(1.02,.244,.203),SUIE,FER,equerre(u))
            for i in range(2):
                x=q+u*l/n*(i*.5-.25)
                moellon(d,x+Y*.479+v*k*.142,l/n*.499,.712,.349,u,r.choice(LITS),.067,i+j)
            if j%4==0:
                x=q+u*l/n*.273+v*k*.11
                lierre(d,x+Y*(h-.307),u*k,v*k,r,min(h-.78,r.uniform(2.121,7.127)),2.173,brins=3)
