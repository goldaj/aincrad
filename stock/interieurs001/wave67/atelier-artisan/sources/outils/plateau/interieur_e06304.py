"""E06304 — Maison-atelier de supports pour lampes à anneau latéral ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06304', 'entrance_id': '106304', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-852.530000000', 'plan_z': '2745.120000000', 'game_x': '1981.469970703', 'game_y': '0.681519985', 'game_z': '2527.120117188', 'angle_rad': '-2.750289833', 'sx': '0.819999986', 'sy': '1.119784951', 'sz': '0.888793122', 'threshold_x': '1983.205545959', 'threshold_z': '2522.913464355', 'outward_x': '0.381393083', 'outward_z': '-0.924412958', 'shell_width': '13.644799775', 'shell_depth': '9.101241568', 'ground_storey_height': '4.184636363', 'upper_storey_height': '3.482531198', 'storeys': '3', 'door_width': '1.853199969', 'door_height': '3.070450336', 'door_local_x': '0.000000000', 'door_local_z': '4.550620784', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
