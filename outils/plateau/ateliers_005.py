"""Une recette par scène source, indépendante du numéro de départ en jeu."""

SCENES_005 = {
    "pavillon": "Pavillon005",
    "bastion": "BastionDesHeures005",
    "ilots": "IlotsDeKarluin005",
    "arceaux": "ArceauxDeKarluin005",
    "necropole": "Necropole005",
    "crypte": "ChapelleEnterree005",
    "remontee": "PuitsDuJour005",
    "galeries": "GaleriesDeKarluin005",
    "caveaux": "DixCaveaux005",
    "lapidaire": "Lapidaire005",
    "tabletiers": "LogisDesTabletiers005",
    "mine": "Chevalement005",
    "filons": "LacDesFilons005",
    "corons": "MaisonsDeMananarena005",
    "bascule": "GrandeBascule005",
    "gradins": "ContrefortsDeLaMine005",
    "cafe": "CafeDeLaCouronne005",
    "verger": "OrangersEtSorbiers005",
    "halles": "HallesDeLaCouronne005",
    "cours": "CoursDeLaMine005",
    "porteur": "TransportDuMinerai005",
    "voirie": "RuesDesBerlines005",
    "ruelle": "RuelleDesLanternes005",
    "rebord": "TerrasseDesDeuxPiles005",
    "auberge": "AubergeDeKarluin005",
    "banquet": "SalleDuBlink005",
    "chambre": "ChambreDuCouchant005",
    "dais": "PortailDeKarluin005",
    "loggias": "LoggiasDesQuatreAngles005",
    "toiles": "ToilesEtCuirsDeKarluin005",
    "fete": "LampionsDeLaGrandeRue005",
    "cristal": "CristalNoir005",
    "fut": "TourDuNordEst005",
    "rempart": "CheminDeRonde005",
    "dedale": "GrandeEnceinte005",
    "marche": "HalleDesToiles005",
    "guet": "GuetDesOranges005",
    "fonte": "FonderieDuChateau005",
    "courtine": "LesTroisHerses005",
    "donjon": "LogeDuCouchant005",
    "preau": "JardinDesNeufSons005",
    "barbacane": "LicesDesTroisHerses005",
}


def module(nom):
    if nom not in SCENES_005:
        raise ValueError(f"Scène inconnue du 005 · {nom}")
    return "karluin_"+nom
