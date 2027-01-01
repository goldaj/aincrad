"""Tester les axes d'une tour sur ses vrais GLB, appuis et détails de la banque."""
from argparse import ArgumentParser
from pathlib import Path
import json

import numpy as np
from bati_geometrie import portion
from dunes_plan import plans
from tours_controle import echantillons, verifier_niveaux

RACINE=Path(__file__).resolve().parents[2]


def approche(jeu,carte,plan,terrain):
    """Tester les deux côtés du seuil dans les unités du plateau."""
    from degagements_quartiers import instances,profil
    from shapely import LineString,polygons,intersects
    from zlib import decompress

    carte_atlas=json.loads((carte/"donnees/traces.json").read_text(encoding="utf-8-sig"))
    chemin,=[q for q in carte_atlas["voies"] if q["titre"]=="Le chemin de la tour"]
    x,y,z=plan["centre"]
    seuil=[x+plan["bas"][0],z+plan["bas"][1]]
    parvis=[3340.35,2705.4]
    approche=chemin["trace"][-8:-4]+[parvis]
    axe=LineString(approche).buffer(chemin["largeur"]/2,cap_style=2)
    pas=LineString([parvis,seuil]).buffer(.315)
    contacts=[]
    rayon=0.
    for nom,appui,t in instances(jeu,"stachion","TourDesDunes"):
        rayon=max(rayon,np.linalg.norm(t[:,:,::2]-[x,z],axis=2).max())
        if rayon>26.301 or t[:,:,1].max()>113.001:
            raise ValueError(f"{nom} · hors de l'enveloppe")
        if appui:
            contacts.append(t)
        candidats=t[(t[:,:,1].min(axis=1)<=y+2.36)&(t[:,:,1].max(axis=1)>=y+.063)]
        faces=[p for tri in candidats for p in portion(tri,y+.063,y+2.36)]
        if faces:
            empreintes=polygons(faces)
            if intersects(axe,empreintes).any() or intersects(pas,empreintes).any():
                raise ValueError(f"{nom} · obstacle sur le chemin ou le pas de porte")
    sommet=profil(np.concatenate(contacts),[(x,z)],-999.,114.)[0]
    if abs(sommet-113.)>.001 or abs(rayon-26.3)>.001:
        raise ValueError(f"Enveloppe incorrecte · rayon {rayon} m · sommet {sommet} m")
    print(f"Fût de {2*rayon:.2f} m · sommet {sommet:.3f} m · chemin de {chemin['largeur']} m libre au parvis")
    if terrain is None:
        return
    # Relire uniquement les cases traversées par les derniers mètres du chemin.
    monde=terrain/"monde"
    registre=json.loads((monde/"stachion.json").read_text(encoding="utf-8"))
    portion_voie=echantillons(approche+[seuil],[y]*(len(approche)+1))[:,::2]
    borne=portion_voie.min(axis=0),portion_voie.max(axis=0)
    tris=[]
    with (monde/"stachion.bin").open("rb") as f:
        for index,valeur in registre["secteurs"].items():
            j,i=divmod(int(index),registre["cote"])
            debut=(np.array([i,j])-registre["cote"]*.5)*registre["taille"]
            if np.any(debut+registre["taille"]<borne[0]) or np.any(debut>borne[1]):
                continue
            adresse,taille,_,n,ni=valeur[:5]
            f.seek(adresse)
            contenu=decompress(f.read(taille))
            sommets=np.frombuffer(contenu,"<f4",n*3).reshape(-1,3)
            idx=np.frombuffer(contenu,"<i4",ni,20*n).reshape(-1,3)
            t=sommets[idx]
            t=t[(t[:,:,::2].max(axis=1)>=borne[0]).all(axis=1)&(t[:,:,::2].min(axis=1)<=borne[1]).all(axis=1)]
            tris.append(t)
    h=profil(np.concatenate(tris),portion_voie,-999.,999.)
    if np.max(abs(h-y))>.005:
        raise ValueError(f"Raccord au sol · Y {min(h):.3f} à {max(h):.3f} m")
    print(f"{len(h)} contrôles de terrain sur l'approche à Y {y:.2f} m")


def verifier(jeu,carte,parvis,terrain):
    attendus=plans(carte,parvis)
    total,montee=verifier_niveaux(jeu,"dunes",attendus)
    approche(jeu,carte,attendus[0],terrain)
    print(f"{len(attendus)} niveaux et {total} appuis · surélévation locale {montee:.3f} m")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--jeu",type=Path,default=RACINE/"jeu")
    parser.add_argument("--carte",type=Path,default=RACINE/"docs/cartes/006-v1")
    parser.add_argument("--parvis",type=int,default=707)
    parser.add_argument("--terrain",type=Path,help="Dossier jeu contenant le relief du 006")
    args=parser.parse_args()
    verifier(args.jeu,args.carte,args.parvis,args.terrain)
