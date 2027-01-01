"""E05091 — Maison-atelier de montage de petites tables à pied tripode incliné ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E05091', 'entrance_id': '105091', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+09', 'plan_x': '299.420000000', 'plan_z': '2548.640000000', 'game_x': '3133.419921875', 'game_y': '0.930000007', 'game_z': '2330.639892578', 'angle_rad': '-2.832494867', 'sx': '1.131666720', 'sy': '0.962509096', 'sz': '1.075000014', 'threshold_x': '3135.094234924', 'threshold_z': '2325.396735840', 'outward_x': '0.304199304', 'outward_z': '-0.952608410', 'shell_width': '18.830934225', 'shell_depth': '11.008000140', 'ground_storey_height': '3.456370163', 'upper_storey_height': '2.993403288', 'storeys': '3', 'door_width': '2.557566788', 'door_height': '2.639199940', 'door_local_x': '0.000000000', 'door_local_z': '5.504000070', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=47
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
