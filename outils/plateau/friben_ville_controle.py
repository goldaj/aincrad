"""Vérification directe des marches et volumes des étages intérieurs de Friben."""
from pathlib import Path
import json
import sys
import numpy as np
from stachion_place_controle import scene_assets,triangles,RACINE
from galeries_controle import Chemins
from degagements_quartiers import instances
from stachion_auberge_controle import verifier_trajet,rencontre
from lexio_casino_controle import verifier_vis
from friben_ville_plan import NOM,CENTRE,PIED,marches,helices


def lire(export):
    art=export/"jeu/art/friben"
    doc=json.loads((export/"jeu/monde/quartiers_friben.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"][NOM]
    for cle in fiche["lots"]:
        for nom,f in triangles(art/(cle+".glb"),(0.,0.,0.)):
            yield nom,nom.startswith("Appuis"),f
    yield from instances(export/"jeu","friben",NOM)


def verifier(export):
    sys.path.insert(0,str(RACINE/"outils/horunka"))
    from source_blender import verifier_source
    assert verifier_source(export/f"sources/plateau/{NOM}.blend")
    art=export/"jeu/art/friben"
    doc=json.loads((export/"jeu/monde/quartiers_friben.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"][NOM]
    lots=sorted({*fiche["instances"],*fiche["lots"]})
    bilan=scene_assets.audit(art,{"schema":"scene-3d/1","glb":[k+".glb" for k in lots],
        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    plan=json.loads((RACINE/"docs/cartes/008-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    trajets=[]
    for i in (0,8):
        t=plan["voies"][i]
        pts=[(x,PIED,z) for x,z in t["trace"] if np.hypot(x-CENTRE[0],z-CENTRE[1])<35.]
        trajets.append((i,pts,t["largeur"],2.398))
    voies=Chemins(trajets)
    vus=[]
    supports=[]
    portes=0
    for nom,contact,f in lire(export):
        voies.examiner(nom,contact,f)
        if nom.startswith("EchoppeFriben"):
            portes+=1
        vus.append(f)
        if contact:
            supports.append(f)
    assert portes>100
    def secteur(f):
        bas,haut=f.min(axis=1),f.max(axis=1)
        tranches={}
        for i in range(6,59,2):
            ok=(bas[:,1]<i+5.)&(haut[:,1]>i-.4)
            tranches[i]=(f[ok],bas[ok],haut[ok])
        def extrait(pts):
            q=np.asarray(pts)
            a=q.min(axis=0)-[.639,.362,.639]
            b=q.max(axis=0)+[.639,2.104,.639]
            k=2*int(q[:,1].min()/2.)
            t,u,v=tranches[k] if b[1]<=k+5. else (f,bas,haut)
            return t[((u<=b)&(v>=a)).all(axis=1)]
        return extrait
    contacts=secteur(np.concatenate(supports))
    tout=secteur(np.concatenate(vus))
    # Depuis la place, à la hauteur des yeux, vérifier la sortie du regard jusqu'au bord du modèle.
    regard=np.array(marches()["prairie"][-1])+[0.,1.66,0.]
    loin=np.array([-1670.,7.,4110.])
    pied=regard+.038*(loin-regard)
    secteur_vue=tout((regard,pied))
    for p in np.linspace(regard,pied,118):
        if rencontre(secteur_vue,p-.062,p+.062):
            raise AssertionError(("Vue du pré",p))
    prises=0
    erreurs=[]
    for nom,pts in marches().items():
        for p,q in zip(pts,pts[1:]):
            f,v=contacts((p,q)),tout((p,q))
            try:
                for sens in ((p,q),(q,p)):
                    if abs(np.linalg.norm(np.array(p)[::2]-CENTRE)-np.linalg.norm(np.array(q)[::2]-CENTRE))<.001:
                        prises+=verifier_vis(f,v,sens,CENTRE)
                    else:
                        prises+=verifier_trajet(f,sens)
                        verifier_trajet(v,sens,garde=.113)
            except AssertionError as e:
                erreurs.append((nom,e.args))
                break
    for nom,pts,l in helices():
        for i in range(0,len(pts)-1,6):
            ligne=pts[i:i+7]
            f,v=contacts(ligne),tout(ligne)
            try:
                for sens in (ligne,ligne[::-1]):
                    prises+=verifier_vis(f,v,sens,CENTRE)
            except AssertionError as e:
                erreurs.append((nom,e.args))
                break
    if erreurs:
        for nom,args in erreurs:
            print(nom,str(args)[:172])
        raise AssertionError(f"{len(erreurs)} accès à reprendre")
    print(prises,"appuis,",portes,"devantures,",len(trajets),"voies",str(bilan)[:102])


if __name__=="__main__":
    verifier(Path(sys.argv[1]) if len(sys.argv)>1 else RACINE)
