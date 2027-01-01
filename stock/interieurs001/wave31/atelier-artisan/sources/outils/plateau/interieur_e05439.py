"""E05439 — Maison-atelier de montage de petits bancs de travail bas ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E05439', 'entrance_id': '105439', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+09', 'plan_x': '-748.430000000', 'plan_z': '2603.890000000', 'game_x': '2085.570068359', 'game_y': '0.866439998', 'game_z': '2385.889892578', 'angle_rad': '0.391826426', 'sx': '1.151111084', 'sy': '1.034028530', 'sz': '1.216379358', 'threshold_x': '2083.191790771', 'threshold_z': '2391.645764771', 'outward_x': '-0.381877058', 'outward_z': '0.924213132', 'shell_width': '19.154488437', 'shell_depth': '12.455724624', 'ground_storey_height': '4.168169005', 'upper_storey_height': '3.215828729', 'storeys': '2', 'door_width': '2.601511050', 'door_height': '2.835306230', 'door_local_x': '0.000000000', 'door_local_z': '6.227862312', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=7
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
