"""E08014 — Maison-atelier de montage de supports de pousses rampantes ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E08014', 'entrance_id': '108014', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2417.150000000', 'plan_z': '3045.030000000', 'game_x': '5251.149902344', 'game_y': '0.311879992', 'game_z': '2827.030029297', 'angle_rad': '0.563915863', 'sx': '0.895555575', 'sy': '1.004880667', 'sz': '0.990517248', 'threshold_x': '5248.439213867', 'threshold_z': '2831.316257935', 'outward_x': '-0.534499852', 'outward_z': '0.845168568', 'shell_width': '14.902044770', 'shell_depth': '10.142896618', 'ground_storey_height': '3.608526474', 'upper_storey_height': '3.125178874', 'storeys': '3', 'door_width': '2.023955600', 'door_height': '2.755382788', 'door_local_x': '0.000000000', 'door_local_z': '5.071448309', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
