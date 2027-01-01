"""Audit des rues, du terrain et des trois descentes de Volupta sur les GLB livrés.

python -B outils/plateau/lexio_volupta_controle.py [export] [dossier du disque]
"""
from pathlib import Path
import json
import sys
import numpy as np
from shapely import LineString, MultiPoint, STRtree, polygons, distance
from stachion_place_controle import scene_assets, triangles, RACINE
from stachion_abords_controle import lire_poses
from stachion_auberge_controle import verifier_trajet,rencontre
from stachion_detour_controle import suivre_sol
from lexio_volupta_plan import BANQUES,PLACES,RUES,parcours,disque_lexio,marches


def verifier(export,disque):
    sys.path.insert(0,str(RACINE/"outils/horunka"))
    from source_blender import verifier_source
    assert verifier_source(export/"sources/plateau/VoluptaLexio.blend")
    art=export/"jeu/art/lexio"
    doc=json.loads((export/"jeu/monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["VoluptaLexio"]
    assert set(fiche["appuis"])==set(BANQUES)
    lots=sorted({*fiche["instances"],*fiche["lots"]})
    bilan=scene_assets.audit(art,{"schema":"scene-3d/1","glb":[k+".glb" for k in lots],
        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    sol=disque_lexio(disque)
    obj={n:f for k in lots for n,f in triangles(art/(k+".glb"),(0.,0.,0.))}
    plan=json.loads((RACINE/"docs/cartes/007-v1/donnees/traces.json").read_text(encoding="utf-8-sig"))
    routes=[(LineString(v["trace"]),v["largeur"]/2.) for v in plan["rues"]+plan["voies"]]
    index=STRtree([p.buffer(l) for p,l in routes])
    def marge(nom,f):
        t=f[:,:,::2]
        reste=99.
        hull=MultiPoint(t.reshape(-1,2)).convex_hull
        for i in index.query(hull.buffer(2.),predicate="intersects"):
            ligne,demi=routes[i]
            e=float(distance(ligne,polygons(t)).min())-demi
            if e<-.004:
                raise ValueError(f"{nom}, voie {i}, retrait {e:.3f} m, centre {t.mean(axis=(0,1))}")
            reste=min(reste,e)
        return reste
    marge_min=99.
    prises=0
    contacts=[]
    copies=0
    for cle,banque in fiche["instances"].items():
        for nom,q,m in lire_poses(banque):
            assert nom in obj,nom
            copies+=1
            if cle in BANQUES and "Appuis"+nom in obj:
                contacts.append(obj["Appuis"+nom]@m+q)
                marge_min=min(marge_min,marge(nom,contacts[-1]))
    visuels=[]
    for nom,f in obj.items():
        if not nom.startswith(("AppuisVolupta","Volupta","ProcheVolupta")):
            continue
        if nom.startswith("Appuis"):
            contacts.append(f)
            if "Montee" not in nom:
                d=marge(nom,f)
                marge_min=min(d,marge_min)
        else:
            visuels.append(f)
    contacts=np.concatenate(contacts)
    visuels=np.concatenate([contacts]+visuels)
    def secteur(f):
        bas,haut=f.min(axis=1),f.max(axis=1)
        def extrait(pts):
            q=np.asarray(pts)
            a,b=q.min(0),q.max(0)
            m=((bas[:,0]<=b[0]+.72)&(haut[:,0]>=a[0]-.72)&
               (bas[:,2]<=b[-1]+.72)&(haut[:,2]>=a[-1]-.72))
            return f[m]
        return extrait
    proche=secteur(contacts)
    volumes=secteur(visuels)
    approches=[]
    for x,l in RUES:
        prec=3186.
        for i in range(len(PLACES)):
            pts=parcours(i,x)
            approches.append([(x,prec),(x,pts[0][2])])
            prec=pts[-1][2]
            for a,h,z in (pts[0],pts[-1]):
                assert abs(float(sol.hauteur(a,z))-h)<.02,(i,a,z)
            for s in (-.371,0.,.371):
                ligne=parcours(i,x+s*l)
                f=proche(ligne)
                vu=volumes(ligne)
                for a,b in zip(ligne,ligne[1:]):
                    for u,h,z in np.linspace(a,b,24):
                        assert sol.hauteur(u,z)<h+.003,(i,u,h,z)
                for sens in (ligne,ligne[::-1]):
                    prises+=verifier_trajet(f,sens)
                    verifier_trajet(vu,sens,garde=.114)
        approches.append([(x,prec),(x,3884. if x==565. else 3785.)])
    approches.extend([[(245.,3480.),(760.,3480.)],[(847.,3480.),(889.,3480.)],
                       [(565.,3480.),(556.,3472.),(556.,3466.)],
                       [(565.,3781.),(565.,3864.),(565.,3889.)]])
    for z in (3261.43,3305.14,3348.86,3392.57,3436.29,3523.71,3567.43,3611.14,3654.86,3698.57,3742.29):
        approches.append([(475.,z),(664.,z)])
    # La plage se dérobe au débouché du trottoir ouest. Garder le centre de la porte praticable.
    for x,z,masque in ((565.,3566.,False),(558.71,3764.63,True)):
        a=np.array([x,sol.hauteur(x,z)+1.66,z])
        b=np.array([565.,sol.hauteur(565.,3885.)+.047,3885.])
        v=b-a
        u=np.cross(v,[0.,1.,0.])
        u/=np.linalg.norm(u)
        longueur=np.linalg.norm(v)
        m=np.stack([u,np.cross(v,u)/longueur,v/longueur],axis=1)
        f=(volumes([a,b])-a)@m
        atteint=rencontre(f,np.array([-.019,-.019,0.]),np.array([.019,.019,longueur]))
        assert bool(atteint)==masque,(x,z,atteint)
        if not masque:
            assert all(sol.hauteur(p,r)<h-.019 for p,h,r in np.linspace(a,b,233))
    approches.extend([[(565.,3764.93),(558.71,3764.63)],
                      [(565.,3882.),(476.,3881.),(431.,3881.),(389.,3905.),
                        (361.,3929.),(325.,3950.),(325.,3959.),(299.,3959.)],
                       [(325.,3950.),(325.,3972.)]])
    for chemin in approches:
        f=volumes(chemin)
        for v in (chemin,chemin[::-1]):
            prises+=suivre_sol(sol,f,v,pas=.103)
    print(sum(marches(i) for i in range(8)),"marches par rue,",prises,
          "prises de pied, marge des rues",round(marge_min,3),"m",copies,"poses",str(bilan)[:106])


if __name__=="__main__":
    base=Path(sys.argv[1]) if len(sys.argv)>1 else RACINE
    verifier(base,Path(sys.argv[2]) if len(sys.argv)>2 else base/"jeu/monde")
