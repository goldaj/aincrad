"""E09443 — Maison-atelier de maquettes de petits porches à trois cintres ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E09443', 'entrance_id': '109443', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+11', 'plan_x': '-1347.670000000', 'plan_z': '3271.330000000', 'game_x': '1486.329956055', 'game_y': '0.036679998', 'game_z': '3053.330078125', 'angle_rad': '-0.252374594', 'sx': '0.726666692', 'sy': '1.000207305', 'sz': '1.081896566', 'threshold_x': '1487.713144226', 'threshold_z': '3058.693915405', 'outward_x': '0.249704033', 'outward_z': '0.968322207', 'shell_width': '12.091733749', 'shell_depth': '11.078620832', 'ground_storey_height': '3.737774699', 'upper_storey_height': '3.110644718', 'storeys': '3', 'door_width': '1.642266723', 'door_height': '2.742568430', 'door_local_x': '0.000000000', 'door_local_z': '5.539310416', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=309
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
