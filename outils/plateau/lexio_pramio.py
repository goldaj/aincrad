"""Pramio sur le 007, de la rose du vent au moulin de la rive basse."""
from lexio_pramio_atelier import P,Fabrique,ROOT,disque_lexio
from lexio_pramio_plan import APP,CENTRE,SOL,lire,Recul,creux
from lexio_pramio_campagne import champs,bancs,accotements
from lexio_pramio_lac import moulin,barque
from lexio_pramio_place import place,bord
from lexio_pramio_maisons import maison,boutique
from lexio_pramio_verger import kiosque,objets


def bourg(g,adresses,recul,verger):
    maisons=[maison(g,k) for k in range(12)]
    etals=[boutique(g,k) for k in range(8)]
    halles=[kiosque(g,k) for k in range(2)]
    for t,k,f in adresses:
        p=P(t.x,SOL,t.z)
        if t.sorte=="toit":
            e=(t.largeur/16.,1.,t.epaisseur/10.)
            maisons[k].pose(p,t.angle,e,93)
            for s in (-1,1):
                x,z=t.decalage(4.978*s*e[0],2.119*e[2])
                etals[(f+(3 if s>0 else 0))%8].pose(P(x,SOL,z),t.angle,e,68,181)
        elif t.sorte=="arbre":
            verger["Olivier",k].pose(p,t.angle,t.largeur/9.571)
        else:
            halles[k].pose(p,t.angle,1.)
    for typ,x,z,a,k in creux(recul):
        verger[typ,k].pose(P(x,SOL,z),a,1.,61)


def construire(racine,nom="PramioLexio",disque=None):
    g=Fabrique(nom,"lexio",racine)
    plan,adresses=lire(ROOT)
    sol=disque_lexio(disque or racine/"jeu/monde")
    verger=objets(g)
    recul=Recul(plan,adresses)
    place(g,recul)
    bord(g,plan,recul)
    bourg(g,adresses,recul,verger)
    moulin(g,sol)
    barque(g)
    champs(g,sol,verger,recul)
    bancs(g,sol,verger,recul)
    accotements(g,sol,verger)
    locaux={}
    for cle in sorted(g.banques):
        for o in g.lots[cle]:
            base=o.name.removeprefix("Appuis").removeprefix("Proche")
            i=locaux.setdefault(base,len(locaux))
            o.location=(26.*(i%8),-25.*(i//8),0.)
    g.finir(P(CENTRE[0],SOL+5.,CENTRE[1]),131.,appuis=list(APP))
