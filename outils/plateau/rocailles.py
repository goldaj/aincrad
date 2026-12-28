"""Lames, affleurements et éclats en pente. Positions du repère de jeu, en mètres.

Le pied, les pendages et la hauteur enterrée dérivent des triangles du plateau.
On écarte les constructions et on réserve les corridors avant de tailler la pierre.
"""
from collections import defaultdict
import json
from math import cos, sin, pi, tau, hypot
from pathlib import Path
import random
import sys

import numpy as np

import eperon
from dalhari import Parcours, abords_rezeru, arrondir, libre_bati, pivoter, venelles_rezeru
from terrain import MONDE, HORUNKA, Terrain

GRAINE = 83049
PORTAIL = (-1178.27,2461.13)


def faille():
    """Lèvres de la gorge sèche. u longe le pont, v descend dans la combe."""
    r=random.Random(GRAINE+71)
    axe=pi-.59
    # Plusieurs lits à découvert du côté des marches. Sur l'autre
    # rive, le grès fait de courtes saillies sous les dernières maisons.
    for u,v,demi,hauteur,cap,n,cle in [
            (-7.68,-7.42,2.38,1.04,.27,5,"ardoise"), (-5.14,-6.29,1.46,.63,.36,4,"ocre"),
            (-7.24,-11.26,1.53,.50,.21,4,"ardoise"), (6.81,-7.84,2.22,1.31,-.23,5,"ocre"),
            (4.72,-6.35,1.38,.67,-.29,4,"ardoise"), (6.34,-11.42,.97,.45,-.58,3,"ocre"),
            (-6.01,6.31,2.05,.81,-.43,4,"ardoise"), (-7.41,12.41,2.31,.86,-.24,6,"ocre"),
            (-6.25,15.11,1.81,.68,-.58,3,"ocre"), (5.14,8.35,1.41,.84,.34,4,"ardoise"),
            (7.12,12.28,1.64,.72,.44,5,"ardoise"), (5.86,16.58,1.18,.43,.68,3,"sable")]:
        sens=1 if u<0 else -1
        for i in range(n):
            taille=demi*(1. if not i else r.uniform(.71,.96)*.89**i)
            a=axe+pi*.5+cap+r.uniform(-.163,.126)
            x,z=pivoter(u+sens*i*.382+r.uniform(-.22,.13),v+r.uniform(-.24,.23)*demi,axe)
            h=hauteur*(1-i*.117)*r.uniform(.82,1.168)
            yield cle,x-1280,z+2537,taille,taille*r.uniform(.347,.631),h,a
        # Éclats au pied de la cassure, avant une rigole laissée libre
        # au centre. Les petits éclats se confondent avec l'appui du sol.
        for _ in range(r.randint(12,21)):
            u0=u+sens*r.uniform(1.11,3.98)
            if abs(u0)<1.76:
                continue
            x,z=pivoter(u0,v+r.gauss(.0,.56*demi),axe)
            w=r.uniform(.063,.33)
            nature=r.choice((cle,cle,"sable","ardoise"))
            yield nature,x-1280,z+2537,w,w*r.uniform(.48,.91),min(.088,w*.38),axe+cap+r.uniform(-.73,.63)


def rezeru():
    # r suit la descente vers le rebord, s la traverse depuis le pont.
    # Placer les lits de schiste en biais et non en rangées parallèles à la voie.
    a=pi-.59
    r=random.Random(GRAINE)
    for u,v,e,cap,h in [
            (-181.,-9.,2.55,-.56,.36),(-166.,17.,4.11,.34,.46),(-163.,38.,3.86,-.39,.74),
            (-151.,-34.,4.96,-.31,.83),(-142.,-11.,2.37,-.69,.55),(-139.,8.12,.86,.14,.26),
            (-122.,-6.92,1.63,.24,.31),(-116.,9.2,1.53,.61,.27),(-111.,-12.14,3.83,-.31,.52),
            (-105.66,11.44,2.77,.68,.43),(-104.31,-8.6,1.03,-.52,.46),(-106.2,-19.2,4.58,-.12,.55),
            (-100.11,18.3,1.93,.36,.25),(-111.61,35.,3.54,.75,.73),(-79.,-50.,2.93,-.9,.45),
            (-82.,39.,4.47,-.41,.63),(-32.,-36.,3.17,.71,.31),(-61.,68.,4.62,-.21,.56),
            (-7.,-76.,3.76,-.55,.65),(-27.,55.,1.38,.71,.43),(-46.,-56.,2.83,-.19,.47)]:
        cap+=a
        x,z=pivoter(u,v,a)
        for i in range(6):
            w=e*r.uniform(.713,1.013)*.798**i
            d=w*r.uniform(.47,.697)
            du,dv=pivoter(r.uniform(-.476,.492)*e,e*(i-1.6)*.354,cap)
            cle="ardoise" if r.random()<.743 else "ocre"
            yield cle,x-1280+du,z+2537+dv,w,d,h*w*r.uniform(.636,1.291),cap+r.uniform(-.22,.13)
    # Fragments au pied de la porte, dans les cours et au bord de la ruelle.
    # Une partie des éclats arrive presque à ras du sol.
    for u,v,rayon in [
            (-171.,-6.9,5.1),(-152.,6.7,6.1),(-141.,-5.3,3.),
            (-123.,-4.9,4.4),(-120.,5.6,4.2),(-116.,-8.3,6.5),(-112.,3.8,4.1),
            (-112.,-4.2,2.6),(-106.56,6.18,5.4),(-106.32,-5.65,4.63),
            (-101.6,-6.84,5.3),(-101.,7.53,4.6),(-95.,4.36,3.9),(-91.,-4.52,4.1),
            (-81.,6.11,5.3),(-77.,-5.43,4.4),(-65.,8.9,3.7),(-64.,-9.16,4.7),
            (-48.,18.7,6.),(-56.,-18.7,5.3),(-36.,-11.,5.3),(-31.,5.,4.1),
            (-24.,-4.93,3.5),(-22.,4.57,3.1),(-16.,-7.747,2.8),(-14.65,5.437,2.73),
            (17.,-15.31,3.6),(18.,14.89,3.75)]:
        for i in range(r.randint(23,51)):
            cap=r.uniform(0,tau)
            distance=r.random()**.646
            du,dv=pivoter(rayon*distance,0,cap)
            x,z=pivoter(u+du,v+dv*.764,a)
            w=(.042+.441*r.random()**3)*(1.-distance*.72)
            d=w*r.uniform(.373,.89)
            haut=min(.084,w*r.uniform(.166,.397))
            cle=r.choice(("ardoise","sable","ocre","ardoise"))
            yield cle,x-1280,z+2537,w,d,haut,a+r.uniform(-.84,.49)
    # Ce lot vient en dernier pour conserver les graines des cours.
    yield from faille()


def aiguilles():
    """Du premier filon au débouché du bois. x, z, demi-axes, saillie et angle."""
    # Ruptures inclinées du même banc, qui ne se lit en entier qu'à la sortie.
    r=random.Random(GRAINE+320)
    for x,z,w,d,h,a in (
            (1766.55,-1962.6,1.51,.849,2.214,.38),
            (1768.21,-1961.84,.981,.563,1.76,.46),
            (1758.74,-1955.6,1.41,.671,1.39,.11),
            (1776.35,-1941.14,.62,.48,.972,.58),
            (1800.25,-1917.8,1.53,.61,1.13,.37),
            (1828.16,-1915.61,.78,.62,.52,.174),
            (1860.61,-1879.37,.91,.77,.94,.674),
            (1884.92,-1823.81,1.49,.79,1.29,.274),
            (1901.87,-1786.15,1.83,1.27,4.12,.191),
            (1899.52,-1786.73,1.347,.846,2.32,.497),
            (1902.97,-1784.69,.728,.609,1.78,.372),
            (1912.8,-1784.8,1.739,1.437,6.66,.471),
            (1915.14,-1784.38,1.412,.979,4.54,.532),
            (1916.69,-1783.36,.989,.852,3.98,.293),
            (1912.12,-1786.01,1.194,.84,3.32,.325),
            (1914.49,-1786.11,.814,.623,2.22,.328),
            (1911.38,-1783.86,.712,.762,2.43,.616),
            (1922.18,-1777.46,2.325,1.17,2.13,.444),
            (1925.61,-1775.53,1.624,1.28,1.72,.45),
            (1891.22,-1777.54,2.296,1.245,1.8,.34),
            (1894.34,-1776.15,1.47,1.291,1.36,.21)):
        yield "aiguille",x,z,w,d,h,a
        for i in range(2 if h<2. else 4):
            cap=a+r.uniform(-.381,.319)
            dx,dz=pivoter(r.uniform(-1.3,1.4)*w,r.choice((-1,1))*r.uniform(.82,1.7)*d,a)
            e=w*r.uniform(.369,.764)
            yield "schiste",x+dx,z+dz,e,e*r.uniform(.364,.719),e*r.uniform(.223,.852),cap
    # Débris localisés sur les bas-côtés. L'autre rive reste herbeuse.
    axe=np.array(eperon.sente())
    for i,cote,etendue in (
            (4,-1,3.),(6,1,1.68),(7,1,2.14),(12,-1,1.49),(13,-1,1.16),(17,1,2.4),
            (25,-1,1.53),(29,1,3.41),(31,1,1.8),(39,-1,1.84),(42,-1,2.71),
            (51,-1,2.14),(67,1,2.21),(71,1,1.731),(83,-1,2.16),(92,-1,1.63),
            (95,1,2.83),(97,1,2.73),(98,-1,2.02),(99,1,2.78),(100,-1,2.63),
            (101,-1,2.34),(102,1,2.26)):
        u,v=axe[i+1]-axe[i-1]
        l=hypot(u,v)
        for _ in range(r.randint(12,21)):
            recul=r.uniform(1.47,2.91)
            dx=r.gauss(0.,.61*etendue)
            x,z=axe[i]+np.array([u*dx-v*recul*cote,v*dx+u*recul*cote])/l
            w=r.uniform(.061,.337)
            cle=r.choice(("schiste","schiste","ardoise","sable"))
            yield cle,x,z,w,w*r.uniform(.329,.79),min(.084,w*r.uniform(.214,.543)),r.gauss(.38,.451)


def approche():
    pierres=list(aiguilles())
    x,z,w,d,h,_=np.array([p[1:] for p in pierres]).T
    r=np.maximum(w,d)*1.13
    # Réserver la sente en plus de la route haute. La silhouette des
    # éclats ne dépasse pas les chevilles et ne porte aucun appui.
    libre=eperon.distance(x,z)>r+np.where(h>.09,1.96,1.11)
    for p,ok in zip(pierres,libre):
        if ok: yield p


def pied_eperon():
    """Un paquet incliné sous la lèvre, puis des dalles qui se délitent dans le pré."""
    r = random.Random(490511)
    for x,z,w,d,h,a in (
        (1883.4,-1752.1,3.8,1.94,3.53,.39),
        (1889.2,-1752.6,2.77,2.22,5.94,-.32),
        (1890.8,-1751.2,2.02,1.62,3.81,-.55),
        (1891.8,-1748.3,2.69,1.84,2.32,1.58),
        (1895.2,-1745.9,3.16,1.98,3.18,.73),
        (1896.4,-1747.4,1.68,1.38,1.98,.44),
        (1900.1,-1742.9,4.07,1.93,3.61,.91),
        (1903.7,-1740.2,2.96,2.21,1.56,.93),
        (1909.3,-1738.5,2.04,1.24,2.12,-.17),
        (1893.5,-1751.3,1.38,.94,.87,-.57),
        (1901.7,-1747.3,1.46,1.04,.61,.77),
        (1886.1,-1754.6,1.94,1.17,.92,-.23),
    ):
        yield "schiste",x,z,w,d,h,a
        for i in range(7):
            u,v=pivoter(r.uniform(-w,w),-d*r.uniform(.69,1.62),a)
            e=r.uniform(.31,1.29)*(1.-.094*i)
            yield "ardoise" if i%4==0 else "schiste",x+u,z+v,e,e*r.uniform(.43,.88),e*r.uniform(.39,1.16),a+r.uniform(-.35,.67)
        for i in range(26):
            u,v=pivoter(r.gauss(.0,w*.71),-d*r.uniform(1.,2.74),a)
            e=r.uniform(.065,.377)
            yield "schiste" if i%3 else "ardoise",x+u,z+v,e,e*.58,min(.089,e*.411),a+r.uniform(-1.6,1.6)


def lit_sec():
    """Dépôts en oblique au pied du grès, protégés des deux fronts de rue."""
    r = random.Random(90532)
    a = pi-.59
    for u,v,w,h,cap in (
        (-5.35,-4.43,1.48,.93,-.62),(-5.12,-8.19,1.8,1.02,-.41),
        (-4.2,-10.71,1.23,.67,-.08),(4.33,-5.22,1.41,.63,.36),
        (6.2,-4.63,1.81,1.2,.72),(4.31,5.14,1.52,.68,.44),
        (5.46,8.17,.88,.51,.51),(-4.42,8.7,.74,.36,.15),
        (-5.2,12.53,1.92,.98,-.84),(4.45,13.,1.16,.41,.68),
        (6.42,20.36,2.36,1.21,.17),(-3.85,20.6,1.87,.88,-.17),
    ):
        for j in range(8):
            m=w*r.uniform(.844,1.12)*.807**j
            x,z=pivoter(u*(1.-.054*j),v+r.uniform(-.93,.89),a)
            yield "ardoise" if j%4 else "sable",x-1280,z+2537,m,m*r.uniform(.481,.716),m*h/w,a+pi/2+cap
        for j in range(42):
            b=u*r.uniform(.254,.961)
            if abs(b)<1.36:
                continue
            x,z=pivoter(b,v+r.gauss(.0,1.62),a)
            m=r.uniform(.078,.346)
            yield r.choice(("sable","sable","ardoise","ocre")),x-1280,z+2537,m,.73*m,min(.089,m*.383),a+r.uniform(-1.3,1.3)


class Eboulis:
    def __init__(self):
        self.sol=Terrain()
        self.routes=Parcours()
        self.lots=defaultdict(list)
        self.r=random.Random(GRAINE+14)

    def versant(self,nom,groupes,obstacles,acces,amers,centre):
        # Périmètre enveloppant les éventuelles cassures ajoutées dans Blender.
        for cle,x,z,w,d,h,a in groupes:
            enveloppe=max(w,d)*1.13
            bloc=h>.09
            recul=2.86 if bloc else 1.91
            xx,zz=x+HORUNKA[0],z+HORUNKA[1]
            if hypot(xx,zz)+enveloppe>=4998. or hypot(x-centre[0],z-centre[1])+enveloppe>=147.:
                continue
            if any(hypot(x-u,z-v)<enveloppe+(3.1 if bloc else 1.03) for u,v in amers):
                continue
            if not self.routes.libre(xx,zz,enveloppe,enveloppe,0,recul):
                continue
            if not libre_bati(x,z,enveloppe+(.43 if bloc else .067),obstacles):
                continue
            # Une correction du passage ne redessine pas ses voisins.
            graine=self.r.getrandbits(30)
            if libre_bati(x,z,enveloppe+.067,acces):
                self.lots[nom].append([cle,graine,*arrondir(x,z,w,d,h,a)])

    def composer(self):
        obstacles,acces=abords_rezeru()
        self.portes=list(venelles_rezeru(acces))
        self.versant("Rezeru",rezeru(),obstacles,acces,[PORTAIL,(-1269.,2530.)],(-1238.,2508.))
        self.versant("Eperon",approche(),[],[],[],eperon.CENTRE)
        # Ajouter après le tirage des deux lots pour conserver leurs graines.
        self.versant("Eperon",pied_eperon(),[],[],[(1897.,-1758.)],eperon.CENTRE)
        self.versant("Rezeru",lit_sec(),obstacles,acces,[PORTAIL,(-1269.,2530.)],(-1238.,2508.))

    def relief(self,lot):
        x,z,w,d,h,a=np.array([p[2:] for p in lot],dtype=float).T
        r=np.maximum(w,d)
        dx,dz=r[None,:]*np.array([[0,1,-1,0,0],[0,0,0,1,-1]],float)[:,:,None]
        y=self.sol.altitude(x[None,:]+dx,z[None,:]+dz)
        gx,gz=(y[1]-y[2])/(2*r),(y[3]-y[4])/(2*r)
        bas=np.max(abs(y-y[0]-dx*gx-dz*gz),axis=0)+.243*h+.055*r+.018
        for p,niveau,i,j,b in zip(lot,y[0],gx,gz,bas):
            p.extend(arrondir(niveau,i,j,b))
        x0,z0=(x-r).min(),(z-r).min()
        x1,z1=(x+r).max(),(z+r).max()
        return {"centre":arrondir((x0+x1)/2,(z0+z1)/2),"rayon":round(.5*hypot(x1-x0,z1-z0)+4.,3),
                "pieces":lot,"appuis":int(np.count_nonzero(h>.09))}

    def ecrire(self,dossier):
        self.composer()
        lots={k:dict(self.relief(lot),banque=k.lower()) for k,lot in self.lots.items()}
        doc={"format":"aincrad.rocailles/1","graine":GRAINE,"lots":lots,"portes":self.portes}
        dossier.mkdir(exist_ok=True,parents=True)
        (dossier/"rocailles.json").write_text(json.dumps(doc,ensure_ascii=False,separators=(",",":"))+"\n",
                                              encoding="utf-8",newline="\n")
        for nom,lot in lots.items():
            print(nom,len(lot["pieces"]),"pierres dont",lot["appuis"],"appuis")


if __name__=="__main__":
    Eboulis().ecrire(Path(sys.argv[1]) if len(sys.argv)>1 else MONDE)
