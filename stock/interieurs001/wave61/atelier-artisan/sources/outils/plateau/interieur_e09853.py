"""E09853 — Maison-atelier de plateaux de collation à coupe et citron sculpté ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E09853', 'entrance_id': '109853', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+12', 'plan_x': '-1981.490000000', 'plan_z': '3331.360000000', 'game_x': '852.510009766', 'game_y': '-0.039999999', 'game_z': '3113.360107422', 'angle_rad': '-0.515570237', 'sx': '1.267777827', 'sy': '1.055291414', 'sz': '0.829310334', 'threshold_x': '854.603453674', 'threshold_z': '3117.054237061', 'outward_x': '0.493031042', 'outward_z': '0.870011719', 'shell_width': '21.095823048', 'shell_depth': '8.492137819', 'ground_storey_height': '3.943624015', 'upper_storey_height': '3.281956298', 'storeys': '3', 'door_width': '2.865177890', 'door_height': '2.893609058', 'door_local_x': '0.000000000', 'door_local_z': '4.246068910', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=364
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
