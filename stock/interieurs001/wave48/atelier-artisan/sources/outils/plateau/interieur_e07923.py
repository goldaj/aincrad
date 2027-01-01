"""E07923 — Maison-atelier de montage des petits supports de vases à trois consoles ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E07923', 'entrance_id': '107923', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+10', 'plan_x': '722.960000000', 'plan_z': '3027.950000000', 'game_x': '3556.959960938', 'game_y': '0.330199987', 'game_z': '2809.949951172', 'angle_rad': '2.959729345', 'sx': '1.326111116', 'sy': '1.006429553', 'sz': '1.116379343', 'threshold_x': '3555.926175995', 'threshold_z': '2804.328352661', 'outward_x': '-0.180862466', 'outward_z': '-0.983508398', 'shell_width': '22.066488968', 'shell_depth': '11.431724476', 'ground_storey_height': '3.853618759', 'upper_storey_height': '3.129995910', 'storeys': '2', 'door_width': '2.997011122', 'door_height': '2.759629834', 'door_local_x': '0.000000000', 'door_local_z': '5.715862238', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
