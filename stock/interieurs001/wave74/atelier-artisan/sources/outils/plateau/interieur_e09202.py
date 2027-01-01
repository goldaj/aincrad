"""E09202 — Maison-atelier de pochettes à insert en arc et fermoir en croix ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09202', 'entrance_id': '109202', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+11', 'plan_x': '1203.030000000', 'plan_z': '3236.580000000', 'game_x': '4037.030029297', 'game_y': '0.075680003', 'game_z': '3018.580078125', 'angle_rad': '3.025702792', 'sx': '1.255555525', 'sy': '0.966175139', 'sz': '1.104310369', 'threshold_x': '4036.376245728', 'threshold_z': '3012.963934937', 'outward_x': '-0.115630627', 'outward_z': '-0.993292282', 'shell_width': '20.892443930', 'shell_depth': '11.308138179', 'ground_storey_height': '3.469534924', 'upper_storey_height': '3.004804682', 'storeys': '3', 'door_width': '2.837555486', 'door_height': '2.649252231', 'door_local_x': '0.000000000', 'door_local_z': '5.654069090', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
