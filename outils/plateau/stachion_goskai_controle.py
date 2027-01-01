"""Essais de Goskai sur les GLB réels et sur les instances remises au plan."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
from shapely import convex_hull, multipoints

from degagements_quartiers import instances, degagements, profil
from stachion_auberge_controle import verifier_trajet
from stachion_place_controle import RACINE, scene_assets
from surfaces import surfaces, verifier_surfaces
from relief_jeu import Relief


O=np.array([35.,-36.,3230.])
Y=np.array([0.,1.,0.])
PUBLIC={"GosMeulerie","GosFournil","GosRoseraie"}


def orientation(a):
    return np.array([np.cos(a),0.,np.sin(a)])


def attributions(fiche,donnees):
    with (donnees/"implantations.csv").open(encoding="utf-8-sig",newline="") as f:
        v1={(float(row["x_est_m"]),float(row["y_sud_m"])):row for row in csv.DictReader(f)}
    poses=[]
    for familles in fiche["instances"]["goskai_ateliers"].values():
        for nom,portees in familles.items():
            if nom.startswith(("GosFeu","GosSel")): continue
            for lignes in portees.values():
                for x,y,z,a,l,h,e in np.array(lignes).reshape(-1,7):
                    row=v1[round(x,2),round(z,2)]
                    genre="arbre" if nom.startswith("GosArbre") else ("kiosque" if nom.startswith("GosComptoir") else "toit")
                    assert row["type"]==genre and abs(np.radians(float(row["angle_horaire_deg"]))-a)<.00001
                    assert abs(l*(14. if genre=="toit" else 10.)-float(row["largeur_m"]))<.001
                    assert abs(e*10.-float(row["profondeur_m"]))<.001
                    poses.append((nom,np.array([x,y,z]),a,l,e))
    assert len({tuple(q[::2]) for _,q,*_ in poses})==281
    assert sum(q[1]>-35 for _,q,*_ in poses)==11
    return poses


def verifier(racine,export):
    jeu=export/"jeu"
    dossier=jeu/"art/stachion"
    doc=json.loads((jeu/"monde/quartiers_stachion.json").read_text(encoding="utf-8"))
    fiche=doc["chantiers"]["GoskaiStachion"]
    donnees=racine/"docs/cartes/006-v1/donnees"
    plan=json.loads((donnees/"traces.json").read_text(encoding="utf-8-sig"))
    liste=sorted(set(fiche["lots"])|set(fiche["instances"]))
    scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in liste],
                        "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    sol=Relief(racine,"stachion")
    poses=attributions(fiche,donnees)
    obstacles=[[],[]]
    appuis={}
    halles=[]
    def traiter(nom,contact,f,unique=False):
        if contact and nom.startswith("GosComptoir"):
            halles.append(f)
        if contact and (nom in PUBLIC or not unique):
            appuis[nom]=f
        t=f[(f[:,:,1].min(axis=1)<-33.8)&(f[:,:,1].max(axis=1)>-35.906),:,::2]
        if len(t):
            if unique:
                obstacles[contact].append(convex_hull(multipoints(t.reshape(-1,2))))
            else:
                obstacles[contact].extend(convex_hull(multipoints(t)))
    for cle in fiche["lots"]:
        fichier=dossier/(cle+".glb")
        verifier_surfaces(fichier)
        for nom,pts,idx,_ in surfaces(fichier):
            traiter(nom,nom.startswith("Appuis"),pts[idx])
    for nom,contact,f in instances(jeu,"stachion","GoskaiStachion"):
        traiter(nom,contact,f,True)
    chemins=[(f"rue {i}",r["trace"],r["largeur"]*.5) for i,r in enumerate(plan["rues"]) if i in range(61,72)]
    voie=plan["voies"][5]
    trace=np.asarray(voie["trace"][212:270])
    chemins.append(("voie 5",trace,voie["largeur"]*.5))
    for k,nom in enumerate(("aspect","contact")):
        m=degagements(np.array(obstacles[k]),chemins)
        print(nom,"marges minimales en m",round(min(m.values()),3),"voie 5",m["voie 5"])
    pierre=appuis["AppuisRocheGoskai"]
    sommet=pierre[:,:,1].max()
    assert sommet<-2.,sommet
    reserve=min(sol.hauteur(35+x,3230+z) for x in range(-280,281,8) for z in range(-280,281,8)
                if x*x+z*z<278**2)-sommet
    assert reserve>5.
    roches=np.concatenate([pierre,appuis["AppuisDents00"],appuis["AppuisDents01"]])
    dalle=roches[(roches[:,:,1].max(axis=1)<-35.99)&(roches[:,:,1].min(axis=1)>-36.02)]
    def pieds(axe):
        return [np.array([x,-36.,z]) for x,z in axe]
    n=sum(verifier_trajet(dalle,pieds(axe),rayon=.415,pas=.174) for nom,axe,w in chemins)
    for i,j in ((0,1),(-1,-2)):
        a,b=pieds([trace[i],trace[j]])
        f=(b-a)/np.linalg.norm(b-a)
        u=np.cross(Y,f)
        pts=np.asarray([(a-f*.049+u*dx)[::2] for dx in (-3.29,-1.7,0.,1.7,3.29)])
        mes=profil(dalle,pts,-37.,-35.98)
        assert np.all((mes<-36.006)&(mes>-36.017)),mes
    print("Cave",round(reserve,2),"m sous la surface échantillonnée et",n,"appuis sur douze voies")
    etals=0
    assert len(halles)==8
    for nom,q,a,l,e in poses:
        if nom.startswith("GosComptoir"):
            def ecart(tri):
                return np.linalg.norm((tri.mean(axis=(0,1))-q)[::2])
            salle=min(halles,key=ecart)
            assert ecart(salle)<.2
            route=[q+orientation(a+np.pi/2)*e*x for x in (-5.58,5.58)]
            etals+=verifier_trajet(np.concatenate([dalle,salle]),route,rayon=.718,tete=1.932,pas=.101)
    print("Huit comptoirs",etals,"appuis")
    interieur=0
    for nom,q,a,l,e in poses:
        if nom not in PUBLIC: continue
        def pose(x,z,h=0.):
            return q+orientation(a)*(x*l)+orientation(a+np.pi/2)*(z*e)+Y*h
        trajets=[[pose(0.,6.57),pose(0.,-6.57)]]
        if nom=="GosMeulerie":
            trajets.append([pose(0.,5.821),pose(0.,3.978),pose(-3.768,3.978),pose(-5.257,3.978),
                            pose(-5.257,3.271),pose(-5.257,-2.913,2.524),pose(-5.257,-3.762,2.524),
                            pose(-3.719,-3.762,2.524),pose(-3.669,-2.629,2.524),pose(-2.836,2.829,2.524)])
        elif nom=="GosFournil":
            trajets.extend([[pose(0.,0.),pose(x,0.)] for x in (-2.326,4.043)])
        else:
            trajets.append([pose(0.,3.781),pose(3.681,2.891),pose(3.951,1.278)])
        for k,r in enumerate(trajets):
            interieur+=verifier_trajet(np.concatenate([dalle,appuis[nom]]),r,rayon=.32 if k else .694,
                                      tete=1.927,pas=.093)
    print("Verrerie, fournil, rosée",interieur,"appuis")
    def escalier(i):
        a=(i+.5)*np.pi/27
        u=orientation(a)
        return [O+u*r+Y*y for r,y in ((11.9,0.),(13.39,0.),(26.34*np.cos(np.pi/54),4.36),(28.18,4.36))]
    anneau=[O+orientation((i+.5)*np.pi/27)*28.18+Y*4.36 for i in range(15,70)]
    trajets=[escalier(15),escalier(43),anneau]
    passage=np.concatenate([dalle,appuis["AppuisGosTribune"]])
    n=sum(verifier_trajet(passage,t,rayon=.41,tete=1.914,pas=.116) for t in trajets)
    print("Deux volées et tour des verriers",n,"appuis")


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    verifier(base,Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base)
