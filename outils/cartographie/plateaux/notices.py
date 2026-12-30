"""Publier dans les fiches et les dossiers ordinaires la géographie adoptée."""
import argparse
import collections
import hashlib
import json
import math
import re
import subprocess

from autonome import TOMES, tome_du
from choix import INVENTES, CARTES, RACINE, WEB, dossier, ecrire, editions, lire, ouvrir, table

FICHIERS = WEB + "/raw/refs/heads/main/docs/cartes/"
LIVRE = "[Livre des cent étages](" + FICHIERS + "Aincrad.pdf)"
MARQUE = r"<!-- cartes-2d:([a-f0-9]+) -->\n(.*?)\n<!-- fin-cartes-2d -->"
SEUIL = {9: "Étude exploratoire"}
APPUI = {"œuvre": "Œuvre", "fans": "Lecteurs", "projet": "Projet", "invention": "Invention"}


# Chaque carte libre nomme ses témoins, les solutions laissées aux archives
# et le parti qui la distingue des autres plateaux. Aucun recalcul de K ou E.
LIBRES = {
    10: (
        "T2, Douceur du cœur §1240 et F2 p. 135 du PDF, p. 134 imprimée. Le français cite la ville. "
        "L’anglais précise les rues commerçantes. La phrase japonaise reste à contrôler. "
        "Le journal de l’épisode 3, 04:15–04:18, première ligne du tableau de gauche, désigne le dixième parmi les lieux de ferme. "
        "C’est une mention écrite. Le paysage derrière le journal ne localise aucune exploitation.",
        "J’ai retenu un point de vente démontable. Un négoce d’armes peut tenir sur une seule table. "
        "Le château des Mille Serpents, 千蛇城, appartient au souvenir de la bêta. "
        "La glycine et les rives nocturnes d’Integral Factor restent dans le jeu. "
        "Je laisse aussi aux archives Frostveil de Team Offline (F030), l’arène de Samtiaka (F171) et le terrain érodé de Draulon (F177). "
        "La couleur du plateau vient du travail des étoffes, distinct des floraisons du 047 et des grands axes commerciaux du 050.",
        "La table occupe 4,60 × 2,40 m, au nord d’une rue de 10 m. Le chemin des champs monte de Z 30 à Z 67 m "
        "en passant par les cadres à Z 54 m. Les trois cuves de 3,80 m sont au nord de l’allée de l’atelier. "
        "La rivière, les sept ponts et la filière du rouge sont inventés.",
    ),
    36: (
        "Hopeful Chant, fin de la partie 4, témoin anglais SSCH. Le déplacement au 36ᵉ suit le premier rassemblement. "
        "La chronologie officielle japonaise des 15 et 16 octobre précise la place de transfert. "
        "Le récit japonais complet reste à vérifier. Le passage relatif à un banc et à une place ronde concerne le 039.",
        "La scène ne donne ni nom à la ville ni forme au parvis. Je garde deux propositions de lecteurs très locales "
        "au revers ouest, F130 et F131, sans y raccorder leurs villes. La mer de cristal d’Integral Factor reste hors du premier SAO. "
        "Les nappes argentées sont des graines soulevées dans les prés. Le vent se lit à leur surface et dans les prises d’air, "
        "sans circuit littoral comme au 007 ni alignement de moulins comme au 059.",
        "Trois voies desservent les pointes du parvis. Les sept tuyaux vont de 7,60 à 10,24 m de diamètre. "
        "Dans l’écope, les douze pieds des six nervures sont au sol. Les arcs passent au-dessus du sentier. "
        "La forme, les dimensions et la matière de ces ouvrages sont inventées.",
    ),
    65: (
        "T2, Rosée matinale §1525, F2 p. 166 et extrait chinois ZN2A. La conversation se passe au 022. "
        "Le souvenir porte sur deux étages du vieux château, sans plan de salles. "
        "T5 §1939–1941 cite l’Ancienne Forêt. EN5C évoque des ruines de château autour du 65ᵉ. "
        "Le japonais reste à vérifier avant de trancher D185. La graphie de l’index ne constitue pas un relevé de l’original.",
        "Je privilégie le motif commun au tome 2 et au témoin anglais du tome 5. Les bois de la frange sud-ouest sont un choix de paysage. "
        "Je ne les identifie pas à l’Ancienne Forêt. Locus Ludorum et les villes du jeu restent séparés. "
        "L’enceinte en creux ne reprend ni les ruines étalées du 005, ni la ville absorbée, le cimetière et l’escalier en spirale de うずつるぎ (F082), ni la ville ruinée de Reis123 (F184).",
        "Les fonds ouverts sont à Z 48, 30 et 12 m. Les arcades et les ailes appartiennent à l’enceinte dessinée. "
        "Les pointillés sous la lande décrivent des cheminements couverts. Le profil de la traversée donne la surface au-dessus des galeries. "
        "Les trois grilles et le treuil sont inventés. Le puits est carré dans le dessin. Son cercle de 43 m de rayon est une réserve d’implantation.",
    ),
    66: (
        "T2, Rosée matinale §1525, F2 p. 166 et ZN2A. Les traductions reprennent le même souvenir qu’au 065. "
        "Elles ne démontrent ni deux châteaux séparés ni une seule construction traversant la dalle. "
        "La variante de forêt du tome 5 ne suffit pas à dessiner le 066. La lecture japonaise du passage reste ouverte.",
        "Je prolonge le château sur les toits. L’alternative de deux labyrinthes indépendants reste ouverte dans D25. "
        "Je laisse de côté le marché d’Integral Factor, la ville noire de うずつるぎ (F083) et le terrain cristallin de Reis123 (F185). "
        "Les creux apparaissent sous des ponts maçonnés. Le plateau reste continu et les rues suivent les faîtes d’un seul ensemble.",
        "Les 39 berceaux se lisent par leurs axes et leur largeur. Les 16 tracés d’arcs marquent des liaisons hautes. "
        "La grille porte le dos des voûtes et les assises des rues, sans modéliser leurs dessous. "
        "La loggia, le joint de cuivre, le vitrail orienté au sud et les trois gouttes sont inventés. "
        "La rose reste en face du pont, à X = −390 m.",
    ),
}


def telecharger(n):
    debut, fin, archive = tome_du(n)
    return f"[Télécharger les cartes {debut:03} à {fin:03}]({FICHIERS}{archive.name})"


def schema(n, prefixe, legende):
    return f"[{legende}]({prefixe}{n:03}.md) · " if (CARTES / f"{n:03}.md").exists() else ""


def reference(im):
    """Tester la seconde exacte du relevé, jamais une autre vue de la séquence."""
    ep, ts = im["episode"], im["minutage"]
    instant = sum(int(k)*p for k, p in zip(ts.split(":"), (60000, 1000)))
    nom = "AJ" + ep + f"-{instant:07}"
    repere = f"Épisode {int(ep)} · {ts} · {im['lieu']} · "
    repere += f"étage {int(im['etage']):03}" if im["etage"].isdigit() else im["etage"].lower()
    fiche = lire(CARTES.parent / "visuel" / (ep + ".md"))
    images = sorted(set(re.findall(
        r"\((https://github\.com/goldaj/aincrad-visual-references/blob/[a-f0-9]{40}/[^()]+/"
        + nom + r"-[^()\s]+\.jpg)\)", fiche)))
    renvoi = " · ".join(f"[{nom} · image fournie, accès privé]({url})" for url in images)
    if not renvoi:
        renvoi = "Pas de lien privé à la seconde exacte dans la fiche de la séquence."
    mesures = " · ".join(f"{im['zone_'+k]} {im['couleur_'+k]}" for k in "abc")
    return (f"**[Animé de 2012 · {repere}](../../../visuel/{ep}.md).** "
            f"{im['indication']} {renvoi}\n\n[Couleurs mesurées à l’écran](../../../visuel/nuancier.md) · {mesures}. "
            "Ce plan renseigne la lumière d’un autre décor. Il ne montre aucun lieu du disque proposé.")


def origines(a):
    n = a["etage"]
    i = id3(n)
    esquisse = a["esquisse"]
    docs = [r for r in table("priorite_jp") if r["etage"] == i]
    eclairages = {}
    for r in docs:
        champ = (r["perimetre"], r["support"], r["niveau_de_verification"])
        eclairages.setdefault(champ, {}).update(dict.fromkeys(r["sources"].split()))
    credits = [r for r in table("propositions_fans") if r["etage"] == i]
    s = ["## De l’indice au dessin", "**Contexte disponible.** " + a["synthese"],
         f"Le [dossier du {i}](../../../../etages/{i}.md) distingue les mondes, les versions et les limites de lecture. "
         "Ce tableau reprend les témoins inventoriés dans le [dépouillement](../../../../donnees/priorite_jp.csv), "
         "y compris les versions écartées. Aucun de ces relevés n’établit ici le tracé du premier SAO.",
         "| Périmètre | Support | Consultation consignée | Sources |\n|---|---|---|---|\n" +
         "\n".join(f"| {md(c)} | {md(sup)} | {md(v)} | {md(' · '.join(ids))} |"
                   for (c, sup, v), ids in eclairages.items()),
         f"**[Propositions de lecteurs](../../lecteurs.md#étage-{i}).** " + " · ".join(
             f"{r['id']} · {r['auteur_ou_collectif']} ({r['secteur']})" for r in credits) +
         ". Seules les références F portées sur les lignes des repères indiquent un emprunt local.",
         "### Lumière et couleur", reference(esquisse["image"]),
         "**Transposition.** " + esquisse["parti"] + " Les six teintes de travail sont " +
         ", ".join("#" + c.upper() for c in esquisse["palette"]) + ".",
         "Les [quatre paysages](../ambiances.webp) sont des illustrations originales produites pour ce plan "
         "avec ImageGen d’OpenAI. Les [intentions de cadrage](../ambiances.txt) sont conservées. "
         "Pour compter des travées, retrouver un chemin ou mesurer un ouvrage, utiliser le plan et les coupes. "
         "Les tableaux proposent une ambiance et prennent des libertés avec ces détails. "
         "L’aspect en volume et la validation du propriétaire restent ouverts."]
    if n == 58:
        s.insert(2, "La [montagne du 055](../../055-v1/README.md) et l’[étude antérieure](../../058-v1/README.md) "
                 "restent documentées dans [D107](../../../divergences.md#d107). L’eau et ses rives relèvent de la V2.")
    return s


def points_de_depart(a):
    if a.get("esquisse"):
        return origines(a)
    n = a["etage"]
    lecture, choix, dessin = LIBRES[n]
    s = ["## De l’indice au dessin", "**Ce que donnent les sources.** " + lecture,
         "**Choix et versions écartées.** " + choix, "**Cotes de conception.** " + dessin]
    s.append(f"[Versions de lecteurs et crédits](../../lecteurs.md#étage-{n:03}) · "
             f"[Dossier du plateau](../../../../etages/{n:03}.md)")
    s.append("Les quatre [peintures de projet](../ambiances.webp) sont des créations originales. "
             "Aucune image de décor du premier SAO identifiée pour ces lieux dans les appuis de cette édition. "
             "Les couleurs et les cadrages relèvent de l’interprétation. Validation du propriétaire en attente. "
             "Une comparaison avec l’animé demandera une vue identifiable du même décor.")
    if n in (65, 66):
        s.append("**Une seule liaison proposée.** [Coupe du 065](../../index.html#065/plan:cage) ↔ "
                 "[Arrivée du 066](../../index.html#066/plan:palier). "
                 "Les trois gouttes et la chaîne se retrouvent des deux côtés. L’aplomb est commun à X = 1 260, Y = 1 200 m. "
                 "Le nombre de volées, la hauteur du puits et l’épaisseur de dalle restent libres.")
    return s


def fr(x, p=0):
    return f"{x:,.{p}f}".replace(",", " ").replace(".", ",").replace("-", "−")


def md(s):
    return s.replace("|", r"\|").replace("\n", " ")


def km(t):
    return " ".join((fr(sum(math.dist(p, q) for p, q in zip(t, t[1:])) / 1000, 2), "km"))


def id3(n):
    return f"{n:03}"


def aire(a):
    return math.pi * (a["rayon"] / 1000) ** 2


def resume(a):
    return f"{fr(2*a['rayon'])} m | {fr(aire(a), 2)} km² | {len(a['sites'])} | {km(a['voies'][0]['trace'])}"


def entete(a):
    n = a["etage"]
    i = id3(n)
    valeur = "Plateau " + i if not a.get("horsSerie") else "Ancien témoin du 058"
    return [
        f"# Aincrad · {valeur} · {a['titre']}",
        f"{telecharger(n)} · {LIVRE} · [Choisir un étage](../README.md#choisir-un-plateau) · "
        f"[Fiche et passages](../../../etages/{i}.md) · "
        + schema(n, "../", "Schéma documentaire") + "[Registre du dessin](donnees/README.md)",
        a["accroche"],
        f"[![Carte 2D et lecteur du {i}](lecteur.jpg)](plan.webp)",
        f"**[Agrandir le plan entier](plan.webp)** · [Aperçu du lecteur](lecteur.jpg) · "
        f"[Ouverture locale](../index.html#{i})",
        f"Décompressez l’archive, ouvrez **index.html** et choisissez **{i}** en haut de la carte. "
        f"Dans une copie du dépôt, les liens locaux ouvrent directement le lecteur. "
        "Sur GitHub, le navigateur de fichiers affiche le code de la page.",
    ]


def article(a, plans):
    n = a["etage"]
    i = id3(n)
    corps = entete(a)
    if a.get("esquisse"):
        corps.insert(2, "> **Création libre.** " + a["synthese"] +
                     " La géographie de ce disque est imaginée. [Sources, couleurs et choix de dessin]"
                     "(donnees/README.md#de-lindice-au-dessin).")
        if n == 58:
            corps.insert(3, "[Étude précédente du 058](../058-v1/README.md) · "
                         "[La montagne au 055](../055-v1/README.md) · [D107](../../divergences.md#d107).")
    elif a.get("proposition"):
        corps.insert(2, "> **Carte libre.** " + next(s["pointDepart"] for s in a["sites"] if s["origine"] == "œuvre")
                     + " Le reste du disque est largement imaginé. Dans le lecteur, **Isoler les indices officiels** "
                       "retire le décor et les tracés. Les coordonnées restent proposées.")
    if n == 9:
        corps.insert(2, "> **Étude exploratoire.** Le lien de la capitale avec le lac permet de construire le bassin. "
                     "Les versants éloignés et le tour du plateau laissent une grande part à l’invention.")
    if a.get("horsSerie"):
        corps.insert(2, "> **Attribution écartée.** La [carte du 055](../055-v1/README.md) porte la montagne retenue. "
                     "Cette étude de la version anglaise MEAN4 n’établit aucun raccord. Voir [D107](../../divergences.md#d107).")
    comptes = collections.Counter(s["origine"] for s in a["sites"])
    corps += [
        "## La traversée",
        "| Diamètre du disque | Surface dessinée | Repères | Parcours principal |\n|---:|---:|---:|---:|\n| "+resume(a)+" |",
        f"Sur la carte, ouvrez **[« {a['voies'][0]['titre']} »](../index.html#{i}/trajet:0)** dans **Itinéraires**. "
        "Lancez **Parcourir** pour suivre le tracé à l’écran. Les flèches du bandeau passent d’un jalon à l’autre. "
        "Le curseur du profil affiche le relief à la distance choisie. Vous pouvez aussi relier deux repères. "
        "Un écart au départ ou à l’arrivée indique la distance au réseau, en ligne droite.",
        "## Quatre haltes",
    ]
    adresses = {s["id"]: s for s in a["sites"]}
    for j, v in enumerate(a["haltes"]):
        lieu = adresses[v["id"]]["titre"]
        corps.append(f"**[{lieu}](../index.html#{i}/voyage:{j}) · {v['titre']}.** {v['texte']}")
    corps += ["[![Quatre interprétations peintes pour la carte](ambiances.webp)](ambiances.webp)",
              "Ces quatre études de paysage sont des créations du projet. Dans **Voyage illustré**, "
              "les flèches du clavier changent de halte et chaque scène peut être enregistrée en carte postale.",
              "## Plans et coupes"]
    for p in plans:
        corps.append(f"**[{p['titre']}](../index.html#{i}/plan:{p['id']})** · {p['type']}\n\n"
                     +p["appui"]+"\n\n*Parti du dessin.* "+p["choix"])
    corps.append("Les numéros du dessin ouvrent les repères sur le plateau. "
                 "Le lecteur propose un tirage en PNG et un dessin vectoriel SVG.")
    if "interieurs" in a:
        zone = "tour-18" if n == 4 else "tour-10"
        nombre = len(a["interieurs"])
        corps += [
            f"## Les {nombre} plans de la tour",
            f"[![Éclaté de la tour du {i}](tour.jpg)](tour.jpg)",
            f"**[Ouvrir au niveau {int(zone[-2:])} dans le lecteur local](../index.html#{i}/interieur:{zone})**"
            f" · [Éclaté seul](tour.html#{zone}) · [Coordonnées des {nombre} plans](donnees/interieurs.json)",
            ("Depuis le quai du canyon, le chemin atteint la face nord. Le refuge du dixième est à gauche en remontant la galerie. "
             "La petite salle du dix-huitième communique avec [celle du 007](../007-v1/README.md#plans-et-coupes). "
             "La montée ordinaire passe par le dix-neuvième. Au vingtième, franchissez le hall, les battants de granit et la salle profonde avant la spirale du [005](../005-v1/README.md)."
             if n == 4 else
             "Le chemin du désert touche le pan nord-ouest. Au dixième, l’étoile reprend les cinq directions de la salle. "
             "Le choix de terminer la tour à ce niveau et les neuf plans qui le précèdent relèvent de l’extrapolation. "
             "Le plateau du [007](../007-v1/README.md) reprend l’aplomb de la sortie dans son propre repère."),
        ]
    description = (f"Le dessin rassemble **{len(a['sites'])} repères**. Les motifs principaux se répartissent entre "
                   f"les œuvres officielles ({comptes['œuvre']}), les contributions de lecteurs ({comptes['fans']}) et les inventions du projet ({comptes['projet']}). "
                   "Les positions précises, les courbes des chemins et la surface du terrain sont des hypothèses de dessin.")
    if a.get("proposition"):
        description = (f"**{len(a['sites'])} repères** · motifs des œuvres ({comptes['œuvre']}), apports de lecteurs "
                       f"({comptes['fans']}), extrapolations ({comptes['projet']}), inventions ({comptes['invention']}). "
                       "Les motifs d’un même souvenir ne comptent pas comme autant de preuves indépendantes. "
                       "Chaque fiche nomme le point de départ, le prolongement proposé et la part inventée. "
                       "Un carré rose marque une invention sans modèle documentaire. "
                       "[Lire la justification des choix](donnees/README.md#de-lindice-au-dessin).")
    corps += [
        "## Du plan au terrain", a["choix"], description,
        a["reserve"],
        "[Repères, cotes et apports retenus](donnees/README.md) · [Composition du plateau](composition.txt) · "
        "[Méthode et contrôles](../../../outils/cartographie/plateaux/README.md)",
    ]
    return "\n\n".join(corps)



def renvoi(k, i):
    if k.startswith("L"):
        return f"[{k}](lectures.csv)"
    if k.startswith("C"):
        archive = next(c["etage_ou_portee"] for c in table("cotes") if c["id"] == k)
        url = "../../cotes.md" + (f"#étage-{i}" if archive == i else "")
        return f"[{k}]({url})"
    return f"[{k}](../../lecteurs.md#étage-{i})"


def registre(a):
    n = a["etage"]
    i = id3(n)
    cfg = json.loads(lire(dossier(n) / "atelier.json"))
    murs = a.get("interieurs")
    refs = {k: renvoi(k, i) for k in a["refs"]}
    source = next(r for r in table("etages") if int(r["etage"]) == n)
    adresses = {s["id"]: s for s in a["sites"]}
    t = [
        f"# {a['edition']} · Registre du dessin",
        f"[Carte et parcours](../README.md) · [Fiche et passages](../../../../etages/{i}.md) · "
        + schema(n, "../../", "Schéma et variantes") + "[Sources](../../../sources/README.md) · "
        "[Atelier de cartographie](../../../../outils/cartographie/plateaux/README.md)",
        "## Implantation retenue",
        a["choix"], a["reserve"],
        f"**Limite documentaire.** {source['a_verifier']}",
    ]
    if a.get("proposition"):
        t.extend(points_de_depart(a))
    if a.get("horsSerie"):
        t.insert(2, "> **Étude du seul témoin MEAN4.** [D107](../../../divergences.md#d107) "
                 "rattache le sommet de référence au [055](../../055-v1/README.md). "
                 "Les positions de cette étude ne sont pas reprises pour la continuité du château.")
    if n == 100:
        t.append("Le [plan et son élévation](../../index.html#100/plan:sommet) reprennent la [lecture des vues extérieures](../../100.md). "
                 "Le plan garde les chemins de la carte. La silhouette distingue la flèche et les deux tours étroites. "
                 "Le [jardin de la visite ultérieure](../../../sources/cordial-chords.md) reste une comparaison. "
                 "Les trois jardins de la couronne et le dessin des deux parterres sont des inventions de cette édition.")
        t.append("Dans le relevé, `fleche` est le cercle enveloppe de la tour à retraits, `pignons` le rectangle de l’aile orientale et `galerie` une file de toits. "
                 "Les deux registres du socle circulaire sont superposés. On ne les additionne pas à la surface du plateau. La montée arrive à 8 m du cercle, à la façade sud. "
                 "Les deux passages de 134 m sont dessinés par-dessus le fossé sec. Les altitudes de la grille donnent le fond du fossé.")
    if source["ecarts"]:
        t.append("**Dossiers à comparer** · " + " · ".join(f"[{k}](../../../divergences.md#{k.lower()})"
                                                        for k in source["ecarts"].split()))
    t += ["## Emprise et raccords",
          f"L’[estimation minimale de conception](../../superficies.md#les-100-étages) vaut {fr(a['aireSource'], 5)} km². "
          f"Le dessin arrondit le rayon à **{fr(a['rayon'])} m**, soit {fr(aire(a), 5)} km². "
          "Le centre du disque est en (0, 0). X va vers l’est, Y vers le sud et Z augmente vers le haut. "
          "Les coordonnées sont données en mètres. Les altitudes de plateaux différents ont chacune leur zéro.",
          "Les raccords de l’[atelier](../atelier.json) définissent des aplombs de projet. "
          "Ils ne donnent ni l’épaisseur des dalles ni la géométrie des marches à travers la pierre."]
    for cle, ligne in (("entree", "Arrivée"), ("sortie", "Départ")):
        if cle not in cfg["raccords"]:
            continue
        r = cfg["raccords"][cle]
        s = adresses[r["id"]]
        autre = r.get("depuis_etage", r.get("vers_etage"))
        sens = ("depuis" if cle == "entree" else "vers") + f" le {id3(autre)}"
        x, y = r["aplomb_m"]
        partenaire = dossier(autre) if autre != 2 else CARTES / "002-v1"
        if r.get("statut"):
            etat = r["statut"] + "."
        elif (partenaire / "atelier.json").exists():
            etat = f"Voir le [raccord voisin](../../{partenaire.name}/atelier.json)."
        else:
            etat = "L’aplomb reste à comparer avec le futur plan voisin."
        t.append(f"- **{ligne} {sens}** · {s['titre']} · ({fr(x)}, {fr(y)}). {etat}")
    if n in (7, 8):
        t.append("Le repère à l’arrivée a changé d’orientation. Pour conserver l’aplomb du puits, "
                 "utiliser X′ = 0,6 X + 0,8 Y et Y′ = −0,8 X + 0,6 Y depuis le plan inférieur. "
                 "La rotation inverse rétablit le repère du départ. Le rapport d’échelle reste 1.")
    if n == 100:
        t.append("La montée s’arrête au palais. Aucun départ pour un plateau supérieur.")
    if murs:
        t += ["## Les plans de la tour",
              f"Le [tracé intérieur](interieurs.json) reprend le centre du fût du plateau. Les {len(murs)} plans de "
              "l’[éclaté](../tour.html) ont leur propre zéro sur la dalle d’entrée. "
              "Les largeurs, hauteurs et paliers sont des cotes de projet sauf mention explicite dans les [lectures](lectures.csv).",
              "| Niveau | Sol | Hauteur avec dalle | Chemin en plan | Parti du dessin |\n|---|---:|---:|---:|---|\n" +
              "\n".join(f"| [{q['level']:02} · {q['name']}](../tour.html#{k}) | {fr(q['h'],1)} m "
                        f"| {fr(q['height'],1)} m | {fr(q['distance'],1)} m | {md(q['dessin'])} |" for k,q in murs.items()),
              "Les escaliers, le nombre de marches, les titres des salles et les décors des niveaux "
              "intermédiaires sont proposés. [Source du dessin](../tour.json)."]
        if n == 6:
            t.append("Le niveau de la salle et le rang de la dernière dalle sont deux questions distinctes. "
                     "Le premier vient de C277. Le second est fixé ici à 10. Les 52,60 m correspondent au diamètre "
                     "du cercle circonscrit au fût. La diagonale de 50 m est celle du pentagone intérieur.")
    t += ["## Les repères",
          "Le motif principal, l’implantation et le détail dessiné s’apprécient séparément. La colonne en pourcentage "
          "donne les deux jugements du projet sur cette implantation et ce détail. Les valeurs globales "
          f"K = {a['K']} % et E = {a['E']} % proviennent de la [fiche](../../../../etages/{i}.md). "
          "Une nouvelle carte ou une nouvelle vue ne les augmente pas.",
          "Les L désignent les [passages avec leur niveau de consultation](lectures.csv), les C les cotes, "
          "les F les propositions de lecteurs. Un repère de projet peut renvoyer à un motif documentaire "
          "sans en reprendre le lieu ni l’attribution. Les images citées servent à lire le décor et ne fixent pas les coordonnées. "
          "[Coordonnées et appréciations](reperes.csv)."]
    if a.get("esquisse"):
        t[-1] = ("Aucun passage L adopté pour la géographie locale du premier SAO. Le [registre L](lectures.csv) "
                 "conserve son seul en-tête. Les C désignent des cotes de référence et les F des propositions de lecteurs. "
                 "Les zéros signalent l’absence d’appui direct pour la position et le détail. "
                 "[Coordonnées et appréciations](reperes.csv).")
    lignes = ["| Lieu | Motif principal | Position / détail | Choix et contraintes | Appuis |",
              "|---|---|---:|---|---|"]
    for s in a["sites"]:
        liens = " ".join(refs[k] for k in s["lectures"]+s["cotes"]+s["fans"])
        graphie = a["graphies"].get(s["id"], {}).get("japonais")
        nom = md(s["titre"]) + (" · " + md(graphie) if graphie else "")
        contexte = ""
        if s.get("images"):
            contexte = "<br>**Décor · vues privées** · " + " · ".join(
                f"[{md(legende)}]({url})" for legende,url in s["images"])
        decision, origine = md(s["interpretation"]), APPUI[s["origine"]]
        if a.get("proposition"):
            decision = "**Invention.** " + md(s["invention"])
            if s["pointDepart"]:
                decision = ("**Point de départ.** " + md(s["pointDepart"]) + "<br>**Extrapolation.** "
                            + md(s["extrapolation"]) + "<br>" + decision)
            if s["origine"] == "projet":
                origine = "Extrapolation"
        lignes.append(f"| [{nom}](../../index.html#{i}/lieu:{s['id']}) | {origine} "
                      f"| {s['position']} / {s['aspect']} % | {decision}{contexte} | {liens or '—'} |")
    t.append("\n".join(lignes))
    lecteurs = [k for k in a["refs"] if k.startswith("F")]
    if lecteurs:
        fans = {r["id"]: r for r in table("propositions_fans") if r["id"] in lecteurs}
        t += ["## Contributions de lecteurs",
              "Les mentions ci-dessous créditent les apports mobilisés. L’usage exact est décrit à chaque lieu. "
              "Les autres propositions, y compris les versions écartées, restent au [dossier comparatif](../../lecteurs.md#étage-"+i+")."]
        for k,r in fans.items():
            credit = r["auteur_ou_collectif"]
            t.append(f"- **{refs[k]} · {credit}** · {r['secteur']}. {r['limite']}")
    t += ["## Chemins",
          "Distances horizontales sur les tracés du projet. Les parcours composés réutilisent des tronçons du réseau. "
          "Les additionner compterait deux fois plusieurs passages. Les tronçons sans repère nommé commencent ou terminent "
          "leur parcours sur une jonction du réseau.",
          "| Itinéraire | Milieu | Distance | Jalons nommés |\n|---|---|---:|---|\n" +
          "\n".join(f"| [{md(v['titre'])}](../../index.html#{i}/trajet:{j}) | {v['mode']} | {km(v['trace'])} | "
                    + (" → ".join(md(adresses[k]["titre"]) for k in v["etapes"]) or "—")+" |" for j,v in enumerate(a["voies"])),
          f"Les [tracés](traces.json) et les **{fr(len(a['objets']))}** [emprises](implantations.csv) partagent le "
          "repère du [relief](hauteurs.r16.gz) au pas de 10 m. Le fichier [PNG](hauteurs.png) est une autre sortie du terrain. "
          "Voir les [règles de fabrication](../../../../outils/cartographie/plateaux/README.md) pour les unités et les exports."]
    return "\n\n".join(t).replace("\n\n- **Départ", "\n- **Départ").replace("\n\n- **[F", "\n- **[F")



def index(monde, plans):
    gardes = [a for n, a in monde.items() if not a.get("horsSerie")]
    libres = [a for a in gardes if a.get("esquisse")]
    lignes = ["| Plateau | Disque complet | Diamètre | Surface | Repères | Parcours principal |",
              "|---|---|---:|---:|---:|---:|"]
    for a in gardes:
        i = id3(a["etage"])
        zone = " · étude" if a["etage"] == 9 else " · carte libre" if a.get("proposition") else ""
        if a.get("esquisse"):
            zone = " · création"
        rep = a["edition"]
        lignes.append(f"| [{i} · {a['titre']}]({rep}/README.md){zone} | [![Plan du {i}]({rep}/apercu.webp)]({rep}/plan.webp) "
                      f"| {resume(a)} |")
    return "\n\n".join([
        "## Choisir un plateau",
        f"**{LIVRE}** · [Lecteur local](index.html#003/etages) · [Fabrication et vérifications](../../outils/cartographie/plateaux/README.md)",
        "Les cent disques sont dessinés. Les deux premiers ont leur propre lecteur. "
        "[001 · Cité du Départ](001-v2/README.md) · [002 · Urbus](002-v1/README.md).",
        " · ".join(telecharger(a) for a, b, archive in TOMES),
        "Décompressez le volume voulu et ouvrez **index.html**. Pour réunir les trois volumes, extrayez-les au même endroit "
        "en acceptant le remplacement des fichiers communs. Ouvrez le sélecteur par le numéro de l’étage, puis cliquez sur "
        "**J’ai réuni les 3 ZIP**. [Accès direct après réunion](index.html?reunis=1#012/etages). "
        "Dans une copie du dépôt, ouvrez simplement **index.html**.",
        "**Pour entrer dans les créations** · "
        "[012 · les miroirs de sel](012-v1/README.md) · [038 · le pré des cent tours](038-v1/README.md) · "
        "[058 · les deux anses](058-v2/README.md) · [076 · le bassin aux trois passerelles](076-v1/README.md) · "
        "[092 · la descente en spirale](092-v1/README.md) · [098 · la porte cachée](098-v1/README.md) · "
        "[099 · les fils du parvis](099-v1/README.md). "
        "Dans **Créations**, chaque carte distingue l’inspiration, l’extrapolation et les inventions. "
        "**Origine de l’ambiance** retrouve la lumière d’un autre décor de l’animé.",
        "Cliquez sur le numéro en haut à gauche. "
        "Les rangs en or ouvrent une carte. Tapez un nom, même dans sa graphie japonaise lorsqu’elle est renseignée. "
        "La recherche comprend les 251 entrées des deux premiers lecteurs. Essayez Horunka, Urbus ou ウルバス. "
        "La colonne de droite donne le contexte du lieu et les limites du dessin. "
        "Dans une copie du dépôt, le sélecteur ouvre aussi les lecteurs des 001 et 002. "
        "Dans les trois volumes publics, il conduit à leurs téléchargements distincts.",
        "**Quatre cartes libres** · [010 · la garance](010-v1/README.md) · [036 · le laiton](036-v1/README.md) · "
        "[065 · les cours](065-v1/README.md) · [066 · les voûtes](066-v1/README.md). "
        "Dans le sélecteur, choisissez **Cartes libres**. Sur chaque carte, **Isoler les indices officiels** "
        "retire le décor inventé. Le rond vert indique un motif de l’œuvre, le losange violet un apport de lecteur, "
        "le triangle or une extrapolation et le carré rose une invention. Les emplacements restent proposés. "
        "Essayez la [montée du contrepoids](index.html#065/plan:cage) puis cliquez sur **Vers le 066**.",
        "Le **livre** réunit toutes les cartes, depuis la Cité du Départ. Ouvrez le sommaire de la page 2 "
        "et choisissez un étage. Les plans détaillés et les coupes suivent la carte. Les noms liés sur le disque "
        "et les numéros de page conduisent aux agrandissements. Le pied de page ramène au plan et au sommaire.",
        "[![Sélecteur du château, du premier plateau au palais](lecteur/etages.jpg)](lecteur/etages.jpg)",
        "Pour une première visite, essayez les canaux du [004](004-v1/README.md). Lancez **Parcourir** sur le "
        "[tour des quartiers de Rovia](index.html#004/trajet:20), puis **L** pour voir les reflets du soir. Ouvrez ensuite le dix-huitième "
        "niveau de sa tour. La porte cachée conduit à un plan du [007](007-v1/README.md). "
        "Pour une promenade plus courte, rejoignez le chalet du [022](022-v1/README.md) depuis Coral, "
        "ou longez le front d’eau du [061](061-v1/README.md). La touche **V** démarre le voyage illustré.",
        f"Les **{len(gardes)} cartes du 003 au 100** représentent environ "
        f"**{fr(sum(aire(a) for a in gardes))} km²** de dessin et **{sum(len(a['sites']) for a in gardes)} repères**. "
        "Chaque carte va jusqu’au bord de la dalle. Le titre ouvre l’édition avec les itinéraires et les choix de placement. "
        "La vignette ouvre le plan légendé. Les distances sont celles du tracé proposé.",
        "\n".join(lignes),
        "### Pourquoi ces étages",
        "La sélection initiale retenait un potentiel d’extrapolation E d’au moins 50 % et une géographie du premier SAO "
        "qui permet d’articuler plusieurs lieux, un parcours, un bassin ou l’enveloppe du plateau. "
        "La [connaissance documentaire K et la confiance E](../methode.md) ne mesurent pas la surface couverte par le dessin. "
        "Le [009](009-v1/README.md) est le cas limite. Le lac près de la capitale organise le bassin, "
        "le reste du plateau est très largement proposé.",
        "Le 30 décembre, la demande a été étendue aux indices locaux encore sans carte. "
        "Le [010](010.md) a un étal en ville et le [036](036.md) une place de transfert. "
        "Le vieux château des [065](065.md) et [066](066.md) n’a pas de répartition sûre entre les deux dalles. "
        "Cette extension ajoute 98 repères et 16 haltes sans changer les notes documentaires. "
        "Avec les deux premiers plateaux, cette étape portait à 37 le nombre de cartes retenues.",
        f"La demande suivante couvre les **{len(libres)} rangs restants**. "
        f"Ces créations ajoutent **{sum(len(a['sites']) for a in libres)} repères**, "
        f"**{sum(len(a['voies']) for a in libres)} tracés**, "
        f"**{sum(len(a['haltes']) for a in libres)} paysages illustrés** et une planche par étage. "
        "Pour 62 rangs, le [corpus de départ](../bilan.md) n’établissait aucune implantation exploitable du premier SAO. "
        "La [V2 du 058](058-v2/README.md) occupe le dernier intervalle. Les jeux, les projets de fans et les autres "
        "versions nourrissent des motifs explicitement attribués. Les chemins et les dispositions sont des inventions du projet.",
        "### Hors série",
        "**[058 · L’ancienne route dans la neige](058-v1/README.md)** · [Plan entier](058-v1/plan.webp) · "
        "[Écart D107](../divergences.md#d107). L’ancien témoin anglais MEAN4 a servi à dessiner une étude complète "
        "[consultable séparément](index.html?archive=058#058). Le japonais réédité et le manga placent la montée au [055](055-v1/README.md). "
        "La suite des itinéraires ne passe donc pas par cette étude.",
        f"Les éditions du 003 au 100, hors archives, proposent **{sum(len(v) for v in plans.values())} planches** "
        f"de lieux, plans et coupes, **{sum(len(a.get('interieurs', {})) for a in monde.values())} plans intérieurs** "
        f"de tours et **{sum(len(a['haltes']) for a in monde.values())} haltes** illustrées. Les emprises et le relief "
        "se relisent dans l’[atelier](../../outils/README.md). Ces cartes ne modifient pas la promenade sur PC.",
        "## Les schémas documentaires",
    ])


def rubrique(a, fiche):
    n = a["etage"]
    rep = ("../docs/cartes/" if fiche else "") + a["edition"]
    label = "Carte 2D libre" if a.get("proposition") else SEUIL.get(n, "Carte 2D complète")
    if a.get("esquisse"):
        label = "Création 2D"
    titre = a["titre"]
    choix = a["reserve"] if fiche else a["choix"]
    if fiche and a.get("proposition"):
        choix = a["choix"] + " " + choix
    if a.get("esquisse"):
        choix = "Géographie imaginée. " + choix
    if n == 58:
        choix += f" [Ancienne attribution de la montagne]({rep[:-2]}v1/README.md)."
    return (f"**[{label} · {titre}]({rep}/README.md)** · [Plan entier]({rep}/plan.webp) · "
            f"[Repères et tracés]({rep}/donnees/README.md)\n\n"
            + ("**À préserver dans le dessin.** " if fiche else "**Choix de la carte.** ")+choix)


def empreinte(texte):
    return hashlib.sha256(texte.encode()).hexdigest()[:16]


def inserer(path, cle, texte):
    """Mettre à jour uniquement le paragraphe du lecteur. Signaler une retouche manuelle."""
    courant = lire(path)
    marqueur = f"<!-- cartes-2d:{empreinte(texte)} -->\n{texte}\n<!-- fin-cartes-2d -->"
    ancien = list(re.finditer(MARQUE, courant, re.DOTALL))
    if ancien:
        if len(ancien) != 1 or ancien[0][1] != empreinte(ancien[0][2]):
            raise ValueError(f"{path} · relire la modification du paragraphe de carte avant synchronisation")
        return courant[:ancien[0].start()] + marqueur + courant[ancien[0].end():]
    if courant.count(cle) != 1 or "<!-- cartes-2d:" in courant:
        raise ValueError(f"{path} · point d’insertion à revoir")
    return courant.replace(cle, marqueur + "\n\n" + cle, 1)


def guide(path, texte):
    contenu = texte.strip()
    if path.exists():
        ancien = lire(path)
        marqueur = re.fullmatch(r"<!-- édition-2d:([a-f0-9]+) -->\n(.*)\n?", ancien, re.DOTALL)
        if not marqueur or marqueur[1] != empreinte(marqueur[2].strip()):
            raise ValueError(f"{path} · réconcilier la notice et sa source avant écriture")
    return f"<!-- édition-2d:{empreinte(contenu)} -->\n{contenu}"


def raccorder(path, a, nouveaux):
    """Réviser uniquement les lignes de jonction adjacentes aux nouveaux disques.

    Un registre modifié à la main garde sa divergence de signature en attente
    de relecture par le chantier documentaire. Aucune autre ligne n'est réécrite.
    """
    texte = lire(path)
    for n in nouveaux:
        sens = "Départ vers" if n > a["etage"] else "Arrivée depuis"
        debut = f"- **{sens} le {n:03}**"
        src, = (v for v in texte.splitlines() if v.startswith(debut))
        cible, = (v for v in registre(a).splitlines() if v.startswith(debut))
        if src == cible:
            continue
        ancienne = n == 58 and a["etage"] in (57, 59) and src.endswith(
            "Hors série 058 · raccord d’étude sans adoption.")
        if not ancienne and not src.endswith("L’aplomb reste à comparer avec le futur plan voisin."):
            raise ValueError(f"{path} · relire le raccord vers le {n:03}")
        texte = texte.replace(src, cible, 1)
    if texte != lire(path):
        anc = lire(path).split("\n", 1)
        if anc[0] == f"<!-- édition-2d:{empreinte(anc[1].strip())} -->":
            return guide(path, texte.split("\n", 1)[1])
    return texte


def archive058():
    """Conserver les fiches du tracé écarté et diriger ses liens vers le mode archive."""
    for rep in ("", "donnees/"):
        path = CARTES / f"058-v1/{rep}README.md"
        texte = lire(path).split("\n", 1)[1]
        texte = texte.replace("[Livre des cartes · 116 pages]", "[Livre des cent étages]")
        texte = texte.replace(f"[Télécharger les nouvelles cartes]({FICHIERS}Aincrad-Cartes.zip)", telecharger(58))
        texte = texte.replace("index.html#058", "index.html?archive=058#058")
        if "058-v2/README.md" not in texte:
            debut = "../../" if rep else "../"
            texte = texte.replace("> **", f"[Revenir à la création du 058]({debut}058-v2/README.md)\n\n> **", 1)
        yield path, guide(path, texte)


def preparer(libres=False, creations=False):
    monde = {n: ouvrir(n) for n in editions()}
    js = 'const p=require("./docs/cartes/lecteur/plans.js");process.stdout.write(JSON.stringify(Object.fromEntries('
    js += json.dumps(list(monde)) + '.map(n=>[n,p.rep(n)]))));'
    recit = json.loads(subprocess.check_output(["node", "-e", js], cwd=RACINE))
    plans = {n: recit[str(n)] for n in monde}
    if creations:
        yield from archive058()
    inclure = set(INVENTES) if creations else LIBRES.keys() if libres else monde.keys()
    for n, a in monde.items():
        rep = dossier(n)
        if not plans[n]:
            raise ValueError(f"Planche de détail manquante · {n}")
        # Le lien vers le livre figure dans toutes les notices de lecture.
        path = rep / "README.md"
        yield path, guide(path, article(a, plans[n]))
        path = rep / "donnees/README.md"
        if n not in inclure:
            voisins = sorted({n - 1, n + 1} & inclure)
            if voisins:
                yield path, raccorder(path, a, voisins)
            continue
        yield path, guide(path, registre(a))
        path = RACINE / f"etages/{n:03}.md"
        yield path, inserer(path, "**À vérifier pour le plan**", rubrique(a, True))
        path = CARTES / f"{n:03}.md"
        if not path.exists():
            continue
        # Conserver les liens et les limites d’origine du schéma des relations.
        ancre = lire(path).split("\n\n")[2].split("\n")[0]
        yield path, inserer(path, ancre, rubrique(a, False))
    path = CARTES / "README.md"
    yield path, inserer(path, "Les schémas sont des lectures", index(monde, plans))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verifier", action="store_true", help="Comparer sans écrire")
    cli.add_argument("--cartes-libres", action="store_true", help="Quatre nouveaux plateaux, raccords et sommaire")
    cli.add_argument("--creations", action="store_true", help="Les 63 propositions, les jonctions et le sommaire")
    args = cli.parse_args()
    contenus = {p: texte.rstrip()+"\n" for p, texte in preparer(args.cartes_libres, args.creations)}
    differents = [p for p,v in contenus.items() if not p.exists() or lire(p) != v]
    if args.verifier:
        if differents:
            raise SystemExit("Documents à synchroniser · " + ", ".join(str(p.relative_to(RACINE)) for p in differents))
    else:
        for p in differents:
            ecrire(p, contenus[p])
    print(f"{len(contenus)} documents contrôlés, {len(differents)} modifiés")
