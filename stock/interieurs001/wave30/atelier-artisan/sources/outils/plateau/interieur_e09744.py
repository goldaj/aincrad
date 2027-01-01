"""E09744 — Maison-atelier de montage des petits supports de linge à barres ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E09744', 'entrance_id': '109744', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+12', 'plan_x': '-1168.250000000', 'plan_z': '3313.820000000', 'game_x': '1665.750000000', 'game_y': '-0.013280000', 'game_z': '3095.820068359', 'angle_rad': '2.741388660', 'sx': '0.750000025', 'sy': '1.042813063', 'sz': '1.102586235', 'threshold_x': '1663.550578766', 'threshold_z': '3090.620905151', 'outward_x': '-0.389606225', 'outward_z': '-0.920981536', 'shell_width': '12.480000408', 'shell_depth': '11.290483042', 'ground_storey_height': '3.992931217', 'upper_storey_height': '3.243148625', 'storeys': '2', 'door_width': '1.695000055', 'door_height': '2.859393418', 'door_local_x': '0.000000000', 'door_local_z': '5.645241521', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=352
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
