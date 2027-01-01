"""Audit 006. Sol sous les deux plages, 13 et ses détours, vue des cinq caps.

python -B outils/plateau/stachion_talpha_controle.py [export] [dossier du disque]
"""
import json
from pathlib import Path
import sys
import numpy as np
from relief_jeu import Relief
from stachion_detour_controle import suivre_sol
from stachion_place_controle import RACINE, scene_assets, triangles


def trajets(plan):
    t=plan["voies"][13]
    return {"collines":t[56:],
            "greve":[(-350.,-320.),(-314.,-287.),(-311.,-284.39)],
            "oeil":[t[216],(-415.,-384.),(-433.,-369.),(-410.,-344.)],
            "druse":[(-433.,-369.),(-445.936,-357.861),(-449.63,-354.87)],
            "retour":[(-410.,-344.),(-380.,-346.),(-350.,-320.)]}


def premiere(faces,origine,direction):
    """Première intersection positive du rayon avec les deux côtés des parois."""
    a,b,c=faces.transpose(1,0,2)
    u,v=b-a,c-a
    h=np.cross(direction,v)
    det=np.einsum("ij,ij->i",u,h)
    garder=abs(det)>1.e-9
    f=1./det[garder]
    s=origine-a[garder]
    x=f*np.einsum("ij,ij->i",s,h[garder])
    q=np.cross(s,u[garder])
    y=f*(q@direction)
    t=f*np.einsum("ij,ij->i",v[garder],q)
    return t[(x>=0.)&(y>=0.)&(x+y<=1.)&(t>0.)].min(initial=np.inf)


def perspectives(r,volumes):
    """Les cinq caps doivent se détacher les uns des autres depuis chaque arrivée."""
    caps=[f"talpha_cap_{j}" for j in range(5)]
    autres=np.concatenate([f for k,f in volumes.items() if k not in caps])
    tout=np.concatenate([volumes[k] for k in caps]+[autres])
    tags=np.concatenate([np.full(len(volumes[k]),i) for i,k in enumerate(caps)]+[np.full(len(autres),-1)])
    for x,z in ((-314.,-287.),(-350.,-320.),(-410.,-344.)):
        p=np.array([x,r.hauteur(x,z)+1.66,z])
        angles=[]
        for i,k in enumerate(caps):
            a,b=np.array(r.plan["massifs"][i][3][:2])
            u=(b-a)/np.linalg.norm(b-a)
            t=a+u*42.
            q=np.array([t[0],28.,t[1]])
            d=q-p
            alpha=np.degrees(np.arctan2(d[0],d[2]))
            angles.append(round(float(alpha),1))
            d=d/np.linalg.norm(d)
            proche=premiere(tout[tags==i],p,d)
            obstacle=premiere(tout[tags!=i],p,d)
            assert proche<obstacle,(p,k,proche,obstacle)
            for s in np.linspace(.51,proche,179):
                a=p+d*s
                assert r.hauteur(a[0],a[2])<a[1],(k,a)
        assert np.diff(np.sort(angles)).min()>7.5,angles
        d=np.array([0.,.55,0.])-p
        assert premiere(tout,p,d)>1.,(p,"vue du centre")
        print((x,z),"azimuts en degrés du sud vers l'est",angles)


def verifier(export,disque):
    sys.path.insert(0,str(RACINE/"outils/horunka"))
    from source_blender import verifier_source
    assert verifier_source(export/"sources/plateau/TalphaStachion.blend")
    r=Relief.depuis_disque(disque/"stachion.bin",json.loads(
        (disque/"stachion.json").read_text(encoding="utf-8-sig")))
    art=export/"jeu/art/stachion"
    doc=json.loads((export/"jeu/monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    lots=doc["chantiers"]["TalphaStachion"]["lots"]
    audit=scene_assets.audit(art,{"schema":"scene-3d/1","glb":[k+".glb" for k in lots],
        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    appuis,volumes={},{}
    habillage=set()
    for k in lots:
        obj=list(triangles(art/(k+".glb"),(0.,0.,0.)))
        for contact,groupes in ((True,appuis),(False,volumes)):
            t=[f for nom,f in obj if nom.startswith("Appuis")==contact]
            if t:
                groupes[k]=np.concatenate(t)
        if k not in ("talpha_greve","talpha_sud"):
            continue
        sol=next(f for nom,f in obj if not nom.startswith("Proche"))
        # Les sommets, même découpés à la ligne d'eau, suivent leur triangle
        # de départ. Les coquillages sont dans le maillage de proximité.
        p=sol.reshape(-1,3)
        y=np.array([r.hauteur(x,z) for x,_,z in p])
        assert np.max(abs(p[:,1]-y-.018))<.003,(k,np.max(abs(p[:,1]-y-.018)))
        # La peau déjà contrôlée ne porte pas le corps. Dans un virage
        # en pente, sa partie amont dépasse la base d'une boîte horizontale.
        # Les coquilles, galets et plantes de ces mêmes lots restent éprouvés.
        habillage.add(k)
    perspectives(r,volumes)
    assert min(np.linalg.norm(f[:,:,::2],axis=2).min() for f in appuis.values())>229.
    for k in habillage:
        volumes[k]=next(f for nom,f in triangles(art/(k+".glb"),(0.,0.,0.)) if nom.startswith("Proche"))
    erreurs=[]
    n=0
    for genre,dico in (("appuis",appuis),("visibles",volumes)):
        faces=np.concatenate(list(dico.values()))
        lo,hi=faces[:,:,::2].min(axis=1),faces[:,:,::2].max(axis=1)
        for nom,pts in trajets(r.plan).items():
            for a,b in zip(pts,pts[1:]):
                f=faces[((lo<np.maximum(a,b)+2.5)&(hi>np.minimum(a,b)-2.5)).all(axis=1)]
                try:
                    if nom=="collines" and len(f):
                        # Sur les quatre mètres du sentier, écarter les
                        # auvents dont toute la face est au-dessus de la tête.
                        from shapely import LineString,polygons,distance
                        sol=max(r.hauteur(*a),r.hauteur(*b))
                        bas=f[(f[:,:,1].min(axis=1)<sol+2.58)&(f[:,:,1].max(axis=1)>sol+.14)]
                        if len(bas):
                            d=min(distance(LineString([a,b]),polygons(bas[:,:,::2])))
                            assert d>2.,(genre,a,b,d)
                    for chemin in ([a,b],[b,a]):
                        n+=suivre_sol(r,f,chemin,pas=.132 if nom=="collines" else .067)
                except ValueError as exc:
                    erreurs.append((genre,nom,str(exc)))
                    break
    if erreurs:
        raise AssertionError(erreurs)
    print(len(lots),"banques",n,"sondes",sum(map(len,appuis.values())),"appuis",str(audit)[:96])


if __name__=="__main__":
    verifier(Path(sys.argv[1]) if len(sys.argv)>1 else RACINE,
             Path(sys.argv[2]) if len(sys.argv)>2 else RACINE/"jeu/monde")
