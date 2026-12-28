"""Les registres conservent les alternatives. Le lecteur explique le seul dessin retenu."""

from copy import deepcopy


def pour_lecture(corpus):
    plan = deepcopy(corpus)
    del plan["ecarts"]
    plan["complements"] = (
        "marche porte-est venelles colonne porte-nord maison-haute crete disque".split()
    )
    lieux = plan["lieux"]
    for q in lieux + list(plan["noms"].values()):
        q.pop("ecarts", None)
    plan["noms"]["urbus"]["situation_et_limite"] = (
        "La ville est creusée dans une mesa. Le correctif japonais du livret confirme le nom."
    )
    plan["noms"]["marome"]["situation_et_limite"] = (
        "Le nom du village et sa situation au sud-est sont transmis par les traductions."
    )
    mesures = {k for q in lieux for k in q["cotes"]}
    plan["cotes"] = {k: v for k, v in plan["cotes"].items() if k in mesures}
    for cote in plan["cotes"].values():
        cote.pop("comparaisons")
    emprunts = {
        "F002": (
            "D’Urbus au sud forestier",
            "Le croquis japonais d’Atwiki réunit les hautes terres autour d’un couloir et groupe Taran et la tour au-delà. Il n’a ni échelle ni flèche du nord.",
            "WM2 W2",
        ),
        "F012": (
            "L’isolement du jardin",
            "Living in Aincrad insiste sur le contraste entre la hauteur isolée du sud et la traversée de l’ouest. Nous en faisons un cadre sombre autour de l’herbe claire. L’arbre, la source et les parois viennent du roman.",
            "FLIA",
        ),
    }
    assert {k for q in lieux for k in q["fans"]} == emprunts.keys()
    plan["fans"] = {
        k: dict(
            id=k,
            support=plan["fans"][k]["support"],
            auteur_ou_collectif=plan["fans"][k]["auteur_ou_collectif"],
            secteur=titre,
            lecture_du_support=motif,
            sources_fans=refs,
        )
        for k, (titre, motif, refs) in emprunts.items()
    }
    actifs = {n for q in lieux for n in q["preuves"]}
    assert actifs <= set(range(1, 36)) | {49, 50, 52}
    docs = plan["lectures"] = [q if n in actifs else None for n, q in enumerate(plan["lectures"], 1)]

    # Les fiches qui réunissaient plusieurs supports sont recentrées sur le motif adopté.
    def garder(n, constat, repere=None):
        d = docs[n - 1]
        if d:
            d["constat"] = constat
            if repere:
                d["repere"] = repere

    garder(
        5,
        "L’escalier de pierre tourne à gauche du seuil à mi-falaise. Le texte compte 48 marches. Un champ et des hauteurs herbeuses séparent l’arrivée d’Urbus, à environ un kilomètre.",
        "Fin d’Aria, G1 §1079–1082 et 1149–1155. S §1106–1109, 1173–1178 et 1187. Le nombre de volées est un choix de dessin.",
    )
    garder(
        10,
        "Marome se trouve à environ trois kilomètres au sud-est d’Urbus. Les boutiques sont peu nombreuses. Un retour ultérieur associe le travail du métal au village et un petit vallon minier à ses environs.",
    )
    garder(
        11,
        "Au sud-ouest, un pont naturel franchit un ravin. Après le pont, la route atteint un creux bordé d’arbres bas. Le texte situe une remontée bien plus au sud.",
        "Rondo, trajet avant le pari du dessert et passage du pont.",
    )
    garder(
        19,
        "La profondeur du ravin est de l’ordre de dix mètres dans la traduction chinoise. La pierre forme un pont assez large.",
        "Rondo, route du sud-ouest après l’achat des provisions.",
    )
    garder(
        21,
        "Deux ou trois étagements de mesas accompagnent le passage des pâturages aux lianes du sud. Une chaussée mène à Taran. La tour paraît dans la brume.",
        "Rondo, sortie du défilé puis vue vers la tour. Depuis ce regard, le dernier village est vers le sud-est. Son identification à Taran est notre choix.",
    )
    garder(
        22,
        "Le fût mesure environ 250 m de diamètre et atteint la dalle supérieure à une centaine de mètres dans la traduction chinoise. L’arène dépasse cent mètres. Un dernier tour de vis mène à la porte aux arbres noueux.",
        "Rondo, vue depuis le bois, grand hall et montée finale. Mesures provisoires.",
    )
    garder(
        29,
        "L’erratum japonais identifie bien Urbus comme lieu du passage.",
        "Curable Pain, correction officielle du nom de la ville.",
    )
    garder(
        30,
        "Au pied de la descente, le portail luit vers l’ouest-sud-ouest. L’approche se termine sur une chaussée devant la grande porte. La dalle supérieure est à près de cent mètres.",
        "Curable Pain, section 2. Complément de film retenu pour la direction depuis le bas et la dalle supérieure.",
    )
    garder(
        49,
        "L’index situe Marome au sud-est d’Urbus et associe Taran à la dernière approche de la tour.",
        "Index collectif Atwiki, étage 2.",
    )
    for n, k in [(50, "F002"), (52, "F012")]:
        titre, motif, refs = emprunts[k]
        garder(n, motif, plan["fans"][k]["auteur_ou_collectif"] + " · " + titre)
    codes = set()
    for rec in list(plan["cotes"].values()) + list(plan["noms"].values()) + [q for q in docs if q]:
        codes.update(rec["sources"].split())
    for _, _, refs in emprunts.values():
        codes.update(refs.split())
    plan["sources"] = {k: v for k, v in plan["sources"].items() if k in codes}
    return plan
