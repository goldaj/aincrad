"""E08214 — Rangements de chaussons du foyer ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E08214', 'entrance_id': '108214', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+10_+11', 'plan_x': '-267.380000000', 'plan_z': '3081.780000000', 'game_x': '2566.620117188', 'game_y': '0.269999981', 'game_z': '2863.780029297', 'angle_rad': '0.292517170', 'sx': '1.210555612', 'sy': '0.985172629', 'sz': '1.015517260', 'threshold_x': '2565.120786591', 'threshold_z': '2868.758610535', 'outward_x': '-0.288363379', 'outward_z': '0.957521050', 'shell_width': '20.143645379', 'shell_depth': '10.398896745', 'ground_storey_height': '3.537754912', 'upper_storey_height': '3.063886877', 'storeys': '3', 'door_width': '2.735855682', 'door_height': '2.701343350', 'door_local_x': '0.000000000', 'door_local_z': '5.199448373', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
