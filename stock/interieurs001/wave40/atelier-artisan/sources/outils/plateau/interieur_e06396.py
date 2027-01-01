"""E06396 — Maison-atelier de préparation des pots à col triangulaire orné ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06396', 'entrance_id': '106396', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '538.240000000', 'plan_z': '2760.070000000', 'game_x': '3372.239990234', 'game_y': '0.669999957', 'game_z': '2542.070068359', 'angle_rad': '0.680154849', 'sx': '0.908888882', 'sy': '1.105952740', 'sz': '1.131034468', 'threshold_x': '3368.598017883', 'threshold_z': '2546.572347717', 'outward_x': '-0.628913423', 'outward_z': '0.777475341', 'shell_width': '15.123910995', 'shell_depth': '11.581792957', 'ground_storey_height': '3.971476288', 'upper_storey_height': '3.439513021', 'storeys': '3', 'door_width': '2.054088873', 'door_height': '3.032522412', 'door_local_x': '0.000000000', 'door_local_z': '5.790896478', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
