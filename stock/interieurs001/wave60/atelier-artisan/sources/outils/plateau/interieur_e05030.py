"""E05030 — Maison-atelier de montage de petits bancs à traverse arrière ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E05030', 'entrance_id': '105030', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+09', 'plan_x': '2109.130000000', 'plan_z': '2540.060000000', 'game_x': '4943.129882812', 'game_y': '0.939999998', 'game_z': '2322.060058594', 'angle_rad': '2.484127138', 'sx': '0.759444439', 'sy': '0.993658066', 'sz': '1.112068994', 'threshold_x': '4939.650333557', 'threshold_z': '2317.553172913', 'outward_x': '-0.611112662', 'outward_z': '-0.791543628', 'shell_width': '12.637155464', 'shell_depth': '11.387586498', 'ground_storey_height': '3.568226114', 'upper_storey_height': '3.090276585', 'storeys': '3', 'door_width': '1.716344432', 'door_height': '2.724610416', 'door_local_x': '0.000000000', 'door_local_z': '5.693793249', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=83
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
