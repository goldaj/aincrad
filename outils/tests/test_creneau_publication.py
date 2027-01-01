"""Créneaux concurrents et expirés. Exécuter depuis la racine du dépôt."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import creneau_publication as c


class Ecritures(unittest.TestCase):
    def setUp(self):
        rep = tempfile.TemporaryDirectory()
        self.addCleanup(rep.cleanup)
        self.base = Path(rep.name)/"essai.sqlite3"

    def test_premiere_ouverture_concurrente(self):
        def demande(n):
            try:
                return c.reserver("site-"+str(n), 60., chemin=self.base)
            except TimeoutError:
                return None
        with ThreadPoolExecutor(max_workers=8) as pool:
            succes = list(filter(None,pool.map(demande,range(16))))
        self.assertEqual(len(succes),1)
        self.assertEqual(succes[0],c.etat(self.base))
        self.assertNotIn("ticket",c.public(succes[0]))

    def test_reprise_et_liberation_tardive(self):
        avant = c.reserver("site",.1,chemin=self.base)
        apres = c.reserver("site",60.,attente=2.,chemin=self.base)
        self.assertFalse(c.liberer(avant[1],self.base))
        self.assertEqual(apres,c.etat(self.base))
        self.assertTrue(c.liberer(apres[1],self.base))
        self.assertIsNone(c.etat(self.base))

    def test_processus(self):
        env = dict(os.environ,AINCRAD_CRENEAUX=str(self.base))
        cmd = [sys.executable,"-B",c.__file__,"avec","--attente","0","test",
               "--",sys.executable,"-B","-c","raise SystemExit(4)"]
        def retour():
            return subprocess.run(cmd,env=env,capture_output=True,check=False).returncode
        lot = c.reserver("registre",60.,chemin=self.base)
        self.assertEqual(retour(),75)
        self.assertTrue(c.liberer(lot[1],self.base))
        self.assertEqual(retour(),4)
        self.assertIsNone(c.etat(self.base))

    def test_interruptions(self):
        with self.assertRaises((OSError,ValueError)):
            c.executer("essai",10.,0.,[str(self.base.parent/"absent")],self.base)
        self.assertIsNone(c.etat(self.base))

    def test_bornes(self):
        for duree in [0.,-1.,301.]:
            with self.assertRaises(ValueError):
                c.reserver("essai",duree,chemin=self.base)
        self.assertIsNone(c.etat(self.base))


if __name__=="__main__":
    unittest.main()
