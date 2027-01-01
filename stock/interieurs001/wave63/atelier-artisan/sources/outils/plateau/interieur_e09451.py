"""E09451 — Maison-atelier de boîtes à laine et petit ruban plié ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E09451', 'entrance_id': '109451', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2573.780000000', 'plan_z': '3272.370000000', 'game_x': '260.220001221', 'game_y': '0.032520000', 'game_z': '3054.370117188', 'angle_rad': '0.498466050', 'sx': '1.176111118', 'sy': '1.004781127', 'sz': '1.189655193', 'threshold_x': '257.308006897', 'threshold_z': '3059.719976196', 'outward_x': '-0.478078807', 'outward_z': '0.878316944', 'shell_width': '19.570489010', 'shell_depth': '12.182069177', 'ground_storey_height': '3.608169027', 'upper_storey_height': '3.124869305', 'storeys': '3', 'door_width': '2.658011128', 'door_height': '2.755109850', 'door_local_x': '0.000000000', 'door_local_z': '6.091034588', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=328
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
