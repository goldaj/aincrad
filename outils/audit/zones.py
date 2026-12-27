"""Rejoue le transfert des données de l'atlas sans dépendance de rendu."""

import argparse
import csv
import hashlib
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

OUTILS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(OUTILS))
from atelier.plateau import CARTE, RACINE, TAILLES, Plateau, ecrire_json, lire_json  # noqa: E402

TOLERANCE = 0.00001
CHAMPS = ["id", "type", "x", "y", "largeur", "profondeur", "rotation", "forme", "sol"]
ETUDE = RACINE / "recherche" / "AC-001-001"


def empreinte(path):
    raw = path.read_bytes()
    if path.suffix != ".gz":
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).hexdigest()


def verifier_fichiers(dossier):
    m = lire_json(dossier / "manifeste.json")
    if empreinte(dossier / "protocole.md") != m["protocol_sha256"]:
        raise ValueError("Le protocole ne correspond plus au manifeste")
    for f in m["data"]:
        if empreinte(RACINE / f["id"]) != f["sha256"]:
            raise ValueError(f"Empreinte modifiée · {f['id']}. Revenir au commit de l’étude.")
    return m["id"]


def egal(x, y):
    """Égalité JSON en ignorant l'ordre des clés, avec distinction des booléens et des nombres."""
    if type(x) in (float, int):
        return type(y) in (float, int) and math.isfinite(x) and x == y
    if type(x) is not type(y):
        return False
    if isinstance(x, dict):
        return x.keys() == y.keys() and all(egal(v, y[k]) for k, v in x.items())
    if isinstance(x, list):
        return len(x) == len(y) and all(egal(a, b) for a, b in zip(x, y))
    return x == y


def different(a, b):
    if a.keys() != b.keys() or set(a) != set(CHAMPS):
        return True
    if any(not egal(a[k], b[k]) for k in CHAMPS if k != "sol"):
        return True
    return (
        any(type(z) not in (int, float) or not math.isfinite(z) for z in (a["sol"], b["sol"]))
        or abs(a["sol"] - b["sol"]) > TOLERANCE
    )


def temoins():
    """Contrôles négatifs sur des exemples construits, exécutés avec le vrai comparateur."""
    q = dict(
        id="E00001",
        type="toit",
        x=1,
        y=4,
        largeur=15,
        profondeur=12,
        rotation=15.0,
        forme="rectangle",
        sol=2.1,
    )
    cadre = {"objets": [q], "terrain": {"z_m": [[None, 2.1]]}, "reperes": [{"lectures": ["L002"]}]}
    essais = {
        "sud_inverse": different(q, dict(q, y=-4)),
        "sol_plus_1mm": different(q, dict(q, sol=q["sol"] + 0.001)),
        "emprise_absente": not egal(cadre, dict(cadre, objets=[])),
        "source_modifiee": not egal(cadre, dict(cadre, reperes=[{"lectures": ["L001"]}])),
        "vide_remplace": not egal(cadre, dict(cadre, terrain={"z_m": [[0, 2.1]]})),
    }
    if not all(essais.values()) or different(q, q.copy()) or not egal(cadre, cadre.copy()):
        raise ValueError("Témoins du comparateur non satisfaits")
    return essais


def tableau(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, CHAMPS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return empreinte(path)


def observer(p, flux, sortie):
    attendus = json.loads(next(flux))
    obtenus = [dict(q, sol=p.relief.altitude(q["x"], q["y"])) for q in p.objets.values()]
    ecarts = {"objets": 0, "cadres": 0, "effectifs": 0}
    exemples = []

    def signaler(type_, lieu):
        ecarts[type_] += 1
        if len(exemples) < 8:
            exemples.append(lieu)

    if len(attendus) != len(obtenus) or len(attendus) != p.plan["implantations"]:
        signaler("effectifs", "nombre d’objets")
    max_sol = 0
    for a, b in zip(attendus, obtenus):
        if different(a, b):
            signaler("objets", a["id"])
        if a["sol"] is not None and b["sol"] is not None:
            max_sol = max(max_sol, abs(a["sol"] - b["sol"]))
    fichiers = {
        "lecteur.csv": tableau(sortie / "lecteur.csv", attendus),
        "atelier.csv": tableau(sortie / "atelier.csv", obtenus),
    }

    restants = {(ident, cote) for ident in p.sites for cote in TAILLES}
    cadres = noeuds = absences = emprises = reperes = 0
    for line in flux:
        lieu, cote, ref = json.loads(line)
        if (lieu, cote) not in restants:
            signaler("effectifs", f"{lieu} · {cote} m, centre inattendu ou répété")
            continue
        restants.remove((lieu, cote))
        got = p.extraire(p.cadrer(lieu=lieu, cote=cote))
        if not egal(ref, got):
            champs = [
                k
                for k in sorted(ref.keys() | got.keys())
                if k not in ref or k not in got or not egal(ref[k], got[k])
            ]
            signaler("cadres", f"{lieu} · {cote} m · {', '.join(champs)}")
        cadres += 1
        terrain = ref["terrain"]
        noeuds += terrain["colonnes"] * terrain["lignes"]
        absences += sum(row.count(None) for row in terrain["z_m"])
        emprises += len(ref["objets"])
        reperes += len(ref["reperes"])
    if restants:
        signaler("effectifs", f"{len(restants)} cadre(s) manquant(s)")
    return dict(
        objets=len(obtenus),
        erreur_max_sol_m=max_sol,
        centres=len(p.sites),
        cadres=cadres,
        noeuds_avec_repetitions=noeuds,
        dont_hors_disque=absences,
        emprises_avec_repetitions=emprises,
        reperes_avec_repetitions=reperes,
        empreintes_sha256=fichiers,
        ecarts=ecarts,
        exemples=exemples,
    )


def lancer(sortie, carte=CARTE, etude=None):
    ident = verifier_fichiers(etude) if etude else "exploration"
    if etude and carte.resolve() != CARTE.resolve():
        raise ValueError("Le protocole AC-001-001 ne s’applique qu’à l’édition de référence")
    controls = temoins()
    sortie.mkdir(parents=True, exist_ok=True)
    p = Plateau(carte)
    with tempfile.TemporaryFile(dir=sortie, mode="w+b") as flux:
        subprocess.run(
            ["node", str(Path(__file__).with_name("lecteur.cjs")), str(carte)], check=True, stdout=flux
        )
        flux.seek(0)
        obs = observer(p, flux, sortie)
    if etude and (obs["objets"], obs["centres"], obs["cadres"]) != (22760, 122, 366):
        obs["ecarts"]["effectifs"] += 1
    ok = not any(obs["ecarts"].values())
    resultat = dict(
        etude=ident,
        edition=p.cfg["edition"],
        tolerance_sol_m=TOLERANCE,
        temoins_rejetes=controls,
        **obs,
        concordance=ok,
    )
    ecrire_json(sortie / "resultats.json", resultat)
    return resultat


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "--sortie", type=Path, required=True, help="dossier de travail pour les deux CSV et le bilan"
    )
    cli.add_argument("--carte", type=Path, default=CARTE, help="édition locale de confiance à exécuter")
    cli.add_argument(
        "--etude", action="store_true", help="contrôler les empreintes et effectifs de AC-001-001"
    )
    args = cli.parse_args()
    try:
        bilan = lancer(args.sortie, args.carte, ETUDE if args.etude else None)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, StopIteration) as exc:
        cli.error(f"Contrôle interrompu · {exc}")
    print(json.dumps(bilan, ensure_ascii=False, indent=2))
    sys.exit(0 if bilan["concordance"] else 1)
