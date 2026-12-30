"""Caler une caméra de jeu sur des repères 3D lisibles dans une planche fournie.

Usage : python outils/plateau/caler_regard.py repere.json [--vue nom] [--verifier]
Format par vue : "cadre" [largeur, hauteur], "camera" [x,y,z, lacet, site, champ, roulis],
"bornes" [[min,max], ...], "points" [[x,y,z,u,v,poids?], ...]. Angles en degrés,
lacet nul vers -z et positif vers +x, champ vertical. u ou v peut rester null.
Ne compare pas la lumière ni la ressemblance. Toujours contrôler la vue en jeu.
"""

import argparse
import json
from pathlib import Path
from math import sin, cos, tan, radians, sqrt, isfinite


def projection(camera, point, cadre):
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
    if len(cam) != 7 or len(bornes) != 7 or not 1 <= bornes[5][0] <= bornes[5][1] < 178:
        raise ValueError("Sept paramètres et limites, champ strictement intérieur à 1–178°")
    for x, (a, b) in zip(cam, bornes):
        if not a <= x <= b:
            raise ValueError(f"{x} hors intervalle [{a},{b}]")
    actifs = [i for i, (a, b) in enumerate(bornes) if a < b]
    r = list(ecarts(plan, cam))
    if len(r) < len(actifs) or not r:
        raise ValueError("Repères insuffisants pour les axes libres")

    def scalaire(u, v):
        return sum(i * j for i, j in zip(u, v))

    poids = 0.002
    cout = scalaire(r, r)
    for _ in range(120):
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
        r2 = list(ecarts(plan, variante))
        cout2 = scalaire(r2, r2)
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
    return cam, sqrt(cout / len(r))


def pose(camera, haut=False, portee=6.0):
    x, y, z, lacet, site, champ, roulis = camera
    a, b = map(radians, (lacet, site))
    mise = portee * cos(b)
    result = [x, y, z, x + mise * sin(a), y + portee * sin(b), z - mise * cos(a), champ, int(bool(haut))]
    if abs(roulis) > 0.0001:
        result.extend([0.0, roulis])
    return [round(x, 5) for x in result]


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("repere", type=Path)
    args.add_argument("--vue", action="append")
    args.add_argument("--verifier", action="store_true")
    args.add_argument("--detail", action="store_true")
    a = args.parse_args()
    plans = json.loads(a.repere.read_text("utf-8"))
    echecs = []
    for nom in a.vue or plans:
        d = plans[nom]
        cam, err = caler(d)
        print(nom, pose(cam, d.get("libre")), f"· {err:.2f} px")
        if a.detail:
            print("  Caméra", [round(x, 5) for x in cam])
            for point in d["points"]:
                print(" ", point[3:5], "→", [round(x) for x in projection(cam, point, d["cadre"])])
        if not isfinite(err) or err > d.get("tolerance", float("inf")):
            echecs.append(nom)
    if a.verifier and echecs:
        raise SystemExit("Hors tolérance : " + ", ".join(echecs))


if __name__ == "__main__":
    main()
