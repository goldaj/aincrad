"""E08538 — Maison-atelier de maquettes de porches à niches triangulaires et faîte ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08538', 'entrance_id': '108538', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2570.310000000', 'plan_z': '3136.630000000', 'game_x': '263.690002441', 'game_y': '0.199999988', 'game_z': '2918.629882812', 'angle_rad': '-0.675267893', 'sx': '0.699999996', 'sy': '0.969852686', 'sz': '0.940517270', 'threshold_x': '266.700170288', 'threshold_z': '2922.388530579', 'outward_x': '0.625106441', 'outward_z': '0.780539517', 'shell_width': '11.647999931', 'shell_depth': '9.630896842', 'ground_storey_height': '3.482740995', 'upper_storey_height': '3.016241853', 'storeys': '3', 'door_width': '1.581999991', 'door_height': '2.659336065', 'door_local_x': '0.000000000', 'door_local_z': '4.815448421', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=277
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
