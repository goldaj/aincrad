"""E09738 — Maison-atelier de plateaux à gobelet et petite serviette ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E09738', 'entrance_id': '109738', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+12', 'plan_x': '1275.940000000', 'plan_z': '3312.550000000', 'game_x': '4109.939941406', 'game_y': '-0.010000000', 'game_z': '3094.550048828', 'angle_rad': '-2.853438791', 'sx': '1.318333285', 'sy': '1.067041397', 'sz': '0.970689680', 'threshold_x': '4111.352309723', 'threshold_z': '3089.785027161', 'outward_x': '0.284182689', 'outward_z': '-0.958770149', 'shell_width': '21.937065863', 'shell_depth': '9.939862324', 'ground_storey_height': '4.085701509', 'upper_storey_height': '3.318498745', 'storeys': '2', 'door_width': '2.979433224', 'door_height': '2.925827511', 'door_local_x': '0.000000000', 'door_local_z': '4.969931162', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=346
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
