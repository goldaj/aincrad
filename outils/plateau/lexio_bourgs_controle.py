"""Lecture des GLB posés. Les voies de la carte, les porches et les halles restent praticables."""
from pathlib import Path
import json
import numpy as np
from degagements_quartiers import instances
from galeries_controle import Chemins
from surfaces import surfaces,verifier_surfaces
from stachion_place_controle import scene_assets
from lexio_bourgs import TRAVERSÉES,gabarit


def examiner(jeu,quartier,nom,b,relief,observer=None):
    trajets=[]
    total=0
    for groupe,i,axe,largeur in b.voies:
        type_="annexes" if groupe=="rues" else "voies"
        if relief.plan[type_][i]!=b.carte[groupe][i]["trace"]:
            raise ValueError(f"{groupe} {i} à revoir sur le relief")
        for a,z in zip(np.array(axe),np.array(axe)[1:]):
            u=z-a
            l=np.linalg.norm(u)
            v=np.array([-u[1],u[0]])/l
            for t in (-largeur*.5,0.,largeur*.5):
                for q in np.linspace(a+v*t,z+v*t,int(np.ceil(l/.61))+1):
                    if abs(relief.hauteur(*q)-b.sol)>.026:raise ValueError((groupe,i,q))
                    total+=1
        trajets.append((f"{groupe} {i}",[(x,b.sol,z) for x,z in axe],largeur,2.452))
    rues=Chemins(trajets)
    passages=[]
    for i,(t,k,_) in enumerate(b.parcelles):
        if t.sorte=="toit" and gabarit(t,k)[0] in TRAVERSÉES:
            largeur=t.largeur*.158
            h=.0345*gabarit(t,k)[1][1]
            l=t.epaisseur*.489
        elif t.sorte=="kiosque":
            largeur=2.622
            h=.034
            l=t.epaisseur*.439
        else:continue
        def seuil(s):
            x,z=t.decalage(0.,l*s)
            return x,b.sol+h,z
        passages.append((f"passage {i}",[seuil(-1.),seuil(1.)],largeur,2.37))
    porches=Chemins(passages)
    dossier=jeu/"art"/quartier
    fiche=json.loads((jeu/f"monde/quartiers_{quartier}.json").read_text(encoding="utf-8"))["chantiers"][nom]
    glb=[cle+".glb" for cle in sorted(set(fiche["lots"])|set(fiche["instances"]))]
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":glb,
                       "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    def sonder(nom,contact,f):
        rues.examiner(nom,contact,f)
        porches.examiner(nom,contact,f)
        if observer:observer(nom,contact,f)
    for cle in fiche["lots"]:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for objet,pts,tri,_ in surfaces(fichier):sonder(objet,objet.startswith("Appuis"),pts[tri])
    for n,c,f in instances(jeu,quartier,nom):sonder(n,c,f)
    porches.sondes(.179)
    print(f"{b.nom} · {len(trajets)} axes, {rues.longueurs.sum():.2f} m et {len(passages)} traversées, "
          f"{total} sondes, {rues.total} triangles en situation")


def visée(départ,cible,retrait=.0,demi_largeur=.053):
    """Barrette de vue sur les vrais triangles, y compris les détails avec une portée courte."""
    from stachion_auberge_controle import rencontre
    a,b=np.asarray(départ),np.asarray(cible)
    w=b-a
    l=np.linalg.norm(w)
    r=demi_largeur
    if not 0.<=retrait<l or r<=0.:raise ValueError("Portée de regard")
    w=w/l
    u=np.cross(w,[0.,1.,0.])
    if np.linalg.norm(u)<.0001:u=np.cross(w,[1.,0.,0.])
    u/=np.linalg.norm(u)
    axes=np.stack((w,np.cross(u,w),u),axis=1)
    mini,maxi=np.minimum(a,b)-2.*r,np.maximum(a,b)+2.*r
    bas,haut=np.array([0.,-r,-r]),np.array([l-retrait,r,r])
    def vérifier(nom,f,p,q):
        if (q<mini).any() or (p>maxi).any():return
        if rencontre((f-a)@axes,bas,haut):raise ValueError((départ,cible,nom,"écran au regard"))
    return l-retrait,vérifier
