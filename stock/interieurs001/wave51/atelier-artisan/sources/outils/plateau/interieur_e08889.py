"""E08889 — Maison-atelier de broches en amande à quatre reliefs ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E08889', 'entrance_id': '108889', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+11', 'plan_x': '-1470.250000000', 'plan_z': '3191.530000000', 'game_x': '1363.750000000', 'game_y': '0.135879993', 'game_z': '2973.530029297', 'angle_rad': '2.866179714', 'sx': '1.024444464', 'sy': '1.030035138', 'sz': '0.921551752', 'threshold_x': '1362.466872711', 'threshold_z': '2968.989504700', 'outward_x': '-0.271944338', 'outward_z': '-0.962312983', 'shell_width': '17.046755878', 'shell_depth': '9.436689940', 'ground_storey_height': '3.944004544', 'upper_storey_height': '3.203409280', 'storeys': '2', 'door_width': '2.315244488', 'door_height': '2.824356349', 'door_local_x': '0.000000000', 'door_local_z': '4.718344970', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
