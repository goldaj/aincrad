"""Gabarit des rues et sondes des deux chemins de Pramio, depuis les GLB."""
from pathlib import Path
import json
import sys
import numpy as np
from stachion_place_controle import scene_assets,triangles,RACINE
from galeries_controle import Chemins
from degagements_quartiers import instances
from stachion_auberge_controle import verifier_trajet
from stachion_detour_controle import suivre_sol
from lexio_volupta_plan import disque_lexio
from lexio_pramio_plan import lire,rues,SOL,APP,GREVE,CRETE,PLANCHER,PORT


def verifier(export,disque):
    sys.path.insert(0,str(RACINE/"outils/horunka"))
    from source_blender import verifier_source
    assert verifier_source(export/"sources/plateau/PramioLexio.blend")
    art=export/"jeu/art/lexio"
    doc=json.loads((export/"jeu/monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["PramioLexio"]
    assert set(fiche["appuis"])==set(APP)
    assert "pramio_ponton" in fiche["lots"]
    lots=sorted({*fiche["instances"],*fiche["lots"]})
    bilan=scene_assets.audit(art,{"schema":"scene-3d/1","glb":[k+".glb" for k in lots],
        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    sol=disque_lexio(disque)
    plan,adresses=lire(RACINE)
    prises=0
    lignes=[]
    for i,axe,l in rues(plan):
        lignes.append((f"Voie {i}",[(x,sol.hauteur(x,z),z) for x,z in axe],l,2.428))
    for j,(t,k,_) in enumerate(adresses):
        if t.sorte!="toit": continue
        def p(x,z):
            a,b=t.decalage(x*t.largeur,z*t.epaisseur)
            return a,SOL,b
        lignes.append((f"Galerie {j}",[p(-.52,.331),p(.52,.331)],.877,2.126))
        if k in (1,3,7,9):
            lignes.append((f"Passage {j}",[p(0.,-.531),p(0.,.531)],1.625,2.261))
    ville=Chemins(lignes)
    for (nom,ligne,l,_) in lignes:
        for a,b in zip(np.array(ligne),np.array(ligne[1:])):
            u=(b-a)/np.linalg.norm(b-a)
            v=np.cross(u,np.array([0.,1.,0.]))
            for q in np.linspace(a,b,int(np.ceil(np.linalg.norm(b-a)/.471))+1):
                for s in (-.48,0.,.48):
                    x,y,z=q+v*l*s
                    assert abs(sol.hauteur(x,z)-y)<.117,(nom,x,z)
                    prises+=1
    visuels=[]
    contacts=[]
    def examiner(nom,contact,f):
        if nom.startswith("SentierPramio"):
            # Le balayage rectiligne dilate aussi le sol dans la pente.
            # Contrôler directement l'écart de la peau à chaque sommet et centre.
            for x,y,z in np.vstack((f.reshape(-1,3),f.mean(axis=1))):
                assert -.067<y-sol.hauteur(x,z)<.102,(nom,x,z)
            return
        ville.examiner(nom,contact,f)
        if f[:,:,2].max()>2901. and f[:,:,0].min()<-2260. and f[:,:,0].max()>-2383.:
            visuels.append(f)
            if contact: contacts.append(f)
    for cle in fiche["lots"]:
        for nom,f in triangles(art/(cle+".glb"),(0.,0.,0.)):
            examiner(nom,nom.startswith("Appuis"),f)
    for nom,contact,f in instances(export/"jeu","lexio","PramioLexio"):
        examiner(nom,contact,f)
    if "pramio_ponton" in fiche["lots"]:
        visu=np.concatenate(visuels)
        appuis=np.concatenate(contacts)
        for chemin in (GREVE,CRETE):
            for sens in (chemin,chemin[::-1]):
                prises+=suivre_sol(sol,visu,sens,pas=.108)
        ponton=[(x,PLANCHER,z) for x,z in PORT]
        for sens in (ponton,ponton[::-1]):
            prises+=verifier_trajet(appuis,sens)
            verifier_trajet(visu,sens,garde=.081)
    print(prises,"appuis,",len(lignes),"gabarits,",ville.total,"triangles posés",str(bilan)[:102])


if __name__=="__main__":
    base=Path(sys.argv[1]) if len(sys.argv)>1 else RACINE
    verifier(base,Path(sys.argv[2]) if len(sys.argv)>2 else base/"jeu/monde")
