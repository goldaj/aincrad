"""E09562 — Maison-atelier de montage des petites cloches décoratives à cadre ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09562', 'entrance_id': '109562', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1807.680000000', 'plan_z': '3285.720000000', 'game_x': '4641.680175781', 'game_y': '0.010000000', 'game_z': '3067.719970703', 'angle_rad': '0.389557505', 'sx': '0.954999993', 'sy': '1.078058481', 'sz': '1.174137981', 'threshold_x': '4639.397100983', 'threshold_z': '3073.281152344', 'outward_x': '-0.379779111', 'outward_z': '0.925077201', 'shell_width': '15.891199882', 'shell_depth': '12.023172922', 'ground_storey_height': '4.028704544', 'upper_storey_height': '3.352761877', 'storeys': '3', 'door_width': '2.158299984', 'door_height': '2.956036355', 'door_local_x': '0.000000000', 'door_local_z': '6.011586461', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=342
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
