"""E09702 — Maison-atelier de montage des boîtes de serviettes à traverse ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09702', 'entrance_id': '109702', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+12', 'plan_x': '1649.940000000', 'plan_z': '3307.390000000', 'game_x': '4483.939941406', 'game_y': '-0.010000000', 'game_z': '3089.389892578', 'angle_rad': '0.410326887', 'sx': '0.700555553', 'sy': '0.986140788', 'sz': '1.051724159', 'threshold_x': '4481.791884613', 'threshold_z': '3094.327728271', 'outward_x': '-0.398909102', 'outward_z': '0.916990474', 'shell_width': '11.657244400', 'shell_depth': '10.769655393', 'ground_storey_height': '3.975133515', 'upper_storey_height': '3.066897849', 'storeys': '2', 'door_width': '1.583255549', 'door_height': '2.703998040', 'door_local_x': '0.000000000', 'door_local_z': '5.384827697', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=310
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
