"""E09767 — Atelier des paniers à savons ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E09767', 'entrance_id': '109767', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+12', 'plan_x': '-2389.530000000', 'plan_z': '3317.480000000', 'game_x': '444.470001221', 'game_y': '-0.020000000', 'game_z': '3099.479980469', 'angle_rad': '0.311192215', 'sx': '0.807222208', 'sy': '1.035245180', 'sz': '0.841379338', 'threshold_x': '443.150960541', 'threshold_z': '3103.580932617', 'outward_x': '-0.306193806', 'outward_z': '0.951969198', 'shell_width': '13.432177536', 'shell_depth': '8.615724424', 'ground_storey_height': '4.173073321', 'upper_storey_height': '3.219612510', 'storeys': '2', 'door_width': '1.824322189', 'door_height': '2.838642284', 'door_local_x': '0.000000000', 'door_local_z': '4.307862212', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=375
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
