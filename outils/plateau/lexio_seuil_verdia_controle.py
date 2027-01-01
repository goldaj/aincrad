"""Essai des ailes, des deux boucles en prairie et du chemin des meules."""
from pathlib import Path
import json
import sys
import numpy as np

from degagements_quartiers import instances
from stachion_auberge_controle import rencontre,verifier_trajet
from stachion_place_controle import RACINE,scene_assets
from surfaces import surfaces,verifier_surfaces
from relief_jeu import Relief
from lexio_seuil_plan import GRENIER,corbeille,meules,sites,sol_local,vent
from lexio_seuil_controle import Couloirs


def verifier(racine,disque):
    sol=Relief.depuis_disque(disque/"lexio.bin",json.loads((disque/"lexio.json").read_text(encoding="utf-8-sig")))
    voies_libres=Couloirs(sol)
    a,b=sites(sol)
    jeu=racine/"jeu"
    dossier=jeu/"art/lexio"
    doc=json.loads((jeu/"monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["VerdiaLexio"]
    cles=sorted(set(fiche["lots"])|set(fiche["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in cles],
                         "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    contacts={a:[],b:[]}
    def ajouter(nom,tri,appui):
        voies_libres.examiner(tri,nom,appui)
        if not appui:return
        rep=a if abs(tri[0,0,0]-a.x)<100 else b
        f=np.asarray(tri,dtype=float).copy()
        f[:,:,::2]=(f[:,:,::2]-[rep.x,rep.z])@np.column_stack([-np.array(rep.v),rep.u])
        contacts[rep].append(f)
    for cle in fiche["lots"]:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for nom,pts,idx,_ in surfaces(fichier):ajouter(nom,pts[idx],nom.startswith("Appuis"))
    for nom,appui,f in instances(jeu,"lexio","VerdiaLexio"):ajouter(nom,f,appui)
    for rep,trajet in ((a,vent(a)),(a,corbeille(a)),(b,meules(b))):
        c=np.concatenate(contacts[rep])
        prises=verifier_trajet(c,trajet,rayon=.369,tete=1.957,pas=.063,
                              garde=.022)
        for x,y,z in (trajet[0],trajet[-1]):
            assert -.112<y-sol_local(rep,x,z)<.006
        for x,y,z in trajet[1:-1]:
            assert y>sol_local(rep,x,z)+.076
        print(round(sum(np.linalg.norm(d) for d in np.diff(trajet,axis=0)),1),"m,",prises,"appuis")
    intérieur=[(x,GRENIER,z) for x,z in ((-10.556,-1.186),(-12.238,-.931),(-12.465,0.),(-13.645,0.))]
    print(verifier_trajet(np.concatenate(contacts[b]),intérieur,rayon=.341,tete=1.984,pas=.047),"appuis à la bascule")
    c=np.concatenate(contacts[a])
    for x in np.linspace(-6.,31.,126):
        y=sol_local(a,x,0.)
        assert not rencontre(c,np.array([x-.31,y+.164,-.517]),np.array([x+.31,y+2.03,.517])),x


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
