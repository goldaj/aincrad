"""E06182 — Maison-atelier de montage des pots de cuisine à couvercle ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E06182', 'entrance_id': '106182', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1079.870000000', 'plan_z': '2725.380000000', 'game_x': '3913.870117188', 'game_y': '0.710479975', 'game_z': '2507.379882812', 'angle_rad': '3.009471239', 'sx': '1.063333379', 'sy': '1.041960835', 'sz': '0.989655174', 'threshold_x': '3913.202599411', 'threshold_z': '2502.357009277', 'outward_x': '-0.131737363', 'outward_z': '-0.991284655', 'shell_width': '17.693867430', 'shell_depth': '10.134068982', 'ground_storey_height': '3.989668039', 'upper_storey_height': '3.240498198', 'storeys': '2', 'door_width': '2.403133437', 'door_height': '2.857056611', 'door_local_x': '0.000000000', 'door_local_z': '5.067034491', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=159
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
