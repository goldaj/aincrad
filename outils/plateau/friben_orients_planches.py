"""Une bifurcation de bois de 170 m, aux deux bouts ramenée au terrain triangulé."""
# ruff: noqa: F403,F405
from friben_orients_atelier import *


def q(x,h,z=0.):
    return P(AXE+x,h,z+PLANCHES[1])


def halte(m):
    o,d=m.o,m.d
    h=20.01
    m.bloc(q(-1.,h-.198),(10.439,.396,8.8),LIÈGE,BOIS)
    for i in range(-14,15):
        p=q(-1.,h+.008,i*.301)
        pan(o,p,X,-Z,10.36,.291,melange(MIEL,m.r.uniform(.835,1.139)),BOIS)
    for s in (-1,1):
        a,b=q(-6.108,h,s*4.302),q(4.127,h,s*4.302)
        barriere(m,a,q(-1.123,h,4.302*s))
        barriere(m,q(1.123,h,4.302*s),b)
        x=-6.107 if s==-1 else 4.127
        barriere(m,q(x,h,4.303),q(x,h,-4.303))
        for t in (-1,1):
            p=q(-1.+s*4.517,h,t*3.648)
            bas=m.pied(p.x,p.z,.493)
            m.fut(bas,p+Y*3.843,.267,.216,NOIX,BOIS,9)
            o.poutre(p-Y*3.16,p-X*s*3.775-Y*.443,.232,LIÈGE,BOIS)
            for y in (.924,3.271):
                disque(o,p+Y*y,Y,.242,.226,MIEL,BOIS,9)
            if s*t>0:m.feu(p+Y*2.557,-Z*t,1.016)
        b=q(-1.,h+3.536,s*3.649)
        o.poutre(b-X*5.107,b+X*5.107,.249,MIEL,BOIS)
        b=q(-1.+s*4.519,h+3.536)
        o.poutre(b-Z*4.147,b+Z*4.147,.263,MIEL,BOIS)
        banc(o,m.c,q(-4.907 if s<0 else 3.124,h,0.),Z,4.102,.743,.546,MIEL)
    # Tressage traversé par la lumière au-dessus de la plateforme.
    for i in range(-7,8):
        p=q(-1.+.677*i,h+3.774)
        o.poutre(p+Z*4.23,p-Z*4.23,.118,CHENE,BOIS)
        if i%3==0:continue
        for j in range(5):
            a=p+Z*(j-2.5)*1.528
            b=a+Z*1.528
            c=a.lerp(b,.5)-Y*.239
            for u,v in ((a,c),(c,b)):
                t=[u-X*.287,u+X*.287,v+X*.287,v-X*.287]
                for face in (t,t[::-1]):o.face(face,LIN if i%2 else SAUGE,TOILE)
    for i in (-5,-2,2,5):
        a=q(-1.+.674*i,h+3.878,-3.971)
        o.poutre(a,a-Y*.581,.058,NOIX,FER)
        lanterne(d,a-Y*.557,X,.733,CHAUD,NOIX)


def construire(g,sol):
    m=Site(g,sol,"Planches")
    o,d=m.o,m.d
    for j,a,b,f in suspendus(sol):
        if j==3:
            halte(m)
            continue
        p,t=P(*a),P(*b)
        passage(o,d,m.c,p,t,f)
        if not f:
            # La jupe est continue sous les rampes. Elle ferme l'accès à la zone basse.
            for s in (-1,1):
                a0,b0=p+X*1.097*s,t+X*1.097*s
                for l in range(1,6):
                    a=a0.lerp(b0,l/6.)
                    base=m.pied(a.x,a.z,.371)
                    m.fut(base,a,.146,.119,NOIX,BOIS,8)
            continue
        if j in (1,2,5):
            for s in (-1,1):
                a=p+X*s*1.548
                bas=m.pied(a.x,a.z,.487)
                m.fut(bas,a+Y*3.536,.276,.196,MUSC,BOIS,9)
                disque(o,a+Y*3.388,Y,.209,.174,OR,LAITON,10)
                o.poutre(a-Y*2.736,a-X*1.441*s-Y*.239,.162,CHENE,BOIS)
                if s==1:m.feu(a+Y*2.614,-Z,.874)
            o.poutre(p-X*2.291+Y*3.247,p+X*2.291+Y*3.247,.24,MIEL,BOIS)
            o.poutre(p-X*2.013-Y*.23,p+X*2.013-Y*.23,.21,NOIX,BOIS)
        for s in (-1,1):
            c=p+X*1.56*s+Y*3.143
            e=t+X*1.56*s+Y*3.143
            if j==2:e+=X*(2.957*s-1.)-Z*.752
            if j==4:c+=X*(2.957*s-1.)+Z*.752
            cable(o,c,e,f*1.65,.081,LIN,15)
            for i in (1,3,5,7):
                x=i/8.
                h=4.*x*(1.-x)*f
                u=c.lerp(e,x)-Y*h*1.65
                v=p.lerp(t,x)-Y*h+X*1.112*s
                o.poutre(u,v,.047,CHENE,BOIS)
                disque(d,v+Y*.946,Y,.098,.126,OR,LAITON,8)
    # Dernier portique au droit de la jonction côté nord.
    p=q(0.,18.915,-59.)
    for s in (-1,1):
        t=p+X*1.548*s
        m.fut(m.pied(t.x,t.z,.412),t+Y*3.517,.284,.176,MUSC,BOIS,8)
    o.poutre(p-X*2.146+Y*3.237,p+X*2.146+Y*3.237,.223,MIEL,BOIS)
    o.poutre(p-X*1.941-Y*.223,p+X*1.941-Y*.223,.19,NOIX,BOIS)
    # Six arbres-piliers embrassent le tablier sans occuper la voie parallèle.
    for i,(x,z) in enumerate(((-8.,61.),(7.,42.),(-10.,16.),(-11.,-12.),(6.,-35.),(-7.,-59.))):
        p=m.pied(AXE+x,PLANCHES[1]+z,.918)
        cone(m,p,37.+6.2*(i%3),8.36+i%2,i%4)
        for j in range(2):
            b=q(1.81 if x>0 else -1.81,24.7,z-.97+j*1.97)
            a=p+Y*(14.2+1.336*j)
            o.courbe([a,a.lerp(b,.57)+Y*.747,b],(.689,.421,.108),LIÈGE,TRONC,8)
            cable(o,b,b-Y*1.961,.0,.043,NOIX,6)
            lanterne(o,b-Y*1.942,X,.911,CHAUD,BASALTE)
    m.ajouter()
