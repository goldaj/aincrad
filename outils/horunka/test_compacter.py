"""Vérifications reproductibles sur de petits paquets sans ressource du jeu."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import random
import struct
import tempfile
import unittest

import compacter as pck


def paquet(source, entrees):
    entete = bytearray(112)
    index = bytearray(struct.pack("<I", len(entrees)))
    corps = bytearray()
    for nom, donnees in entrees.items():
        b = nom.encode()
        b += bytes(-len(b) % 4)
        index.extend(struct.pack("<I", len(b)) + b)
        index.extend(pck.FICHE.pack(len(corps), len(donnees), pck.somme(donnees), 0))
        corps.extend(donnees)
        corps.extend(bytes(-len(corps) % 16))
    pck.ENTETE.pack_into(entete, 0, b"GDPC", 4, 4, 8, 0, 2, len(entete), len(entete) + len(corps))
    source.write_bytes(entete + corps + index)


class Blocs(unittest.TestCase):
    def setUp(self):
        self.z = pck.zstd.ZstdCompressor(level=1)
        self.r = random.Random(274)

    def test_longueurs(self):
        b = pck.BLOC
        for n in (1, 347, 4095, 4096, 4097, b-1, b, b+1, 2*b, 2*b+1):
            with self.subTest(n=n):
                source = self.r.randbytes(n)
                self.assertEqual(pck.developper(pck.comprimer(source, self.z)), source)
        self.assertEqual(pck.developper(pck.comprimer(b"123456", self.z, 1)), b"123456")
        with self.assertRaises(ValueError):
            pck.comprimer(b"", self.z)

    def test_paquet(self):
        bloc = self.r.randbytes(4096)
        c = self.z.compress(bloc)
        vide = self.z.compress(b"")
        # L'exporteur d'origine conserve une dernière trame de taille nulle.
        scene = (pck.COMPRESSION.pack(b"RSCC", 2, 4096, 5*4096)
                 + struct.pack("<6I", *([len(c)]*5), len(vide)) + c*5 + vide + b"RSCC")
        self.assertEqual(pck.developper(scene), bloc*5)
        with tempfile.TemporaryDirectory() as d, redirect_stdout(StringIO()):
            racine = Path(d)
            source, cible, cache, autre = (racine/n for n in ("a.pck", "b.pck", "cache", "c.pck"))
            paquet(source, {"île.scn": scene, "eau.ctex": bloc*6, "relais.gdc": b"fer"})
            pck.traiter(source, cible, cache)
            self.assertLess(cible.stat().st_size, source.stat().st_size)
            with self.assertRaises(FileExistsError):
                pck.traiter(source, cible, cache)
            with self.assertRaises(FileExistsError):
                pck.traiter(source, source)
            reprise = next(cache.rglob("*.scn"))
            pck.traiter(source, autre, cache)
            self.assertEqual(autre.read_bytes(), cible.read_bytes())
            reprise.write_bytes(b"RSCC?x")
            autre.unlink()
            pck.traiter(source, autre, cache)
            self.assertEqual(autre.read_bytes(), cible.read_bytes())
            self.assertEqual(pck.developper(reprise.read_bytes()), bloc*5)
            b = bytearray(source.read_bytes())
            b[132] ^= 4
            source.write_bytes(b)
            with self.assertRaises(ValueError):
                pck.verifier(source, cible)
            autre.unlink()
            with self.assertRaises(ValueError):
                pck.traiter(source, autre, cache)
            self.assertFalse(autre.exists())

    def test_bornes(self):
        scene = pck.comprimer(b"abc"*5000, self.z)
        for data in (scene[:-6]+scene[-4:], scene[:-4]+b"TEST", b"XXXX"+scene[4:]):
            with self.assertRaises(ValueError):
                pck.developper(data)


if __name__ == "__main__":
    unittest.main()
