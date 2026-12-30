"""Jardins aériens, ressauts et cônes proches de la prairie. Unités métriques."""
from __future__ import annotations

from collections import defaultdict
import json
from math import cos, sin, tau, pi, sqrt
from pathlib import Path
import random
import sys
from mathutils import Vector as V

sys.path.insert(0,str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT, radial, anneau
from armatures_blender import armature
from landes_blender import prairie, astre
from pavillons_blender import opale, lancettes, intrados, treille, pendants, gradins_orbite
from dalhari_blender import strate
from ressauts_blender import ressaut
from maillage import (Lot, X, Y, Z, rotation, melange, LAITON, PLEIN, GRÈS, BOIS,
                       LIMBE, CUIVRE, BLOC, ÉTOFFE, FER, LAMPE, CHAUX, TUILE)

OR, BRUN, VERT, AZUR = "e8b769", "87553c", "548477", "476c82"
PIERRE, IVOIRE, APLOMB, CREME = "c1b994","f1dba9","425467","ded3b6"


def clocheton(o,r,p,h,base,detail,teinte):
    # La coiffe de cuivre s'incurve jusqu'à l'épi, avec joint debout au pli.
    n=12 if detail else 8
    for y,z,b,c,ton,mat in [
        (0,.078,1.21,.97,PIERRE,BLOC),(.078,.26,1.,1.,CREME,CHAUX),
        (.26,.31,1.12,1.06,VERT,CUIVRE),(.31,.67,.91,.84,CREME,GRÈS),
        (.67,.701,1.08,1.14,OR,LAITON),(.701,.807,1.27,.727,teinte,CUIVRE),
        (.807,.933,.727,.189,teinte,CUIVRE),(.933,1.04,.189,.009,OR,LAITON)]:
        o.fut(p+Y*y*h,p+Y*z*h,base*b,base*c,ton,mat,n,nuance=.044)
    if not detail:
        return
    lancettes(o,p,h,base,teinte,n)
    for i in range(n):
        o.courbe([p+Y*h*y+radial(i*tau/n)*base*w for y,w in [(.701,1.27),(.807,.727),(.933,.189)]],
                 max(.026,.017*base),"93b6a1",CUIVRE,5)
    o.boule(p+Y*h*.967,(.18,.27,.18),OR,LAITON)


def jardin(o,sol,nom,d,fin):
    r=random.Random(3017+int(d["w"]))
    w,t=d["w"],d["d"]
    n=144 if fin else 72
    levre=armature(o,nom,d,fin)
    rive=[V((w*cos(i*tau/n),0,t*sin(i*tau/n))) for i in range(n)]
    for i in range(n):
        j=i-1
        o.face([levre[j],rive[j],rive[i],levre[i]],PIERRE,BLOC)
        if not fin:
            sol.face([V(),rive[i],rive[j]],"e9e9e9",PLEIN)
        if fin:
            # Deux rubans encadrent des écailles de pierre biseautées.
            q=rive[i]
            p=rive[j]
            # La rive des Sources est un fil de métal sur une lèvre mince.
            seuil = .311 if nom=="Sources" else 1.
            o.poutre(p-Y*.29*seuil,q-Y*.29*seuil,.124 if nom=="Sources" else .224,OR,LAITON)
            o.poutre(p-Y*1.67*seuil,q-Y*1.67*seuil,.136 if nom=="Sources" else .24,VERT,CUIVRE)
            o.poutre(p-Y*1.341*seuil,q-Y*1.341*seuil,.076 if nom=="Sources" else .14,CREME,GRÈS)
    n=144 if w>70 else 96
    def cercle(i):
        a=tau*i/n
        return V(((w-.78)*cos(a),0,(t-.78)*sin(a)))
    for i in range(n):
        a=cercle(i-1)
        b0=cercle(i)
        eau=nom=="Sources" and abs((a.x+b0.x)*.5)<2.57 and a.z>0
        if nom=="Sources" and a.z>16:
            # La nappe affleure ici. Les montants ne doivent ni la découper
            # ni barrer le débouché du déversoir.
            if min(abs(a.x),abs(b0.x))>7.23:
                o.poutre(a+Y*.043,b0+Y*.043,.125,OR,LAITON,.117)
            continue
        # Le déversoir possède une claire-voie au-dessus du fil d'eau.
        o.poutre(a+Y*.223,b0+Y*.223,.574,VERT if eau else CREME,GRÈS,.49 if not eau else .08)
        o.poutre(a+Y*1.214,b0+Y*1.214,.157,PIERRE,GRÈS,.333)
        o.bloc(a+Y*.673,(.436,1.41,.436),PIERRE,GRÈS)
        if fin:
            for j in range(1,7):
                p=a.lerp(b0,j/7)
                o.fut(p+Y*.49,p+Y*1.147,.048,.045,VERT,FER,6)
                o.fut(p+Y*.734,p+Y*.86,.068,.087,OR,LAITON,6)
            o.bloc(a+Y*1.336,(.513,.121,.513),VERT,CUIVRE)
            if i%4==0:
                o.fut(a+Y*1.34,a+Y*1.707,.178,.128,OR,LAITON,8)
                o.boule(a+Y*1.742,(.207,.257,.207),"fff1b7",LAMPE,9,5)
    # Les disques sont des ornements en volume. Un ou deux croissants
    # ouverts sont visibles suivant le côté de l'observateur.
    # Aux Sources, les deux pendants se replient sous le parapet nord.
    angles={"Sources":[-.67,pi*.475,pi+.67],"Astronome":[1.98,5.6],"Verger":[.6,3.8]}
    for i,a in enumerate(angles[nom]):
        if nom=="Sources" and i==1:
            # Le déversoir est surmonté par l’astre libre de la prairie.
            continue
        p=V((w*cos(a),-2.1,t*sin(a)))
        u=radial(a+pi*.5)
        v=radial(a)
        R=4.59 if i==1 else 2.71
        centre=p+v*1.78-Y*R*.479
        # Deux consoles relient le médaillon au bandeau, de chaque côté
        # du déversoir. Les attaches ne dépassent jamais la margelle.
        for s in (-1,1):
            attache=p+u*s*(R*.42)-v*.518+Y*(1.598 if nom=="Sources" else .902)
            cible=centre-v*.129+u*s*(R*.42)
            o.courbe([attache,attache+v*1.163-Y*.224,cible-v*.176,cible+v*.15],
                     [.339,.316,.25,.367],"7a8476",CUIVRE,6)
        o.fut(centre-v*.14,centre+v*.11,R*.948,R*.921,"5c807c",CUIVRE,24)
        anneau(o,centre+v*.13,u,Y,R,.174,OR,LAITON,48)
        anneau(o,centre+v*.171,u,Y,R*.879,.216,"ffe0a2",LAMPE,48,.822,5.2 if i==0 else tau+.822)
        if fin:
            anneau(o,centre+v*.147,u,Y,R*.696,.084,OR,LAITON,48)
            for k in range(24):
                g=cos(k*tau/24)*u+sin(k*tau/24)*Y
                o.fut(centre+g*R*.61+v*.17,centre+g*R*(.756 if k%4==0 else .701)+v*.17,
                      .049,.018,IVOIRE,LAITON,5)
        o.boule(centre+v*.138,(R*.34,R*.34,R*.34),"f8d486",LAMPE,14,7)
    if nom=="Astronome":
        astronome(o,r,fin)
    elif nom=="Verger":
        tonnelle(o,r,fin)
    else:
        source(o,r,fin)
    opale(o,0)


def astronome(o,r,fin):
    # Quatre orbites inclinées, sans texte ni marqueur d'objectif.
    p=Y*8.46
    for y,z,a,b,c,m in [(-.39,.31,5.,5.,PIERRE,BLOC),(.309,1.21,4.78,4.,CREME,GRÈS),
            (1.21,1.53,4.26,4.23,VERT,CUIVRE),(1.532,2.47,3.87,1.53,PIERRE,BLOC),
            (2.47,3.08,1.97,1.26,OR,LAITON)]:
        o.fut(Y*y,Y*z,a,b,c,m,24)
    gradins_orbite(o,fin)
    o.fut(Y*1.33,Y*15.42,.226,.139,VERT,CUIVRE,12)
    o.boule(p,(1.57,1.57,1.57),"ffdda2",LAMPE,20,10)
    for i,(a,b,rad) in enumerate(((.21,.24,5.8),(.96,.57,5.09),(1.62,1.31,4.35),(2.21,-.78,3.46))):
        u=radial(a)
        v=radial(a+pi/2)*cos(b)+Y*sin(b)
        anneau(o,p,u,v,rad,.146,BRUN if i==1 else OR,LAITON,64 if fin else 32)
        q=p+u*(rad*cos(3.43*i+1.6))+v*(rad*sin(3.43*i+1.6))
        o.boule(q,(.604,.604,.604),VERT if i%2 else CREME,CUIVRE,12,6)
        if fin:
            anneau(o,p,u,v,rad-.28,.057,AZUR,CUIVRE,64)
            for k in range(36):
                d=u*cos(k*tau/36)+v*sin(k*tau/36)
                o.fut(p+d*(rad-.34),p+d*(rad+.15),.061,.026,IVOIRE,LAITON,5)
    for j in range(4):
        a=(j+.5)*pi/2
        q=radial(a)*13.03
        clocheton(o,r,q,11.46 if j%2 else 13.95,1.63,fin,AZUR)


def tonnelle(o,r,fin):
    for k in [-1,1]:
        for j in range(5):
            p=X*k*10+Z*(j-2)*5.3
            o.bloc(p+Y*.34,(1.05,.81,1.05),PIERRE,GRÈS)
            o.bloc(p+Y*2.35,(.56,3.67,.56),BRUN,BOIS)
            o.bloc(p+Y*4.23,(.841,.29,.86),OR,LAITON)
            o.poutre(p+Y*3.26,p+Y*4.39-X*k*1.86,.236,BRUN,BOIS)
            if j<4:
                o.poutre(p+Y*4.43,p+Y*4.43+Z*5.3,.51,BRUN,BOIS)
            if j!=2:
                q=p-X*k*1.47
                o.bloc(q+Y*.25,(.774,.53,2.194),PIERRE,GRÈS)
                o.bloc(q+Y*.50,(.861,.17,2.334),BRUN,BOIS)
        # La toile repose sur les chevrons. Une seule peau sur les deux
        # versants, des coutures relevées, une rive ourlée côté grappes.
        for j in range(-2,3):
            a=Z*j*5.3+Y*4.74
            b=a+X*k*11.51
            o.poutre(a+Y*2.4,b,.27,BRUN,BOIS)
        for j in range(-9,9):
            def voile(i,s):
                return Z*(i*1.193)+Y*(7.302-2.245*s+.051*sin(pi*s))+X*(s*k*10.83)
            n=5 if fin else 1
            teinte=CREME if j%2 else "b9744d"
            for i in range(n):
                pts=[voile(j,i/n),voile(j+1,i/n),voile(j+1,(i+1)/n),voile(j,(i+1)/n)]
                uv=[(0.,2*i/n),(.94,2*i/n),(.94,2*(i+1)/n),(0.,2*(i+1)/n)]
                o.face(pts,teinte,ÉTOFFE,uv=uv)
            if fin:
                cordon=[voile(j,i/n)+Y*.014 for i in range(n+1)]
                o.courbe(cordon,.024,IVOIRE,ÉTOFFE,5)
                for i in range(6):
                    a,b=voile(j+i/6,1.),voile(j+(i+1)/6,1.)
                    c=a-Y*(.203+.33*sin(pi*i/6))
                    f=b-Y*(.203+.33*sin(pi*(i+1)/6))
                    o.face([a,b,f,c],teinte,ÉTOFFE)
                    o.fut(c,f,.021,.021,IVOIRE,ÉTOFFE,5)
        for z in (-10.58,10.58):
            a=Z*z+Y*4.72+X*k*10.83
            o.poutre(a, Z*z+Y*6.992,.19,BRUN,BOIS)
            if fin:
                for j in range(1,10):
                    point=a-X*k*j*1.043+Y*j*.219
                    o.fut(point-Y*.23,point+Y*.1,.024,.024,OR,LAITON,6)
                    o.boule(point-Y*.233,(.068,.14,.068),"91bdb4",CUIVRE,7,4)
        treille(o,k,fin)
    pendants(o,fin)
    o.poutre(-Z*11.6+Y*7.26,Z*11.6+Y*7.26,.42,VERT,BOIS)
    for k in [-1,1]:
        clocheton(o,r,X*k*14.43,9.3,1.36,fin,"b9774e")


def beffrois_de_rive(o,r,fin):
    """Le petit édicule à trois flèches se détache à droite du déversoir."""
    centre=V((14.78,0.,68.042))
    u=V((.963,0.,-.269)).normalized()
    v=u.cross(Y)
    # Quatre corps inégaux dont le dernier est vu de biais derrière le beffroi.
    axes=[(0.,0.,13.41,1.459,"48667b"),(-4.29,.87,8.48,.996,VERT),
          (4.17,.77,9.41,1.051,"4f8d84"),(-1.6,-2.62,11.02,.983,"aa603f")]
    for x,z,h,b,teinte in axes:
        pied=centre+u*x+v*z
        clocheton(o,r,pied,h,b,fin,teinte)
        # Contreforts du soubassement et bouchardage sous la corniche.
        for i in range(6):
            w=radial(tau*i/6.)
            p=pied+w*b*.95
            o.fut(p,pied+w*b*.82+Y*h*.304,b*.173,b*.092,PIERRE,GRÈS,6)
            if fin:
                o.fut(p+Y*.42,p+Y*.487,b*.231,b*.208,OR,LAITON,7)
                o.fut(pied+w*b*.804+Y*h*.249,pied+w*b*.92+Y*h*.285,
                      b*.217,b*.053,CREME,BLOC,8)
    # Les tourelles en encorbellement prennent appui au-dessus de la galerie.
    # Leurs lanternons de cuivre prennent le dernier rai du soleil.
    for i,(dx,dz,retombe,h,l) in enumerate((
        (-1.71,.133,6.42,4.32,.527),(.921,-1.575,5.83,6.36,.639),(1.524,.739,4.19,4.412,.582),
        (-3.18,-.857,3.719,5.236,.559),(3.451,-.366,4.16,3.176,.471)
    )):
        q=centre+u*dx+v*dz+Y*retombe
        a=min(axes, key=lambda a:(a[0]-dx)**2+(a[1]-dz)**2)
        pied=centre+u*a[0]+v*a[1]+Y*(retombe-1.727)
        o.fut(pied,q,l*.5,l*1.021,PIERRE,GRÈS,8)
        o.fut(q-Y*.13,q+Y*.18,l*1.21,l*1.144,OR,LAITON,10)
        clocheton(o,r,q,h,l,fin,VERT if i%2 else AZUR)
    for x,z,h,b,teinte in axes[1:3]:
        # Arcs de décharge, une ouverture libre au-dessous et une logette
        # de cuivre à croisillons au-dessus. Même passage à toute distance.
        def point(t,y,d=0.):
            return centre+(u*x+v*z)*t+Y*y+v*d
        ligne=[point(.5-.5*cos(k*pi/16.),2.79+2.34*sin(k*pi/16.)) for k in range(17)]
        o.courbe(ligne,.47,CREME,GRÈS,n=8)
        o.poutre(point(.04,5.24),point(.91,5.24),1.416,PIERRE,GRÈS,.49)
        o.poutre(point(.04,6.99),point(.91,6.99),1.47,VERT,CUIVRE,.27)
        if fin:
            for j in (-1,1):
                o.courbe([p+v*.419*j for p in ligne],.116,OR,LAITON,n=6)
                for k in range(4,10):
                    f=k/12.
                    o.fut(point(f,5.31,j*.568),point(f,6.947,j*.568),.083,.058,IVOIRE,GRÈS,8)
                    o.fut(point(f,5.43,j*.568),point(f,6.38,j*.568),.113,.081,OR,LAITON,8)
                    if k>4:
                        for a in (-1,1):
                            o.poutre(point(f,6.18+a*.477,j*.551),point(f-1/12.,6.18-a*.477,j*.551),.045,VERT,CUIVRE)
            o.boule(point(.543,4.27),(.183,.279,.183),IVOIRE,LAMPE,10,6)
            o.fut(point(.543,4.35),point(.543,4.86),.046,.048,OR,LAITON,7)

def source(o,r,fin):
    beffrois_de_rive(o,r,fin)
    # Le kiosque ajouré laisse voir la pente de la prairie entre les colonnes.
    n=12
    centre=-Z*4.25
    for j in range(n):
        a=tau*(j+.5)/n
        q=centre+radial(a)*9.16
        o.bloc(q+Y*.165,(1.59,.44,1.59),PIERRE,GRÈS,rotation(a))
        for y,z,b,c,ton,mat in [(.33,.66,.771,.58,VERT,CUIVRE),(.66,6.8,.51,.39,CREME,GRÈS),
                                   (6.8,7.44,.45,.97,OR,LAITON)]:
            o.fut(q+Y*y,q+Y*z,b,c,ton,mat,12 if fin else 7)
        if fin:
            o.fut(q+Y*1.39,q+Y*1.57,.54,.54,OR,LAITON,10)
            o.fut(q+Y*5.87,q+Y*6.06,.51,.51,VERT,CUIVRE,10)
        o.poutre(q+Y*7.57,centre+radial(a+tau/n)*9.16+Y*7.57,.62,PIERRE,GRÈS)
    intrados(o,centre,fin)
    cotes=[(7.86,10.43,VERT),(8.44,10.98,OR),(8.84,10.22,VERT),(9.72,7.245,VERT),
           (10.435,4.307,"609784"),(10.996,1.24,"62947d"),(11.32,.391,OR)]
    for (y,r0,co),(z,r1,_) in zip(cotes,cotes[1:]):
        o.fut(centre+Y*y,centre+Y*z,r0,r1,co,CUIVRE if co!=OR else LAITON,36 if fin else 18,nuance=.06)
    for i in range(24 if fin else 12):
        v=radial(i*tau/(24 if fin else 12))
        o.courbe([centre+Y*h+v*b for h,b,_ in cotes],.082,OR,LAITON,6)
    o.fut(centre+Y*11.196,centre+Y*13.566,.296,.034,OR,LAITON,8)
    o.boule(centre+Y*12.263,(.364,.364,.364),IVOIRE,LAMPE,12,8)
    for i in (-1,1):
        for j in (-1,1):
            q=X*(15.8*i)+Z*(13.6*j-4.25)
            clocheton(o,r,q,9.435 if j==-1 else 7.212,1.27,fin,VERT if j==-1 else AZUR)
    # Vasque et canal. Le courant de surface est un autre objet animé.
    cuve=Z*26.76
    for p0,p1,a,b,c,ma in [(-.09,.19,7.34,7.34,PIERRE,GRÈS),(.18,.37,7.49,7.46,CREME,GRÈS)]:
        o.fut(cuve+Y*p0,cuve+Y*p1,a,b,c,ma,48)
    o.fut(cuve+Y*.36,cuve+Y*.405,7.12,7.12,"327081",CUIVRE,48)
    for j in range(48):
        a=tau*(j+.5)/48
        if abs(a-pi*.5)<.337:
            continue
        p=cuve+radial(a)*7.263
        o.bloc(p+Y*.421,(.44,.316,.933),CREME if j%3 else PIERRE,GRÈS,rotation(a))
        if fin:
            o.bloc(p+Y*.603,(.505,.071,.929),VERT,CUIVRE,rotation(a))
            if j%3==0:
                o.fut(p+Y*.633,p+Y*.728,.172,.07,OR,LAITON,7)
    for k in (-1,1):
        for j in range(10):
            q=X*(k*2.7)+Z*(34.9+j*3.35)
            o.bloc(q+Y*.191,(.496,.43,3.319),PIERRE if j%3 else CREME,GRÈS)
            if fin:
                o.bloc(q+Y*.41,(.514,.089,3.31),VERT,CUIVRE)
                if j%4==0:
                    o.fut(q+Y*.45,q+Y*1.23,.142,.118,OR,LAITON,8)
                    o.boule(q+Y*1.28,(.21,.233,.21),IVOIRE,LAMPE,8,4)
        o.bloc(X*k*2.415+Z*49.536+Y*.07,(.176,.19,32.95),VERT,CUIVRE)
        def berge(a):
            f=a*a*(3.-2*a)
            return X*k*(2.528+5.233*f)+Z*(66.+17.74*a)
        for t in range(12):
            p,q=berge(t/12.),berge((t+1)/12.)
            o.poutre(p+Y*.21,q+Y*.21,.331,PIERRE,GRÈS)
            o.poutre(p+Y*.392,q+Y*.392,.105,OR,LAITON,.244)
    for j in range(4):
        a=tau*j/4+pi/4
        p=cuve+radial(a)*3.54
        o.fut(p+Y*.39,p+Y*2.22,.56,.14,VERT,CUIVRE,12)
        o.boule(p+Y*2.3,(.38,.38,.38),OR,LAITON,9,6)
    for h,k,c,ton in [(.423,1.1,.96,VERT),(1.72,.485,1.48,OR),(2.09,1.84,.32,IVOIRE)]:
        o.fut(cuve+Y*h,cuve+Y*(h+k),c,c*.8,ton,GRÈS if ton==IVOIRE else CUIVRE,16)
    # La coupe repose sur un chapiteau. Les huit jets partent des petites
    # bouches de cuivre et retombent entre les quatre épis du bassin.
    o.fut(cuve+Y*1.488,cuve+Y*1.747,.761,1.41,VERT,CUIVRE,16)
    o.fut(cuve+Y*3.79,cuve+Y*4.09,.38,.547,VERT,CUIVRE,12)
    for j in range(8):
        a=tau*(j+.5)/8
        v=radial(a)
        p=cuve+Y*1.932+v*1.46
        o.fut(p-v*.39-Y*.231,p,.143,.129,VERT,CUIVRE,8)
        o.fut(p-v*.075-Y*.046,p,.179,.172,OR,LAITON,9)
        if fin:
            # Corolle ouverte, une nervure et deux plans par pétale.
            b=radial(a+pi*.5)
            q=cuve+Y*4.07+v*.189
            for s in (-1,1):
                pts=[q,q+v*.441+Y*.46+b*.258*s,q+v*.78+Y*1.127,q+v*.52+Y*.347]
                o.face(pts,VERT,CUIVRE)
            o.courbe([q,q+v*.52+Y*.347,q+v*.78+Y*1.127],.033,OR,LAITON,5)
    o.boule(cuve+Y*4.686,(.398,.539,.398),IVOIRE,LAMPE,14,9)


def prises(o,d,fin):
    for graine,x,z,y,w,h,a in d["pieces"]:
        r=random.Random(graine)
        p=V((x,y,z))
        if h<3.4:
            strate(o,r,"eboulis",p,w,w*1.07,h,a,fin)
            continue
        sections=r.randint(4,6)
        # Une succession d'assises tronquées et légèrement déversées.
        for j in range(sections):
            f=j/sections
            e=w*(1-.73*f)
            q=p+Y*(h*f)+radial(a)*w*.327*f
            strate(o,r,"eboulis" if j%3 else "rouille",q,e,e*.837,h/sections*1.21,a+.122*j,fin)


def produire():
    doc=json.loads((ROOT/"jeu/monde/tables.json").read_text(encoding="utf-8"))
    mats=preparer()
    lots=defaultdict(list)
    for nom,d in doc["sites"].items():
        x,z=d["centre"]
        centre=V((x,d["y"],z))
        table=d["genre"]=="table"
        if "astre" in d:
            lumiere=Lot("Astre_"+nom,centre,groupe="Astres")
            astre(lumiere,d)
            lots["silhouettes"].append(lumiere.finir(mats))
        for fin in (True,False):
            groupe="Silhouettes" if not fin else "Jardins" if table else "Rocs"
            o=Lot(nom if fin else "Loin_"+nom,centre,groupe=groupe)
            if table:
                sol=Lot("Sol_"+nom,centre,groupe="Terrasses")
                if "pres" in d:
                    prairie(o,sol,nom,d,fin)
                else:
                    jardin(o,sol,nom,d,fin)
                if sol.faces:
                    lots["silhouettes"].append(sol.finir(mats))
            elif d["genre"]=="chute":
                ressaut(o,nom,d,doc["chutes"][nom],fin)
            else:
                prises(o,d,fin)
            lots[(nom.lower() if table else "ressauts") if fin else "silhouettes"].append(o.finir(mats))
    livrer("Tables","tables",lots,lots["sources"][0].location,184.)


if __name__=="__main__":
    produire()
