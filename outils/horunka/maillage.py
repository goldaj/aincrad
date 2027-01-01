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
LIERRE, GLYCINE, LUPIN, FOUGERE = range(16, 20)
GRÈS, ÉTOFFE, GRAVURE, CUIVRE, TERRE, ÉMAIL, FEU = range(20, 27)
CHAUME, ROC, MOUSSE = range(27, 30)
CHENE_VERT, HETRE_VERT, POMMIER, FLORAISON = range(30, 34)
BRIN, TIGE, GRAIN, CULTURE, HERBE_FINE, FLEURS_SAUVAGES, EPI, POTAGER = range(34, 42)
FER, PATE, TOILE, SILEX = range(42, 46)
LIMBE, PETALE = range(46, 48)


def decoupe(t):
    return FEUILLE <= t <= FOUGERE or CHENE_VERT <= t <= POTAGER


TAILLE = {
    TUILE: (2.9, 2.45),
    BOIS: (2.8, 1.35),
    CHAUX: (4.1, 4.1),
    BLOC: (3.4, 2.05),
    TRONC: (2.9, 4.5),
    ARDOISE: (2.9, 2.45),
    GRÈS: (2.7, 2.7),
    ÉTOFFE: (1.3, 1.3),
    GRAVURE: (1.87, 0.62),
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
    "Lierre",
    "Glycine",
    "Lupins",
    "Fougère",
    "Grès",
    "Toile",
    "Bois incisé",
    "Cuivre",
    "Argile",
    "Émail",
    "Braise",
    "Chaume",
    "Roche",
    "Lichen",
    "Chêne vert",
    "Hêtre vert",
    "Pommier",
    "Floraison",
    "Lame",
    "Paille",
    "Graine",
    "Culture",
    "Herbes fines",
    "Floraison sauvage",
    "Épis",
    "Potager",
    "Acier",
    "Croûte",
    "Nappe",
    "Silex",
    "Limbe",
    "Pétale",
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
        self.decal = (0, 0)
        self.vitrine = 3
        self.normales = {}

    def face(self, points, teinte=BLANC, mat=PLEIN, uv=None, vent=0.0, tons=None, normales=None):
        p = [V(q) for q in points]
        if mat in (
            LIERRE,
            GLYCINE,
            LUPIN,
            FLEUR,
            FLEURS_SAUVAGES,
            BRANCHE,
            HETRE_VERT,
            POMMIER,
            FLORAISON,
        ) and not self.nom.startswith("Modele_"):
            from botanique import pousse

            pousse(self, p, mat, teinte)
            return
        n, debut = len(p), len(self.sommets)
        self.sommets.extend(bvec(q) for q in p)
        if normales is not None:
            self.normales[debut] = [bvec(q) for q in normales]
        self.faces.append(tuple(range(debut, debut + n)))
        self.types.append(mat)
        if mat == VITRE:
            # La vitrine est projetée derrière le plan du verre. Le repère d'une
            # baie continue de l'appui au sommet, indépendamment des petits bois.
            face = (p[1] - p[0]).cross(p[-1] - p[0]).normalized()
            u = Y.cross(face).normalized()
            xs, ys = [q.dot(u) for q in p], [q.y for q in p]
            w, h = max(xs) - min(xs), max(ys) - min(ys)
            vent = 5.0
            if w > 0.547 and h > 0.61:
                if uv is None:
                    uv = [((x - min(xs)) / w, (max(ys) - y) / h) for x, y in zip(xs, ys)]
                piece = self.vitrine if min(ys) < 3.01 else 3
                lieu = (sum(xs) / n) * 0.777 + sum(ys) / n
                vent = float(piece) + (math.floor(lieu * 7.0) % 8) * 0.0625
        if uv is None:
            i = (p[1] - p[0]).normalized()
            k = i.cross(p[-1] - p[0]).normalized()
            j = k.cross(i)
            w, d = TAILLE.get(mat, (1.0, 1.0))
            uv = [((a - p[0]).dot(i) / w, -(a - p[0]).dot(j) / d) for a in p]
        if mat in (BOIS, GRAVURE, CHAUX, GRÈS, TRONC):
            x0, y0 = self.decal
            self.uv.extend((u + x0, 1.0 - v - y0) for u, v in uv)
        else:
            self.uv.extend((u, 1.0 - v) for u, v in uv)
        self.uv2.extend((mat, 1.0 - v) for v in vent) if isinstance(
            vent, (list, tuple)
        ) else self.uv2.extend([(mat, 1.0 - vent)] * n)
        if tons is not None:
            self.col.extend((*rgb(c), 1.0) for c in tons)
        else:
            self.col.extend([(*rgb(teinte), 1.0)] * n)

    def fibres(self, p):
        # Déplacer à la fois le fil longitudinal et les cernes entre deux planches,
        # y compris sur une porte dont tous les montants ont la même hauteur.
        x, y, z = p
        a = sin(17.314 * x + 11.517 * y + 7.113 * z)
        b = cos(9.312 * x - 21.731 * y + 27.473 * z)
        self.decal = ((0.127 * x + 0.536 * z + 0.76 * a) % 1.0, (0.254 * y + 0.217 * z + 0.578 * b) % 1.0)

    def bloc(self, p, taille, ton, mat=PLEIN, axes=AXES, dessous=True):
        """Les planches ont leur fil dans la direction la plus longue."""
        p = V(p)
        self.fibres(p)
        if mat in (BOIS, GRAVURE) and min(taille) >= 0.108 and max(taille) > 0.492:
            # Huit pans le long du fil. Les reflets restent visibles à hauteur d'œil.
            k = max(range(3), key=lambda j: taille[j])
            self.taille_douce(p, taille, ton, mat, axes, k, min(0.024, min(taille) * 0.127))
            return
        a, b, c = (i * s * 0.5 for i, s in zip(axes, taille))
        for u, v, t in ((a, b, c), (c, b, -a), (c, a, b)):
            if mat in (BOIS, TRONC) and ((u.length < v.length) == (mat == BOIS)):
                u, v = v, -u
            for signe in (-1, 1):
                if not dessous and (signe * t).normalized().y < -0.99:
                    continue
                q = p + signe * t
                x = u * signe
                self.face([q - x - v, q + x - v, q + x + v, q - x + v], ton, mat)

    def taille_douce(self, p, taille, ton, mat=BOIS, axes=AXES, k=1, coupe=0.026):
        """Biseau dans la section d'une poutre. Axe k dans la longueur."""
        self.fibres(p)
        a, b = (k + 1) % 3, (k + 2) % 3
        u, v, t = axes[a], axes[b], axes[k]
        g, h, r = taille[a] * 0.5, taille[b] * 0.5, taille[k] * 0.5
        d = min(coupe, g * 0.69, h * 0.69)
        anneau = [
            V(p) + x * u + y * v
            for x, y in (
                (g - d, h),
                (-g + d, h),
                (-g, h - d),
                (-g, -h + d),
                (-g + d, -h),
                (g - d, -h),
                (g, -h + d),
                (g, h - d),
            )
        ]
        bas, haut = [[q + t * (r * s) for q in anneau] for s in (-1, 1)]
        for i in range(8):
            j = (i + 1) % 8
            self.face([haut[i], bas[i], bas[j], haut[j]], melange(ton, 1.115) if i % 2 else ton, mat)
        self.face(haut, ton, mat)
        self.face(bas[::-1], ton, mat)

    def courbe(self, points, rayons, ton, mat=BOIS, n=7, cap=True, vent=0.0, lisser=False, *, fermer_debut=True):
        """Anneaux continus transportés le long d'une fibre ou d'une branche."""
        pts = [V(q) for q in points]
        if isinstance(rayons, (int, float)):
            rayons = [rayons] * len(pts)
        arcs = [(cos(tau * i / n), sin(tau * i / n)) for i in range(n)]
        j = axial(pts[1] - pts[0])[1]
        ordonnée = 0.0
        avant = []
        lisse = lisser or (mat in (FER, LAITON, ÉMAIL, CUIVRE, GRÈS, FRUIT) and n >= 6)
        anorm = []
        for h, p in enumerate(pts):
            axe = (pts[min(h + 1, len(pts) - 1)] - pts[max(0, h - 1)]).normalized()
            k = axe.cross(j).normalized()
            j = k.cross(axe)
            ray = [u * j + v * k for u, v in arcs]
            cercle = [p + u * rayons[h] for u in ray]
            if lisse:
                deb, fin = max(0, h - 1), min(h + 1, len(pts) - 1)
                pente = (rayons[deb] - rayons[fin]) / max(0.00001, (pts[fin] - pts[deb]).length)
                norm = [(e + axe * pente).normalized() for e in ray]
            if h:
                pas = (p - pts[h - 1]).length
                for a in range(n):
                    b = (a + 1) % n
                    uv = [
                        (a / n, ordonnée),
                        ((a + 1) / n, ordonnée),
                        ((a + 1) / n, ordonnée - pas),
                        (a / n, ordonnée - pas),
                    ]
                    poids = vent / (len(pts) - 1)
                    self.face(
                        [avant[a], avant[b], cercle[b], cercle[a]],
                        ton,
                        mat,
                        uv,
                        [(h - 1) * poids, (h - 1) * poids, h * poids, h * poids],
                        normales=[anorm[a], anorm[b], norm[b], norm[a]] if lisse else None,
                    )
                ordonnée -= pas
            elif cap and fermer_debut:
                self.face(cercle[::-1], ton, mat)
            avant = cercle
            if lisse:
                anorm = norm
        if cap:
            self.face(cercle, ton, mat, vent=vent)

    def poutre(self, a, b, ep, ton, mat=BOIS, largeur=None):
        a, b = V(a), V(b)
        self.bloc((a + b) * 0.5, ((b - a).length, ep, largeur or ep), ton, mat, axial(b - a))

    def fut(self, a, b, r0, r1, ton, mat=PLEIN, n=10, cap=True, nuance=0, angle=0, *, fermer_debut=True):
        """Tronc de cône entre deux points, avec bandes de couleur facultatives."""
        a, b = V(a), V(b)
        d = b - a
        _, j, k = axial(d)
        arceau = [j * cos(tau * i / n + angle) + k * sin(tau * i / n + angle) for i in range(n)]
        bas = [a + r0 * u for u in arceau]
        haut = [b + r1 * u for u in arceau]
        w, h = TAILLE.get(mat, (1.0, 1.0))
        pas, hy = (r0 + r1) * math.pi / n / w, d.length / h
        lisse = n >= 8 and mat in (LAITON, ÉMAIL, CUIVRE, TERRE, GRÈS, LAMPE)
        if lisse:
            axe = d * ((r0 - r1) / max(d.length_squared, 0.000001))
            norm = [(u + axe).normalized() for u in arceau]
        for i in range(n):
            suivant = (i + 1) % n
            uv = [(i * pas, hy), ((i + 1) * pas, hy), ((i + 1) * pas, 0), (i * pas, 0)]
            if mat == BOIS:
                uv = [(v, u) for u, v in uv]
            couleur = melange(ton, 1 + nuance * cos(i * 83)) if nuance else ton
            if r1 <= 1e-5:
                self.face((bas[i], bas[suivant], haut[suivant]), couleur, mat, uv[:3])
            else:
                self.face(
                    (bas[i], bas[suivant], haut[suivant], haut[i]),
                    couleur,
                    mat,
                    uv,
                    normales=[norm[i], norm[suivant], norm[suivant], norm[i]] if lisse else None,
                )
        if cap:
            if fermer_debut:
                self.face(list(reversed(bas)), ton, mat)
            if r1 > 1e-5:
                self.face(haut, ton, mat)

    def boule(self, p, taille, ton, mat=PLEIN, n=7, etages=4, nuance=0.08):
        p = V(p)
        rx, ry, rz = taille
        nord, sud = p + Y * ry, p - Y * ry

        def arrondi(points, teinte):
            # Sur un ellipsoïde la normale suit le gradient, y compris aux pôles.
            ns = None
            if mat in (FRUIT, FER, LAITON, ÉMAIL, CUIVRE, TERRE, GRÈS, LAMPE) and min(taille) > 0.0:
                ns = [
                    V((v.x / (rx * rx), v.y / (ry * ry), v.z / (rz * rz))).normalized()
                    for v in (q - p for q in points)
                ]
            self.face(points, teinte, mat, normales=ns)

        precedent = []
        for j in range(1, etages):
            h = math.pi * j / etages
            a = sin(h)
            cercle = [
                p + V((rx * a * cos(tau * i / n), ry * cos(h), rz * a * sin(tau * i / n))) for i in range(n)
            ]
            for i in range(n):
                suivant = (i + 1) % n
                couleur = melange(ton, 1 + nuance * sin(i * 701 + j * 49) + 0.21 * cos(h))
                if j == 1:
                    arrondi([nord, cercle[suivant], cercle[i]], couleur)
                else:
                    arrondi([precedent[i], precedent[suivant], cercle[suivant], cercle[i]], couleur)
                if j == etages - 1:
                    arrondi([cercle[i], cercle[suivant], sud], melange(couleur, 0.91))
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
        if self.normales:
            # Chaque coin a son propre sommet. Le tronc paraît rond, y compris à la couture UV.
            vecteurs = [(0.0, 0.0, 0.0)] * len(mesh.loops)
            for debut, boucle in self.normales.items():
                vecteurs[debut : debut + len(boucle)] = boucle
            mesh.normals_split_custom_set(vecteurs)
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
