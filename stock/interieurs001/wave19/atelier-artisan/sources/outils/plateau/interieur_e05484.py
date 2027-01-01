"""E05484 — Atelier des réparateurs de plateaux à rebord courbe ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E05484', 'entrance_id': '105484', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2266.730000000', 'plan_z': '2611.200000000', 'game_x': '567.270019531', 'game_y': '0.857199967', 'game_z': '2393.199951172', 'angle_rad': '-2.748893571', 'sx': '1.331666683', 'sy': '1.057507396', 'sz': '0.832758628', 'threshold_x': '568.901676178', 'threshold_z': '2389.260783691', 'outward_x': '0.382683434', 'outward_z': '-0.923879532', 'shell_width': '22.158933607', 'shell_depth': '8.527448353', 'ground_storey_height': '3.797509058', 'upper_storey_height': '3.288848001', 'storeys': '3', 'door_width': '3.009566704', 'door_height': '2.899685279', 'door_local_x': '0.000000000', 'door_local_z': '4.263724176', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
