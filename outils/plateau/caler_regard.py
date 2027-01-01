"""Caler une caméra de jeu sur des repères 3D lisibles dans une planche fournie.

Usage : python outils/plateau/caler_regard.py repere.json [--vue nom] [--verifier] [--axes dossier]
Format par vue : "cadre" [largeur, hauteur], "camera" [x,y,z, lacet, site, champ, roulis],
"bornes" [[min,max], ...], "points" [[x,y,z,u,v,poids?], ...]. Angles en degrés,
lacet nul vers -z et positif vers +x, champ vertical. u ou v peut rester null.
Pour une vue de rue, ajouter le décentrement en huitième position avec sa borne.
Un poids nul réserve un témoin. Le champ facultatif robustesse borne l'influence
des grands écarts en pixels pendant le réglage. L'erreur annoncée reste quadratique.
--axes lit cotes.json et regards.json dans le dossier indiqué pour mesurer le
cadrage enregistré sans optimiser sa position. Le maximum des distances aux
témoins est comparé à limite_temoins si elle est donnée. Unités en pixels.
Ne compare pas la lumière ni la ressemblance. Toujours contrôler la vue en jeu.
"""

import argparse
import json
from pathlib import Path
from math import sin, cos, tan, radians, sqrt, isfinite, hypot, degrees, atan2

if __package__:
    from .cadrage import Cadre
else:
    from cadrage import Cadre


def projection(camera, point, cadre):
    if len(camera) == 8:
        q = pose(camera, portee=100.0, arrondir=False)
        plan = Cadre(q[:6], q[6], cadre[0] / cadre[1], decentrement=q[7], roulis=camera[6])
        x, y, _ = plan.projeter(point[:3])
        return x * cadre[0], y * cadre[1]
    x, y, z, cap, site, champ, roulis = camera
    a, b, c = map(radians, (cap, site, roulis))
    dx, dy, dz = point[0] - x, point[1] - y, point[2] - z
    u = cos(a) * dx + sin(a) * dz
    v = sin(a) * dx - cos(a) * dz
    h = cos(b) * dy - sin(b) * v
    p = sin(b) * dy + cos(b) * v
    f = cadre[1] / (2 * tan(radians(0.5 * champ)) * max(0.001, p))
    return (cadre[0] * 0.5 + f * (cos(c) * u + sin(c) * h), cadre[1] * 0.5 - f * (cos(c) * h - sin(c) * u))


def ecarts(plan, camera):
    for point in plan["points"]:
        if len(point) > 5 and point[5] == 0:
            continue
        facteur = sqrt(point[5]) if len(point) > 5 else 1.0
        for cible, ici in zip(point[3:5], projection(camera, point, plan["cadre"])):
            if cible is not None:
                yield (ici - cible) * facteur


def resoudre(mat, second):
    """Petit système, une ligne par paramètre actif au maximum."""
    n = len(mat)
    a = [[*ligne, b] for ligne, b in zip(mat, second)]
    for j in range(n):
        k = max(range(j, n), key=lambda i: abs(a[i][j]))
        a[j], a[k] = a[k], a[j]
        div = a[j][j]
        a[j] = [x / div for x in a[j]]
        for k in range(n):
            if k != j:
                t = a[k][j]
                a[k] = [x - t * z for x, z in zip(a[k], a[j])]
    return [l[-1] for l in a]


def caler(plan):
    """Ajustement local par moindres carrés amortis. Les limites égales bloquent un axe."""
    bornes = plan["bornes"]
    cam = list(plan["camera"])

    def nombre(x):
        return isinstance(x, (float, int)) and not isinstance(x, bool) and isfinite(x)

    if len(plan["cadre"]) != 2 or not all(nombre(v) and v > 0 for v in plan["cadre"]):
        raise ValueError("Largeur et hauteur du cadre strictement positives")
    if (
        len(cam) not in (7, 8)
        or len(bornes) != len(cam)
        or not all(nombre(v) for v in cam)
        or any(len(b) != 2 or not all(nombre(v) for v in b) for b in bornes)
        or not 1 <= bornes[5][0] <= bornes[5][1] < 178
    ):
        raise ValueError("Sept ou huit paramètres et limites, champ strictement intérieur à 1–178°")
    if len(cam) == 8 and (
        not 0 <= bornes[7][0] <= bornes[7][1] <= 1 or not -90 < bornes[4][0] <= bornes[4][1] < 90
    ):
        raise ValueError("Décentrement entre 0 et 1 et visée non verticale attendus")
    seuil = plan.get("robustesse")
    if seuil is not None and (not nombre(seuil) or seuil <= 0):
        raise ValueError("Seuil robuste en pixels strictement positif attendu")
    if any(
        len(p) not in (5, 6)
        or not all(nombre(v) for v in p[:3])
        or any(t is not None and not nombre(t) for t in p[3:])
        or (p[3] is None and p[4] is None and (len(p) == 5 or p[5] != 0))
        or (len(p) == 6 and (p[5] is None or p[5] < 0))
        for p in plan["points"]
    ):
        raise ValueError("Point sans cible valide ou poids négatif")
    for x, (a, b) in zip(cam, bornes):
        if not a <= x <= b:
            raise ValueError(f"{x} hors intervalle [{a},{b}]")
    actifs = [i for i, (a, b) in enumerate(bornes) if a < b]
    r = list(ecarts(plan, cam))
    if len(r) < len(actifs) or not r:
        raise ValueError("Repères insuffisants pour les axes libres")

    def cout_image(e):
        if seuil is None:
            return sum(i * i for i in e)
        return sum(2 * i * i / (hypot(1.0, i / seuil) + 1.0) for i in e)

    poids = 0.002
    cout = cout_image(r)
    for _ in range(120):
        coefficients = [1.0 / hypot(1.0, i / seuil) if seuil else 1.0 for i in r]

        def scalaire(u, v):
            return sum(i * j * w for i, j, w in zip(u, v, coefficients))

        cols = {}
        for i in actifs:
            test = cam.copy()
            pas = 1e-5 if i < 3 else 1e-4
            test[i] += pas
            cols[i] = [(a - b) / pas for a, b in zip(ecarts(plan, test), r)]
        dispo = []
        for i in actifs:
            g = scalaire(cols[i], r)
            a, b = bornes[i]
            if (cam[i] <= a and g >= 0) or (cam[i] >= b and g <= 0):
                continue
            dispo.append(i)
        if not dispo:
            break
        jtj = [[scalaire(cols[i], cols[j]) for j in dispo] for i in dispo]
        for j, ligne in enumerate(jtj):
            ligne[j] += poids * max(0.0001, ligne[j])
        correction = resoudre(jtj, [-scalaire(cols[i], r) for i in dispo])
        variante = cam.copy()
        for i, z in zip(dispo, correction):
            a, b = bornes[i]
            variante[i] = max(a, min(b, cam[i] + z))
        try:
            r2 = list(ecarts(plan, variante))
        except ValueError:
            # Un pas peut faire passer un point derrière la caméra.
            poids *= 4.0
            if poids > 1e8:
                break
            continue
        cout2 = cout_image(r2)
        if cout2 < cout:
            gagne = cout - cout2
            cam, r, cout = variante, r2, cout2
            if gagne < 1e-8:
                break
            poids = max(1e-8, poids * 0.41)
        else:
            poids *= 4.0
            if poids > 1e8:
                break
    return cam, sqrt(sum(i * i for i in r) / len(r))


def pose(camera, haut=False, portee=6.0, *, arrondir=True):
    rue = len(camera) == 8
    x, y, z, lacet, site, champ, roulis = camera[:7]
    a, b = map(radians, (lacet, site))
    mise = portee * cos(b)
    result = [
        x,
        y,
        z,
        x + mise * sin(a),
        y + portee * sin(b),
        z - mise * cos(a),
        champ,
        camera[7] if rue else int(bool(haut)),
    ]
    if abs(roulis) > 0.0001:
        result.extend([roulis] if rue else [0.0, roulis])
    return [round(x, 5) for x in result] if arrondir else result


def axes(dossier):
    """Les positions et la focale proviennent des deux registres du jeu."""
    if __package__:
        from .preparer_regards import lire_axes
    else:
        from preparer_regards import lire_axes

    cotes, registres = lire_axes(dossier)
    vus = {}
    for g in registres["groupes"]:
        for v in g["vues"]:
            nom = v["id"]
            if nom in vus:
                raise ValueError(f"{nom} · deux réglages enregistrés")
            x, y, z, u, h, w = cotes[nom]
            distance = hypot(u - x, z - w)
            if distance < 1e-6:
                raise ValueError(f"{nom} · visée verticale ou dégénérée")
            cam = [
                x,
                y,
                z,
                degrees(atan2(u - x, z - w)),
                degrees(atan2(h - y, distance)),
                v["champ"],
                v.get("roulis", 0.0),
                v.get("decentrement", 0.0),
            ]
            vus[nom] = (cam, v["source"])
    return vus


def temoins(plan, cam):
    for point in plan["points"]:
        if len(point) == 6 and point[5] == 0:
            cible = point[3:5]
            if cible == [None, None]:
                raise ValueError("Un témoin doit indiquer une coordonnée image")
            estime = projection(cam, point, plan["cadre"])
            yield hypot(*(a - b for a, b in zip(cible, estime) if a is not None))


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("repere", type=Path)
    args.add_argument("--vue", action="append")
    args.add_argument("--verifier", action="store_true")
    args.add_argument(
        "--axes", type=Path, help="Dossier contenant les angles et positions à mesurer sans les modifier"
    )
    args.add_argument("--detail", action="store_true")
    a = args.parse_args()
    plans = json.loads(a.repere.read_text("utf-8"))
    echecs = []
    enregistres = axes(a.axes) if a.axes else None
    for nom in a.vue or plans:
        d = plans[nom]
        if "noms" in d and len(d["noms"]) != len(d["points"]):
            raise ValueError(f"{nom} · décrire chaque point une fois")
        for cle in ("tolerance", "limite_temoins"):
            if cle in d and (type(d[cle]) not in (int, float) or not isfinite(d[cle]) or d[cle] < 0):
                raise ValueError(f"{nom} · {cle} invalide")
        if enregistres is not None:
            camera, source = enregistres[nom]
            if len(d["camera"]) != 8 or d.get("source", source) != source:
                raise ValueError(f"{nom} · source ou modèle de caméra incompatible")
            d = dict(d, camera=camera, bornes=[[v, v] for v in camera])
        cam, err = caler(d)
        reserve = list(temoins(d, cam))
        pire = max(reserve, default=0.0)
        print(nom, pose(cam, d.get("libre"), portee=100 if len(cam) == 8 else 6), f"· {err:.2f} px")
        if reserve:
            print(f"  {len(reserve)} témoins · écart maximal {pire:.2f} px")
        if "limite_temoins" in d and not reserve:
            raise ValueError(f"{nom} · aucun témoin réservé")
        if a.detail:
            print("  Caméra", [round(x, 5) for x in cam])
            noms = d.get("noms", [None] * len(d["points"]))
            for indice, point in enumerate(d["points"]):
                print(
                    "  témoin" if len(point) > 5 and point[5] == 0 else " ",
                    noms[indice] or f"n°{indice + 1}",
                    point[3:5],
                    "→",
                    [round(x) for x in projection(cam, point, d["cadre"])],
                )
        if (
            not isfinite(err)
            or err > d.get("tolerance", float("inf"))
            or not isfinite(pire)
            or pire > d.get("limite_temoins", float("inf"))
        ):
            echecs.append(nom)
    if a.verifier and echecs:
        raise SystemExit("Hors tolérance : " + ", ".join(echecs))


if __name__ == "__main__":
    main()
