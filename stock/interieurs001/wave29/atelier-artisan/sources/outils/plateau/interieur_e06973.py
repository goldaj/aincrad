"""E06973 — Maison-atelier de montage des albums à coins décoratifs ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E06973', 'entrance_id': '106973', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-332.490000000', 'plan_z': '2857.190000000', 'game_x': '2501.510009766', 'game_y': '0.550000012', 'game_z': '2639.189941406', 'angle_rad': '-2.741912268', 'sx': '0.775555543', 'sy': '1.060863376', 'sz': '1.053448288', 'threshold_x': '2503.608810120', 'threshold_z': '2634.221384888', 'outward_x': '0.389123938', 'outward_z': '-0.921185411', 'shell_width': '12.905244238', 'shell_depth': '10.787310472', 'ground_storey_height': '4.062045865', 'upper_storey_height': '3.299285098', 'storeys': '2', 'door_width': '1.752755527', 'door_height': '2.908887376', 'door_local_x': '0.000000000', 'door_local_z': '5.393655236', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=218
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
