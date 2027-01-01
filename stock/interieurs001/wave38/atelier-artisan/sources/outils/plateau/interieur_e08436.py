"""E08436 — Maison-atelier de finition des étuis à fermeture à deux boutons ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E08436', 'entrance_id': '108436', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+11', 'plan_x': '-1223.350000000', 'plan_z': '3120.830000000', 'game_x': '1610.650024414', 'game_y': '0.219999999', 'game_z': '2902.830078125', 'angle_rad': '-0.087266463', 'sx': '1.309444430', 'sy': '1.012524486', 'sz': '0.993965513', 'threshold_x': '1611.093568993', 'threshold_z': '2907.899815979', 'outward_x': '0.087155743', 'outward_z': '0.996194698', 'shell_width': '21.789155312', 'shell_depth': '10.178206856', 'ground_storey_height': '3.876956255', 'upper_storey_height': '3.148951150', 'storeys': '2', 'door_width': '2.959344411', 'door_height': '2.776342139', 'door_local_x': '0.000000000', 'door_local_z': '5.089103428', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=336
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
