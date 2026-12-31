"""E06559 — Atelier des cruchons à col étroit ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E06559', 'entrance_id': '106559', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1202.940000000', 'plan_z': '2787.650000000', 'game_x': '1631.060058594', 'game_y': '0.629999995', 'game_z': '2569.649902344', 'angle_rad': '-2.639112357', 'sx': '1.095000030', 'sy': '0.960104704', 'sz': '0.846551720', 'threshold_x': '1633.147482147', 'threshold_z': '2565.851322632', 'outward_x': '0.481600726', 'outward_z': '-0.876390746', 'shell_width': '18.220800504', 'shell_depth': '8.668689617', 'ground_storey_height': '3.447735992', 'upper_storey_height': '2.985925629', 'storeys': '3', 'door_width': '2.474700069', 'door_height': '2.632607098', 'door_local_x': '0.000000000', 'door_local_z': '4.334344809', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=126
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
