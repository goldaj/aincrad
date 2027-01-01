"""E09105 — Maison-atelier de médaillons à deux anneaux concentriques ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E09105', 'entrance_id': '109105', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '1836.580000000', 'plan_z': '3222.850000000', 'game_x': '4670.580078125', 'game_y': '0.099999994', 'game_z': '3004.850097656', 'angle_rad': '0.442615511', 'sx': '1.158888888', 'sy': '0.949695289', 'sz': '1.155172379', 'threshold_x': '4668.046879272', 'threshold_z': '3010.194628296', 'outward_x': '-0.428304394', 'outward_z': '0.903634520', 'shell_width': '19.283911100', 'shell_depth': '11.828965159', 'ground_storey_height': '3.636383262', 'upper_storey_height': '2.953552349', 'storeys': '2', 'door_width': '2.619088887', 'door_height': '2.604064483', 'door_local_x': '0.000000000', 'door_local_z': '5.914482580', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
