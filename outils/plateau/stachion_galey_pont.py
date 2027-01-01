"""Pont de grès, passage de la porte et montée aux parapets de Galey."""
# ruff: noqa: F403,F405
from stachion_galey_ouvrage import *
from stachion_galey_taille import culées


def pont_voute(lot, p, u, longueur, largeur, fleche, biais=0.):
    """Le profil sert à la voûte, aux voussoirs et à l'appui sous l'arche.

    p est au milieu de la chaussée, à sa surface. u vise le débouché.
    Un élargissement de rive accueille la courbure du chemin en aval.
    """
    v=Y.cross(u)
    n=48
    portee=longueur*.5
    def q(t,s,y=0.):
        return p+u*t+v*(s*largeur*.5-(biais*(max(t,0.)/portee)**1.48 if s<0 else 0.))+Y*y

    def hauteur(t):
        return -2.874-fleche*(1.-sqrt(max(0.,1.-(t/portee)**2)))
    o,d=lot.o,lot.d
    for i in range(n):
        a,b=[portee*(2*j/n-1.) for j in (i,i+1)]
        h0,h1=hauteur(a),hauteur(b)
        bloc=(ROSE,GRES,"bd795b","cb8f69")[i%4]
        lot.face([q(a,-1),q(b,-1),q(b,1),q(a,1)],"bd886a")
        lot.face([q(a,-1,h0),q(a,1,h0),q(b,1,h1),q(b,-1,h1)],BRUN)
        # Joints transversaux et frise centrale de la voie.
        r=q(a,-1)+Y*.009
        o.poutre(r,q(a,1)+Y*.009,.019,BRUN,GRÈS)
        for t in (a+(b-a)*.25,a+(b-a)*.75):
            disque(d,p+u*t+Y*.018,Y,.236,.024,CRAIE,GRÈS,4)
        for s in (-1,1):
            t=v*(s*.064)
            lot.face([q(a,s,h0),q(b,s,h1),q(b,s),q(a,s)][::-s],GRES)
            for y,e,col in ((h0,.941,bloc),(-1.081,.268,CRAIE)):
                h=h1 if y==h0 else y
                o.face([q(a,s,y)+t,q(b,s,h)+t,q(b,s,h+e)+t,q(a,s,y+e)+t][::-s],col,GRÈS)
            o.poutre(q(a,s,-.252),q(b,s,-.252),.412,ROSE,GRÈS)
            o.poutre(q(a,s,.543),q(b,s,.543),1.115,bloc,GRÈS,.623)
            o.poutre(q(a,s,1.123),q(b,s,1.123),.204,CRAIE,GRÈS,.759)
            lot.c.poutre(q(a,s,.599),q(b,s,.599),1.219,GRES,PLEIN,.676)
            for j in (-1,1):
                o.poutre(p+u*a+v*(s*(2.84+.127*j))+Y*.011,
                         p+u*b+v*(s*(2.84+.127*j))+Y*.011,.022,BRUN,GRÈS,.063)
    for i in range(7):
        for s in (-1,1):
            a=q((i/3.-1.)*portee,s)
            lot.bloc(a+Y*.83,(1.026,1.661,1.028),GRES)
            o.bloc(a+Y*1.692,(1.221,.218,1.226),CRAIE,GRÈS)
            for j in (-1,1):
                disque(o,a+Y*.996+v*(j*.503),v,.322,.111,OR,LAITON,4)
                disque(d,a+Y*.996+v*(j*.568),v,.198,.048,LAPIS,ÉMAIL,4)
            if i%2==0:
                o.fut(a+Y*1.784,a+Y*2.868,.142,.089,FERME,FER,8)
                lot.lampe(a+Y*3.269,u,1.256,puissance=1.86)
            if i in (0,6):
                lot.fut(a-Y*(fleche+4.),a,1.833,1.234,GRES,GRÈS,9)
                for k in range(4):
                    disque(o,a-Y*(1.459+3.173*k),Y,1.38+k*.116,.307,ROSE,GRÈS,9)
    # Deux raccords de douze centimètres avec la roche.
    for sign in (-1,1):
        a,b=q(portee*sign,-1),q(portee*sign,1)
        w=u*(sign*1.6)-Y*.12
        lot.face([a,b,b+w,a+w][::-sign],ROSE)


def porte(lot):
    o,d=lot.o,lot.d
    # Passage entre les deux faces de la roche. Le sud est tourné vers +Z.
    for s in (-1,1):
        lot.bloc(P(5.33*s,10.96,115.),(2.07,26.048,44.1),BRUN)
        for z in (95.,103.,111.,119.,127.,135.):
            lot.poteau(P(3.964*s,0.,z),10.32,.314,OCRE)
            lot.applique(P(4.271*s,3.719,z+1.23),s*Z,1.415)
        # Les montants traversent le massif jusqu'au niveau des toits.
        for z in (102.,136.42):
            lot.bloc(P(6.047*s,10.884,z),(3.477,23.728,2.526),GRES)
            for j in range(8):
                o.bloc(P(6.047*s,1.476+j*2.834,z),(3.614,.268,2.728),ROSE,GRÈS)
        tour(lot,P(s*12.226,-.169,134.25),4.115,24.316,BRUN)
        # La pièce de tissu est suspendue entre deux consoles, hors de l'oriel.
        p=P(s*12.226,20.346,139.012)
        for t in (-1,1):
            q=p+X*(t*1.912)
            o.poutre(q,q-Z*1.966,.194,NOYER)
            o.poutre(q,q-Z*1.644-Y*1.59,.138,CUIVRE_VIEUX,FER)
            o.boule(q,(.191,.191,.191),OR,LAITON,7,5)
        o.poutre(p-X*2.452,p+X*2.452,.134,OR,LAITON)
        bandes=[]
        for i in range(13):
            x=(i-6)*.286
            q=p+X*x+Z*(sin(i*1.481)*.143)
            bandes.append((q,q-Y*(9.962-.87*abs(x))+Z*(.211+.097*sin(i*.88))))
        for j in range(12):
            q,t=bandes[j]
            a,b=bandes[j+1]
            o.face([q,t,b,a],OR if j in (0,11) else melange(LAPIS,1.+.165*sin(j*1.42)),ÉTOFFE)
        for e in (1.,.693):
            losange(o,p-Y*4.76+Z*.384,X,1.173*e,3.073*e,OR,.101,ÉTOFFE)
        disque(o,p-Y*4.76+Z*.387,Z,.413,.078,OR,LAITON,9)
        lot.bloc(P(s*7.124,10.57,132.),(4.423,21.737,4.114),GRES)
        # Lourds vantaux ouverts parallèlement à l'axe du passage.
        t=P(s*3.719,4.766,131.83)
        lot.bloc(t,(.314,9.532,5.412),NOYER,BOIS)
        for h in (-4.246,-2.841,.747,3.948):
            o.bloc(t+Y*h,(.397,.426,5.54),CUIVRE_VIEUX,CUIVRE)
            for j in range(-4,5):
                disque(d,t+Y*h+Z*(j*.552)-s*X*.209,X,.103,.069,OR,LAITON,8)
        q=t-X*(s*.269)-Y*1.708-Z*1.628
        disque(o,q,X,.609,.224,OR,LAITON,8)
        anneau(o,q-X*(s*.172)-Y*.379,Z,Y,.481,.083,CUIVRE_VIEUX,LAITON,16)
    lot.bloc(P(0.,17.038,115.),(9.23,13.284,44.022),BRUN)
    lot.bloc(P(0.,23.814,117.775),(12.189,.372,41.45),ROSE)
    for z in (94.,102.,110.,118.,126.,136.7):
        cintre(o,P(0.,6.307,z),X,Z,3.856,3.678,.564,.993,ROSE,GRÈS,19,claveaux=True,cle=.099)
    for s,z in ((1,137.46),(-1,92.88)):
        lot.bloc(P(0.,16.71,z),(11.473,12.672,1.214),GRES)
        # Oriel en éventail sur consoles successives.
        t=P(0.,11.322,z+.56*s)
        for j in range(4):
            q=t+Y*(.552*j)
            o.fut(q,q+Y*.573,1.237+j*.663,1.913+j*.663,ROSE if j%2 else BRUN,GRÈS,10)
        disque(o,t+Y*2.375,Y,4.094,.42,CRAIE,GRÈS,10)
        o.fut(t+Y*2.57,t+Y*7.634,3.411,3.431,NUIT,GRÈS,10)
        for j in range(5):
            phi=(j-2)*pi/5.
            v=(Z*cos(phi)+X*sin(phi))*s
            q=t+v*3.457+Y*4.92
            bati(o,q,Y.cross(v),2.032,4.827,CRAIE,.182,.194)
            treillis(d,q+v*.11,Y.cross(v),1.848,4.625,6,OR,.059)
            if j%2==0:
                lot.g.eclairer(q+v*.358,FLAMME,5.612,1.18,.026)
        disque(o,t+Y*7.686,Y,3.921,.346,CRAIE,GRÈS,10)
        o.fut(t+Y*7.839,t+Y*10.938,4.112,.226,TUILE,CUIVRE,10)
        o.boule(t+Y*11.073,(.324,.574,.324),OR,LAITON,8,5)


def chemin_haut(lot):
    # La porte sud est six mètres sous la rive. L'escalier occidental
    # est distinct de la montée au toit dans l'aile ouest.
    lot.salle(-43.,42.,93.,99.,24.,.451,ROSE)
    lot.salle(-32.321,-27.679,89.,93.,24.,.451,ROSE)
    for z,segments in ((93.16,((-43.,-32.21),(-27.79,42.))), (98.84,((-43.,-6.1),(6.1,42.)))):
        for a,b in segments:
            lot.garde(P(a,24.,z),P(b,24.,z))
    for x in (-42.838,41.838):
        lot.garde(P(x,24.,93.),P(x,24.,99.))
    for j in (-3,-2,-1,1,2,3):
        q=P(11.976*j,0.,96.)
        lot.poteau(q,23.608,1.464,BRUN,12)
        for y in (5.,10.,15.,20.):
            disque(lot.o,q+Y*y,Y,1.585,.452,ROSE,GRÈS,12)
        if abs(j)>1:
            for z in (93.64,98.33):
                cintre(lot.o,P(11.976*(j-.5*(1 if j>0 else -1)),16.71,z),X,Z,
                       5.429,6.148,.726,.969,GRES,GRÈS,15,claveaux=True)
    for x in (-6.036,6.036):
        lot.garde(P(x,24.,99.),P(x,24.,137.832))
    lot.garde(P(-6.036,24.,137.832),P(6.036,24.,137.832))
    for j in range(3):
        x=-40.+j*5.
        a,b=(61.,89.) if not j%2 else (89.,61.)
        lot.vol(P(x,8.*j,a),P(x,8.*(j+1),b),3.782,joues=True)
        for z in (68.,79.,86.):
            h=8.*(j+abs(z-a)/28.)-.356
            if h>1.3:
                lot.fut(P(x,0.,z),P(x,h,z),.573,.573,BRUN)
        if j==2:
            continue
        h=8.*(j+1)
        v=b+(4. if b>a else -4.)
        lot.salle(x-2.,x+7.,min(b,v),max(b,v),h)
        lot.garde(P(x-2.,h,v),P(x+7.,h,v))
        for t in (x-1.967,x+6.967):
            lot.garde(P(t,h,b),P(t,h,v))
        lot.fut(P(x+2.5,0.,(b+v)*.5),P(x+2.5,h-.246,(b+v)*.5),.947,.91,ROSE)


def construire_pont(g):
    lot=Lot(g,"portail","Porte")
    porte(lot)
    chemin_haut(lot)
    lot.ajouter()
    lot=Lot(g,"arche","Pont")
    pont_voute(lot,P(0.,0.,180.),Z,68.,10.,15.4,4.866)
    culées(lot)
    lot.ajouter()
