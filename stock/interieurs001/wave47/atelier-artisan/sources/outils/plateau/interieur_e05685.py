"""E05685 — Maison-atelier de montage de lampes à poignée tubulaire ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E05685', 'entrance_id': '105685', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+09', 'plan_x': '1161.980000000', 'plan_z': '2644.630000000', 'game_x': '3995.979980469', 'game_y': '0.813480020', 'game_z': '2426.629882812', 'angle_rad': '-0.084648462', 'sx': '1.155555606', 'sy': '1.086836696', 'sz': '1.176724173', 'threshold_x': '3996.489364052', 'threshold_z': '2432.633138428', 'outward_x': '0.084547409', 'outward_z': '0.996419458', 'shell_width': '19.228445278', 'shell_depth': '12.049655533', 'ground_storey_height': '4.161497708', 'upper_storey_height': '3.380062124', 'storeys': '2', 'door_width': '2.611555669', 'door_height': '2.980106220', 'door_local_x': '0.000000000', 'door_local_z': '6.024827767', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=114
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
