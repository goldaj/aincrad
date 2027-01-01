"""Trois rues. Fûts de faïence, terrasses en fleur et dalles usées vers l'ouest."""
# ruff: noqa: F403,F405
from lexio_volupta_ouvrage import *


def terrasse(g,k):
    lot=Lot(g,FLEURS,"VolParterre"+str(k),True)
    o,d,r=lot.o,lot.d,lot.r
    couleur=TENTURES[k]
    lot.bloc(P(0.,-.223,0.),(1.158,1.437,2.795),CREME,GRÈS)
    o.bloc(P(0.,.057,0.),(1.231,.235,2.841),couleur,ÉMAIL)
    o.bloc(P(0.,.486,0.),(1.283,.141,2.899),NACRE,GRÈS)
    o.bloc(P(0.,.559,0.),(1.026,.061,2.646),CHÂTAIGNE,TERRE)
    for s in (-1,1):
        for j in range(7):
            p=P(.624*s,.061,(j-3)*.373)
            chevron(d,p,-Z*s,Y,.108,.089,SEL)
            if j%2:
                disque(d,p+X*s*.011,X,.037,.034,OR,LAITON,7)
    for j in range(6):
        p=P(r.uniform(-.234,.209),.564,(j-2.5)*.437)
        touffe(o,p,r,r.uniform(.812,1.193),JASMIN[(k+j%2)%len(JASMIN)],11)
        gerbe(d,p+X*.137,r,.772,True,TERRASSES,7)
    if k==1:
        lot.fut(P(0.,.49,0.),2.616,.158,SEL)
        lot.lampe(P(0.,3.575,0.),X,1.086)
    if k==3:
        for i in range(-1,2):
            q=P(.05,.561,i*.867)
            h=1.09-.38*abs(i)
            o.fut(q,q+Y*h,.207,.124,TERRASSES[2],TRONC,8)
            for k0 in range(6):
                u=radial(k0*2.39)
                feuille(o,q+Y*h*.716,u*.418+Y*.598,u.cross(Y)*.172,TERRASSES[1],14.)
    lot.ajouter()


def enseigne(g,k):
    lot=Lot(g,OBJETS,"VolEnseigne"+str(k),True)
    col=TENTURES[(k+3)%9]
    o,d=lot.o,lot.d
    q=ORIGINE
    lot.fut(q-Y*.638,4.421,.163,CHENE)
    o.poutre(q+Y*3.727-X*.26,q+Y*3.727+X*1.63,.133,MIEL)
    o.poutre(q+Y*2.906,q+Y*3.721+X*1.218,.066,FERRE,FER)
    t=q+Y*2.644+X*.946
    for s in (-1,1):
        a=t+X*.284*s
        o.poutre(a,a+Y*1.096,.037,FERRE,FER)
    if k%2:
        o.bloc(t,(1.382,.924,.134),col,ÉMAIL)
        cadre(d,t+Z*.058,X,1.287,.883,OR,LAITON,.033,.077)
        cadre(d,t-Z*.058,X,1.287,.883,OR,LAITON,.033,.077)
    else:
        disque(o,t,Z,.644,.159,col,ÉMAIL,8)
    for s in (-1,1):
        p=t+Z*s*.103
        if k<2:
            rosace(o,p,X*s,Y,.389,LAGON if k else SAFRAN)
        else:
            chevron(o,p,X*s,Y,.54,.381,NACRE)
            disque(o,p+Z*s*.016,Z,.19,.052,OR,LAITON,6)
            anneau(d,p+Z*s*.022,X,Y,.288,.025,col,ÉMAIL,16)
    lot.ajouter()


def section(lot,axe,amplitude,numero):
    """L'axe et ses seuils se relisent au millimètre depuis les mêmes coupes."""
    g,o,d,r=lot.g,lot.o,lot.d,lot.r
    a,b=axes(axe,amplitude,numero)
    fin=profil(numero)
    centrale=axe==565.
    ouest=axe<565.
    tons=(SABLE,"c69e7b","ccad85","dabd95") if ouest else (SEL,"ebd7b6","ebd6bc","f3e5cd")
    couleur=CORAIL if ouest else INDIGO if centrale else LAGON
    for k,((z,h),(t,y)) in enumerate(zip(fin,fin[1:])):
        p0,p1,p2,p3=P(a,h,z),P(a,y,t),P(b,y,t),P(b,h,z)
        lot.c.face([p0,p1,p2,p3],SEL)
        n=ceil((h-y)/.152) if (h-y)/(t-z)>.037 else 1
        for j in range(n):
            g0,g1=j/n,(j+1)/n
            p,q,m,v=p0.lerp(p1,g0),p0.lerp(p1,g1),p3.lerp(p2,g1),p3.lerp(p2,g0)
            if n>1:
                for point in (p,q,m,v):
                    point.y=h+(y-h)*(j+.5)/n
                o.face([q,m,m-Y*((h-y)/n+.016),q-Y*((h-y)/n+.016)][::-1],
                       couleur if j%3==2 else TUF,ÉMAIL if j%3==2 else GRÈS)
                # Contremarche côté montée, invisible depuis le haut mais nette en remontant.
                o.poutre(q,m,.019,SABLE if ouest else NACRE,GRÈS,.046)
            o.face([p,q,m,v],r.choice(tons),GRÈS)
            if j==0 and n>1:
                o.face([p,v,p3,p0],TUF,GRÈS)
            for s,e,f in ((-1,p,q),(1,v,m)):
                o.face([e,f,f-Y*1.106,e-Y*1.106][::s],CREME,GRÈS)
                if n>1:
                    o.poutre(e+Y*.012,f+Y*.012,.029,couleur,ÉMAIL,.103)
            if centrale and b>570.:
                o.poutre(p+X*10.+Y*.013,q+X*10.+Y*.013,.023,LAGON,ÉMAIL,.069)
            if n==1 and h==y:
                centre=P(axe,y+.012,(z+t)*.5)
                for s in (-1,1):
                    for i,col in enumerate((couleur,OR)):
                        q=centre+X*s*(amplitude*.5-.31-i*.176)
                        pale(o,q,X,-Z,.117-i*.058,2.991,col,ÉMAIL)
                        for j in (-1,0,1):
                            chevron(d,q+X*s*.227+Z*j*.717+Y*.006,-Z,-X,.161,.093,couleur)
                if centrale:
                    chevron(o,centre,X,-Z,.492,.581,couleur)
                    chevron(o,centre+Y*.008,X,-Z,.352,.408,NACRE)
                    chevron(d,centre+Y*.014,X,-Z,.211,.242,OR)
                for s,x in ((-1,a),(1,b)):
                    if centrale or (s==-1 and k%4==1):
                        pos=P(x+s*.612,h,(z+t)*.5)
                        idx=(k//2+numero+(s+1)//2)%5
                        poser(g,FLEURS,"VolParterre"+str(idx),pos,proche=67)
                        if centrale and idx==1 and numero%2:
                            g.eclairer(pos+Y*3.193,FEUX[0],6.1,1.512,.021)
                    if ouest and s>0 and k%4==3:
                        pos=P(x+1.414,h-.133,(z+t)*.5)
                        poser(g,OBJETS,"VolEnseigne"+str((numero+k)%4),pos,0.,proche=54)
        # Bordures au gabarit. Leur face verticale ferme le vide sous la volée.
        if k in (0,len(fin)-2):
            continue
        for s,e,f in ((-1,p0,p1),(1,p3,p2)):
            q,v=e+X*s*.143,f+X*s*.143
            o.poutre(q-Y*.197,v-Y*.197,.562,TUF,GRÈS,.268)
            o.poutre(q+Y*.097,v+Y*.097,.106,NACRE,GRÈS,.324)
            lot.c.face([q+Y*.117,v+Y*.117,v-Y*.976,q-Y*.976],SEL)


def escaliers(g):
    for k in range(5):
        terrasse(g,k)
    for k in range(4):
        enseigne(g,k)
    for k in (0,1):
        lot=Lot(g,"volupta_haut" if not k else "volupta_bas","VoluptaMontee"+str(k))
        for i in (range(3) if not k else range(3,len(PLACES))):
            for x,l in RUES:
                section(lot,x,l,i)
        lot.ajouter()
