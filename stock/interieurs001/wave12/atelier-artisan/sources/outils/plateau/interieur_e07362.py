"""E07362 — Atelier des contenants de petits écrous de jardin ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E07362', 'entrance_id': '107362', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+10', 'plan_x': '-1664.590000000', 'plan_z': '2926.210000000', 'game_x': '1169.410034180', 'game_y': '0.459999979', 'game_z': '2708.209960938', 'angle_rad': '0.649611516', 'sx': '1.402222263', 'sy': '1.099345088', 'sz': '1.143965500', 'threshold_x': '1165.867206421', 'threshold_z': '2712.874082642', 'outward_x': '-0.604877095', 'outward_z': '0.796318844', 'shell_width': '23.332978453', 'shell_depth': '11.714206725', 'ground_storey_height': '3.947748211', 'upper_storey_height': '3.418963224', 'storeys': '3', 'door_width': '3.169022314', 'door_height': '3.014404231', 'door_local_x': '0.000000000', 'door_local_z': '5.857103363', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
