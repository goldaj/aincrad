"""E05233 — Flûtes des promeneurs ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E05233', 'entrance_id': '105233', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1113.050000000', 'plan_z': '2570.710000000', 'game_x': '3947.050048828', 'game_y': '0.909159958', 'game_z': '2352.709960938', 'angle_rad': '3.043505149', 'sx': '0.968888911', 'sy': '1.028513908', 'sz': '1.098275825', 'threshold_x': '3946.499369888', 'threshold_z': '2347.113817749', 'outward_x': '-0.097930294', 'outward_z': '-0.995193276', 'shell_width': '16.122311473', 'shell_depth': '11.246344452', 'ground_storey_height': '4.145939565', 'upper_storey_height': '3.198678255', 'storeys': '2', 'door_width': '2.189688938', 'door_height': '2.820185137', 'door_local_x': '0.000000000', 'door_local_z': '5.623172226', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=92
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
