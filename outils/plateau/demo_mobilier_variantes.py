"""Exemple synthétique de mobilier paramétrique. Génère .blend/GLB hors du jeu
et teste les triangles, les gabarits et l'anti-recoloration. Ne crée aucune adresse.
Blender --background --factory-startup --threads 1 --python-exit-code 1 \
 --python outils/plateau/demo_mobilier_variantes.py -- SORTIE_NEUVE
AGENT_TOOLKIT doit viser la copie contenant interior_audit.py et scene_assets.py épinglé.
"""
from pathlib import Path
from dataclasses import replace,asdict
import json,sys,os
from math import pi
import bpy
import numpy as np
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from mobilier_variantes import Meuble,Palette,placer,signature_structure,signature_modele,VARIANTES
from interieurs_001_blender import Interieur,exemplaires
from ensembles_blender import preparer,livrer,SCENES
from surfaces import verifier_surfaces,surfaces

DIMS={
    "etagere":(2.30,.64,2.38),"commode":(1.75,.61,1.26),"coffre":(1.58,.78,.72),
    "treteaux":(1.65,.90,.89),"pied_central":(1.65,.90,.89),"etabli":(1.65,.90,.89),
    "dossier":(1.80,.55,1.08),"coffre_siege":(1.80,.55,.57),"treteaux_banc":(1.80,.55,.48),
    "montants":(1.55,2.12,1.25),"alcove":(1.55,2.12,1.41),"baldaquin":(1.55,2.12,2.45),
}
PALETTES={
    "rangement":Palette("96734b","bd996f","5c4436","ba985c","7b6e81","e3d3b6"),
    "table":Palette("b18c60","d4b68c","6f4936","ac9051","6b7683","e2d3bb"),
    "banc":Palette("98704d","c09b75","614532","bc9f5d","718672","e5d6b8"),
    "lit":Palette("8f694c","c3a183","644633","b99b62","786589","e6d9cd"),
}

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    sortie.mkdir(parents=True,exist_ok=True)
    kit=Path(os.environ["AGENT_TOOLKIT"]).resolve(strict=True)
    sys.path.insert(0,str(kit/"tools/game-development/scene-3d"))
    from interior_audit import GLB
    mats=preparer()
    d=Interieur(100999,"Demo mobilier neutre","Aucun seuil extérieur",(0,0),(0,1))
    specs=[]
    for i,(famille,vs) in enumerate(VARIANTES.items()):
        for j,v in enumerate(vs):
            specs.append(Meuble(famille,v,*DIMS[v],170+i*10+j,PALETTES[famille]))
    # Un témoin de grain géométrique par famille, même forme et mêmes dimensions.
    originals=[specs[i] for i in (0,3,6,9)]
    graines=[replace(s,graine=s.graine+101) for s in originals]
    specs.extend(graines)
    # Témoin négatif : une recoloration ne doit pas compter comme nouvelle géométrie.
    specs.append(replace(specs[3],palette=Palette("3b5961","7aabb1","243e49","d7b05e","8e688e","d6d8d0")))
    fiches={}
    for i,s in enumerate(specs):
        col=i%4;row=i//4
        x=(col-1.5)*3.1;z=1.2-row*2.8
        nom,boite=placer(d,s,x,z,0,angle=0.)
        fiches[nom]={"famille":s.famille,"variante":s.variante,"graine":s.graine,"dimensions":[s.largeur,s.profondeur,s.hauteur],
                     "signature_structurale":signature_structure(s),"signature_modele":signature_modele(s),
                     "emprise":list(boite),"placement":[x,z]}
    assert len(fiches)==len(specs)
    # Rien n'est ajouté au registre de jeu : export de démonstration isolé.
    objets=[l.finir(mats) for l in d.lots.values()]
    exemplaires(objets,d.plan)
    SCENES["DemoVariantesMobilier"]="demo_mobilier"
    livrer("DemoVariantesMobilier","demo_mobilier",{"mobilier_demo":objets},(0,4.0,1.0),16,masques=("Appuis",))
    glb=sortie/"jeu/art/demo_mobilier/mobilier_demo.glb"
    verifier_surfaces(glb)
    model=GLB(glb)
    for nom,pts,tri,_ in surfaces(glb):
        if nom not in fiches:continue
        row=fiches[nom];w,p,h=row["dimensions"]
        minimum=np.min(pts,axis=0);maximum=np.max(pts,axis=0)
        # Gabarit de l'objet exporté, y=0 exactement ; epsilon 1cm, pas une marge de promenade.
        tol=.01
        bornes=bool(abs(minimum[1])<=tol and minimum[0]>=-w/2-tol and maximum[0]<=w/2+tol and
               minimum[2]>=-p/2-tol and maximum[2]<=p/2+tol and maximum[1]<=h+tol)
        row.update(model.shape(nom));row["bornes_ok"]=bornes
        row["aabb_min"]=[float(v) for v in minimum];row["aabb_max"]=[float(v) for v in maximum]
        if not bornes:print("ECART_BORNES",row,flush=True)
    names=list(fiches)
    signatures=[fiches[k]["shape_sha256"] for k in names]
    # Les 12 variantes et 4 graines de contrôle doivent être réellement différentes.
    verifs={
       "17_gabarits":all(v.get("bornes_ok",False) for v in fiches.values()),
       "16_structures_distinctes":len(set(signatures[:16]))==16,
       "recoloration_non_distincte":signatures[16]==signatures[3],
       "signatures_parametres_differentes_pour_12":len({fiches[k]["signature_structurale"] for k in names[:12]})==12,
       "17_appuis_conservateurs":len(d.plan["murs"])==17,
    }
    rapport={"cas":list(fiches.values()),"verifications":verifs,"lots_exportes":len(objets),"faces":sum(len(l.faces) for l in d.lots.values())}
    (sortie/"controle_mobilier.json").write_text(json.dumps(rapport,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("BILAN_MOBILIER",json.dumps(verifs,sort_keys=True),flush=True)
    print("lots",len(objets),"faces",rapport["faces"],"triangles",sum(r.get("triangles",0) for r in fiches.values()),flush=True)
    if not all(verifs.values()):raise ValueError("Écart mesures mobilier")

if __name__=="__main__":main()
