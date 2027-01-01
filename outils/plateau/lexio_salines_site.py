"""Liaison des salines à la plage. La cote sèche de la corniche reste distincte de la marée."""
# ruff: noqa: F403,F405
from lexio_salines_ouvrage import *
from stachion_marais import barque
from anse_003 import barque as esquif
from types import SimpleNamespace


def pompe(l,p,u,n):
    """Rouet fixe, transmission, couronne de godets et goulotte."""
    o,d,c=l.o,l.d,l.c
    v=u.cross(Y)
    h,r=(8.719,5.346) if n==0 else (7.894,4.629)
    col=(CORAIL,LAGON,INDIGO)[n%3]
    for s in (-1,1):
        m=p+u*s*1.387
        poteau(o,d,c,m,h-.41,col,.274)
        o.poutre(m+Y*(h-.673),p+Y*h,.227,CHENE,BOIS)
        for t in (-1,1):
            q=m+v*t*.846
            o.poutre(q,m+Y*4.116,.201,MIEL,BOIS)
            disque(o,q+Y*.267,Y,.272,.561,SABLE,GRÈS,9)
            o.poutre(m+Y*(h-.131),p+v*t*1.273+Y*h,.147,OR,LAITON)
    m=p+Y*h
    w=m-v*1.883
    voiles(o,d,w,u,r,(NACRE,col,OR,col,NACRE,col,OR,col,NACRE,col,OR,col))
    disque(o,m-v*.251,v,.161,4.169,CHÂTAIGNE,BOIS,13)
    disque(o,w-v*.312,v,.476,.442,OR,LAITON,14)
    haut=m+v*1.283
    bas=p+v*1.283+Y*1.693
    roue(o,d,haut,u,.823,col)
    roue(o,d,bas,u,.823,col)
    for s in (-1,1):
        o.poutre(haut+u*.823*s,bas+u*.823*s,.069,FERRE,FER)
        for i in range(10):
            g=haut.lerp(bas,(i+.5)/10)+u*.82*s
            o.fut(g-Y*.126,g+Y*.096,.107,.166,MIEL,BOIS,7)
            disque(d,g+Y*.097,Y,.168,.044,OR,LAITON,7)
    l.bloc(p+Y*.332+v*1.269,(3.029,.662,1.187),TUF,BLOC,u)
    relief(o,p+Y*.672+v*1.269,(2.772,.034,.926),CIEL,VITRE,u,.007)
    c.bloc(p+Y*1.882+v*1.196,(2.103,2.447,.466),CHENE,PLEIN,equerre(u))


def halte(l,g,p,s,k):
    o,d,c=l.o,l.d,l.c
    u=-Z*s
    v=u.cross(Y)
    assert v.x*s>.9
    for t in (-1,1):
        garde(l,p+u*t*4.899-v*4.139,p+u*t*4.899+v*4.146)
    garde(l,p-u*4.648+v*4.258,p+u*4.648+v*4.258)
    # La vanne garde une contre-allée sur le côté du canal.
    if k in (0,2,4):
        pompe(l,p+v*1.432,u,k//2)
        banc(o,d,c,p-u*3.713-v*.747,v,2.836)
        objet(g,"Saunier",p+u*3.567+v*1.749,k,angle(u))
    else:
        parasol(l,p+v*.444,u,8.231,5.443,4.267,LAGON if k==1 else CORAIL)
        if k==1:
            # Sacs en attente sous la balance à fléau.
            a=meuble(o,c,p+v*1.862,u,5.072,.877,1.231,CHENE)
            m=a+Y*1.539
            disque(o,a+Y*.715,Y,.072,1.519,FERRE,FER,10)
            o.poutre(m-u*1.574+Y*.144,m+u*1.574-Y*.144,.078,OR,LAITON)
            for t in (-1,1):
                q=m+u*t*1.346-Y*.136*t
                b=q-Y*.983
                for j in range(3):d.poutre(q,b+radial(j*tau/3)*.463,.019,FERRE,FER)
                o.fut(b-Y*.167,b,.266,.491,OR,LAITON,10)
                if t<0:o.fut(b,b+Y*.291,.386,.034,NACRE,ROC,9)
            registre(d,a-u*2.114,u)
            for j in range(3):
                q=p-u*3.389+v*(j*.896-.983)
                baril(o,q,.841+.072*j,.367)
                disque(c,q+Y*.433,Y,.363,.881,MIEL,PLEIN,8)
        else:
            banc(o,d,c,p+v*1.927,u,6.426)
            banc(o,d,c,p-u*2.998,v)
            m=meuble(o,c,p+u*2.523,v,2.149,.771,.98,MIEL)
            tasse(d,m-v*.31,INDIGO)
            pot(o,m+v*.377,.177,.384,LAGON,True)
            gerbe(d,m+v*.377+Y*.372,l.r,.612)
        l.lampe(p+Y*3.151,u,1.276)
    for t in (-1,1):poterie(l,p+u*t*4.149+v*3.609,.771,(CIEL,CORAIL)[int(t==1)])


def conduite(g,sol):
    chemin=plan.saumure(sol)
    l=Lot(g,"salines_conduite","CheminDesSaumures")
    o,d,c=l.o,l.d,l.c
    pts=gradins(o,c,[P(*q) for q in chemin],plan.LACET,teinte="dcbc93",socle=SABLE,
                nez=SEL,pente=.153,bord=.093,bas=-.312,dalles=2.19)
    for k,((a,u,v),(b,w,t)) in enumerate(zip(pts,pts[1:])):
        p=a+u*1.817
        q=b+w*1.817
        ouverture=(k in plan.PALIERS and plan.PALIERS.index(k)%2==0)
        if ouverture:
            o.poutre(p-Y*.095,q-Y*.095,.187,INDIGO,BLOC,.538)
            continue
        o.poutre(p+Y*.336,q+Y*.336,.434,TUF,BLOC,.547)
        o.poutre(p+Y*.562,q+Y*.562,.038,VERRE[k%4],VITRE,.417)
        for s in (-1,1):
            o.poutre(p+Y*.566+u*s*.229,q+Y*.566+w*s*.229,.196,SEL,GRÈS,.107)
        c.face([p-u*.266-Y*.226,p-u*.266+Y*.652,q-w*.266+Y*.652,q-w*.266-Y*.226])
        if k%4==0 and k>0:
            s=p.lerp(q,.311)
            disque(o,s+Y*.692,Y,.307,.221,CHENE,BOIS,9)
            disque(o,s+Y*.806,Y,.228,.102,OR,LAITON,9)
            d.poutre(s-u*.219+Y*.988,s+u*.219+Y*.988,.066,FERRE,FER)
            disque(d,s+Y*.861,Y,.076,.236,OR,LAITON,8)
        if k%3!=1:
            m=a-u*1.896
            orner(g,"JalonDuVent"+str(k%3),m,angle(v),.862)
    for j,p,s in plan.terrasses(chemin):
        p=P(*p)
        passerelle(l,p,X,9.127,10.253,lambda a:sol.hauteur(a.x,a.z))
        halte(l,g,p,s,j)
    l.ajouter()
    return chemin


def corniche(g,sol):
    # Les joints sont calculés avant le découpage en secteurs.
    chemin=plan.digue(sol)
    pts=list(parcours([P(*m) for m in chemin]))
    lots={}
    for i,((a,u,v),(b,w,t)) in enumerate(zip(pts,pts[1:])):
        k=int((a.x-673.)//218.)
        if k not in lots:lots[k]=Lot(g,"salines_corniche_"+str(k),"CornicheDuSel"+str(k))
        l=lots[k]
        o,d,c=l.o,l.d,l.c
        r=plan.LARGEUR*.5
        nb=ceil((b-a).length/2.29)
        def p(j,x):return (a+u*x).lerp(b+w*x,j/nb)
        c.face([a-u*r,b-w*r,b+w*r,a+u*r])
        for j in range(nb):
            ton=melange(CREME,1.+.069*sin(i*1.897+j*1.284))
            for z in range(2):
                x0,x1=(z-1)*r,z*r
                o.face([p(j,x0),p(j+1,x0),p(j+1,x1),p(j,x1)],ton if z else melange(ton,.956),BLOC)
            d.poutre(p(j,-r)+Y*.004,p(j,r)+Y*.004,.009,SABLE,GRÈS,.031)
        for s in (-1,1):
            m,n=a+u*r*s,b+w*r*s
            o.face([m,n,n-Y*2.669,m-Y*2.669],SABLE,GRÈS)
            c.face([m,n,n-Y*2.643,m-Y*2.643])
            o.poutre(m-Y*.216,n-Y*.216,.148,TUF,GRÈS,.152)
            o.poutre(m-Y*.349,n-Y*.349,.084,INDIGO,ÉMAIL,.106)
            ouvertures=plan.OUVERTURES if s<0 else (678.,770.,2180.)
            demi=8.51 if s<0 else 3.891
            if any(a.x<=x+demi and b.x>=x-demi for x in ouvertures):continue
            if s>0:
                o.poutre(m-u*.201+Y*.022,n-w*.201+Y*.022,.069,INDIGO,ÉMAIL,.128)
                if i%7==1:objet(g,"Saunier",m.lerp(n,.5)-u*.598,i,angle(v),.844)
                continue
            o.poutre(m+u*.121+Y*.081,n+w*.121+Y*.081,.264,TUF,GRÈS,.386)
            if i%5!=4:
                p0,p1=m+u*.167,n+w*.167
                o.poutre(p0+Y*.679,p1+Y*.679,.082,CHENE,BOIS)
                c.face([p0-Y*.033,p0+Y*.779,p1+Y*.779,p1-Y*.033])
                for j in range(max(1,nb)):
                    f=p0.lerp(p1,j/nb)
                    disque(o,f+Y*.368,Y,.099,.847,CHÂTAIGNE,BOIS,7)
                    disque(d,f+Y*.737,Y,.122,.091,OR,LAITON,7)
                if i%5==3:disque(o,p1+Y*.369,Y,.107,.861,CHÂTAIGNE,BOIS,7)
            if i%9==6:
                m=m+u*.312
                orner(g,"FeuDesPergolas",m,angle(-v),.783)
                if i%36==6:g.eclairer(m+Y*2.424,FEUX[1],5.294,1.08)
        if i%11==2:
            q=a.lerp(b,.41)
            for s in (-1,1):
                t=q+u*.948*s+Y*.014
                chevron(d,t,v,u,.163,.383,LAGON if s>0 else CORAIL)
    for l in lots.values():l.ajouter()
    return chemin


def débarcadères(g,sol):
    for i,x in enumerate(plan.OUVERTURES):
        l=Lot(g,"salines_cale_"+str(i),"CaleDesSauniers"+str(i))
        o,d,c=l.o,l.d,l.c
        m=P(x,plan.DIGUE+.026,plan.z_digue(sol,x)+7.319)
        passerelle(l,m,X,15.383,10.116,-.2,MIEL if i%2 else CREME)
        for t in (-1,1):
            garde(l,m+X*7.461*t-Z*4.324,m+X*7.461*t+Z*4.736)
            repère(l,m+X*7.11*t-Z*4.457,X,i)
            if i in (0,2,6) or t<0:
                garde(l,m+X*7.09*t+Z*4.912,m+X*2.091*t+Z*4.912,LAGON)
        if i%2==0:
            banc(o,d,c,m-X*4.921-Z*1.364,Z)
            objet(g,"Saunier",m+X*5.164+Z*3.144,i,i*.726)
        if i==0:
            # La charpente ouverte abrite un canot en réparation.
            parasol(l,m,X,11.632,7.248,4.553,CORAIL,.473)
            esquif(SimpleNamespace(contact=c),o,m+Y*1.349+Z*1.411,X,LAGON,True)
            caisse(o,m+X*4.827,(1.347,.687,.881),X,True)
            l.bloc(m+X*4.827+Y*.133,(1.293,.261,.813),CHENE,BOIS)
        elif i in (1,5):
            for t in (-1,1):
                p=m+X*4.327*t+Z*3.418
                filet(l,p,X,5.811+i*.662,LAGON if i==1 else CORAIL)
                roue(o,d,p-Z*1.027+Y*1.164,X,.829,INDIGO)
                disque(c,p-Z*1.023+Y*.984,Y,.829,1.976,CHENE,PLEIN,9)
                o.poutre(p-Z*1.023+Y*1.164,p+Y*1.573,.146,CHENE,BOIS)
            barque(l,m-X*9.451-Y*1.438,Z,CIEL)
        elif i==2:
            parasol(l,m+X*3.579,-Z,7.449,5.927,3.98,SAFRAN)
            a=meuble(o,c,m+X*3.441,Z,4.187,.846,1.119,CHENE)
            registre(d,a+Z*1.344,-Z)
            for k in range(3):
                q=a-Z*(k*.62-.091)
                pot(o,q,.214,.366,VERRE[k],True)
                gerbe(d,q+Y*.353,l.r,.476,True,JASMIN,7)
            barque(l,m+X*9.458-Y*1.453,-Z,INDIGO)
        elif i==3:
            # La marque de crue est lisible à travers les deux niveaux du treuil.
            pompe(l,m+X*3.781,Z,1)
            banc(o,d,c,m-X*5.117,Z)
        elif i==4:
            for t in (-1,1):
                a=m+X*3.711*t
                poteau(o,d,c,a,5.83,INDIGO)
                garde(l,a-Z*1.721,a-Z*3.412)
                y=a+Y*4.423
                l.lampe(y-Z*.473,X,1.4)
                o.poutre(y+Y*.554,y+Y*.554-Z*.603,.09,CHENE)
            cintre(o,m+Y*5.214,X,Z,3.672,2.284,.372,.293,SEL,GRÈS,n=19,claveaux=True)
            anneau(o,m+Y*7.625,X,Y,1.137,.086,OR,LAITON,27)
            for t in (-1,1):rosace(d,m+Y*7.643+Z*.094*t,X*t,Y,.697,LAGON,n=8)
        else:
            parasol(l,m-X*3.614,X,6.53,7.378,4.613,LAGON,.662)
            for j in range(5):
                t=m+X*3.723+Z*(j-2)*1.327
                baril(o,t,.964,.472)
                disque(c,t+Y*.471,Y,.46,.972,CHÂTAIGNE,PLEIN,9)
            objet(g,"Saunier",m-X*2.922+Z*.814,i,angle(Z))
            barque(l,m+Z*7.141-Y*1.453,X,CORAIL)
        # Cadre moiré à l'extrémité des dalles.
        for j in range(9):
            chevron(d,m+X*(j-4)*.43+Y*.019+Z*4.211,X,Z,.172,.434,TENTURES[(j+i)%7])
        l.ajouter()


def méridienne(g,sol):
    l=Lot(g,"salines_meridienne","MeridienneDesHautesEaux")
    o,d,c=l.o,l.d,l.c
    points=[P(*p) for p in plan.RAMPE]
    trajet=gradins(o,c,points,5.164,teinte=CREME,socle=TUF,nez=NACRE,pente=.168,
                   hauteur=.148,bord=.144,bas=-.176)
    for s in (-1,1):
        balustrade(o,c,trajet,2.412*s,pierre=CREME,metal=LAGON,main=MIEL,rythme=3.179)
        repère(l,points[1]+X*s*2.996-Z*1.741,X,s)
        l.bloc(points[1]+X*s*3.042-Z*1.519-Y*4.361,(1.215,8.71,2.848),CREME,BLOC)
    m=P(770.,plan.ÉPAULE,3847.325)
    l.bloc(m-Y*4.356,(26.188,8.712,12.35),TUF,BLOC)
    # Dalles d'azur, frontons ouverts vers l'océan.
    for j in range(26):
        t=m+X*(j-12.5)
        pale(o,t+Y*.004,X,-Z,.989,12.267,melange(SEL,.926+.062*sin(j*.846)),GRÈS)
    for s in (-1,1):
        a=m+X*s*12.852
        garde(l,a-Z*5.814,a+Z*5.882,INDIGO,True)
        garde(l,m+X*s*2.912+Z*5.861,m+X*s*12.559+Z*5.861,LAGON)
        p0=m+X*s*7.711
        banc(o,d,c,p0-Z*3.246,X,5.539)
        for t in (-1,1):
            p=p0+X*t*3.521-Z*.812
            l.fut(p,4.956,.394)
            l.lampe(p-Z*.694+Y*3.796,X,1.158)
            o.poutre(p+Y*4.248,p-Z*.779+Y*4.248,.074,FERRE,FER)
            poterie(l,p+Z*4.713,.947,VERRE[1 if s==t else 2])
        cintre(o,p0-Z*.811+Y*4.968,X,Z,3.514,2.917,.426,.61,NACRE,GRÈS,n=19,claveaux=True,cle=.13)
        rosace(l.o,p0+Y*7.949-Z*.386,X,Y,.544,LAGON,n=9)
    garde(l,m-Z*5.943-X*12.641,m-Z*5.943+X*12.641,LAGON)
    # Un grand cercle ajouré projette une succession de coches depuis la terrasse.
    a=m+Y*5.554-Z*2.196
    for s in (-1,1):
        p=m+X*s*3.577-Z*2.196
        l.fut(p,5.697,.297,LAGON)
        disque(o,p+Y*5.771,Y,.424,.163,OR,LAITON,10)
        o.fut(p+Y*5.842,p+Y*6.864,.214,.021,MIEL,LAITON,8)
    for r,ep,t in ((3.56,.124,INDIGO),(3.274,.077,OR),(2.994,.087,LAGON)):
        anneau(o,a,X,Y,r,ep,t,LAITON if t==OR else ÉMAIL,54)
    for j in range(48):
        u=X*cos(j*pi/24)+Y*sin(j*pi/24)
        o.poutre(a+u*2.942,a+u*(3.871 if j%4==0 else 3.529),.074,OR,LAITON)
        if not j%4:disque(d,a+u*3.826,Z,.097,.264,NACRE,ÉMAIL,9)
    haut=a+Y*3.266
    bas=a-Y*2.831
    o.poutre(haut,bas,.044,OR,LAITON)
    disque(o,bas,Z,.163,.143,CORAIL,ÉMAIL,12)
    disque(o,m+Y*.016,Y,3.412,.027,INDIGO,ÉMAIL,48)
    disque(o,m+Y*.029,Y,3.269,.013,SEL,GRÈS,48)
    for j in range(32):
        u=radial(j*tau/32)
        chevron(d,m+Y*.042+u*2.441,u,u.cross(Y),.591 if j%4 else .776,.127,LAGON if j%4 else CORAIL)
    l.ajouter()


def plage(g,sol):
    l=Lot(g,"salines_nacre","RetoursDePeche")
    o,d,c=l.o,l.d,l.c
    points=[P(*p) for p in plan.départ(sol)]
    gradins(o,c,points,4.261,teinte=CREME,socle=TUF,nez=NACRE,pente=.168,
            hauteur=.139,bord=.092,bas=-.238)
    for s in (-1,1):
        a,b=points[1]+X*s*1.976,points[-1]+X*s*1.976
        garde(l,a,b,INDIGO)
        repère(l,a+X*s*.612,X)
    # La voile en carène ne couvre ni le pointeur de la plage, ni son regard à l'est.
    q=P(288.,1.129,3969.)
    passerelle(l,q,X,10.614,6.835,lambda a:sol.hauteur(a.x,a.z))
    for j in range(5):
        m=q+X*(j-2)*2.281
        for s in (-1,1):
            t=m+Z*s*2.88
            poteau(o,d,c,t,2.964,LAGON)
        cintre(o,m+Y*2.87,Z,-X,2.93,2.36,.137,.203,MIEL,BOIS,n=15)
        if j==4:continue
        for i in range(14):
            a=m+Y*2.874
            def courbe(i):
                t=i*pi/14
                return a+Z*3.082*cos(t)+Y*2.497*sin(t)
            p0,p1=courbe(i),courbe(i+1)
            o.face([p0,p1,p1+X*2.28,p0+X*2.28],SEL if i%4==0 else LAGON,ÉTOFFE)
            if not j:o.poutre(p0,p1,.056,OR,LAITON)
    a=meuble(o,c,q-Z*1.813,X,6.194,.953,.927,CHENE)
    for j in range(5):
        b=a+X*(j-2)*1.131
        # Coquille en éventail sur un socle de bois.
        disque(o,b+Y*.037,Y,.309,.077,MIEL,BOIS,10)
        v=Y*.824-Z*.566
        p=b+Y*.077+Z*.181
        for k in range(9):
            def pointe(j):
                t=(j-4.5)*.291
                return p+(v*cos(t)+X*sin(t))*(.583-.024*(j%2))
            o.face([p,pointe(k),pointe(k+1)],(ÉCUME if j%2 else VERRE)[k%4],ÉMAIL)
            d.poutre(p,pointe(k),.018,SEL,GRÈS)
    banc(o,d,c,q+Z*2.194,X,4.11)
    l.lampe(q+Y*3.679,X,1.35)
    p=P(289.,plan.EAU-.116,3986.)
    barque(l,p,X,CORAIL)
    for t in (-1,1):
        a=P(289.+t*3.396,.711,3976.184)
        disque(o,a+Y*.283,Y,.11,.874,CHENE,BOIS,8)
        cable(d,a+Y*.547,p+X*t*3.994+Y*.917,.347,.034,MIEL,11)
    # La venelle d'arrivée emprunte les trouées du chantier de Volupta.
    chemin=plan.Parcours({"trace":list(plan.GRÈVE)})
    for k in range(int(chemin.distance/3.46)):
        (x,z),(a,b),(m,n)=chemin.repère(k*3.46)
        if 486.<x<667. or x<389.:continue
        q=P(x,sol.hauteur(x,z),z)
        v=P(a,0.,b)
        u=P(m,0.,n)
        for t in (-1,1):
            p=q+v*1.392*t
            p.y=sol.hauteur(p.x,p.z)+.018
            disque(d,p,Y,.142,.046,SEL if (k+t)%4 else LAGON,ROC,8)
            if k%4==1:
                w=p+v*1.619*t
                w.y=sol.hauteur(w.x,w.z)
                objet(g,"StaticeDuSel",w,k,angle(u),.814,96)
    l.ajouter()


def abords(g,sol,chemin):
    r=Random(7081701)
    route=plan.pistes(sol)
    def p(x,z,b=.0):return P(x,sol.hauteur(x,z)+b,z)
    def alignement(route,s,t):return p(*route.xy(s,t))
    # Les sauniers sèchent au soleil les claies et les paniers des œillets.
    l=Lot(g,"salines_sentier","ClaiesAuxCristaux")
    o,d,c=l.o,l.d,l.c
    for i,centre,(ux,uz),points in plan.étals(sol):
        u=P(ux,0.,uz)
        v=u.cross(Y)
        m=P(*centre)
        l.bloc(m-Y*1.791,(8.316,3.582,4.189),TUF,BLOC,u)
        for t in (-1,1):
            q=m+u*t*4.169
            for y,ton,e in ((.172,CREME,.257),(.413,LAGON,.147),(.594,TUF,.142)):
                o.poutre(q-v*2.076-Y*y,q+v*2.076-Y*y,e,ton,GRÈS)
            for k in (-1,1):
                z=q+v*1.792*k
                o.fut(z-Y*3.566,z+Y*.172,.313,.229,CREME,BLOC,8)
                disque(o,z+Y*.229,Y,.278,.157,INDIGO,ÉMAIL,9)
            x=q+u*t*.082-Y*1.315
            rosace(o,x,-v*t,Y,.463,CORAIL,n=8)
            for j in range(9):
                z=q+u*t*r.uniform(.957,3.316)+v*r.uniform(-2.342,1.312)
                if j%3:objet(g,"StaticeDuSel",p(z.x,z.z),i+j,t+j,r.uniform(.824,1.293),121)
                else:fleurir(g,(i+j)%4,p(z.x,z.z),j*1.744,r.uniform(.772,.957))
            z=q+u*t*5.47-v*2.326
            planter(g,i%3,p(z.x,z.z,-.092),i*.711+t,.877)
        a,b=P(*points[0]),P(*points[1])
        gradins(o,c,[a,b],2.562,teinte=CREME,socle=TUF,nez=SEL,bas=8.,pente=.097,bord=.081)
        l.bloc(b-u*1.277-Y*1.937-v*.027,(2.626,3.874,2.636),CREME,BLOC,u)
        garde(l,a.lerp(b,.186)+v*1.156,b+v*1.156,INDIGO)
        garde(l,b+v*1.151-u*.168,b+v*1.151-u*2.368)
        if i%2:
            parasol(l,m,u,7.982,3.717,3.981,(LAGON,SAFRAN,CORAIL)[i//2],.371)
            banc(o,d,c,m-v*1.378,u,4.519)
            l.lampe(m+Y*2.971,u,1.043)
        else:
            # Claie, gouttière et échelle inclinée.
            for s1 in (-1,1):
                q=m+u*3.432*s1-v*1.488
                poteau(o,d,c,q,3.636,LAGON)
            a=m-v*1.488
            for j in range(3):
                w=a+Y*(.527+j*.976)
                l.bloc(w,(6.723,.112,.946),MIEL,BOIS,u)
                for k in range(8):
                    h=w+u*(k-3.5)*.781
                    d.bloc(h+Y*.094,(.729,.082,.832),CHENE,BOIS,equerre(u))
                    o.fut(h+Y*.12,h+Y*.354,.334,.164,NACRE,ROC,8,nuance=.151)
            for s1 in (-1,1):
                p0=a+u*(s1*.333+1.437)
                o.poutre(p0+v*1.484,p0+v*.464+Y*3.468,.081,CHENE,BOIS)
            for j in range(10):
                w=a+u*1.437+v*(1.412-.096*j)+Y*(.226+.321*j)
                o.poutre(w-u*.369,w+u*.369,.071,CHENE,BOIS)
            l.c.bloc(a+u*1.437+v*.982+Y*1.693,(.742,3.342,.881),SEL,PLEIN,equerre(u))
        objet(g,"Saunier",m-u*2.919+v*.262,i,angle(u))
    l.ajouter()
    for i,rte in enumerate((route,plan.Parcours({"trace":[v[::2] for v in chemin]}))):
        for s in (-1,1):
            t=25. if not i else 18.
            k=0
            while t<rte.distance-13.:
                (x,z),(ux,uz),(vx,vz)=rte.repère(t)
                réserve=(i==0 and (any(abs(t-b)<15.11 for b in plan.ÉTALS) or t>674.) or
                         i==1 and any(abs(z-m[2])<11.63 for j,m,s1 in plan.terrasses(chemin)))
                if not réserve:
                    m=alignement(rte,t,s*r.uniform(7.68,11.132))
                    if k%4!=3:
                        planter(g,(i+k)%3,m-Y*.114,r.uniform(0.,tau),r.uniform(.764,1.083))
                    elif i:objet(g,"GresDuSud",m,k,t,r.uniform(1.11,2.079))
                    for j in range(7):
                        b=alignement(rte,t+r.uniform(-4.37,4.04),s*r.uniform(3.896,8.17))
                        if j%3:
                            objet(g,"StaticeDuSel",b,k+j,t,r.uniform(.824,1.271),124)
                        else:
                            fleurir(g,(k+j)%4,b,t,r.uniform(.726,1.233))
                k+=1
                t+=r.uniform(8.669,15.843)
    for k in range(16):
        t=39.+k*41.943
        if any(abs(t-b)<12.751 for b in plan.ÉTALS):continue
        p0=alignement(route,t,(-1)**k*3.557)
        orner(g,"JalonDuVent"+str(k%3),p0,t,.943)


def côte(g,sol):
    """Les massifs tiennent sur la falaise, même lorsque son inclinaison change."""
    r=Random(170113)
    def proche(x):
        return min(abs(x-t) for t in (678.,770.,*plan.OUVERTURES,2180.))
    x=681.
    while x<2176.:
        z=plan.rive(sol,x)
        if abs(x-770.)>22. and x>696. and x<2155.:
            for j in range(3):
                m=x+r.uniform(-4.614,4.311)
                t=z-r.uniform(19.121,42.277)
                p=P(m,sol.hauteur(m,t)-.183,t)
                if j==0 or r.random()<.334:
                    planter(g,r.randrange(3),p,r.uniform(0.,tau),r.uniform(.789,1.129))
                for k in range(3):
                    a=m+r.uniform(-2.401,2.127)
                    b=t+r.uniform(-1.589,1.783)
                    fleurir(g,r.randrange(4),P(a,sol.hauteur(a,b)-.079,b),r.uniform(0.,tau),r.uniform(.767,1.342))
            for j in range(r.randrange(4,8)):
                m=x+r.uniform(-6.147,6.927)
                t=z-r.uniform(3.017,17.332)
                p=P(m,sol.hauteur(m,t),t)
                if j%3:
                    objet(g,"StaticeDuSel",p,j,x+j,r.uniform(.824,1.526),127)
                else:
                    objet(g,"GresDuSud",p-Y*.176,j//3,t,r.uniform(1.133,2.296))
        if proche(x)>19. and r.random()<.493:
            for j in range(r.randrange(3,8)):
                m=x+r.uniform(-5.,5.)
                t=z+r.uniform(12.293,21.671)
                q=P(m,sol.hauteur(m,t),t)
                objet(g,"GresDuSud",q,j,t,r.uniform(.947,2.113),269)
        x+=r.uniform(9.871,17.703)
    # Laisse intact le sillage de Volupta et poursuit l'écume entre les caps.
    for i,(a,b) in enumerate(((226,258),(400,466),(664,980),(980,1350),
                              (1350,1696),(1696,2040),(2040,2230))):
        cle="salines_lame_"+str(i)
        l=g.lot(cle,"SourceLexioSillageDuSel"+str(i))
        p0=None
        for x in range(a,b+1,2):
            z=plan.rive(sol,x)
            p=P(x,plan.EAU+.032,z)
            if p0 is not None and x%37 not in (0,1,6):
                for j in range(2):
                    q=Z*(.429+j*.652+.253*cos(.347*x)+(0. if x<665 else 8.742))
                    v=Z*r.uniform(.047,.248)
                    l.face([t+q for t in (p0,p0+v,p+v,p)],"b9e8d8",PLEIN,vent=2.)
            p0=p
        g.ajouter(cle,l)


def tours(g,sol):
    """Le fanal de quart donne la lecture des quatre couronnes à hauteur d'œil."""
    l=Lot(g,"salines_fanal","FanalDesQuatreNappes")
    o,d,c=l.o,l.d,l.c
    def r(s,x,z=0.,h=plan.SEL):return P(*plan.poste(s,x,plan.PERRON+z,h))
    u=P(cos(plan.BORD),0.,sin(plan.BORD))
    v=u.cross(Y)
    chemin=[P(*p) for p in plan.visite()[:4]]
    trace=gradins(o,c,chemin,3.376,teinte=CREME,socle=TUF,nez=NACRE,
                  pente=.126,hauteur=.156,bord=.115,bas=None)
    for s in (-1,1):
        balustrade(o,c,trace,s*1.541,pierre=TUF,metal=LAGON,main=MIEL,rythme=2.715)
        for k,(a,b) in enumerate(zip(chemin,chemin[1:])):
            for j in range((4,1,4)[k]):
                q=a.lerp(b,(j+.36)/(4,1,4)[k])+v*s*1.212
                t=P(q.x,sol.hauteur(q.x,q.z)-.592,q.z)
                o.fut(t,q-Y*.246,.387,.293,TUF,GRÈS,9)
                c.fut(t,q-Y*.303,.361,.271,TUF,PLEIN,8)
                for h,ton in ((.562,LAGON),(.81,NACRE),(1.043,OR)):
                    disque(o,q-Y*h,Y,.382,.142,ton,ÉMAIL,10)
                if k==1:continue
                m=a.lerp(b,(j+.936)/(4,1,4)[k])+v*s*1.212
                o.poutre(m-Y*.379,q-Y*1.843,.132,CHENE,BOIS)
    m=r(-1,44.518,0.,plan.TOUR)
    passerelle(l,m,u,10.324,14.738,lambda q:sol.hauteur(q.x,q.z),SEL)
    # Quatre jambes, avec aisseliers et rosaces à mi-hauteur.
    for s in (-1,1):
        a=m+u*s*4.426
        for t in (-1,1):
            q=a+v*t*6.572
            h=sol.hauteur(q.x,q.z)-.748
            o.fut(P(q.x,h,q.z),q-Y*.572,.914,.566,SABLE,BLOC,10,nuance=.093)
            for n in range(3):
                disque(o,q-Y*(1.111+n*3.574),Y,.817,.276,CREME if n else TUF,GRÈS,10)
            o.poutre(q-Y*5.478,q-Y*.639-u*s*4.301,.334,CHENE,BOIS)
            o.poutre(q-Y*5.478,q-Y*.639-v*t*5.678,.334,CHENE,BOIS)
            rosace(o,q+v*t*.672-Y*3.234,u*t,Y,.491,LAGON)
        l.bloc(a-Y*.416,(.583,.551,13.964),CHENE,BOIS,u)
        garde(l,m+v*7.096*s-u*4.798,m+v*7.096*s+u*4.78,LAGON,True)
        garde(l,m+u*4.936+v*s*2.013,m+u*4.936+v*s*6.873)
        repère(l,m+v*s*6.348+u*4.19,u)
        poterie(l,m+v*s*6.119-u*3.984,.943,INDIGO)
        banc(o,d,c,m+v*s*5.876-u*1.278,u,2.814)
    garde(l,m-u*4.902-v*6.889,m-u*4.902+v*6.889,INDIGO)
    parasol(l,m-u*2.262,-v,10.239,4.971,5.664,INDIGO,.761)
    table=meuble(o,c,m-u*3.323,v,5.178,.898,1.128,CHENE)
    registre(d,table+v*1.634,v)
    for j in range(3):
        q=table+v*(j*.687-1.752)
        pot(o,q,.242,.446,VERRE[j],True)
        disque(d,q+Y*.402,Y,.157,.039,ÉCUME[j],VITRE,11)
    for s in (-1,1):l.lampe(m-u*2.416+v*3.011*s+Y*4.151,u,1.704)
    # Un moulin sur la rive opposée, encore dégagé de la route des sauniers.
    u=P(cos(plan.BORD),0.,-sin(plan.BORD))
    v=u.cross(Y)
    m=r(1,5.081,0.,plan.SEL+.052)
    passerelle(l,m,u,10.277,12.165,lambda q:sol.hauteur(q.x,q.z))
    for t in (-1,1):
        garde(l,m+v*t*5.749-u*4.576,m+v*t*5.749+u*4.653)
        banc(o,d,c,m+v*t*3.796-u*2.627,v,2.483)
    garde(l,m+u*4.821-v*5.529,m+u*4.821+v*5.529)
    pompe(l,m+u*.927,-v,0)
    # Fleurissement de l'angle sec, entre les piles de la terrasse et le chemin.
    for s in (-1,1):
        for j in range(14):
            a=s*(.984+.082*sin(j*3.66))
            n=24.+j*5.717
            x,_,z=plan.éventail(a,n)
            if 28.<n<54.:continue
            y=sol.hauteur(x,z)
            if j%3==0:planter(g,j%2,P(x,y-.162,z),j*.451,.964)
            for k in range(4):
                t=x+l.r.uniform(-2.127,2.329)
                b=z+l.r.uniform(-2.082,1.942)
                fleurir(g,(k+j)%4,P(t,sol.hauteur(t,b),b),k*.762,.891)
    l.ajouter()
