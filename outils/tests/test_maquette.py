"""Relire le GLB comme un consommateur indépendant du générateur de maillages."""

import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import re
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atelier.maquette import construire, lire_profil, valider_zone  # noqa: E402
from atelier.plateau import Plateau, lire_json  # noqa: E402


def ouvrir(glb):
    magic, version, taille, n, typ = struct.unpack_from("<4sIII4s", glb)
    if (magic, version, taille, typ) != (b"glTF", 2, len(glb), b"JSON") or n % 4:
        raise ValueError("En-tête GLB incorrect")
    d = json.loads(glb[20 : 20 + n])
    b, typ = struct.unpack_from("<I4s", glb, 20 + n)
    if b % 4 or typ != b"BIN\0" or b != d["buffers"][0]["byteLength"] or 28 + n + b != taille:
        raise ValueError("Bloc binaire invalide")
    return d, memoryview(glb)[28 + n :]


def lire(d, bloc, ref):
    a = d["accessors"][ref]
    v = d["bufferViews"][a["bufferView"]]
    fmt = struct.Struct(
        "<"
        + {"SCALAR": "", "VEC3": "3", "VEC4": "4"}[a["type"]]
        + {5126: "f", 5125: "I", 5123: "H", 5121: "B"}[a["componentType"]]
    )
    pas = v.get("byteStride", fmt.size)
    pos = v["byteOffset"] + a.get("byteOffset", 0)
    if pos + pas * (a["count"] - 1) + fmt.size > v["byteOffset"] + v["byteLength"]:
        raise ValueError("Lecture hors de la vue du tampon")
    return [fmt.unpack_from(bloc, pos + i * pas) for i in range(a["count"])]


class Maquette(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Plateau()
        cls.base = cls.p.racine.parents[1] / "atelier" / "001"
        cls.zone = cls.p.extraire(cls.p.cadrer(lieu="horunka"))
        cls.volume = construire(cls.p, cls.zone, "horunka").octets()
        cls.d, cls.bloc = ouvrir(cls.volume)

    def test_edition_et_vue(self):
        self.assertEqual(self.zone, lire_json(self.base / "horunka.json"))
        public = (self.base / "horunka.glb").read_bytes()
        page = (self.base / "horunka.html").read_text(encoding="utf-8")
        raw = json.loads(re.search(r'id="donnees">(.+?)</script>', page).group(1))
        self.assertEqual(raw["nom"], "horunka.glb")
        self.assertTrue(base64.b64decode(raw["glb"], validate=True) == public)
        # Ne pas imposer l'arrondi binaire des fonctions trigonométriques d'une autre plateforme.
        ed, _ = ouvrir(public)
        self.assertEqual(ed["scenes"][0]["extras"], self.d["scenes"][0]["extras"])
        self.assertEqual(ed["nodes"], self.d["nodes"])

    def test_nombres_du_navigateur(self):
        def normaliser(n):
            x = float(n)
            return int(x) if x.is_integer() else x

        z = json.loads(json.dumps(self.zone, sort_keys=True), parse_float=normaliser)
        self.assertIsInstance(z["cadre"]["y"], int)
        self.assertTrue(construire(self.p, z, "horunka").octets() == self.volume)
        for cadre in [None, dict(z["cadre"], objet=73), dict(z["cadre"], x=False)]:
            with self.assertRaises(ValueError):
                valider_zone(self.p, {**z, "cadre": cadre})

    def test_position_et_sens_des_89_objets(self):
        a = self.d["scenes"][0]["extras"]
        self.assertEqual(
            (a["format"], a["unite"], a["origine_plan"]), ("aincrad.volume/1", "m", [-2834, 218, 0])
        )
        self.assertEqual((a["batiments"], a["arbres"], a["empreintes"]), (10, 79, 0))
        self.assertIn("F004", next(s for s in a["reperes"] if s["id"] == "horunka")["fans"])
        attendus = {e["id"]: e for e in self.zone["objets"]}
        for q in self.d["nodes"]:
            e = q["extras"].get("emprise")
            if not e:
                continue
            self.assertEqual(e, attendus.pop(e["id"]))
            x, y, z = q["translation"]
            self.assertEqual((x - 2834, z + 218, y), (e["x"], e["y"], e["sol"]))
            u, v, w, t = q["rotation"]
            self.assertEqual((u, w), (0, 0))
            self.assertAlmostEqual(math.hypot(v, t), 1)
            self.assertAlmostEqual(math.degrees(-2 * math.atan2(v, t)), e["rotation"])
            if q["extras"]["role"] == "bati":
                self.assertGreater(q["extras"]["faite"], q["extras"]["egout"])
        self.assertFalse(attendus)

    def test_triangles_et_normales(self):
        n = 0
        for mesh in self.d["meshes"]:
            for primitive in mesh["primitives"]:
                attr = primitive["attributes"]
                pts = lire(self.d, self.bloc, attr["POSITION"])
                normales = lire(self.d, self.bloc, attr["NORMAL"])
                couleurs = lire(self.d, self.bloc, attr["COLOR_0"])
                self.assertEqual(len(normales), len(pts))
                self.assertEqual(len(couleurs), len(pts))
                self.assertTrue(all(math.isfinite(x) for pt in pts for x in pt))
                self.assertTrue(all(abs(math.hypot(*v) - 1) < 1e-6 for v in normales))
                self.assertTrue(all(v[3] == 255 for v in couleurs))
                acc = self.d["accessors"][attr["POSITION"]]
                self.assertEqual(acc["min"], list(map(min, zip(*pts))))
                self.assertEqual(acc["max"], list(map(max, zip(*pts))))
                ids = [i for (i,) in lire(self.d, self.bloc, primitive["indices"])]
                self.assertLess(max(ids), len(pts))
                self.assertEqual(len(ids) % 3, 0)
                for j in range(0, len(ids), 3):
                    a, b, c = (pts[k] for k in ids[j : j + 3])
                    u, v, w = (b[i] - a[i] for i in range(3))
                    x, y, z = (c[i] - a[i] for i in range(3))
                    croix = (v * z - w * y, w * x - u * z, u * y - v * x)
                    self.assertGreater(math.hypot(*croix), 1e-10, mesh["name"])
                    self.assertGreater(sum(i * k for i, k in zip(croix, normales[ids[j]])), 0, mesh["name"])
                n += len(ids) // 3
        self.assertEqual(n, self.d["scenes"][0]["extras"]["triangles"])

    def test_sols_sans_profil_et_cercle(self):
        for cx, cy in [(0, -5000), (3000, 4000), (-3000, -4000), (-4999.5, 50), (-3275, -1142)]:
            with self.subTest(x=cx, y=cy):
                z = self.p.extraire(self.p.cadrer(xy=(cx, cy), cote=250))
                d, b = ouvrir(construire(self.p, z).octets())
                self.assertEqual({q["extras"]["role"] for q in d["nodes"]} - {"terrain", "emprise"}, set())
                bord = 0
                for q in d["nodes"]:
                    primitive = d["meshes"][q["mesh"]]["primitives"][0]
                    tx, ty, tz = q["translation"]
                    a = -2 * math.atan2(q["rotation"][1], q["rotation"][3])
                    co, si = math.cos(a), math.sin(a)
                    for x, y, z in lire(d, b, primitive["attributes"]["POSITION"]):
                        dx, dz = tx + x * co - z * si, tz + x * si + z * co
                        self.assertLessEqual(max(abs(dx), abs(dz)), 125.0001)
                        r = math.hypot(cx + dx, cy + dz)
                        self.assertLessEqual(r, 5000.0001)
                        if abs(r - 5000) < 0.0001:
                            bord += 1
                if math.hypot(cx, cy) > 4990:
                    self.assertGreater(bord, 15)

    def test_releve_filtre_et_refus(self):
        z = deepcopy(self.zone)
        z["reperes"] = z["reperes"][:2]
        c, source = valider_zone(self.p, z)
        self.assertEqual(source["reperes"], z["reperes"])
        self.assertEqual(c, self.p.cadrer(lieu="horunka"))
        z["reperes"].append(z["reperes"][0])
        with self.assertRaisesRegex(ValueError, "répété"):
            valider_zone(self.p, z)
        for cle in ["terrain", "objets", "edition", "format"]:
            with self.subTest(cle=cle), self.assertRaises(ValueError):
                valider_zone(self.p, {**self.zone, cle: None})
        with self.assertRaisesRegex(ValueError, "cadre"):
            lire_profil(self.p, "horunka", self.p.cadrer(lieu="horunka", cote=500))
        with self.assertRaises(ValueError):
            lire_profil(self.p, "../horunka", c)


if __name__ == "__main__":
    unittest.main()
