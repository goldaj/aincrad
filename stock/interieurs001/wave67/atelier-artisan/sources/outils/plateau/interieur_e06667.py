"""E06667 — Maison-atelier de tasses à anse ronde et nervure verticale ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06667', 'entrance_id': '106667', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2085.980000000', 'plan_z': '2805.630000000', 'game_x': '748.020019531', 'game_y': '0.610000014', 'game_z': '2587.629882812', 'angle_rad': '2.938959934', 'sx': '0.880555572', 'sy': '1.055826902', 'sz': '1.222413844', 'threshold_x': '746.760451355', 'threshold_z': '2581.499177246', 'outward_x': '-0.201248880', 'outward_z': '-0.979540141', 'shell_width': '14.652444725', 'shell_depth': '12.517517762', 'ground_storey_height': '3.945625134', 'upper_storey_height': '3.283621666', 'storeys': '3', 'door_width': '1.990055594', 'door_height': '2.895077366', 'door_local_x': '0.000000000', 'door_local_z': '6.258758881', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=148
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
