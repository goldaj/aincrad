"""Publier dans les fiches et les dossiers ordinaires la géographie adoptée."""
import argparse
import collections
import hashlib
import json
import math
import re
import subprocess

from choix import CARTES, RACINE, WEB, dossier, ecrire, editions, lire, ouvrir, table

ZIP = WEB + "/raw/refs/heads/main/docs/cartes/Aincrad-Cartes.zip"
LIEN = "[Télécharger les nouvelles cartes](" + ZIP + ")"
LIVRE = "[Livre des cartes · 100 pages](" + WEB + "/raw/refs/heads/main/docs/cartes/Aincrad.pdf)"
MARQUE = r"<!-- cartes-2d:([a-f0-9]+) -->\n(.*?)\n<!-- fin-cartes-2d -->"
SEUIL = {9: "Étude exploratoire", 58: "Hors série · attribution écartée"}
APPUI = {"œuvre": "Œuvre", "fans": "Lecteurs", "projet": "Projet"}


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
    valeur = "Plateau " + i if n != 58 else "Ancien témoin du 058"
    return [
        f"# Aincrad · {valeur} · {a['titre']}",
        f"{LIEN} · {LIVRE} · [Choisir un étage](../README.md#choisir-un-plateau) · "
        f"[Fiche et passages](../../../etages/{i}.md) · [Schéma documentaire](../{i}.md) · "
        "[Registre du dessin](donnees/README.md)",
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
    if n == 9:
        corps.insert(2, "> **Étude exploratoire.** Le lien de la capitale avec le lac permet de construire le bassin. "
                     "Les versants éloignés et le tour du plateau laissent une grande part à l’invention.")
    if n == 58:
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
    corps += [
        "## Du plan au terrain", a["choix"],
        f"Le dessin rassemble **{len(a['sites'])} repères**. Les motifs principaux se répartissent entre "
        f"les œuvres officielles ({comptes['œuvre']}), les contributions de lecteurs ({comptes['fans']}) et les inventions du projet ({comptes['projet']}). "
        "Les positions précises, les courbes des chemins et la surface du terrain sont des hypothèses de dessin.",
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
        f"[Schéma et variantes](../../{i}.md) · [Sources](../../../sources/README.md) · "
        "[Atelier de cartographie](../../../../outils/cartographie/plateaux/README.md)",
        "## Implantation retenue",
        a["choix"], a["reserve"],
        f"**Limite documentaire.** {source['a_verifier']}",
    ]
    if n == 58:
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
        lignes.append(f"| [{nom}](../../index.html#{i}/lieu:{s['id']}) | {APPUI[s['origine']]} "
                      f"| {s['position']} / {s['aspect']} % | {md(s['interpretation'])}{contexte} | {liens or '—'} |")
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
    lignes = ["| Plateau | Disque complet | Diamètre | Surface | Repères | Parcours principal |",
              "|---|---|---:|---:|---:|---:|"]
    for a in gardes:
        i = id3(a["etage"])
        zone = " · étude" if a["etage"] == 9 else ""
        lignes.append(f"| [{i} · {a['titre']}]({i}-v1/README.md){zone} | [![Plan du {i}]({i}-v1/apercu.webp)]({i}-v1/plan.webp) "
                      f"| {resume(a)} |")
    return "\n\n".join([
        "## Choisir un plateau",
        f"**{LIEN}** · **{LIVRE}** · [Lecteur local](index.html#003/etages) · [Fabrication et vérifications](../../outils/cartographie/plateaux/README.md)",
        "Décompressez l’archive et ouvrez **index.html**. Cliquez sur le numéro en haut à gauche. "
        "Les rangs en or ouvrent une carte. Tapez un nom, même dans sa graphie japonaise lorsqu’elle est renseignée. "
        "La recherche comprend les 251 entrées des deux premiers lecteurs. Essayez Horunka, Urbus ou ウルバス. "
        "La colonne de droite donne le contexte du lieu et les limites du dessin. "
        "Dans une copie du dépôt, le sélecteur ouvre aussi les lecteurs des 001 et 002. "
        "Dans le ZIP des nouvelles cartes, il conduit à leurs téléchargements distincts.",
        "Le **livre** réunit toutes les cartes, depuis la Cité du Départ. Ouvrez le sommaire de la page 2 "
        "et choisissez un étage. Les plans détaillés et les coupes suivent la carte. Les noms liés sur le disque "
        "et les numéros de page conduisent aux agrandissements. Le pied de page ramène au plan et au sommaire.",
        "[![Sélecteur du château, du premier plateau au palais](lecteur/etages.jpg)](lecteur/etages.jpg)",
        "Pour une première visite, essayez les canaux du [004](004-v1/README.md). Lancez **Parcourir** sur le "
        "[tour des quartiers de Rovia](index.html#004/trajet:20), puis **L** pour voir les reflets du soir. Ouvrez ensuite le dix-huitième "
        "niveau de sa tour. La porte cachée conduit à un plan du [007](007-v1/README.md). "
        "Pour une promenade plus courte, rejoignez le chalet du [022](022-v1/README.md) depuis Coral, "
        "ou longez le front d’eau du [061](061-v1/README.md). La touche **V** démarre le voyage illustré.",
        f"Les **{len(gardes)} nouveaux plateaux retenus** représentent environ "
        f"**{fr(sum(aire(a) for a in gardes))} km²** de dessin et **{sum(len(a['sites']) for a in gardes)} repères**. "
        "Chaque carte va jusqu’au bord de la dalle. Le titre ouvre l’édition avec les itinéraires et les choix de placement. "
        "La vignette ouvre le plan légendé. Les distances sont celles du tracé proposé.",
        "\n".join(lignes),
        "### Pourquoi ces étages",
        "Pour cette édition, j’ai retenu un potentiel d’extrapolation E d’au moins 50 % et une géographie du premier SAO "
        "qui permet d’articuler plusieurs lieux, un parcours, un bassin ou l’enveloppe du plateau. "
        "La [connaissance documentaire K et la confiance E](../methode.md) ne mesurent pas la surface couverte par le dessin. "
        "Le [009](009-v1/README.md) est le cas limite. Le lac près de la capitale organise le bassin, "
        "le reste du plateau est très largement proposé.",
        "Les [010](010.md) et [036](036.md) ont des repères locaux isolés. "
        "Le vieux château des [065](065.md) et [066](066.md) n’a pas de répartition sûre entre les deux dalles. "
        "Les autres rangs ne fournissent pas, dans l’[état du corpus](../bilan.md), de géographie attribuable suffisante. "
        "Les jeux, la bêta, les autres mondes et les plans de lecteurs restent dans leurs dossiers propres.",
        "### Hors série",
        "**[058 · L’ancienne route dans la neige](058-v1/README.md)** · [Plan entier](058-v1/plan.webp) · "
        "[Écart D107](../divergences.md#d107). L’ancien témoin anglais MEAN4 a servi à dessiner une étude complète "
        "que le lecteur signale en violet. Le japonais réédité et le manga placent la montée au [055](055-v1/README.md). "
        "La suite des itinéraires ne passe donc pas par cette étude.",
        f"Les nouvelles éditions, hors série compris, proposent **{sum(len(v) for v in plans.values())} planches** "
        f"de lieux, plans et coupes, **{sum(len(a.get('interieurs', {})) for a in monde.values())} plans intérieurs** "
        f"de tours et **{sum(len(a['haltes']) for a in monde.values())} haltes** illustrées. Les emprises et le relief "
        "se relisent dans l’[atelier](../../outils/README.md). Ces cartes ne modifient pas la promenade sur PC.",
        "## Les schémas documentaires",
    ])


def rubrique(a, fiche):
    n = a["etage"]
    rep = ("../docs/cartes/" if fiche else "") + a["edition"]
    label = SEUIL.get(n, "Carte 2D complète")
    titre = (a["titre"] if n != 58 else "La route de l’ancien récit")
    choix = a["reserve"] if fiche else a["choix"]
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


def preparer():
    monde = {n: ouvrir(n) for n in editions()}
    js = 'const p=require("./docs/cartes/lecteur/plans.js");process.stdout.write(JSON.stringify(Object.fromEntries('
    js += json.dumps(list(monde)) + '.map(n=>[n,p.rep(n)]))));'
    recit = json.loads(subprocess.check_output(["node", "-e", js], cwd=RACINE))
    plans = {n: recit[str(n)] for n in monde}
    for n, a in monde.items():
        rep = dossier(n)
        if not plans[n]:
            raise ValueError(f"Planche de détail manquante · {n}")
        for path, texte in [(rep/"README.md", article(a, plans[n])), (rep/"donnees/README.md", registre(a))]:
            yield path, guide(path, texte)
        path = RACINE / f"etages/{n:03}.md"
        yield path, inserer(path, "**À vérifier pour le plan**", rubrique(a, True))
        path = CARTES / f"{n:03}.md"
        # Conserver les liens et les limites d’origine du schéma des relations.
        ancre = lire(path).split("\n\n")[2].split("\n")[0]
        yield path, inserer(path, ancre, rubrique(a, False))
    path = CARTES / "README.md"
    yield path, inserer(path, "Les schémas sont des lectures", index(monde, plans))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verifier", action="store_true", help="Comparer sans écrire")
    args = cli.parse_args()
    contenus = {p: texte.rstrip()+"\n" for p, texte in preparer()}
    differents = [p for p,v in contenus.items() if not p.exists() or lire(p) != v]
    if args.verifier:
        if differents:
            raise SystemExit("Documents à synchroniser · " + ", ".join(str(p.relative_to(RACINE)) for p in differents))
    else:
        for p in differents:
            ecrire(p, contenus[p])
    print(f"{len(contenus)} documents contrôlés, {len(differents)} modifiés")
