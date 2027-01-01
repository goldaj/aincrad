"""E07223 — Maison-atelier de paquets à corde latérale et cachet allongé ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E07223', 'entrance_id': '107223', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+10', 'plan_x': '-648.510000000', 'plan_z': '2901.430000000', 'game_x': '2185.489990234', 'game_y': '0.496279985', 'game_z': '2683.429931641', 'angle_rad': '-2.678382251', 'sx': '0.802777770', 'sy': '1.031365395', 'sz': '0.999137922', 'threshold_x': '2187.775749207', 'threshold_z': '2678.853412476', 'outward_x': '0.446822503', 'outward_z': '-0.894622630', 'shell_width': '13.358222088', 'shell_depth': '10.231172317', 'ground_storey_height': '3.854212480', 'upper_storey_height': '3.207546377', 'storeys': '3', 'door_width': '1.814277760', 'door_height': '2.828003912', 'door_local_x': '0.000000000', 'door_local_z': '5.115586159', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=188
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
