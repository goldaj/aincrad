"""Cache facultatif de contours. Les triangles de collision font foi à chaque lecture."""
from hashlib import sha256
import json
from pathlib import Path
import tempfile

import numpy as np
import shapely as sh


class Contours:
    def __init__(self, dossier, recette):
        self.base = Path(dossier) if dossier else None
        self.lus = self.calcules = 0
        self.version = (np.__version__, sh.__version__, sh.geos_version_string,
                        sha256(Path(recette).read_bytes()).hexdigest())

    def projeter(self, nom, cle, lots, calcul):
        """Un enregistrement JSON par maillage, remplacé si les contacts changent."""
        if self.base is None:
            return calcul(nom, cle, lots)
        if not (nom + cle).replace("_", "").isalnum():
            raise ValueError(f"Nom de contour inconnu {nom} · {cle}")
        self.base.mkdir(parents=True, exist_ok=True)
        fichier = self.base / (nom + "-" + cle + ".json")
        somme = sha256(repr((self.version, nom, cle)).encode())
        for lot in lots:
            somme.update(repr((lot.shape, lot.dtype.str)).encode())
            somme.update(memoryview(np.ascontiguousarray(lot)).cast("B"))
        temoin = somme.hexdigest().encode()
        try:
            entete, brut = fichier.read_bytes().split(b"\n", 1)
            if entete == temoin + b" " + sha256(brut).hexdigest().encode():
                dessins = json.loads(brut)
                self.lus += 1
                return dessins
        except (FileNotFoundError, ValueError):
            pass
        dessins = calcul(nom, cle, lots)
        self.calcules += 1
        brut = json.dumps(dessins, allow_nan=False, separators=(",", ":")).encode()
        with tempfile.TemporaryDirectory(dir=self.base) as tmp:
            sortie = Path(tmp) / fichier.name
            sortie.write_bytes(temoin + b" " + sha256(brut).hexdigest().encode() + b"\n" + brut)
            sortie.replace(fichier)
        return dessins


def controler():
    """Un test sans Blender et sans plateau, dans un répertoire éphémère."""
    with tempfile.TemporaryDirectory() as dossier:
        base = Path(dossier)
        recette = base / "methode.py"
        recette.write_text("# essai", encoding="utf-8")
        cache = Contours(base, recette)
        t = np.asarray([[[1., 2., 3.], [1., 2., -3.], [0., 0., 0.]]], dtype=np.float32)

        def calcul():
            return cache.projeter("Chantier", "allege", [t], lambda n, c, lots: [float(lots[0][0, 0, 0])])

        def exiger(valeurs, lus, calcules):
            if (valeurs, cache.lus, cache.calcules) != ([float(t[0, 0, 0])], lus, calcules):
                raise ValueError(f"Contour inattendu {valeurs}, {cache.lus} repris, {cache.calcules} recalculés")

        exiger(calcul(), 0, 1)
        exiger(calcul(), 1, 1)
        t[0, 0, 0] += 1.
        exiger(calcul(), 1, 2)
        (base / "Chantier-allege.json").write_text("illisible", encoding="utf-8")
        exiger(calcul(), 1, 3)
        recette.write_text("# autre projection", encoding="utf-8")
        cache = Contours(base, recette)
        exiger(calcul(), 0, 1)
    print("Contours · reprise, déplacement, fichier illisible et nouvelle recette conformes")


if __name__ == "__main__":
    controler()


def enregistrer(cible, donnees, verifier):
    """Écrire atomiquement un plan compact ou le contrôler sans le modifier."""
    if verifier:
        # Git peut ajouter un CR juste avant l'unique LF final sous Windows.
        brut = cible.read_bytes()
        if brut.endswith(b"\r\n"):
            brut = brut[:-2]+b"\n"
        if brut != donnees:
            raise ValueError(f"Régénérer {cible.name}")
        return
    with tempfile.TemporaryDirectory(dir=cible.parent) as dossier:
        f = Path(dossier)/cible.name
        f.write_bytes(donnees)
        f.replace(cible)
