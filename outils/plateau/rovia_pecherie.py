"""Petites charpentes des viviers. Lames lasurées et faîtage en écailles."""
from rovia_pilotis import *
from rovia_amarres import balise,corde
from rovia_ramees import ramee,poterie,couleur
from rovia_sylvain import drapeau,feuille_dor
from rovia_usco import nasse,tonnelet,bastingage

FER_DORE="c58a48"
PIN="aa704a"
CRAIE="e9d8b5"
ACIER="516275"
BLEU="2a6281"
LIE="72382f"
CINABRE="bc4831"
RUBIS="903634"
NUIT="304354"
AZUR="4b999c"
SAUGE="6d9979"
SOUFRE="ecd16c"
NACRE="f5ded3"
LAGON="227673"
DELICES=("d27e43","e3bc69","c66841","d9604d","c67d40","c67b3f")
ECAILLES=("22696c","326178","285770","b35938","417475","377e7a")
HUIS=("658d76","518798","983d36","548688","8c623d","703334")
LAMBRIS=("eee1c4","dbab70","b6573f","87b3b0","fff0cc","66939c")
COLS=["a66b42","975739","ab6944","76422e","884936","966447"]
NOIX="583433"


def planches(o,c,p,u,w,d,r,bois=TECK,contact=True):
    """Platelage centré, le long de la façade. Les deux chants restent visibles."""
    axes=equerre(u)
    v=u.cross(Y)
    n=ceil(d/.282)
    for k in range(n):
        q=p+v*((k+.5)/n-.5)*d-Y*.083
        d0=r.uniform(-.272,.277)*w
        for a,b in [(-w*.5,d0),(d0,w*.5)]:
            o.bloc(q+u*(a+b)*.5,(b-a-.012,.166,d/n-.012),r.choice(bois),BOIS,axes)
        for a in (-w*.5+.174,d0-.104,d0+.104,w*.5-.174):
            disque(o,q+u*a+Y*.084,Y,.021,.009,FER_NOIR,FER,6)
    if c is not None and contact:c.bloc(p-Y*.109,(w,.218,d),NOIX,PLEIN,axes)
    for k in (-1,1):
        a=p+u*k*(w*.5-.231)-Y*.228
        o.bloc(a,(.229,.286,d+.097),NOIX,BOIS,axes)
        a=p+v*k*(d*.5-.173)-Y*.291
        o.bloc(a,(w,.291,.212),PIN,BOIS,axes)


def ecaille(o,p,u,ton,w=.717,h=.331):
    """Insigne tourné vers l'avant du pignon."""
    v=u.cross(Y)
    def f(i):
        a=tau*i/16.
        return p+u*w*.418*cos(a)+Y*h*.82*sin(a)
    for i in range(16):
        o.face([p+v*.061,f(i),f(i+1)],ton,LAITON)
        o.poutre(f(i),f(i+1),.019,OR,LAITON)
    a=p-u*w*.379
    o.face([a,a-u*.266*w+Y*h*.851,a-u*.226*w,a-u*.266*w-Y*h*.841],ton,LAITON)
    disque(o,p+u*w*.244+Y*h*.19+v*.063,v,.097*h,.044,NUIT,FER,8)
    for j in range(3):
        q=p-u*w*.118*j+Y*h*.536+v*.066
        o.courbe([q,q+u*.046*w-Y*h*.51,q-Y*h*.968],.011,OR,LAITON,5)


def couverture(o,p,u,w,d,h,k,r,saillie=.832):
    """Deux pans tuilés se relèvent vers la rive. Couvre-joints et gargouilles."""
    v=u.cross(Y)
    l=w*.5+saillie
    long=d+saillie*2.
    ton=ECAILLES[k%len(ECAILLES)]
    teinte=melange(ton,1.235)
    for s in (-1,1):
        def toit(t,z):
            a=abs(z)/(long*.5)
            return p+u*l*s*t+Y*(h*(1.-t)**1.37+.166*t**6+.263*(a**8)*(t**2+.774))+v*z
        for bord in (-1,1):
            q=toit(1.,long*.5*bord)
            for j in range(8):
                a,b=toit(j/8.,long*.5*bord),toit((j+1)/8.,long*.5*bord)
                o.poutre(a-Y*.129,b-Y*.129,.309,NOIX,BOIS,.229)
                o.poutre(a+v*bord*.127-Y*.074,b+v*bord*.127-Y*.074,.062,SABLE,BOIS)
                o.poutre(a+v*bord*.136-Y*.166,b+v*bord*.136-Y*.166,.029,OR,LAITON)
                # Deux parements indépendants, visibles aussi depuis la tribune.
                z=bord*(d*.5+.057)
                pan=[toit(j/8.,z)-Y*.091,toit((j+1)/8.,z)-Y*.091,
                     p+v*z+u*l*s*(j+1)/8.-Y*.121,p+v*z+u*l*s*j/8.-Y*.121]
                if bord*s>0:pan.reverse()
                teinte_pan=r.choice(COLS)
                o.face(pan,teinte_pan,BOIS)
                o.face([m-v*.17*bord for m in reversed(pan)],teinte_pan,BOIS)
                if j%2==0 and (j>0 or s<0):
                    m=p+v*z+u*l*s*j/8.
                    o.poutre(m-Y*.095,toit(j/8.,z)-Y*.091,.136,NOIX,BOIS,.174)
            b=q+v*bord*.22
            o.courbe([q-u*.571*s,q,b+Y*.272+u*.269*s,b+Y*.78+u*.447*s],
                     [.127,.146,.094,.023],OR,LAITON,8)
            disque(o,q,v,.144,.51,FER_DORE,LAITON,10)
        o.poutre(toit(1.,-.5*long)-Y*.239,toit(1.,.5*long)-Y*.239,.178,NOIX,BOIS,.271)
        # Bardage et couverture ne se partagent pas le même pas.
        n=ceil(long/.691)
        m=ceil(l/.637)
        for j in range(n):
            z=-long*.5+long*j/n
            f=toit(.0,z)
            for i in range(m):
                a,b=i/m,(i+1)/m
                t=toit(b,z)
                z2=z+long/n
                q=toit(b,z2)
                b0=toit(a,z2)
                dessus=[f,t,q,b0]
                if s>0:dessus.reverse()
                o.face(dessus,melange(ton,r.uniform(.824,1.133)),CUIVRE)
                o.face([m-Y*.142 for m in reversed(dessus)],PIN,BOIS)
                o.poutre(f+Y*.017,t+Y*.017,.055,teinte,CUIVRE,.071)
                o.poutre(t,q,.053,melange(ton,.821),CUIVRE,.073)
                f=t
            if j%2==0:
                a=toit(.94,z)
                b=p+u*w*.423*s+v*z-Y*.977
                o.poutre(a-Y*.188,b,.165,NOIX,BOIS)
    for i in range(21):
        a=p+v*long*(i/21.-.5)+Y*(h+.093)
        o.fut(a,a+v*(long/21.+.036),.162,.184,teinte,CUIVRE,9)
        disque(o,a,v,.193,.054,OR if i%7==0 else ton,LAITON,9)
    for s in (-1,1):
        q=p+v*s*.5*long+Y*(h+.272)
        o.fut(q-Y*.173,q+Y*.846,.129,.054,NOIX,BOIS,9)
        o.boule(q+Y*.981,(.14,.233,.14),OR,LAITON,10,7)
        disque(o,q+Y*.644,Y,.171,.098,FER_DORE,LAITON,11)


def jalousie(o,p,u,ton,w=1.469,h=1.432,ouvert=False,verre="7dadbf"):
    v=u.cross(Y)
    axes=equerre(u)
    o.bloc(p,(w+.139,h+.15,.116),NOIX,BOIS,axes)
    o.bloc(p+v*.063,(w-.065,h-.092,.042),verre,VITRE,axes)
    for y in (-.143,.219):
        o.bloc(p+v*.094+Y*h*y,(w,.055,.064),CRAIE,BOIS,axes)
    for i in (-1,0,1):
        a=p+u*w*.5*i
        o.bloc(a+v*.091,(.079,h+.147,.105),SABLE,BOIS,axes)
        if i:
            a=p+u*i*w*.718+v*.149
            if ouvert:
                # Les volets se rabattent sur le bardage.
                o.bloc(a,(w*.354,h+.044,.071),NOIX,BOIS,axes)
                for k in range(8):
                    b=a+Y*h*(k/8.-.419)
                    o.poutre(b-u*w*.136+v*.042,b+u*w*.136+v*.042,.106,
                             melange(ton,1.+k*.039),BOIS,.076)
                for s in (-1,1):
                    o.bloc(a+u*w*.149*s+v*.091,(.076,h+.046,.067),ton,BOIS,axes)
            else:
                o.poutre(p+u*w*.56*i-Y*h*.56,p+u*w*.648*i-Y*h*.62,.142,NOIX,BOIS)
    for j in (-1,1):
        t=p+Y*j*h*.559
        o.bloc(t+v*.134,(w+.488,.152,.381),ton,BOIS,axes)
        o.bloc(t+Y*.037+v*.34,(w+.372,.028,.052),CRAIE,BOIS,axes)
    if ouvert:
        o.bloc(p-Y*(h*.571+.159)+v*.276,(w+.224,.208,.351),PIN,BOIS,axes)
        for s in (-1,1):
            o.bloc(p-Y*(h*.571+.16)+v*.459+u*s*w*.418,(.064,.24,.051),FER_NOIR,FER,axes)


def battants(o,p,u,ton):
    v=u.cross(Y)
    axes=equerre(u)
    o.bloc(p+Y*1.263,(2.114,2.526,.121),NOIX,BOIS,axes)
    for s in (-1,1):
        q=p+u*s*.462+v*.131
        o.bloc(q+Y*1.179,(.898,2.357,.127),ton,BOIS,axes)
        for j in range(5):
            a=q+u*(j-2.)*.168
            o.bloc(a+Y*.961+v*.071,(.158,1.661,.061),melange(ton,1.021+j*.046),BOIS,axes)
        for y in (.238,1.429):
            o.bloc(q+v*.123+Y*y,(.932,.116,.067),NOIX,BOIS,axes)
            for x in (-.32,.32):disque(o,q+v*.178+u*x+Y*y,v,.039,.037,OR,LAITON,8)
        q+=Y*1.142-u*s*.281+v*.168
        disque(o,q,v,.099,.063,FER_NOIR,FER,10)
        anneau(o,q+v*.032-Y*.101,u,Y,.111,.022,FER_DORE,LAITON,10)
        q=p+u*.481*s+Y*2.091+v*.231
        o.face([q-Y*.211,q+u*.259,q+Y*.231,q-u*.263],SOUFRE,VITRE)
        for k in (-1,1):o.poutre(q-u*.25+Y*k*.198,q+u*.25-Y*k*.198,.031,OR,LAITON)
    for s in (-1,1):
        o.bloc(p+u*s*1.056+Y*1.257+v*.128,(.177,2.59,.333),CRAIE,BOIS,axes)
    o.bloc(p+Y*2.517+v*.113,(2.673,.243,.421),NOIX,BOIS,axes)
    o.bloc(p+Y*2.611+v*.341,(2.719,.071,.089),SABLE,BOIS,axes)


def drisse(o,a,b,r,teintes,ampleur=.647,n=13):
    """Bandes écrues doubles ou à queue d'aronde. La ralingue reste ancrée."""
    delta=b-a
    u=delta.copy()
    u.y=.0
    u.normalize()
    v=u.cross(Y)
    l=delta.length/n
    def fil(t):return a.lerp(b,t)-Y*(4.*ampleur*t*(1.-t))
    cable(o,a,b,ampleur,.023,CORDAGE,n*2)
    for j in range(n):
        k=j%len(teintes)
        col=teintes[k]
        f=fil((j+.5)/n)
        h=r.uniform(.895,1.523)*min(l,.673)
        d=l*.347
        biais=v*r.uniform(.039,.167)
        u0=f-u*d
        u1=f+u*d
        a0=fil((j+.156)/n)
        a1=fil((j+.844)/n)
        q0=u0-Y*h*.518+biais*.491
        q1=u1-Y*h*.518+biais*.58
        o.face([a0,a1,q1,q0],col,ÉTOFFE,vent=[.0,.0,.079,.084])
        q=f-Y*h*.851+biais
        for t in (q0,q1):
            b0=q if j%3==0 else t+biais*.469-Y*h*.516
            o.face([q0 if t==q0 else q1,(q0+q1)*.5,b0],col,ÉTOFFE,vent=[.082,.082,.171])
        if j%3:
            o.face([q,(q0+q1)*.5,q0+biais*.469-Y*h*.516],col,ÉTOFFE,vent=[.128,.082,.171])
            o.face([q,(q0+q1)*.5,q1+biais*.469-Y*h*.516],col,ÉTOFFE,vent=[.128,.082,.171])
