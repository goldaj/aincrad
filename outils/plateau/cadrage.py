"""Cadrer les décors du plateau à partir des poses absolues du banc Godot.

L'image est repérée de 0 à 1 depuis le coin supérieur gauche. Le mode
inverse donne l'intersection d'un rayon et d'une cote *choisie*. Une
image seule n'établit ni la profondeur ni les dimensions d'un lieu.
"""

from argparse import ArgumentParser
import json
from math import hypot, isfinite, radians, tan
from pathlib import Path


class Cadre:
    """Caméra sans roulis, champ vertical conservé, Y vers le haut."""

    def __init__(self, pose, fov=68.0, format_image=16.0 / 9):
        x, y, z, u, v, w = pose
        a, b, c = u - x, v - y, w - z
        l, r = hypot(a, c), hypot(a, b, c)
        if (
            l < 1e-5
            or not all(map(isfinite, (*pose, fov, format_image)))
            or not (0 < fov < 180 and format_image > 0)
        ):
            raise ValueError("Pose verticale, angle, format ou cote invalide")
        self.oeil = (x, y, z)
        self.avant = (a / r, b / r, c / r)
        self.droite = (-c / l, 0.0, a / l)
        self.haut = (-a * b / (l * r), l / r, -b * c / (l * r))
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
            0.5 + produit(self.droite) / (distance * self.w),
            0.5 - produit(self.haut) / (distance * self.h),
            distance,
        )

    def plan(self, u, v, cote):
        """Renvoie XYZ au croisement du plan horizontal Y=cote."""
        if not all(map(isfinite, (u, v, cote))):
            raise ValueError("Coordonnée non finie")
        rayon = [
            a + (u - 0.5) * d * self.w + (0.5 - v) * h * self.h
            for a, d, h in zip(self.avant, self.droite, self.haut)
        ]
        if abs(rayon[1]) < 1.0e-8:
            raise ValueError("Rayon parallèle au plan demandé")
        distance = (cote - self.oeil[1]) / rayon[1]
        if distance <= 0:
            raise ValueError("Plan derrière l'œil ou confondu avec lui")
        return tuple(o + distance * t for o, t in zip(self.oeil, rayon))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pose")
    parser.add_argument("--serie", type=Path, default=Path(__file__).with_name("cotes.json"))
    parser.add_argument("--fov", type=float, default=68.0)
    parser.add_argument("--format", type=float, default=16 / 9, help="largeur / hauteur")
    parser.add_argument("--point", nargs=3, metavar=("X", "Y", "Z"), action="append", type=float, default=[])
    parser.add_argument("--plan", nargs=3, metavar=("U", "V", "Y"), action="append", type=float, default=[])
    a = parser.parse_args()
    if not (a.point or a.plan):
        parser.error("Indiquer au moins un --point ou un --plan")
    try:
        pose = json.loads(a.serie.read_text(encoding="utf-8-sig"))[a.pose]
        cadre = Cadre(pose, a.fov, a.format)
        for p in a.point:
            u, v, d = cadre.projeter(p)
            print(f"{p} → u={u:.4f}, v={v:.4f}, profondeur={d:.3f} m")
        for p in a.plan:
            x, y, z = cadre.plan(*p)
            print(f"{p} → X={x:.3f}, Y={y:.3f}, Z={z:.3f} m")
    except (ValueError, TypeError, KeyError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
