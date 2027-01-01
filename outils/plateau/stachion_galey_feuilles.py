"""Source et grand feuillu de Galey. Ondes et découpe communes au plateau."""
# ruff: noqa: F403,F405
from stachion_galey_ouvrage import *
from rovia_canopee import feuillage
from maillage import LIMBE


def teinter(a,b,t):
    t=min(1.,max(0.,t))
    return "".join(f"{round((1.-t)*i+t*j):02x}" for i,j in zip(bytes.fromhex(a),bytes.fromhex(b)))


def source_doree(lot,racines,tiges):
    """Reflet de grès en nappe, assombri au contact des dix-huit racines.

    La table utilise le profil de cascade à courant lent (UV2.y = 0).
    Les rides lisent les mètres de la cuvette jusque dans les raccords.
    """
    o,d,r=lot.o,lot.d,Random(6821)
    eau=lot.g.lot(lot.cle,"SourceStachionGaley")
    o.fut(P(0.,-.47),P(0.,-.289),15.226,15.211,"473033",ROC,76)
    ombre=[]
    for seq in racines:
        t=seq[2].lerp(seq[3],.53)-P()
        a=seq[3]-P()
        b=seq[4]-P()
        ombre.extend(((q.x,q.z,e) for q,e in ((t,.51),(a,1.339),(a.lerp(b,.39),1.801))))
        # Le filet se rompt en deux arcs sur l'axe de la partie émergée.
        for j in range(2):
            q=P()+a.lerp(b,.38)
            q.y=Y0-.121
            v=point(a.x,0.,a.z).normalized()
            u=v.cross(Y)
            for s in (-1,1):
                anneau(d,q,u*s,v,.412+.192*j,.015-j*.004,r.choice((LIN,"77ab89","fabf67")),
                       ÉMAIL,10,-.646,1.192,rayon_v=.684+.178*j)
    def couleur(x,z,ray):
        vague=sin(x*1.262+z*.87)+.46*cos(2.33*z-.391*x)+.254*sin(z*4.449+x*.834)
        c=teinter("13353c","398479",.083*(ray-2.1)+vague*.077)
        s=.261*cos(.437*x-.45*z)+.273*sin(.354*x+.184*z)+.151*vague
        c=teinter(c,"b3ad68",s+.184+.37*(z/15.))
        c=teinter(c,"edbf66",s+.161-.095*abs(11.45-ray))
        c=teinter(c,"39433a",.777*(ray-13.615))
        dist=min(((x-a)**2+(z-b)**2)*k for a,b,k in ombre)
        return teinter(c,"132e35",max(.842-dist*.49,1.-.292*(ray-4.)))
    n=123
    def cercle(ray):
        p=[]
        for i in range(n):
            a=tau*i/n
            x,z=ray*cos(a),ray*sin(a)
            h=-.152+.0127*sin(x*2.761+z*2.21)+.006*sin(z*3.012-x*2.412)
            p.append((P(x,h,z),couleur(x,z,ray),(x,z)))
        return p
    precedent=cercle(1.853)
    disque(o,P(0.,-.188),Y,2.,.067,"173738",GRÈS,24)
    for k in range(33):
        courant=cercle(1.853+(k+1)*(15.214-1.853)/33)
        for i in range(n):
            pts,col,uv=zip(precedent[i-1],precedent[i],courant[i],courant[i-1])
            eau.face(pts,col[0],PLEIN,uv,tons=col)
        precedent=courant
    # Traits fugitifs d'or, interrompus par la surface ondulée.
    for a,ray,teinte in tiges:
        p=P(ray*cos(a),-.146,-ray*sin(a))
        for i in range(7):
            q=p+X*r.uniform(-.761,.761)+Z*r.uniform(-.658,.611)
            longueur=r.uniform(.064,.387)
            pale(d,q,X,-Z,longueur,r.uniform(.011,.043),teinte,ÉMAIL)
    return eau


def fleche(lot,canop,p,u,e,col,r):
    """Petits rameaux sous la voûte, nervures et perles à la pointe des limbes."""
    v=Y.cross(u)
    t=p+u*1.414*e-Y*.524*e
    b=t+u*.512*e-Y*1.281*e
    lot.o.courbe([p,t,b],(.125*e,.058*e,.014*e),NOYER,TRONC,6)
    for i in range(5):
        a=t.lerp(b,i/5)
        w=(u*.47+v*(.8 if i%2 else -.8)-Y*r.uniform(.167,.677)).normalized()
        teinte=r.choice(col)
        feuillage(canop,a,(w-Y*.267).normalized(),v,w,.876*e,teinte,2,.074)
        q=a+w*e*1.143
        t1=a+w*.438*e
        s=Y.cross(w).normalized()*.168*e
        j=t1-Y*.063*e
        # La nervure a-j-q sépare les deux moitiés de la feuille pliée.
        # Imposer la diagonale du bord à j évite une troisième aile au centre.
        for points in ([a,t1-s,j],[j,t1-s,q],[a,j,t1+s],[j,q,t1+s]):
            lot.d.face(points,teinte,LIMBE,vent=13.)
        if i%2:
            lot.d.boule(q-Y*.045*e,(.063*e,.106*e,.063*e),LIN,ÉMAIL,6,4)
            lot.d.boule(q+v*.028*e,(.03*e,.032*e,.029*e),"fff6bb",LAMPE,5,3)


def bouquet(canop,p,e,tons,r,n):
    """Volume distribué en lisière et à mi-ombre, avec de vraies trouées entre les bouquets."""
    for k in range(n):
        a=k*2.39996+r.uniform(-.287,.287)
        u=radial(a)
        v=u.cross(Y)
        t=r.uniform(-.934,.964)
        w=u*sqrt(1.-t*t)
        contour=(w+Y*t*.591)
        profondeur=r.uniform(.56,1.) if k%4 else r.uniform(.118,.61)
        q=p+contour*e*profondeur
        axe=(w*r.uniform(.439,1.026)+Y*(t+.366)+v*r.uniform(-.37,.37)).normalized()
        normale=(w+Y*(t+.222)).normalized()
        ton=melange(r.choice(tons),(.921+.284*t)*r.uniform(.827,1.164))
        espece=0 if k%11==0 else r.choice((0,1,1,2,2,2,3))
        feuillage(canop,q,normale,v,axe,r.uniform(.197,.403)*e,ton,espece,.13)


def feuillu(lot):
    """La banque Canop applique les découpes du plateau uniquement aux feuilles."""
    o,r=lot.o,Random(630056)
    canop=lot.g.lot(lot.cle,"CanopGaley")
    palettes=(("375951","4e8d64","769e56"),("4a7761","77a94b","b3c05b"),
              ("759148","b9a443","d09333"),("3c785d","5e9750","a8b84b"))
    for i in range(18):
        u,v=orientation(2.39996*i)
        h=10.734+i*.703
        p=P()+Y*h
        e=(1.-.032*i)*r.uniform(.971,1.248)
        seq=[p+v*.81,p+Y*1.917+v*4.189,p+Y*4.794+v*6.219*e+u*1.95,
             p+Y*6.426+v*10.771*e,p+Y*8.373+v*13.178*e-u*1.344]
        o.courbe(seq,(1.112,1.014,.811,.58,.227),CHENE if i%3 else BRUN,TRONC,10,lisser=True)
        for j in range(-1,2):
            a=seq[2+j%2]
            b=seq[-1]+u*(j*4.697)+Y*r.uniform(-2.77,3.172)
            m=(a+b)*.5-Y*.858+v*r.uniform(-.474,.441)
            o.courbe([a,m,b],(.516,.372,.062),NOYER,TRONC,8,lisser=True)
            tons=palettes[(i+j*j)%4]
            bouquet(canop,b,r.uniform(3.445,5.174),tons,r,108)
            # Une seconde couronne casse les bords lisses et porte la rosée.
            for s in (-1,1):
                t=b+u*s*r.uniform(1.688,3.881)-Y*r.uniform(.58,2.1)
                o.courbe([m,m.lerp(t,.568)+v*.912,t],(.266,.146,.039),BRUN,TRONC,6)
                bouquet(canop,t,2.071,tons,r,33)
                if i<9 or (i+j*s)%3==0:
                    fleche(lot,canop,t,v if s>0 else u,r.uniform(.688,1.284),tons,r)
    for j in range(3):
        bouquet(canop,P(2.133*j-2.,31.713-j*.818,1.273*j-2.),4.913,palettes[j+1],r,125)
    return canop
