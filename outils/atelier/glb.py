"""Maillages en mètres pour l’atelier. X est, Y haut, Z sud. glTF 2.0 binaire."""

from __future__ import annotations

import json
import math
import struct
from functools import lru_cache

SOMMET = struct.Struct("<6f4B")


def ajout(a, b):
    return a[0] + b[0], a[1] + b[1], a[2] + b[2]


def difference(a, b):
    return a[0] - b[0], a[1] - b[1], a[2] - b[2]


def produit(a, f):
    return a[0] * f, a[1] * f, a[2] * f


def scalaire(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def croix(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def unite(a):
    longueur = math.hypot(*a)
    if longueur < 1e-10:
        raise ValueError("Triangle ou poutre de longueur nulle")
    return produit(a, 1 / longueur)


@lru_cache(maxsize=1024)
def rvb(couleur):
    if isinstance(couleur, tuple):
        return couleur
    return tuple(bytes.fromhex(couleur.lstrip("#")))


def teinte(couleur, coefficient):
    return tuple(max(0, min(255, round(v * coefficient))) for v in rvb(couleur))


def melange(a, b, t):
    t = min(1, max(0, t))
    return tuple(round(u + (v - u) * t) for u, v in zip(rvb(a), rvb(b)))


# COLOR_0 est linéaire en glTF. Les nuanciers de travail sont donnés en sRGB.
LINEAIRE = [
    round(255 * (u / 12.92 if u <= 0.04045 else ((u + 0.055) / 1.055) ** 2.4))
    for u in (n / 255 for n in range(256))
]
HAUT = (0, 1, 0)


class Maille:
    def __init__(self, nom, role, position=(0, 0, 0), angle=0, **info):
        self.nom, self.position, self.angle = nom, position, angle
        self.extras = dict(role=role, **info)
        self.sommets = bytearray()
        self.indices = []
        self.table = {}
        self.bas = [math.inf] * 3
        self.haut = [-math.inf] * 3

    def sommet(self, p, normale, couleur):
        r, g, b = rvb(couleur)
        brut = SOMMET.pack(*p, *normale, LINEAIRE[r], LINEAIRE[g], LINEAIRE[b], 255)
        if brut not in self.table:
            xyz = struct.unpack_from("<3f", brut)
            for i, v in enumerate(xyz):
                if not math.isfinite(v):
                    raise ValueError(f"Sommet non fini · {self.nom}")
                self.bas[i] = min(self.bas[i], v)
                self.haut[i] = max(self.haut[i], v)
            self.table[brut] = len(self.table)
            self.sommets.extend(brut)
        return self.table[brut]

    def facette(self, points, couleur, vers=None, nuances=None):
        """Éventail de face convexe plane. Vérifier le sens y compris pour les faces obliques."""
        a, b, c = points[:3]
        normale = unite(croix(difference(b, a), difference(c, a)))
        inverser = vers is not None and scalaire(normale, vers) < 0
        if inverser:
            normale = produit(normale, -1)
        ids = [self.sommet(p, normale, nuances[i] if nuances else couleur) for i, p in enumerate(points)]
        if inverser:
            ids.reverse()
        for i in range(1, len(ids) - 1):
            self.indices.extend((ids[0], ids[i], ids[i + 1]))

    def pave(self, centre, u, v, w, couleur):
        """Trois demi-axes orientent le parallélépipède autour du centre."""
        for a, b, c in ((u, v, w), (v, w, u), (w, u, v)):
            for sens in (-1, 1):
                n = produit(a, sens)
                p = ajout(centre, n)
                self.facette(
                    [
                        ajout(p, ajout(produit(b, i), produit(c, j)))
                        for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))
                    ],
                    couleur,
                    n,
                )

    def bloc(self, centre, dimensions, couleur, angle=0):
        w, h, d = dimensions
        u, v = math.cos(angle), math.sin(angle)
        self.pave(centre, (u * w / 2, 0, v * w / 2), (0, h / 2, 0), (-v * d / 2, 0, u * d / 2), couleur)

    def poutre(self, debut, fin, epaisseur, couleur, hauteur=None):
        u = produit(difference(fin, debut), 0.5)
        centre = produit(ajout(debut, fin), 0.5)
        normale = HAUT if math.hypot(u[0], u[2]) > 1e-5 else (0, 0, 1)
        v = produit(unite(croix(u, normale)), epaisseur / 2)
        w = produit(unite(croix(u, v)), (hauteur or epaisseur) / 2)
        self.pave(centre, u, v, w, couleur)

    def tour(self, centre, rayon, hauteur, couleur, *, sommet=None, pans=10, couvercle=True):
        """Volume de révolution à partir du centre du pied."""
        x, y, z = centre
        r = rayon if sommet is None else sommet

        def couronne(t, h):
            return [
                (x + math.cos(math.tau * j / pans) * t, y + h, z + math.sin(math.tau * j / pans) * t)
                for j in range(pans)
            ]

        bas = couronne(rayon, 0)
        haut = couronne(r, hauteur)
        for i in range(pans):
            pts = [bas[i - 1], bas[i], haut[i]]
            if r:
                pts.append(haut[i - 1])
            self.facette(pts, couleur, difference(bas[i], centre))
        if couvercle:
            self.facette(bas, couleur, (0, -1, 0))
            if r:
                self.facette(haut, couleur, HAUT)

    def ramure(self, centre, dimensions, couleur, alea, pans=7):
        """Houppier irrégulier à facettes. Les teintes s’éclaircissent vers la cime."""
        x, y, z = centre
        a, b, c = dimensions
        anneaux = []
        for t in (-0.58, 0.1, 0.68):
            ligne = []
            for j in range(pans):
                phi = (j + t * 0.43) * math.tau / pans
                r = math.sqrt(1 - t * t) * alea.uniform(0.87, 1.08)
                ligne.append(
                    (
                        x + math.cos(phi) * a * r,
                        y + (t + alea.uniform(-0.11, 0.11)) * b,
                        z + math.sin(phi) * c * r,
                    )
                )
            anneaux.append(ligne)

        def triangle(p, q, s, f):
            self.facette([p, q, s], teinte(couleur, f * alea.uniform(0.93, 1.055)), difference(p, centre))

        for j in range(pans):
            triangle((x, y - b, z), anneaux[0][j - 1], anneaux[0][j], 0.72)
            for k in (0, 1):
                p, q = anneaux[k], anneaux[k + 1]
                triangle(p[j - 1], p[j], q[j], 0.82 + 0.14 * k)
                triangle(p[j - 1], q[j], q[j - 1], 0.86 + 0.15 * k)
            triangle((x, y + b, z), anneaux[-1][j - 1], anneaux[-1][j], 1.09)


class Scene:
    def __init__(self, extras):
        self.mailles = []
        self.extras = extras

    def maille(self, *args, **kwargs):
        m = Maille(*args, **kwargs)
        self.mailles.append(m)
        return m

    def octets(self):
        blob = bytearray()
        vues, acces, maillages, noeuds = [], [], [], []

        def vue(b, target, **kwargs):
            vues.append(dict(buffer=0, byteOffset=len(blob), byteLength=len(b), target=target, **kwargs))
            blob.extend(b)
            blob.extend(b"\0" * ((-len(blob)) % 4))
            return len(vues) - 1

        def entree(vue, type_, taille, n, offset=0, **params):
            acces.append(
                dict(bufferView=vue, byteOffset=offset, componentType=type_, count=n, type=taille, **params)
            )
            return len(acces) - 1

        for m in self.mailles:
            if not m.indices:
                continue
            v = vue(m.sommets, 34962, byteStride=SOMMET.size)
            n = len(m.table)
            attr = dict(
                POSITION=entree(v, 5126, "VEC3", n, min=m.bas, max=m.haut),
                NORMAL=entree(v, 5126, "VEC3", n, 12),
                COLOR_0=entree(v, 5121, "VEC4", n, 24, normalized=True),
            )
            fmt, code = ("H", 5123) if n < 65535 else ("I", 5125)
            k = len(m.indices)
            vi = vue(struct.pack(f"<{k}{fmt}", *m.indices), 34963)
            triangles = dict(attributes=attr, indices=entree(vi, code, "SCALAR", k), material=0)
            noeuds.append(
                dict(
                    name=m.nom,
                    mesh=len(maillages),
                    translation=m.position,
                    rotation=[0, -math.sin(m.angle / 2), 0, math.cos(m.angle / 2)],
                    extras=m.extras,
                )
            )
            maillages.append(dict(name=m.nom, primitives=[triangles]))
        if not noeuds:
            raise ValueError("La zone ne contient pas de surface modélisable")
        scene = dict(
            asset=dict(
                version="2.0",
                generator="Atelier d’Aincrad",
                copyright="2026 goldaj · contributions originales sous licence MIT",
            ),
            scene=0,
            scenes=[dict(name=self.extras["titre"], nodes=list(range(len(noeuds))), extras=self.extras)],
            nodes=noeuds,
            meshes=maillages,
            materials=[
                dict(
                    name="Teintes du plateau",
                    pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=0.92),
                )
            ],
            accessors=acces,
            bufferViews=vues,
            buffers=[dict(byteLength=len(blob))],
        )
        meta = json.dumps(scene, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
        meta += b" " * ((-len(meta)) % 4)
        return b"".join(
            [
                struct.pack("<4sIII4s", b"glTF", 2, 28 + len(meta) + len(blob), len(meta), b"JSON"),
                meta,
                struct.pack("<I4s", len(blob), b"BIN\0"),
                blob,
            ]
        )
