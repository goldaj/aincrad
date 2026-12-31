"""E08215 — Poires en conserve ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E08215', 'entrance_id': '108215', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '1852.900000000', 'plan_z': '3081.860000000', 'game_x': '4686.899902344', 'game_y': '0.269999981', 'game_z': '2863.860107422', 'angle_rad': '-2.726029761', 'sx': '1.375000039', 'sy': '1.039978147', 'sz': '1.233620654', 'threshold_x': '4689.449758759', 'threshold_z': '2858.081541138', 'outward_x': '0.403704979', 'outward_z': '-0.914889223', 'shell_width': '22.880000650', 'shell_depth': '12.632275494', 'ground_storey_height': '4.098553876', 'upper_storey_height': '3.234332036', 'storeys': '2', 'door_width': '2.554750073', 'door_height': '2.775701673', 'door_local_x': '0.000000000', 'door_local_z': '6.316137747', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=276
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
