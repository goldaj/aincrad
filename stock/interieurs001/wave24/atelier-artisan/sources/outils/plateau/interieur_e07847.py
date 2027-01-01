"""E07847 — Maison-atelier de préparation des godets à deux tiges ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E07847', 'entrance_id': '107847', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-1851.150000000', 'plan_z': '3014.460000000', 'game_x': '982.849975586', 'game_y': '0.354159981', 'game_z': '2796.459960938', 'angle_rad': '0.628842115', 'sx': '0.873888864', 'sy': '1.005523443', 'sz': '1.175000001', 'threshold_x': '979.311311646', 'threshold_z': '2801.325155029', 'outward_x': '-0.588208760', 'outward_z': '0.808709128', 'shell_width': '14.541510705', 'shell_depth': '12.032000006', 'ground_storey_height': '3.850149264', 'upper_storey_height': '3.127177908', 'storeys': '2', 'door_width': '1.974988834', 'door_height': '2.757145281', 'door_local_x': '0.000000000', 'door_local_z': '6.016000003', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=252
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
