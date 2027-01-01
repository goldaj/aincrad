"""E09334 — Maison-atelier de porte-linges à deux montants et barre oblique ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E09334', 'entrance_id': '109334', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+11', 'plan_x': '1089.970000000', 'plan_z': '3256.650000000', 'game_x': '3923.969970703', 'game_y': '0.049999997', 'game_z': '3038.649902344', 'angle_rad': '-0.518188253', 'sx': '0.799444426', 'sy': '1.028552413', 'sz': '1.062931017', 'threshold_x': '3926.665534058', 'threshold_z': '3043.377645264', 'outward_x': '0.495307054', 'outward_z': '0.868717976', 'shell_width': '13.302755253', 'shell_depth': '10.884413611', 'ground_storey_height': '3.843700367', 'upper_storey_height': '3.198798004', 'storeys': '3', 'door_width': '1.806744403', 'door_height': '2.820290716', 'door_local_x': '0.000000000', 'door_local_z': '5.442206806', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=319
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
