"""E06152 — Supports de livre en bois ajouré ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E06152', 'entrance_id': '106152', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1396.360000000', 'plan_z': '2720.230000000', 'game_x': '4230.359863281', 'game_y': '0.719999969', 'game_z': '2502.229980469', 'angle_rad': '-0.132994102', 'sx': '1.028888844', 'sy': '1.077492118', 'sz': '0.925862043', 'threshold_x': '4230.988453445', 'threshold_z': '2506.928533020', 'outward_x': '0.132602395', 'outward_z': '0.991169312', 'shell_width': '17.120710358', 'shell_depth': '9.480827321', 'ground_storey_height': '4.026588045', 'upper_storey_height': '3.351000487', 'storeys': '3', 'door_width': '2.325288787', 'door_height': '2.954483387', 'door_local_x': '0.000000000', 'door_local_z': '4.740413660', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=140
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
