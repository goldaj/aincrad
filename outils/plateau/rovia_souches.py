"""Des arbres nés sur un même tronc disparu à la corniche des Ours.

Chaque racine majeure rejoint le relief ou le fût. Leur ouverture s'agrandit
sur le sentier et se resserre en lisière. L'écorce, les épiphytes et les
lamelles des polypores restent en volume à hauteur de marche.
"""
from rovia_rivages import *
from rovia_ripisylve import sol,saule,roseau
from rovia_lieux import NEF_DES_BOIS, SUR_LE_FUT, HAUTEURS_FUT
from rovia_goulets import tresse
from rovia_sylvain import chene
from rovia_sylves import console,retombee

CENDRE="56443c"
AMBRE="925936"
CUIR="634431"
AUBIER="dfb575"
CHLORO=["5c8034","567033","647c2c","678a33","84a93b","829e34"]


def racine(g,o,c,p,u,v,t,r,bas,rayon,ampleur,k,axe):
    """Contrefort évasé à deux pieds. La section décroît du fût au sol."""
    epaisseur=r.uniform(.841,1.116)*rayon
    d=sol(t,p+u*ampleur+v*axe)
    f=d.lerp(p,.073)
    f.y=d.y+.729*rayon
    h=p.lerp(d,.482)+v*.326
    h.y=bas.y+(p.y-bas.y)*.741
    b=p.lerp(d,.83)-v*.118
    b.y=bas.y+(p.y-bas.y)*.361
    points=[p,h,b,f,d-Y*.712]
    sections=[epaisseur*j for j in (1.318,.954,.783,.621,.33)]
    ton=r.choice([CENDRE,CUIR,"634636","75503b","6a452d"])
    o.courbe(points,sections,ton,TRONC,12,lisser=True)
    # La tête entre dans le tronc, la pointe dans la terre. Les disques
    # intérieurs entre deux tronçons feraient de faux sols en descente.
    c.courbe(points,[x*.936 for x in sections],ton,PLEIN,10,cap=False)
    for j in range(6):
        # Nervures longitudinales à la jonction du cœur et des pieds.
        a=tau*(j+.816*r.random())/6.
        replis=[]
        for i,q in enumerate(points):
            z=(points[min(i+1,4)]-points[max(i-1,0)]).normalized()
            t0=v.cross(z).normalized()
            v0=z.cross(t0)
            a+=.211
            replis.append(q+(t0*cos(a)+v0*sin(a))*sections[i]*.913)
        o.courbe(replis,[epaisseur*x for x in (.12,.166,.183,.127,.013)],
                 melange(ton,1.+r.uniform(-.136,.334)),TRONC,6,lisser=True)
    if k%2==0:
        q=b.lerp(f,.46)-u*epaisseur*.551
        g.pose("prairies","Polypore%d"%r.randrange(4),q,angle(-u)-pi*.5,r.uniform(.79,1.183),79)
    for j in (-1,1):
        dd=sol(t,d+u*r.uniform(1.,3.716)+v*r.uniform(.713,1.963)*j)
        m=d.lerp(dd,.434)+v*.221*j
        m.y=sol(t,m).y+.178
        o.courbe([f,m,dd-Y*.123],[epaisseur*.489,.176,.039],ton,TRONC,8,lisser=True)
        for z in range(2):
            q=m+v*j*r.uniform(.05,.79)
            g.pose("prairies","Oxalis%d"%r.randrange(4),sol(t,q),r.uniform(.0,tau),r.uniform(1.16,1.841),48)
        touffe(g,sol(t,m+u*.384),r,r.uniform(.716,1.427))
    # Sous le coude supérieur, plantes pendantes qui s'arrêtent avant les yeux.
    if r.random()>.257:
        m=p.lerp(h,.934)
        for i in range(4):
            q=m+u*i*.187+v*r.uniform(-.547,.471)
            tresse(o,q,u,r,max(.481,(m.y-bas.y-2.964)*r.uniform(.354,.672)),.863,i==1)
        touffe(g,m+Y*epaisseur*.814,r,1.142)
    # Les touffes suivent le côté éclairé du contrefort. Les consoles
    # sortent du bois sous le même angle que la fibre de la racine.
    r0=Random(int(abs(d.x*137.3+d.z*311.)))
    if k%3!=1:
        q=b.lerp(f,.832)-u*epaisseur*.524
        touffe(g,q,r0,.767,fleuri=k%2==0)
        if k%2==1:
            for j in range(3):
                a=b.lerp(f,.164+j*.274)-u*(epaisseur*.648)+v*(.194*sin(j*3.712))
                console(o,a,-u,v,.348+.07*j,j)
    if k%3==0:
        q=h.lerp(b,.177)-u*.237
        tresse(o,q,-u,r0,r0.uniform(1.342,2.916),1.346,True)
    return h


def nervures(g,o,c,t,sol0,v,r,k):
    """Fût porté par les racines, cime soudée à celle de ses voisines."""
    u=Y.cross(v)
    e=[1.183,.969,1.449,1.091,1.231][k%5]
    decal=(-.54 if k%2 else .418)
    hauteur=6.9+1.236*cos(k*8.116)+.643*e
    depart=sol0+Y*hauteur+u*decal
    # Une partie du fût se prolonge dans les fourches, sans poteau au centre.
    tronc=[depart+Y*y*e+u*x*e+v*z*e for y,x,z in [
        (-.714,.0,.0),(1.327,.17,.036),(3.911,.268,.319),
        (7.68,-.424,.552),(10.641,-.67,1.018),(13.81,-.164,1.317),
        (16.71,.091,1.944),(19.476,1.362,1.712),(21.873,1.813,.786)]]
    sections=[e*x for x in (2.,1.766,1.643,1.427,1.36,1.241,1.104,.93,.533)]
    o.courbe(tronc,sections,CUIR,TRONC,16,lisser=True)
    c.courbe(tronc,[x*.955 for x in sections],CENDRE,PLEIN,12,cap=False)
    for j in range(17):
        a0=tau*j/17.
        points=[q+radial(a0+.186*i+.078*cos(k+i*.463))*sections[i]*.971 for i,q in enumerate(tronc)]
        o.courbe(points,[.213,.179,.191,.144,.103,.069,.083,.061,.013],
                 melange(CUIR,r.uniform(.779,1.319)),TRONC,6,lisser=True)
    for s in (-1,1):
        for j in range(3):
            p=depart+v*(j-1)*e*.861+u*s*.696*e+Y*r.uniform(-.329,1.145)
            h=racine(g,o,c,p,u*s,v,t,r,sol0,
                     e*r.uniform(.611,.912),r.uniform(4.14,5.719)*max(.97,e*.873),j+k,(j-1)*2.787)
            if j==1:
                b=h+u*s*1.061
                b.y+=.212
                for l in range(3): console(o,b+v*(l-1)*.434+Y*.29*l,u*s,v,.713-.116*l,k+l)
    # Des chandelles courtes et plusieurs bouquets séparés dans la canopée.
    for j in range(9):
        a=k*1.741+j*2.444
        n=radial(a)
        w=n.cross(Y)
        p=tronc[3+j%5]
        fin=p+n*r.uniform(5.166,9.743)*e+Y*(3.174+j*.647)*e
        q=p.lerp(fin,.378)-Y*1.14+w*.938
        b=q.lerp(fin,.544)-w*.118
        o.courbe([p,q,b,fin],[.729*e,.578*e,.314*e,.121],AMBRE,TRONC,10,lisser=True)
        if j in (1,4,7):
            ramee(g,q+Y*.149,angle(n),r,6,2.52,4.114,183)
        for j0 in (-1,0,1):
            t0=fin+w*(j0*r.uniform(2.433,4.216))+Y*r.uniform(-1.04,1.767)
            o.courbe([b,fin.lerp(t0,.368)-Y*.663,t0],[.202,.138,.042],CUIR,TRONC,7)
            e0=e*r.uniform(2.941,4.217)
            g.pose("frondes","Canop%d"%r.randrange(6),t0,a+.671*j0,(e0*1.329,e0*.745,e0))
            if j0:
                g.pose("frondes","Canop%d"%r.randrange(6),t0+Y*e0*.557,a+.6,(e0,e0*.713,e0*.864))
    return depart


def vieux_bois(o,c,a,b,r,rayon=.671):
    v=(b-a).normalized()
    u=v.cross(Y).normalized()
    w=u.cross(v)
    p=a.lerp(b,.624)+u*.234+Y*.049
    o.courbe([a,p,b],[rayon,rayon*.912,rayon*.824],CUIR,TRONC,14,lisser=True)
    c.fut(a,b,rayon,rayon*.814,CENDRE,PLEIN,11)
    for k in range(13):
        d=u*cos(k*tau/13.)+w*sin(k*tau/13.)
        fin=b+d*rayon*.809+v*r.uniform(.012,.417)
        o.courbe([a+d*rayon*.981,p+d*rayon*.89,fin],[.09,.113,.014],
                 r.choice([CUIR,CENDRE,AMBRE]),TRONC,6)
    disque(o,b+v*.097,v,rayon*.723,.219,AUBIER,TRONC,15)
    for n in range(1,7):
        anneau(o,b+v*.209,u,w,rayon*n*.101,.008,AMBRE,TRONC,19)
    for j in range(4):
        t=p.lerp(a,j/4.)+w*.612*rayon+u*.517*rayon
        console(o,t,u,v,r.uniform(.271,.427),j)

def tapis(g,o,c,t,chemin,r,plaques=True):
    """Le ruban de terre épouse le maillage du plateau jusque dans ses faibles creux."""
    d=.0
    precedent=[]
    i=0
    while d<=chemin.s[-1]+.05:
        largeur=1.386+.317*sin(.24*d)+.261*cos(.627*d)
        rang=[]
        # La dernière bande s'effile dans l'herbe des deux côtés.
        for j in [-1.21,-.941,-.683,-.377,0.,.377,.683,.941,1.21]:
            x,z=chemin.travers(d,j*largeur,base=2.314)
            marge=abs(j)
            h=.036-.078*max(0.,marge-.811)*2.78
            rang.append(point(x,t.hauteur(x,z)+h,z))
        if precedent:
            for j in range(len(rang)-1):
                ton=melange(["5d6b31","83854a","907148","98744d","957048","92734c","89844b","66712f"][j],
                            r.uniform(.918,1.068))
                a,b,e,f=precedent[j],rang[j],rang[j+1],precedent[j+1]
                for faces in ([a,b,e],[a,e,f]):
                    if (faces[1]-a).cross(faces[2]-a).y<=.00001:continue
                    o.face(faces,ton,TERRE)
        precedent=rang
        if i%3==0:
            s=r.choice((-1,1))
            x,z=chemin.travers(d,s*(largeur+.234+r.random()*.61),base=1.947)
            q=point(x,t.hauteur(x,z),z)
            if q.y>3.918:
                g.pose("prairies","Oxalis%d"%(i%4),q,r.random()*tau,r.uniform(.812,1.561),51)
                if i%2==0:
                    touffe(g,q,r,r.uniform(.651,1.537),fleuri=i%4==0)
            if plaques and i%7==0:
                x,z=chemin.travers(d,s*r.uniform(.593,1.031),base=2.)
                q=point(x,t.hauteur(x,z),z)
                for k in range(6):
                    a=q+radial(r.random()*tau)*r.uniform(.0,.453)
                    a=sol(t,a)
                    w=r.uniform(.049,.179)
                    o.boule(a+Y*.006,(w,w*.439,w*.749),r.choice(CALCAIRES),ROC,6,3)
        if i%4==2:
            for s in (-1,1):
                x,z=chemin.travers(d,s*(largeur+r.uniform(1.156,4.24)),base=3.116)
                q=point(x,t.hauteur(x,z),z)
                if q.y>3.918:
                    if i%12==6:
                        couleur(g,q-Y*.128,r.random()*tau,r,r.uniform(.76,1.524),r.choice([0,2,4,5]))
                    else: touffe(g,q,r,r.uniform(.8,2.1))
        d+=.486
        i+=1


def chapelle(g,o,c,t,r):
    """Quatre souches pontent le chemin vers l'eau, un drageon ferme le fond."""
    from rovia_lieux import Ligne
    l=Ligne(NEF_DES_BOIS)
    tapis(g,o,c,t,l,r)
    for k,i in enumerate((2,4,6,8)):
        p,q=NEF_DES_BOIS[i]
        a,b=NEF_DES_BOIS[i-1]
        x,z=NEF_DES_BOIS[i+1]
        v=point(x-a,.0,z-b).normalized()
        m=point(p,t.hauteur(p,q),q)
        nervures(g,o,c,t,m,v,r,k)
    for i,(x,z,h) in enumerate([(2216.,-1762.,21.386),(2241.,-1765.,26.157),
                                (2215.,-1776.,34.153),(2243.,-1773.,23.821),
                                (2221.,-1749.,19.418),(2239.,-1743.,23.821)]):
        p=point(x,t.hauteur(x,z),z)
        chene(g,o,c,p,i*2.381,h,r,.741)
        for k in range(15):
            q=sol(t,p+radial(k*2.49)*r.uniform(2.671,6.127))
            if k%4==0:
                g.pose("prairies","Polypore%d"%(k%3),q,angle(q-p),.78,63)
            touffe(g,q,r,r.uniform(.781,1.872),fleuri=k%5==1)
    for i,(x,z,dx,dz) in enumerate([(2218.,-1759.,9.2,2.41),(2246.,-1757.,-4.841,2.97),
                                   (2236.,-1762.,3.164,-8.22),(2221.,-1779.,3.1,-8.73),
                                   (2235.,-1780.,6.38,4.24),(2224.,-1804.,-3.68,-7.10),
                                   (2238.,-1806.,5.81,-3.22),(2274.,-1823.,-5.73,-3.71),
                                   (2307.,-1832.,8.15,3.8),(2333.,-1818.,9.21,-2.14)]):
        a,b=point(x,.0,z),point(x+dx,.0,z+dz)
        rayon=r.uniform(.438,.713)
        vieux_bois(o,c,sol(t,a)+Y*rayon*.631,sol(t,b)+Y*rayon*.794,r,rayon)
        for j in range(23):
            p=sol(t,a.lerp(b,r.random())+radial(j*2.4)*r.uniform(.414,1.718))
            g.pose("prairies","Oxalis%d"%r.randrange(4),p,r.random()*tau,r.uniform(.83,1.7),54)
            if j%4==0:touffe(g,p,r,r.uniform(.841,1.523))
    # Contre-jour en revenant dans la clairière.
    for j in range(5):
        d=radial(.345+pi*j/6.)
        a=point(2230.,.0,-1760.)
        q=sol(t,a+d*r.uniform(4.427,10.812))
        for i in range(17):
            t0=sol(t,q+radial(i*2.413)*r.uniform(.231,2.811))
            if i%3==0: couleur(g,t0-Y*.138,angle(d),r,1.143,1)
            else: touffe(g,t0,r,r.uniform(.721,1.217),fleuri=i%2==1)

def rive_nord(g,o,c,t,r):
    """Tronc brisé par la foudre. Le bois fendu sert de belvédère au-dessus de l'eau."""
    points=[point(x,h,z) for (x,z),h in zip(SUR_LE_FUT,HAUTEURS_FUT)]
    p=points[2]
    u=X
    fin=points[-1]
    suite=points[2:]+[fin-Z*1.521+Y*.018]
    # Les éclats de bois ont des sections droites sur la fente. Les deux
    # rives internes sont jointives et l'écorce passe sous le tronc.
    avant=None
    for i,(a,b) in enumerate(zip(suite,suite[1:])):
        for j in range(7):
            if i>0 and j==0: continue
            h=j/6.
            m=a.lerp(b,h)
            n=i+h
            rayon=2.287-.131*n
            section=[m+u*rayon*s+Y*y*rayon for s,y in [
                (-1.074,-.162),(-.973,-.012),(-.82,.017),(-.74,-.008),
                (-.36,.002),(-.12,.004),(.23,.012),(.37,.005),
                (.684,-.004),(.716,-.024),(.87,.014),(.981,-.061),
                (1.091,-.346),(.981,-.697),(.779,-1.121),(.311,-1.322),
                (-.24,-1.418),(-.713,-1.232),(-1.,-.793),(-1.111,-.417)]]
            if avant:
                for k,v in enumerate(section):
                    f=[avant[k-1],section[k-1],v,avant[k]]
                    ton=melange([CUIR,CENDRE,AMBRE,AUBIER,"bc8c5c","c6935b","c2976d",
                                 "a7774f","c18553","835331","af7545","98703f"][k],.974+r.random()*.071) if k<12 else CUIR
                    o.face(f,ton,TRONC)
                    if k==0 or k==1 or k>11: c.face(f,ton,PLEIN)
                ruban(c,dernier,m,-X,(rayon-.018)*1.962,FONCE,PLEIN)
            avant=section
            dernier=m
    face=fin-Z*1.539-Y*1.147
    o.face(list(reversed(avant)),AUBIER,TRONC)
    c.face(list(reversed(avant)),FONCE,PLEIN)
    for k in range(8):
        anneau(o,face-Y*.018,X,Y,(k+1)*.142,.022,CUIR,TRONC,18,rayon_v=(k+1)*.115)
    # Une fourche cassée épouse la pente et protège la pointe du tronc.
    for s in (-1,1):
        for i in range(1,len(suite)):
            a,b=suite[i-1],suite[i]
            w0,w1=2.287-.131*(i-1),2.287-.131*i
            a=a+X*(w0*.932*s)
            b=b+X*(w1*.932*s)
            p0=a-Y*.478
            t0=a+Y*.937
            t1=b+Y*(.627 if i==len(suite)-1 else .937)
            coude=.713 if i==len(suite)-1 else 1.163
            o.courbe([p0,a+X*s*.168,t0,a.lerp(b,.6)+Y*coude,t1],
                      [.397,.282,.187,.156,.124],AMBRE,TRONC,8,lisser=True)
            c.poutre(a+Y*.543,b+Y*.543,1.176,CUIR,PLEIN,.347)
            for k in range(4):
                rm=a.lerp(b,(k+.37)/4.)+Y*.067
                touffe(g,rm,r,r.uniform(.483,.939),fleuri=k%3==0)
            if i in (2,3):
                g.pose("prairies","Polypore%d"%r.randrange(3),t0-X*.121*s-Y*.622,
                       angle(X*s)-pi*.5,.818,69)
        # Le bord se recourbe vers le bas avant le vide. L'extrémité
        # ébréchée reste sous la ligne de vue, même en regardant les chutes.
        a=suite[-1]+X*w1*.932*s
        o.courbe([a-Y*.347,a+Y*.627,a-X*.367*s+Y*.449,a-X*1.125*s+Y*.27,a-X*1.619*s+Y*.315],
                 [.236,.159,.119,.099,.063],AMBRE,TRONC,10,lisser=True)
        for j in range(8):
            q=a+X*s*r.uniform(-.476,.191)+Z*r.uniform(.133,1.216)
            touffe(g,q,r,r.uniform(.317,.689),fleuri=j%2==1)
        for j in range(3):
            q=a+Y*(.511+.134*j)+X*s*(.111*j-.14)
            console(o,q,Z,X,.172+j*.035,j)
        branche=a+X*s*.193+Z*2.225
        if s==1:
            # La dernière branche encadre l'échappée nord sans traverser l'appui.
            q=branche+X*1.915+Y*3.746
            bout=branche-X*.415+Y*5.057-Z*1.194
            o.courbe([branche-Y*.813,branche+X*1.926+Y*.914,q,bout],
                      [.578,.384,.264,.141],CUIR,TRONC,9,lisser=True)
            for j in range(7):
                t0=bout+radial(j*2.413)*r.uniform(.56,2.417)+Y*r.uniform(-.18,1.048)
                o.fut(q,t0,.131,.039,CUIR,TRONC,7)
                g.pose("frondes","Canop%d"%(j%6),t0,j*.897,(1.378,.696,1.513))
                if j%2==0:tresse(o,t0,-Z,r,1.872,.83,j>0)
    # La hauteur du contact est celle du rebord, suffisante pour retenir le pied.
    c.bloc(fin-Z*1.399+Y*.161,(3.218,.428,.222),FONCE,PLEIN)
    # Jonction des deux extrémités, branches mortes et bouquets vers le vide.
    for j in (0,1,2):
        a,b=suite[j],suite[j+1]
        cote=-X if j!=1 else X
        q=a.lerp(b,.318)-Y*.913+cote*1.634
        pousse(g,o,q,cote,r,2.284,c)
    for j in range(9):
        x,z=SUR_LE_FUT[0]
        t0=point(x,.0,z)+X*(j-4)*.847-Z*(6.741+j*.714)
        z0=sol(t,t0)
        if z0.x<2256.391:
            touffe(g,z0,r,r.uniform(.917,1.367),fleuri=j%2==1)
    # Le seuil doit rester au-dessous des yeux sur le belvédère.
    for x,z,h,l,jet in [(2247.,-1848.,44.12,12.743,6.972),
                        (2237.,-1844.,41.114,4.622,5.217),
                        (2273.,-1859.,44.36,5.411,4.33)]:
        q=point(x,1.,z)
        banquette(g,q+Y*(h-.416),-Z,l*1.112,35.6,21.14,r,True)
        projetee(g,q,-pi*.5,h,l,jet,r)
        for i in (-1.,1.):
            a=q+X*l*.674*i-Z*1.073
            for k in range(3):
                p0=a+Y*(h*(k+.43)*.311)+Z*(k*2.881)
                banquette(g,p0,-Z,7.618,22.,18.833,r)
                if k==1:pousse(g,o,p0,-Z,r,2.71,c)


def lisiere_est(g,o,c,t,r):
    """À l'est, l'affleurement et les racines qui agrippent la pierre."""
    # Fougères au sol et érables en surplomb. Le chenal est 46 m plus bas.
    for j,p in enumerate([(2298.,-1815.),(2327.,-1825.),(2341.,-1806.),(2343.,-1780.)]):
        q=point(p[0],t.hauteur(*p),p[1])
        for k in range(9):
            b=q+radial(k*2.4)*r.uniform(1.411,5.884)
            if k%4==0:couleur(g,sol(t,b),k*1.238,r,1.16,j)
            else:touffe(g,sol(t,b),r,1.216,fleuri=True)
    for j,(x,z) in enumerate([(2335.,-1828.),(2326.,-1802.),(2343.,-1773.)]):
        q=point(x,t.hauteur(x,z),z)
        chene(g,o,c,q,j*1.011,18.424+j*3.16,r,.797)
        pousse(g,o,q,X,r,3.346,c)
    for j in range(6):
        z=-1813.+j*8.371
        p=point(2382.,1.,z)
        avec=t.rive(p.x,p.z,-1.,.0,87.,1.)
        if not avec:continue
        q=point(avec[0],1.,avec[1])
        for i in range(3):
            b=q+Y*(11.+i*12.642)+X*(3.25-2.116*i)
            banquette(g,b,X,12.451,17.274,12.173,r,True)
            if j%2==1 and i!=2: pousse(g,o,b,X,r,r.uniform(2.346,4.146),c)
        if j==3:
            rideau(g,q+X*3.751,.0,35.762,7.821,6.458,r)
        else:
            for k in range(6):
                a=q+X*r.uniform(4.713,11.74)+Z*r.uniform(-2.14,3.282)
                g.pose("jardins","Nenuphar%d"%r.randrange(3),a+Y*.021,k*1.634,r.uniform(.64,1.613),172)


def ravin(g,o,c,t,r):
    """Contrechamp du hêtre. Les colonnes de racines plongent depuis la rive
    opposée. Des bouleaux isolés occupent les terrasses ouvertes par l'eau."""
    # Chaque bouquet part d'un pied de falaise mesuré, même sur les deux
    # inflexions du cours. Les griffes rejoignent des assises distinctes.
    for j,x in enumerate((2119.,2137.,2161.,2195.,2212.,2224.,2231.,2268.,2293.,2316.,2334.,2376.)):
        cote=t.rive(x,-1921.,.0,-1.,153.,1.)
        if cote is None:continue
        p=point(cote[0],1.,cote[1])
        u=radial(.958+.537*min(1.,j*.134))
        v=Y.cross(u)
        w=r.uniform(12.562,24.482)
        h=r.uniform(38.1,46.6)
        for i in range(5):
            q=p+Y*(h*(i+.906)/5.)+u*r.uniform(4.861,12.631)+v*r.uniform(-3.2,3.55)
            banquette(g,q,u,w*r.uniform(.761,1.171),15.741,19.442,r,i%2==1)
            if i>=1:
                f=q+v*r.uniform(-4.676,4.114)
                if (i+j)%3==0:
                    pousse(g,o,f,u,r,r.uniform(3.12,5.981),c)
                for k in range(3):
                    retombee(g,f+v*(k-1)*1.172,u,r.uniform(2.681,6.572),1.341,k%2==0,264)
            if i in (0,1,2) and j in (0,1,5,7,9):
                saule(g,c,q-u*2.844-Y*.273,angle(v)+i*.931,r.uniform(7.451,13.43),j%4)
        if j in (2,3,6,9,10):
            a=p+u*12.881
            puissance=h-r.uniform(.36,1.132)
            for i in range(3):
                banquette(g,a-u*1.41+Y*(puissance*(i+1)/3.),u,w,puissance*.518,23.18,r,True)
            projetee(g,a,angle(u),puissance,13.83 if j==3 else r.uniform(3.928,7.196),r.uniform(5.181,8.211),r,j==3)
        if j in (1,4,8):
            b=q-u*3.84-Y*.927
            lisiere=Random(47122+j)
            chene(g,o,c,b,angle(v),{1:18.92,4:32.576,8:21.315}[j],r,1.21)
            for i in range(4):
                ar=b+v*(i-1.6)*3.11-u*2.512-Y*.216
                saule(g,c,ar,angle(v)+i*.83,lisiere.uniform(9.876,19.415),(i+j)%4)
                pousse(g,o,ar-v*1.291,u,lisiere,3.686,c)
                calotte(g,ar+u*1.222,u,6.972,5.118,lisiere,1.4,True,296)
            for s in (-1,1):
                m=b+u*1.447+v*s*4.391-Y*8.331
                a=p+u*6.477+Y*15.361+v*s*8.447
                z=p+u*12.943+v*s*12.622+Y*7.376
                banquette(g,z,u,9.556,13.642,18.19,r,True)
                o.courbe([b+Y*3.177,m,a,z-Y*3.22],[2.671,1.792,1.327,.216],CUIR,TRONC,11,lisser=True)
        for k in range(6):
            q=p+u*r.uniform(16.34,26.721)+v*r.uniform(-6.,7.)-Y*.45
            roseau(g,q,k*2.41,r,r.uniform(1.727,3.216),k%3)
    # La lèvre du bassin dessine un fer à cheval autour de la petite plage.
    # Les saules ne doivent pas refermer l'espace entre le hêtre et le ciel.
    for k in range(18):
        a=pi*.996+k*.138
        u=radial(a)
        q=point(2222.,1.,-1900.)+u*(13.+2.286*cos(a*5.7))
        h=2.151+4.17*sin(k*.614)**2
        v=Y.cross(u)
        banquette(g,q+Y*h,u,r.uniform(5.79,11.235),h+4.153,11.576,r,True)
        if k in (3,7,11,15):
            saule(g,c,q+Y*(h-1.139)-u*2.814,a+.571,r.uniform(9.71,17.316),k//4)
        if k%4==0:pousse(g,o,q+Y*(h-.617)-u*.764,u,r,2.273,c)
        for i in range(6):
            f=q+u*r.uniform(4.671,8.479)+v*r.uniform(-4.3,4.83)+Y*.018
            g.pose("jardins","Nenuphar%d"%((i+k)%3),f,i*1.69,r.uniform(.812,2.131),149)
    for k in range(7):
        a=point(2221.,1.,-1902.)+radial(k*2.41)*r.uniform(1.43,7.836)
        banquette(g,a+Y*1.027,Z,8.143,4.526,9.317,r,True)
        touffe(g,a+Y*.992,r,r.uniform(1.16,2.24),fleuri=True)


def souches(sortie):
    g=Fabrique("Souches004","rovia",sortie)
    t=Relief(sortie)
    for j,(cle,nom,creer) in enumerate([("nef_des_bois","NefDesBois",chapelle),
                ("arbre_sur_leau","HetreDuRavin",rive_nord),
                ("rive_des_ours","CornicheEst",lisiere_est),
                ("ravin_des_ours","EchappeeDuHetre",ravin)]):
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        creer(g,o,c,t,Random(672581+j*127))
        g.ajouter(cle,o,c)
    g.finir((2251.,47.,-1814.),91.)
