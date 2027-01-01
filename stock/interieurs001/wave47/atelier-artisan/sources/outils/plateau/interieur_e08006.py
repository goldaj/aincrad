"""E08006 — Maison-atelier de fabrication des petits treillages à diagonale haute ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E08006', 'entrance_id': '108006', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2205.530000000', 'plan_z': '3044.130000000', 'game_x': '628.469970703', 'game_y': '0.315479994', 'game_z': '2826.129882812', 'angle_rad': '0.038571779', 'sx': '1.351111075', 'sy': '1.107029200', 'sz': '0.975000018', 'threshold_x': '628.277468128', 'threshold_z': '2831.118169861', 'outward_x': '-0.038562215', 'outward_z': '0.999256201', 'shell_width': '22.482488287', 'shell_depth': '9.984000184', 'ground_storey_height': '4.136968119', 'upper_storey_height': '3.442860811', 'storeys': '3', 'door_width': '3.053511029', 'door_height': '3.035474065', 'door_local_x': '0.000000000', 'door_local_z': '4.992000092', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
