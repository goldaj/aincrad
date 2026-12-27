"""Accès à la révision 3D retenue. Aucune installation ni recherche réseau."""

import hashlib
import json
import os
from pathlib import Path
from types import ModuleType

ICI = Path(__file__).resolve().parent


def _charger():
    revision = json.loads((ICI / "revision.json").read_text(encoding="utf-8"))
    dossier = os.getenv("AGENT_TOOLKIT", "").strip()
    lien = ICI.parents[1] / ".git" / "aincrad-toolkit"
    if not dossier and lien.is_file():
        dossier = lien.read_text(encoding="utf-8").strip()
    source = Path(dossier) / "tools/game-development/scene-3d/scene_assets.py"
    if not source.is_absolute() or not source.is_file():
        raise FileNotFoundError(
            "Définir AGENT_TOOLKIT sur la copie locale décrite dans PROJECT_TOOLKIT.md"
        )
    code = source.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(code).hexdigest() != revision["sha256_lf"][source.name]:
        raise ValueError(f"Outil 3D différent de la révision retenue {revision['revision']}")
    module = ModuleType("scene_assets")
    module.__file__ = str(source)
    # Compiler précisément les octets contrôlés, sans consulter de cache Python.
    exec(compile(code, str(source), "exec"), module.__dict__)
    return module


scene_assets = _charger()
