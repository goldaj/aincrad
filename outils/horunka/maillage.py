"""Petites primitives métriques au repère du jeu. L'édition reste dans Blender."""

from functools import lru_cache
import math
from math import cos, sin, tau

import bpy
import numpy as np
from mathutils import Vector as V

X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))
AXES = (X, Y, Z)
# UV1 en répétitions, UV2.x type de surface, UV2.y prise au vent.
PLEIN, TUILE, BOIS, CHAUX, BLOC, TRONC, VITRE, LAMPE, ARDOISE, LAITON, FRUIT = range(11)
FEUILLE, BRANCHE, TOUFFE, FLEUR, BLE = range(11, 16)
TAILLE = {
    TUILE: (2.9, 2.45),
    BOIS: (2.8, 1.35),
    CHAUX: (4.1, 4.1),
    BLOC: (3.4, 2.05),
    TRONC: (2.9, 4.5),
    ARDOISE: (2.9, 2.45),
}
NOMS = [
    "Couleur",
    "Tuiles",
    "Chêne",
    "Enduit",
    "Moellons",
    "Écorce",
    "Vitrage",
    "Lanterne",
    "Ardoise",
    "Ferrures",
    "Fruit",
    "Feuillage",
    "Rameaux",
    "Graminées",
    "Marguerites",
    "Blé",
]
BLANC = "ffffff"
COLLISIONS = []


@lru_cache(maxsize=1024)
def rgb(code):
    if not isinstance(code, str):
        return code
    # Teintes sRGB de l'atelier vers les couleurs de sommets linéaires de glTF.
    return tuple((int(code[i : i + 2], 16) / 255.0) ** 2.2 for i in (0, 2, 4))


def melange(a, k):
    return tuple(min(1.0, c * k) for c in rgb(a))


def axial(axe):
    i = V(axe).normalized()
    j = Z if abs(i.y) > 0.91 else Y
    k = i.cross(j).normalized()
    return i, k.cross(i), k


def rotation(a):
    return V((cos(a), 0, sin(a))), Y, V((-sin(a), 0, cos(a)))


def bvec(p):
    return (p[0], -p[2], p[1])


class Lot:
    """Un objet éditable et une boîte de visibilité par lot de géométrie."""

    def __init__(self, nom, centre=(0, 0, 0), angle=0, groupe="Village"):
        self.nom, self.centre, self.angle, self.groupe = nom, V(centre), angle, groupe
        self.sommets, self.faces, self.types, self.uv, self.uv2, self.col = [], [], [], [], [], []

    def face(self, points, teinte=BLANC, mat=PLEIN, uv=None, vent=0.0, tons=None):
        p = [V(q) for q in points]
        n, debut = len(p), len(self.sommets)
        self.sommets.extend(bvec(q) for q in p)
        self.faces.append(tuple(range(debut, debut + n)))
        self.types.append(mat)
        if uv is None:
            i = (p[1] - p[0]).normalized()
            k = i.cross(p[-1] - p[0]).normalized()
            j = k.cross(i)
            w, d = TAILLE.get(mat, (1.0, 1.0))
            uv = [((a - p[0]).dot(i) / w, -(a - p[0]).dot(j) / d) for a in p]
        self.uv.extend((u, 1.0 - v) for u, v in uv)
        self.uv2.extend((mat, 1.0 - v) for v in vent) if isinstance(
            vent, (list, tuple)
        ) else self.uv2.extend([(mat, 1.0 - vent)] * n)
        if tons is not None:
            self.col.extend((*rgb(c), 1.0) for c in tons)
        else:
            self.col.extend([(*rgb(teinte), 1.0)] * n)

    def bloc(self, p, taille, ton, mat=PLEIN, axes=AXES, dessous=True):
        """Les planches ont leur fil dans la direction la plus longue."""
        a, b, c = (i * s * 0.5 for i, s in zip(axes, taille))
        p = V(p)
        for u, v, t in ((a, b, c), (c, b, -a), (c, a, b)):
            if mat in (BOIS, TRONC) and ((u.length < v.length) == (mat == BOIS)):
                u, v = v, -u
            for signe in (-1, 1):
                if not dessous and (signe * t).normalized().y < -0.99:
                    continue
                q = p + signe * t
                x = u * signe
                self.face([q - x - v, q + x - v, q + x + v, q - x + v], ton, mat)

    def poutre(self, a, b, ep, ton, mat=BOIS, largeur=None):
        a, b = V(a), V(b)
        self.bloc((a + b) * 0.5, ((b - a).length, ep, largeur or ep), ton, mat, axial(b - a))

    def fut(self, a, b, r0, r1, ton, mat=PLEIN, n=10, cap=True, nuance=0, angle=0):
        """Tronc de cône entre deux points, avec bandes de couleur facultatives."""
        a, b = V(a), V(b)
        d = b - a
        _, j, k = axial(d)
        arceau = [j * cos(tau * i / n + angle) + k * sin(tau * i / n + angle) for i in range(n)]
        bas = [a + r0 * u for u in arceau]
        haut = [b + r1 * u for u in arceau]
        w, h = TAILLE.get(mat, (1.0, 1.0))
        pas, hy = (r0 + r1) * math.pi / n / w, d.length / h
        for i in range(n):
            l = (i + 1) % n
            uv = [(i * pas, hy), ((i + 1) * pas, hy), ((i + 1) * pas, 0), (i * pas, 0)]
            if mat == BOIS:
                uv = [(v, u) for u, v in uv]
            couleur = melange(ton, 1 + nuance * cos(i * 83)) if nuance else ton
            if r1 <= 1e-5:
                self.face((bas[i], bas[l], haut[l]), couleur, mat, uv[:3])
            else:
                self.face((bas[i], bas[l], haut[l], haut[i]), couleur, mat, uv)
        if cap:
            self.face(list(reversed(bas)), ton, mat)
            if r1 > 1e-5:
                self.face(haut, ton, mat)

    def boule(self, p, taille, ton, mat=PLEIN, n=7, etages=4, nuance=0.08):
        p = V(p)
        rx, ry, rz = taille
        nord, sud = p + Y * ry, p - Y * ry
        precedent = []
        for j in range(1, etages):
            h = math.pi * j / etages
            a = sin(h)
            cercle = [
                p + V((rx * a * cos(tau * i / n), ry * cos(h), rz * a * sin(tau * i / n))) for i in range(n)
            ]
            for i in range(n):
                l = (i + 1) % n
                couleur = melange(ton, 1 + nuance * sin(i * 701 + j * 49) + 0.21 * cos(h))
                if j == 1:
                    self.face([nord, cercle[l], cercle[i]], couleur, mat)
                else:
                    self.face([precedent[i], precedent[l], cercle[l], cercle[i]], couleur, mat)
                if j == etages - 1:
                    self.face([cercle[i], cercle[l], sud], melange(couleur, 0.73), mat)
            precedent = cercle

    def panneau(self, p, a, b, ton, mat, vent=0.0, flexible=False):
        a, b, p = V(a) * 0.5, V(b) * 0.5, V(p)
        self.face(
            [p - a - b, p + a - b, p + a + b, p - a + b],
            ton,
            mat,
            [(0, 1), (1, 1), (1, 0), (0, 0)],
            [0, 0, vent, vent] if flexible else vent,
        )

    def monde(self, point):
        return self.centre + sum((q * c for q, c in zip(rotation(self.angle), point)), V((0, 0, 0)))

    def obstacle(self, p, taille, angle=0, etiquette=""):
        """Trois dimensions pour une boîte, rayon et hauteur pour un cylindre."""
        t = [round(v, 4) for v in (*self.monde(p), self.angle + angle, *taille)]
        COLLISIONS.append([etiquette or self.nom, *t])

    def finir(self, materiaux):
        if not self.faces:
            return
        mesh = bpy.data.meshes.new(self.nom)
        mesh.from_pydata(self.sommets, [], self.faces)
        mesh.update()
        for nom, uvs in (("Tissu", self.uv), ("Surface", self.uv2)):
            couche = mesh.uv_layers.new(name=nom)
            couche.data.foreach_set("uv", np.asarray(uvs, dtype=np.float32).ravel())
        mesh.uv_layers.active_index = 0
        couleurs = mesh.color_attributes.new(name="Patine", type="FLOAT_COLOR", domain="CORNER")
        couleurs.data.foreach_set("color", np.asarray(self.col, dtype=np.float32).ravel())
        mesh.color_attributes.active_color_index = 0
        mesh.color_attributes.render_color_index = 0
        types = sorted(set(self.types))
        for t in types:
            mesh.materials.append(materiaux[t])
        mesh.polygons.foreach_set(
            "material_index", np.asarray([types.index(t) for t in self.types], dtype=np.int32)
        )
        mesh.update()
        objet = bpy.data.objects.new(self.nom, mesh)
        groupe = bpy.data.collections.get(self.groupe)
        if groupe is None:
            groupe = bpy.data.collections.new(self.groupe)
            bpy.context.scene.collection.children.link(groupe)
        groupe.objects.link(objet)
        objet.location = bvec(self.centre)
        objet.rotation_euler.z = -self.angle
        return objet
