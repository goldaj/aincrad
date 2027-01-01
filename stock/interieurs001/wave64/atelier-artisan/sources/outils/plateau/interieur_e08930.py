"""E08930 — Maison-atelier de boîtes à accessoires avec pelote et bobine ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E08930', 'entrance_id': '108930', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1794.190000000', 'plan_z': '3197.590000000', 'game_x': '1039.810058594', 'game_y': '0.121639997', 'game_z': '2979.590087891', 'angle_rad': '0.702844083', 'sx': '0.836666674', 'sy': '0.932296455', 'sz': '1.187931015', 'threshold_x': '1035.878578796', 'threshold_z': '2984.230853577', 'outward_x': '-0.646390354', 'outward_z': '0.763006888', 'shell_width': '13.922133453', 'shell_depth': '12.164413599', 'ground_storey_height': '3.483991852', 'upper_storey_height': '2.899441975', 'storeys': '3', 'door_width': '1.890866683', 'door_height': '2.556356879', 'door_local_x': '0.000000000', 'door_local_z': '6.082206799', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
