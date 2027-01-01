"""E07703 — Maison-atelier de fabrication des jardinières à trois montants ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E07703', 'entrance_id': '107703', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+10', 'plan_x': '-1890.960000000', 'plan_z': '2985.890000000', 'game_x': '943.039978027', 'game_y': '0.388439983', 'game_z': '2767.889892578', 'angle_rad': '0.706683816', 'sx': '1.169999997', 'sy': '0.993581355', 'sz': '1.218103458', 'threshold_x': '938.990399780', 'threshold_z': '2772.633015442', 'outward_x': '-0.649315324', 'outward_z': '0.760519303', 'shell_width': '19.468799951', 'shell_depth': '12.473379411', 'ground_storey_height': '4.005126440', 'upper_storey_height': '3.090038013', 'storeys': '2', 'door_width': '2.644199993', 'door_height': '2.724400074', 'door_local_x': '0.000000000', 'door_local_z': '6.236689705', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=227
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
