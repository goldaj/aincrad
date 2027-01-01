"""E05561 — Maison-atelier de montage de petits anneaux de tirage à plaque carrée ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05561', 'entrance_id': '105561', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+09', 'plan_x': '-1841.130000000', 'plan_z': '2622.260000000', 'game_x': '992.869995117', 'game_y': '0.839999974', 'game_z': '2404.260009766', 'angle_rad': '-2.454456521', 'sx': '1.160555535', 'sy': '1.023841858', 'sz': '1.133620676', 'threshold_x': '996.551709595', 'threshold_z': '2399.773029175', 'outward_x': '0.634325829', 'outward_z': '-0.773065808', 'shell_width': '19.311644108', 'shell_depth': '11.608275723', 'ground_storey_height': '3.920290474', 'upper_storey_height': '3.184148178', 'storeys': '2', 'door_width': '2.622855510', 'door_height': '2.807374374', 'door_local_x': '0.000000000', 'door_local_z': '5.804137862', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=65
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
