"""E05961 — Maison-atelier de bourses à deux cordons en U ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05961', 'entrance_id': '105961', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1344.710000000', 'plan_z': '2688.630000000', 'game_x': '4178.709960938', 'game_y': '0.759999990', 'game_z': '2470.629882812', 'angle_rad': '2.974913705', 'sx': '0.887777754', 'sy': '1.148052812', 'sz': '1.155172446', 'threshold_x': '4177.728699493', 'threshold_z': '2464.797367554', 'outward_x': '-0.165908244', 'outward_z': '-0.986141194', 'shell_width': '14.772621831', 'shell_depth': '11.828965849', 'ground_storey_height': '4.122657647', 'upper_storey_height': '3.570444244', 'storeys': '3', 'door_width': '2.006377725', 'door_height': '3.147960809', 'door_local_x': '0.000000000', 'door_local_z': '5.914482925', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=143
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
