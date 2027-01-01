"""L'axe du vent et les rues concentriques de Pramio."""
# ruff: noqa: F403,F405
from lexio_pramio_atelier import *
from lexio_pramio_plan import rues


def ailes(o,d,p,u,r,ton,n=6,a=.171):
    """Des lattes en éventail portent chacune un lé de lin bicolore."""
    v=u.cross(Y)
    for k in range(n):
        angle=a+tau*k/n
        t=u*cos(angle)+Y*sin(angle)
        b=-u*sin(angle)+Y*cos(angle)
        o.poutre(p+t*r*.078,p+t*r,.151,CHENE,BOIS)
        for i in range(4):
            q=p+t*r*(.316+i*.158)
            w=q+t*r*.152
            e=b*r*(.097+i*.021)+v*r*.027
            f=b*r*(.117+i*.021)+v*r*.027
            o.face([q,w,w+f,q+e],LAIT if i%2 else ton,TOILE)
            o.poutre(q,q+e,.073,MIEL,BOIS)
            d.poutre(q+e,w+f,.043,OCRE,BOIS)
            d.poutre(w,w+f,.046,MIEL,BOIS)
    disque(o,p,v,r*.183,.479,CHENE,BOIS,12)
    corolle(o,p+v*.241,u,Y,r*.146,AZUR)


def campanile(m,p,u,h,ton,vent):
    v=u.cross(Y)
    o,d=m.o,m.d
    for s in (-1,1):
        for t in (-1,1):
            pilier(m,p+u*s*3.624+v*t*3.624,6.378,.525)
        for axe in (u*s,v*s):
            a=p+axe.cross(Y)*3.624
            arche(o,d,a,axe,7.23,6.164,LAIT)
            o.bloc(a+Y*6.112,(7.592,.559,.775),CREME,GRÈS,equerre(axe))
            for x in (-1,1):
                q=a+axe*3.644*x
                lanterne(o,q+Y*3.048+axe.cross(Y)*.772,axe,1.196,AMBRE,FERRE)
                d.poutre(q+Y*3.482,q+Y*3.719+axe.cross(Y)*.793,.089,BRONZE,LAITON)
    m.bloc(p+Y*6.427,(8.722,.618,8.722),TUF,GRÈS,u)
    m.fut(p+Y*6.557,p+Y*h,4.236,3.271,LAIT,CHAUX,16)
    for y,r,t,c in ((6.844,4.647,.409,OCRE),(7.259,4.349,.456,ton),(h-1.,3.531,.236,ROUILLE),
                    (h,3.982,.614,CREME),(h+.349,4.329,.268,ton)):
        disque(o,p+Y*y,Y,r,t,c,GRÈS,16)
    for k in range(8):
        f=radial(k*pi/4+.194)
        b=Y.cross(f)
        q=p+Y*10.339+f*3.993
        croisee(o,d,q,b,1.197,2.619,ton,1)
        corolle(o,q+Y*2.081-f*.141,b,Y,.478,ton)
        if not vent:
            pilier(m,p+Y*(h+.434)+f*3.517,4.189,.294)
            t=p+Y*(h+.624)+f*3.663
            palissade(o,d,t,b,2.852,ton)
    y=h if vent else h+4.429
    if vent:
        q=p+Y*(h-2.873)
        m.fut(q,q+v*5.691,.518,.42,MIEL,BOIS,10)
        ailes(o,d,q+v*5.622,u,7.176,PAILLE,6)
    else:
        o.poutre(p+Y*(y-1.771),p+Y*y,.262,OR,LAITON)
        o.fut(p+Y*(y-3.588),p+Y*(y-1.053),1.415,.677,BRONZE,LAITON,14)
        disque(o,p+Y*(y-3.582),Y,1.507,.287,OR,LAITON,14)
        disque(o,p+Y*(y-3.924),Y,.239,.524,FERRE,FER,10)
    m.fut(p+Y*(y+.348),p+Y*(y+4.667),4.728,.289,ton,TUILE,16)
    for i in range(16):
        f=radial(i*tau/16)
        o.poutre(p+Y*(y+.36)+f*4.74,p+Y*(y+4.681)+f*.298,.109,OCRE,BOIS)
    disque(o,p+Y*(y+5.057),Y,.138,2.352,OR,LAITON,10)
    o.boule(p+Y*(y+4.784),(.462,)*3,AMBRE,LAITON,10,6)
    o.face([p+Y*(y+5.409),p+Y*(y+6.224),p+Y*(y+5.855)-X*3.657],ROUILLE,TOILE)


def marche(m,p,u,k):
    v=u.cross(Y)
    o,d=m.o,m.d
    ton=PEINTURES[k]
    for s in (-1,1):
        for t in (-1,1):
            a=p+u*s*4.691+v*t*3.128
            m.fut(a,a+Y*4.178,.181,.17,CHENE,BOIS,9)
            disque(o,a+Y*.336,Y,.328,.724,CREME,GRÈS,9)
            disque(o,a+Y*3.835,Y,.277,.112,OR,LAITON,8)
            o.poutre(a+Y*2.992,a-u*s*1.33+Y*4.06,.116,CHENE,BOIS)
        o.poutre(p+v*s*3.128-u*4.886+Y*4.128,p+v*s*3.128+u*4.886+Y*4.128,.223,MIEL,BOIS)
        o.poutre(p+u*s*4.691-v*3.241+Y*4.127,p+u*s*4.691+v*3.241+Y*4.127,.211,MIEL,BOIS)
        banne(o,p+v*s*3.283+Y*4.179,u*s,9.848,1.521,.633,ton,13)
        a=p+u*s*3.912
        m.bloc(a+Y*.491,(4.637,.926,1.081),MIEL,BOIS,v)
        o.bloc(a+Y*.969,(4.86,.13,1.157),ton,ÉTOFFE,equerre(v))
        for i in range(-2,3):
            q=a+v*.906*i+Y*1.041
            if (i+k)%3==0:
                baril(o,q,.592,.271,8)
            elif k%2:
                caisse(o,q,(.736,.261,.784),v)
                for j in range(7):
                    w=q+radial(j*2.39)*.231+Y*.267
                    d.boule(w,(.127,.147,.13),PAILLE if i%2 else ROSE,FRUIT,6,4)
            else:
                pot(o,q,.318,.506,PEINTURES[(i+k)%8],True,8)
                touffe(d,q+Y*.447,m.r,.979,ROSE)
    toit(o,d,m.c,p+Y*4.16,u,10.393,6.875,1.979,ARGILE if k%2 else OLIVE,1.81)
    for i in (-1,0,1):
        a=p+u*3.29*i+Y*3.585
        o.poutre(a,a+Y*2.197,.048,DATTE,BOIS)
        lanterne(d,a,u,1.113,AMBRE,FERRE)


def place(g,recul):
    m=Fixe(g,"rose","Rose")
    o,d=m.o,m.d
    for i,(r,ton) in enumerate(((39.41,TUF),(38.785,CREME),(19.9,OCRE),(19.546,LAIT),
                                (12.57,OLIVE),(11.931,CREME),(4.1,AZUR))):
        disque(o,C+Y*(.013+.004*i),Y,r,.006,ton,GRÈS,80)
    for k in range(32):
        u=radial(k*tau/32)
        v=Y.cross(u)
        a=C+Y*.023+u*37.323
        chevron(o,a,u,v,1.369,2.193,PAILLE if k%2 else ARGILE)
        for i in range(9):
            b=C+Y*.052+u*(8.832+i*1.191)
            t=b+v*.784+u*.591
            if k%4==0:
                d.poutre(b,t,.061,OR,LAITON)
                d.poutre(b,t-v*1.568,.061,OR,LAITON)
    etoile(o,C+Y*.041,X,-Z,11.771,ARGILE,8,.411)
    etoile(o,C+Y*.048,X,-Z,8.991,PAILLE,8,.449)
    # Le repère du portail est traversé par neuf axes, l'émail reste au sol.
    anneau(o,C+Y*.059,X,Z,3.018,.024,CIEL,LAMPE,40)
    for k,a in enumerate((68.,113.,158.,248.,293.,338.)):
        f=radial(radians(a))
        p=C+f*28.517
        u=Y.cross(-f)
        if not recul.placer(p.x,p.z,7.117):
            raise ValueError(f"Arcade hors emprise à {a}°")
        if k in (1,4):
            campanile(m,p,u,18.149 if k==1 else 15.267,ARGILE if k==1 else AZUR,k==1)
        else:
            marche(m,p,u,k)
        g.eclairer(p+Y*2.881,FEUX[1],6.013,1.398)
        # Deux ailes de jardins laissent le regard et le raccourci au milieu.
        for s in (-1,1):
            t=C+f*19.717+u*s*2.901
            m.fut(t,t+Y*.614,1.361,1.543,OCRE,GRÈS,10)
            disque(o,t+Y*.681,Y,1.583,.165,LAIT,GRÈS,10)
            disque(o,t+Y*.807,Y,1.436,.106,OLIVE,TERRE,10)
            for i in range(7):
                a=t+Y*.843+radial(i*tau/7)*1.01
                touffe(o,a,m.r,1.016,m.r.choice(JASMIN),11)
            if k%3==1:
                pilier(m,t+Y*.807,3.469,.264,TUF)
                lanterne(o,t+Y*4.782,u,1.188,AMBRE,FERRE)
                disque(o,t+Y*5.346,Y,.113,1.02,BRONZE,LAITON,8)
                o.face([t+Y*5.877,t+Y*4.979,t+Y*5.336+u*1.715*s],ARGILE,TOILE)
            else:
                pot(o,t+Y*.843,.569,.931,PEINTURES[k],True,12)
                gerbe(o,t+Y*1.717,m.r,1.328,True,n=17)
            q=p+u*s*5.936
            pot(o,q,.656,1.298,ROUILLE,True,10)
            gerbe(o,q+Y*1.167,m.r,1.587,n=21)
            m.c.bloc(q+Y*.611,(1.011,1.226,1.016),CREME,PLEIN)
    m.ajouter()


def bord(g,plan,recul):
    m=Fixe(g,"lices","Enceinte")
    o,d=m.o,m.d
    # Chaque travée s'efface devant les issues des voies de la carte.
    n=192
    for i in range(n):
        angle=tau*(i+.5)/n
        t=radial(angle)
        u=Y.cross(t)
        q=C+t*207.61
        if not recul.libre(q.x,q.z,4.557):
            continue
        h=2.539+.318*sin(angle*7)+.185*cos(angle*15)
        m.bloc(q+Y*(h*.5-.098),(6.822,h+.225,.734),CREME,GRÈS,u)
        o.bloc(q+Y*h,(6.866,.229,.996),ARGILE,TUILE,equerre(u))
        o.bloc(q+Y*(h-.302),(6.894,.187,.812),TUF,GRÈS,equerre(u))
        a=C+radial(i*tau/n)*207.639
        m.bloc(a+Y*(h*.5+.116),(1.063,h+.431,1.114),TUF,GRÈS,u)
        o.bloc(a+Y*(h+.353),(1.314,.219,1.361),TERRECUITE,TUILE,equerre(u))
        if i%7==3:
            lanterne(o,a+Y*(h+.927),u,1.126,AMBRE,FERRE)
        if i%4==0:
            corolle(d,q-t*.378+Y*1.356,-u,Y,.569,AZUR)
    for i,points,l in rues(plan):
        if i<55 or i>=63: continue
        a,b=[P(x,SOL,z) for x,z in points[-2:]]
        u=Y.cross((b-a).normalized())
        v=u.cross(Y)
        p=b-v*2.013
        # Garder des piédroits indépendants des murs lorsque les rues tournent.
        pieds=[p+u*s*4.706 for s in (-1,1)]
        if all(recul.libre(t.x,t.z,1.147) for t in pieds):
            for t in pieds:
                pilier(m,t,5.889,.631,TUF)
                lanterne(o,t+v*.897+Y*2.988,u,1.136,AMBRE,FERRE)
                disque(o,t+Y*6.084,Y,.988,.412,ROUILLE,GRÈS,8)
                o.fut(t+Y*6.279,t+Y*8.179,1.061,.188,AZUR,TUILE,8)
            cintre(o,p+Y*3.989,u,v,4.312,2.351,.461,1.126,LAIT,GRÈS,18,claveaux=True,cle=.204)
            corolle(o,p+Y*6.651+v*.691,u,Y,.876,ARGILE)
            corolle(o,p+Y*6.651-v*.691,-u,Y,.876,ARGILE)
    m.ajouter()
    pave=Fixe(g,"rues","Pavés")
    for i,points,l in rues(plan):
        if i==2: continue
        rayon=i<63
        h=.009 if rayon else .023
        pts=[P(x,SOL+h,z) for x,z in points]
        tangentes=[]
        for j,q in enumerate(pts):
            a=pts[j-1] if j else pts[-2] if not rayon else q
            b=pts[j+1] if j<len(pts)-1 else pts[1] if not rayon else q
            tangentes.append(Y.cross((b-a).normalized()))
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            if (b-C).length<39.: continue
            if (a-C).length<39.: a=a.lerp(b,(39.-(a-C).length)/(b-a).length)
            u,v=tangentes[j],tangentes[j+1]
            r=l*.5
            pave.o.face([a-u*r,b-v*r,b+v*r,a+u*r],SABLE if rayon else "b09c86",GRÈS)
            for s in (-1,1):
                q=a+u*(r-.161)*s+Y*.006
                t=b+v*(r-.161)*s+Y*.006
                pave.o.face([q-u*.149,t-v*.149,t+v*.149,q+u*.149],PAILLE if rayon else CREME,GRÈS)
                dx=(t-q).normalized()
                n=max(1,round((t-q).length/1.76))
                for k in range(n):
                    p=q.lerp(t,(k+.5)/n)+Y*.004
                    pale(pave.d,p,Y.cross(dx),-dx,.254,(t-q).length*.938/n,
                         melange(TUF,.896+.157*sin(k+j*.44)),GRÈS)
    pave.ajouter()
