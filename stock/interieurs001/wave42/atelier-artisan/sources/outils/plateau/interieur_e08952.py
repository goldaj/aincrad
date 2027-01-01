"""E08952 — Maison-atelier de montage des petits étuis à sangle double ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E08952', 'entrance_id': '108952', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+11', 'plan_x': '-2306.120000000', 'plan_z': '3201.210000000', 'game_x': '527.880004883', 'game_y': '0.119999997', 'game_z': '2983.209960938', 'angle_rad': '-2.844712140', 'sx': '1.297777787', 'sy': '1.095370650', 'sz': '0.999999997', 'threshold_x': '529.377802582', 'threshold_z': '2978.313941956', 'outward_x': '0.292538615', 'outward_z': '-0.956253711', 'shell_width': '21.595022381', 'shell_depth': '10.239999965', 'ground_storey_height': '4.194174220', 'upper_storey_height': '3.406602722', 'storeys': '2', 'door_width': '2.932977799', 'door_height': '3.003506323', 'door_local_x': '0.000000000', 'door_local_z': '5.119999982', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
