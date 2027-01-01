"""E07262 — Maison-atelier de montage des petits carnets à bord latéral ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E07262', 'entrance_id': '107262', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '1933.680000000', 'plan_z': '2909.700000000', 'game_x': '4767.680175781', 'game_y': '0.479999989', 'game_z': '2691.699951172', 'angle_rad': '-2.835112843', 'sx': '0.819444453', 'sy': '1.153978109', 'sz': '0.979310363', 'threshold_x': '4769.192942200', 'threshold_z': '2686.919530029', 'outward_x': '0.301704359', 'outward_z': '-0.953401531', 'shell_width': '13.635555700', 'shell_depth': '10.028138120', 'ground_storey_height': '4.143935391', 'upper_storey_height': '3.588871920', 'storeys': '3', 'door_width': '1.851944464', 'door_height': '3.164207976', 'door_local_x': '0.000000000', 'door_local_z': '5.014069060', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=216
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
