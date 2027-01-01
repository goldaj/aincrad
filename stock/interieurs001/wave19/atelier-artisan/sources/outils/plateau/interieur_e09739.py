"""E09739 — Atelier des supports de peignes à deux niveaux ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E09739', 'entrance_id': '109739', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+12', 'plan_x': '1220.190000000', 'plan_z': '3312.580000000', 'game_x': '4054.189941406', 'game_y': '-0.010000000', 'game_z': '3094.580078125', 'angle_rad': '0.353080108', 'sx': '1.000000018', 'sy': '0.998978615', 'sz': '1.149137957', 'threshold_x': '4052.155458832', 'threshold_z': '3100.100718384', 'outward_x': '-0.345789546', 'outward_z': '0.938312096', 'shell_width': '16.640000300', 'shell_depth': '11.767172679', 'ground_storey_height': '3.733183084', 'upper_storey_height': '3.106823492', 'storeys': '3', 'door_width': '2.260000041', 'door_height': '2.739199362', 'door_local_x': '0.000000000', 'door_local_z': '5.883586339', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=336
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
