"""E08092 — Maison-atelier de pains ovales à deux entailles en zigzag ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E08092', 'entrance_id': '108092', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+11', 'plan_x': '1244.950000000', 'plan_z': '3060.900000000', 'game_x': '4078.949951172', 'game_y': '0.299999982', 'game_z': '2842.899902344', 'angle_rad': '-0.125489172', 'sx': '0.736666676', 'sy': '1.132976532', 'sz': '1.203448228', 'threshold_x': '4079.721144409', 'threshold_z': '2849.013105469', 'outward_x': '0.125160073', 'outward_z': '0.992136561', 'shell_width': '12.258133484', 'shell_depth': '12.323309857', 'ground_storey_height': '4.068518726', 'upper_storey_height': '3.523557014', 'storeys': '3', 'door_width': '1.664866687', 'door_height': '3.106621651', 'door_local_x': '0.000000000', 'door_local_z': '6.161654928', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
