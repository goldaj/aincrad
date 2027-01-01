"""E09465 — Maison-atelier de coffrets à pelotes et rubans ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E09465', 'entrance_id': '109465', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+21_+11', 'plan_x': '2642.530000000', 'plan_z': '3273.370000000', 'game_x': '5476.529785156', 'game_y': '0.029999999', 'game_z': '3055.370117188', 'angle_rad': '0.658163668', 'sx': '1.217222249', 'sy': '1.046907306', 'sz': '1.147413807', 'threshold_x': '5472.936400146', 'threshold_z': '3060.017737427', 'outward_x': '-0.611665131', 'outward_z': '0.791116785', 'shell_width': '20.254578219', 'shell_depth': '11.749517389', 'ground_storey_height': '3.912292601', 'upper_storey_height': '3.255881721', 'storeys': '3', 'door_width': '2.750922282', 'door_height': '2.870619832', 'door_local_x': '0.000000000', 'door_local_z': '5.874758694', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=342
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
