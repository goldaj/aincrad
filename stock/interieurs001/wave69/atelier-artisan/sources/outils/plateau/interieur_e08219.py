"""E08219 — Maison-atelier de petits gâteaux à quatre noix en carré ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E08219', 'entrance_id': '108219', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2475.030000000', 'plan_z': '3082.190000000', 'game_x': '358.970001221', 'game_y': '0.269999981', 'game_z': '2864.189941406', 'angle_rad': '-2.873510079', 'sx': '1.182222219', 'sy': '0.976488352', 'sz': '1.264655194', 'threshold_x': '360.685127716', 'threshold_z': '2857.946191406', 'outward_x': '0.264882989', 'outward_z': '-0.964280562', 'shell_width': '19.672177729', 'shell_depth': '12.950069182', 'ground_storey_height': '3.649136971', 'upper_storey_height': '3.036878774', 'storeys': '3', 'door_width': '2.671822216', 'door_height': '2.677531061', 'door_local_x': '0.000000000', 'door_local_z': '6.475034591', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=280
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
