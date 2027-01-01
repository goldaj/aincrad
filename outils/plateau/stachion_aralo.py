"""Le bourg du deuxième secteur. Dessin local et voies du 006-v1.

Les 32 empreintes d'Aralo gouvernent les orientations, les arbres et les
passages. Les tours à vent, la citerne couverte, les échoppes, la récolte
et les deux buttes sont des propositions de paysage et d'artisanat.
"""
import csv
from math import cos, sin, tau, pi, radians
from random import Random
import json

from fabrique_blender import (
    Fabrique, point as p, X,Y,Z, ROOT, radial, equerre, pale, disque, anneau,
    cintre, cable, lanterne, melange, PLEIN, BOIS, FER, LAITON, ÉTOFFE,
    GRÈS, ÉMAIL, TERRE, VITRE, LAMPE, CHAUX, BLOC, CUIVRE, ROC,
)
from aride_blender import BANQUE as CACTUS, fabriquer, planter
from stachion_rues import modele, socle, cadre, lumignon, etal, enseigne
from karluin_rue import pot, banne
from stachion_auberge import relief, meuble, tasse, registre
from gradins_blender import gradins, balustrade
from quais_blender import garde
from relief_jeu import Relief


DONNEES=ROOT/"docs/cartes/006-v1/donnees"
C=p(-1460.,15.,-2670.)
BASE="aralo_maisons"
FIN="aralo_metiers"
MIEL,NOIX,ARGILE,SABLE,LIN="c59057","69432f","aa5536","d5a174","ffe2a9"
NUIT,OR,VERT,CORAIL,SAFRAN="283c4a","ecb557","287268","ac4838","f1a339"
TEINTES=("c47849","9d4e34","d29665","b86e4c","cf9d6c","e8c38b","eac097")
GLACIS=("237174","375877","be492e","ce7728","387666","9e364a","5d6381")


def parcelles():
    with (DONNEES/"implantations.csv").open(encoding="utf-8-sig",newline="") as f:
        for ligne in csv.DictReader(f,strict=True):
            x,z,l,e,a=[float(ligne[k]) for k in ("x_est_m","y_sud_m","largeur_m","profondeur_m","angle_horaire_deg")]
            q=p(x,C.y,z)
            if (q-C).length<=108.:
                yield ligne["type"],q,radians(a),l,e


class Atelier:
    def __init__(self,g,nom):
        self.g,self.nom=g,nom
        self.o=modele(g,BASE,nom,"Aralo · murs et couvertures")
        self.d=modele(g,FIN,nom+"Fin","Aralo · bois, céramique et tentures")
        self.c=g.contact(BASE,nom)

    def __iter__(self):
        return iter((self.o,self.d,self.c))

    def finir(self):
        self.g.ajouter(BASE,self.o,self.c)
        self.g.ajouter(FIN,self.d)
        return self

    def poser(self,q,a,e=1.,detail=86):
        self.g.pose(BASE,self.nom,q,a,e)
        self.g.pose(FIN,self.nom+"Fin",q,a,e,detail)


def macaron(o,q,u,r,ton):
    v=u.cross(Y)
    disque(o,q,v,r,.086,ton,ÉMAIL,12)
    anneau(o,q+v*.046,u,Y,r*.911,r*.076,OR,LAITON,18)
    for k in range(9):
        a=tau*k/9
        w=Y*cos(a)+u*sin(a)
        o.fut(q+v*.053+w*r*.217,q+v*.053+w*r*.702,r*.126,r*.046,LIN,ÉMAIL,5)


def fenetre(o,d,q,u,couleur,k):
    v=u.cross(Y)
    b=q+v*.058
    e=equerre(u)
    teinte="e7ae56" if k%4==0 else "44544e"
    o.bloc(b,(1.243,1.497,.146),NUIT,BOIS,e)
    pale(o,b+v*.081,u,Y,1.173,1.401,teinte,LAMPE if k%4==0 else VITRE)
    cadre(d,b+v*.123,u,1.196,1.521,couleur,BOIS,.086,.129)
    for y in (-.806,.782):
        o.bloc(b+Y*y,(1.582,.156,.327),LIN,GRÈS,e)
    for s in (-1,1):
        a=b+u*s*.849
        d.bloc(a,(.387,1.391,.109),couleur,BOIS,e)
        for t in (-1,1):
            d.bloc(a+Y*.431*t+v*.079,(.403,.064,.067),OR,LAITON,e)
        d.bloc(b+u*s*.194+v*.09,(.049,1.39,.069),NOIX,BOIS,e)
    d.bloc(b+v*.096+Y*.073,(1.166,.061,.084),NOIX,BOIS,e)
    if k%3==0:
        cintre(d,b+Y*.776,u,v,.597,.361,.123,.192,couleur,GRÈS,9)


def terrasse(o,d,c,q,u,l,e,teinte,haut):
    v=u.cross(Y)
    relief(o,q,(l+.45,.247,e+.45),LIN,GRÈS,u,.057)
    for s in (-1,1):
        relief(o,q+v*s*(e*.5)+Y*.301,(l+.14,.566,.293),teinte,CHAUX,u)
        relief(o,q+v*s*(e*.5)+Y*.586,(l+.19,.096,.419),LIN,GRÈS,u)
        relief(o,q+u*s*(l*.5)+Y*.315,(.285,.626,e-.18),teinte,CHAUX,u)
        n=max(3,round(l/1.26))
        for j in range(n):
            t=q+u*l*((j+.5)/n-.5)+v*s*(e*.5)-Y*.262
            o.poutre(t-v*.42,t+v*.42,.159,NOIX)
            d.bloc(t+v*s*.447,(.123,.122,.069),MIEL,BOIS,equerre(u))
        if haut:
            for a in (-1,1):
                t=q+u*s*(l*.5-.129)+v*a*(e*.5-.135)+Y*.527
                relief(o,t,(.518,1.041,.51),teinte,CHAUX,u,.061)
                relief(o,t+Y*.512,(.62,.189,.65),LIN,GRÈS,u,.037)
    c.bloc(q,(l+.45,.247,e+.45),teinte,PLEIN,equerre(u))


def maison(g,k):
    lot=Atelier(g,"TerresAralo"+str(k))
    o,d,c=lot
    r=Random(6200+k)
    ton,vernis=TEINTES[k],GLACIS[k]
    # Les retraits encadrent une cour, une entrée fraîche ou une boutique.
    h=3.48+.274*(k%3)
    largeur=11.94
    socle(o,c,p(0.,(h-.182)*.5,-.211),(largeur,h+.182,8.314),ton,CHAUX)
    for y,l,e,teinte in ((.202,.543,.118,ARGILE),(.547,.116,.147,LIN),(h-.35,.152,.106,vernis)):
        for s in (-1,1):
            o.bloc(p(0.,y,-.211+s*4.169),(11.997,l,e),teinte,BLOC)
            o.bloc(p(s*5.976,y,-.211),(e,l,8.319),teinte,GRÈS)
    for s in (-1,1):
        for m in (-1,1):
            relief(o,p(s*5.862,h*.489,-.211+m*4.045),(.408,h+.083,.452),melange(ton,1.148),CHAUX)
            if k%2==0:
                fenetre(o,d,p(s*5.967,1.878,-.216+m*2.013),-Z*s,vernis,k+m)
        if k%2:
            fenetre(o,d,p(s*5.967,1.887,-.211),-Z*s,vernis,k+1)
        fenetre(o,d,p(s*3.061,1.941,-4.371),-X,vernis,k+s)
        fenetre(o,d,p(s*4.186,1.833,3.951),X,vernis,k-s)
    q=p(.0,1.211,3.943)
    relief(o,q,(2.291,2.486,.233),NOIX,BOIS)
    for i in range(-4,5):
        d.bloc(q+X*(i*.219)+Z*.146,(.21,2.368,.092),melange(vernis,r.uniform(.81,1.16)),BOIS)
    for s in (-1,1):
        relief(o,q+X*1.204*s,(.229,2.659,.534),SABLE,GRÈS)
        for b in (-1,1):
            d.bloc(q+X*.492*s+Z*.221+Y*b*.681,(.844,.092,.057),NOIX,BOIS)
        anneau(d,q+X*.181*s+Z*.248,X,Y,.083,.012,OR,LAITON,10)
    cintre(o,q+Y*1.249,X,Z,1.063,.481,.227,.427,LIN,GRÈS,11,claveaux=True)
    lumignon(d,q+Y*.63+X*1.74,X,"ffcb73")
    if k%2==1:
        banne(o,p(0.,h-.19,4.01),X,6.03,1.368,.626,vernis,9)
    else:
        for j in range(-2,3):
            t=p(j*1.411,h-.427,4.01)
            o.poutre(t,t+Z*1.228,.172,NOIX)
        pale(o,p(.0,h-.326,4.51),X,-Z,6.612,1.37,vernis,ÉTOFFE)
        for j in range(-2,3):
            relief(d,p(j*1.316,h-.408,5.226),(1.274,.272,.052),LIN if j%2 else vernis,ÉTOFFE)
    for s in (-1,1):
        pot(d,p(s*2.67,0.,4.487),.272,.741,ARGILE,True)
        if (k+s)%3:
            banc=p(s*4.275,0.,4.437)
            meuble(o,c,banc,X,1.856,.46,.566,MIEL)
            relief(d,banc+Y*.544,(1.746,.143,.526),vernis,ÉTOFFE,X,.046)
            for x in (-.624,.624):
                relief(d,banc+X*x+Y*.623,(.056,.023,.524),LIN,ÉTOFFE)
        for i in range(4):
            q=p(s*6.089,.329,(i-1.5)*1.571)
            relief(o,q,(.307,.666,1.547),melange(ARGILE,1.+.037*i),BLOC)
    for i in range(7):
        a=p(-4.083+1.344*i,1.211,-4.531)
        if i not in (1,5):
            relief(o,a,(.247,2.528,.329),melange(ton,1.073),CHAUX)
            relief(o,a+Y*1.299,(.411,.172,.434),LIN,GRÈS)
    terrasse(o,d,c,p(0.,h,-.211),X,largeur,8.302,ton,True)
    if k in (0,1,3,5,6):
        x=(1 if k%2 else -1)*(1.763-.153*k)
        w=5.144+.528*k
        q=p(x,h,-1.03)
        socle(o,c,q+Y*1.429,(w,2.921,5.329),melange(ton,1.081),CHAUX)
        for s in (-1,1):
            fenetre(o,d,q+Y*1.498+Z*2.678+X*s*(w*.242),X,vernis,k+s)
            fenetre(o,d,q+Y*1.517-Z*2.673+X*s*(w*.242),-X,vernis,k+2*s)
        terrasse(o,d,c,q+Y*2.959,X,w,5.331,ton,False)
        if k in (1,5):
            banne(o,q+Y*2.587+Z*2.701,X,w+.438,1.648,.431,vernis,7)
    if k in (0,2,4,5):
        q=p((1 if k in (0,2,4) else -1)*4.76,h,-2.14)
        taille=3.826 if k>2 else 4.898
        socle(o,c,q+Y*taille/2,(1.914,taille,1.902),melange(ton,.927),CHAUX)
        for j in range(4):
            u=radial(j*pi*.5)
            v=u.cross(Y)
            t=q+v*.97+Y*(taille-.989)
            o.bloc(t,(1.379,1.372,.095),NUIT,BOIS,equerre(u))
            for s in (-1,0,1):
                relief(o,t+u*.415*s+v*.099,(.126,1.387,.224),SABLE,GRÈS,u)
        relief(o,q+Y*taille,(2.387,.332,2.394),LIN,GRÈS)
        relief(d,q+Y*(taille+.204),(2.18,.117,2.182),vernis,BOIS)
    if k in (1,3,5):
        enseigne(d,p(-2.87,2.83,4.03),k,vernis)
    return lot.finir()


def echoppe(g,k):
    lot=Atelier(g,("TeinturieAralo","FoursAralo")[k])
    o,d,c=lot
    ton=TEINTES[1+2*k]
    couleur=(VERT,NUIT)[k]
    socle(o,c,Y*(-.062),(12.,.184,9.17),SABLE,GRÈS)
    for s in (-1,1):
        # Deux portails opposés et une nef libre de mobilier.
        socle(o,c,p(s*5.91,2.184,.0),(.359,4.417,9.16),ton,CHAUX)
        for t in (-1,1):
            q=p(s*3.764,2.17,t*4.346)
            socle(o,c,q,(4.368,4.342,.441),ton,CHAUX)
            for i in (-1,1):
                relief(o,q+X*1.912*i,(.396,4.416,.643),LIN,GRÈS)
            fenetre(o,d,q+Z*.224*t,X*t,couleur,k+1)
            macaron(d,q+Y*1.39+Z*.26*t,X*t,.286,couleur)
        q=p(0.,2.74,s*4.342)
        cintre(o,q,X,Z,1.614,1.061,.446,.72,LIN,GRÈS,15,claveaux=True,cle=.16)
        cintre(c,q,X,Z,1.614,1.061,.446,.72,LIN,GRÈS,8)
        cintre(d,q,X,Z,1.61,1.054,.102,.794,couleur,CUIVRE,15)
        lumignon(d,q+X*2.166*s+Z*.322*s,X*s,"ffca73")
        for t in (-1,1):
            o.poutre(p(1.622*t,2.74,4.34*s),p(.961*t,4.228,4.34*s),.369,ton,CHAUX,.374)
        banne(o,p(0.,4.211,s*4.422),X*s,5.51,1.18,.489,couleur,7)
        q=p(4.027*s,.031,-2.613)
        etal(o,d,c,q,4 if k else 6,couleur)
        for j in range(3):
            pot(d,p((2.683+j*.994)*s,.032,2.676),.396,.736+.302*j,ton if j!=1 else couleur,True)
        q=p(s*4.718,.032,.279)
        if k:
            # Foyers coiffés de terre cuite et de cendre.
            c.fut(q,q+Y*1.99,.87,.689,ton,PLEIN,10)
            o.fut(q,q+Y*1.29,.938,.906,ton,TERRE,14)
            o.fut(q+Y*1.291,q+Y*1.984,.904,.431,ARGILE,TERRE,14)
            o.fut(q+Y*1.98,q+Y*4.29,.327,.256,"81492c",BLOC,10)
            t=q-X*s*.917+Y*.744
            disque(o,t,X,.339,.123,NOIX,TERRE,12)
            disque(d,t-X*s*.078,X,.241,.052,"ff934b",LAMPE,10)
            anneau(d,t-X*s*.086,Z,Y,.414,.061,SABLE,GRÈS,14)
        else:
            # Métier dressé, nappe rayée de fils de lin et d'indigo.
            socle(o,c,q+Y*1.136,(.242,2.236,2.582),MIEL,BOIS)
            for j in range(21):
                t=q-X*s*.146+Z*((j-10)*.116)
                o.poutre(t+Y*.144,t+Y*2.12,.116,(VERT,LIN,NUIT,LIN,VERT,CORAIL)[j%6],ÉTOFFE)
            for j in (-1,1):
                o.poutre(q-X*s*.215+Z*1.272*j,q-X*s*.215+Z*1.272*j+Y*2.67,.126,NOIX)
                o.fut(q+Y*(1.138+j*1.011)-Z*1.46-X*s*.232,
                      q+Y*(1.138+j*1.011)+Z*1.46-X*s*.232,.114,.114,NOIX,BOIS,9)
            cable(d,q+Y*2.476+Z*1.284,q+Y*2.476-Z*1.284,.127)
    for j in range(-2,3):
        q=p(.0,4.119,j*1.988)
        o.poutre(q-X*6.38,q+X*6.38,.231,NOIX)
    for i in (-1,1):
        t=p(0.,3.341,i*2.023)
        d.fut(t+Y*.338,t+Y*.741,.021,.022,NOIX,FER,6)
        lanterne(d,t,X,1.292,"ffdb83")
    terrasse(o,d,c,Y*4.367,X,11.971,9.077,ton,True)
    for s in (-1,1):
        q=p(4.218*s,4.518,0.)
        o.fut(q,q+Y*.952,.686,.527,ton,CHAUX,9)
        disque(o,q+Y*.977,Y,.671,.181,LIN,GRÈS,9)
        disque(d,q+Y*1.063,Y,.444,.081,NUIT,BLOC,9)
    return lot.finir()


def grenier(g):
    lot=Atelier(g,"SiloDuVent")
    o,d,c=lot
    socle(o,c,Y*1.701+Z*.954,(10.342,3.396,8.29),TEINTES[2],BLOC)
    for t in (-1,1):
        for i in range(-2,3):
            q=p(2.404*i,1.728,.917+t*4.126)
            relief(o,q,(.26,3.452,.489),LIN,GRÈS)
            if t==1 and i<2:
                cadre(o,q+X*1.214+Z*.227,X,1.81,2.564,NOIX,BOIS,.122,.152)
                for k in range(11):
                    d.bloc(q+X*(.464+k*.149)+Z*.146,(.136,2.436,.154),MIEL,BOIS)
                macaron(d,q+X*1.202+Z*.276,X,.247,VERT)
    socle(o,c,p(0.,3.481,1.),(10.633,.203,8.523),LIN,GRÈS)
    arrivee=3.5825
    trajet=gradins(o,c,[p(-5.291,0.,-4.137),p(4.112,arrivee,-4.137)],1.741,
                    teinte=SABLE,socle=ARGILE,nez=LIN,bas=-.132,bord=.089)
    for s in (-1,1):
        balustrade(o,c,trajet,s*.817,pierre=LIN,metal=OR,main=VERT,rythme=2.49)
    socle(o,c,p(4.894,3.481,-4.137),(1.564,.203,1.754),SABLE,GRÈS)
    for a,b in (((4.1,-5.052),(5.62,-5.052)),((5.64,-4.986),(5.64,-3.247)),
                ((-5.144,-3.083),(-5.144,5.104)),((-5.,5.114),(5.,5.114)),
                ((5.156,5.02),(5.156,-2.984))):
        garde(o,c,p(a[0],arrivee,a[1]),p(b[0],arrivee,b[1]),NOIX,SABLE,OR)
    for i,(x,z) in enumerate(((-2.817,-.983),(-2.416,2.714),(.703,1.264))):
        q=p(x,arrivee,z)
        h=3.182+.58*i
        c.fut(q,q+Y*h,1.382,1.044,ARGILE,PLEIN,12)
        for t,w in ((.0,1.26),(.312,1.358),(.856,1.212),(.96,1.021)):
            t1=t+.048
            o.fut(q+Y*h*t,q+Y*h*t1,w,w,LIN,GRÈS,12)
        o.fut(q,q+Y*.366*h,1.259,1.383,TEINTES[3+i],TERRE,12)
        o.fut(q+Y*.366*h,q+Y*h,1.382,1.044,TEINTES[3+i],TERRE,12)
        o.fut(q+Y*h,q+Y*(h+.869),1.349,.214,MIEL,TERRE,12)
        o.fut(q+Y*(h+.853),q+Y*(h+1.462),.217,.041,VERT,CUIVRE,8)
        for j in range(8):
            w=radial(j*pi*.25)
            t=q+w*1.148+Y*(h*.749)
            o.bloc(t,(.246,.581,.31),NUIT,BOIS,equerre(Y.cross(w)))
    return lot.finir()


def kiosque(g):
    lot=Atelier(g,"HorlogeDEau")
    o,d,c=lot
    socle(o,c,Y*(-.062),(9.592,.199,9.592),SABLE,GRÈS)
    for s in (-1,1):
        for t in (-1,1):
            q=p(s*4.183,.0,t*4.183)
            socle(o,c,q+Y*1.83,(.483,3.718,.483),NOIX,BOIS)
            for y,e,col in ((.287,.567,LIN),(.697,.227,VERT),(3.36,.255,OR)):
                relief(o,q+Y*y,(.661,e,.661),col,GRÈS)
            for u in (-X*s,-Z*t):
                o.poutre(q+Y*2.51,q+Y*3.593+u*1.09,.179,NOIX)
        for u in (X,Z):
            q=u*s*4.187+Y*3.636
            v=u.cross(Y)
            o.poutre(q-v*4.76,q+v*4.76,.321,NOIX)
            for j in range(8):
                t=q+v*(j-3.5)*1.04
                pale(d,t-Y*.196,v,Y,.982,.46,VERT if j%2 else LIN,ÉTOFFE)
            for j in (-1,1):
                lanterne(d,q+v*j*2.626-Y*.574,v,1.176,"ffbc69")
        q=p(3.28*s,.032,.0)
        c.fut(q,q+Y*.891,.716,.804,SABLE,PLEIN,12)
        disque(o,q+Y*.356,Y,.468,.643,LIN,GRÈS,12)
        o.fut(q+Y*.422,q+Y*.916,.351,.891,VERT,ÉMAIL,16)
        anneau(d,q+Y*.931,X,Z,.887,.061,OR,LAITON,18)
        disque(d,q+Y*.919,Y,.819,.033,"498e9b",ÉMAIL,18)
        t=q+X*.42*s
        o.fut(t+Y*.917,t+Y*2.89,.1,.097,OR,LAITON,9)
        for j in range(9):
            b=t+Y*(1.091+j*.201)
            o.poutre(b,b-X*s*(.265 if j%3 else .461),.033,LIN,GRÈS)
        pot(o,q+X*.267*s+Y*2.73,.42,.677,CORAIL,True)
        d.fut(q+Y*2.844-X*.14*s,q+Y*.931-X*.14*s,.023,.013,"8adaef",ÉMAIL,6)
    for j in range(24):
        u,v=radial(j*tau/24),radial((j+1)*tau/24)
        a,b=[w*(4.97/max(abs(w.x),abs(w.z)))+Y*3.831 for w in (u,v)]
        t=Y*6.166
        o.face([a,b,t],"eeae53" if (j//3)%2 else CORAIL,ÉTOFFE)
        o.poutre(a,t,.081,NOIX)
    disque(o,Y*6.153,Y,.196,.156,OR,LAITON,9)
    o.boule(Y*6.524,(.247,.404,.247),VERT,ÉMAIL,9,5)
    return lot.finir()


def citerne(g):
    """Le puits du dessin coïncide avec trois voies. Une grille de cuivre
    au nu des pavés et une poulie aérienne préservent leurs axes communs.
    """
    cle="aralo_puits"
    o=g.lot(cle,"PuitsAralo")
    d=g.lot(cle,"ProchePuitsAralo")
    c=g.contact(cle,"PuitsAralo")
    centre=C+Y*.036
    disque(o,centre-Y*.021,Y,1.494,.051,SABLE,GRÈS,24)
    disque(o,centre+Y*.007,Y,1.226,.016,"213e4b",ÉMAIL,24)
    c.fut(centre-Y*.108,centre+Y*.038,1.49,1.49,SABLE,PLEIN,24)
    for rayon in (.225,.668,1.229,1.436):
        anneau(o,centre+Y*.023,X,Z,rayon,.026,OR,LAITON,36)
    for j in range(36):
        u=radial(tau*j/36)
        o.poutre(centre+u*.19+Y*.026,centre+u*1.224+Y*.026,.046,NOIX if j%2 else OR,FER)
    disque(d,centre+Y*.029,Y,.214,.042,VERT,ÉMAIL,18)
    # Six panneaux suspendus sont ourlés séparément. L'oculus éclaire
    # la grille et donne au treuil une silhouette de roue de métier.
    anneau(o,C+Y*7.37,X,Z,2.104,.154,NOIX,BOIS,36)
    anneau(d,C+Y*7.26,X,Z,2.103,.064,OR,LAITON,36)
    piliers=[]
    angles=(-14,47,100,182,239,282)
    for i,angle in enumerate(angles):
        u=radial(radians(angle))
        v=u.cross(Y)
        q=C+u*(13.94 if i==4 else 11.57+.586*(i%3))
        haut=5.81+.88*(i%2)
        piliers.append((u,q,q+Y*haut))
        c.fut(q-Y*.27,q+Y*(haut+.369),.547,.289,SABLE,PLEIN,10)
        o.fut(q-Y*.27,q+Y*.727,.618,.495,ARGILE,GRÈS,10)
        o.fut(q+Y*.677,q+Y*(haut+.481),.337,.199,NOIX,BOIS,10)
        for y,h,rayon,col in ((.73,.39,.518,LIN),(1.092,.27,.39,VERT),(haut-.167,.36,.484,LIN),
                             (haut+.41,.338,.317,VERT),(haut+.66,.152,.213,OR)):
            disque(o,q+Y*y,Y,rayon,h,col,GRÈS,10)
        l=q-u*.818+Y*3.44
        o.poutre(q+Y*3.929,l+Y*.485,.133,NOIX)
        d.poutre(q+Y*3.419,l+Y*.437,.079,OR,LAITON)
        lanterne(d,l,v,1.42,"ffd28c")
        g.eclairer(l,"ffd28c",6.154,1.768)
        if i!=4:
            for t in (-1,1):
                pot(d,q+v*t*.782,.308,.693,VERT if t<0 else CORAIL,True)
    for j,((u,a,debut),(v,b,fin)) in enumerate(zip(piliers,piliers[1:]+piliers[:1])):
        cable(o,debut,C+u*2.11+Y*7.4,.74,.068,NOIX,9)
        def voile(x,y):
            w=(u*(1.-x)+v*x).normalized()
            ancrage=C+w*2.117+Y*7.417
            q=ancrage.lerp(debut.lerp(fin,x),y)
            return q-Y*(.735*4*y*(1.-y)+.42*sin(pi*x)*y)-w*(.473*sin(pi*x)*y)
        for i in range(11):
            a0=i/11.
            a1=(i+1)/11.
            ton=(VERT,LIN,CORAIL,LIN,VERT,SAFRAN)[j] if i not in (1,9) else OR
            for k in range(7):
                points=[voile(x,y) for x,y in ((a0,k/7),(a0,(k+1)/7),(a1,(k+1)/7),(a1,k/7))]
                o.face(points,ton,ÉTOFFE)
            p0,p1=voile(a0,1.),voile(a1,1.)
            d.face([p0,p1,(p0+p1)*.5-Y*.422],LIN if j%2==0 else CORAIL,ÉTOFFE)
            d.poutre(p0,p1,.04,OR,LAITON)
        if j in (0,2,4):
            q=voile(.5,1.)-Y*.673
            d.fut(q+Y*.044,q+Y*.687,.02,.02,OR,LAITON,6)
            d.fut(q-Y*.295,q,.219,.087,OR,LAITON,9)
    o.poutre(C+Y*7.279-X*2.322,C+Y*7.279+X*2.322,.243,NOIX)
    q=C+Y*6.363
    anneau(o,q,X,Y,.782,.111,OR,LAITON,24)
    disque(o,q,Z,.177,.849,VERT,CUIVRE,9)
    for i in range(9):
        u=X*cos(i*tau/9)+Y*sin(i*tau/9)
        d.poutre(q+u*.174,q+u*.732,.066,NOIX)
    for s in (-1,1):
        d.poutre(q+Z*s*.293,q+Z*s*.293+Y*.834,.078,NUIT,FER)
    d.fut(q+X*.763,C+X*.763+Y*4.582,.037,.039,MIEL,BOIS,6)
    anneau(d,C+X*.763+Y*4.272,X,Y,.33,.033,NUIT,FER,16)
    o.fut(C+X*.763+Y*3.745,C+X*.763+Y*4.271,.244,.367,ARGILE,TERRE,12)
    disque(d,C+X*.763+Y*4.278,Y,.314,.016,NUIT,FER,12)
    g.ajouter(cle,o,d,c)


def niveau(sol,x,z):
    return p(x,sol.hauteur(x,z),z)


def routes(g,plan,sol):
    cle="aralo_sentiers"
    o=g.lot(cle,"CheminsAralo")
    d=g.lot(cle,"ProcheGaletsAralo")
    r=Random(6257)
    axes=[]
    lignes=[(k,plan["rues"][k]) for k in range(56,61)]+[(k,plan["voies"][k]) for k in (2,11)]
    for k,ligne in lignes:
        l=ligne["largeur"]*.5
        pts=[p(x,C.y,z) for x,z in ligne["trace"] if (x-C.x)**2+(z-C.z)**2<=177.**2]
        for a,b in zip(pts,pts[1:]):
            axe=(b-a).normalized()
            longueur=(b-a).length
            axes.append((a,axe,longueur,l))
            # Les bordures sont interrompues à l'anneau du puits.
            for s in (-1,1):
                e=axe.cross(Y)*s
                n=max(1,round(longueur/(2.171 if k<50 else 1.393)))
                for j in range(n):
                    q=a.lerp(b,(j+.5)/n)+e*(l+.098)
                    if (q-C).length<7.09 or r.random()<.282:
                        continue
                    q=niveau(sol,q.x,q.z)
                    if (q-C).length>110.:
                        t=q+e*.417
                        q=niveau(sol,t.x,t.z)
                        d.boule(q-Y*.06,(.32,.186,.21),r.choice(TEINTES),ROC,6,3)
                    else:
                        ton=r.choice(("c5956a","bd885e","d6a47b","bb845d"))
                        # Agrafes de pierre irrégulières et joints de sable aux carrefours.
                        ep=r.uniform(.114,.23)
                        d.taille_douce(q-Y*.041+e*r.uniform(-.041,.037),
                                      (r.uniform(.52,.94)*longueur/n,.136,ep),ton,BLOC,
                                      equerre(axe),0,.031)
        if k not in (2,11):
            continue
        for j,q in enumerate(pts):
            dist=(q-C).length
            if dist<27. or j%3:
                continue
            t=(pts[min(len(pts)-1,j+1)]-pts[max(0,j-1)]).normalized()
            for s in (-1,1):
                b=q+t.cross(Y)*s*(l+.576)
                if dist<102.:
                    continue
                q0=niveau(sol,b.x,b.z)
                o.fut(q0-Y*.434,q0+Y*.733,.312,.238,SABLE,BLOC,8)
                disque(d,q0+Y*.596,Y,.274,.143,VERT if k==2 else CORAIL,ÉMAIL,8)
                disque(d,q0+Y*.758,Y,.268,.086,LIN,GRÈS,8)
    # Dalles irrégulières du dernier anneau à l'horloge d'eau.
    u=radial(radians(49.83))
    v=u.cross(Y)
    axes.append((C+u*64.,u,23.3,1.41))
    for j in range(23):
        q=C+u*(64.7+j*1.013)+v*(.34*sin(j*.247))
        e=r.uniform(-.488,.279)
        for a,b in ((-1.153,e-.021),(e+.019,1.153)):
            t=q+v*((a+b)/2)-Y*.079
            d.taille_douce(t,(r.uniform(.81,.985),.222,b-a),r.choice((*TEINTES[4:],SABLE)),GRÈS,equerre(u),2,.039)
    # La roue de la place reste au ras des pieds. Les rayons sont décalés
    # de quelques millimètres pour leur raccord avec la texture du relief.
    for i in range(108):
        u,v=radial(tau*i/108),radial(tau*(i+1)/108)
        for t,w,ton in ((1.514,1.103,SABLE),(2.631,.114,VERT),(2.756,1.46,TEINTES[4]),
                        (4.237,.271,CORAIL if i%3==0 else LIN),(4.532,.571,SABLE)):
            q=C+Y*.024
            o.face([q+u*t,q+v*t,q+v*(t+w),q+u*(t+w)],melange(ton,1.+.069*cos(i*2.18)),GRÈS)
    for i in range(9):
        u=radial(i*tau/9)
        q=C+u*3.48+Y*.034
        disque(d,q,Y,.482,.017,VERT,ÉMAIL,9)
        anneau(d,q+Y*.013,X,Z,.371,.021,OR,LAITON,18)
    g.ajouter(cle,o,d)
    return axes


def lisiere(g,sol,lots,axes,sites):
    r=Random(627)
    def libre(p0,rayon):
        if (p0-C).length<19. or any((p0-a).length<7.36+rayon for a in sites):
            return False
        for q,u,l,e in axes:
            d=p0-q
            if (d-u*max(0.,min(l,d.dot(u)))).length<e+rayon+.42:
                return False
        for typ,q,a,l,e in lots:
            u=radial(a)
            x=abs((p0-q).dot(u))
            z=abs((p0-q).dot(u.cross(Y)))
            if x<l*.5+rayon+1.24 and z<e*.5+rayon+1.24:
                return False
            if x<1.764+rayon and z<e*.5+rayon+5.23:
                return False
        return True
    prises=[]
    for i in range(462):
        q=C+radial(r.uniform(0.,tau))*r.uniform(23.6,109.55)
        if not libre(q,1.75) or any((q-a).length<5.38 for a in prises):
            continue
        prises.append(q)
        if len(prises)>49:
            break
        if i%3:
            planter(g,"Cierge"+str((i//2)%3),q,i*.761,r.uniform(.81,1.164),i%5==1)
        else:
            planter(g,"Raquette"+str((i//3)%2),q,i*.137,r.uniform(.85,1.233))
        for j in range(8):
            b=q+radial(i*2.4+j*2.32)*r.uniform(.56,2.77)
            if libre(b,.84):
                nom=("Aloes","Tresse","Joubarbe")[j%3]+str(r.randrange(3))
                planter(g,nom,b,r.uniform(-pi,pi),r.uniform(.694,1.247))
    # Les deux voies sortent du plateau aplani. Relire le relief à chaque
    # pose de l'accotement, en réservant la végétation régionale au paysage.
    for q,u,l,e in axes:
        if e<3. or (q-C).length<111.:
            continue
        for s in (-1,1):
            t=q+u*(.5*l)+u.cross(Y)*(s*r.uniform(4.5,6.6))
            t=niveau(sol,t.x,t.z)
            planter(g,"Aloes"+str(r.randrange(3)),t,r.uniform(0.,tau),r.uniform(.7,1.19))


def butte(g,sol,j,x,z,rx,rz,h):
    """Nappes de grès, ressauts et fragments de corniche à pied de pente."""
    cle=("aralo_butte_ocre","aralo_butte_rouge")[j]
    o=g.lot(cle,"MesaAralo"+str(j))
    c=g.contact(cle,"MesaAralo"+str(j))
    r=Random(6126+j)
    q=C+p(x,0.,z)
    n=21
    profil=[(cos(a*tau/n)*rx*r.uniform(.913,1.076),sin(a*tau/n)*rz*r.uniform(.889,1.074),
             r.uniform(-.661,.574)) for a in range(n)]
    strates=((-5.,1.02,"965837"),(.21*h,1.,"a45733"),(.34*h,.831,"c87643"),
             (.42*h,.802,"c28b56"),(.546*h,.69,"98492d"),(.61*h,.727,"e0a163"),
             (.652*h,.682,"a56846"),(.749*h,.66,"af5939"),(.853*h,.573,"9b523a"),
             (.887*h,.552,"d5834b"),(.917*h,.611,"b25430"),(.954*h,.581,"d68753"),
             (h,.534,"edb775"))
    precedent=None
    for i,(y,l,ton) in enumerate(strates):
        points=[q+p(u*l+sin(.566*i)*1.049,y+variation,v*l+cos(.347*i)*.628)
                for u,v,variation in profil]
        if precedent:
            for k in range(n):
                pts=[precedent[k-1],points[k-1],points[k],precedent[k]]
                o.face(pts,melange(ton,.943+.102*cos(k*2.4)),ROC)
                c.face(pts,ton)
        precedent=points
    for k in range(n):
        pts=[points[k-1],q+Y*h,points[k]]
        o.face(pts,"d5955e",ROC)
        c.face(pts,SABLE)
    for i in range(n):
        u,v,_=profil[i]
        e=(X*u+Z*v).normalized()
        r0=r.uniform(2.04,5.586)
        base=q+X*u*.883+Z*v*.883
        py=r.uniform(.31,.8)*h
        for f,coef in ((0.,1.),(.814,.706),(1.312,.391)):
            a=base+e*r0*f
            k=r0*coef
            b=a+Y*py*coef-e*k*.211
            teinte=r.choice(("984323","af653c","c3744c","ac653f"))
            o.fut(a-Y*4.77,b,k*1.198,k*.766,teinte,ROC,7,nuance=.072)
            c.fut(a-Y*4.77,b,k*1.198,k*.766,teinte,PLEIN,7)
            o.fut(b-Y*.36,b+Y*.19,.868*k,.827*k,SABLE,ROC,7)
            if f>1.:
                b=niveau(sol,a.x+e.x*k*1.59,a.z+e.z*k*1.59)
                planter(g,"Cierge"+str(i%3) if i%4==0 else "Aloes"+str(i%3),
                        b,i*.577,r.uniform(.77,1.21),i==8)
            elif i%3==0:
                planter(g,"Raquette"+str(i%2),b+Y*.158,i*.417)
        if i%2==0:
            b=base+e*(2.08*r0)
            b=niveau(sol,b.x,b.z)
            for k in range(4):
                t=b+radial(.71*k+i)*r.uniform(.8,2.59)
                t=niveau(sol,t.x,t.z)
                o.boule(t-Y*.117,(r.uniform(.36,1.),r.uniform(.32,.748),.533),SABLE,ROC,7,3)
    g.ajouter(cle,o,c)


def construire(racine,nom="AraloStachion"):
    g=Fabrique(nom,"stachion",racine)
    plan=json.loads((DONNEES/"traces.json").read_text(encoding="utf-8-sig"))
    lots=list(parcelles())
    if len(lots)!=32 or lots[1][0]!="toit" or lots[5][0]!="toit":
        raise ValueError("Revoir les empreintes des ateliers d'Aralo")
    sol=Relief(racine,"stachion")
    fabriquer(g)
    maisons=[maison(g,k) for k in range(7)]
    ateliers={1:echoppe(g,0),5:echoppe(g,1)}
    for i,(typ,q,a,l,e) in enumerate(lots):
        u=radial(a)
        v=u.cross(Y)
        if typ=="toit":
            k=(i*17+i//3)%len(maisons)
            objet=ateliers.get(i,maisons[k])
            objet.poser(q,a,(l/13.,1.,e/10.))
            g.eclairer(q+v*(.427*e)+Y*2.01+u*(1.74*l/13.),"ffce8f",4.66,1.054)
            if i in ateliers:
                g.eclairer(q+Y*2.71,"ffbc6e",6.4,2.111)
        elif typ=="puits":
            citerne(g)
        elif typ=="arbre":
            planter(g,"Palmier"+str((i//2)%2),q,a,l/9.72)
        elif typ=="kiosque":
            kiosque(g).poser(q,a)
            g.eclairer(q+Y*3.257,"ffcc72",8.06,2.82)
        elif typ=="grenier":
            grenier(g).poser(q,a)
        else:
            raise ValueError(typ)
    axes=routes(g,plan,sol)
    halle(g)
    sites=voiles(g,plan)
    lisiere(g,sol,lots,axes,sites)
    butte(g,sol,0,-139.,-6.,27.82,39.58,26.)
    butte(g,sol,1,104.,105.,31.46,24.78,19.5)
    # Rangées de modèles modifiables, à l'écart de la scène en place.
    for ligne,banque in enumerate((BASE,FIN,CACTUS)):
        index=0
        for ob in g.lots[banque]:
            if not ob.name.startswith("Appuis"):
                index+=1
            ob.location=(18.*(index%8),-17.*(index//8+ligne*4),0.)
    g.finir(C+Y*4.,139.,appuis=[BASE,CACTUS])


def halle(g):
    """Quatre métiers sous les ailes et un banc d'ombre. Les intervalles
    préservent les deux diagonales, les trois rayons et l'anneau de 5 m."""
    r=Random(6208)
    for k,(angle,distance,metier) in enumerate(((65,8.74,4),(32,14.61,6),
                                                (166,14.61,5),(282,15.46,2))):
        vente=Atelier(g,"EventaireAralo"+str(k))
        o,d,c=vente
        ton=(VERT,CORAIL,SAFRAN,NUIT)[k]
        etal(o,d,c,Y*.01,metier,ton)
        banne(o,p(.0,3.126,-.811),X,4.291,2.426,.476,ton,9)
        for s in (-1,1):
            t=X*(s*1.584)+Z*.286
            o.poutre(t+Y*2.844,t+Y*3.126-Z*1.106,.108,NOIX)
            o.poutre(t+Y*2.844,t+Y*2.683+Z*1.373,.092,NOIX)
            pot(d,t-X*s*.18+Z*.721,.249,.463+r.uniform(0.,.396),ton,True)
            lanterne(d,t+Y*2.33+Z*.792,X,.786,"ffd172")
            d.fut(t+Y*2.572+Z*.792,t+Y*2.79+Z*.792,.019,.019,NOIX,FER,6)
        o.poutre(p(-1.687,3.126,-.811),p(1.687,3.126,-.811),.116,NOIX)
        a=radians(angle)
        q=C+radial(a)*distance
        vente.finir().poser(q,a+pi*.5,detail=64)
        g.eclairer(q+Y*2.11-radial(a)*.722,"ffd079",4.4,1.42)
    banc=Atelier(g,"ReposAralo")
    o,d,c=banc
    meuble(o,c,Y*.0,X,3.467,.427,.682)
    for s in (-1,1):
        o.poutre(X*s*1.42-Y*.031-Z*.281,X*s*1.42+Y*1.187-Z*.416,.138,NOIX)
    for j in range(3):
        relief(o,p(.0,.566+j*.21,-.328-j*.026),(3.477,.178,.097),VERT)
    t=meuble(o,c,Z*1.562,X,2.489,.661,.91)
    registre(d,t-X*.263,X)
    tasse(d,t+X*.871,VERT)
    pot(d,t-X*.962,.146,.269,CORAIL,True)
    banc.finir().poser(C+radial(radians(84))*15.116,radians(174))


def voiles(g,plan):
    """Toiles de séchage au départ des trois chemins de la place."""
    cle="aralo_toiles"
    o=g.lot(cle,"MetiersDeRouteAralo")
    d=g.lot(cle,"ProcheMetiersDeRouteAralo")
    c=g.contact(cle,"MetiersDeRouteAralo")
    sites=[]
    for j,(k,i) in enumerate(((2,86),(2,102),(11,12))):
        pts=plan["voies"][k]["trace"]
        x,z=pts[i]
        q=p(x,C.y,z)
        if not 75.<(q-C).length<107.:
            raise ValueError("Revoir les portiques d'Aralo")
        v=p(pts[i+1][0]-x,0.,pts[i+1][1]-z).normalized()
        u=Y.cross(v)
        sites.append(q)
        ton=(VERT,CORAIL,NUIT)[j]
        for s in (-1,1):
            t=q+u*4.68*s
            h=5.776+s*(.407+.13*j)
            c.fut(t-Y*.3,t+Y*h,.458,.177,NOIX,PLEIN,8)
            o.fut(t-Y*.24,t+Y*.984,.559,.449,SABLE,BLOC,8)
            o.fut(t+Y*.87,t+Y*(h+.17),.206,.143,NOIX,BOIS,9)
            for y,e,rad,col in ((.889,.269,.518,ton),(1.136,.186,.29,LIN),
                                (h-.25,.183,.24,ton),(h+.071,.207,.196,OR)):
                disque(o,t+Y*y,Y,rad,e,col,GRÈS,9)
            q0=t+Y*h
            o.poutre(q0-v*.716,q0+v*.716,.149,NOIX)
            o.poutre(q0-Y*.798,q0-u*s*.873-Y*.182,.104,NOIX)
            macaron(d,t+Y*1.897-v*.192,-u,.273,ton)
            lanterne(d,t+Y*3.06-v*.537,u,1.139,"ffcb73")
            d.poutre(t+Y*3.422,t+Y*3.422-v*.629,.093,NOIX)
            if s==1:
                g.eclairer(t+Y*2.928-v*.51,"ffca68",5.78,1.679)
        def fil(t,z):
            return q+u*(4.68*t)+v*z+Y*(5.776+(.407+.13*j)*t-.951*(1.-t*t))
        for t in (-1,1):
            o.courbe([fil(i/12,.428*t) for i in range(-12,13)],.036,MIEL,BOIS,5)
        for i in range(-7,8):
            x0,x1=(i-.466)/7.5,(i+.466)/7.5
            l=.574+.267*cos(pi*i/4)+.263*(i%3)
            for s in (-1,1):
                a,b=fil(x0,.428*s),fil(x1,.428*s)
                w=-Y*l+v*(.18*s+.137*cos(i*.976))
                o.face([a,b,b+w,a+w],ton if i%2 else LIN,ÉTOFFE)
                d.face([a+w,b+w,(a+b)*.5+w-Y*.251],SAFRAN,ÉTOFFE)
    g.ajouter(cle,o,d,c)
    return sites
