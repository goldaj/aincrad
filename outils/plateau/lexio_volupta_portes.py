"""Les portes à enduit blanc, le front du bas et ses tours ouvertes vers le large."""
# ruff: noqa: F403,F405
from lexio_volupta_ouvrage import *
from lexio_volupta_maisons import baie,dalles


def lanterne_haute(lot,p,u,ton,e):
    o,d=lot.o,lot.d
    v=u.cross(Y)
    disque(o,p+Y*.172*e,Y,2.053*e,.391*e,SEL,GRÈS,12)
    disque(o,p+Y*.394*e,Y,1.951*e,.112*e,ton,ÉMAIL,12)
    for k in range(8):
        a,b=[p+(u*cos(j*tau/8)+v*sin(j*tau/8))*1.384*e for j in (k,k+1)]
        t=(b-a).normalized()
        o.fut(a+Y*.362*e,a+Y*2.821*e,.151*e,.117*e,SEL,GRÈS,8)
        cintre(d,(a+b)*.5+Y*2.211*e,t,t.cross(Y),.417*e,.437*e,.153*e,.244*e,SEL,GRÈS,9)
    disque(o,p+Y*2.824*e,Y,1.725*e,.241*e,SEL,GRÈS,12)
    disque(o,p+Y*2.996*e,Y,1.816*e,.147*e,OR,LAITON,12)
    o.fut(p+Y*3.073*e,p+Y*4.793*e,1.798*e,.061*e,ton,ÉMAIL,12)
    o.fut(p+Y*4.711*e,p+Y*5.883*e,.1*e,.041*e,OR,LAITON,8)
    o.boule(p+Y*5.232*e,(.19*e,.19*e,.19*e),OR,LAITON,8,4)
    lot.lampe(p+Y*1.624*e,u,1.844*e,1.438,12.)
    o.poutre(p+Y*2.87*e,p+Y*2.136*e,.069*e,CHENE)


def porte(lot,p,u,ton,basse):
    o,d=lot.o,lot.d
    v=u.cross(Y)
    rayon=5.464
    # Découpe continue de l'arc. La lumière passe réellement de part en part.
    for s in (-1,1):
        a=p+u*s*(8.1+rayon)*.5
        lot.bloc(a+Y*4.259,(8.1-rayon,10.64,3.),NACRE,CHAUX,u)
        for h,e,l,col in ((.05,1.887,.241,TUF),(1.128,.301,.422,ton),(4.937,.243,.291,CREME),
                          (9.242,.398,.413,ton),(9.551,.302,.574,NACRE)):
            o.bloc(a+Y*h,(8.1-rayon+l,e,3.+l),col,ÉMAIL if col==ton else GRÈS,equerre(u))
        for t in (-1,1):
            q=a+v*t*1.706
            rosace(o,q+Y*3.679,u*t,Y,.842,ton)
            lot.lampe(q+v*t*.697+Y*3.898,u,1.073)
            d.poutre(q+Y*4.473,q+v*t*.694+Y*4.37,.071,FERRE,FER)
            d.bloc(q+Y*7.178,(1.526,2.864,.231),CREME,GRÈS,equerre(u))
            for j in range(3):
                chevron(d,q+Y*(6.428+j*.783)+v*t*.127,u*t,Y,.473,.311,ton)
        if basse:
            lanterne_haute(lot,a+Y*9.711,u,ton,.836)
    n=27
    q=p+Y*4.838
    for i in range(n):
        def jonction(j):
            a=pi*j/n
            return q+u*rayon*cos(a)+Y*3.448*sin(a)
        a,b=jonction(i),jonction(i+1)
        w,z=a.copy(),b.copy()
        w.y=z.y=p.y+9.571
        for s in (-1,1):
            o.face([t+v*s*1.484 for t in [a,w,z,b][::s]],NACRE,CHAUX)
        o.face([a+v*1.485,b+v*1.485,b-v*1.485,a-v*1.485],CREME,GRÈS)
    o.bloc(p+Y*9.571,(12.027,.362,3.239),NACRE,GRÈS,equerre(u))
    for s in (-1,1):
        a=q+v*1.482*s
        cintre(o,a,u,v,rayon,3.451,.569,.462,SEL,GRÈS,n,claveaux=True,cle=.079)
        for rayon0,levee,teinte in ((5.481,3.468,OR),(6.018,3.997,ton)):
            cintre(d,a+v*s*.249,u,v,rayon0,levee,.071,.089,teinte,ÉMAIL,n)
        for j in range(1,14):
            angle=j*pi/14
            q0=a+u*(5.724*cos(angle))+Y*(3.747*sin(angle))+v*s*.264
            disque(o,q0,v,.181,.14,ton,ÉMAIL,8)
            disque(d,q0+v*s*.067,v,.094,.048,OR,LAITON,4)
        rosace(o,a+Y*4.004+v*s*.439,u*s,Y,.752,ton)
        treillis(o,d,p+v*s*1.466+Y*9.794,u,10.631,.932,ton,23)


def maisons_basses(lot):
    o,d,r=lot.o,lot.d,lot.r
    p=P(565.,4.,3770.)
    for s,ton in ((-1,INDIGO),(1,LAGON)):
        for j in range(3):
            q=p+X*(13.696+j*10.768)*s
            h=(8.189,6.446,9.174)[j]
            lot.bloc(q+Y*(h-.864)*.5-Z*2.221,(10.867,h+.864,10.631),NACRE)
            o.bloc(q+Y*(h-.164)-Z*2.221,(11.136,.349,11.072),SEL,GRÈS)
            o.bloc(q+Y*h-Z*2.221,(11.211,.113,11.097),ton,ÉMAIL)
            for cote in (-1,1):
                u=X*cote
                v=Z*cote
                face=q-Z*2.221+v*5.3155
                dalles(lot,face+Y*3.881+v*.083,u,10.654,ton)
                for k in range(3):
                    a=face+u*(k-1)*3.313
                    baie(lot,a+Y*5.214,u,ton,1.488,r.choice((FEUX[2],"3a6177")),True)
                    if k!=1:
                        baie(lot,a+Y*1.998,u,ton,1.803,"496573",False)
                o.bloc(face+Y*1.562+v*.069,(2.291,3.184,.175),CHENE,BOIS,equerre(u))
                cadre(o,face+Y*1.553+v*.148,u,2.344,3.246,ton,BOIS,.158,.24)
                banne(o,face+Y*3.514+v*.297,u,4.212,1.834,.587,ton,9,True,NACRE)
                treillis(o,d,face+Y*(h+.134),u,10.331,.853,ton,14)
            if j==2:
                lanterne_haute(lot,q+Y*h-Z*2.212,X,ton,1.31)
            if j!=1:
                for t in (-1,1):
                    q0=q+X*t*3.36
                    lot.fut(q0-Z*10.686-Y*.226,3.518,.221)
                    o.poutre(q0+Y*3.197-Z*11.04,q0+Y*3.197-Z*7.386,.184,CHENE)
                    poterie(lot,q0-Z*11.747,1.238,ton)
                o.bloc(q+Y*3.312-Z*10.766,(7.08,.187,.241),ton,BOIS)
                for k in range(9):
                    a=q+X*(k-4)*.798
                    o.poutre(a-Z*11.277+Y*3.476,a-Z*7.396+Y*3.476,.131,MIEL)
            # Étal à l'abri côté mer, perpendiculaire au chemin du retour.
            poser(lot.g,OBJETS,"VolEtal"+str(j+(s>0)),q+Z*6.056,proche=67)
        for t in (-1,1):
            a=p+X*(8.235*s)+Z*(1.576*t)
            lot.fut(a-Y*.281,9.875,.362,SEL)
            d.bloc(a+Y*9.659,(1.043,.272,1.177),ton,ÉMAIL)
        pied(lot,565.+s*7.881,3.967,3760.376,ton,3.126)


def portes(g,sol):
    for k,(x,z) in enumerate(((259.,3480.),(871.,3480.),(565.,3770.))):
        lot=Lot(g,"volupta_porte"+str(k),"VoluptaPorte"+str(k))
        porte(lot,P(x,sol.hauteur(x,z),z),(Z,-Z,X)[k],(CORAIL,LAGON,INDIGO)[k],k==2)
        if k==2:
            maisons_basses(lot)
        lot.ajouter()
