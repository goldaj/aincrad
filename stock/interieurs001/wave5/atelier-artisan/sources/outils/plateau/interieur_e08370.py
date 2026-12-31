"""E08370 — Carnets d’herboristes ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E08370', 'entrance_id': '108370', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+11', 'plan_x': '1083.910000000', 'plan_z': '3108.620000000', 'game_x': '3917.909912109', 'game_y': '0.239999995', 'game_z': '2890.620117188', 'angle_rad': '3.015928950', 'sx': '1.179444472', 'sy': '0.920500040', 'sz': '0.985344802', 'threshold_x': '3917.277610283', 'threshold_z': '2885.614932861', 'outward_x': '-0.125333232', 'outward_z': '-0.992114702', 'shell_width': '19.625956013', 'shell_depth': '10.089930771', 'ground_storey_height': '3.710535661', 'upper_storey_height': '2.862755125', 'storeys': '2', 'door_width': '2.665544507', 'door_height': '2.524011110', 'door_local_x': '0.000000000', 'door_local_z': '5.044965385', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=270
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
