"""E05246 — Porte-clefs et anneaux de trousseau ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E05246', 'entrance_id': '105246', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '645.200000000', 'plan_z': '2572.520000000', 'game_x': '3479.199951172', 'game_y': '0.901919961', 'game_z': '2354.520019531', 'angle_rad': '-2.477494866', 'sx': '0.895000009', 'sy': '1.075174928', 'sz': '0.856034482', 'threshold_x': '3481.901344604', 'threshold_z': '2351.068605957', 'outward_x': '0.616348916', 'outward_z': '-0.787473183', 'shell_width': '14.892800151', 'shell_depth': '8.765793093', 'ground_storey_height': '3.860953165', 'upper_storey_height': '3.343794025', 'storeys': '3', 'door_width': '2.022700020', 'door_height': '2.948129652', 'door_local_x': '0.000000000', 'door_local_z': '4.382896547', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=41
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
