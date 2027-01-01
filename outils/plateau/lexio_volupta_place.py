"""Fontaine des éventails et loges du marché de la corniche."""
# ruff: noqa: F403,F405
from lexio_volupta_ouvrage import *
from lexio_volupta_maisons import arbre


def nappe(eau,q,rayon,ton,n=48):
    for i in range(n):
        u,v=(radial(j*tau/n) for j in (i,i+1))
        pts=[q,q+u*rayon,q+v*rayon]
        if (u.cross(v)).y<0:
            pts.reverse()
        eau.face(pts,ton,PLEIN,[(p.x-q.x,p.z-q.z) for p in pts],
                 tons=[melange(ton,1.+.139*sin(p.z*2.7)+.101*cos(p.x*3.1)) for p in pts])


def jet(eau,p,q,h,r):
    u=Y.cross(q-p).normalized()
    for i in range(13):
        def courbe(t):
            return p.lerp(q,t)+Y*(4*t*(1.-t)*h)
        a,b=i/13,(i+1)/13
        t1,t2=courbe(a),courbe(b)
        w=u.cross(t2-t1).normalized()
        for k in range(6):
            def v(j):
                return (u*cos(j*tau/6)+w*sin(j*tau/6))*r
            eau.face([t1+v(k),t1+v(k+1),t2+v(k+1),t2+v(k)],"78daca",PLEIN,
                     [(k,a),(k+1,a),(k+1,b),(k,b)],vent=1.)


def conque(lot,p,u,v,e):
    """Éventail de porcelaine creuse à onze côtes et rebord festonné."""
    o,d=lot.o,lot.d
    centre=p+v*.188*e
    def nervure(a,h):
        return centre+(u*sin(a)*1.273+Y*cos(a)*1.73)*e*h+v*e*(.387*h*h+.189*sin(a)**2)
    for k in range(11):
        a,b=-1.05+k*2.1/11,-1.05+(k+1)*2.1/11
        m=(a+b)*.5
        col=(SEL,CREME,NACRE)[k%3]
        f=[nervure(a,.141),nervure(b,.141),nervure(b,.934),nervure(m,1.),nervure(a,.934)]
        o.face(f,col,ÉMAIL)
        d.poutre(f[0],f[-1],e*.049,OR,LAITON)
        for t in (f[2],f[4]):
            d.poutre(f[3],t,e*.058,OR,LAITON)
    disque(o,centre+Y*.23*e+v*.103*e,v,.279*e,.279*e,LAGON,ÉMAIL,12)
    disque(o,centre+Y*.23*e+v*.25*e,v,.174*e,.083*e,OR,LAITON,10)


def fontaine(g):
    lot=Lot(g,"volupta_jour","VoluptaFontaine")
    o,d,r=lot.o,lot.d,lot.r
    eau=g.lot(lot.cle,"SourceLexioFontaine")
    p=P(*BASSIN)
    # La chaussée reste libre entre le bassin et le carrefour.
    lot.c.fut(p-Y*.137,p+Y*.649,7.982,7.953,NACRE,PLEIN,48)
    o.fut(p-Y*.173,p+Y*.184,8.,7.981,CREME,GRÈS,72)
    o.fut(p+Y*.168,p+Y*.397,7.685,7.514,INDIGO,ÉMAIL,72)
    nappe(eau,p+Y*.588,7.39,LAGON,72)
    for i in range(72):
        u=radial(tau*(i+.5)/72)
        v=Y.cross(u)
        t=p+u*7.674
        for y,w,h,e,col in ((.453,.627,.444,.691,INDIGO if i%2 else PETROLE),
                            (.739,.785,.161,.714,SEL if i%6 else OR)):
            o.bloc(t+Y*y,(e,h,w),col,ÉMAIL if y<.6 else GRÈS,equerre(v))
        chevron(d,t+u*.318+Y*.468,v,Y,.173,.147,OR if i%2 else SEL)
    for h,ray,prof,col in ((.293,2.658,.827,CREME),(.887,2.357,.541,SEL),
                           (1.372,1.473,1.473,LAGON),(2.896,1.611,.312,NACRE),
                           (3.237,2.327,.267,INDIGO),(3.511,2.431,.138,OR)):
        disque(o,p+Y*(h+prof*.5),Y,ray,prof,col,GRÈS if col in (CREME,SEL,NACRE) else ÉMAIL,36)
    lot.c.fut(p+Y*.491,p+Y*3.674,2.681,2.414,TUF,PLEIN,24)
    nappe(eau,p+Y*3.713,2.336,CIEL)
    anneau(o,p+Y*3.719,X,-Z,2.369,.128,NACRE,GRÈS,48)
    for k in range(9):
        v=radial(tau*k/9)
        u=Y.cross(v)
        q=p+Y*1.459+v*1.384
        conque(lot,q,u,v,.71)
        jet(eau,q+v*.341+Y*.164,p+Y*.558+v*5.869,1.041,.056)
        t=p+Y*3.786+v*2.39
        jet(eau,t,p+Y*.561+v*4.299,.279,.087)
        for i in range(3):
            anneau(d,p+v*5.813+Y*.613,X,-Z,.179+i*.189,.016,SEL,ÉMAIL,12,
                   depart=i*.761,fin=i*.761+3.846)
        if k%3==0:
            g.eclairer(q+v*.786+Y*.106,"ffe2a1",5.672,1.125,.025)
    o.fut(p+Y*3.6,p+Y*5.266,.934,.361,SEL,GRÈS,17)
    for i in range(3):
        v=radial(i*tau/3)
        conque(lot,p+Y*4.853+v*.31,Y.cross(v),v,1.206)
    q=p+Y*6.811
    o.boule(q,(.689,.696,.689),NACRE,ÉMAIL,18,9)
    for i in (-1,1):
        u=(X+i*Y).normalized()
        anneau(o,q,u,Z,1.126,.065,OR,LAITON,42)
    g.eclairer(q+Y*.742,FEUX[1],9.241,1.641,.022)
    # Sol en éventail sur le parvis, à fleur du relief.
    for i in range(108):
        a,b=radial(tau*i/108),radial(tau*(i+1)/108)
        c=p+Y*.017
        for x,y,col in ((8.04,8.52,NACRE),(8.56,8.823,INDIGO),(8.837,10.392,TUF),(10.423,10.631,NACRE)):
            pts=[c+a*x,c+a*y,c+b*y,c+b*x]
            if a.cross(b).y<0:
                pts.reverse()
            o.face(pts,melange(col,r.uniform(.907,1.112)),GRÈS)
        if i%3==0:
            chevron(o,c+a*9.671+Y*.008,a,Y.cross(a),.61,.457,INDIGO if i%2 else LAGON)
    lot.ajouter(eau)


def loge(lot,p,u,ton,n):
    o,d=lot.o,lot.d
    v=u.cross(Y)
    largeur=5.719*n
    centre=p-v*2.902
    lot.bloc(centre+Y*4.578,(largeur+.624,.46,6.422),NACRE,CHAUX,u)
    o.bloc(centre+Y*4.846,(largeur+.813,.193,6.713),ton,ÉMAIL,equerre(u))
    o.bloc(centre+Y*5.053,(largeur+.819,.206,6.761),SEL,GRÈS,equerre(u))
    for j in range(n+1):
        q=p+u*(j*5.719-largeur*.5)
        for t in (q,q-v*5.804):
            lot.fut(t-Y*.091,4.52,.341)
        o.poutre(q+Y*4.317,q+Y*4.317-v*5.804,.367,TUF,GRÈS)
        if j==n:
            continue
        a=q+u*2.8595
        for t in (a,a-v*5.804):
            cintre(o,t+Y*3.037,u,v,2.638,1.228,.233,.552,SEL,GRÈS,17,claveaux=True)
            cintre(d,t+Y*3.037+v*.283,u,v,2.703,1.301,.051,.041,ton,ÉMAIL,17)
        lot.lampe(a+Y*4.316-v*2.761,u,.978,1.462)
        treillis(o,d,a+Y*5.184,u,5.668,.881,ton)
        if j%2==0:
            poterie(lot,q+u*.851+v*.81,.984,ton)
        for s in (-1,1):
            t=a+Y*5.167+u*1.801*s
            pot(o,t-v*.733,.388,.686,ton,True)
            touffe(d,t-v*.733+Y*.64,lot.r,1.293,ROSE)
        t=a+Y*4.853+v*.527
        rosace(d,t,u,v.cross(u),.316,ton)
    for s in (-1,1):
        q=centre+u*s*(largeur*.5)
        cintre(o,q+Y*3.036,-v*s,u*s,2.681,1.227,.233,.588,CREME,GRÈS,17,claveaux=True)
        treillis(o,d,q+Y*5.184,-v*s,5.728,.881,ton)


def marches_du_marche(g):
    lot=Lot(g,"volupta_arcades","VoluptaArcades")
    # Ouvertures du marché dans les quatre quarts du carrefour.
    for p,u,ton in ((P(544.,17.,3446.),X,LAGON),(P(587.,17.,3446.),X,CORAIL),
                    (P(544.,17.,3514.),-X,INDIGO),(P(588.,17.,3514.),-X,SAFRAN)):
        loge(lot,p,u,ton,5)
        v=u.cross(Y)
        for j in (-2,-1,1,2):
            q=p+u*j*5.719-v*4.42
            poser(g,OBJETS,"VolEtal"+str(j%4),q,0. if u.x>0 else pi,proche=82)
        for s in (-1,1):
            arbre(g,p+u*s*13.504+v*6.438,int(s>0),.978,s*1.138)
    for x,z in ((586.,3460.),(542.,3504.),(589.,3501.)):
        p=P(x,17.,z)
        arbre(g,p,int(x==542.),1.648,x)
        for s in (-1,1):
            q=p+Z*s*2.125
            lot.bloc(q+Y*.26,(4.213,.546,.671),SEL,GRÈS)
            lot.o.bloc(q+Y*.565,(4.324,.11,.744),INDIGO,ÉMAIL)
            poterie(lot,p+X*s*2.818,1.108,LAGON)
        for i in range(24):
            u,v=radial(i*tau/24),radial((i+1)*tau/24)
            t=p+Y*.014
            pts=[t+u*3.674,t+v*3.674,t+v*4.241,t+u*4.241]
            lot.o.face(pts if u.cross(v).y<0 else pts[::-1],LAGON if i%2 else CREME,ÉMAIL)
    for x,z in ((531.,3466.),(558.,3454.),(577.,3455.),(602.,3456.),
                (532.,3492.),(556.,3502.),(579.,3499.),(601.,3509.)):
        pied(lot,x,16.963,z,INDIGO,3.012)
    lot.ajouter()
