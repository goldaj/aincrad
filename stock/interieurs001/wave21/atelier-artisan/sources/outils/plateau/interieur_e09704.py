"""E09704 — Maison-atelier de remise en état des boîtes de couture ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E09704', 'entrance_id': '109704', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+12', 'plan_x': '1805.170000000', 'plan_z': '3307.430000000', 'game_x': '4639.169921875', 'game_y': '-0.010000000', 'game_z': '3089.429931641', 'angle_rad': '0.421147935', 'sx': '1.027777776', 'sy': '1.043706536', 'sz': '1.163793079', 'threshold_x': '4636.733987885', 'threshold_z': '3094.867889404', 'outward_x': '-0.408808351', 'outward_z': '0.912620256', 'shell_width': '17.102222191', 'shell_depth': '11.917241131', 'ground_storey_height': '3.900331326', 'upper_storey_height': '3.245927328', 'storeys': '3', 'door_width': '2.322777774', 'door_height': '2.861843323', 'door_local_x': '0.000000000', 'door_local_z': '5.958620566', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=312
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
