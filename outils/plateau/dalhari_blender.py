"""Blender 4.5. Failles, deux surplombs et les deux cours des ruines orientales."""
from __future__ import annotations

from collections import defaultdict
import json
from math import cos, sin, tau, pi, ceil, atan2
from pathlib import Path
import random
import sys
from mathutils import Vector as V

sys.path.insert(0,str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT, limbe, surface_pierre
from levre_blender import GENEVRIERS, crete, planter
from vestiges_blender import Porche
from passages_lisieres import lisiere, tambour
from abris_blender import niche, couvrir
from eclats_blender import diaclases, eboulis_mur, pied_defile
from maillage import (Lot, X, Y, Z, rotation, melange, rgb, ROC, GRÈS, ARDOISE, LAITON, PLEIN,
                       TRONC, MOUSSE, CUIVRE, BLOC)

NUANCES = {
    "schiste":("656964","818681","686f73","858c87"),
    "gris":("878886","93968d","7e8582","8b8b83","6d7278"),
    "defile":("656974","7f8487","666c76","747a80"),
    "eboulis":("aca082","a99978","9f9981","958875"),
    "ardoise":("696c77","535862","65645d","717886"),
    "rouille":("ab876b","b5997a","9c735d","8b6a57","ad886d"),
}
CALCAIRE = ("c1bba1","b3aa8e","ada68e","bdb79f","b2b299")
FERN = ("70813c","557340","476438","749348")
BRONZE, VERDIGRIS = "c49964","59887c"


def strate(o,r,g,p,w,d,h,a,fin):
    """Chaque banc a ses propres cassures. La semelle déborde dans le terrain."""
    u,_,v = rotation(a)
    k = r.choice(NUANCES[g])
    n = r.randrange(7,11)
    az = r.uniform(0,tau)
    sommets = []
    biais = r.uniform(-.135,.135)
    oblique = r.uniform(-.15,.22)
    pivot = r.uniform(-.16,.16)
    for i in range(n):
        t = az+(i+r.uniform(-.16,.16))*tau/n
        c,s = cos(t),sin(t)
        if g in ("schiste","gris","defile"):
            c = (1 if c>0 else -1)*abs(c)**.73
            s = (1 if s>0 else -1)*abs(s)**.73
        sommets.append((c*r.uniform(.83,1.04),s*r.uniform(.78,1.04),r.uniform(-.061,.061)))
    coupe = r.uniform(.28,.65)
    cols = [
        (-.05,1.,.51),
        (coupe,r.uniform(.81,1.06),.83),
        (r.uniform(.739,.863),r.uniform(.65,.94),.95),
        (1.,r.uniform(.39,.68),1.08),
    ]
    if g in ("defile","schiste"):
        cols[1] = (coupe,r.uniform(.71,.91),.73)
        cols[2] = (.84,r.uniform(.79,.99),.94)
    if g in ("eboulis","ardoise"):
        cols[2] = (.87,r.uniform(.6,.81),.89)
    anneaux = []
    for j,(f,q,clart) in enumerate(cols):
        anneau = []
        for i,(c,s,defaut) in enumerate(sommets):
            y=(f+f*(oblique*c+defaut)+r.uniform(-.031,.031))*h
            x=w*(q*c+biais*f+r.uniform(-.051,.051))
            z=d*(q*s+pivot*f+r.uniform(-.046,.046))
            anneau.append(p+u*x+v*z+Y*y)
        anneaux.append(anneau)
    # Un gros plan de la gorge ou des ruines découvre les pans transversaux.
    x,_,z=p+o.centre
    if ((g=="defile" and abs(x-2371)<50 and abs(z+1194)<77) or
            (abs(x-5189)<126 and abs(z+1821)<65 and h>4.)):
        lignes=diaclases(list(zip(*anneaux)),round(317.*x+278.*z),p,2.7,min(1.46,h*.13))
        anneaux=list(zip(*lignes))
        n=len(lignes)
    # La masse et les cassures principales gardent la même empreinte à distance.
    palette = [r.uniform(.772,1.176) for _ in range(n)]
    detail=random.Random(r.getrandbits(30))
    for j in range(len(anneaux)-1):
        for i in range(n):
            bas,haut=anneaux[j:j+2]
            b,c = bas[i-1],haut[i-1]
            e,f = haut[i],bas[i]
            k1 = palette[i]*cols[j][2]
            k2 = palette[i]*cols[j+1][2]
            t1,t2 = melange(k,k1),melange(k,k2)
            if fin and j>=1 and detail.random()<.77:
                t = detail.uniform(.16,.76)
                delta = ((b+c+e+f)*.25-p)
                delta.y=0
                delta.normalize()
                delta*=min(.23,w*.052)*detail.uniform(.28,1.)
                q1 = b.lerp(c,t)
                q2 = f.lerp(e,t)
                # Enfoncer les deux coins d'une écaille sans ouvrir le flanc.
                a1 = q1.lerp(q2,.068)+delta
                a2 = q2.lerp(q1,.081)+delta
                a3 = a2.lerp(e,.17)+delta*.44
                a4 = a1.lerp(c,.13)+delta*.66
                o.face([b,a1,a2,f],mat=ROC,tons=(t1,t1,t1,t1))
                o.face([a1,a4,a3,a2],melange(k,k1*.73),ROC)
                o.face([a4,c,e,a3],mat=ROC,tons=(t1,t2,t2,t1))
                o.face([b,c,a4,a1],melange(k,k1*.9),ROC)
                o.face([a2,a3,e,f],melange(k,k2*.85),ROC)
            else:
                o.face([b,c,e,f],mat=ROC,tons=(t1,t2,t2,t1))
    o.face(anneaux[0],melange(k,.44),ROC)
    # Couronne disjointe, le dessus garde ses pentes individuelles.
    pic = sum(anneaux[-1],V())/n+Y*h*.044
    for i in range(n):
        o.face([pic,anneaux[-1][i],anneaux[-1][i-1]],melange(k,palette[i]),ROC)


def ramille(o,r,p,u,v,long):
    """Petits filets de racines accrochés aux ressauts et aux pierres fendues."""
    n=max(5,int(long*5))
    points=[p]
    for j in range(1,n+1):
        b=j/n
        points.append(p+u*(.177*sin(b*6.4)+.04*sin(j*3.1))+v*(.13*sin(b*2.7)) -Y*(b*long))
    o.courbe(points,[.023*(1-.79*j/n) for j in range(n+1)],"6f5635",TRONC,5)
    for j in range(1,n+1):
        for signe in (-1,1):
            if r.random()<.26:
                continue
            c=r.choice(FERN)
            q=points[j]
            t=r.uniform(.097,.245)*(1-.55*j/n)
            a=u*(signe*t)+v*r.uniform(.016,.143)-Y*r.uniform(.05,.18)
            b=(u*.3+Y)*t*.48
            pts=[q,q+a*.43+b,q+a*1.04,q+a*.43-b]
            limbe(o,pts,c)


def lauze(o,r,p,u,v,l,d,teinte):
    """Lit, arêtes émoussées, deux épaufrures indépendantes par coin."""
    a,b=l*.5,d*.5
    k=min(.19,a*.38,b*.37)
    e=[r.uniform(.022,k) for _ in range(8)]
    bord=((-a,-b+e[0]),(-a,b-e[1]),(-a+e[2],b),(a-e[3],b),
          (a,b-e[4]),(a,-b+e[5]),(a-e[6],-b),(-a+e[7],-b))
    plat=[p+u*(x*.976)+v*(z*.957) for x,z in bord]
    chanfrein=[p+u*x+v*z-Y*r.uniform(.017,.036) for x,z in bord]
    pied=[q-Y*.204 for q in chanfrein]
    o.face(plat,teinte,GRÈS)
    for i,coin in enumerate(plat):
        o.face([plat[i-1],chanfrein[i-1],chanfrein[i],coin],melange(teinte,1.08),GRÈS)
        o.face([chanfrein[i-1],pied[i-1],pied[i],chanfrein[i]],melange(teinte,.65),GRÈS)


def rose(o,p):
    """Rose de pierre au ras du sol. Le long rayon pointe vers Tolbana."""
    def radial(a):
        return X*cos(a)+Z*sin(a)
    def disque(r,y1,y2,teinte,mat):
        o.fut(p+Y*y1,p+Y*y2,r,r-.006,teinte,mat,56)
    disque(1.33,-.105,.0,"88816c",GRÈS)
    disque(1.264,.0,.009,"758d82",CUIVRE)
    disque(1.214,.009,.014,"3d5554",GRÈS)
    disque(1.06,.014,.017,"8a9b90",GRÈS)
    vers=atan2(-3083.+1494.-4*sin(-.23),200.+3110.-4*cos(-.23))
    for j in range(48):
        a=vers+tau*j/48
        u,v=radial(a),radial(a+pi*.5)
        l=.142 if j%6==0 else .078 if j%2==0 else .042
        o.bloc(p+u*(1.189-l*.5)+Y*.017,(l,.007,.026 if j%6==0 else .013),
               "ead491" if j%6==0 else "93b8a2",LAITON,(u,Y,v))
    for j in range(16):
        a=vers+tau*j/16
        u,v=radial(a),radial(a+pi*.5)
        l=1.008 if j==0 else .914 if j%4==0 else .832 if j%2==0 else .523
        q=p+Y*.031
        b=p+Y*.021+u*.285
        c=p+Y*.019+u*l
        # Les deux pans de métal ont des patines différentes.
        o.face([q,b+v*.055,c],"e8bd6b" if j==0 else "ad996b" if j%2==0 else "5d8279",LAITON)
        o.face([q,c,b-v*.055],"49655f" if j%2==0 else "38645f",CUIVRE)
    disque(.286,.021,.028,"40545b",CUIVRE)
    disque(.236,.028,.033,"b9a375",LAITON)
    disque(.147,.033,.039,"5c9484",CUIVRE)


def belvedere(o,p,u,v,fin):
    r=random.Random(74148)
    # Neuf assises orientées sur le seuil. Le relief de la V2 est presque
    # plat ici. La hauteur cumulée des neuf lits reste inférieure à 9 cm.
    for j in range(9):
        haut=.084-j*.008
        centre=p+v*(6.54+j*1.01)+Y*haut
        l=6.06+(.09 if j%2 else -.07)
        if fin:
            xs=[-l*.5,-l*.5+r.uniform(.94,1.67),r.uniform(-.29,.29),l*.5-r.uniform(.9,1.79),l*.5]
            for i,(a,b) in enumerate(zip(xs,xs[1:])):
                ton=melange(CALCAIRE[(i+2*j)%5],r.uniform(.582,.766))
                lauze(o,r,centre+u*(.5*(a+b))-Y*r.uniform(.0,.006),u,v,b-a-.021,.989,ton)
        else:
            o.bloc(centre-Y*.27,(l,.54,1.01),CALCAIRE[j%5],GRÈS,(u,Y,v))
    # Reprendre la rotation du terre-plein portée sur le plan de la V2.
    i,_,k=rotation(-.23)
    centre=p+X*7.-Z*11.+i*4.
    if not fin:
        o.bloc(centre-Y*.22,(11.69,.506,7.86),"93907a",GRÈS,(i,Y,k))
        o.fut(centre-Y*.18,centre+Y*.061,1.31,1.31,"88816c",GRÈS,24)
        return
    o.bloc(centre-Y*.098,(11.64,.204,7.84),"655d4d",GRÈS,(i,Y,k))
    for j in range(8):
        xs=[-5.844]+[n*1.461+r.uniform(-.42,.42) for n in range(-3,4)]+[5.844]
        for x,(a,b) in enumerate(zip(xs,xs[1:])):
            q=centre+i*(.5*(a+b))+k*((j-3.5)*.981)
            hue=melange(CALCAIRE[(2*x+3*j)%5],r.uniform(.493,.674))
            if x in (0,7) or j in (0,7):
                hue=melange("879891",r.uniform(.7,1.0))
            lauze(o,r,q+Y*r.uniform(.021,.033),i,k,b-a-.023,.962,hue)
    rose(o,centre+Y*.036)
    for ex,ez in [(-6.48,2.1),(-6.56,.64),(-6.84,-.36),(-5.09,4.52),(-3.85,4.41),
                  (-1.71,4.64),(-.58,4.5),(1.2,-4.48),(.56,-4.65),(3.83,-4.7)]:
        lauze(o,r,centre+i*ex+k*ez,i,k,.75,.66,"968b75")


def grotte(o,r,p,a,fin,dalles):
    u,_,v = rotation(a)
    haut = cos(a)<0
    h=4.12 if haut else 5.26
    debut=len(o.sommets)
    niche(o,p,u,v,h,haut)
    # Grands pans inclinés dans un anneau irrégulier, sans jambage maçonné.
    for j in range(17):
        angle = j*pi/16
        b = p+u*(cos(angle)*5.31)+Y*(1.12+sin(angle)*(h-.92))-v*1.52
        t = r.uniform(1.43,2.25)
        b-=Y*(r.uniform(.49,.84) if j not in (0,1,15,16) else 2.45)
        strate(o,r,("gris","schiste","defile")[j%3],b,t,r.uniform(2.84,4.52),
               r.uniform(2.88,4.57) if j not in (0,1,15,16) else 5.4,a+r.uniform(-.193,.193),fin)
    # Un linteau naturel recouvre le retrait. Le fond reste fermé même à contre-jour.
    strate(o,r,"gris",p-v*4.83+Y*(h-.2),7.8,5.08,4.87,a-.02,fin)
    for j in [-1,1]:
        strate(o,r,"schiste",p+u*(j*6.22)-Y*1.16-v*2.49,2.62,5.3,h+3.1,a+.12*j,fin)
    # Le fond se dérobe derrière deux bancs inclinés et des graviers.
    # Leur ordre et leurs dimensions sont communs aux deux distances.
    g=random.Random(8261 if haut else 68553)
    for i in range(9):
        x=(i-4)*.819
        q=p+u*x-v*(5.419+g.uniform(-.234,.413))-Y*.43
        w=g.uniform(.717,1.42)
        lh=g.uniform(1.932,3.126)+x*(.296 if haut else -.254)
        strate(o,g,"gris" if haut else "ardoise",q,w,g.uniform(.71,1.061),lh,a+g.uniform(-.4,.51),fin)
    for k in (-1,1):
        for i in range(7):
            x=k*g.uniform(3.622,5.092)
            z=g.uniform(.716,3.148)
            q=p+u*x+v*z-Y*.173
            if haut:
                strate(o,g,"schiste",q,1.15,.867,g.uniform(.408,.924),a-.461*k,fin)
            else:
                strate(o,g,"gris",q,.762,.791,g.uniform(.56,1.92),a+.988,fin)
    if haut:
        belvedere(dalles,p,u,v,fin)
    if not fin:
        return
    ancrer=couvrir(o,p,u,v,h,haut,debut)
    lisiere(o,p,u,v,h,haut,ancrer)
    for i in range(10):
        b=pi*(i+r.uniform(.12,.83))/10
        q=p+u*(cos(b)*5.52)+Y*(sin(b)*(h-1)+2.23)+v*1.57
        pied=ancrer(q,v,2.38)
        if pied is not None:
            ramille(o,r,pied,u,v,r.uniform(.6,1.69 if haut else 2.71))
    for i in range(82):
        x,z=r.uniform(-4.3,4.3),r.uniform(-.56,5.65 if haut else 10.1)
        w=r.uniform(.034,.17)
        if abs(x)>3.27:
            w*=1.68
        o.boule(p+u*x+v*z-Y*.013,(w,w*.46,w*.77),r.choice(CALCAIRE),ROC,6,3)


def mur(o,r,p,w,d,h,a,fin,graine):
    u,_,v=rotation(a)
    n=max(2,round(h/.633))
    tons=[r.choice(CALCAIRE) for _ in range(n)]
    # Les rangées érodées ne s'arrêtent pas toutes sur le même joint vertical.
    brise=random.Random(graine+24391)
    lierre=random.Random(graine+51577)
    coupe=brise.choice((-1,1))
    pente=brise.uniform(.35,.91)
    eboulis_mur(o,graine,fin,p,w,d,h,a)
    taille=h/n
    if not fin and n>3:
        o.bloc(p+Y*taille*(n-3)*.5,(2*w,taille*(n-3),2*d),tons[0],BLOC,(u,Y,v))
    for i in range(n):
        taille=h/n
        inc = -.047 if i==n-1 else .018
        x1=-w+inc
        l=0
        while x1<w-.12:
            x2=min(w,x1+(1.08 if i%2==0 and l==0 else r.uniform(1.28,2.11)))
            if x2>w-.57:
                x2=w
            for signe in [-1,1]:
                y=taille*(i+.48)
                milieu=(x1+x2)*.5
                bord=.5+.5*coupe*milieu/w
                perte=min(n-1,int((bord*pente+.173+.114*signe)*min(n*.62,2.98)))
                if i>=n-perte:
                    continue
                dernier=i==n-1-perte
                rogne=brise.uniform(.062,.35) if dernier else .0
                recul=brise.uniform(-.174,.097) if dernier else brise.uniform(-.041,.039)
                q = p+Y*(y-rogne*taille*.5)+u*milieu+v*(signe*(d*.5+recul))
                dimensions=(max(.096,x2-x1-.034),taille*(1.-rogne)-.018,d-.012)
                ton=melange(tons[i],brise.uniform(.71,1.11))
                axes=rotation(a+(brise.uniform(-.143,.127) if dernier else .0))
                if not fin and i<n-3:
                    continue
                if fin:
                    o.taille_douce(q,dimensions,ton,GRÈS,axes,1,.082 if dernier else .039)
                    if dernier and q.y>p.y+1. and lierre.random()<.54:
                        # Les touffes suivent le joint de la pierre réellement
                        # posée, y compris les claveaux qui ont basculé.
                        ex,_,ez=axes
                        depart=q+ez*(signe*(dimensions[2]*.5-.061))+Y*(dimensions[1]*.5-.026)
                        for k in range(lierre.randrange(3,8)):
                            pos=depart+ex*(dimensions[0]*lierre.uniform(-.39,.39))
                            t=lierre.uniform(.077,.191)
                            o.boule(pos,(t*1.41,t*.57,t),lierre.choice(("798e4a","607541","768d53")),MOUSSE,7,4)
                            if k<3:
                                ramille(o,lierre,pos+ez*signe*.073,ex,ez*signe,lierre.uniform(.56,min(3.21,h)))
                else:
                    o.bloc(q,dimensions,ton,GRÈS,axes)
            x1=x2
            l+=1


def colonne(o,r,p,h,a,fin):
    u,_,v=rotation(a)
    n=14 if fin else 9
    o.bloc(p+Y*.326,(3.91,.714,3.91),CALCAIRE[0],GRÈS,(u,Y,v))
    o.fut(p+Y*.67,p+Y*1.08,1.94,1.61,"a29c84",GRÈS,n)
    o.fut(p+Y*1.074,p+Y*1.244,1.68,1.53,CALCAIRE[3],GRÈS,n)
    sec=max(1,ceil(h-1.24))
    for j in range(sec):
        t=1.24+(h-1.24)*(j/sec)
        f=1.24+(h-1.24)*((j+1)/sec)
        o.fut(p+Y*t,p+Y*(f-.018),1.41-.041*t,1.39-.041*f,r.choice(CALCAIRE),GRÈS,n,
              nuance=.071,angle=a)
    if h>8.:
        for y,z,b,c in [(0,.26,1.12,1.47),(.26,.45,1.52,1.52),(.46,.79,1.56,1.71)]:
            o.fut(p+Y*(h+y-.021),p+Y*(h+z),b,c,VERDIGRIS if y==.26 else CALCAIRE[2],
                  CUIVRE if y==.26 else GRÈS,n)
        o.bloc(p+Y*(h+.918),(3.8,.268,3.8),CALCAIRE[0],GRÈS,(u,Y,v))
    elif fin:
        for j in range(4):
            q=p+u*r.uniform(-.7,.7)+v*r.uniform(-.68,.67)+Y*(h-.326)
            strate(o,r,"eboulis",q,.59,.79,r.uniform(.4,.99),a+.24*j,True)
    if not fin:
        return
    for i in range(n):
        b=tau*(i+.5)/n+a
        d=X*cos(b)+Z*sin(b)
        o.fut(p+d*1.284+Y*1.225,p+d*(1.35-h*.041)+Y*(h-.12),.112,.083,
              CALCAIRE[1],GRÈS,5)
        if i%3==0:
            ramille(o,r,p+d*(1.439-h*.041)+Y*(h-.089),Y.cross(d),d,min(h-1.,r.uniform(1.07,5.48)))
    tambour(o,p,h,a)


def arc(o,r,p,haut,fin,dalles):
    debut=len(o.sommets)
    porche=Porche(o,p,haut,fin,dalles)
    porche.batir()
    u,v=porche.u,porche.v
    for k in (-1,1):
        q=porche.lieu(7.91*k,0.,2.36)
        h=8.85 if haut else (6.91 if k==1 else 4.65)
        colonne(o,r,q,h,porche.seuil.angle,fin)
    # Les petits éclats se prennent dans les derniers blocs. Le premier
    # rang de pierres reste en retrait de la zone de reprise du marcheur.
    gravats=random.Random(632041 if haut else 19336)
    y=.0845-porche.seuil.hauteur*porche.seuil.marches
    for j in range(13):
        x=(j-6)*.481
        q=porche.lieu(x,y-.206,-4.71+gravats.uniform(-.146,.053))
        strate(o,gravats,"ardoise" if haut else "eboulis",q,
               gravats.uniform(.347,.737),.624,gravats.uniform(.521,1.437),j*.931,fin)
    if not haut:
        for i in range(9):
            q=porche.lieu(-10.131+i*.588,-.227,4.217+.436*sin(i*.962))
            strate(o,gravats,"eboulis",q,.762,.672,gravats.uniform(.314,.972),i*.617,fin)
    if not fin:
        return
    ancrer=surface_pierre(o,debut)
    porche.rocaille(ancrer)
    def lierre(q,u,v,long):
        pied=ancrer(q,v,.58,.023)
        if pied is not None:
            ramille(o,r,pied,u,v,long)
    for k in (-1,1):
        for j in range(6):
            q=porche.lieu(k*r.uniform(5.496,10.168),4.606,1.552)
            lierre(q,u,v,r.uniform(1.32,4.14))
        for j in range(9):
            q=porche.lieu(k*10.622,5.127,-5.511+j*.824)
            lierre(q,v,k*u,r.uniform(.81,3.924))
        for j in range(8):
            q=porche.lieu(k*r.uniform(1.937 if haut else .039,3.636),3.939,-7.172)
            lierre(q,-u,-v,r.uniform(1.45,3.923))
    for j in (1,3,7,9,13,16,19,21):
        if haut and 5<=j<15: continue
        a=pi*(j+.53)/23
        q=porche.lieu(5.63*cos(a),2.52+6.041*sin(a),1.597)
        lierre(q,u,v,r.uniform(.732,2.427))


def produire():
    doc=json.loads((ROOT/"jeu/monde/dalhari.json").read_text(encoding="utf-8"))
    mats=preparer()
    lots=defaultdict(list)
    for nom,lot in doc["lots"].items():
        x,z=lot["centre"]
        centre=V((x,0,z))
        for fin in (True,False):
            groupe="Silhouettes" if not fin else "Seuils" if not nom.startswith("Plaque") else "Corniches"
            o=Lot(nom if fin else "Loin_"+nom,centre,groupe=groupe)
            dalles=o if fin else Lot("Pas_"+nom,centre,groupe="Silhouettes")
            front=[]
            for genre,graine,x,y,z,w,d,h,a in lot["pieces"]:
                r=random.Random(graine)
                p=V((x,y,z))-centre
                if genre=="levre":
                    crete(o,r,graine,p,w,d,h,a,fin,NUANCES["gris"])
                    if graine in GENEVRIERS:
                        front.append(graine)
                elif genre in NUANCES:
                    strate(o,r,genre,p,w,d,h,a,fin)
                elif genre=="porche":
                    grotte(o,r,p,a,fin,dalles)
                elif genre=="bastion":
                    mur(o,r,p,w,d,h,a,fin,graine)
                elif genre=="colonne":
                    colonne(o,r,p,h,a,fin)
                elif genre in ("arc","haut"):
                    arc(o,r,p,genre=="haut",fin,dalles)
                else:
                    raise ValueError(genre)
            if nom=="Plaque_093":
                pied_defile(o,fin)
            planter(o,front,fin)
            if not fin and dalles.faces:
                lots["silhouettes"].append(dalles.finir(mats))
            objet=o.finir(mats)
            lots[lot["banque"] if fin else "silhouettes"].append(objet)
    livrer("Dalhari","dalhari",lots,lots["grotte"][0].location,35.)


if __name__=="__main__":
    produire()
