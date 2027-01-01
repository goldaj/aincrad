"""Plan de la ville balnéaire. Repère du 007 en mètres, X est, Z sud."""
from math import ceil,cos,pi,sin
from random import Random
import csv
import json
from relief_jeu import Relief

NOMS=("Ouest","Fleurs","Est")
RUES=((521.29,4.84),(565.,10.),(608.71,5.48))
PLACES=((3268.,31.,3299.,26.8),(3311.,26.8,3343.,22.2),(3355.,22.2,3385.,17.),
        (3574.,17.,3605.,14.4),(3617.,14.4,3649.,11.4),(3661.,11.4,3692.,8.4),
        (3705.,8.4,3736.,5.4),(3749.,5.4,3763.,4.))
BASSIN=(548.,17.,3462.)
CASINO=(710.,3445.,910.,3690.)
MURS="volupta_maisons"
OBJETS="volupta_boutiques"
FLEURS="volupta_jardin"
DETAIL="volupta_bijoux"
CANOP="volupta_ombrage"
BANQUES=(MURS,OBJETS,FLEURS)
DECLINS=(2,3,2,4,3,2,3,3,2)


def disque_lexio(dossier):
    return Relief.depuis_disque(dossier/"lexio.bin",json.loads(
        (dossier/"lexio.json").read_text(encoding="utf-8-sig")))


def profil(section):
    """Trois mètres de repos exactement, puis une volée calée sur l'intersection suivante."""
    z,h,fin,y=PLACES[section]
    n=2 if fin-z<23 else 4
    espacement=(fin-z)/n
    debut=[(z+i*espacement,h+(y-h)*i/n+(.041 if not i else .154)) for i in range(n)]
    p=[(z-1.11,h+.008)]
    for a,b in debut:
        p.extend(((a,b),(a+3.,b)))
    return p+[(fin+.74,y+.046),(fin+1.93,y+.008)]


def axes(x,l,section):
    # La route 11 quitte l'axe de l'escalier vers l'est en montant.
    return x-l*.5,x+l*.5+(3.75 if x==565. and section<=2 else 0.)


def emprises(racine):
    entree=racine/"docs/cartes/007-v1/donnees"
    tr=json.loads((entree/"traces.json").read_text(encoding="utf-8-sig"))
    for v in tr["rues"]+tr["voies"]:
        for (x,z),(q,t) in zip(v["trace"],v["trace"][1:]):
            if max(x,q)>220 and min(x,q)<952 and max(z,t)>3100 and min(z,t)<4020:
                yield (x,z,q,t,v["largeur"]*.5)


def libre(p,x,z,marge):
    """Disque d'exclusion réaliste sur les courbes et les bouts des rues."""
    for a,b,c,d,ray in p:
        if abs(a-x)>abs(c-a)+marge+ray or abs(b-z)>abs(d-b)+marge+ray:
            continue
        i,j=c-a,d-b
        t=max(0.,min(1.,((x-a)*i+(z-b)*j)/max(i*i+j*j,.001)))
        if (x-a-t*i)**2+(z-b-t*j)**2 < (ray+marge)**2:
            return False
    return True


def parcelles(racine,sol):
    entree=racine/"docs/cartes/007-v1/donnees/implantations.csv"
    rues=list(emprises(racine))
    with entree.open(encoding="utf-8-sig") as f:
        for i,v in enumerate(list(csv.reader(f))[1:]):
            typ,x,z=v[0],float(v[1]),float(v[2])
            if not (225.<x<916. and 3146.<z<3818.) or typ not in ("toit","arbre","kiosque"):
                continue
            if CASINO[0]<x<CASINO[2] and CASINO[1]<z<CASINO[3]:
                continue
            if typ=="arbre":
                yield typ,i,x,z,0.,0,sol.hauteur(x,z)
                continue
            r=Random(70801+i*79)
            # Une maison sur le front du grand escalier regarde les fleurs.
            angle=float(v[5])*pi/180.
            if abs(x-565.)<28.:
                angle=-pi*.5 if x<565. else pi*.5
            elif 3432.<z<3523.:
                angle=0. if z<3480. else pi
            elif x<521.29 and z>3504.:
                angle=-pi*.5 if i%2 else 0.
            k=r.randrange(len(DECLINS)) if typ=="toit" else 0
            if not libre(rues,x,z,14.89):
                continue
            y=sol.hauteur(x-8.01*sin(angle),z+8.01*cos(angle))
            yield typ,i,x,z,angle,k,y


def parcours(section,x):
    return [(x,y,z) for z,y in profil(section)]


def marches(section):
    p=profil(section)
    return sum(ceil((y-h)/.152) for (a,y),(b,h) in zip(p,p[1:]) if (y-h)/(b-a)>.037)
