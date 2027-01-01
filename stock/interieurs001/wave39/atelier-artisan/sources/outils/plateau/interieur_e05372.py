"""E05372 — Maison-atelier de tournage de supports de petits godets d’encre ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E05372', 'entrance_id': '105372', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1655.610000000', 'plan_z': '2592.400000000', 'game_x': '4489.609863281', 'game_y': '0.879999995', 'game_z': '2374.399902344', 'angle_rad': '-2.854485983', 'sx': '0.987222203', 'sy': '1.090859890', 'sz': '0.978448257', 'threshold_x': '4491.028489990', 'threshold_z': '2369.595306396', 'outward_x': '0.283178517', 'outward_z': '-0.959067218', 'shell_width': '16.427377451', 'shell_depth': '10.019310147', 'ground_storey_height': '3.917277865', 'upper_storey_height': '3.392574258', 'storeys': '3', 'door_width': '2.231122178', 'door_height': '2.991137818', 'door_local_x': '0.000000000', 'door_local_z': '5.009655074', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=48
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
