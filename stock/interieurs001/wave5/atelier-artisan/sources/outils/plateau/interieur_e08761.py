"""E08761 — Horloges suspendues du foyer ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E08761', 'entrance_id': '108761', 'model': 'Rue0', 'bank': 'ville', 'role_hint': 'Cadran', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+11', 'plan_x': '548.850000000', 'plan_z': '3171.600000000', 'game_x': '3382.850097656', 'game_y': '0.159999996', 'game_z': '2953.600097656', 'angle_rad': '0.263719239', 'sx': '0.871666680', 'sy': '0.982738733', 'sz': '0.820689661', 'threshold_x': '3381.754767609', 'threshold_z': '2957.656755981', 'outward_x': '-0.260673001', 'outward_z': '0.965427152', 'shell_width': '14.504533553', 'shell_depth': '8.403862131', 'ground_storey_height': '3.911300159', 'upper_storey_height': '3.056317461', 'storeys': '2', 'door_width': '1.619556691', 'door_height': '2.622929679', 'door_local_x': '0.000000000', 'door_local_z': '4.201931066', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=295
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
