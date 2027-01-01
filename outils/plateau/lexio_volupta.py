"""Volupta, avenue des terrasses et porte de la plage."""
from lexio_volupta_ouvrage import Fabrique, P
from lexio_volupta_plan import disque_lexio,BANQUES
from lexio_volupta_escaliers import escaliers
from lexio_volupta_maisons import quartiers
from lexio_volupta_place import fontaine,marches_du_marche
from lexio_volupta_portes import portes
from lexio_volupta_rivage import rivage
from lexio_volupta_ruelles import retours,parvis


def construire(racine,nom="VoluptaLexio",disque=None):
    sol=disque_lexio(disque or racine/"jeu/monde")
    g=Fabrique(nom,"lexio",racine)
    quartiers(g,sol)
    escaliers(g)
    fontaine(g)
    marches_du_marche(g)
    portes(g,sol)
    rivage(g,sol)
    parvis(g,sol)
    retours(g,sol)
    for ligne,cle in enumerate(sorted(g.banques)):
        index=0
        for objet in g.lots[cle]:
            if not objet.name.startswith("Appuis"):
                index+=1
            objet.location=(34.*(index%10),-33.*(index//10+ligne*4),0.)
    g.finir(P(565.,20.,3540.),162.,appuis=list(BANQUES))
