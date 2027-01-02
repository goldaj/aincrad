"""E08566 — Maison-atelier de treillis à nervures bifurquées et traverse médiane ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08566', 'entrance_id': '108566', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2352.470000000', 'plan_z': '3140.810000000', 'game_x': '481.529998779', 'game_y': '0.199999988', 'game_z': '2922.810058594', 'angle_rad': '-2.842443209', 'sx': '1.387222193', 'sy': '1.079000950', 'sz': '1.032758599', 'threshold_x': '483.088330841', 'threshold_z': '2917.757175598', 'outward_x': '0.294707534', 'outward_z': '-0.955587500', 'shell_width': '23.083377299', 'shell_depth': '10.575448053', 'ground_storey_height': '3.874692411', 'upper_storey_height': '3.355692954', 'storeys': '3', 'door_width': '3.135122157', 'door_height': '2.958620605', 'door_local_x': '0.000000000', 'door_local_z': '5.287724027', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=217
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
