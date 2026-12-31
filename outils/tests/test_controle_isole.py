"""Vérifier la commande des essais d’Aincrad sans lancer de processus Windows."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from horunka.controle_isole import commande_controle  # noqa: E402


class CommandeControle(unittest.TestCase):
    def moteur(self, *options, **kwargs):
        nom = "Visite été test/Aincrad.exe"
        commande = commande_controle(nom, options, **kwargs)
        coupure = commande.index("--")
        self.assertEqual(commande[0], nom)
        self.assertEqual(commande[coupure:], ["--", "--controle", *options])
        self.assertEqual(commande[commande.index("--audio-driver") + 1], "Dummy")
        return commande[1:coupure]

    def test_marche_sans_fenetre(self):
        jeu = Path("jeu")
        args = self.moteur("--abords", projet=jeu, verbeux=True)
        self.assertIn("--headless", args)
        self.assertIn("--verbose", args)
        self.assertEqual(args[args.index("--path") + 1], str(jeu.resolve()))
        self.assertNotIn("--windowed", args)

    def test_album_et_court(self):
        for options in [("--abords", "--album", "--details"), ("--court",)]:
            with self.subTest(options=options):
                args = self.moteur(*options, "--leger")
                self.assertIn("--windowed", args)
                self.assertIn("--frame-delay", args)
                self.assertEqual(args[args.index("--rendering-method") + 1], "mobile")
                self.assertEqual(args[args.index("--xr-mode") + 1], "off")

    def test_mesure_sans_delai(self):
        for options in [("--ascension", "--cadence", "--mesure=2"), ("--mesure=2",)]:
            with self.subTest(options=options):
                args = self.moteur(*options)
                self.assertIn("1920x1080", args)
                self.assertIn("forward_plus", args)
                self.assertTrue({"--fixed-fps", "--frame-delay", "--max-fps", "--headless"}.isdisjoint(args))

    def test_script_direct_ne_lance_pas_le_controle_integre(self):
        script = Path("outils/plateau/verifier_acces_001.gd")
        for graphique in (False, True):
            args = commande_controle("Godot.exe", ["--jouer", "--lieu=e00001"],
                                    projet=Path("jeu"), script=script, graphique=graphique)
            self.assertEqual(args[args.index("--") + 1:], ["--jouer", "--lieu=e00001"])
            self.assertNotIn("--controle", args)
            self.assertEqual(args[args.index("--script") + 1], str(script.resolve()))
            self.assertEqual("--headless" in args, not graphique)
            self.assertEqual("--windowed" in args, graphique)
            self.assertEqual(args[args.index("--fixed-fps") + 1], "20" if graphique else "30")

    def test_deux_yeux_avec_shaders_xr(self):
        for profil, taille in [("quest", "1568x864"), ("cv1", "1600x864")]:
            with self.subTest(profil=profil):
                args = self.moteur("--stereo", "--profil=" + profil)
                self.assertIn(taille, args)
                self.assertIn("mobile", args)
                self.assertEqual(args[args.index("--xr-mode") + 1], "default")
