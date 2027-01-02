"""E08303 — Maison-atelier de figurines de petits lapins couchés ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08303', 'entrance_id': '108303', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+11', 'plan_x': '1040.140000000', 'plan_z': '3097.590000000', 'game_x': '3874.139892578', 'game_y': '0.250000000', 'game_z': '2879.590087891', 'angle_rad': '-0.159523094', 'sx': '1.132222263', 'sy': '1.023454070', 'sz': '1.139655161', 'threshold_x': '3875.066772461', 'threshold_z': '2885.351035767', 'outward_x': '0.158847374', 'outward_z': '0.987303151', 'shell_width': '18.840178464', 'shell_depth': '11.670068851', 'ground_storey_height': '3.675223566', 'upper_storey_height': '3.182942158', 'storeys': '3', 'door_width': '2.558822315', 'door_height': '2.806311060', 'door_local_x': '0.000000000', 'door_local_z': '5.835034426', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=311
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
