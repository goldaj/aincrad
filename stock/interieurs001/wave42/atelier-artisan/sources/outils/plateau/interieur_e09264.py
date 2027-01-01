"""E09264 — Maison-atelier de montage des broches à rosette en cinq lobes ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E09264', 'entrance_id': '109264', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+11', 'plan_x': '659.040000000', 'plan_z': '3246.410000000', 'game_x': '3493.040039062', 'game_y': '0.059999999', 'game_z': '3028.409912109', 'angle_rad': '0.313635665', 'sx': '1.134444441', 'sy': '1.005010247', 'sz': '0.868103432', 'threshold_x': '3491.668768005', 'threshold_z': '3032.637781677', 'outward_x': '-0.308518978', 'outward_z': '0.951218187', 'shell_width': '18.877155501', 'shell_depth': '8.889379145', 'ground_storey_height': '3.848184237', 'upper_storey_height': '3.125581869', 'storeys': '2', 'door_width': '2.563844437', 'door_height': '2.755738098', 'door_local_x': '0.000000000', 'door_local_z': '4.444689572', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
