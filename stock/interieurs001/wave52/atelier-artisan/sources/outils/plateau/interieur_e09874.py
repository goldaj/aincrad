"""E09874 — Maison-atelier de maquettes de pergolas à deux traverses ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E09874', 'entrance_id': '109874', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+12', 'plan_x': '-912.800000000', 'plan_z': '3334.900000000', 'game_x': '1921.199951172', 'game_y': '-0.047599997', 'game_z': '3116.899902344', 'angle_rad': '2.748195445', 'sx': '1.286111151', 'sy': '1.083225250', 'sz': '1.018103445', 'threshold_x': '1919.201779633', 'threshold_z': '3112.085398865', 'outward_x': '-0.383328324', 'outward_z': '-0.923612146', 'shell_width': '21.400889550', 'shell_depth': '10.425379274', 'ground_storey_height': '3.889861874', 'upper_storey_height': '3.368830528', 'storeys': '3', 'door_width': '2.906611201', 'door_height': '2.970203636', 'door_local_x': '0.000000000', 'door_local_z': '5.212689637', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=396
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
