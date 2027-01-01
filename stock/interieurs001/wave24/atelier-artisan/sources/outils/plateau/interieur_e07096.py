"""E07096 — Maison-atelier de montage des carnets à signet latéral ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E07096', 'entrance_id': '107096', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+10', 'plan_x': '-916.660000000', 'plan_z': '2880.150000000', 'game_x': '1917.339965820', 'game_y': '0.519999981', 'game_z': '2662.149902344', 'angle_rad': '-2.781531218', 'sx': '1.192222209', 'sy': '1.075242400', 'sz': '1.106896582', 'threshold_x': '1919.336739044', 'threshold_z': '2656.846007080', 'outward_x': '0.352331730', 'outward_z': '-0.935875180', 'shell_width': '19.838577566', 'shell_depth': '11.334620995', 'ground_storey_height': '4.018180849', 'upper_storey_height': '3.344003865', 'storeys': '3', 'door_width': '2.694422193', 'door_height': '2.948314661', 'door_local_x': '0.000000000', 'door_local_z': '5.667310498', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
