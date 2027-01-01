"""Essai court des raccords du pilier après export. Aucune écriture."""
import json
from pathlib import Path
import sys

import numpy as np

from relief_jeu import Relief
from stachion_place_controle import scene_assets, triangles


def verifier(racine, export):
    art = export / "jeu/art/stachion"
    doc = json.loads((export / "jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    lots = doc["chantiers"]["CascadeStachion"]["lots"]
    assert len(lots) == 6
    scene_assets.audit(art, {"schema": "scene-3d/1", "glb": [cle+".glb" for cle in lots],
                            "attributes": ["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"]})
    contacts = []
    joint = False
    for cle in lots:
        for nom, tri in triangles(art / (cle+".glb"), (0.,0.,0.)):
            if nom.startswith("Appuis"):
                contacts.append(tri)
            if nom == "SourceStachionVasque":
                points = tri.reshape(-1,3)
                bord = np.unique(points[np.abs(points[:,1]-.55) < .0001], axis=0)
                d = bord-[536.,.55,-4330.]
                assert len(bord)==13 and abs(np.linalg.norm(d, axis=1).max()-9.5)<.001
                assert abs(d @ np.array([-26.,0.,710.])/710.).max()<.0004

                joint = True
    assert joint, "Section de raccord absente"
    sol = Relief(racine, "stachion")
    appuis = np.concatenate(contacts)
    f = appuis[(appuis[:,:,1].min(axis=1)<15.)]
    p,q,r = f.transpose(1,0,2)
    a,b = q-p,r-p
    det = a[:,0]*b[:,2]-b[:,0]*a[:,2]
    ok = np.abs(det)>1.e-7
    p,a,b,det = p[ok],a[ok],b[ok],det[ok]

    def sonde(x,z,pont=False):
        h = sol.hauteur(x,z)
        y = max(h,5.08) if pont else h
        dx,dz = x-p[:,0],z-p[:,2]
        u = (dx*b[:,2]-dz*b[:,0])/det
        v = (dz*a[:,0]-dx*a[:,2])/det
        niveaux = p[:,1]+u*a[:,1]+v*b[:,1]
        niveaux = niveaux[(u>=-1e-6)&(v>=-1e-6)&(u+v<=1.000001)]
        assert not ((niveaux>y+.12)&(niveaux<y+2.35)).any(), ("obstacle",x,y,z)
        assert np.max(niveaux[niveaux<y+.12],initial=h)>y-.032, ("vide",x,y,z)

    def balcon(u,t):
        x,z = np.array([560.,-4440.])+np.array([110.*u-24.*t,24.*u+110.*t])/np.hypot(110.,24.)
        sonde(x,z,True)
    for t in (93.,93.8,94.6):
        for u in np.linspace(-38.,33.,143):
            balcon(u,t)
    for t in np.linspace(93.8,97.25,18):
        for u in (-1.,0.,1.):
            balcon(u,t)
    plan = json.loads((racine/"docs/cartes/006-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    chemin = np.array(plan["voies"][10]["trace"][-17:]+[[554.5,-4465.]])
    for m,n in zip(chemin,chemin[1:]):
        d = (n-m)/np.linalg.norm(n-m)
        transverse = np.array([-d[1],d[0]])
        for t in np.linspace(0.,1.,1+int(np.linalg.norm(n-m)*2)):
            for k in (-1.82,0.,1.82):
                sonde(*(m+t*(n-m)+transverse*k))
    print("CascadeStachion · six banques, raccord de rivière, nef et balcon contrôlés")


if __name__ == "__main__":
    base = Path(sys.argv[1] if len(sys.argv)>1 else ".").resolve()
    verifier(base, Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base)
