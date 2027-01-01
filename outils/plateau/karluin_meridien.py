"""Observatoire des ruines du sud. Une lunette de cuivre sur son méridien.

Le plan local de la terrasse pointe vers Karluin. Les deux accès sont
construits à partir des profils de coupe, avec leurs deux repos et des
avant-marches cousues au relief du jeu.
"""
from karluin_paliers import *
from karluin_verger import brassee
from karluin_lichen import VERT_MOUSSE,FOUGERES,nappe
from karluin_meridien_plan import sur,ALT,EST,SUD,DEBUT,BAS,VX,VZ


F=point(VX,.0,VZ)
U=F.cross(Y)
Q=point(*sur(-48.,24.))
MUR=("797382","696777","636076","78727f","647185","968b87")
JASPE=("bfa689","adad9f","9da399","938788","b68f7f","c5b495")
JAUNE="fde899"
PATINE="417476"
VERRE="3a948d"
OBSIDIENNE="242838"
CORAIL="a75337"
LAITON_OR="e5ae63"
FEUILLES_CLAIRES=("b6ca60","83b557","94bd69","799c44","94b55e","c0cb7a")


def q(x,z,h=ALT):
    return point(*sur(x,z,h))


def tube(g,o,d,c,r):
    # La lunette est un volume de décor. Les renvois et la bague
    # de mise au point sont visibles au même niveau que le regard.
    p=Q-F*6.124+Y*1.758
    t=Q+F*7.641+Y*9.281
    n=(t-p).normalized()
    m=U.cross(n).normalized()
    longueur=(t-p).length
    assemblage=((.0,.481,.141,.217,FER_BRUNI),(.481,.784,.231,.277,BRONZE),
                (.784,1.769,.302,.329,PATINE),(1.769,3.456,.441,.707,FER_BRUNI),
                (3.456,5.234,.722,1.014,PATINE),(5.234,7.621,1.161,1.223,CORAIL),
                (7.621,11.469,1.343,1.411,PATINE),(11.469,14.528,1.511,1.693,BRONZE),
                (14.528,longueur,1.734,1.857,PATINE))
    for j,(a,b,ra,rb,ton) in enumerate(assemblage):
        y,z=p+n*a,p+n*b
        o.fut(y,z,ra,rb,ton,CUIVRE,28,False)
        c.fut(y,z,ra,rb,PIERRE,PLEIN,10)
        for f,rho in ((y,ra),(z,rb)):
            e=min(.184,.241*rho)
            anneau(o,f,U,m,rho,e*.651,LAITON_OR,LAITON,28)
            anneau(d,f+n*e*.754,U,m,rho,.197*e,FERRURE,FER,28)
        if j<2: continue
        for i in range(12):
            u=U*cos(tau*i/12)+m*sin(tau*i/12)
            v=n.cross(u)
            x=y+u*ra
            w=z+u*rb
            d.poutre(x,w,.054,LAITON_OR if j%2==0 else CHOCOLAT,LAITON,.061)
            if j<4: continue
            for k in (.076,.929):
                clou(d,x.lerp(w,k)+u*.031,u,.068)
            if j in (5,7):
                a0=x.lerp(w,.5)
                disque(d,a0,u,.26,.061,OBSIDIENNE,ÉMAIL,16)
                rosace(d,a0+u*.039,v,n,.226,LAITON_OR,LAITON,7)
    for s,base,rayon in ((-1,p,.15),(1,t,1.851)):
        f=base+n*s*.028
        disque(o,f,n,rayon,.055,OBSIDIENNE,ÉMAIL,32)
        for i in range(6):
            rho=rayon*(.906-.126*i)
            f+=n*s*rayon*.018
            disque(o,f,n,rho,.027,melange(VERRE,.42+i*.094),ÉMAIL,32)
        a=f+U*rayon*.33+m*rayon*.317+n*s*.027
        disque(d,a,n,rayon*.127,.019,"c4fafa",LAMPE,16)
        anneau(d,f-n*rayon*.069*s,U,m,rayon*.663,rayon*.011,VERRE,LAITON,24)
    # Deux socles en marbre, un axe et deux secteurs de réglage dentés.
    pivot=p+n*(6.124/F.dot(n))
    axe=Q+Y*(pivot.y-Q.y)
    disque(o,axe,U,.341,6.434,BRONZE,LAITON,16)
    disque(c,axe,U,.354,6.434,PIERRE,PLEIN,10)
    for i in (-1,1):
        a=Q+U*i*2.39
        z=axe+U*i*2.39
        h=(z-a).length
        bloc(o,c,a+Y*.326,(2.144,.649,5.711),PONCE,GRÈS,U)
        o.fut(a+Y*.616,z,1.042,.577,PATINE,CUIVRE,12)
        c.fut(a+Y*.616,z,1.049,.577,PIERRE,PLEIN,10)
        for j in (-1,1):
            t=a+F*j*2.766+Y*.58
            for ob in (o,c): ob.poutre(t,z-Y*.684,.516,FER_BRUNI,FER,.42)
            d.poutre(t+U*.324*i,z+U*.314*i-Y*.668,.065,OR,LAITON,.154)
            pied=t-F*j*.36+Y*.363
            disque(o,pied+U*i*.733,U,.336,.208,FER_NOIR,FER,12)
            roue(d,pied+U*i*.857,F*i,Y,.427,7)
        for y in (.671,1.417,h-.99):
            disque(o,a+Y*y,Y,1.152-y*.084,.157,BRONZE,LAITON,12)
        disque(o,z,U,.82,1.139,PÂTE,GRÈS,14)
        roue(o,z+U*i*.856,F*i,Y,1.918,12,23,True)
        roue(d,z+F*1.744+U*i*.842-Y*1.926,F*i,Y,.767,8,11)
        o.poutre(z-Y*1.821,z+F*1.769+U*i*.788-Y*1.999,.177,BRONZE,LAITON)
        t=a-F*2.718
        assise(o,t+Y*.392,(1.876,.148,.181),PATINE,ÉMAIL,U)
        frise(d,t+Y*.391-F*.212,U,-F,1.816,.287,CHANT,PATINE)
        g.eclairer(a+U*i*1.581+Y*2.597,JAUNE,8.473,1.788)
    # Bague de mise au point et molette décalée côté ouest.
    for i in range(9):
        x=p+n*(.81+i*.094)
        anneau(d,x,U,m,.329,.024,OR,LAITON,16)
    disque(o,p+n*1.871-U*.437,U,.168,.578,FER_NOIR,FER,12)
    roue(d,p+n*1.871-U*.767,F,Y,.317,9,12)


def terrasse(g,o,d,f,c,r):
    # Le plan horizontal comprend huit côtés, deux d'entre eux avec accès
    # à la passerelle ou à la volée sud. Leur joint tombe sur le palier.
    def local(x,z):
        return Q+U*x+F*z
    coins=[(14.,5.79),(5.79,14.),(-5.79,14.),(-14.,5.79),
           (-14.,-5.79),(-5.79,-14.),(5.79,-14.),(14.,-5.79)]
    for i,((x,z),(u,v)) in enumerate(zip(coins,coins[1:]+coins[:1])):
        p,t=local(x,z),local(u,v)
        axe=(t-p).normalized()
        normal=axe.cross(Y)
        if normal.dot(p-Q)<.0: normal=-normal
        longueur=(p-t).length
        for lot in (o,c):
            lot.face([Q,p,t],MUR[i%6],GRÈS)
            lot.face([p,t,t-Y*15.,p-Y*15.],MUR[1],BLOC)
        o.poutre(p-Y*.61,t-Y*.61,.381,JASPE[0],GRÈS,.436)
        o.poutre(p-Y*.198,t-Y*.198,.139,BRONZE,LAITON,.196)
        d.poutre(p-Y*1.013,t-Y*1.013,.231,MUR[2],GRÈS,.423)
        # Reprise de maçonnerie entre les deux contreforts d'angle.
        centre=(p+t)*.5
        col=JASPE[(i+2)%6]
        for j in range(3):
            a=centre+axe*(j-1)*3.462+normal*.197-Y*5.167
            cintre(o,a,axe,normal,1.336,2.638,.331,.534,col,GRÈS,14,claveaux=True)
            for s in (-1,1):
                q0=a+axe*1.494*s
                o.bloc(q0-Y*4.312,(.337,8.769,.542),MUR[2],BLOC,equerre(axe))
                d.bloc(q0,(.539,.319,.728),JASPE[1],GRÈS,equerre(axe))
            if i==7: continue
            disque(o,a+Y*1.043,normal,.877,.167,PATINE,ÉMAIL,16)
            rosace(d,a+Y*1.043+normal*.092,axe,Y,.771,BRONZE,LAITON,7)
        a=p+(Q-p).normalized()*.946
        if i not in (0,1,7):
            h=(10.711,8.311,11.311,12.151,11.311,6.17,4.611,6.723)[i]
            colonne(o,c,a,.767,h,JASPE[i%6],i in (5,6),14,True)
            if i in (2,3,4):
                sommet=a+Y*h
                assise(o,sommet,(2.497,.326,2.491),MUR[1],GRÈS,axe,.07)
                brassee(f,sommet+Y*.194,1.731,FOUGERES,r,.667,14)
                for s in (-1,1):
                    lierre(d,sommet+normal*1.227*s,axe,normal*s,r,h*.633,1.91,VERT_MOUSSE,4)
        else:
            t0=a+Y*1.718
            bloc(o,c,a+Y*.856,(1.463,1.711,1.463),MUR[2],BLOC,axe)
            bloc(o,c,t0,(1.63,.213,1.634),JASPE[0],GRÈS,axe)
            baladeuse(g,o,d,t0+Y*.753,axe,1.647,JAUNE,.0,8.137,2.817)
        # Aligner l'ouverture de la balustrade sur le passage piéton.
        etendues=[(.0,longueur)]
        if i in (5,7): etendues=[(.0,longueur*.5-2.013),(longueur*.5+2.013,longueur)]
        for a,b in etendues:
            s=p+axe*a-normal*.162
            y=p+axe*b-normal*.162
            rambarde(o,c,s,y,1.614,BRONZE,1.173)
            d.poutre(s+Y*.894,y+Y*.894,.056,VERRE,ÉMAIL)
        for j in range(4):
            q0=p.lerp(t,(j+.5)/4.)
            if i in (7,5) and j in (1,2): continue
            lierre(d,q0-Y*.258+normal*.273,axe,normal,r,r.uniform(2.604,5.661),2.589,VERT_MOUSSE,4)
    for i in range(64):
        theta=i*tau/64.
        a=U*cos(theta)+F*sin(theta)
        b=U*cos(theta+tau/64.)+F*sin(theta+tau/64.)
        for j,(bas,haut) in enumerate(((.04,3.8),(3.8,5.1),(5.1,8.44),
                                      (8.44,11.33),(11.33,12.39),(12.39,13.787))):
            points=[Q+a*bas,Q+a*haut,Q+b*haut,Q+b*bas]
            ton=JASPE[(j+i%3)%6] if j not in (1,4) else (OBSIDIENNE if i%2 else BLEU_NUIT)
            o.face([p+Y*.012 for p in points],ton,GRÈS)
            d.poutre(Q+Y*.014+a*bas,Q+Y*.014+a*haut,.008,MUR[2],GRÈS,.018)
        t=Q+a*11.83+Y*.022
        u=a.cross(Y)
        if i%4==0: rosace(d,t,u,a,.424,LAITON_OR,LAITON,6)
        else: pale(d,t,u,a,.089,.581 if i%2==0 else .339,BRONZE,LAITON)
        if i%8: continue
        pic=Q+Y*.02+a*8.224
        base=Q+Y*.02+a*5.397
        for s in (-1,1):
            d.face([pic,base,base+u*s*.691],PATINE if s>0 else CORAIL,ÉMAIL)
    for r0 in (3.848,5.112,8.457,11.326,12.391,13.752):
        anneau(d,Q+Y*.012,U,F,r0,.023,LAITON_OR,LAITON,96)
    # Trois portions de nervure dressées sur les mêmes colonnes,
    # les claveaux du dernier pan se sont effondrés.
    for i in (2,3):
        p,t=local(*coins[i]),local(*coins[i+1])
        p+=(Q-p).normalized()*.946
        t+=(Q-t).normalized()*.946
        a=(p+t)*.5
        u=(t-p).normalized()
        v=u.cross(Y)
        cintre(o,a+Y*11.03,u,v,(p-t).length*.5-.436,4.176,.74,1.261,JASPE[4],19,claveaux=True)
        for s in (-1,1):
            cintre(d,a+Y*11.03+v*.697*s,u,v,(p-t).length*.5-.151,4.453,.079,.161,BRONZE,LAITON,18)
        t=a+Y*15.782
        disque(o,t,v,.936,1.281,PATINE,ÉMAIL,18)
        for s in (-1,1): roue(o,t+v*s*.673,u*s,Y,.843,7)
        baladeuse(g,o,d,a+Y*12.911,u,2.52,VERRE,2.189,14.187,3.191)


def parvis(o,d,c,relief,p,u,v):
    """Descendre du premier nez de marche au terrain, y compris en dévers."""
    def noeud(i,j):
        t=p+u*((i-4)*.2779*2.)+v*j*.794
        t.y+=(relief.hauteur(t.x,t.z)-.038-t.y)*(j/4.)
        return t
    for i in range(8):
        for j in range(4):
            a,b,s,t=noeud(i,j),noeud(i+1,j),noeud(i+1,j+1),noeud(i,j+1)
            for lot in (o,c):
                lot.face([a,b,s],MUR[(i+j)%6],GRÈS)
                lot.face([a,s,t],MUR[(i+j)%6],GRÈS)
                if i==0: lot.face([t,a,a-Y*.476,t-Y*.476],MUR[3],BLOC)
                if i==7: lot.face([b,s,s-Y*.476,b-Y*.476],MUR[3],BLOC)
            d.poutre(a,t,.017,PONCE,GRÈS,.037)
            d.poutre(a,b,.017,PONCE,GRÈS,.037)


def passerelle(g,o,d,c,r,relief):
    for vol in (EST,SUD):
        escalier_pierre(o,d,c,vol,MUR,r,bord=.277)
        for etape in vol:
            t=point(*etape.debut)
            s=point(*etape.fin)
            v=s-t
            v.y=.0
            pas=v.length/6.
            v.normalize()
            u=Y.cross(v)
            for j in (-1,1):
                a=t+u*j*2.087
                b=s+u*j*2.087
                d.poutre(a+Y*.23,b+Y*.23,.111,BRONZE,LAITON,.293)
                for k in range(6):
                    q0=a.lerp(b,(k+.5)/6.)
                    moellon(d,q0-Y*.776,pas+.059,1.296,.477,v,MUR[2] if j==1 else MUR[0],.07,k)
                    # Le dessous est fermé par des moellons d'appui.
                    profondeur=max(.738,q0.y-relief.hauteur(q0.x,q0.z)+.471)
                    for lot in (o,c):
                        lot.bloc(q0-Y*profondeur*.5,(pas+.003,profondeur,.383),MUR[k%6],BLOC,equerre(v))
        a=point(*vol[0].fin)
        b=point(*vol[1].debut)
        v=(b-a).normalized()
        u=Y.cross(v)
        for s in (-1,1):
            t=(a+b)*.5+u*s*2.238
            bloc(o,c,t+Y*.62,(.98,1.28,.791),PONCE,GRÈS,v)
            baladeuse(g,o,d,t+Y*1.777,u,1.173,JAUNE,0.,8.567,2.139)
    parvis(o,d,c,relief,q(-6.,24.,DEBUT),F,U)
    parvis(o,d,c,relief,q(-48.,-6.,BAS),U,-F)
    # La travée passe au-dessus du sentier de retour.
    t=q(-26.55,24.)
    bloc(o,c,t-Y*.337,(14.9,.674,4.455),MUR[1],BLOC,U,0.)
    coutures(d,t,U,14.9,4.455,JASPE,r,pas=1.472)
    for s in (-1,1):
        a,b=[q(x,24.+s*2.084) for x in (-34.,-19.1)]
        rambarde(o,c,a,b,1.642,BRONZE,1.278)
        o.poutre(a-Y*.368,b-Y*.368,.426,JASPE[1],GRÈS,.538)
        frise(d,t+F*s*2.369-Y*.356,-U*s,F*s,14.614,.372,OR,PATINE,15)
        for x in (-33.02,-20.061):
            p=q(x,24.+s*1.871)
            bloc(o,c,p+Y*.451,(.898,.957,.784),MUR[2],GRÈS,U)
            baladeuse(g,o,d,p+Y*1.381,F,1.31,JAUNE,0.,8.871,1.392)
    for x in (-33.214,-19.93):
        p=q(x,24.)
        bloc(o,c,p-Y*5.583,(1.868,10.177,4.362),MUR[2],BLOC,U)
        for y in (1.767,3.951):
            bloc(o,c,p-Y*y,(2.129,.341,4.716),JASPE[4],GRÈS,U)
    t=q(-26.55,24.,56.91)
    voute(o,c,t,U,11.632,2.661,2.817,4.196,6.586,MUR[2],18,.421)
    for s in (-1,1):
        p=t+F*2.116*s+Y*2.661
        cintre(d,p,U,F,6.232,3.27,.379,.422,JASPE[1],n=23,claveaux=True,cle=.06)
    baladeuse(g,o,d,t+Y*4.268,F,1.222,JAUNE,1.256,8.911,1.699)


def armille(g,o,d,f,c,relief):
    """Un cercle d'observation entre deux fûts et un chemin sous le soleil."""
    r=Random(565521)

    def pied(x,z):
        p=q(x,z)
        p.y=relief.hauteur(p.x,p.z)
        return p

    haut=64.62
    m=q(-48.,-26.,haut)
    # Les chapiteaux partagent une cote. Les dés s'enfoncent dans le talus.
    for s in (-1,1):
        p=pied(-48.+s*5.61,-26.)
        a=p+Y*.34
        bloc(o,c,a-Y*.569,(3.467,1.138,3.476),MUR[1],BLOC,U)
        colonne(o,c,a,.982,haut-a.y,PONCE,n=18,flutes=True)
        for k in range(3):
            couronne(o,a+Y*(1.653+.199*k),1.024,.112,BRONZE if k!=1 else PATINE,LAITON,18)
        t=m+U*(s*5.61)
        bloc(o,c,t+Y*.175,(2.81,.363,2.822),MUR[3],GRÈS,U)
        brassee(f,t+Y*.361,1.947,FOUGERES,r,1.088,16,True)
        lierre(d,t+F*1.418,U,F,r,2.564,2.348,FEUILLES_CLAIRES,6)
        for j in (-1,1):
            b=a+Y*4.74+F*j*1.016
            o.poutre(b,b+F*j*.921,.137,BRONZE,LAITON)
            baladeuse(g,o,d,b+F*j*.833-Y*1.332,U,1.419,JAUNE,.882,9.509,1.613)
    cintre(o,m+Y*.351,U,-F,4.956,4.197,.91,1.453,MUR[1],21,claveaux=True)
    for s in (-1,1):
        cintre(d,m+Y*.351+F*.773*s,U,-F,5.21,4.49,.104,.154,BRONZE,LAITON,21)
    # Le soleil dans sa cage de bronze signale l'axe du passage au piéton.
    a=m+Y*.509
    anneau(o,a,U,Y,3.337,.154,BRONZE,LAITON,52)
    anneau(o,a,U,Y,3.058,.083,PATINE,ÉMAIL,52)
    anneau(o,a,U,(Y+F*.819).normalized(),2.731,.093,LAITON_OR,LAITON,48)
    anneau(o,a,(U+F*.859).normalized(),Y,2.409,.119,BRONZE,LAITON,48)
    o.poutre(a-U*5.628,a+U*5.628,.177,BRONZE,LAITON)
    o.poutre(a-Y*2.445,a+Y*4.271,.169,BRONZE,LAITON)
    disque(o,a,F,1.069,.405,VERRE,ÉMAIL,24)
    for s in (-1,1):
        roue(d,a+F*(.214*s),-U*s,Y,.976,12)
        disque(d,a+F*(.311*s),F,.337,.207,JAUNE,LAMPE,16)
    for j in range(36):
        b=U*cos(j*tau/36)+Y*sin(j*tau/36)
        o.poutre(a+b*(2.872 if j%3==0 else 3.037),a+b*3.351,
                 .092 if j%3==0 else .051,LAITON_OR,LAITON)
    # La rangée interrompue garde les axes de marche sous le ciel ouvert.
    for j,(x,z,h) in enumerate(((-61.,-19.,6.82),(-36.,-24.,5.72),(-35.,-17.,2.01),
                               (-63.,-7.,3.12),(-63.,4.,8.63),(-60.,-33.,4.72),
                               (-55.,-42.,8.24),(-41.,-42.,5.03),(-32.,-36.,3.118),
                               (-31.95,6.,2.88),(-21.55,9.,5.67),(-20.2,-7.3,1.81))):
        t=pied(x,z)
        bloc(o,c,t-Y*.201,(2.33,.881,2.33),MUR[0],BLOC,U)
        colonne(o,c,t+Y*.171,.711,h,MUR[j%6],brisee=True,n=12)
        brassee(f,t+Y*(h+.156),1.343,FOUGERES,r,.813,12,True)
        lierre(d,t+Y*(h+.177)+F*.659,U,F,r,min(3.21,h*.69),1.548,FEUILLES_CLAIRES,4)
        for k in range(6):
            b=t+radial(k*2.399)*r.uniform(1.46,2.031)
            b.y=relief.hauteur(b.x,b.z)
            brassee(f,b,r.uniform(.79,1.51),FOUGERES,r,.426,7,True)
            gerbe(d,b,r,r.uniform(.59,1.47),True,FEUILLES_CLAIRES,6)
    # Liserés irréguliers. Chacune des pierres prend la hauteur à ses
    # quatre coins pour suivre le dévers sans créer une marche fictive.
    for i in range(31):
        z=-9.287-i*.928
        for s in (-1.,1.):
            x=-48.+s*1.83
            if s>0 and abs(z+12.14)<2.06: continue
            if r.random()<.93:
                l=r.uniform(.31,.581)
                pts=[pied(x+dx,z+dz)+Y*.037 for dx,dz in ((-l,-.421),(-l,.421),(l,.421),(l,-.421))]
                o.face(pts,JASPE[(i+int(s))%6],GRÈS)
                if i%4==0:
                    d.poutre(pts[0]+Y*.009,pts[2]+Y*.009,.019,BRONZE,LAITON,.091)
            for k in range(4):
                t=pied(x+s*r.uniform(.952,1.817),z+r.uniform(-.478,.476))
                brassee(f,t,r.uniform(.556,1.21),FOUGERES,r,.316,6,True)
                if k==1: gerbe(d,t,r,1.294,True,FEUILLES_CLAIRES,8)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=Relief(racine,"karluin")
    r=Random(565514)
    cle="meridien"
    o,c=paire(g,cle,"ArcDesAstres")
    d=g.lot(cle,"ProcheLunette")
    f=g.lot(cle,"CanopLunette")
    terrasse(g,o,d,f,c,r)
    tube(g,o,d,c,r)
    passerelle(g,o,d,c,r,relief)
    armille(g,o,d,f,c,relief)
    g.ajouter(cle,o,d,f,c)
    g.finir(q(-35.,1.,62.),67.)
