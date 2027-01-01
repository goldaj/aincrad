"""E08749 — Maison-atelier de préparation des petits biscuits sandwich ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E08749', 'entrance_id': '108749', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2372.490000000', 'plan_z': '3169.530000000', 'game_x': '5206.490234375', 'game_y': '0.159999996', 'game_z': '2951.530029297', 'angle_rad': '0.639837718', 'sx': '0.839444441', 'sy': '0.997426033', 'sz': '1.224137903', 'threshold_x': '5202.748076477', 'threshold_z': '2956.557840881', 'outward_x': '-0.597065268', 'outward_z': '0.802192661', 'shell_width': '13.968355495', 'shell_depth': '12.535172127', 'ground_storey_height': '3.581756885', 'upper_storey_height': '3.101994963', 'storeys': '3', 'door_width': '1.897144436', 'door_height': '2.734942183', 'door_local_x': '0.000000000', 'door_local_z': '6.267586063', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
