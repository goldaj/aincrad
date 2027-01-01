"""E05798 — Maison-atelier de montage des petits bols à deux oreilles courtes ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E05798', 'entrance_id': '105798', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+09', 'plan_x': '452.050000000', 'plan_z': '2662.250000000', 'game_x': '3286.050048828', 'game_y': '0.789999962', 'game_z': '2444.250000000', 'angle_rad': '0.661654336', 'sx': '1.054444432', 'sy': '1.033731580', 'sz': '1.137931047', 'threshold_x': '3282.470293884', 'threshold_z': '2448.846742554', 'outward_x': '-0.614422925', 'outward_z': '0.788976850', 'shell_width': '17.545955357', 'shell_depth': '11.652413924', 'ground_storey_height': '3.863054914', 'upper_storey_height': '3.214905213', 'storeys': '3', 'door_width': '2.383044417', 'door_height': '2.834491992', 'door_local_x': '0.000000000', 'door_local_z': '5.826206962', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
