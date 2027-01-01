"""Phare des Trois Vents, sa vis extérieure et le balcon autour de l'optique."""
from fabrique_blender import premier_montant
from rovia_lieux import (FEU,DALLE_FEU,MARCHES_FEU,TOURS_FEU,PAS_FEU,RAYON_FEU,COTE_FEU,
                         OUVERTURE_FEU,FUT_FEU,EXTERIEUR_FEU,BALCON_FEU,CABINE_FEU,fanal,tour_de_feu)
from rovia_squares import marqueterie
from rovia_pavillon import colonne
from rovia_ramees import ramee,poterie,couleur,arbre
from rovia_sylvain import drapeau,feuille_dor
from fabrique_blender import *

COQUILLE="f7e9bf"
CRAIE="ddd0b6"
GRIS_BLEU="8e9e9c"
ARDOISE_BLEUE="466174"
CHAMPAGNE="d9af66"
IVOIRE_FROID="efe4d4"
VERT="158283"
VERT_BLEU="346f79"
VERT_FONCE="274754"
ZINC="748987"
JAUNE="eab13b"
BLOCS=["e5cfab","ddcaaa","f1d8ac","ddc29c","dbc49e","e9d4b1","ecd9b8","d7bb91"]
BRONZE="966536"
TERRE_CUITE="a5513a"
CUIVRES=["377978","296063","326c69","326260","428d85","397c7b"]
LAPIS="326686"
NOYAU=FUT_FEU
BORD=EXTERIEUR_FEU
FUT=4.694
N=MARCHES_FEU*TOURS_FEU
CENTRE=point(*fanal(0.,0.))
BALCON=point(*fanal(0.,0.,COTE_FEU))


def azimut(k):
    return pi+tau*k/MARCHES_FEU


def polaire(k,d,y=.0,haut=False):
    return point(*tour_de_feu(k,d,haut))+Y*y


def bande(o,a,b,q,p,ton,mat=GRÈS):
    o.face([a,b,q,p],ton,mat)


def pierre(o,p,a,b,ri,ro,h,ton,mat=GRÈS):
    """Un voussoir délimité par deux directions radiales, à partir de sa face haute."""
    u,v=radial(a),radial(b)
    aa=p+u*ri
    bb=p+v*ri
    cc=p+v*ro
    dd=p+u*ro
    e=Y*h
    bande(o,aa,bb,cc,dd,ton,mat)
    bande(o,dd-e,cc-e,bb-e,aa-e,ton,mat)
    for x,z in [(aa,bb),(bb,cc),(cc,dd),(dd,aa)]:
        bande(o,x,x-e,z-e,z,ton,mat)


def couronne(o,p,r,h,ton,mat=GRÈS,n=64):
    disque(o,p,Y,r,h,ton,mat,n)


def manteau(g,o,c,p,r):
    """Calcaire appareillé, bandeaux de faïence et fenêtres réparties sur la montée."""
    h=COTE_FEU-DALLE_FEU
    n=72
    # Fermer le noyau derrière les lits de pierre et les hublots.
    o.fut(p-Y*.362,p+Y*h,FUT-.092,FUT-.104,GRIS_BLEU,BLOC,n)
    c.fut(p-Y*.582,p+Y*h,FUT+.114,FUT+.089,GRIS_BLEU,PLEIN,n)
    for j in range(63):
        bas=p+Y*(h*j/63.-.032)
        for i in range(28):
            a=tau*(i+.5*(j%2))/28.
            b=a+tau/28.-.0014
            pierre(o,bas+Y*(h/63.),a,b,FUT-.15,FUT+r.uniform(.013,.05),h/63.-.017,r.choice(BLOCS),BLOC)
    for j in range(TOURS_FEU):
        a=p+Y*(PAS_FEU*MARCHES_FEU*j)
        for y,w,diam,col,mat in [
                (.246,.578,4.804,GRIS_BLEU,GRÈS),(.599,.183,4.871,COQUILLE,GRÈS),
                (.834,.293,4.803,VERT_BLEU,ÉMAIL),(1.014,.141,4.828,CHAMPAGNE,LAITON),
                (6.974,.481,4.779,VERT,ÉMAIL),(6.664,.117,4.836,CRAIE,GRÈS),
                (7.234,.091,4.819,OR,LAITON),(7.412,.228,4.83,COQUILLE,GRÈS)]:
            couronne(o,a+Y*y,diam,w,col,mat,n)
        for k in range(48):
            u=radial(k*pi/24.)
            v=Y.cross(u)
            x=a+u*4.793+Y*6.964
            o.face([x+v*.241,x+Y*.212,x-v*.241,x-Y*.212],CHAMPAGNE,LAITON)
        for k in range(0,MARCHES_FEU,12):
            m=j*MARCHES_FEU+k
            v=radial(azimut(m))
            u=Y.cross(v)
            a0=polaire(m,4.792,2.822 if m%24==0 else 2.393)
            # Une seule boîte le long de la normale, fixée sur le fût.
            for d,ray,l,teinte,mat in [(.0,.891,.212,GRIS_BLEU,GRÈS),(.091,.832,.171,COQUILLE,GRÈS),
                     (.177,.691,.079,BRONZE,LAITON),(.223,.611,.036,VERT_BLEU,ÉMAIL),
                     (.247,.584,.031,LAPIS,VITRE)]:
                disque(o,a0+v*d,v,ray,l,teinte,mat,28)
            for s in (-1,1):
                q=a0+v*.274+Y*.161*s
                o.poutre(q-u*.562,q+u*.562,.037,OR,LAITON)
                o.poutre(q-u*.349-Y*.153*s,q-u*.349+Y*.284*s,.045,VERT_FONCE,CUIVRE)
            o.poutre(a0+v*.287-Y*.578,a0+v*.287+Y*.578,.045,OR,LAITON)
            for i in range(12):
                d=u*cos(i*pi/6.)+Y*sin(i*pi/6.)
                disque(o,a0+d*.743+v*.191,v,.059,.073,OR,LAITON,8)
            if k%24==0:
                q=a0+v*.218+Y*1.189
                lanterne(o,q,u,1.391,"ffcd62")
                g.eclairer(q+v*.496,"ffd38f",5.21,.647)


def pilier(o,q,e=1.,ton=VERT_FONCE,grand=True):
    """Garde-corps avec bague au pied et cabochon de verre."""
    e=float(e)
    o.fut(q-Y*.041,q+Y*.982*e,.064*e,.054*e,ton,CUIVRE,8)
    for h,w,d in [(.087,.132,.148),(.269,.101,.066),(.803,.09,.052),(.977,.115,.096)]:
        disque(o,q+Y*h*e,Y,w*e,d*e,CHAMPAGNE if h>.22 else BRONZE,LAITON,9)
    if grand:
        o.boule(q+Y*1.164*e,(.116*e,.172*e,.116*e),JADE,ÉMAIL,9,6)
        disque(o,q+Y*1.318*e,Y,.052*e,.071*e,OR,LAITON,8)


def grille(o,c,a,b,h=1.094,petit=True):
    for y,diam,matiere,teinte in [(.192,.089,CUIVRE,VERT_FONCE),(.837,.048,LAITON,CHAMPAGNE),
                                   (1.,.112,CUIVRE,VERT_FONCE),(1.06,.062,LAITON,OR)]:
        o.poutre(a+Y*y*h,b+Y*y*h,diam,teinte,matiere)
    # La collision n'a pas d'aspérités entre les éléments.
    c.poutre(a+Y*.552*h,b+Y*.552*h,1.127*h,CHAMPAGNE,PLEIN,.138)
    if petit:
        v=(b-a)*.389
        q=a.lerp(b,.5)+Y*.501*h
        for t in (a,b):
            if not premier_montant(o,t,'grille',h): continue
            o.poutre(t+Y*.202*h,t+Y*.875*h,.043,VERT_FONCE,CUIVRE)
        for s in (-1,1):
            o.poutre(q+v*s,q+Y*.303*h,.029,OR,LAITON)
            o.poutre(q+v*s,q-Y*.283*h,.029,OR,LAITON)


def escalier(g,o,c,r):
    """L'hélice de contact est continue, même aux joints entre deux volées."""
    manteau(g,o,c,CENTRE,r)
    for k in range(N):
        a,b=azimut(k),azimut(k+1)
        p=CENTRE+Y*(PAS_FEU*(k+.5))
        pierre(o,p,a,b,FUT-.061,BORD,.377,r.choice(BLOCS))
        pierre(o,p+Y*.006,a-.0053,a+.0124,FUT+.18,BORD-.127,.107,COQUILLE)
        pierre(o,p+Y*.009,a+.009,a+.0151,NOYAU+.124,BORD-.423,.021,CHAMPAGNE,LAITON)
        if k%4==0:
            # Deux rangées de tesselles marquent chaque quart de révolution.
            for j in range(2):
                ray=7.398+j*.217
                q=p+Y*.017+radial((a+b)*.5)*ray
                disque(o,q,Y,.099,.022,JADE if j else JAUNE,ÉMAIL,6)
        # Parement de rive et voûte oblique, assemblés par même rayon.
        m0,m1=[polaire(k+j,BORD,-.188) for j in (0,1)]
        for y,th,l,ton,mat in [(.0,.317,.194,COQUILLE,GRÈS),(-.236,.161,.209,VERT,CUIVRE),
                           (-.391,.153,.176,CHAMPAGNE,GRÈS)]:
            o.poutre(m0+Y*y,m1+Y*y,th,ton,mat,l)
        for t in range(4):
            def courbe(n,j):
                return polaire(n,FUT-.113+(BORD-FUT+.113)*j/4.,-.586-1.534*((4-j)/4.)**2)
            bande(o,courbe(k,t),courbe(k,t+1),courbe(k+1,t+1),courbe(k+1,t),
                  r.choice(BLOCS) if not k%3 else GRIS_BLEU,BLOC)
        if k%4==0:
            o.courbe([courbe(k,j)-Y*.043 for j in range(5)],.118,CRAIE,GRÈS,7)
        aa,bb=polaire(k,FUT-.051),polaire(k+1,FUT-.051)
        dd,cc=polaire(k,BORD),polaire(k+1,BORD)
        # La face inclinée suit l'hélice. Fermer aussi la sous-face et la rive,
        # le joueur peut approcher la base depuis n'importe quelle direction.
        bande(c,aa,bb,cc,dd,CRAIE,PLEIN)
        bande(c,dd,cc,cc-Y*.617,dd-Y*.617,CRAIE,PLEIN)
        bande(c,aa-Y*1.961,dd-Y*.617,cc-Y*.617,bb-Y*1.961,CRAIE,PLEIN)
        # La dernière ligne de potelets s'arrête sur le palier.
        x=polaire(k,BORD-.178)
        y=polaire(k+1,BORD-.178)
        grille(o,c,x,y,1.067,petit=k%3==0)
        if k%3==0:
            pilier(o,x,1.07,grand=k%12==0)
            if k%12==6:
                q=polaire(k,BORD+.041,.714)
                v=radial(azimut(k))
                ramee(g,q,azimut(k)-pi*.5,r,k=(k//12)%5,largeur=.694,chute=.826)
                o.poutre(q-v*.47,q+v*.419,.12,VERT_FONCE,CUIVRE)
        if k%16==0:
            q=polaire(k,BORD+.234,-.394)
            u=radial(azimut(k)+pi*.5)
            v=radial(azimut(k))
            if k>15:
                o.poutre(q-v*.31,q+v*.38,.143,VERT_FONCE,CUIVRE)
                q+=v*.337
                o.poutre(q,q-Y*.312,.066,BRONZE,LAITON)
                lanterne(o,q-Y*.684,u,1.458,"fdd683")


def sous_balcon(o,c,r):
    """Le dernier quart de tour garde un vide suffisant pour passer debout."""
    for k in range(MARCHES_FEU):
        a,b=azimut(k),azimut(k+1)
        trou=k>=MARCHES_FEU-OUVERTURE_FEU
        portions=[(2.776,4.892),(8.362,BALCON_FEU)] if trou else [(2.776,BALCON_FEU)]
        for ri,ro in portions:
            pierre(o,BALCON,a,b,ri,ro,.63,r.choice(BLOCS),BLOC)
            pierre(c,BALCON,a,b,ri,ro,.641,CRAIE,PLEIN)
            for x in (ri+.186,ro-.267):
                pierre(o,BALCON+Y*.011,a,b,x-.069,x+.069,.033,VERT,ÉMAIL)
        # Traverse ou garde de la découpe au-dessus de l'escalier.
        if trou:
            for d in (4.726,8.483):
                q=polaire(k,d,.0,True)
                grille(o,c,q,polaire(k+1,d,.0,True),1.011,k%2==0)
                if k%3==1:pilier(o,q)
        if k==MARCHES_FEU-OUVERTURE_FEU:
            a0=polaire(k,4.741,.0,True)
            b0=polaire(k,8.47,.0,True)
            grille(o,c,a0,b0,1.06,False)
            for j in range(9):pilier(o,a0.lerp(b0,j/8.),1.055,grand=j%4==0)
        # Sous le balcon, des consoles radiales assemblées à l'extrados.
        if not trou and k<52 and not k%4:
            g=radial(a)
            h=Y.cross(g)
            u=BALCON-Y*.711+g*10.67
            q=BALCON+g*4.704-Y*2.327
            o.poutre(q,u,.412,GRIS_BLEU,GRÈS,.414)
            o.poutre(u,u-g*6.151,.279,CRAIE,GRÈS,.537)
            for s in (-1,1):
                f=q.lerp(u,.774)+h*.218*s
                disque(o,f,h,.147,.072,OR,LAITON,10)
        q=polaire(k,10.641,.0,True)
        grille(o,c,q,polaire(k+1,10.641,.0,True),1.17,k%2==1)
        if k%4==0:pilier(o,q,1.17,grand=k%8==0)
        m0=polaire(k,10.898,-.124,True)
        m1=polaire(k+1,10.898,-.124,True)
        for z,h,ton,mat in [(.0,.198,COQUILLE,GRÈS),(.214,.224,VERT,CUIVRE),
                            (.382,.081,OR,LAITON),(.544,.215,COQUILLE,GRÈS)]:
            o.poutre(m0-Y*z,m1-Y*z,h,ton,mat,.197)
    for s in (-1,1):
        pilier(o,BALCON-X*(6.61+1.754*s),1.112)
    o.fut(BALCON-Y*.632,BALCON,3.126,3.126,CRAIE,GRÈS,48)
    c.fut(BALCON-Y*.634,BALCON,3.102,3.102,CRAIE,PLEIN,32)
    marqueterie(o,BALCON,2.973,.383,48,[LAPIS,JADE,CHAMPAGNE],VERT_FONCE,1)


def coiffe(o,p,r):
    """Cuivre rivé en douze quartiers de melon, de la gouttière au paratonnerre."""
    profil=[(3.819,.0),(3.816,.243),(3.464,.394),(3.159,.697),(3.057,1.411),
            (2.746,2.067),(1.942,2.869),(1.059,3.368),(.603,3.686),(.34,4.234)]
    for k in range(24):
        a,b=k*pi/12.,(k+1)*pi/12.
        u,v=radial(a),radial(b)
        for j in range(len(profil)-1):
            d,h=profil[j]
            e,y=profil[j+1]
            m=p+Y*h
            n=p+Y*y
            tonne=r.choice(CUIVRES) if j>=2 else CHAMPAGNE
            bande(o,m+u*d,n+u*e,n+v*e,m+v*d,tonne,CUIVRE)
            o.poutre(m+u*d,n+u*e,.113,OR if k%3==0 else VERT_FONCE,LAITON,.121)
            if j in (1,3,7):
                o.poutre(m+u*d,m+v*d,.133,OR,LAITON)
        if k%2==0:
            s=p+u*3.747+Y*.213
            o.poutre(s-u*.513,s+u*.631+Y*.312,.143,VERT_FONCE,CUIVRE)
            o.boule(s+u*.664+Y*.359,(.14,.198,.14),OR,LAITON,10,7)
    a=p+Y*4.181
    o.fut(a,a+Y*2.813,.239,.038,CHAMPAGNE,LAITON,10)
    o.boule(a+Y*.67,(.44,.514,.44),OR,LAITON,13,9)
    u=radial(-.121)
    drapeau(o,a+Y*2.283,u,u.cross(Y),2.971,1.04,"c86335",.301)


def lentille(o,t,p,u,v):
    """Anneaux en gradins autour d'un verre central bombé."""
    def cercle(k,w,h):
        a=tau*k/24.
        return p+v*h+(u*cos(a)+Y*sin(a))*w
    t.boule(p,(.348,.348,.347),"fff1ad",ÉMAIL,16,11)
    for k in range(24):
        for j in range(9):
            y=.301+j*.089
            c="c8e9de" if j%2==0 else "accabe"
            b=cercle(k,y,.101); d=cercle(k+1,y,.101)
            e=cercle(k,y+.088,.032); f=cercle(k+1,y+.088,.032)
            bande(t,b,e,f,d,c,ÉMAIL)
            bande(t,b,d,cercle(k+1,y,.019),cercle(k,y,.019),"ffdeb1",ÉMAIL)
    for n in (1.123,1.193):
        anneau(o,p+v*.083,u,Y,n,.034,OR,LAITON,36)
    for s in (-1,1):
        a=p+u*1.243*s
        o.poutre(a-Y*1.936,a+Y*1.936,.124,VERT_FONCE,CUIVRE)
        for z in (-1.,1.):
            o.poutre(a+Y*1.115*z,a-u*.611*s+Y*.944*z,.074,OR,LAITON)
    for y in (-1.837,1.837):
        t.face([p+u*1.21+Y*y,p-u*1.21+Y*y,p-u*1.15+Y*y*.621,p+u*1.15+Y*y*.621],
               "7ebbb1",ÉMAIL)


def optique(g,o,c,p,r,bronze,verre):
    """Optique rotative à six panneaux. La cage extérieure reste fixe."""
    for h,ray,l,teinte,mat in [(.156,3.28,.302,GRIS_BLEU,GRÈS),(.424,3.174,.182,COQUILLE,GRÈS),
              (.677,3.027,.387,VERT_FONCE,CUIVRE),(.884,3.162,.103,OR,LAITON),
              (1.031,3.222,.122,CRAIE,GRÈS),(1.124,2.793,.128,VERT_FONCE,CUIVRE),
              (1.234,2.65,.116,CHAMPAGNE,LAITON),(5.313,2.838,.231,VERT_FONCE,CUIVRE),
              (5.572,3.337,.281,COQUILLE,GRÈS),(5.731,3.627,.152,OR,LAITON)]:
        couronne(o,p+Y*h,ray,l,teinte,mat,48)
    c.fut(p,p+Y*5.733,CABINE_FEU,3.039,COQUILLE,PLEIN,36)
    g.eclairer(p+Y*3.308,"ffe194",10.716,3.621)
    for i in range(12):
        # Laisser le centre de la lentille dans l'axe du palier au 580.
        a=tau*(i+.411)/12.
        v=radial(a)
        u=Y.cross(v)
        q=p+v*3.066
        o.fut(q+Y*.352,q+Y*5.582,.128,.097,VERT_FONCE,CUIVRE,10)
        o.poutre(q+Y*4.611,q+v*.553+Y*5.781,.137,BRONZE,LAITON)
        for h in (.56,.917,1.22,4.956,5.291):
            disque(o,q+Y*h,Y,.166,.146,OR,LAITON,11)
        for j in (-1,1):
            q0=q+Y*4.822
            o.courbe([q0,q0+u*j*.181+Y*.322,q0+u*j*.747+Y*.411],.042,OR,LAITON,7)
    f=p+Y*3.229
    # Tôle engrenée et deux bandages de roulement.
    for j in range(42):
        v=radial(j*tau/42.)
        a=p+Y*1.341+v*2.679
        bronze.bloc(a,(.229,.136,.245),BRONZE,LAITON,equerre(Y.cross(v)))
    for i in range(6):
        v=radial(pi/3.*i)
        u=Y.cross(v)
        lentille(bronze,verre,f+v*2.171,u,v)
        for k in range(2):
            for j in (-1,1):
                y=j*(1.404+.261*k)
                q=f+v*2.212+Y*y
                bronze.poutre(q-u*1.278,q+u*1.278,.056,OR,LAITON)
        for j in (-1,1):
            q=f+v*2.174+Y*j*1.89
            bronze.poutre(q-u*1.264,q+u*1.264,.181,VERT_FONCE,CUIVRE,.204)
    verre.fut(p+Y*1.314,p+Y*5.172,1.856,1.856,"ffe570",ÉMAIL,36)
    coiffe(o,p+Y*5.841,r)


def cour(g,o,c,p,r):
    """Dalle gravée du compas. Le sentier est à 64 mm sous le dessus."""
    for objet in (o,c):objet.bloc(p-Y*.168,(48.,.336,32.64),CRAIE,BLOC)
    for i in range(-9,9):
        for j in range(-6,6):
            q=p+X*(i+.5)*(48./18.)+Z*(j+.5)*2.72
            o.bloc(q-Y*.041,(48./18.-.019,.096,2.704),r.choice(BLOCS),BLOC)
    # Trois filets guident la couronne vers son seuil.
    for ray,w,pal in [(9.316,.371,[CHAMPAGNE,VERT]),(9.702,.137,[GRIS_BLEU]),
                      (9.896,1.496,[COQUILLE,CRAIE]),(11.45,.31,[VERT,LAPIS])]:
        marqueterie(o,p+Y*.009,ray,w,56,pal,VERT_FONCE,2 if w>1. else 0)
    for j in range(16):
        a=j*pi/8.
        u,v=radial(a),radial(a+pi*.5)
        t=p+u*12.126+Y*.023
        for s in (-1,1):
            o.face([t-u*.241,t+v*s*.452,t+u*(2.332 if j%2==0 else .914)],
                   VERT_BLEU if s==1 else GRIS_BLEU,ÉMAIL)
        disque(o,t,Y,.229,.05,CHAMPAGNE,LAITON,10)
    for s in (-1,1):
        for t in (-1,1):
            a=p+X*s*22.911+Z*t*15.287
            o.bloc(a+Y*.481,(1.913,.976,1.917),GRIS_BLEU,GRÈS)
            c.bloc(a+Y*.481,(1.926,.982,1.928),GRIS_BLEU,PLEIN)
            colonne(o,a+Y*.961,3.271,.391,CRAIE)
            c.fut(a,a+Y*4.216,.433,.432,CRAIE,PLEIN,10)
            o.boule(a+Y*4.693,(.428,.622,.428),VERT,ÉMAIL,16,10)
            disque(o,a+Y*4.377,Y,.489,.088,OR,LAITON)
            drapeau(o,a+Y*4.063,X*s,Z*t,2.217,1.095,"b34e35",.237)
            for x in (11.476,15.486,19.354):
                a=p+X*x*s+Z*15.66*t
                o.bloc(a+Y*.332,(3.86,.728,1.094),GRIS_BLEU,GRÈS)
                c.bloc(a+Y*.367,(3.861,.733,1.104),GRIS_BLEU,PLEIN)
                o.bloc(a+Y*.686,(3.932,.161,1.267),COQUILLE,GRÈS)
                ramee(g,a+Z*t*.462+Y*.653,.0 if t>0 else pi,r,(int(x)+t)%5,1.182,.493)
                for k in range(4):couleur(g,a+X*(k-1.5)*.907+Y*.721,r.random()*tau,r,.89,k%3)
            arbre(g,c,p+X*19.714*s+Z*10.367*t,r.random()*tau,1.938,3)
            for k in range(5):poterie(g,c,p+X*(17.21+k*1.243)*s+Z*12.971*t,
                                      r.random()*tau,r,r.uniform(.81,1.462))


def fanalier(sortie):
    g=Fabrique("Fanal004","rovia",sortie)
    for cle,nom,fonction in [("cour_fanal","RoseDesVents",cour),("vis_fanal","TourDesVents",None)]:
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        if fonction:
            fonction(g,o,c,CENTRE,g.r)
            g.ajouter(cle,o,c)
        else:
            escalier(g,o,c,g.r)
            sous_balcon(o,c,g.r)
            bronze=g.lot(cle,"CageDuFeu")
            verre=g.lot(cle,"VerresDuFeu")
            optique(g,o,c,BALCON,g.r,bronze,verre)
            g.ajouter(cle,o,c,bronze,verre)
    g.finir(fanal(.0,.0,56.12),98.)
