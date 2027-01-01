"""E05175 — Maison-atelier de montage de petites tables à tréteaux asymétriques ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05175', 'entrance_id': '105175', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+11_+09', 'plan_x': '48.630000000', 'plan_z': '2562.290000000', 'game_x': '2882.629882812', 'game_y': '0.919999957', 'game_z': '2344.290039062', 'angle_rad': '2.613805092', 'sx': '1.369444411', 'sy': '1.011638761', 'sz': '1.156896522', 'threshold_x': '2879.646766357', 'threshold_z': '2339.172752686', 'outward_x': '-0.503623198', 'outward_z': '-0.863923419', 'shell_width': '22.787554991', 'shell_depth': '11.846620387', 'ground_storey_height': '3.873564814', 'upper_storey_height': '3.146196545', 'storeys': '2', 'door_width': '3.094944368', 'door_height': '2.773913481', 'door_local_x': '0.000000000', 'door_local_z': '5.923310193', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=34
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
