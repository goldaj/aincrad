"""E08905 — Maison-atelier de présentation des petites assiettes salées ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E08905', 'entrance_id': '108905', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+11', 'plan_x': '-1244.160000000', 'plan_z': '3193.200000000', 'game_x': '1589.839965820', 'game_y': '0.129999995', 'game_z': '2975.199951172', 'angle_rad': '-2.648013548', 'sx': '0.795555557', 'sy': '0.963553607', 'sz': '1.181034436', 'threshold_x': '1592.704869385', 'threshold_z': '2969.874795532', 'outward_x': '0.473780829', 'outward_z': '-0.880642791', 'shell_width': '13.238044470', 'shell_depth': '12.093792626', 'ground_storey_height': '3.460121004', 'upper_storey_height': '2.996651719', 'storeys': '3', 'door_width': '1.797955559', 'door_height': '2.642063992', 'door_local_x': '0.000000000', 'door_local_z': '6.046896313', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
