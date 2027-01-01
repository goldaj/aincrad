"""Galey, talus du pont, rives du ravin et traces de pic sur le sommet dénudé."""
# ruff: noqa: F403,F405
from stachion_galey_ouvrage import *
from fabrique_blender import ROOT
from relief_jeu import Relief


def culées(lot):
    """Un tablier de pierre se resserre en chemin. Les marches hautes restent hors voie."""
    o,d,r=lot.o,lot.d,Random(61078)
    for cote in (-1,1):
        sud=cote>0
        z0=215.6 if sud else 144.4
        profondeur=15.23 if sud else 6.079
        # Le joint droit est devant la rampe existante. Au sud la piste tourne à l'ouest.
        def q(t,a,h=0.):
            x1,x2=(-9.866-.458*t,5.-5.335*t) if sud else (-5.+.579*t,5.-.579*t)
            return P(x1+(x2-x1)*a,-.101+h,z0+cote*profondeur*t)
        n=13 if sud else 6
        m=11 if sud else 8
        # Prolonger la marqueterie sur la pente de 12 cm des raccords du tablier.
        for s in (-1,1):
            for j in (-1,1):
                a=P(s*(2.84+j*.127),.011,z0-cote*1.6)
                b=P(s*(2.901+j*.141),-.088,z0)
                o.poutre(a,b,.021,BRUN,GRÈS,.061)
            q0=P(0.,-.041,z0-cote*.75)
            if s==1:
                pale(o,q0,(X+Z-Y*.075*cote).normalized(),(X-Z+Y*.075*cote).normalized(),
                     .372,.372,CRAIE,GRÈS)
        for i in range(n):
            t=i/n
            for j in range(m):
                a=(j+.008)/m
                b=(j+.992)/m
                t1=(i+.985)/n
                if sud and i>=n-2:
                    # La dernière ligne se perd pierre par pierre dans la piste.
                    if i==n-1 and j in (0,1,6,9,10):
                        continue
                    t1-=r.uniform(.012,.061)
                pts=[q(t,a),q(t1,a),q(t1,b),q(t,b)]
                ton=r.choice(("c18260","c68964","d4926b","ce8c62"))
                o.face(pts[::cote],melange(ton,1.+t*.082),GRÈS)
                if i>=n-2:
                    for k in (0,1,2):
                        p,v=pts[k:k+2]
                        d.face([p,v,v-Y*.064,p-Y*.064][::cote],OCRE,GRÈS)
            if i>=n-2:
                continue
            for s in (-1,1):
                for decal in (0.,.282):
                    def joint(t):
                        x=(2.76+decal)*s
                        if sud:
                            x-=4.766*t
                        return P(x,-.088,z0+cote*profondeur*t)
                    o.poutre(joint(t),joint((i+1)/n),.019,BRUN,GRÈS,.048)
            if i%2==0:
                u=(i+.5)/n
                p=P(-4.766*u if sud else 0.,-.078,z0+cote*profondeur*u)
                disque(o,p,Y,.254,.034,CRAIE,GRÈS,4)
        for s in (-1,1):
            # L'élévation des ailes s'abaisse par gradins et repart sur trois assises.
            z_depart=214. if sud else 146.
            a=5.*s if not sud or s==1 else -9.866
            x_fin=a+(s*3.79 if sud else s*1.72)
            def rive(t):
                return P(a+(x_fin-a)*t**1.3,-.153,z_depart+cote*t*(5.851 if sud else 3.92))
            for j in range(5):
                p=rive(j/5.)
                v=rive((j+1)/5.)
                u=(v-p).normalized()
                l=(v-p).length
                h=1.317-j*.216
                lot.bloc((p+v)*.5+Y*(h-.26)*.5,(l+.018,h+.26,.651),GRES,GRÈS,u)
                o.bloc((p+v)*.5+Y*h,(l+.023,.153,.842),CRAIE,GRÈS,equerre(u))
                if h>.66:
                    w=Y.cross(u)
                    for signe in (-1,1):
                        centre=(p+v)*.5+w*signe*.346+Y*h*.51
                        disque(d,centre,w,.174,.061,OR,LAITON,4)
                        disque(d,centre+w*signe*.031,w,.09,.024,LAPIS,ÉMAIL,4)
            if sud:
                q0=rive(1.)+X*(s*.427)
                borne(lot,q0,2.533 if s<0 else 2.109,s)
                for k in range(3):
                    t=q0+X*s*(1.847+k*1.428)-Z*(1.287+k*.611)
                    borne(lot,t,1.708-.347*k,s,False)
            else:
                q0=rive(1.)
                borne(lot,q0,1.704,s,False)


def borne(lot,q,h,s,couronnement=True):
    o,d=lot.o,lot.d
    lot.fut(q-Y*.222,q+Y*h,.861,.553,GRES,GRÈS,8)
    for y,ray,ep,col in ((.09,.935,.266,BRUN),(h*.732,.744,.23,CRAIE),
                          (h-.093,.641,.172,BRUN),(h,.683,.098,CRAIE)):
        disque(o,q+Y*y,Y,ray,ep,col,GRÈS,8)
    if couronnement:
        p=q+Y*h
        o.fut(p,p+Y*.273,.594,.35,OCRE,GRÈS,8)
        o.fut(p+Y*.273,p+Y*.916,.351,.023,OR,LAITON,8)
        for v in (X*s,Z,-Z):
            a=p-Y*(h*.571)+v*.641
            u=v.cross(Y)
            losange(o,a,u,.538,.936,OR,.091)
            losange(d,a+v*.035,u,.419,.724,LAPIS,.044,ÉMAIL)


def cassure(lot,p,u,e,h,prof,bas,tons,contact=True):
    """Bloc gréseux érodé. Le pied rejoint le plus bas des triangles de l'assise."""
    o,r=lot.o,lot.r
    v=Y.cross(u)
    lignes=[]
    n=8
    axes=[(u*e*cos(a)+v*prof*sin(a))*r.uniform(.886,1.089) for a in (i*tau/n+.046 for i in range(n))]
    glisse=u*e*r.uniform(-.17,.179)+v*prof*r.uniform(-.129,.216)
    for j,(niveau,ep) in enumerate(((bas,1.087),(.19*h,1.036),(.45*h,.951),
                                  (.531*h,1.046),(.802*h,.916),(.959*h,.714))):
        q=p+glisse*j*.2+Y*niveau
        ligne=[q+w*ep*r.uniform(.922,1.076)+Y*r.uniform(-.022,.028)*h for w in axes]
        lignes.append(ligne)
        if j==0:
            continue
        a,b=lignes[-2:]
        ton=tons[(j-1)%len(tons)]
        for k in range(n):
            pts=[a[k-1],a[k],b[k],b[k-1]]
            col=melange(ton,r.uniform(.894,1.128))
            o.face(pts,col,ROC)
            if contact:
                lot.c.face(pts,col,PLEIN)
    t=p+glisse+Y*h
    for i in range(n):
        pts=[t,ligne[i-1],ligne[i]]
        o.face(pts,melange(tons[-1],r.uniform(1.007,1.166)),ROC)
        if contact:
            lot.c.face(pts,OCRE,PLEIN)


def strate(lot):
    """Lits rouges et corniches devant le talus sans combler la gorge."""
    lot.r=Random(62061)
    o,d,r=lot.o,lot.d,lot.r
    source=lot.g.cible if (lot.g.cible/"jeu/monde/stachion.bin").is_file() else ROOT
    sol=Relief(source,"stachion")
    def haut(x,z):
        return sol.hauteur(X0+x,Z0+z)-Y0
    def sommet(x,z,e,prof,h,a=0.):
        y=haut(x,z)
        if y<-14.:
            return
        bas=min(haut(x+1.33*e*cos(k*pi/4),z+1.33*prof*sin(k*pi/4)) for k in range(8))
        tons=r.choice(((BRUN,"a94e37","bb7557",GRES,"c3855d"),
                       ("78322b","954637","b37658","a05438","d18658"),
                       ("853b32","b25b3d","c68157","a95639","bc7352")))
        cassure(lot,P(x,y,z),orientation(a)[0],e,h,prof,min(-.393,bas-y-.527),tons)
    # Passages nus en éventail autour des deux extrémités du pont.
    for s in (-1,1):
        for k in range(17):
            x=s*(16.81+6.641*k+r.uniform(-1.322,1.474))
            courbe=5.*sin(.033*x)
            for cote in (-1,1):
                e=min(3.41+k*.664,r.uniform(4.721,7.043))
                prof=r.uniform(2.512,5.699)
                hauteur=r.uniform(1.127,3.719) if k<3 else r.uniform(2.419,8.739)
                sommet(x,180.+courbe+cote*r.uniform(27.4,29.8),e,prof,hauteur,.167*sin(.033*x))
                if k%3:
                    sommet(x+1.884*s,180.+courbe+cote*25.549,e*.694,prof*.737,
                           hauteur*.821,-.041)
            if k%3==2:
                sommet(x+s*2.35,211.+courbe,r.uniform(4.9,7.19),4.317,4.173+k*.597,.138)
        for k in range(3):
            x=s*(17.843+k*8.371)+(-4.291 if s<0 else 0.)
            sommet(x,214.621+k*3.873,3.413+k,3.638,2.816+k*.767,-.31*s)
        # Éboulis au pied des ruptures dans la gorge sèche. Le milieu reste franchissable.
        for j in range(12):
            x=s*(14.695+j*8.342+r.uniform(-1.839,2.553))
            bord=r.choice((-1,1))
            z=180.+5.*sin(.033*x)+bord*r.uniform(9.568,15.347)
            e=r.uniform(.634,1.732)
            cassure(lot,P(x,haut(x,z)-.184,z),X,e,r.uniform(.547,1.966),e*.765,
                    -.744,(BRUN,GRES,ROSE))
            for k in range(11):
                dx,dz=r.uniform(-3.17,3.456),r.uniform(-3.517,2.821)
                t=P(x+dx,haut(x+dx,z+dz)-.061,z+dz)
                b=e*r.uniform(.093,.422)
                o.boule(t,(b,b*.479,.726*b),r.choice((OCRE,GRES,BRUN)),ROC,6,3)
        # Chutes de taille et déblais triés au pied des lits.
        for k in range(68):
            x=s*r.uniform(14.989,86.)
            z=r.uniform(214.,236.)
            if x<0 and x>-21.076 and z<222.:
                continue
            e=r.uniform(.064,.387)
            p=P(x,haut(x,z)-e*.151,z)
            o.boule(p,(e,.426*e,.711*e),r.choice((OCRE,GRES,BRUN)),ROC,6,3)
            for j in range(2):
                dx,dz=r.uniform(-.416,.587),r.uniform(-.68,.578)
                t=P(x+dx,haut(x+dx,z+dz)-.015,z+dz)
                d.boule(t,(e*.436,e*.246,e*.313),r.choice((OCRE,GRES,BRUN)),ROC,5,3)


def levre(lot):
    """Crête plate sans couvert. Fissures, stades de taille et pierre meurtrie à l'évent."""
    o,d,r=lot.o,lot.d,Random(610937)
    def cicatrice(p,u,v,l):
        points=[p]
        signe=r.choice((-1,1))
        for j in range(6):
            points.append(points[-1]+u*l*r.uniform(.139,.192)+v*signe*r.uniform(-.292,.368))
        for i,(a,b) in enumerate(zip(points,points[1:])):
            dep=.077*(1.-abs(i-2.6)/3.741)
            o.face([a+v*dep,b+v*dep,b-v*dep,a-v*dep],BRUN,ROC)
            d.face([a+v*dep*1.59,b+v*dep*1.59,b+v*dep,a+v*dep],"df9d69",ROC)
    for i in range(-173,174,3):
        if 28<=i<=42:
            continue
        a=radians(i)+r.uniform(-.014,.014)
        u,v=orientation(a)
        if i%4:
            p=autour(a,r.uniform(118.782,126.123),30.026)
            cicatrice(p,v,u,r.uniform(1.879,4.629))
        if (i+173)//3%3==0:
            continue
        p=autour(a,r.uniform(128.,130.239),30.)
        for k in range(3):
            t=p+u*r.uniform(-1.342,1.321)+v*r.uniform(-.438,.648)
            f=r.uniform(.123,.824)
            d.boule(t,(f,f*.132,f*.61),r.choice((OCRE,GRES,"bb8054")),ROC,6,3)
    # La lèvre intérieure à contre-jour. Trois veines des lits du grès
    # disparaissent par plages derrière une taille à la pointerolle.
    for j in range(3):
        trace=[]
        for i in range(82):
            a=radians(21.+i*.366)
            e=108.354+j*.997+.462*sin(a*22.+j*.3)+.233*sin(a*32.+.25*j)
            e=max(108.059,e+r.uniform(-.165,.167))
            largeur=r.uniform(.037,.187) if j==1 else r.uniform(.027,.104)
            trace.append((autour(a,e,30.023),autour(a,e+largeur,30.023)))
        for k,((a,b),(c,e)) in enumerate(zip(trace,trace[1:])):
            if k%21 in (4,5,6):
                continue
            o.face([a,c,e,b],"bb7855" if j==1 else "e5b47e",ROC)
        if j==1:
            for i in (0,5,12,16,19,21,24):
                u0,v0=orientation(radians(21.112+i))
                p=autour(radians(21.112+i),108.121,30.038)
                cicatrice(p,v0,u0,r.uniform(1.364,2.994))
    for j in (-1,1):
        for i in range(5):
            p=autour(radians(35.+j*(.746+i*.067)),109.79-.057*i,30.031)
            a,b=orientation(radians(35.+j*.711))
            w=a*.336+b*.086
            d.face([p-b*.035,p+w,p+b*.021],"895640",ROC)
    # L'évent est une entaille à ciel ouvert. Les blocs de rive et les coups de pic
    # au ras du sol interrompent les lignes sans empiéter sur le passage.
    u,v=orientation(radians(35.))
    centre=P()+Y*30.
    for s in (-1,1):
        for k in range(7):
            p=centre+v*(116.814+k*1.731)+u*s*(5.209+.077*k)
            o.bloc(p,(.333,.12,1.69),"bd8055",ROC,equerre(u))
            disque(d,p+Y*.077,Y,.119,.047,BRUN,FER,6)
            for j in range(6):
                q=p+Y*.024+v*(j-2.5)*.216+u*s*.533
                w=u*s*r.uniform(.344,.844)+v*r.uniform(-.071,.098)
                d.face([q-v*.031,q+w,q+v*.039][::s],BRUN,ROC)
                d.face([q+w,q+w*.861+v*.04,q+v*.039][::s],"e5af7c",ROC)
        for k in range(3):
            p=centre+v*(116.+k*4.616)+u*s*r.uniform(7.85,10.02)
            cicatrice(p,v,u,r.uniform(1.886,4.256))
        t=centre+v*127.081+u*s*4.674
        o.bloc(t-Y*1.424,(.5,2.833,.792),ROSE,GRÈS,equerre(u))
        for k in range(6):
            o.bloc(t-Y*(.205+.461*k)-v*.398,(.534,.372,.197),r.choice((GRES,OCRE,ROSE)),GRÈS,equerre(u))
    p=centre+v*127.589-Y*.148
    o.bloc(p,(9.314,.219,.729),OCRE,ROC,equerre(u))
    for k in range(-7,8):
        t=p+u*k*.631-v*.393-Y*.039
        o.bloc(t,(.617,.281,.228),r.choice((BRUN,GRES,OCRE)),GRÈS,equerre(u))
        disque(d,t-v*.132,v,.089,.073,OR,LAITON,4)
    for i in range(3):
        p=centre+v*(113.649+.818*i)+Y*.023
        for j in range(-4,5):
            q=p+u*1.046*j
            if (j+i)%7:
                pale(o,q,u,v,.986,.721,r.choice(("c88c61","c5885d","d29368")),ROC)
