"""Cadrer les décors du plateau à partir des poses absolues du banc Godot.

L'image est repérée de 0 à 1 depuis le coin supérieur gauche. Le mode
inverse donne l'intersection d'un rayon et d'une cote *choisie*. Une
image seule n'établit ni la profondeur ni les dimensions d'un lieu.
"""

from argparse import ArgumentParser
import json
from math import atan2, cos, hypot, isfinite, radians, sin, tan
from pathlib import Path


class Cadre:
    """Caméra de l'atelier. Champ vertical conservé, Y en hauteur et roulis en degrés."""

    def __init__(self, pose, fov=68.0, format_image=16.0 / 9, *, decentrement=0.0, roulis=0.0):
        x, y, z, u, v, w = pose
        a, b, c = u - x, v - y, w - z
        l = hypot(a, c)
        if (
            l < 1e-5
            or not all(map(isfinite, (*pose, fov, format_image, decentrement, roulis)))
            or not (0 < fov < 180 and format_image > 0)
        ):
            raise ValueError("Pose verticale, angle, format ou cote invalide")
        self.oeil = (x, y, z)
        visee = atan2(b, l)
        decalage = visee * decentrement
        if abs(decalage) >= radians(90):
            raise ValueError("Le centre de visée doit rester devant le capteur")
        if abs(decalage) < 0.00001:
            decalage = 0.0
        angle = visee - decalage
        self.avant = (a / l * cos(angle), sin(angle), c / l * cos(angle))
        d = (-c / l, 0.0, a / l)
        h = (-a / l * sin(angle), cos(angle), -c / l * sin(angle))
        vr = radians(roulis)
        self.droite = tuple(i * cos(vr) + j * sin(vr) for i, j in zip(d, h))
        self.haut = tuple(j * cos(vr) - i * sin(vr) for i, j in zip(d, h))
        self.du = sin(vr) * tan(decalage)
        self.dv = cos(vr) * tan(decalage)
        self.h = 2 * tan(radians(0.5 * fov))
        self.w = format_image * self.h

    def projeter(self, point):
        """Coordonnées image non bornées et profondeur axiale en mètres."""
        if len(point) != 3 or not all(map(isfinite, point)):
            raise ValueError("Trois coordonnées finies attendues")

        def produit(axe):
            return sum((p - o) * d for p, o, d in zip(point, self.oeil, axe))

        distance = produit(self.avant)
        if distance <= 1.0e-6:
            raise ValueError("Point sur le plan de l'œil ou derrière lui")
        return (
            0.5 + (produit(self.droite) / distance - self.du) / self.w,
            0.5 - (produit(self.haut) / distance - self.dv) / self.h,
            distance,
        )

    def rayon(self, u, v):
        if not all(map(isfinite, (u, v))):
            raise ValueError("Coordonnée image non finie")
        return tuple(
            a + ((u - 0.5) * self.w + self.du) * d + ((0.5 - v) * self.h + self.dv) * h
            for a, d, h in zip(self.avant, self.droite, self.haut)
        )

    def plan(self, u, v, cote, *, axe="y"):
        """Croisement du rayon avec le sol Y ou un mur X ou Z d'abscisse connue."""
        if axe not in ("x", "y", "z") or not isfinite(cote):
            raise ValueError("Axe X, Y ou Z et cote finie attendus")
        rayon = self.rayon(u, v)
        i = "xyz".index(axe)
        if abs(rayon[i]) < 1.0e-8:
            raise ValueError("Rayon parallèle au plan demandé")
        distance = (cote - self.oeil[i]) / rayon[i]
        if distance <= 0:
            raise ValueError("Plan derrière l'œil ou confondu avec lui")
        return tuple(o + distance * t for o, t in zip(self.oeil, rayon))


def impacts(cadre, fichier, origine, reperes, prefixe="", limite=1, angle=0.0, *, normale_y=False):
    """Premières intersections géométriques d'un GLB de l'atelier dans le repère du modèle.

    Le matériau 0 d'une ramure peut être ajouré par le shader. Demander
    plusieurs couches avant d'attribuer le pixel à une surface donnée.
    Les autres lots, les ombres et la transparence ne sont pas simulés.
    Avec normale_y, ajouter le cosinus vertical signé de la face au résultat.
    La rotation de pose autour de Y conserve cette composante.
    """
    import numpy as np
    from surfaces import surfaces

    oeil = np.asarray(cadre.oeil) - np.asarray(origine)
    rayons = np.asarray([cadre.rayon(u, v) for u, v in reperes])
    if angle:
        if not isfinite(angle):
            raise ValueError("Angle de pose non fini")
        # Convention de Pose.local, du X positif vers Z positif. L'inverse
        # s'applique à l'œil et aux rayons, les triangles ne bougent pas.
        c, s = cos(radians(angle)), sin(radians(angle))
        inverse = np.array(((c, 0, -s), (0, 1, 0), (s, 0, c)))
        oeil = oeil @ inverse
        rayons = rayons @ inverse
    resultats = [[] for _ in reperes]
    present = False
    for nom, pts, tri, mat in surfaces(fichier, prefixe):
        if prefixe and nom != prefixe:
            continue
        present = True
        # Découpage par blocs pour les grands quartiers. Test des deux faces
        # et conservation de la profondeur axiale de la caméra.
        for premier in range(0, len(tri), 32768):
            t = tri[premier : premier + 32768]
            a, b, c = np.asarray(pts[t], dtype=np.float64).transpose(1, 0, 2)
            e, f = b - a, c - a
            o = oeil - a
            n = np.cross(e, f)
            numer = np.einsum("ij,ij->i", o, n)
            alpha = np.cross(o, f)
            beta = np.cross(e, o)
            for out, d in zip(resultats, rayons):
                denom = np.einsum("ij,j->i", n, d)
                inv = np.divide(1.0, denom, out=np.zeros_like(denom), where=np.abs(denom) > 1.0e-12)
                z = -numer * inv
                u = np.einsum("ij,j->i", alpha, d) * inv
                v = np.einsum("ij,j->i", beta, d) * inv
                for i in np.flatnonzero(
                    (z > 1.0e-5) & (u >= -1.0e-9) & (v >= -1.0e-9) & (u + v <= 1.0 + 1.0e-9)
                ):
                    contact = (float(z[i]), nom, premier + int(i), int(round(mat[t[i, 0]])), tuple(oeil + z[i] * d))
                    if normale_y:
                        contact += (float(n[i, 1]) / hypot(*n[i]),)
                    out.append(contact)
    if not present:
        raise ValueError(f"{prefixe!r} absent de {fichier.name}")
    return [sorted(l)[:limite] for l in resultats]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pose")
    parser.add_argument("--serie", type=Path, default=Path(__file__).with_name("cotes.json"))
    parser.add_argument("--fov", type=float, default=68.0)
    parser.add_argument("--format", type=float, default=16 / 9, help="largeur / hauteur")
    parser.add_argument("--point", nargs=3, metavar=("X", "Y", "Z"), action="append", type=float, default=[])
    parser.add_argument("--plan", nargs=3, metavar=("U", "V", "Y"), action="append", type=float, default=[])
    for axe in ("x", "z"):
        parser.add_argument(
            "--plan-" + axe, nargs=3, metavar=("U", "V", axe.upper()), action="append", type=float, default=[]
        )
    parser.add_argument("--decentrement", type=float, default=0.0)
    parser.add_argument("--roulis", type=float, default=0.0)
    parser.add_argument("--glb", type=Path, help="Banque du bâti déjà exportée en coordonnées locales")
    parser.add_argument("--origine", type=float, nargs=3, metavar=("X", "Y", "Z"), default=(0.0, 0.0, 0.0))
    parser.add_argument("--modele", default="", help="Nom exact du modèle avec son niveau, par exemple Cypres_0")
    parser.add_argument("--angle", type=float, default=0.0, help="Rotation de la pose de X vers Z, en degrés")
    parser.add_argument("--impact", nargs=2, type=float, metavar=("U", "V"), action="append", default=[])
    parser.add_argument("--couches", type=int, default=1)
    a = parser.parse_args()
    plans = (("y", a.plan), ("x", a.plan_x), ("z", a.plan_z))
    if not (a.point or any(pts for _, pts in plans) or a.impact):
        parser.error("Indiquer --point, --plan, --plan-x, --plan-z ou --impact")
    if a.impact and (a.glb is None or not a.modele or a.couches <= 0 or not all(map(isfinite, a.origine))):
        parser.error("Un impact demande --glb, --modele et un nombre de couches positif")
    try:
        pose = json.loads(a.serie.read_text(encoding="utf-8-sig"))[a.pose]
        cadre = Cadre(pose, a.fov, a.format, decentrement=a.decentrement, roulis=a.roulis)
        if a.impact:
            resultats = impacts(cadre, a.glb, a.origine, a.impact, a.modele, a.couches, a.angle)
            for uv, pts in zip(a.impact, resultats):
                print(f"{uv} · {len(pts)} impact(s) retenu(s)")
                for d, nom, i, m, (x, y, z) in pts:
                    print(
                        f"  {nom} · triangle {i} · matière {m} · profondeur {d:.3f} m · local ({x:.3f}, {y:.3f}, {z:.3f})"
                    )
        for p in a.point:
            u, v, d = cadre.projeter(p)
            print(f"{p} → u={u:.8f}, v={v:.8f}, profondeur={d:.3f} m")
        for axe, pts in plans:
            for p in pts:
                x, y, z = cadre.plan(*p, axe=axe)
                print(f"{p} → X={x:.3f}, Y={y:.3f}, Z={z:.3f} m")
    except (ValueError, TypeError, KeyError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
