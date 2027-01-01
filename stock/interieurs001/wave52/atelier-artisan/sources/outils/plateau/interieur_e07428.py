"""E07428 — Maison-atelier de supports de livres à équerres en V ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E07428', 'entrance_id': '107428', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+10', 'plan_x': '-1858.340000000', 'plan_z': '2936.020000000', 'game_x': '975.659973145', 'game_y': '0.449999988', 'game_z': '2718.020019531', 'angle_rad': '0.612436028', 'sx': '0.913333353', 'sy': '0.999170959', 'sz': '0.923275865', 'threshold_x': '972.942499084', 'threshold_z': '2721.888028564', 'outward_x': '-0.574862444', 'outward_z': '0.818250066', 'shell_width': '15.197866996', 'shell_depth': '9.454344853', 'ground_storey_height': '3.825825602', 'upper_storey_height': '3.107421682', 'storeys': '2', 'door_width': '2.064133378', 'door_height': '2.739726770', 'door_local_x': '0.000000000', 'door_local_z': '4.727172426', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=210
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
