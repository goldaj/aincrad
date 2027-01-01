"""Des portes à la plage, voiles de lin, osier et dalles de sel au vent."""
# ruff: noqa: F403,F405
from lexio_volupta_ouvrage import *
from lexio_volupta_maisons import arbre


def toile(o,a,b,c,d,ton,pli=.443,n=11):
    """Toile entre quatre amarrages. La flèche ne déplace aucun point d'attache."""
    def t(s,h):
        x=a.lerp(b,s)
        z=d.lerp(c,s)
        vent=(b-a).normalized()*sin(h*pi)*.18
        return x.lerp(z,h)+vent-Y*pli*(sin(h*pi)*.698+sin(s*pi)*.536)
    for i in range(n):
        col=NACRE if i%4==0 else melange(ton,1.+.096*cos(i*2.675))
        for j in range(5):
            q=[t(i/n,j/5),t(i/n,(j+1)/5),t((i+1)/n,(j+1)/5),t((i+1)/n,j/5)]
            o.face(q,col,ÉTOFFE)
            o.face([p-Y*.021 for p in reversed(q)],melange(col,.836),ÉTOFFE)
            if j==4:
                o.poutre(q[1],q[2],.053,SEL,TOILE)
                if i%2:
                    p=(q[1]+q[2])*.5
                    o.fut(p,p-Y*.228,.041,.083,OR,ÉTOFFE,6)


def lit(o,d,c,p,u,ton):
    v=u.cross(Y)
    c.bloc(p+Y*.114,(.961,.784,2.214),SEL,PLEIN,equerre(u))
    for s in (-1,1):
        a=p+u*s*.47
        o.poutre(a-Z*.048-v*.577+Y*.247,a+v*.994+Y*.317,.076,MIEL)
        o.poutre(a-v*.469+Y*.257,a-v*1.11+Y*.941,.083,CHENE)
        for t in (-1,1):
            o.poutre(a+v*.579*t-Y*.312,a+v*.466*t+Y*.286,.091,MIEL)
    def pli(i):
        return p+u*(i/6-.5)*.906
    for i in range(6):
        for v1,h1,v2,h2 in ((-.477,.297,.978,.339),(-1.102,.958,-.477,.297)):
            d0,a0=v*v1+Y*h1,v*v2+Y*h2
            o.face([pli(i)+d0,pli(i)+a0,pli(i+1)+a0,pli(i+1)+d0],
                   ton if i%3 else SEL,ÉTOFFE)
    d.bloc(p-v*.83+Y*.76,(.777,.204,.31),SEL,TOILE,equerre(u))


def abri(g,k):
    lot=Lot(g,OBJETS,"VolAbri"+str(k),True)
    o,d,r=lot.o,lot.d,lot.r
    col=(CORAIL,INDIGO,LAGON,SAFRAN)[k]
    h=2.932+.163*k
    if k%2==0:
        lot.bloc(Y*1.356,(.15,3.376,.151),MIEL,BOIS)
        for i in range(16):
            a,b,c=[radial(tau*(i+t)/16) for t in (0.,.5,1.)]
            q=Y*h
            x,y=q+a*2.841-Y*.973,q+c*2.841-Y*.973
            z=q+b*2.896-Y*1.179
            ton=col if i%2 else NACRE
            o.face([q,y,z,x],ton,ÉTOFFE)
            o.face([t-Y*.021 for t in (q,x,z,y)],melange(ton,.904),ÉTOFFE)
            d.poutre(q-Y*.054,x,.041,MIEL)
            for t in (x,y):
                d.poutre(t,z,.037,OR,ÉTOFFE)
        disque(o,Y*(h+.074),Y,.093,.233,OR,LAITON,10)
    else:
        coins=[P(-2.41,h-.081,-1.848),P(2.41,h+.391,-1.848),
               P(2.41,h-.226,2.091),P(-2.41,h+.437,2.091)]
        for t in coins:
            a=t.copy()
            a.y=-.458
            lot.bloc((t+a)*.5,(.113,(t-a).length+.23,.113),MIEL,BOIS)
            disque(d,t,Y,.124,.122,OR,LAITON,8)
        toile(o,*coins,col,.526)
    for s in (-1,1):
        lit(o,d,lot.c,X*s*1.059+Z*r.uniform(-.234,.429),X,col if s==1 else TENTURES[(k+3)%7])
    if k%2==0:
        for i in range(2):
            t=Z*(.46+i*.237)+X*(i-.5)*.448
            pot(d,t,.194,.373,col,True,7)
    lot.ajouter()


def pavillon(g,sol):
    """Huit arcs de charpente ouvrent un panorama à travers des toiles de hauteur variable."""
    lot=Lot(g,"volupta_pavillon","VoluptaPavillon")
    o,d,r=lot.o,lot.d,lot.r
    x,z=312.,3959.
    lignes=[]
    for i in range(8):
        hauteur=3.816+2.88*sin(pi*(i+1)/9.)+.52*sin(i*1.828)
        portee=4.819+1.6*sin(i*.489)
        q=P(x+(i-3.5)*2.617,1.161,z)
        ancrages=[]
        for k in range(15):
            a=(k/14.-.5)*pi
            t=q+Z*portee*sin(a)+Y*hauteur*cos(a)+X*.327*cos(a)+Y*.111
            ancrages.append(t)
        lignes.append(ancrages)
        for t in (ancrages[0],ancrages[-1]):
            p=t.copy()
            p.y=sol.hauteur(t.x,t.z)
            lot.c.fut(p-Y*.593,p+Y*2.643,.302,.327,SEL,PLEIN,8)
            o.fut(p-Y*.688,p+Y*.57,.462,.283,NACRE,GRÈS,8)
            for h in (.18,.44):
                disque(o,p+Y*h,Y,.416-.212*h,.087,INDIGO,ÉMAIL,8)
        o.courbe(ancrages,.178,CHENE,BOIS,9)
        for j in range(14):
            a,b=ancrages[j:j+2]
            d.poutre(a+Y*.14,b+Y*.14,.044,OR,LAITON)
        if i:
            col=(LAGON,INDIGO,SAFRAN,CORAIL,SAFRAN,INDIGO,LAGON)[i-1]
            for j in (2,4,6,8,10):
                a,b=lignes[-2][j],ancrages[j]
                q0,w=ancrages[j+2],lignes[-2][j+2]
                toile(o,a,b,q0,w,col,.186,6)
            for j in (2,7,12):
                o.poutre(ancrages[j],lignes[-2][j],.126,MIEL)
    for i,ligne in enumerate(lignes):
        if i in (0,7):
            cable(o,ligne[4],ligne[-5],.612,.026,CHENE)
            for j in range(-4,5):
                s=(j+5)/10
                t=ligne[4].lerp(ligne[-5],s)-Y*4*s*(1.-s)*.612
                q=t-Y*r.uniform(.272,.71)
                d.poutre(t,q,.019,MIEL)
                anneau(o,q,X.cross(Y),Y,.171,.026,OR,LAITON,12)
                o.boule(q,(.067,.121,.071),SEL,ÉMAIL,7,4)
        if i%2:
            lot.lampe(ligne[7]-Y*.337,Z,.939,1.371)
            o.poutre(ligne[7],ligne[7]-Y*.459,.049,CHENE)
    for s in (-1,1):
        for j in (0,1,2):
            q=P(x+(j-1)*5.044,1.308,z+s*3.419)
            lot.bloc(q-Y*.284,(4.642,.664,.812),TUF,GRÈS)
            lot.bloc(q+Y*.127,(4.724,.207,.89),CHENE,BOIS)
            for i in (-1,1):
                d.bloc(q+Y*.281+X*i*1.619,(1.089,.117,.764),CORAIL if s<0 else INDIGO,TOILE)
    lot.ajouter()


def voie(g,sol):
    """Le ruban de bois s'enfonce dans la grève et laisse libre la ligne de la mer."""
    lot=Lot(g,"volupta_dunes","VoluptaDunes")
    o,d,r=lot.o,lot.d,lot.r
    for i in range(93):
        z=3775.+i*1.162
        l=9.232-2.833*i/93
        for s in (-1,1):
            # Écailles posées sur le triangle parcouru, sans collision verticale.
            a=565.+s*(l*.5+r.uniform(-.041,.079))
            largeur=.593+r.uniform(-.028,.018)
            pts=[]
            for x,t in ((a,z),(a,z+1.114),(a+largeur*s,z+1.114),(a+largeur*s,z)):
                pts.append(P(x,sol.hauteur(x,t)+.025,t))
            o.face(pts[::s],r.choice((MIEL,TUF,"cfaa81","a67655")),BOIS)
        if i%7==3:
            p=P(565.,sol.hauteur(565.,z)+.037,z)
            chevron(o,p,X,-Z,.321,.428,LAGON)
            chevron(d,p+Y*.014,X,-Z,.166,.233,NACRE)
    for s in (-1,1):
        for j in range(4):
            x=565.+s*(8.211+.477*j)
            z=3787.487+j*17.778
            p=P(x,sol.hauteur(x,z),z)
            pied(lot,x,p.y-.167,z,INDIGO if s>0 else LAGON,2.79)
            arbre(g,p+X*s*3.643-Z*2.111,j%2,1.262-j*.084,j*1.53)
        for k in range(3):
            x=565.+s*(19.843+k*8.637)
            z=3800.153+8.611*(k%2)
            t=P(x,sol.hauteur(x,z),z)
            poser(g,OBJETS,"VolEtal"+str((k+s)%4),t,-s*.468,proche=63)
            arbre(g,t-Z*4.482,k%2,1.12,-s)
        for i in range(3):
            x=565.+s*(13.5+16.437*i)
            z=3831.74+3.777*i
            p=P(x,sol.hauteur(x,z),z)
            a=p+X*s*5.719
            b=p-X*s*4.967
            for t in (a,b):
                lot.fut(t-Y*.303,4.123,.207)
            o.poutre(a+Y*3.707,b+Y*3.707,.178,CHENE)
            cable(o,a+Y*3.598,b+Y*3.598,.399,.034,MIEL)
            for k in range(9):
                f=(k+.5)/9.
                c=a.lerp(b,f)+Y*(3.536-4*f*(1.-f)*.399)
                q=c-Y*r.uniform(.438,.939)+Z*.144
                l=c-X*.384
                t=c+X*.384
                c0=TENTURES[(i+k)%8]
                o.face([l,q,t],c0,ÉTOFFE)
                o.face([t-Z*.019,q-Z*.019,l-Z*.019],c0,ÉTOFFE)
                d.poutre(l,t,.043,MIEL)
            for t in (a,b):
                poterie(lot,t+Z*.736-X*s*.748,1.146,TUF)
    # Du dernier fanion, un détour à l'ouest suit les petites haies sèches.
    for i in range(6):
        x=548.-i*13.973
        z=3875.648-1.304*sin(i)
        p=P(x,sol.hauteur(x,z),z)
        for j in range(7):
            a=p+X*(j-3)*1.45+Z*.214*cos(j)
            a.y=sol.hauteur(a.x,a.z)
            h=r.uniform(.347,.819)
            o.fut(a-Y*.165,a+Y*h,.053,.041,MIEL,BOIS,6)
            if j:
                cable(d,t+Y*.306,a+Y*.306,.119,.021,MIEL,6)
            t=a
            gerbe(o,a-Z*.328,r,.91,False,("ac9f5d","8e994a","869f62"),9)
    lot.ajouter()


def grève(g,sol):
    lot=Lot(g,"volupta_sables","VoluptaSables")
    o,d,r=lot.o,lot.d,lot.r
    # Groupes asymétriques, avec deux coupures, au débouché et sur le chemin ouest.
    for i,(x,z) in enumerate(((537.,3856.),(523.,3845.),(515.,3862.),(491.,3861.),
                    (498.,3844.),(529.,3821.),(580.,3862.),(596.,3852.),(605.,3864.),
                    (621.,3844.),(634.,3866.),(653.,3858.),(643.,3812.),(499.,3816.),
                    (324.,3933.),(338.,3951.4),(353.,3948.),(356.,3938.),(288.,3953.),
                    (275.,3942.),(296.,3931.),(365.,3922.),(381.,3949.))):
        poser(g,OBJETS,"VolAbri"+str((i+i//3)%4),P(x,sol.hauteur(x,z),z),r.uniform(-.747,.714),
              r.uniform(.881,1.167),proche=88)
    # Les îlots de roche n'occupent ni le regard central ni le cône de la plage.
    for x,z in ((475.,3894.),(501.,3901.),(515.,3899.),(588.,3893.),(628.,3898.),
                (663.,3898.),(361.,3973.),(401.,3962.),(274.,3973.),(247.,3987.)):
        e=r.uniform(1.38,2.267)
        t=P(x,sol.hauteur(x,z)-.13,z)
        for k in range(5):
            f=e*(1.-.153*k)
            a=radial(k*2.399+x)
            p=t+a*e*k*.889
            p.y=sol.hauteur(p.x,p.z)-.134
            q=p+Y*f*r.uniform(.567,1.25)
            o.fut(p-Y*.976,q,f*1.434,f*.682,"b99c76",ROC,8,nuance=.094,angle=k*.781)
            o.fut(q-Y*.173,q+Y*.223,f*.811,f*.649,NACRE,ROC,8,nuance=.12,angle=k*.781)
            lot.c.fut(p-Y*.976,q+Y*.199,f*1.397,f*.67,SABLE,PLEIN,8,angle=k*.781)
        for k in range(28):
            q=t+radial(k*2.399)*r.uniform(2.121,8.031)
            q.y=sol.hauteur(q.x,q.z)-.016
            b=r.uniform(.044,.276)
            d.boule(q,(b,.431*b,.627*b),r.choice((SEL,TUF,"cfa979")),ROC,6,3)
    for i,(x,z) in enumerate(((472.,3852.),(491.,3828.),(609.,3813.),(624.,3858.),
                               (644.,3833.),(311.,3934.),(366.,3932.),(283.,3934.))):
        arbre(g,P(x,sol.hauteur(x,z),z),i%2,r.uniform(1.116,1.49),i)
    lot.ajouter()


def rivage(g,sol):
    for k in range(4):
        abri(g,k)
    pavillon(g,sol)
    voie(g,sol)
    grève(g,sol)
    embruns(g,sol)


def arceaux(lot,p,h,a):
    """Tissu ajouré sur deux agrès de bois, côté tourné vers la mer."""
    o,d=lot.o,lot.d
    u=radial(a)
    v=u.cross(Y)
    q=p+u*3.746
    for b,x,t in ((p,-1,h),(q,1,h*.797)):
        lot.c.fut(b-Y*.479,b+Y*t,.123,.082,CHENE,PLEIN,7)
        o.fut(b-Y*.527,b+Y*t,.128,.071,CHENE,BOIS,8)
        for k in (0.,.071,.149):
            disque(d,b+Y*(t-.486+k),Y,.113,.057,SEL,TOILE,9)
        d.poutre(b+Y*(t-.834),b+Y*(t-.361)+u*.419*x,.082,MIEL)
    p0=p+Y*(h-.392)
    p1=q+Y*(h*.797-.392)
    cable(o,p0,p1,.164,.028,CHENE)
    for i in range(7):
        a,b=i/7,(i+1)/7
        def bord(t,e):
            return p0.lerp(p1,t)-Y*(.174+.62*t*(1.-t)+e)+v*e*.123
        y=.643+.549*sin((a+b)*pi*.718)+.914*(1.-a)
        f=[bord(a,.0),bord(a,y),bord(b,y-.043),bord(b,.0)]
        col=(CORAIL,NACRE,LAGON,INDIGO,NACRE,SAFRAN,ROSE)[i]
        o.face(f,col,ÉTOFFE)
        o.face([t-v*.023 for t in reversed(f)],melange(col,.875),ÉTOFFE)
        d.poutre(f[1],f[2],.062,OR,LAITON)
        q=(f[1]+f[2])*.5
        o.boule(q-Y*.064,(.074,.136,.076),LAGON,ÉMAIL,7,5)


def embruns(g,sol):
    lot=Lot(g,"volupta_sillage","VoluptaRessac")
    r=lot.r
    f=g.lot(lot.cle,"SourceLexioSillage")
    for x,z,h,a in ((341.,3965.,4.316,.337),(304.,3971.,4.911,-.377),(300.,3970.,3.884,-.166),
                    (542.,3888.,4.13,.203),(582.,3884.,5.42,.155),(586.,3884.5,4.817,.314),
                    (379.,3935.,3.81,-.65)):
        arceaux(lot,P(x,sol.hauteur(x,z),z),h,a)
        p=P(x-2.,sol.hauteur(x-2.,z),z)
        poterie(lot,p,.927,TUF)
        for k in range(7):
            a=p+radial(k*2.39)*r.uniform(.759,1.411)
            a.y=sol.hauteur(a.x,a.z)-.036
            gerbe(lot.o,a,r,.839,False,("998a4d","beb189","5c7e59"),7)
    for j in range(2):
        x1,x2,z1,z2=(260,398,3940.,4008.) if j else (468,660,3882.,3921.)
        prec=None
        for x in range(x1,x2,2):
            a,b=z1,z2
            for _ in range(12):
                z=(a+b)*.5
                if sol.hauteur(x,z)>.55:
                    a=z
                else:
                    b=z
            p=P(x,.579,b)
            if prec is not None and x%17 not in (0,1,3):
                for i in range(2):
                    q=Z*(.322+i*1.584+.331*cos(x*.226))
                    v=Z*r.uniform(.047,.297)
                    f.face([t+q for t in (prec,prec+v,p+v,p)],"b9e8d8",PLEIN,vent=2.)
            prec=p
            for k in range(2):
                q=p-Z*r.uniform(1.571,5.19)
                q.y=sol.hauteur(q.x,q.z)+.004
                e=r.uniform(.049,.153)
                lot.d.boule(q,(e,e*.286,e*.593),r.choice((NACRE,TUF,SEL,"bdaf8b")),ROC,6,3)
    lot.ajouter(f)
