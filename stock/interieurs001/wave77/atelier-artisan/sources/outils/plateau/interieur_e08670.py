"""E08670 — Maison-atelier de jardinières à trois casiers et traverse supérieure ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E08670', 'entrance_id': '108670', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-2043.520000000', 'plan_z': '3157.770000000', 'game_x': '790.479980469', 'game_y': '0.170919999', 'game_z': '2939.770019531', 'angle_rad': '-0.543670051', 'sx': '0.828333340', 'sy': '1.014856815', 'sz': '0.874137941', 'threshold_x': '792.795113373', 'threshold_z': '2943.600297852', 'outward_x': '0.517280357', 'outward_z': '0.855816004', 'shell_width': '13.783466771', 'shell_depth': '8.951172521', 'ground_storey_height': '3.644350824', 'upper_storey_height': '3.156204696', 'storeys': '3', 'door_width': '1.872033347', 'door_height': '2.782737388', 'door_local_x': '0.000000000', 'door_local_z': '4.475586260', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=202
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
