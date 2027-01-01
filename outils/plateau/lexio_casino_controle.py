"""Annexe de l’étage 007. Gabarits sur les véritables triangles d’export."""
from pathlib import Path
import json
import sys
import numpy as np
from shapely import LineString, MultiPoint, STRtree, polygons, distance
from stachion_place_controle import scene_assets, triangles, RACINE
from stachion_auberge_controle import verifier_trajet,rencontre
from stachion_detour_controle import suivre_sol
from lexio_volupta_plan import disque_lexio
from lexio_casino_plan import chemins,SALLE,DEPOT,CENTRE


def verifier_vis(faces,volumes,ligne,centre,rayon=.31):
    """Trois rayons en projection polaire et un gabarit tangent par corde.

    La ligne d'un limon ne se projette pas exactement sur une parallèle
    à la corde. Tester les joints réels et non le prolongement de la marche.
    """
    t=faces[:,:,::2]
    u,v=t[:,1]-t[:,0],t[:,2]-t[:,0]
    def det(a,b):
        return a[...,0]*b[...,1]-a[...,1]*b[...,0]
    d=det(u,v)
    ok=np.abs(d)>1.e-7
    u,v,d,t,y=u[ok],v[ok],d[ok],t[ok,0],faces[ok,:,1]
    prises=0
    for a,b in zip(np.array(ligne),np.array(ligne[1:])):
        x,h,z=b-a
        longueur=np.hypot(x,z)
        au=np.array([x,0.,z])/longueur
        m=np.stack([au,np.array([0.,1.,0.])-au*h/longueur,np.cross(au,[0.,1.,0.])])
        for f,garde in ((faces,.043),(volumes,.107)):
            tri=(f-a)@m.T
            assert not rencontre(tri,np.array([0.,garde,-rayon]),
                                 np.array([longueur,1.79,rayon])),(a,b,"garde")
            assert not rencontre(tri,np.array([-rayon,rayon,-rayon]),
                                 np.array([longueur+rayon,1.947,rayon])),(a,b,"angle")
        for r in (-.8*rayon,0.,.8*rayon):
            def cote(p):
                e=p[::2]-centre
                return p[::2]+e*r/np.linalg.norm(e)
            w=np.linspace(cote(a),cote(b),11)[:,None]-t
            i,j=det(w,v)/d,det(u,w)/d
            dans=(i>-.0007)&(j>-.0007)&(i+j<1.0007)
            h=y[:,0]+i*(y[:,1]-y[:,0])+j*(y[:,2]-y[:,0])
            ecart=abs(h-np.linspace(a[1],b[1],11)[:,None])
            assert (dans&(ecart<.026)).any(axis=1).all(),(a,b,r,"appui dans la vis")
            prises+=11
    return prises


def verifier(export,disque):
    sys.path.insert(0,str(RACINE/"outils/horunka"))
    from source_blender import verifier_source
    assert verifier_source(export/"sources/plateau/CasinoLexio.blend")
    art=export/"jeu/art/lexio"
    doc=json.loads((export/"jeu/monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["CasinoLexio"]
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
    contacts=np.concatenate([f for n,f in obj.items() if n.startswith("Appuis")])
    volumes=np.concatenate(list(obj.values()))
    def pres(f,ligne):
        pts=np.asarray(ligne)[:,[0,-1]]
        t=f[:,:,::2]
        return f[((t.min(axis=1)<=pts.max(axis=0)+.56)&
                  (t.max(axis=1)>=pts.min(axis=0)-.56)).all(axis=1)]
    prises=0
    for nom,ligne in chemins().items():
        f=pres(contacts,ligne)
        v=pres(volumes,ligne)
        for sens in (ligne,ligne[::-1]):
            if nom=="vis":
                prises+=verifier_vis(f,v,sens,CENTRE)
            else:
                prises+=verifier_trajet(f,sens)
                verifier_trajet(v,sens,garde=.114)
    approches=[[(800.,3468.),(800.,3526.),(800.,3600.)],[(800.,3500.),(888.,3500.)],
        [(827.29,3461.),(827.29,3637.)],[(800.,3600.),(800.,3589.5),(830.,3589.5)],
        [(799.,3500.),(799.,3504.98),(819.,3504.98)]]
    for x in (791.452,809.347):
        approches.append([(x,3524.),(x,3567.41)])
    for z in (3523.71,3567.43,3611.14):
        approches.append([(765.,z),(842.,z)])
    for ligne in approches:
        v=pres(volumes,ligne)
        for sens in (ligne,ligne[::-1]):
            prises+=suivre_sol(sol,v,sens,pas=.079)
    # Une marche involontaire sur le dernier bord signalerait un talus qui déborde.
    for x1,x2,z1,z2 in (SALLE,DEPOT):
        coins=[(x1,z1),(x2,z1),(x2,z2),(x1,z2),(x1,z1)]
        for a,b in zip(coins,coins[1:]):
            for x,z in np.linspace(a,b,421):
                assert sol.hauteur(x,z)>11.981,(x,z)
    f=contacts[(contacts[:,:,1].min(axis=1)<14.09)&(contacts[:,:,1].max(axis=1)>12.125)]
    retrait=marge("altitude des rues",f)
    print(prises,"appuis, parcours réversibles, retrait",round(retrait,3),"m",str(bilan)[:100])


if __name__=="__main__":
    base=Path(sys.argv[1]) if len(sys.argv)>1 else RACINE
    verifier(base,Path(sys.argv[2]) if len(sys.argv)>2 else base/"jeu/monde")
