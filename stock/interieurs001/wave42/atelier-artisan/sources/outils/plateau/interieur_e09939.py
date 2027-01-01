"""E09939 — Maison-atelier de montage des plateaux de repas avec pain et petits fruits ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E09939', 'entrance_id': '109939', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+12', 'plan_x': '-1307.950000000', 'plan_z': '3345.400000000', 'game_x': '1526.050048828', 'game_y': '-0.059599999', 'game_z': '3127.399902344', 'angle_rad': '-0.306130751', 'sx': '0.893333305', 'sy': '1.057868242', 'sz': '1.095689604', 'threshold_x': '1527.740722351', 'threshold_z': '3132.749009399', 'outward_x': '0.301371546', 'outward_z': '0.953506786', 'shell_width': '14.865066202', 'shell_depth': '11.219861542', 'ground_storey_height': '3.798804858', 'upper_storey_height': '3.289970233', 'storeys': '3', 'door_width': '2.018933270', 'door_height': '2.900674720', 'door_local_x': '0.000000000', 'door_local_z': '5.609930771', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=353
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
