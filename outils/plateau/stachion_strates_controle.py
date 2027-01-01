"""Essai des dalles creuses, du sentier initial et de la boucle des deux escaliers."""
from pathlib import Path
import json
import sys
import numpy as np
from degagements_quartiers import instances
from relief_jeu import Relief
from stachion_auberge_controle import rencontre,verifier_trajet
from stachion_place_controle import RACINE,scene_assets
from stachion_strates_plan import ACCES,CENTRE,MONTEE,RETOUR,PASSAGE,DALLES,NIVEAU,MINERAUX,axes
from surfaces import surfaces,verifier_surfaces


def verifier(racine,disque):
    sol=Relief.depuis_disque(disque/"stachion.bin",json.loads((disque/"stachion.json").read_text(encoding="utf-8")))
    jeu=racine/"jeu"
    dossier=jeu/"art/stachion"
    doc=json.loads((jeu/"monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["StratesStachion"]
    cles=sorted(set(fiche["lots"])|set(fiche["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in cles],
                         "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    u,v=map(np.asarray,axes(sol.plan["voies"][14]))
    def base(x,z):return sol.hauteur(*(CENTRE+x*u+z*v))
    def local(q):
        f=np.asarray(q,dtype=float).copy()
        f[:,:,::2]=(f[:,:,::2]-CENTRE)@np.column_stack([u,v])
        return f
    contact=[]
    visible=[]
    for cle in fiche["lots"]:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for nom,pts,idx,_ in surfaces(fichier):
            (contact if nom.startswith("Appuis") else visible).append(local(pts[idx]))
    for nom,appui,f in instances(jeu,"stachion","StratesStachion"):
        (contact if appui else visible).append(local(f))
    c,o=np.concatenate(contact),np.concatenate(visible)
    for nom,faces in (("appuis",c),("décor",o)):
        rayon=np.linalg.norm(faces[:,:,::2],axis=2).max()
        assert rayon<65.,(nom,rayon)
        # Sentier 14 de 4 m puis goulet du retour jusqu'au pied du couchant.
        x_min,x_max=faces[:,:,0].min(axis=1),faces[:,:,0].max(axis=1)
        axe=faces[(x_min<=2.)&(x_max>=-2.)]
        debut,fin=axe[:,:,2].min(axis=1),axe[:,:,2].max(axis=1)
        for z in range(-65,45):
            tranche=axe[(debut<=z+1)&(fin>=z)]
            sol0=np.asarray([base(x,t) for x in (-2.,0.,2.) for t in (z,z+1)])
            assert not rencontre(tranche,np.array([-2.,sol0.min()+.05,z]),
                                 np.array([2.,sol0.max()+2.019,z+1])),(nom,z)
        faces=faces[(x_min<=10.5)&(x_max>=-10.5)&(faces[:,:,1].max(axis=1)>19.)]
        nb=0
        for z,y,h,e,n,_ in DALLES:
            l=17.738/n
            couche=faces[(faces[:,:,2].min(axis=1)<=z+e*.49)&(faces[:,:,2].max(axis=1)>=z-e*.49)]
            for j in range(n):
                x=(j-(n-1)*.5)*l
                assert not rencontre(couche,np.array([x-l*.181,y+h*.331,z-e*.525]),
                                      np.array([x+l*.181,y+h*.669,z+e*.525])),(nom,z,j)
                nb+=1
        for t in (-1,1):
            z=6.+2.286*t
            couche=faces[(faces[:,:,2].min(axis=1)<=z+.283)&(faces[:,:,2].max(axis=1)>=z-.283)]
            for j in range(-3,4):
                x=j*20.4/7
                assert not rencontre(couche,np.array([x-.496,NIVEAU+1.896,z-.283]),
                                     np.array([x+.496,NIVEAU+2.626,z+.283])),(nom,t,j)
                nb+=1
        print(nom,"rayon",round(float(rayon),3),"m",nb,"ouïes traversantes")
    # Les socles pénètrent le talus aux quatre coins, même en aval.
    for t in (1,-1):
        for x,z in MINERAUX:
            niveau=base(x*t,z)
            assert all(base(x*t+dx,z+dz)>niveau-.631 for dx in (-.65,.65) for dz in (-1.041,1.041))
    trajets=[MONTEE,PASSAGE,RETOUR]
    prises=0
    for trajet in trajets:
        prises+=verifier_trajet(c,trajet,rayon=.594,tete=1.936,pas=.084)
    for trajet in (MONTEE,RETOUR[::-1]):
        a,b=trajet[0],trajet[1]
        for x in (-.58,0.,.58):
            assert base(a[0]+x,a[2])>a[1] and base(b[0]+x,b[2])<b[1]
    for (x,z),pied in zip(ACCES,(MONTEE[0],RETOUR[-1]),strict=True):
        trajet=np.vstack((np.linspace((0.,z),(x,z),81),
                          np.linspace((x,z),(pied[0],pied[2]),23)[1:]))
        y=np.array([base(a,b) for a,b in trajet])
        pente=np.max(abs(np.diff(y))/np.linalg.norm(np.diff(trajet,axis=0),axis=1))
        assert pente<.36,(x,z,pente)
        for (a,b),h in zip(trajet,y):
            assert not rencontre(c,np.array([a-.405,h+.045,b-.405]),np.array([a+.405,h+1.94,b+.405])),(a,b,h)
    print(prises,"appuis, deux transitions et sentier libres")
    for x,y,z in MONTEE+PASSAGE[1:-1]+RETOUR:
        b,d=CENTRE+u*x+v*z
        print(f"({b:.3f}, {max(y,base(x,z)):.3f}, {d:.3f})",end=" ")
    print()


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
