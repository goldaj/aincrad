"""Une recette par scène source, indépendante du numéro de départ en jeu."""

SCENES_005 = {
    "pavillon": "Pavillon005",
    "bastion": "BastionDesHeures005",
    "ilots": "IlotsDeKarluin005",
    "arceaux": "ArceauxDeKarluin005",
    "necropole": "Necropole005",
}


def module(nom):
    if nom not in SCENES_005:
        raise ValueError(f"Scène inconnue du 005 · {nom}")
    return "karluin_"+nom
