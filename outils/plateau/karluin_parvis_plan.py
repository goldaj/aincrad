"""La halte du 005, ses deux rues et sa liaison avec la nécropole."""

PARVIS={
    "travee":[(360.,3499.),(360.,3540.),(360.,3568.)],
    "ruines_ouest":[(320.63,3547.50),(360.,3547.50),(411.88,3547.50)],
    "ruines_nord":[(366.25,3501.88),(366.25,3547.50),(366.25,3593.13)],
    "foyer":[(366.25,3547.50),(377.94,3547.50),(378.16,3552.37),
             (374.5,3551.),(367.,3551.),(360.,3551.),(347.,3547.5),(341.,3547.5)],
    "margelle":[(325.62,3533.),(332.58,3533.),(332.58,3537.32),(333.682,3537.793),
                (334.928,3538.84),(334.928,3540.82),(333.71,3541.91),(332.58,3542.12),
                (332.58,3547.5),(334.53,3547.5),(334.53,3558.53)],
    "angle_froid":[(360.,3540.),(344.769,3531.857),(346.,3529.),(346.,3521.43),
                   (355.,3521.43),(360.,3521.43),(366.25,3521.43)],
}


def decrire(ajouter):
    for nom,pts in PARVIS.items():
        ajouter(nom,19.758,pts)


if __name__=="__main__":
    from karluin_gabarit_site import verifier_site
    from argparse import ArgumentParser

    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--dossier")
    args=parser.parse_args()
    verifier_site({nom:[(x,19.,z) for x,z in pts] for nom,pts in PARVIS.items()},
                  "Place moussue",["parvis"],instances=["PlaceMoussue005"],
                  voisins=["IlotsDeKarluin005","ArceauxDeKarluin005"],
                  dossier=args.dossier,limite=108.44)
