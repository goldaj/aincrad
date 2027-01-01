"""E09822 — Maison-atelier de plateaux de collation avec coupe et trois noix ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09822', 'entrance_id': '109822', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+12', 'plan_x': '-1320.180000000', 'plan_z': '3326.060000000', 'game_x': '1513.819946289', 'game_y': '-0.032240000', 'game_z': '3108.060058594', 'angle_rad': '-0.316951792', 'sx': '1.146666708', 'sy': '1.169522285', 'sz': '1.253448237', 'threshold_x': '1515.820147400', 'threshold_z': '3114.158049316', 'outward_x': '0.311671637', 'outward_z': '0.950189871', 'shell_width': '19.080534019', 'shell_depth': '12.835309944', 'ground_storey_height': '4.199754527', 'upper_storey_height': '3.637214308', 'storeys': '3', 'door_width': '2.591466760', 'door_height': '3.206830107', 'door_local_x': '0.000000000', 'door_local_z': '6.417654972', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=333
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
