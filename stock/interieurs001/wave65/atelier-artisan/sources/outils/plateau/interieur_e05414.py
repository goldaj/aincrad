"""E05414 — Maison-atelier de supports pour lampes avec crochet double ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E05414', 'entrance_id': '105414', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+09', 'plan_x': '1199.210000000', 'plan_z': '2599.680000000', 'game_x': '4033.209960938', 'game_y': '0.870000005', 'game_z': '2381.679931641', 'angle_rad': '-0.109781218', 'sx': '1.406666609', 'sy': '1.035697103', 'sz': '1.056896549', 'threshold_x': '4033.802828598', 'threshold_z': '2387.058666382', 'outward_x': '0.109560838', 'outward_z': '0.993980092', 'shell_width': '23.406932366', 'shell_depth': '10.822620658', 'ground_storey_height': '3.719188295', 'upper_storey_height': '3.221017989', 'storeys': '3', 'door_width': '3.179066535', 'door_height': '2.839881455', 'door_local_x': '0.000000000', 'door_local_z': '5.411310329', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=112
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
