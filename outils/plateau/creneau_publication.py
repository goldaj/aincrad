"""Créneaux d'écriture du dépôt depuis les copies d'un même poste.

Une réservation n'écrit aucune référence Git. Le contrôle initial de la vague
et les tests propres à chaque branche restent inchangés. L'horloge UTC du
poste sert à l'expiration, même si le processus a été interrompu.
"""
from argparse import ArgumentParser
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import time
from uuid import uuid4

BASE = Path(os.environ.get("AINCRAD_CRENEAUX", "D:/Codex/tmp/aincrad-coordination-0101/publications.sqlite3"))


@contextmanager
def acces(chemin):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    b = sqlite3.connect(chemin, timeout=15., isolation_level=None)
    try:
        # Deux copies peuvent créer la base et demander le même créneau.
        # La lecture et la décision sont protégées par le même verrou local.
        b.execute("BEGIN IMMEDIATE")
        b.execute("""CREATE TABLE IF NOT EXISTS creneau
            (id INTEGER PRIMARY KEY CHECK(id=1), titulaire TEXT NOT NULL,
             ticket TEXT NOT NULL, fin REAL NOT NULL)""")
        yield b
        b.commit()
    finally:
        b.close()


def courant(b, date):
    return b.execute("SELECT titulaire,ticket,fin FROM creneau WHERE id=1 AND fin>?", (date,)).fetchone()


def etat(chemin=BASE):
    with acces(chemin) as b:
        return courant(b, time.time())


def public(ligne):
    if not ligne:
        return {"libre": True}
    return {"libre": False, "titulaire": ligne[0],
            "fin_utc": datetime.fromtimestamp(ligne[2], timezone.utc).isoformat(timespec="milliseconds")}


def reserver(titulaire, duree, attente=0., chemin=BASE):
    if not re.fullmatch(r"[a-zA-Z0-9._-]{1,48}", titulaire):
        raise ValueError("Nom de chantier invalide")
    if not 0 < duree <= 300 or not 0 <= attente <= 3600:
        raise ValueError("Durée attendue entre 1 et 300 s, attente entre 0 et 3600 s")
    limite = time.monotonic()+attente
    while True:
        with acces(chemin) as b:
            maintenant = time.time()
            autre = courant(b, maintenant)
            if not autre:
                ligne = (titulaire, uuid4().hex, maintenant+duree)
                b.execute("INSERT OR REPLACE INTO creneau VALUES(1,?,?,?)", ligne)
                return ligne
        reste = limite-time.monotonic()
        if reste <= 0.:
            raise TimeoutError("Créneau occupé " + json.dumps(public(autre)))
        time.sleep(min(reste, 1.5, max(.05, autre[2]-time.time())))


def liberer(ticket, chemin=BASE):
    # Un ancien détenteur revenu après son échéance ne peut pas libérer
    # la nouvelle réservation, même si le nom du chantier est identique.
    with acces(chemin) as b:
        return b.execute("DELETE FROM creneau WHERE id=1 AND ticket=?", (ticket,)).rowcount == 1


def executer(titulaire, duree, attente, commande, chemin=BASE):
    if not commande:
        raise ValueError("Commande absente après --")
    ligne = reserver(titulaire, duree, attente, chemin)
    try:
        print(json.dumps(public(ligne)), file=sys.stderr, flush=True)
        retour = subprocess.run(commande, shell=False, check=False).returncode
        if time.time() >= ligne[2]:
            print("Créneau dépassé. Vérifier le résultat distant et les contrôles du lot.", file=sys.stderr)
            # Une publication peut déjà être effective. Ne jamais la relancer ici.
            return retour or 75
        return retour
    finally:
        liberer(ligne[1], chemin)


def main(argv=None):
    p = ArgumentParser(description=__doc__)
    modes = p.add_subparsers(dest="action", required=True)
    modes.add_parser("etat")
    modes.add_parser("liberer").add_argument("ticket")
    modes.add_parser("verifier").add_argument("ticket")
    for mode in ("avec","reserver"):
        q = modes.add_parser(mode)
        q.add_argument("--duree", type=int, default=300)
        q.add_argument("--attente", type=int, default=600 if mode=="avec" else 0)
        q.add_argument("chantier")
        if mode=="avec":
            q.add_argument("commande", nargs="*")
    a = p.parse_args(argv)
    try:
        if a.action=="avec":
            return executer(a.chantier, a.duree, a.attente, a.commande)
        if a.action=="liberer":
            return 0 if liberer(a.ticket) else 1
        if a.action=="reserver":
            ligne = reserver(a.chantier, a.duree, a.attente)
            resultat = dict(public(ligne),ticket=ligne[1])
        else:
            ligne = etat()
            resultat = public(ligne)
            if a.action=="verifier" and (not ligne or ligne[1]!=a.ticket):
                print(json.dumps(resultat))
                return 1
        print(json.dumps(resultat))
        return 0
    except (OSError, sqlite3.Error, ValueError) as err:
        print(str(err), file=sys.stderr)
        return 75 if isinstance(err,TimeoutError) else 2


if __name__=="__main__":
    sys.exit(main())
