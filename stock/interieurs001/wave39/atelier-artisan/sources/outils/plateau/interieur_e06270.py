"""E06270 — Maison-atelier de montage des petits supports de vaisselle à base en X ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06270', 'entrance_id': '106270', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+09', 'plan_x': '900.630000000', 'plan_z': '2739.870000000', 'game_x': '3734.629882812', 'game_y': '0.689999998', 'game_z': '2521.870117188', 'angle_rad': '-0.470715269', 'sx': '1.367777817', 'sy': '1.166090131', 'sz': '0.901724150', 'threshold_x': '3736.723724518', 'threshold_z': '2525.984837646', 'outward_x': '0.453523880', 'outward_z': '0.891244125', 'shell_width': '22.759822867', 'shell_depth': '9.233655298', 'ground_storey_height': '4.187429660', 'upper_storey_height': '3.626540307', 'storeys': '3', 'door_width': '3.091177865', 'door_height': '3.197419139', 'door_local_x': '0.000000000', 'door_local_z': '4.616827649', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
