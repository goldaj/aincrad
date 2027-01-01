"""Les clairières du sud et de l'ouest, avec l'entrée du huitième."""

from fabrique_blender import Fabrique, point as p
from ensembles_blender import SCENES
from relief_jeu import Relief
from friben_pres_plan import CENTRES, RAYONS, Clairiere, controle_plan, detours, rues
from friben_pres_seuil import passage
from friben_pres_bois import ARBRES, banque, semis
from friben_pres_parcelles import masure, ouest, pre
from friben_pres_lisiere import bois, lisiere


def construire(racine, nom="PresFriben", *, sol=None):
    relief = sol or Relief(racine, "friben")
    controle_plan(relief)
    SCENES[nom] = "friben"
    g = Fabrique(nom, "friben", racine)
    banque(g)
    for k, fabriquer in [(0, passage), (3, pre), (4, masure), (5, bois), (6, lisiere), (7, ouest)]:
        espace = Clairiere(relief, CENTRES[k], RAYONS[k], rues(relief, k), detours(k), 12549 + 637 * k)
        cle = f"clairiere_friben_{k}"
        secteur = (
            "SeuilDuJour",
            "",
            "",
            "Fauche",
            "PorteOubliee",
            "Hetraie",
            "FenetresDuLac",
            "AnciensPiquets",
        )[k]
        o = g.lot(cle, secteur)
        c = g.contact(cle, secteur)
        fabriquer(g, o, c, espace)
        g.ajouter(cle, o, c)
        semis(g, k, espace)
    cases = {}
    for cle in sorted(g.banques):
        for objet in g.lots[cle]:
            base = objet.name.removeprefix("Appuis")
            i = cases.setdefault(base, len(cases))
            objet.location = (536.0 + 23.0 * (i % 8), 433.0 - 25.0 * (i // 8), 0.0)
    g.finir(p(-2568.0, 18.0, 3624.0), 35.0, appuis=[ARBRES])
