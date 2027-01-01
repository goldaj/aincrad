"""E05376 — Maison-atelier de montage de petits supports de tasse à trois pieds ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E05376', 'entrance_id': '105376', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2099.430000000', 'plan_z': '2593.130000000', 'game_x': '4933.430175781', 'game_y': '0.879480004', 'game_z': '2375.129882812', 'angle_rad': '0.317824477', 'sx': '0.903888867', 'sy': '1.044860244', 'sz': '1.055172376', 'threshold_x': '4931.741896057', 'threshold_z': '2380.261795654', 'outward_x': '-0.312500735', 'outward_z': '0.949917518', 'shell_width': '15.040710742', 'shell_depth': '10.804965126', 'ground_storey_height': '3.904642731', 'upper_storey_height': '3.249515358', 'storeys': '3', 'door_width': '2.042788839', 'door_height': '2.865006788', 'door_local_x': '0.000000000', 'door_local_z': '5.402482563', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=85
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
