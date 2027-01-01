"""E07946 — Maison-atelier de paquets à double sceau de cire ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E07946', 'entrance_id': '107946', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1612.020000000', 'plan_z': '3032.470000000', 'game_x': '1221.979980469', 'game_y': '0.329999983', 'game_z': '2814.469970703', 'angle_rad': '0.635299842', 'sx': '0.911111073', 'sy': '1.016905904', 'sz': '0.835344828', 'threshold_x': '1219.441948395', 'threshold_z': '2817.912473755', 'outward_x': '-0.593418882', 'outward_z': '0.804893801', 'shell_width': '15.160888251', 'shell_depth': '8.553931042', 'ground_storey_height': '3.893732706', 'upper_storey_height': '3.162577361', 'storeys': '2', 'door_width': '2.059111024', 'door_height': '2.788355988', 'door_local_x': '0.000000000', 'door_local_z': '4.276965521', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=232
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
