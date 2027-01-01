"""E09988 — Atelier des porte-linge à support en X ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E09988', 'entrance_id': '109988', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+12', 'plan_x': '-1160.480000000', 'plan_z': '3351.950000000', 'game_x': '1673.520019531', 'game_y': '-0.059999999', 'game_z': '3133.949951172', 'angle_rad': '-0.366693682', 'sx': '1.263888891', 'sy': '1.020295501', 'sz': '0.931034502', 'threshold_x': '1675.229099121', 'threshold_z': '3138.399934387', 'outward_x': '0.358530890', 'outward_z': '0.933517863', 'shell_width': '21.031111148', 'shell_depth': '9.533793298', 'ground_storey_height': '3.663881143', 'upper_storey_height': '3.173119007', 'storeys': '3', 'door_width': '2.856388894', 'door_height': '2.797650263', 'door_local_x': '0.000000000', 'door_local_z': '4.766896649', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=402
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
