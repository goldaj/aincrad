"""E05328 — Maison-atelier de montage de petits bancs à traverse haute ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E05328', 'entrance_id': '105328', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1887.250000000', 'plan_z': '2586.320000000', 'game_x': '946.750000000', 'game_y': '0.879999995', 'game_z': '2368.320068359', 'angle_rad': '-0.216246289', 'sx': '1.231666710', 'sy': '1.040658116', 'sz': '1.062931044', 'threshold_x': '947.917706375', 'threshold_z': '2373.635524902', 'outward_x': '0.214564857', 'outward_z': '0.976709743', 'shell_width': '20.494934058', 'shell_depth': '10.884413891', 'ground_storey_height': '3.737003296', 'upper_storey_height': '3.236446742', 'storeys': '3', 'door_width': '2.783566765', 'door_height': '2.853484555', 'door_local_x': '0.000000000', 'door_local_z': '5.442206946', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=90
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
