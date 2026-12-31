"""Volumes des intérieurs habités du 001. Même repère pour le dessin, les appuis et le plan.

Dans Blender en arrière-plan, passer la racine du dépôt puis les noms voulus après --.
Les pièces utilisent +y vers le haut et -z vers le fond. Le seuil local est en (0,0,0).
"""

import argparse
import importlib
import json
import sys
from pathlib import Path
from math import cos, sin, tau

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from ensembles_blender import preparer, livrer
from bati_formes import Facade
from maillage import FER, BLOC, PLEIN, BOIS, LAITON, FEU, LAMPE, Y, V, melange

RECETTES = {
    "palais": ("Palais001", "interieur_palais"),
    "douves": ("Douves001", "interieur_douves"),
    "eglise": ("Eglise001", "interieur_eglise"),
    "ferme": ("Ferme001", "interieur_ferme"),
    "grange": ("Grange001", "interieur_ferme"),
    "ecurie": ("Ecurie001", "interieur_ferme"),
    "auberge": ("Auberge001", "interieur_auberge"),
    "armurerie": ("Armurerie001", "interieur_armurerie"),
    "occasion": ("Occasion001", "interieur_occasion"),
    "horloger": ("Horloger001", "interieur_horloger"),
    "boulanger": ("Boulanger001", "interieur_boulanger"),
    "drapier": ("Drapier001", "interieur_drapier"),
    "potier": ("Potier001", "interieur_potier"),
    "libraire": ("Libraire001", "interieur_libraire"),
    "primeur": ("Primeur001", "interieur_primeur"),
    "cuivres": ("Cuivres001", "interieur_cuivres"),
    "epices": ("Epices001", "interieur_epices"),
    "enseignes": ("Enseignes001", "interieur_enseignes"),
    "infusions": ("Infusions001", "interieur_infusions"),
    "pavillon": ("Pavillon001", "interieur_pavillon"),
    "carillon": ("Carillon001", "interieur_moulins"),
    "huilerie": ("Huilerie001", "interieur_moulins"),
    "papeterie": ("Papeterie001", "interieur_moulins"),
    "beffroi": ("Beffroi001", "interieur_beffroi"),
    "lueurs": ("Lueurs001", "interieur_lueurs"),
    "reliure": ("Reliure001", "interieur_reliure"),
}


class Interieur:
    """Petits lots nommés éditables, un seul volume physique, une carte issue des mesures."""

    def __init__(
        self, identifiant, nom, rue, sortie, orientation=(0, 1), *, ambiance="pierre", altitude=850.0, recul=3.17
    ):
        self.lots = {}
        self.passages = []
        self.plan = dict(
            format="aincrad.interieur/1",
            id=identifiant,
            nom=nom,
            rue=rue,
            seuil=list(sortie),
            dehors=list(orientation),
            recul=recul,
            ambiance=ambiance,
            centre=[sortie[0], altitude, sortie[1]],
            axe=[[0.0, 0.0], [0.0, -1.8]],
            annexes=[],
            pieces=[],
            stations=[],
            lumieres=[],
            murs=[],
            piliers=[],
            volees=[],
            vues={},
        )
        self.appuis = self.lot("Appuis", "Appuis")

    def lot(self, cle, groupe="Architecture"):
        if cle not in self.lots:
            self.lots[cle] = Facade(cle + "_0", groupe)
        return self.lots[cle]

    def serie(self, modele, position, angle, façonner, *args, **kw):
        """Un maillage éditable, plusieurs poses dans le plan. Rester indépendant des appuis."""
        nom = "Serie" + modele
        if not nom.isascii() or not nom.isalnum():
            raise ValueError(f"Nom de série invalide {nom}")
        objet = self.lot(nom, "Séries")
        positions = self.plan.setdefault("series", {}).setdefault(nom + "_0", [])
        if not positions:
            façonner(objet, *args, **kw)
        pose = [*position, angle]
        if pose in positions:
            raise ValueError(f"Doublon dans {nom} en {pose}")
        positions.append(pose)

    def mouvement(self, modele, position, angle, reglage, façonner, *args, **kw):
        """Une série rigide pivote autour de son origine locale, sans déplacer les appuis.
        Unité de cadence en tours par heure ou par tour d'ailes dans les moulins.
        Amplitude du balancier et phase en radians, levée en mètres, rapport du galet sans unité.
        """
        tours, amplitude, phase, axe = reglage
        axes = ("z", "y", "levee", "rouleau", "cadran")
        if not (int(tours) == tours and tours and 0 <= amplitude <= tau and axe in axes):
            raise ValueError(f"Mécanisme invalide {modele}")
        if axe in axes[2:4]:
            if "moulin" not in self.plan or amplitude <= 0.0:
                raise ValueError(f"Mouvement de moulin invalide {modele}")
            if axe == "rouleau" and int(amplitude * tours) != amplitude * tours:
                raise ValueError(f"Retour discontinu du galet {modele}")
        nom = "Serie" + modele + "_0"
        self.serie(modele, position, angle, façonner, *args, **kw)
        pivots = self.plan.setdefault("pivots", {}).setdefault(nom, [])
        if len(pivots) + 1 != len(self.plan["series"][nom]):
            raise ValueError(f"Série mêlant poses fixes et mobiles {modele}")
        pivots.append([tours, amplitude, phase, axes.index(axe)])

    def piece(self, x, z, l, d, nom="", *, y=0.0, etiquette=None, sol=True):
        self.plan["pieces"].append([x, z, l, d, y])
        if nom:
            self.repere(nom, *(etiquette or (x, z)), y)
        if sol:
            self.appuis.bloc((x, y - 0.16, z), (l, 0.32, d), "8b9b8e")

    def repere(self, nom, x, z, y=0.0):
        self.plan["stations"].append([nom, x, z, y])

    def vue(self, nom, ici, cible, champ=60.0, niveau=0):
        """Hauteur des yeux dans le repère du lieu. Repères du banc uniquement."""
        self.plan["vues"][nom] = [*ici, *cible, champ, niveau]

    def bloc(self, p, taille, *, plan=True):
        self.appuis.bloc(p, taille, "b19568")
        x, y, z = p
        l, h, d = taille
        if plan:
            self.plan["murs"].append([x, z, l, d, y - h / 2.0, h])

    def pilier(self, x, z, r, h=4.0, y=0.0, n=14, *, plan=True):
        self.appuis.fut((x, y, z), (x, y + h, z), r, r, "b19568", PLEIN, n)
        if plan:
            self.plan["piliers"].append([x, z, r, y, h])

    def passe_libre(self, centre, angle, largeur, hauteur, epaisseur):
        """Conserver les cadres réellement ouverts pour les épreuves, sans nouvelle donnée en jeu."""
        self.passages.append((centre, angle, largeur, hauteur, epaisseur))

    def rampe(self, depart, arrivee, largeur):
        """Les marches sont sculptées à part. Les pieds glissent sur un plan continu."""
        a, b = V(depart), V(arrivee)
        vers = b - a
        u = Y.cross(vers).normalized() * (largeur * 0.5)
        self.appuis.face([a - u, a + u, b + u, b - u], "a49880")
        self.plan["volees"].append([*depart, *arrivee, largeur])

    def issue(self, rue, seuil, dehors, ancre, normale, *, recul=2.2, largeur=1.35, portee=2.45, accueil=1.78):
        """Sortie secondaire. Seuil sur le plateau, ancre locale au sol et normale vers la rue."""
        issues = self.plan.setdefault("issues", [])
        if len(issues) >= 9 or len(ancre) != 3 or len(seuil) != 2:
            raise ValueError(f"Issue incorrecte {rue}")
        if not (0.32 < largeur < 6 and 0.39 < recul <= portee < 7 and 0.44 < accueil < 4):
            raise ValueError(f"Dégagement de la porte {rue}")
        for v in (dehors, normale):
            if len(v) != 2 or abs(sum(x * x for x in v) - 1.0) > 1e-4:
                raise ValueError("Normale non unitaire")
        issues.append(
            dict(
                id=1100 + 10 * (self.plan["id"] - 1000) + len(issues),
                rue=rue,
                seuil=list(seuil),
                dehors=list(dehors),
                recul=recul,
                portee=portee,
                largeur_entree=largeur,
                largeur_sortie=largeur,
                accueil=accueil,
                ancre=list(ancre),
                normale=list(normale),
            )
        )

    def traverse(self, rue, salle, exterieur, interieur, direction, *, recul=2.1, dedans=1.617, largeur=1.174):
        """Deux faces d'une porte entre espaces déjà présents en surface."""
        traverses = self.plan.setdefault("traverses", [])
        if len(traverses) > 7 or abs(sum(x * x for x in direction) - 1.0) > 1e-4:
            raise ValueError(f"Traversée incorrecte {rue}")
        i = 2100 + 10 * (self.plan["id"] - 1000) + len(traverses)
        for j, (nom, p, face, t) in enumerate(
            [(rue, exterieur, direction, recul), (salle, interieur, [-x for x in direction], dedans)]
        ):
            traverses.append(
                dict(
                    id=i + j,
                    rue=nom,
                    seuil=list(p),
                    dehors=list(face),
                    recul=t,
                    autre_cote=i + 1 - j,
                    portee=t + 0.487,
                    largeur_entree=largeur,
                )
            )

    def lumiere(self, p, teinte, rayon, force, mouvement=0.0):
        self.plan["lumieres"].append([*p, teinte, rayon, force, mouvement])

    def verifier(self):
        plan = self.plan
        assert (1000 < plan["id"] < 1100 or 100001 <= plan["id"] <= 399999) and plan["pieces"] and plan["vues"]
        assert abs(sum(u * u for u in plan["dehors"]) - 1) < 1e-4
        for famille in ("pieces", "murs"):
            for x, z, l, d, *_ in plan[famille]:
                if min(l, d) <= 0:
                    raise ValueError(f"{famille} en {x},{z} sans surface")
        for nom, lot in self.lots.items():
            if not lot.faces or len(lot.uv2) != len(lot.sommets):
                raise ValueError(f"Lot vide ou incomplet {nom}")


def profil(o, x, y, z, coupes, teinte, mat=FER, n=20):
    """Profil tourné avec baguettes, cavets et doucines, y puis rayon."""
    for (a, ra), (b, rb) in zip(coupes, coupes[1:]):
        if b <= a:
            raise ValueError((a, b))
        o.fut((x, y + a, z), (x, y + b, z), ra, rb, teinte, mat, n, cap=False)
    for (h, r), sens in [(coupes[0], 1), (coupes[-1], -1)]:
        if r <= 0:
            continue
        o.face(
            [(x + r * cos(tau * i / n), y + h, z + r * sin(tau * i / n)) for i in range(0, sens * n, sens)],
            teinte,
            mat,
        )


def cercle(o, p, u, v, r, ep, ton, mat=LAITON, n=24, *, debut=0.0, fin=tau, hauteur=None, pans=5):
    """Baguette circulaire ou elliptique, dans n’importe quel plan."""
    a, b, c = V(p), V(u) * r, V(v) * (hauteur if hauteur is not None else r)
    pts = [a + b * cos(t) + c * sin(t) for t in (debut + (fin - debut) * i / n for i in range(n + 1))]
    o.courbe(pts, ep, ton, mat, pans, cap=(fin - debut) < tau, lisser=True)


def cadre(o, x, y, z, largeur, hauteur, ep, ton, mat=BOIS, profondeur=None):
    """Cadre dans le plan xy, dimensions hors tout."""
    p = profondeur or ep
    for s in (-1, 1):
        o.bloc((x + s * (largeur - ep) / 2, y, z), (ep, hauteur, p), ton, mat)
        o.bloc((x, y + s * (hauteur - ep) / 2, z), (largeur - 2 * ep, ep, p), ton, mat)


def losange(o, x, y, z, l, h, ton, mat=LAITON, saillie=0.04):
    coins = [(x - l, y, z), (x, y - h, z), (x + l, y, z), (x, y + h, z)]
    for i, p in enumerate(coins):
        o.face([p, coins[(i + 1) % 4], (x, y, z + saillie)], ton, mat)


def flamme(o, p, h, base="2994ec", milieu="61e7ff", coeur="f7ffff", brins=8):
    """Langues torses. La racine ne bouge pas, même quand les pointes oscillent."""
    x, y, z = p
    o.boule((x, y + h * 0.06, z), (h * 0.235, h * 0.119, h * 0.235), coeur, LAMPE, 10, 5)
    for i in range(brins):
        theta = tau * i / (brins - 1)
        coeff = 1.0 if i == 0 else o.r.uniform(0.33, 0.87)
        dx, dz = (0.0, 0.0) if not i else (0.165 * cos(theta), 0.165 * sin(theta))
        r = h * (0.177 if not i else o.r.uniform(0.049, 0.116))
        prec, fp, cp = [], 0.0, base
        for j, (f, k, ton) in enumerate(
            (
                (0, 0.94, base),
                (0.17, 1, coeur),
                (0.42, 0.77, milieu),
                (0.68, 0.46, base),
                (0.88, 0.19, milieu),
                (1, 0.015, coeur),
            )
        ):
            a = theta + f * 4.3
            cx = x + h * (dx * (1.0 - f * 0.45) + f * (0.078 * sin(a) + 0.11 * dx))
            cz = z + h * (dz * (1.0 - f * 0.45) + f * (0.067 * cos(a) + 0.11 * dz))
            anneau = [
                (cx + r * k * cos(tau * n / 6), y + h * f * coeff, cz + r * k * sin(tau * n / 6))
                for n in range(6)
            ]
            if j:
                for n in range(6):
                    o.face(
                        [prec[n - 1], anneau[n - 1], anneau[n], prec[n]],
                        ton,
                        FEU,
                        vent=[fp * h, f * h, f * h, fp * h],
                        tons=[cp, ton, ton, cp],
                    )
            prec, fp, cp = anneau, f, ton


def pavage(o, x, z, l, d, teintes, *, y=0.0, module=(1.2, 0.8), joint=0.013, mat=BLOC, quinconce=True):
    """Pose un lit de dalles entières et de coupes, avec un joint à fleur."""
    w, h = module
    o.bloc((x, y - 0.08, z), (l, 0.15, d), "30303b", PLEIN)
    z0 = z - d / 2
    i = 0
    while z0 < z + d / 2 - 0.0001:
        z1 = min(z0 + h, z + d / 2)
        x0 = x - l / 2
        u = w * 0.5 if quinconce and i % 2 else w
        while x0 < x + l / 2 - 0.0001:
            x1 = min(x0 + u, x + l / 2)
            if min(z1 - z0, x1 - x0) > joint:
                t = melange(o.r.choice(teintes), o.r.uniform(0.91, 1.08))
                # Sur une coupe à la cote exacte du joint, le résidu
                # flottant devient nul en simple précision dans le maillage.
                # Conserver le tirage de teinte des rangs suivants.
                if min(z1 - z0, x1 - x0) - joint > 0.00001:
                    o.bloc(
                        ((x0 + x1) / 2, y - 0.027, (z0 + z1) / 2),
                        (x1 - x0 - joint, 0.054, z1 - z0 - joint),
                        t,
                        mat,
                    )
            x0, u = x1, w
        z0 = z1
        i += 1


def exemplaires(objets, plan):
    """Les copies Blender partagent les données du premier exemplaire et suivent les mêmes poses que le jeu."""
    par_nom = {o.name: o for o in objets}
    for nom, poses in plan.get("series", {}).items():
        source = par_nom[nom]
        for j, (x, y, z, angle) in enumerate(poses):
            o = source
            if j:
                o = source.copy()
                source.users_collection[0].objects.link(o)
                o.name = f"{nom}_pose_{j:02d}"
            o.location = (x, -z, y)
            o.rotation_euler.z = -angle
            if nom in plan.get("pivots", {}):
                pivots = plan["pivots"][nom]
                if len(pivots) != len(poses):
                    raise ValueError(f"{nom} · pose sans pivot")
                tours, amp, phase, mode = pivots[j]
                o["Tours par tour d'ailes" if "moulin" in plan and mode != 4 else "Tours par heure"] = tours
                o[("Amplitude (rad)", "Amplitude (rad)", "Course (m)", "Rapport", "Amplitude (rad)")[mode]] = amp
                o["Phase (rad)"] = phase
                o["Axe local du jeu"] = ("Z", "Y", "Levée", "Galet", "Z")[mode]
                if mode == 2:
                    o.location.z += amp * (0.5 + 0.5 * sin(phase)) ** 2
                elif mode == 3:
                    if phase:
                        raise ValueError("Phase initiale des galets exigée nulle")
                else:
                    depart = amp * sin(phase) if amp else phase
                    if mode == 1:
                        o.rotation_euler.z += depart
                    else:
                        o.rotation_euler.y = -depart
        source["Nombre d’exemplaires"] = len(poses)


def fabriquer(cle, sortie):
    scene, source = RECETTES[cle]
    mats = preparer()
    if cle == "palais":
        from inscriptions_palais import graver

        graver(sortie)
    piece = importlib.import_module(source).construire(cle)
    piece.verifier()
    objets = [o.finir(mats) for o in piece.lots.values()]
    print(cle, len(objets), "objets", sum(len(o.faces) for o in piece.lots.values()), "faces", flush=True)
    p = piece.plan
    if "abords" in p:
        from contact_logis import preparer as calculer_contact

        calculer_contact(p)
    exemplaires(objets, p)
    if piece.passages:
        from tremies import verifier_passages

        print(cle, verifier_passages(piece.passages), "sondes sur les portes intérieures", flush=True)
    if p["volees"]:
        from tremies import verifier as degagement

        print(cle, degagement(p["volees"]), "sondes sur les volées visibles", flush=True)
    xmin = min(x - l / 2 for x, z, l, d, y in p["pieces"])
    xmax = max(x + l / 2 for x, z, l, d, y in p["pieces"])
    zmin = min(z - d / 2 for x, z, l, d, y in p["pieces"])
    zmax = max(z + d / 2 for x, z, l, d, y in p["pieces"])
    # Une grande maison peut isoler les séries dans un deuxième GLB. Les poses Blender
    # et les emprises restent dans le même référentiel, et la banque suit la vie de la pièce.
    banques = {cle: objets}
    if "mobilier" in p:
        nom = p["mobilier"]
        if nom != cle + "_series" or not p.get("series"):
            raise ValueError(f"Nom ou contenu de la banque de mobilier invalide pour {cle}")
        banques = {
            cle: [o for o in objets if o.name not in p["series"]],
            nom: [o for o in objets if o.name in p["series"]],
        }
        if len(banques[nom]) != len(p["series"]):
            raise ValueError(f"Série manquante pour {cle}")
    livrer(
        scene,
        "interieurs_001",
        banques,
        ((xmin + xmax) / 2, -(zmin + zmax) / 2, 3.0),
        max(xmax - xmin, zmax - zmin) * 0.91,
        masques=("Appuis",),
    )
    from surfaces import verifier_surfaces

    for nom in banques:
        verifier_surfaces(sortie / "jeu/art/interieurs_001" / (nom + ".glb"))
    return p


def lancer():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument(
        "--reperes", action="store_true", help="Resynchroniser repères et vues d’un décor inchangé"
    )
    args.add_argument(
        "--voisinage",
        action="store_true",
        help="Synchroniser seulement les poses de bâtiments et ouvrages visibles par les fenêtres",
    )
    args.add_argument("sortie", type=Path)
    args.add_argument("cles", nargs="*", metavar="LIEU")
    a = args.parse_intermixed_args(sys.argv[sys.argv.index("--") + 1 :])
    if a.voisinage and (a.reperes or not a.cles):
        args.error("Donner les bâtiments à recaler, séparément des repères")
    if set(a.cles) - RECETTES.keys():
        args.error("Choisir parmi " + ", ".join(RECETTES))
    fichier = a.sortie / "jeu/monde/interieurs_001.json"
    registre = (
        json.loads(fichier.read_text("utf-8"))
        if fichier.exists()
        else {"format": "aincrad.interieurs/1", "lieux": {}}
    )
    if registre.get("format") != "aincrad.interieurs/1":
        raise ValueError("Format des intérieurs inconnu")
    for cle in a.cles or RECETTES:
        if a.reperes or a.voisinage:
            p = registre["lieux"][cle]
            recette = importlib.import_module(RECETTES[cle][1]).construire(cle)
            recette.verifier()
            ancien, nouveau = p.copy(), recette.plan.copy()
            champs = ("stations", "vues") if a.reperes else ("lots",)
            for plan in (ancien, nouveau):
                plan.pop("contact", None)
                if a.voisinage:
                    plan["abords"] = plan["abords"].copy()
                cible = plan["abords"] if a.voisinage else plan
                for champ in champs:
                    cible.pop(champ)
            if ancien != json.loads(json.dumps(nouveau, allow_nan=False)):
                raise ValueError(f"{cle} modifié au-delà de la sélection, régénérer le bâtiment")
            if a.voisinage:
                p["abords"]["lots"] = recette.plan["abords"]["lots"]
            else:
                for champ in champs:
                    p[champ] = recette.plan[champ]
        else:
            registre["lieux"][cle] = fabriquer(cle, a.sortie)
    ids = [p["id"] for p in registre["lieux"].values()]
    ids.extend(i["id"] for p in registre["lieux"].values() for i in p.get("issues", []))
    ids.extend(i["id"] for p in registre["lieux"].values() for i in p.get("traverses", []))
    if len(set(ids)) != len(ids):
        raise ValueError("Identifiants de seuil en double")
    fichier.parent.mkdir(parents=True, exist_ok=True)
    fichier.write_text(
        json.dumps(registre, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    lancer()
