"""Contrôle d'un secteur à partir de ses axes, de ses GLB et de ses poses."""
from pathlib import Path
import json

from gabarit_trajet import Degagement


def verifier_site(chemins,nom,cles,*,instances=(),voisins=(),dossier=None,limite=None):
    """Inclure les poses locales et voisines, même si leurs banques sont distantes.

    Une fabrication d'essai peut vivre à côté du projet. Les banques déjà
    fabriquées et leurs poses conservent leur répertoire et leur provenance.
    """
    jeu=Path(__file__).resolve().parents[2]/"jeu"
    art=jeu/"art/karluin"
    dossier=Path(dossier) if dossier else art
    test=Degagement(chemins)
    test.lire(dossier,cles)
    def lire(base):
        fichier=base.parents[1]/"monde/quartiers_karluin.json"
        return json.loads(fichier.read_text(encoding="utf-8"))["chantiers"]
    chantiers={}
    if voisins:
        registre=lire(art)
        for cle in voisins:
            chantiers[cle]=registre[cle]
    if instances:
        registre=lire(dossier)
        for cle in instances:
            chantiers[cle]=registre[cle]
    communes={b for cle in voisins for b in chantiers[cle]["instances"]}
    groupes={}
    for fiche in chantiers.values():
        for banque in fiche["instances"]:
            source=dossier if (dossier/(banque+".glb")).exists() and banque not in communes else art
            groupes.setdefault(source,set()).add(banque)
    for source,lots in groupes.items():
        test.lire(source,sorted(lots),{"chantiers":chantiers})
    test.verifier(nom)
    if limite is not None:
        print(f"Couronnement à {test.sous_dalle(limite):.3f} m")
