"""E08067 — Maison-atelier de préparation des godets à fleurs à deux étages ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E08067', 'entrance_id': '108067', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2133.760000000', 'plan_z': '3055.970000000', 'game_x': '4967.759765625', 'game_y': '0.299999982', 'game_z': '2837.969970703', 'angle_rad': '-0.509112534', 'sx': '1.116666693', 'sy': '0.996708691', 'sz': '1.081896547', 'threshold_x': '4970.459639587', 'threshold_z': '2842.806771240', 'outward_x': '0.487402524', 'outward_z': '0.873177405', 'shell_width': '18.581333772', 'shell_depth': '11.078620645', 'ground_storey_height': '3.816397578', 'upper_storey_height': '3.099764029', 'storeys': '2', 'door_width': '2.523666726', 'door_height': '2.732975231', 'door_local_x': '0.000000000', 'door_local_z': '5.539310322', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=192
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
