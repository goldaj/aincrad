"""Une recette par scène éditable. Ces noms servent aussi au réexport d'une retouche Blender."""
SCENES_004 = {
    "gondoles": "Gondoles",
    "pavillon": "Pavillon",
    "corniches": "Corniches",
    "canopee": "Canopee",
    "balcon": "Balcon004",
    "palais": "Maisons004",
    "ponts": "Ponts004",
    "quais": "Quais004",
    "place": "Transfert004",
    "chantier": "Chantier004",
    "rues": "Rues004",
    "usco": "Usco",
    "yofel": "Yofel",
    "parvis": "Parvis004",
    "ramees": "Ramees004",
    "negoces": "Negoces004",
    "squares": "Squares004",
    "goulets": "Goulets004",
    "amarres": "Amarres004",
    "oratoire": "Oratoire004",
    "miroirs": "Miroirs004",
    "ailes": "Ailes004",
    "bureau": "Bureau004",
    "hall": "Hall004",
    "greve": "Greve004",
    "thermes": "Thermes004",
    "ivoire": "JardinsDuLac004",
    "loggias": "Loggias004",
    "entaille": "Entaille004",
    "aqueduc": "Aqueduc004",
    "vallons": "Vallons004",
    "ripisylve": "Ripisylve004",
    "souffleurs": "Souffleurs004",
    "verre": "Verre004",
    "village": "Village004",
    "pans": "Pans004",
    "vannes": "Vannes004",
    "fort": "Fort004",
    "marees": "Marees004",
    "voute": "Conduit004",
}


def module(nom):
    if nom not in SCENES_004:
        raise ValueError(f"Chantier de Rovia inconnu · {nom}")
    return "rovia_blender" if nom == "gondoles" else "rovia_" + nom
