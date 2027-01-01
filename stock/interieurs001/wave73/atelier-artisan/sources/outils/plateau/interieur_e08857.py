"""E08857 — Maison-atelier de maquettes de porches à niches triangulaires ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08857', 'entrance_id': '108857', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+11', 'plan_x': '1764.780000000', 'plan_z': '3186.040000000', 'game_x': '4598.779785156', 'game_y': '0.140000001', 'game_z': '2968.040039062', 'angle_rad': '-2.716954044', 'sx': '1.038333359', 'sy': '1.087314487', 'sz': '0.868965506', 'threshold_x': '4600.612778015', 'threshold_z': '2963.986070862', 'outward_x': '0.411991514', 'outward_z': '-0.911187682', 'shell_width': '17.277867089', 'shell_depth': '8.898206784', 'ground_storey_height': '3.904546321', 'upper_storey_height': '3.381548053', 'storeys': '3', 'door_width': '2.346633391', 'door_height': '2.981416322', 'door_local_x': '0.000000000', 'door_local_z': '4.449103392', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=305
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
