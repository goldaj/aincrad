"""E09893 — Maison-atelier de montage des supports d’éponges et brosses ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09893', 'entrance_id': '109893', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+12', 'plan_x': '-1906.210000000', 'plan_z': '3338.360000000', 'game_x': '927.789978027', 'game_y': '-0.049999997', 'game_z': '3120.360107422', 'angle_rad': '-0.512952251', 'sx': '0.862777778', 'sy': '0.980218887', 'sz': '1.135344817', 'threshold_x': '930.642700806', 'threshold_z': '3125.424941101', 'outward_x': '0.490751676', 'outward_z': '0.871299485', 'shell_width': '14.356622219', 'shell_depth': '11.625930922', 'ground_storey_height': '3.951262335', 'upper_storey_height': '3.048480740', 'storeys': '2', 'door_width': '1.949877777', 'door_height': '2.687760189', 'door_local_x': '0.000000000', 'door_local_z': '5.812965461', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=404
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
