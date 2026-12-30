"""Les vingt niveaux de la Tour sombre. Projet distinct des plans du 001 et du 002."""
from pathlib import Path
from math import sin,cos,tau
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from bois_003 import (preparer,livrer,point,anneau,radial,X,Y,Z,BOIS,LAMPE,
    LAITON,BLOC,FER,GRÈS,melange,limbe,lanterne,GRAVURE,VITRE,ÉTOFFE,ÉMAIL,
    disque,RIVE,VERT,OR)

import json
from itertools import pairwise
from ascension_blender import Niveau,cap,point as sol
from sombre_plan import niveaux,MARCHES,RAYON,AXE,ROOT
from porche_003 import huis,feuillage,NUIT,FONTE,JADE
from maillage import CHAUX


class Sombre(Niveau):
    """Les éléments d'architecture de la tour sont partagés entre les galeries."""
    def porte(self,q,n,numero,haut):
        if numero==0:
            huis(self.decor,q+Z*1.178,-Z)
            self.eclairer(q+Y*2.114-Z*.423,"72ffce",8.6,2.18)
            return
        super().porte(q,n,numero,haut)

    def poser(self,nom,q,angle=0.,taille=1.):
        if nom.startswith("Signature"):
            offrande(self,q,angle)
        else:
            super().poser(nom,q,angle,taille)

    def fabriquer(self):
        if self.p.n==20:
            nef(self)
            colimacon(self)
            barque(self)
        else:
            self.coque()
            self.axes()
            self.repos()
            self.escalier()
            # Les deux fragments de la feuille d'entrée se rejoignent dans
            # la rotonde, au-dessus du garde-corps. La volée reste dégagée.
            t=sol(self.p.axe[-1])+Y*6.047
            v=sol(self.p.sortie)
            u=Y.cross(v)
            for s in (-1,1):
                q=t+u*4.565*s-v*.823
                disque(self.decor,q,v,.857,.163,"2e3449",FER,12)
                feuillage(self.decor,q-v*.123,-v,u,.752,self.col)
        return self


def offrande(g,p,angle):
    """Petits cabinets dans les deux retraits de chaque salle de repos."""
    o=g.decor
    v=point(-sin(angle),0.,cos(angle))
    u=Y.cross(v)
    n=g.p.n
    col=g.col
    orf=g.metal
    q=p+Y*.758
    o.fut(p,q,.982,.683,"394059",GRÈS,8)
    for h in (.18,.686,.846):
        disque(o,p+Y*h,Y,.869,.113,orf if h!=.686 else g.ton,LAITON,10)
    q+=Y*.153
    if n in (1,2,4,12,15,18):
        # Spécimens de la forêt, de la capsule noire à la feuille d'automne.
        for j in range(4+n%3):
            a=radial(j*2.399+n)
            t=q+a*.193+Y*.526
            b=t+a*.466+Y*(.37+(j%3)*.286)
            o.courbe([q,t,b],[.093,.064,.023],orf,LAITON,7)
            for k in (0,1,2):
                r=b.lerp(t,k*.274)
                d=radial(j*2.399+n+k)
                limbe(o,r,d*.423+Y*.317,Y.cross(d)*.243,col if k%2 else g.ton,GRAVURE)
            if n==15:
                for i in range(7):
                    d=radial(i*tau/7)
                    limbe(o,b,d*.257+Y*.174,Y.cross(d)*.111,"c75064",ÉMAIL)
        if n==1: feuillage(o,q+Y*.873+v*.602,v,u,.627,orf)
    elif n in (3,7,10,17):
        # Caisse courbe d'une lyre, d'une gousse ou d'un petit carillon.
        for s in (-1,1):
            o.courbe([q,q+u*.631*s+Y*.456,q+u*.394*s+Y*1.318,q+u*.739*s+Y*1.684],
                     [.216,.143,.098,.064],orf,LAITON,8)
        o.poutre(q-u*.59+Y*1.461,q+u*.59+Y*1.461,.113,orf,LAITON)
        for i in range(-3,4):
            t=q+u*(i*.123)+Y*1.482
            h=.59+(3-abs(i))*.172
            b=t-Y*h
            o.poutre(t,b if n!=3 else q+u*(i*.072)+Y*.142,.024,orf,FER)
            if n!=3:
                o.fut(b,b-Y*.291,.063,.133,col,GRAVURE,9)
                disque(o,b-Y*.284,Y,.154,.048,orf,LAITON,9)
    elif n in (5,6,8,13,16,19):
        # Disques croisés et lentilles dans trois plans.
        q+=Y*.851
        for i in range(3):
            d=radial(angle+i*.913+n*.14)
            anneau(o,q,d,Y,.867-i*.113,.046,orf,LAITON,25)
            o.boule(q+d*(.867-i*.113),(.099,.112,.099),col,LAMPE,8,4)
        o.fut(q-Y*.593,q,.013,.26,col,GRAVURE,7)
        o.fut(q,q+Y*.593,.26,.014,col,GRAVURE,7)
        if n in (5,13):
            disque(o,q,v,.539,.106,col,VITRE,24)
            anneau(o,q,u,Y,.56,.052,orf,LAITON,24)
    elif n==11:
        for i in range(7):
            a=radial(i*.198+n)
            o.bloc(q+Y*(.102+i*.208),(1.174,.202,.761),[VERT,RIVE,NUIT][i%3],BOIS,(Y.cross(a),Y,a))
            o.bloc(q+Y*(.102+i*.208)+a*.381,(.974,.127,.039),"d1b582",ÉTOFFE,(Y.cross(a),Y,a))
    else:
        o.fut(q,q+Y*.824,.344,.735,"416c86",ÉMAIL,16)
        o.fut(q+Y*.824,q+Y*1.372,.735,.289,"548f9f",ÉMAIL,16)
        for y,r in [(.156,.457),(.82,.762),(1.265,.41),(1.36,.349)]:
            anneau(o,q+Y*y,X,Z,r,.063,orf,LAITON,20)
        if n==9:
            for i in range(8):
                t=q+Y*1.368
                o.courbe([t,t+radial(i*.785)*.429+Y*.349,q+radial(i*.785)*.786+Y*.377],
                         [.029,.038,.019],col,GRAVURE,6)
    anneau(o,p+Y*.007,X,Z,1.124,.043,orf,LAITON,20)


def nef(g):
    """Deux files de contreforts séparent le vaisseau et les collatéraux."""
    o=g.decor
    b=g.base
    g.porte(g.bas,-sol(g.p.entree),19,False)
    # Le couloir de départ ouvre sur la grande nef. La trémie accueille
    # les deux tours de la rampe et le plafond du portail à +12,60 m.
    for x,z,w,d,h in [(-10.,68.75,15.,15.5,6.),(0.,38.,52.,46.,11.84),
                      (0.,1.5,52.,27.,18.75)]:
        a=point(x,0.,z)
        contour=[a+X*s*w*.5+Z*t*d*.5 for s,t in ((-1,-1),(-1,1),(1,1),(1,-1))]
        b.face(contour,"65718a",BLOC)
        b.face([t+Y*h for t in reversed(contour)],"293453",GRÈS)
    def mur(x0,z0,x1,z1,h,bas=0.):
        a,b0=point(x0,bas,z0),point(x1,bas,z1)
        b.face([a,b0,point(x1,h,z1),point(x0,h,z0)],"303653",CHAUX)
        if bas==0:
            for y in (.22,.716,h-.28):
                o.poutre(a+Y*y,b0+Y*y,.236,"ac7942" if y==.716 else "515270",LAITON if y==.716 else BLOC)
    for s in (-1,1):
        mur(-10+s*7.5,61.,-10+s*7.5,76.5,6.)
        mur(26*s,-12.,26*s,15.,18.75)
        mur(26*s,15.,26*s,61.,11.84)
    mur(-26.,-12.,26.,-12.,18.75)
    mur(-17.5,76.5,-2.5,76.5,6.)
    mur(-26.,61.,-17.5,61.,11.84)
    mur(-2.5,61.,26.,61.,11.84)
    mur(-17.5,61.,-2.5,61.,11.84,6.)
    # Les baies en retrait rythment le mur derrière la vis. Chaque paire
    # de petites ogives reprend la ligne de la rame et le bleu de la proue.
    for j in range(-3,4):
        t=point(7.19*j,0.,-11.696)
        for s in (-1,1):
            q=t+X*(s*3.427)
            o.fut(q,q+Y*18.76,.496,.289,"526585",GRÈS,9)
            for h in (1.38,4.61,11.88,17.313):
                disque(o,q+Y*h,Y,.544,.171,g.metal,LAITON,10)
            o.courbe([q+Y*10.,q+Y*14.77-X*.51*s,t+Y*17.527],
                     [.216,.228,.341],"6582a3",GRÈS,10)
            for i in range(3):
                x=t+X*s*(.56+.827*i)
                h=14.796-i*1.14
                o.bloc(x+Y*((h+3.1)*.5),(.662,h-3.1,.179),"224974",VITRE)
                o.poutre(x+Y*2.43+Z*.124,x+Y*h+Z*.124,.047,JADE,GRAVURE)
                for k in (-1,1):
                    o.poutre(x+X*.331*k+Y*h,x+Y*(h+1.477),.087,g.metal,LAITON)
        t+=Y*8.01+Z*.378
        disque(o,t,Z,1.95,.258,"254b79",ÉMAIL,26)
        anneau(o,t+Z*.205,X,Y,1.917,.129,g.metal,LAITON,32)
        feuillage(o,t+Z*.198,Z,X,1.624,"79e4df")
        g.eclairer(t+Z*3.846,"5d9ecf",14.527,3.456)
    for s in (-1,1):
        for j in range(3):
            q=point(25.59*s,0.,-7.75+j*8.409)
            o.fut(q,q+Y*18.761,.817,.58,"536387",GRÈS,12)
            for y in (1.2,4.391,9.789,16.466,18.126):
                disque(o,q+Y*y,Y,.947,.267,g.metal,LAITON,14)
            g.eclairer(q+Y*9.163-X*s*4.137,"64b1d1",15.6,3.13)
        g.eclairer(point(9.78*s,14.4,8.),"d6b98a",15.2,2.77)
    g.eclairer(point(-4.83,15.77,3.27),"c1dffe",12.57,2.16)
    # Laisser le dégagement de la vis au-dessus de la travée nord.
    mur(-26.,15.,26.,15.,18.75,11.84)
    for a0,b0 in pairwise(g.p.axe[:g.p.depart+1]):
        a,t=sol(a0),sol(b0)
        v=(t-a).normalized()
        u=Y.cross(v)
        for s in (-1,1): o.poutre(a+u*s*1.068+Y*.034,t+u*s*1.068+Y*.034,.052,OR,LAITON)
        for j in range(max(1,round((t-a).length/5.))):
            g.chevron(a+v*(j+.5)*(t-a).length/max(1,round((t-a).length/5.)),v)
        g.eclairer(a+Y*3.2,g.col,12.473,2.349)
    for j in range(6):
        z=14.75+j*8.404
        for s in (-1,1):
            # La file ouest s'écarte devant le seuil du palier bas.
            p=point(s*(13.741 if j==5 else 11.791),0.,z)
            g.contact.fut(p-Y*.27,p+Y*11.827,1.162,.976,"777777",BLOC,10)
            o.fut(p,p+Y*11.827,1.054,.763,"3d4960",GRÈS,12,nuance=.119)
            for h,r,e in [(0.,1.414,.684),(.731,1.173,.236),(1.824,1.065,.134),(6.37,1.006,.17),
                          (9.13,1.074,.34),(10.05,1.267,.45),(11.119,1.835,.446)]:
                disque(o,p+Y*h,Y,r,e,"755a48" if e>.3 else OR,GRÈS if e>.3 else LAITON,12)
            q=p-X*1.066*s+Y*3.44
            o.poutre(p+Y*4.39,q,.183,OR,LAITON)
            o.poutre(q,q-Y*.262,.071,g.metal,FER)
            lanterne(o,q-Y*1.353,1.578,"87ffff")
            g.eclairer(q-X*s*.713,"68f4ea",12.19,3.682)
            for k in (-1,1):
                v=point(-s*.713,0,k*.46)
                o.courbe([p+Y*5.87,p+Y*9.41+v*1.37,p+Y*11.5+v*5.48],
                         [.473,.298,.186],g.metal,LAITON,10)
            t=point(25.747*s,4.783,z)
            disque(o,t,X,2.76,.333,"48718b",VITRE,18)
            feuillage(o,t-X*.247*s,-X*s,Z,2.479,g.metal)
            for r in (2.12,2.563,2.82): anneau(o,t-X*.323*s,Z,Y,r,.111,OR,LAITON,30)
            g.eclairer(t-X*1.873*s,"6dbffc",10.54,2.48)
            # Une rigole incrustée, affleurante aux deux traversées.
            t=point(s*6.8,.008,z)
            o.bloc(t,(1.472,.016,8.398),JADE,GRAVURE)
            for k in (-1,1): o.bloc(t+X*k*.787,(.094,.027,8.415),OR,LAITON)
            for k in range(5):
                t0=t+Z*k*1.44-Z*3.+Y*.02
                anneau(o,t0,X,Z,.456,.028,"bffff3",LAMPE,16,rayon_v=.634)
            if j<5:
                o.courbe([p+Y*6.63,p+Y*8.943-X*s*2.45,p+Y*10.318-X*s*5.18,point(0.,11.638,z)],
                         [.646,.524,.43,.331],"596377",GRÈS,10)
        if j in (1,3,5):
            q=point(0.,10.516,z)
            for h in range(3): anneau(o,q-Y*h*.59,X,Z,3.74-h*.794,.087,g.metal,LAITON,36)
            for k in range(18):
                v=radial(k*tau/18.)
                t=q+v*3.734
                o.poutre(t+Y*1.334,t-Y*.34,.068,g.metal,LAITON)
                o.fut(t-Y*.302,t-Y*1.293,.209,.017,"90ece0",LAMPE,7)
            g.eclairer(q-Y*1.86,"d9b795",14.918,3.49)
    for s in (-1,1):
        for j in range(5):
            q=point(s*22.87,0.,19.26+j*8.436)
            g.poser("Banc"+str(j%3),q,cap(-X*s))
            g.contact.bloc(q+Y*.416,(1.41,.84,3.148),"777777")
    for j in range(18):
        v=radial(j*tau/18.)
        q=point(0,.026,34.)+v*5.472
        o.poutre(q,q-v*1.61,.12,g.metal,LAITON)
    for r in (3.569,4.12,5.481,5.61): anneau(o,point(0,.013,34.),X,Z,r,.066,g.metal,LAITON,48)

def colimacon(g):
    o=g.lot("Spirale")
    p=sol(AXE)
    o.fut(p,p+Y*18.78,1.56,1.011,"365271",GRÈS,24,nuance=.126)
    g.contact.fut(p,p+Y*18.78,1.562,1.022,"777777",BLOC,24)
    for k in range(10):
        d=radial(k*tau/10)
        o.courbe([p+d*1.63,p+Y*5.36+d*1.396,p+Y*11.87+d*1.273,p+Y*17.64+d*2.568],
                 [.145,.104,.09,.43],g.metal,LAITON,8)
    for h in (.28,1.13,5.1,6.37,10.,12.6,15.46,17.74):
        disque(o,p+Y*h,Y,1.782-.024*h,.277,g.metal,LAITON,24)
        disque(o,p+Y*(h+.193),Y,1.76-.024*h,.058,g.col,LAMPE,24)
    for k in range(16):
        d=radial(k*tau/16.)
        o.courbe([p+Y*14.+d*1.13,p+Y*17.349+d*2.229,p+Y*18.388+d*7.52],
                 [.178,.614,.239],g.metal,LAITON,9)
        q=p+Y*17.53+d*6.166
        o.poutre(q-Y*.13,q+Y*1.257,.068,g.metal,FER)
        lanterne(o,q-Y*1.124,1.48,"baedff")
    # Les contacts emploient de vrais trapèzes de pente au lieu d'un tube.
    # Les pointes de laiton se trouvent sur le bord haut de chaque degré.
    for j in range(MARCHES+1):
        a=tau*j/48.
        u=X*cos(a)-Z*sin(a)
        h=12.6*j/MARCHES
        q=p+u*RAYON+Y*h
        b,t=q-u*1.84,q+u*1.84
        if j:
            # La face de contact est continue, les marches sont horizontales.
            for tri in ([avant_b,avant_t,t],[avant_b,t,b]):
                g.contact.face(tri,"777777",BLOC)
            plancher=[point(l.x,h-.041,l.z) for l in [avant_b,avant_t,t,b]]
            o.face(plancher,melange("959eb9",g.r.uniform(.835,1.13)),GRÈS)
            o.face([l-Y*.316 for l in reversed(plancher)],"46546e",BLOC)
            for k in range(4):
                x,y=plancher[k-1],plancher[k]
                o.face([x,y,y-Y*.316,x-Y*.316],"505875",BLOC)
            o.poutre(plancher[0]+Y*.014,plancher[1]+Y*.014,.068,OR if j%4 else g.col,LAITON if j%4 else LAMPE)
            for ancien,actuel in [(avant_b,b),(avant_t,t)]:
                g.contact.face([ancien-Y*.277,actuel-Y*.277,actuel+Y*1.104,ancien+Y*1.104],"777777",BLOC)
                for hauteur,ep,col in [(.092,.161,NUIT),(.522,.069,g.metal),(1.066,.136,g.metal)]:
                    o.poutre(ancien+Y*hauteur,actuel+Y*hauteur,ep,col,LAITON if hauteur>.3 else GRÈS)
        if j%2==0:
            for r in [b,t]:
                o.fut(r-Y*.229,r+Y*1.116,.081,.067,FONTE,FER,8)
                disque(o,r+Y*.913,Y,.116,.153,OR,LAITON,9)
                if j%12==0:
                    lanterne(o,r+Y*1.113,1.135,"9dfaeb")
        if j%12==0:
            g.eclairer(q+u*.749+Y*2.371,"84f9f1",7.82,2.1)
            o.poutre(p+Y*max(.161,h-.971),b-Y*.249,.257,g.metal,LAITON)
        if j%6==1:
            t0=q-u*1.552
            disque(o,t0+Y*.109,Y,.111,.042,g.col,LAMPE,9)
        avant_b,avant_t=b,t
    t=point(0.,12.6,AXE[1])
    q=point(0.,12.6,-1.647)
    for obj in [g.contact,o]:
        obj.face([t-X*1.84,t+X*1.84,q+X*1.84,q-X*1.84],"adaabc",GRÈS)
    o.bloc((t+q)*.5-Y*.254,(3.692,.47,8.337),NUIT,BLOC)
    for i in (-1,1):
        a,b=t+X*1.84*i,q+X*1.84*i
        g.contact.face([a-Y*.26,b-Y*.26,b+Y*1.14,a+Y*1.14],"777777",BLOC)
        for h in (.076,.483,1.048): o.poutre(a+Y*h,b+Y*h,.119,g.metal,LAITON)
        for j in range(6):
            s=a.lerp(b,j/5.)
            o.poutre(s-Y*.087,s+Y*1.116,.146,"33435b",FER)
            disque(o,s+Y*1.107,Y,.12,.166,g.metal,LAITON,8)
        o.poutre(q+X*1.298*i+Y*.02,t+X*1.298*i+Y*.02,.062,OR,LAITON)


def barque(g):
    """Le dernier battant reste fermé. Un navire en relief marque le 004."""
    o=g.lot("Barque")
    p=point(0.,12.6,-1.497)
    g.contact.bloc(p-Z*.211+Y*2.116,(5.511,5.652,.759),"777777")
    o.bloc(p-Z*.827-Y*3.921,(5.362,17.402,1.267),NUIT,BLOC)
    g.contact.bloc(p-Z*.827-Y*6.301,(5.362,12.631,1.267),"777777")
    for h in (.33,1.114,4.78,8.919,12.423):
        o.bloc(point(0,h,p.z-.868),(5.756,.238,1.671),g.metal,LAITON)
    o.bloc(p+Y*2.291-Z*.263,(4.71,4.583,.441),"414968",GRÈS)
    for s in (-1,1):
        t=p+X*2.271*s
        o.fut(t,t+Y*4.63,.454,.336,"717087",GRÈS,10)
        for h in (.42,1.039,3.994,4.512): disque(o,t+Y*h,Y,.493,.246,g.metal,LAITON,10)
        o.poutre(t+Y*1.713,t+Y*1.713+Z*.634,.14,g.metal,LAITON)
        lanterne(o,t+Y*1.732+Z*.56,1.49,"83eeee")
        q=p+X*.933*s
        o.bloc(q+Y*2.197,(1.842,4.4,.267),"657888",GRÈS)
        for k in range(4):
            t=q+Y*(.171+1.236*k)+Z*.174
            o.bloc(t,(1.754,.147,.117),"b58653",LAITON)
            for x in (-.683,.686): disque(o,t+X*x+Z*.109,Z,.061,.083,OR,LAITON,7)
        anneau(o,q-X*.668*s+Y*.982+Z*.272,X,Y,.159,.036,OR,LAITON,15)
    o.bloc(p+Y*4.709,(5.991,.816,1.416),"687184",GRÈS)
    for i in range(4):
        t=p+Y*4.716+Z*.74+X*((i-1.5)*.303)
        o.poutre(t+Y*.206,t-Y*.206,.118,g.col,LAMPE)
    q=p+Y*2.305+Z*.287
    disque(o,q,Z,1.415,.117,"223451",ÉMAIL,42)
    for r in (1.187,1.406,1.561):
        anneau(o,q+Z*.112,X,Y,r,.043,OR,LAITON,40)
    # Proue relevée, franc-bord et pale d'aviron dans les vagues.
    for j in range(3):
        vague=[q+X*((i-8)*.119)+Y*(-.573-j*.133+sin(.947*i+j)*.067)+Z*.194 for i in range(17)]
        o.courbe(vague,[.041]*17,g.col if j%2==0 else JADE,GRAVURE,6)
    coque=q+Z*.149
    o.face([coque-X*1.178+Y*.21,coque-X*.623-Y*.462,coque+X*.654-Y*.462,coque+X*1.112+Y*.133,coque-Y*.062],"ba6848",ÉMAIL)
    for j in (0,1):
        cote=[q+X*x+Y*(y-j*.136)+Z*.217 for x,y in [(-1.081,.161),(-.74,-.133),(0.,-.23),(.631,-.146),(1.063,.151)]]
        o.courbe(cote,[.051]*5,OR,LAITON,8)
    q+=Z*.309
    o.poutre(q-X*.612+Y*.786,q+X*.77-Y*.65,.063,"f1c778",BOIS)
    o.poutre(q+X*.662-Y*.527,q+X*.847-Y*.72,.122,OR,LAITON)
    disque(o,q+Y*.668,Z,.257,.081,"79e9ed",GRAVURE,16)
    g.eclairer(p+Y*2.744+Z*2.326,"b2f3ff",9.317,3.7)


def main():
    mat=preparer()
    lots={}
    d={"format":"aincrad.sombre/1","niveaux":{}}
    for p in niveaux():
        g=Sombre(p).fabriquer()
        d["niveaux"][str(p.n)]=g.d
        lots[p.id]=[o.finir(mat) for o in g.objets if o.faces]
        print(p.id,p.titre,sum(map(len,g.d["motifs"].values())),"poses",flush=True)
        del g
    livrer("TourSombre","sombre",lots,(-1080.,4140.,92.),137.,("Contacts",))
    sortie=Path(sys.argv[sys.argv.index("--")+1]) if "--" in sys.argv else ROOT
    monde=sortie/"jeu/monde"
    monde.mkdir(parents=True,exist_ok=True)
    (monde/"sombre.json").write_text(json.dumps(d,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
