"""E05489 — Maison-atelier de tournage de pieds de table à deux renflements ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E05489', 'entrance_id': '105489', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '526.610000000', 'plan_z': '2612.110000000', 'game_x': '3360.610107422', 'game_y': '0.853559971', 'game_z': '2394.110107422', 'angle_rad': '-2.413615837', 'sx': '1.331666676', 'sy': '1.021556377', 'sz': '0.900000030', 'threshold_x': '3363.676089478', 'threshold_z': '2390.670133667', 'outward_x': '0.665360647', 'outward_z': '-0.746522076', 'shell_width': '22.158933495', 'shell_depth': '9.216000304', 'ground_storey_height': '3.668408951', 'upper_storey_height': '3.177040334', 'storeys': '3', 'door_width': '3.009566689', 'door_height': '2.801107587', 'door_local_x': '0.000000000', 'door_local_z': '4.608000152', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
