"""E05460 — Maison-atelier de montage des petits étaux de sculpteur à deux mâchoires ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E05460', 'entrance_id': '105460', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-952.620000000', 'plan_z': '2607.000000000', 'game_x': '1881.380004883', 'game_y': '0.859999955', 'game_z': '2389.000000000', 'angle_rad': '-0.648564350', 'sx': '1.069999999', 'sy': '0.943269968', 'sz': '1.202586199', 'threshold_x': '1885.099242859', 'threshold_z': '2393.907024536', 'outward_x': '0.604042885', 'outward_z': '0.796951814', 'shell_width': '17.804799987', 'shell_depth': '12.314482680', 'ground_storey_height': '3.611780708', 'upper_storey_height': '2.933569601', 'storeys': '2', 'door_width': '2.418199998', 'door_height': '2.586446252', 'door_local_x': '0.000000000', 'door_local_z': '6.157241340', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=50
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
