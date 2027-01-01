"""Talpha, les cinq pointes du lac du plateau 006."""
import json
from relief_jeu import Relief
from stachion_talpha_roche import Fabrique,P,construire_caps
from stachion_talpha_rive import construire_rives, construire_laisses
from stachion_talpha_oeil import construire_oeil
from stachion_talpha_campagne import construire_campagne


def construire(racine,nom="TalphaStachion",disque=None):
    disque=disque or racine/"jeu/monde"
    r=Relief.depuis_disque(disque/"stachion.bin",json.loads(
        (disque/"stachion.json").read_text(encoding="utf-8-sig")))
    g=Fabrique(nom,"stachion",racine)
    construire_caps(g,r)
    construire_rives(g,r)
    construire_laisses(g,r)
    construire_campagne(g,r)
    construire_oeil(g,r)
    g.finir(P(-230.,30.,-240.),681.)
