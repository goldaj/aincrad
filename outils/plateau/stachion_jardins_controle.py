"""Audit des rues, regards et trajets du jardin des godets dans les GLB.

python -B outils/plateau/stachion_jardins_controle.py [export] [racine]
"""
from pathlib import Path
import json
import sys
import numpy as np
from shapely import LineString, STRtree, convex_hull, multipoints, distance
from degagements_quartiers import instances, degagements
from relief_jeu import Relief
from stachion_abords_controle import lire_poses
from stachion_place_controle import RACINE, scene_assets, triangles
from stachion_auberge_controle import verifier_trajet
from stachion_jardins_plan import (axes, implantation, SOL, TERRASSE, PAVILLON, BANQUE, FIN,
                                  MARCHE, DETOUR, PASSAGES, VUES)


def trajets():
    h=SOL+TERRASSE
    entree=[(x,SOL,z) for x,z in MARCHE[:-1]]
    return {
        "godets":entree+[(754.,SOL,-2725.),(754.,SOL+.008,-2728.42),(754.,h,-2743.65),
                          (754.,h,-2747.09),(745.813,h,-2747.09),(745.813,h,-2746.172)],
        "auges":[(MARCHE[0][0],SOL,MARCHE[0][1])]+[(x,SOL,z) for x,z in DETOUR],
        "arches":[(742.92,SOL,-2743.9),(742.92,SOL,-2746.09),(753.04,SOL,-2746.09)],
    }


def empreinte(f,bas=SOL+.082,haut=SOL+2.65):
    bas_haut=f[:,:,1]
    t=f[(bas_haut.min(axis=1)<haut)&(bas_haut.max(axis=1)>bas)]
    if not len(t):
        return None
    return convex_hull(multipoints(t[...,::2].reshape(-1,2)))


def sol(donnees):
    """Triangles des secteurs réellement touchés par les circuits au sol."""
    elements=set()
    for ligne in trajets().values():
        for a,b in zip(ligne,ligne[1:]):
            for x,_,z in np.linspace(a,b,24):
                k=int((x+donnees.decalage)//donnees.pas)+donnees.cote*int((z+donnees.decalage)//donnees.pas)
                d=donnees.secteur(k)
                for i in (-1,0,1):
                    for j in (-1,0,1):
                        elements.update(d.get((int(x//8)+i,int(z//8)+j),()))
    return np.array(list(elements))


def verifier(export,racine):
    sys.path.insert(0,str(racine/"outils/horunka"))
    from source_blender import verifier_source
    assert verifier_source(export/"sources/plateau/JardinsStachion.blend")
    art=export/"jeu/art/stachion"
    doc=json.loads((export/"jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["JardinsStachion"]
    assert set(fiche["instances"])=={BANQUE,FIN} and fiche["appuis"]==[BANQUE]
    assert set(fiche["lots"])=={PAVILLON}
    audit=scene_assets.audit(art,{"schema":"scene-3d/1","glb":[k+".glb" for k in (PAVILLON,BANQUE,FIN)],
        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    plan=json.loads((racine/"docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    # La flânerie et le détour touchent l'escalier. Ils sont éprouvés en 3D.
    chemin=axes(plan)+PASSAGES[2:]
    relief=Relief(racine,"stachion")
    poses=list(lire_poses(fiche["instances"][BANQUE]))
    assert len(poses)==len(implantation(racine))
    for nom,(x,y,z),mat in poses:
        assert abs(relief.hauteur(x,z)-y)<.023,(nom,x,z)
    sol_jeu=sol(relief)
    limites={False:[],True:[]}
    dedans={False:[sol_jeu],True:[sol_jeu]}
    regards=[]
    def lire(nom,contact,f,ilot=False):
        e=empreinte(f)
        if e is not None:
            limites[contact].append(e)
        if not ilot:
            v=empreinte(f,SOL+1.317,SOL+1.966)
            if v is not None:
                regards.append(v)
        xyz=f.min(axis=(0,1)),f.max(axis=(0,1))
        if xyz[0][0]<757. and xyz[1][0]>727. and xyz[0][2]<-2718. and xyz[1][2]>-2759.:
            dedans[contact].append(f)
    for nom,contact,f in instances(export/"jeu","stachion","JardinsStachion"):
        lire(nom,contact,f)
    for nom,f in triangles(art/(PAVILLON+".glb"),(0.,0.,0.)):
        lire(nom,nom.startswith("Appuis"),f,True)
    # Réserver les percées du pont et le retour vers les deux marchés.
    for a,b,r in VUES:
        assert min(distance(LineString([a,b]),regards))>r-.075,(a,b,"vue")
    voisins=STRtree(limites[True]+limites[False])
    for nom,contact,f in instances(racine/"jeu","stachion","SuribusStachion"):
        e=empreinte(f)
        if e is not None:
            assert len(voisins.query(e,predicate="intersects"))==0,(nom,e.bounds)
    n=0
    for contact in (True,False):
        marges=degagements(limites[contact],chemin)
        f=np.concatenate(dedans[contact])
        print("Appuis" if contact else "Visible",len(marges),"axes et passages, marge",min(marges.values()))
        for ligne in trajets().values():
            for sens in (ligne,ligne[::-1]):
                n+=verifier_trajet(f,sens,garde=.016 if contact else .118)
    print(len(poses),"jardins",len(VUES),"regards",n,"sondes",str(audit)[:96])


if __name__=="__main__":
    verifier(Path(sys.argv[1]) if len(sys.argv)>1 else RACINE,
             Path(sys.argv[2]) if len(sys.argv)>2 else RACINE)
