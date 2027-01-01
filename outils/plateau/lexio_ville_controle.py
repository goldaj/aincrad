"""Audit du marché et de la ruelle. Lire les GLB effectivement posés par le jeu."""
from argparse import ArgumentParser
import json
from pathlib import Path
import numpy as np

from degagements_quartiers import instances, profil
from galeries_controle import Chemins
from stachion_place_controle import RACINE, scene_assets
from surfaces import surfaces, verifier_surfaces
import lexio_ville_plan as plan


def verifier_comptoir(art):
    """Les dix places et le plateau restent dénombrables sur le maillage final."""
    chemin = art/"lexio_enseigne_ronde.glb"
    appuis = np.concatenate([pts[tri] for nom, pts, tri, _ in surfaces(chemin)
                             if nom.startswith("Appuis")])
    pieds = 18.047
    def mesurer(points, h):
        hauteurs = profil(appuis, points, pieds-.16, pieds+1.18)
        if np.max(abs(hauteurs-pieds-h))>.003:
            raise ValueError(f"Hauteur d'usage attendue {h} m, relevé {hauteurs-pieds}")
    tabourets = [(3743.008+(i-2.5)*1.193, 313.824) for i in range(6)]
    mesurer(tabourets, .786)
    mesurer([(x, 312.909) for x, _ in tabourets], 1.098)
    tables = [(3741.142, 317.329), (3745.846, 317.329)]
    mesurer(tables, .786)
    mesurer([(x+s*1.081, z) for x, z in tables for s in (-1, 1)], .426)
    passages = [("salle", [(3749.71, pieds, 314.942), (3746.21, pieds, 315.086),
                            (3738.71, pieds, 315.086)], 1.331, 2.179),
                ("terrasse", [(3739., pieds, 320.23), (3749., pieds, 320.23)], 1.017, 2.109)]
    min_ = Chemins(passages)
    for nom, pts, tri, _ in surfaces(chemin):
        min_.examiner(nom, nom.startswith("Appuis"), pts[tri])
    min_.sondes(.079)


def verifier(jeu, racine, monde=None):
    carte, empreintes = plan.lire(racine)
    relief = None
    if monde is None and (jeu/"monde/lexio.bin").exists():
        monde = jeu/"monde"
    if monde is not None:
        from relief_jeu import Relief
        f = monde/"monde" if (monde/"monde/lexio.bin").exists() else monde
        source = json.loads((f/"lexio.json").read_text(encoding="utf-8"))
        relief = Relief.depuis_disque(f/"lexio.bin", source)
    trajets = []
    nsol = 0
    for groupe, i, axe, largeur in plan.rayons(carte):
        if relief:
            genre = "annexes" if groupe=="rues" else "voies"
            if source[genre][i]!=carte[groupe][i]["trace"]:
                raise ValueError(f"{groupe} {i} à revoir sur le relief")
            for a, b in zip(np.array(axe), np.array(axe)[1:]):
                u = b-a
                longueur = np.linalg.norm(u)
                v = np.array([-u[1], u[0]])/longueur
                for lat in (-largeur*.5, 0., largeur*.5):
                    for q in np.linspace(a+v*lat, b+v*lat, int(np.ceil(longueur/.52))+1):
                        if abs(relief.hauteur(*q)-plan.SOL)>.026:
                            raise ValueError(f"Vérifier le sol de {groupe} {i} en {q}")
                        nsol += 1
        trajets.append((f"{groupe} {i}", [(x, plan.SOL, z) for x, z in axe], largeur, 2.452))
    bouche = Chemins([("entrée de Min", [(3754., 18., 316.), (3750.78, 18., 314.942),
                                           (3749.34, 18., 314.942)], 1.242, 2.287)])
    rues = Chemins(trajets)
    passages = []
    for i, (t, k, f) in enumerate(plan.adresses(empreintes)):
        if t.sorte=="toit" and k in (0, 3, 5, 9):
            def seuil(s):
                x, z = t.decalage(0., t.epaisseur*.489*s)
                return x, 18.0345, z
            passages.append((f"passage {i}", [seuil(-1.), seuil(1.)], t.largeur*.158, 2.381))
        elif t.sorte=="kiosque":
            def halle(s):
                x, z = t.decalage(0., t.epaisseur*.439*s)
                return x, 18.034, z
            passages.append((f"halle {i}", [halle(-1.), halle(1.)], 2.622, 2.373))
    porches = Chemins(passages)
    doc = json.loads((jeu/"monde/quartiers_lexio.json").read_text(encoding="utf-8"))
    fiche = doc["chantiers"]["VilleLexio"]
    dossier = jeu/"art/lexio"
    glb = [cle+".glb" for cle in sorted(set(fiche["lots"])|set(fiche["instances"]))]
    scene_assets.audit(dossier, {"schema":"scene-3d/1", "glb":glb,
                       "attributes":["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"]})

    def examiner(nom, contact, faces):
        rues.examiner(nom, contact, faces)
        porches.examiner(nom, contact, faces)
        bouche.examiner(nom, contact, faces)

    for cle in fiche["lots"]:
        chemin = dossier/(cle+".glb")
        verifier_surfaces(chemin)
        for nom, pts, tri, _ in surfaces(chemin):
            if cle.startswith("lexio_paves_"):
                # À la jonction des rues rayonnantes et de la mosaïque, une
                # bordure à la cote exacte du disque produit un clignotement noir.
                distance = np.linalg.norm(pts[:, ::2]-plan.VILLE, axis=1)
                if np.any((distance<45.99) & (np.abs(pts[:, 1]-18.0275)<.0008)):
                    raise ValueError(f"{nom} · bordure superposée à la place")
            examiner(nom, nom.startswith("Appuis"), pts[tri])
    for nom, contact, faces in instances(jeu, "lexio", "VilleLexio"):
        examiner(nom, contact, faces)
    porches.sondes(.179)
    verifier_comptoir(dossier)
    print(f"{len(trajets)} axes, {rues.longueurs.sum():.2f} m en plan, {rues.total} triangles en place, "
          f"{nsol} sondes du relief externe")


if __name__=="__main__":
    analyse = ArgumentParser()
    analyse.add_argument("--jeu", type=Path, default=RACINE/"jeu")
    analyse.add_argument("--racine", type=Path, default=RACINE)
    analyse.add_argument("--monde", type=Path)
    opt = analyse.parse_args()
    verifier(opt.jeu, opt.racine, opt.monde)
