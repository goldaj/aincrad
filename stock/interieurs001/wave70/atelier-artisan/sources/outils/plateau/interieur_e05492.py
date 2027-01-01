"""E05492 — Maison-atelier de plaques en relief à quatre feuilles ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05492', 'entrance_id': '105492', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1244.660000000', 'plan_z': '2612.300000000', 'game_x': '4078.659912109', 'game_y': '0.852799952', 'game_z': '2394.300048828', 'angle_rad': '-0.184830370', 'sx': '1.046111083', 'sy': '0.995207012', 'sz': '1.032758596', 'threshold_x': '4079.631688995', 'threshold_z': '2399.497709351', 'outward_x': '0.183779796', 'outward_z': '0.982967439', 'shell_width': '17.407288427', 'shell_depth': '10.575448023', 'ground_storey_height': '3.573788379', 'upper_storey_height': '3.095093806', 'storeys': '3', 'door_width': '2.364211048', 'door_height': '2.728857626', 'door_local_x': '0.000000000', 'door_local_z': '5.287724012', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
