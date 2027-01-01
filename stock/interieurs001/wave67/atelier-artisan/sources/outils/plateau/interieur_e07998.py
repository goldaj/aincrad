"""E07998 — Maison-atelier de treillis à nervures en deux diagonales ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E07998', 'entrance_id': '107998', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2226.880000000', 'plan_z': '3043.630000000', 'game_x': '607.119995117', 'game_y': '0.317479998', 'game_z': '2825.629882812', 'angle_rad': '0.037175512', 'sx': '0.741666693', 'sy': '1.140401125', 'sz': '1.132758665', 'threshold_x': '606.904437065', 'threshold_z': '2831.425599976', 'outward_x': '-0.037166950', 'outward_z': '0.999309070', 'shell_width': '12.341333773', 'shell_depth': '11.599448730', 'ground_storey_height': '4.095180440', 'upper_storey_height': '3.546647499', 'storeys': '3', 'door_width': '1.676166726', 'door_height': '3.126979885', 'door_local_x': '0.000000000', 'door_local_z': '5.799724365', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
