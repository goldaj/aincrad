"""E05261 — Maison-atelier de montage des porte-bols à deux niches ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E05261', 'entrance_id': '105261', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1137.870000000', 'plan_z': '2575.130000000', 'game_x': '1696.130004883', 'game_y': '0.899999976', 'game_z': '2357.129882812', 'angle_rad': '-0.692721179', 'sx': '1.376111090', 'sy': '0.992531240', 'sz': '1.035344792', 'threshold_x': '1699.515379028', 'threshold_z': '2361.209034119', 'outward_x': '0.638633522', 'outward_z': '0.769511030', 'shell_width': '22.898488534', 'shell_depth': '10.601930670', 'ground_storey_height': '3.800402118', 'upper_storey_height': '3.086772156', 'storeys': '2', 'door_width': '3.110011063', 'door_height': '2.721520660', 'door_local_x': '0.000000000', 'door_local_z': '5.300965335', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=45
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
