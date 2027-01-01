"""E07690 — Maison-atelier de montage des petits supports de notes sur piétement losange ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E07690', 'entrance_id': '107690', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+10', 'plan_x': '-1124.410000000', 'plan_z': '2983.500000000', 'game_x': '1709.589965820', 'game_y': '0.389999986', 'game_z': '2765.500000000', 'angle_rad': '2.720619234', 'sx': '0.952777765', 'sy': '1.065797687', 'sz': '1.209482725', 'threshold_x': '1707.059385223', 'threshold_z': '2759.848110352', 'outward_x': '-0.408649078', 'outward_z': '-0.912691586', 'shell_width': '15.854222011', 'shell_depth': '12.385103109', 'ground_storey_height': '3.827279492', 'upper_storey_height': '3.314630805', 'storeys': '3', 'door_width': '2.153277749', 'door_height': '2.922417257', 'door_local_x': '0.000000000', 'door_local_z': '6.192551555', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
