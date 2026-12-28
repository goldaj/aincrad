"""Lames de schiste et éclats sur les accotements. Blender 4.5 en mètres."""
from collections import defaultdict
import json
from math import cos, sin, tau
from pathlib import Path
import random
import sys
from mathutils import Vector as V

sys.path.insert(0,str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT
from maillage import Lot, Y, rotation, melange, ROC

PALETTES={
    "ardoise":("737079","706b6d","837a71","847b79","717079","655f64","86817e"),
    "schiste":("68778b","7c818b","7e7b80","73828d","83828d","6c757f","758697"),
    "sable":("b0a994","aaa089","8a7f68","bea989","ab967b","c1ae99"),
    "ocre":("9a715e","9f8169","906656","a58569","ae9074","8c7061"),
}


def aiguille(o,p,fin,cle,graine,w,d,h,a,gx,gz,pied):
    """Prisme fendu selon le pendage du banc. Crête brisée sur un seul flanc."""
    r=random.Random(graine)
    teinte=r.choice(PALETTES["schiste"])
    u,_,v=rotation(a)
    u.y=u.x*gx+u.z*gz
    v.y=v.x*gx+v.z*gz
    # Une face large entre deux décrochements. L'ordre des cassures et le
    # sens du fruit changent par pierre. La base suit la pente du terrain.
    profil=[(-.829,-.368),(-.492,-.769),(.067,-.706),(.451,-.795),(.781,-.385),
            (.811,.178),(.579,.595),(.241,.724),(-.307,.886),(-.876,.351)]
    k=r.randrange(len(profil))
    points=[]
    for x,z in profil[k:]+profil[:k]:
        j=r.uniform(.887,1.045)
        points.append((x*j,z*j,r.uniform(-.041,.039),r.uniform(.82,1.16)))
    fruit=r.uniform(-.531,-.187)
    fuite=r.uniform(-.197,.205)
    cassure=r.uniform(.28,.501)
    traverse=r.uniform(-.15,.146)
    oblique=r.uniform(.082,.201)
    couronne=r.uniform(.29,.531)
    hauteur=r.uniform(.671,.788)
    # Niveau, demi-section, déplacement latéral, pente de la cassure, clarté.
    niveaux=[(-pied,.922,.0,.0,.379),(.093*h,1.,.04,.23,.718),
             (cassure*h,.961,cassure,.771,.837),
             ((cassure+.022)*h,.875,cassure+.03,.776,.394),
             ((cassure+.049)*h,.926,cassure+.059,.78,.773),
             (hauteur*h,.771,hauteur,.898,.931),
             (.879*h,.593,.962,.984,1.12),
             (h,couronne,1.,1.,1.221)]
    lignes=[]
    for y,t,av,poids,_ in niveaux:
        ligne=[]
        for x,z,bruit,_ in points:
            fil=x*oblique+z*traverse+bruit
            forme=t*(1.+bruit*av)
            db=fruit*(av**1.194)
            du=(x*forme+db)*w
            dv=(z*forme+fuite*av)*d
            ligne.append(p+u*du+v*dv+Y*(y-h*fil*poids))
        lignes.append(ligne)
    # Le filet minéral continue en matière sur les autres faces. Conserver
    # les mêmes découpes physiques des aiguilles dans les deux banques.
    o.face(lignes[0],melange(teinte,.376),ROC,vent=21.)
    for j,(bas,haut) in enumerate(zip(lignes,lignes[1:])):
        for i,(_,_,_,k) in enumerate(points):
            sombre=melange(teinte,niveaux[j][4]*k)
            clair=melange(teinte,niveaux[j+1][4]*k)
            points_face=[bas[i-1],haut[i-1],haut[i],bas[i]]
            o.face(points_face,mat=ROC,vent=21.,tons=(sombre,clair,clair,sombre))
    pointe=p+Y*(1.106*h)+u*((fruit-.084)*w)+v*(fuite*d)
    for i,(_,_,_,k) in enumerate(points):
        o.face([pointe,lignes[-1][i],lignes[-1][i-1]],melange(teinte,1.236*k),ROC,vent=21.)


def lame(o,p,fin,cle,graine,w,d,h,a,gx,gz,pied):
    """Cassures basses à l'amont, joint sec à mi-hauteur, une table inclinée."""
    r=random.Random(graine)
    teinte=r.choice(PALETTES[cle])
    u,_,v=rotation(a)
    u.y=u.x*gx+u.z*gz
    v.y=v.x*gx+v.z*gz
    grand=h>.09
    n=r.randrange(7,11) if grand else r.choice((5,6,7))
    depart=r.uniform(0,tau)
    poli=r.uniform(.31,.82)
    oblique=r.uniform(-.381,.384)
    bord=r.uniform(-.25,.25)
    decal=r.uniform(.023,.071)
    defaut=r.uniform(.713,.967)
    crans=[]
    for i in range(n):
        t=depart+tau*(i+r.uniform(-.167,.167))/n
        x,y=cos(t),sin(t)
        k=r.uniform(.736,1.0)
        crans.append((x*k,y*k,r.uniform(.81,1.18),r.uniform(-.064,.063)))
    series=[(-pied,.903,.38),(.219*h,1.,.693),(.68*h,.843,.817),(h,.615,1.22)]
    if not grand:
        series=[(-pied,.807,.376),(.268*h,1.,.72),(h,r.uniform(.442,.761),1.136)]
    lignes=[]
    for j,(niveau,taille,_) in enumerate(series):
        points=[]
        av=(j/(len(series)-1))**1.5
        for x,z,k,bruit in crans:
            biais=oblique*x+bord*z+bruit
            t=taille*(1.+bruit*.614)*(.949+av*.09*defaut)
            base=p+u*(w*(x*t-decal*av))+v*(d*(z*t+decal*av))
            points.append(base+Y*(niveau+av*h*biais))
        lignes.append(points)
    for j,(bas,haut) in enumerate(zip(lignes,lignes[1:])):
        for i,(_,_,k,_) in enumerate(crans):
            a,b,c,g=bas[i-1],haut[i-1],haut[i],bas[i]
            sombre=melange(teinte,series[j][2]*k)
            clair=melange(teinte,series[j+1][2]*k)
            if fin and grand and j==1:
                a1=a.lerp(b,poli)
                g1=g.lerp(c,poli)
                e,f=a1.lerp(b,.134),g1.lerp(c,.134)
                ton=melange(teinte,.423*k)
                o.face([a,a1,g1,g],mat=ROC,tons=(sombre,clair,clair,sombre))
                o.face([a1,e,f,g1],ton,ROC)
                o.face([e,b,c,f],mat=ROC,tons=(clair,clair,clair,clair))
            else:
                o.face([a,b,c,g],mat=ROC,tons=(sombre,clair,clair,sombre))
    sommet=p+Y*h*1.013
    o.face(lignes[0],melange(teinte,.348),ROC)
    for i in range(n):
        o.face([sommet,lignes[-1][i],lignes[-1][i-1]],melange(teinte,1.238+.083*crans[i][2]),ROC)


def produire():
    doc=json.loads((ROOT/"jeu/monde/rocailles.json").read_text(encoding="utf-8"))
    mats=preparer()
    lots=defaultdict(list)
    for nom,lot in doc["lots"].items():
        x0,z0=lot["centre"]
        centre=V((x0,0,z0))
        for fin in (True,False):
            groupe="Éboulis" if fin else "Silhouettes"
            o=Lot(nom if fin else "Loin_"+nom,centre,groupe=groupe)
            for cle,graine,x,z,w,d,h,a,y,gx,gz,pied in lot["pieces"]:
                if not fin and h<=.09:
                    continue
                taille=aiguille if cle=="aiguille" else lame
                debut=len(o.uv2)
                taille(o,V((x,y,z))-centre,fin,cle,graine,w,d,h,a,gx,gz,pied)
                if cle=="schiste":
                    for i in range(debut,len(o.uv2)):
                        o.uv2[i]=(ROC,1.-21.)
            lots[lot["banque"] if fin else "silhouettes"].append(o.finir(mats))
    livrer("Rocailles","rocailles",lots,lots["rezeru"][0].location,88.)


if __name__=="__main__":
    produire()
