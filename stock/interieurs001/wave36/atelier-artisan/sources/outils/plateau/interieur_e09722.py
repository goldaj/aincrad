"""E09722 — Maison-atelier de montage des petits supports de petites brosses ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09722', 'entrance_id': '109722', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+12', 'plan_x': '-1044.620000000', 'plan_z': '3309.050000000', 'game_x': '1789.380004883', 'game_y': '-0.010000000', 'game_z': '3091.050048828', 'angle_rad': '2.743483051', 'sx': '1.032222212', 'sy': '1.063361168', 'sz': '0.979310318', 'threshold_x': '1787.436168365', 'threshold_z': '3086.428102722', 'outward_x': '-0.387676476', 'outward_z': '-0.921795503', 'shell_width': '17.176177605', 'shell_depth': '10.028137656', 'ground_storey_height': '4.071609912', 'upper_storey_height': '3.307053232', 'storeys': '2', 'door_width': '2.332822199', 'door_height': '2.915736322', 'door_local_x': '0.000000000', 'door_local_z': '5.014068828', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=330
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
