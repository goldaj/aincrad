"""Les strates sonores du 006. Un ravin sec, huit linteaux et une dalle visitable.

La V1 retient une faille à dalles creuses. Tirage et construction d'atelier,
sans son. Les bords de chaque ouïe rejoignent le conduit ouvert à ses deux
extrémités. Les chicanes des parois laissent passer la voie de quatre mètres.
"""
import json
from math import cos,sin,tau,ceil
from random import Random

from fabrique_blender import (
    Fabrique,ROOT,point as p,Y,equerre,melange,lanterne,anneau,
    disque,pale,ÉMAIL,LAITON,BLOC,GRÈS,PLEIN,BOIS,ROC,FER,LAMPE,
    CUIVRE,ÉTOFFE,
)
from aride_blender import BANQUE,planter
from relief_jeu import Relief
from stachion_goskai_voute import prisme
from gradins_blender import gradins,balustrade
from quais_blender import garde
from stachion_rues import socle
from stachion_auberge import meuble,registre,tasse
from stachion_strates_plan import CENTRE,MONTEE,RETOUR,NIVEAU,LARGEUR,DALLES,MINERAUX,axes


DONNEES=ROOT/"docs/cartes/006-v1/donnees"
BRUN,OCRE,SABLE,MIEL="794635","b6673e","e3ae72","b47441"
LIN,OR,VERT,FERRE="ffdeaa","d99a45","307975","33414a"
SILEX=("723d34","96523a","b1663f","984732","cf7a47","dda363",
       "b96038","82352f","a95239","d17e45","df9962","c07b43")


def percer(o,d,c,centre,u,v,l,h,e,nombre,teinte,*,rx=.372,ry=.331,segments=16,grave=False):
    """Linteau percé. Les demi-axes sont des fractions d'une travée et de sa hauteur.

    La boucle du rectangle et celles du percement partagent les mêmes indices.
    Le chant de la face au biseau et le conduit intérieur sont tous traversants.
    """
    if segments%8 or rx>=.47 or ry>=.47 or nombre<1:
        raise ValueError("Gabarit d'ouïe incompatible")
    l=l/nombre
    for j in range(nombre):
        q=centre+u*(l*(j-(nombre-1)*.5))
        motif=(j+nombre)%3
        r=rx*(.963+.031*motif)
        g=ry*(.951+.057*(j%2))
        profils=[]
        for k in range(segments):
            a=tau*k/segments
            x,y=cos(a),sin(a)
            t=.5/max(abs(x),abs(y))
            contour=q+u*(x*t*l)+Y*(y*t*h)
            bouche=q+u*(x*l*r)+Y*(y*h*g)
            interieur=q+u*(x*l*r*.903)+Y*(y*h*g*.843)
            profils.append((contour,bouche,interieur))
        for i,(a,b,m) in enumerate(profils):
            z,t,r0=profils[(i+1)%segments]
            t1=v*(e*.5)
            t2=v*(e*.5-min(.121,e*.196))
            col=melange(teinte,1.+.093*cos(i*.784+j))
            bord=((a+z)*.5-q).dot(u)/(l*.5)
            for lot in (o,c):
                if abs(bord)<.999 or (bord<0 and j==0) or (bord>0 and j==nombre-1):
                    lot.face([a-t1,z-t1,z+t1,a+t1],BRUN,ROC)
                lot.face([m-t2,m+t2,r0+t2,r0-t2],melange(teinte,.64),ROC)
                for s in (-1,1):
                    lot.face([a+t1*s,b+t1*s,t+t1*s,z+t1*s],col,GRÈS)
                    lot.face([b+t1*s,m+t2*s,r0+t2*s,t+t1*s],SABLE,ROC)
        if grave or j%2==0:
            for s in (-1,1):
                origine=q+v*(s*(e*.5+.023))
                anneau(d,origine,u,Y,l*r+.071,.036,OR,CUIVRE,segments,rayon_v=h*g+.067)
                if grave:
                    for m in (-1,1):
                        t=origine+u*l*.434*m
                        d.bloc(t,(.117,h*.714,.071),VERT,ÉMAIL,equerre(u))
                        for y in (-.241,0.,.241):
                            disque(d,t+Y*h*y+v*s*.052,v,.064,.053,OR,LAITON,7)


class Faille:
    def __init__(self,g,sol,trace):
        self.g,self.sol=g,sol
        u,v=axes(trace)
        self.u,self.v=p(u[0],0.,u[1]),p(v[0],0.,v[1])
        self.origine=p(CENTRE[0],0.,CENTRE[1])
        self.r=Random(601401)

    def q(self,x,y,z):
        return self.origine+self.u*x+Y*y+self.v*z

    def sol0(self,x,z):
        t=self.q(x,0.,z)
        t.y=self.sol.hauteur(t.x,t.z)
        return t

    def lot(self,nom):
        self.cle="strates_"+nom.lower()
        self.o=self.g.lot(self.cle,nom+"DesVents")
        self.c=self.g.contact(self.cle,nom+"DesVents")
        self.d=self.g.lot(self.cle,"Proche"+nom+"DesVents")

    def livrer(self):
        self.g.ajouter(self.cle,self.o,self.d,self.c)

    def eperon(self,x,z,rayon,profondeur,niveau,*,pilier=False):
        """Les quatre échelles du grès, du socle à la veine blanche."""
        o,c,d,r,q=self.o,self.c,self.d,self.r,self.q
        n=11 if pilier else 14
        pied=self.sol0(x,z).y-1.871-.377*max(rayon,profondeur)
        h=niveau-pied
        decal=r.uniform(.09,.49)
        angles=[(cos(tau*i/n+decal),sin(tau*i/n+decal),
                 r.uniform(.917,1.043),r.uniform(-.234,.252)) for i in range(n)]
        coupe=((0.,1.02),(.296,.993),(.364,.882),(.396,.921),(.463,.943),(.593,.872),
               (.645,.883),(.664,.774),(.795,.756),(.868,.709),(.904,.832),(.977,.817),(1.,.693))
        bas=None
        for j,(t,e) in enumerate(coupe):
            a=r.uniform(-.133,.128)
            b=r.uniform(-.217,.241)
            haut=[q(x+u*e*k*rayon+a,pied+t*h+inclinaison*(.14 if j==12 else 1.),
                    z+v*e*k*profondeur+b) for u,v,k,inclinaison in angles]
            if bas:
                for i in range(n):
                    ton=melange(SILEX[j-1],r.uniform(.82,1.18))
                    for f in ([bas[i-1],haut[i-1],haut[i]],[bas[i-1],haut[i],bas[i]]):
                        o.face(f,ton,ROC)
                        c.face(f,ton)
                    if j in (3,7,10) and (i+3*j)%4:
                        d.fut(haut[i-1],haut[i],.047,.062,SABLE,ROC,4,cap=False)
            bas=haut
        t=q(x,niveau+.076,z)
        for i in range(n):
            for lot in (o,c):lot.face([haut[i-1],t,haut[i]],SABLE,ROC)
        if not pilier:
            for i in (0,3,7):
                b=haut[i].lerp(t,.413)
                planter(self.g,"Joubarbe"+str(i%3),b-Y*.093,r.random()*tau,r.uniform(.81,1.337))

    def relief(self):
        self.lot("Crete")
        r=self.r
        for t in (-1,1):
            # Les éperons extérieurs forment des plis obliques. Les derniers
            # contreforts restent assez loin des deux retours des escaliers.
            for j,(x,z,a,b,h) in enumerate((
                    (21.173,-39.,3.485,7.36,8.771),(25.21,-28.,5.73,7.46,13.16),
                    (31.651,-25.271,7.471,9.663,18.447),(32.144,-5.66,9.616,14.373,19.614),
                    (25.031,-8.25,4.464,6.59,14.81),(29.219,14.88,8.083,10.804,17.92),
                    (25.75,28.456,6.887,8.274,10.351),(35.139,26.83,6.428,8.658,15.46),
                    (22.141,39.238,4.163,7.061,8.113),(14.937,49.375,3.823,5.039,6.385))):
                dz=1.902*sin(j*3.771+t*2.88)
                niveau=self.sol0(t*x,z+dz).y+h*(1.+.26*cos(j*2.473+t*1.14))
                self.eperon(x*t,z+dz,a,b,niveau)
            for j,(z,y,h,e,n,teinte) in enumerate(DALLES):
                self.eperon(t*7.317,z,2.38+(j%3)*.204,2.539+(j%2)*.547,y+.206,pilier=True)
            for x,z in ((6.72,-31.447),(9.114,-35.662),(7.02,39.463)):
                self.eperon(x*t,z,1.54,2.066,self.sol0(t*x,z).y+r.uniform(1.37,4.951),pilier=True)
        self.livrer()


    def linteaux(self):
        self.lot("Souffles")
        o,c,d,q,u,v=self.o,self.c,self.d,self.q,self.u,self.v
        for j,(z,y,h,e,n,teinte) in enumerate(DALLES):
            # Les angles cassés de la semelle annoncent le biseau du conduit.
            percer(o,d,c,q(0.,y+h*.5,z),u,v,17.738,h,e,n,teinte,rx=.379,
                   ry=.366,segments=16,grave=j in (0,7))
            for s in (-1,1):
                o.bloc(q(7.455*s,y-.112,z),(3.511,.289,e*1.231),BRUN,ROC,equerre(u))
                o.bloc(q(7.455*s,y+h+.162,z),(2.066,.396,e*1.106),SABLE,GRÈS,equerre(u))
                a=q(s*8.637,y+h*.5,z)
                d.bloc(a,(.087,h+.037,e+.071),OR,LAITON,equerre(u))
                for k in (-1,1):
                    for dy in (-.211,.211):
                        disque(d,a+v*k*(e*.5+.059)+Y*dy,v,.104,.063,VERT,ÉMAIL,8)
                if j%2==0:
                    t=q(7.489*s,y+h+.341,z)
                    o.fut(t,t+Y*(1.119+.319*s),.387,.091,teinte,ROC,7)
                    disque(d,t+Y*.406,Y,.35,.123,OR,LAITON,7)
            # Pattes de cuivre aux neuf points de lecture sous les bords.
            if j in (0,1,6,7):
                for i in range(-4,5):
                    a=q(1.167*i,y,z)
                    o.fut(a,a-Y*.113,.211,.141,VERT,ÉMAIL,7)
                    d.fut(a-Y*.101,a-Y*.286,.041,.018,OR,CUIVRE,6)
                    disque(d,a-Y*.282,Y,.083,.073,LIN,GRÈS,7)
        self.livrer()

    def corniche(self,t):
        o,c,d,u,v=self.o,self.c,self.d,self.u,self.v
        def q(x,y,z):
            return self.q(x*t,y,z)
        h=NIVEAU
        socle(o,c,q(13.5,h-.319,6.),(6.6,.638,14.),SABLE,GRÈS,u)
        o.bloc(q(13.5,h-.558,6.),(6.754,.163,14.185),BRUN,BLOC,equerre(u))
        # Deux pieds évidés laissent lire le dessous du palier en contrechamp.
        for z in (.341,10.971):
            for x in (11.241,15.791):
                a=self.sol0(t*x,z)-Y*.743
                b=q(x,h-.537,z)
                o.fut(a,b,1.129,.754,OCRE,BLOC,8,nuance=.119)
                c.fut(a,b,1.094,.741,OCRE,PLEIN,8)
                for i in range(3):
                    disque(o,b-Y*(.266+i*.339),Y,1.147-.093*i,.356,(SABLE,BRUN,OCRE)[i],ROC,8)
        colonnes=[((10.226,-1.),(10.226,3.546)),((10.226,8.454),(10.226,13.)),
                  ((16.771,-1.),(16.771,13.))]
        z=-1. if t==1 else 13.
        colonnes+= [((10.434,z),(11.836,z)),((15.164,z),(16.543,z)),
                    ((10.476,12.-z),(16.519,12.-z))]
        for a,b in colonnes:
            garde(o,c,q(a[0],h,a[1]),q(b[0],h,b[1]),BRUN,SABLE,OR,pas=2.544)
        for k in (-1,1):
            t0=q(11.614+k*.698,h,6.)
            pale(d,t0+Y*.021,u,-v,.097,3.656,VERT,ÉMAIL)
        # Ailes en toile fixées à de grandes potences, hors du passage.
        for z0 in (1.281,10.719):
            a=q(16.372,h,z0)
            for lot in (o,c):lot.fut(a,a+Y*4.371,.17,.114,BRUN,BOIS,8)
            b=a+Y*3.874+u*t*1.921
            o.poutre(a+Y*3.854-u*t*.709,b,.099,BRUN)
            o.poutre(a+Y*3.113,a+Y*3.867+u*t*1.42,.077,BRUN)
            for j in range(7):
                x0=a+Y*3.877+u*t*(j+.21)*.268
                x1=x0+u*t*.259
                y=v*.436-Y*(2.191-.111*j)
                o.face([x0,x1,x1+y,x0+y],LIN if j%2 else VERT,ÉTOFFE)
                d.face([x0+y,x1+y,(x0+x1)*.5+y-Y*.166],OR,ÉTOFFE)
            lanterne(d,a+Y*3.391-u*t*.57,u,1.012,"ffce89")
            self.g.eclairer(a+Y*3.341-u*t*.659,"ffbd7d",6.81,1.49)
        a=q(14.619,h,10.948 if t==1 else 1.051)
        b=meuble(o,c,a,u,2.733,.929,.919)
        registre(d,b,u*t)
        tasse(d,b+u*.863,VERT)
        for i in range(3):
            r=b-u*.872+v*(i-1)*.186
            d.fut(r-u*.264+Y*.079,r+u*.264+Y*.079,.073,.073,LIN,ÉTOFFE,9)
            disque(d,r+Y*.079,u,.079,.053,VERT,ÉTOFFE,9)

    def echelle(self,t):
        o,d,c,q,u,v=self.o,self.d,self.c,self.q,self.u,self.v
        trace=[q(*p0) for p0 in (MONTEE if t==1 else RETOUR)]
        chemin=gradins(o,c,trace,LARGEUR,teinte="d49b66",socle=BRUN,nez=SABLE,
                       bas=None,bord=.129,dalles=1.673)
        garde_haute=chemin[1:] if t==1 else chemin[:-1]
        for s in (-1,1):
            balustrade(o,c,garde_haute,s*(LARGEUR*.5-.129),pierre=OCRE,metal=OR,main=VERT,
                       rythme=3.771,hauteur=.987,colonnes=True,bornes=False)
        for i,(a,b) in enumerate(zip(trace,trace[1:])):
            n=ceil((b-a).length/4.487)
            for k in range(n):
                base=a.lerp(b,(k+.471)/n)-Y*.312
                # Les fûts et les doucines reposent sur le relief existant.
                pied=p(base.x,self.sol.hauteur(base.x,base.z)-.628,base.z)
                if base.y-pied.y<.534:continue
                o.fut(pied,base,1.241,.825,OCRE,ROC,8,nuance=.154)
                c.fut(pied,base,1.229,.813,BRUN,PLEIN,8)
                o.bloc(base-Y*.311,(3.39,.317,1.338),BRUN,GRÈS,equerre(u))
                for s in (-1,1):
                    o.poutre(base-Y*1.667+u*.51*s,base+u*1.531*s-Y*.368,.226,MIEL)
            for s in (-1,1):
                e=u*(s*1.276)-Y*.442
                o.poutre(a+e,b+e,.282,BRUN,BOIS,.219)
        for a in garde_haute[1:-1]:
            for s in (-1,1):
                t0=a[0]+u*1.543*s
                o.fut(t0,t0+Y*1.249,.134,.121,BRUN,BLOC,8)
                lanterne(d,t0+Y*1.426,u,.693,"ffc279")
                disque(d,t0+Y*1.086,Y,.18,.091,OR,LAITON,8)

    def chambre(self):
        self.lot("Traverse")
        o,d,c,q,u,v=self.o,self.d,self.c,self.q,self.u,self.v
        h=NIVEAU
        for t in (1,-1):
            self.corniche(t)
            self.echelle(t)
        socle(o,c,q(0.,h-.538,6.),(20.4,1.076,5.156),OCRE,ROC,u)
        socle(o,c,q(0.,h+4.183,6.),(20.814,.863,5.532),SABLE,ROC,u)
        for t in (-1,1):
            cote=q(0.,h,6.+2.286*t)
            socle(o,c,cote+Y*.439,(20.433,.886,.47),BRUN,BLOC,u)
            o.bloc(cote+Y*.834,(20.477,.178,.583),SABLE,GRÈS,equerre(u))
            percer(o,d,c,cote+Y*2.311,u,v,20.4,2.892,.441,7,OCRE,rx=.386,ry=.378,grave=True)
            o.bloc(cote+Y*3.772,(20.727,.211,.635),BRUN,GRÈS,equerre(u))
            for y in (1.027,3.629):
                o.poutre(cote-u*10.218+Y*y,cote+u*10.218+Y*y,.089,OR,LAITON,.266)
            for j in range(-3,4):
                t0=cote+u*(j*20.4/7)
                d.bloc(t0+Y*.49-v*t*.247,(.514,.421,.069),VERT,ÉMAIL,equerre(u))
                disque(d,t0+Y*.49-v*t*.289,v,.146,.069,OR,LAITON,9)
            # Poutres de sous-face et ourlets sombres du toit.
            o.poutre(cote-u*10.083-Y*.951,cote+u*10.083-Y*.951,.138,BRUN,BLOC,.721)
            o.poutre(cote-u*10.517+Y*4.665,cote+u*10.517+Y*4.665,.182,VERT,ÉMAIL,.831)
            pale(o,q(0.,h+.017,6.+1.786*t),u,-v,20.36,.143,VERT,ÉMAIL)
        for j in range(-4,5):
            a=q(j*2.311,h,6.)
            o.poutre(a+Y*3.691-v*2.227,a+Y*3.691+v*2.227,.179,BRUN)
            disque(o,a-Y*1.144,Y,.561,.247,BRUN,GRÈS,9)
            disque(o,a-Y*1.313,Y,.368,.119,VERT,ÉMAIL,9)
            if j%2==0:
                lanterne(o,a+Y*3.071,u,1.086,"ffcc76")
                d.fut(a+Y*3.286,a+Y*3.707,.034,.036,OR,CUIVRE,7)
                self.g.eclairer(a+Y*2.867,"ffd38d",5.631,1.729)
            # Neuf empreintes percées seulement en surface, au-dessus du radier plein.
            disque(o,a+Y*.018,Y,.791,.021,BRUN,GRÈS,16)
            anneau(d,a+Y*.029,u,v,.646,.025,OR,CUIVRE,24)
            for k in range(9):
                b=a+Y*.035+u*((k%3-1)*.249)+v*((k//3-1)*.249)
                d.bloc(b,(.203,.023,.203),VERT if k==j+4 else SABLE,ÉMAIL,equerre(u))
        self.livrer()


    def conques(self):
        """Deux prises de vent ouvrent leur bouche dans la faille au niveau des mains."""
        self.lot("Pavillons")
        o,d,c,q,u,v=self.o,self.d,self.c,self.q,self.u,self.v
        for t in (1,-1):
            pied=self.sol0(4.846*t,5.977)
            ouverture=pied+Y*1.758
            # Les anneaux forment une vraie cavité, jusqu'à la grille de fond.
            anneaux=[]
            for j,(x,r) in enumerate(((0.,1.441),(.163,1.389),(.533,1.016),(1.251,.663),
                                      (1.686,.701),(2.581,.52),(3.221,.367))):
                milieu=ouverture+u*(x*t)+Y*(.146*x)
                anneaux.append([milieu+Y*(r*sin(a*tau/24))+v*(r*cos(a*tau/24)) for a in range(24)])
                if j!=2:
                    anneau(o,milieu,v,Y,r,.074 if j else .139,OR,LAITON,24)
                if j==0:continue
                for k in range(24):
                    a,b=anneaux[-2],anneaux[-1]
                    ton=melange(VERT if j%2==0 else "925032",1.+.133*cos(k*4.77))
                    o.face([a[k-1],a[k],b[k],b[k-1]],ton,ÉMAIL)
                    if k%3==0:
                        d.poutre(a[k],b[k],.051,OR,CUIVRE)
            disque(o,milieu,u,.391,.089,"bb6030",BLOC,16)
            for i in range(-1,2):
                for j in range(-1,2):
                    disque(d,milieu-u*.061*t+Y*(i*.178)+v*(j*.178),u,.056,.059,
                           LIN if (i,j)==(0,0) else FERRE,LAMPE if not i and not j else FER,7)
            c.fut(ouverture,milieu,1.438,.392,BRUN,PLEIN,12)
            for k in (0.,1.401,2.489):
                a=pied+u*k*t
                b=a+Y*(1.145+.133*k)
                for lot in (c,o):lot.fut(a-Y*1.473,b,.722,.471,OCRE,ROC,7)
                disque(d,b-Y*.489,Y,.616,.188,SABLE,BLOC,8)
            self.g.eclairer(ouverture-u*.293*t,"ffb65f",5.022,1.637)
            # Niches de l'arrière. Le chemin entre les deux reste dégagé.
            for j,z in enumerate((-18.41,18.617,27.483)):
                a=self.sol0(t*4.313,z)
                for lot in (o,c):lot.fut(a-Y*.476,a+Y*.598,.684,.569,BRUN,BLOC,8)
                for y,e,r,col in ((.588,.171,.705,SABLE),(.783,.318,.347,OCRE),(.972,.113,.478,VERT)):
                    disque(o,a+Y*y,Y,r,e,col,GRÈS,9)
                lanterne(d,a+Y*1.277,u,.901,"ffc479")
                if j==0:self.g.eclairer(a+Y*1.277,"ffc479",5.381,1.432)
        self.livrer()


    def aigrettes(self):
        """Les fanions matérialisent la direction du souffle, au pied de la montée."""
        o,d,c,u,v=self.o,self.d,self.c,self.u,self.v
        r=Random(601414)
        for t in (-1,1):
            # Alidade de cuivre posée sur le rocher bas d'avant-scène.
            a=self.sol0(t*6.72,-31.447)
            b=a+Y*(7.13+t*.61)
            o.fut(a,b,.136,.083,BRUN,BOIS,8)
            for y in (4.39,4.846,5.015):
                disque(o,a+Y*y,Y,.207,.119,VERT if y<5. else OR,CUIVRE,8)
            for j in range(2):
                anneau(o,b,u,Y,.681+j*.252,.043,OR,LAITON,21)
            disque(o,b,v,.217,.237,VERT,ÉMAIL,9)
            for i in range(9):
                w=u*cos(i*tau/9)+Y*sin(i*tau/9)
                o.poutre(b+w*.162,b+w*.997,.039,OR,LAITON)
                d.fut(b+w*.769,b+w*1.142,.071,.017,LIN,GRÈS,7)
            o.poutre(b-Y*.812,b+u*t*2.761-Y*.812,.106,BRUN)
            for j in range(5):
                origine=b-Y*.876+u*t*(.24+j*.507)
                bas=origine-Y*(1.72-.116*j)+u*t*.257-v*.541
                mi=(origine+bas)*.5-v*.147
                l=u*t*.191
                for m,n in ((origine,mi),(mi,bas)):
                    o.face([m-l,m+l,n+l,n-l],LIN if j%2 else VERT,ÉTOFFE)
                d.face([bas-l,bas+l,bas-Y*.327],OR,ÉTOFFE)
                d.poutre(mi-l,mi+l,.041,BRUN)
            # Une ligne de concrétions sur la lèvre, en contrebas des fenêtres.
            for x,z in MINERAUX:
                a=self.sol0(x*t,z)
                for i in range(-4,5):
                    w=v*(i*.237)+u*t*r.uniform(-.347,.207)
                    hauteur=.262+1.543*(1.-abs(i)*.21)*r.uniform(.52,1.34)
                    pied=a+w-Y*.416
                    b=pied+Y*(hauteur+.432)-u*t*.281
                    prisme(d,pied,b,r.uniform(.11,.246),
                           ("c55d31","de9642","e69a69","b84a28")[i%4],ÉMAIL,6)
                socle(o,c,a-Y*.196,(1.299,.87,2.082),BRUN,ROC,u)
            for j in range(9):
                x=t*(3.28+.134*cos(j*1.721))
                z=-8.913+j*1.347
                a=self.sol0(x,z)+Y*.037
                o.fut(a-Y*.19,a+Y*.112,.244,.191,OCRE,BLOC,8)
                d.fut(a+Y*.093,a+Y*.144,.174,.159,VERT,ÉMAIL,8)
                d.fut(a+Y*.138,a+Y*.165,.081,.067,OR,CUIVRE,8)

    def epines(self):
        self.lot("Cornalines")
        self.aigrettes()
        r,o,d,c=self.r,self.o,self.d,self.c
        for t in (-1,1):
            for i,(x,z) in enumerate(((5.83,-55.1),(8.2,-46.5),(7.06,-40.46),
                                      (23.19,-49.74),(34.317,-40.645),(41.707,-24.154),
                                      (44.238,-11.27),(42.191,5.516),(40.916,17.812),
                                      (31.264,39.173),(5.118,46.13),(9.019,56.9))):
                centre=self.sol0(x*t,z+t*.975*sin(i*1.638))
                # Débris roulés et éventails de plantes grasses en bordure des lames.
                for j in range(12):
                    t0=centre+self.u*r.uniform(-1.77,1.84)+self.v*r.uniform(-2.141,2.028)
                    t0.y=self.sol.hauteur(t0.x,t0.z)
                    if j==0:
                        planter(self.g,"Cierge"+str(i%3),centre-Y*.153,i*2.39,
                                r.uniform(.71,1.114),i%4==0)
                    elif j<=6:
                        if (t0-centre).length<.917:continue
                        nom=("Aloes","Tresse","Joubarbe")[(i+j)%3]
                        planter(self.g,nom+str(j%3),t0-Y*.031,r.random()*tau,r.uniform(.526,.906))
                    else:
                        l=r.uniform(.09,.453)
                        d.boule(t0-Y*(.147*l),(l,.61*l,.751*l),r.choice(SILEX),ROC,6,3)
            for i in range(58):
                z=r.uniform(-55.,46.)
                if -1.<z<11. or abs(z+18.)<1.6:continue
                x=r.uniform(3.473,4.421)*t
                t0=self.sol0(x,z)
                l=r.uniform(.087,.376)
                o.boule(t0-Y*.069,(l,l*.817,l*1.113),r.choice(SILEX),ROC,6,3)
                if i%3==0:planter(self.g,"Joubarbe"+str((i//3)%3),t0+self.u*.356*t-Y*.042,i*.945,.87)
        self.livrer()


def construire(racine,nom="StratesStachion"):
    g=Fabrique(nom,"stachion",racine)
    plan=json.loads((DONNEES/"traces.json").read_text(encoding="utf-8-sig"))
    lieu=Faille(g,Relief(racine,"stachion"),plan["voies"][14]["trace"])
    lieu.relief()
    lieu.linteaux()
    lieu.chambre()
    lieu.conques()
    lieu.epines()
    g.finir(lieu.q(0.,21.311,0.),92.,appuis=[BANQUE])
