"""E09024 — Mélanges de cuisine des voyageurs ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E09024', 'entrance_id': '109024', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+11', 'plan_x': '829.810000000', 'plan_z': '3211.660000000', 'game_x': '3663.810058594', 'game_y': '0.109999999', 'game_z': '2993.659912109', 'angle_rad': '2.991145262', 'sx': '1.031111083', 'sy': '0.929821789', 'sz': '0.972413803', 'threshold_x': '3663.063839874', 'threshold_z': '2988.737392883', 'outward_x': '-0.149880485', 'outward_z': '-0.988704122', 'shell_width': '17.157688420', 'shell_depth': '9.957517343', 'ground_storey_height': '3.825286841', 'upper_storey_height': '2.891745765', 'storeys': '2', 'door_width': '1.915804392', 'door_height': '2.481694356', 'door_local_x': '0.000000000', 'door_local_z': '4.978758671', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=267
ROLE_INDEX=34
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
