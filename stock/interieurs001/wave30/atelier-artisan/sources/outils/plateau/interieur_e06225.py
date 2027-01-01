"""E06225 — Maison-atelier de glaçage de vases à lèvres étagées ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E06225', 'entrance_id': '106225', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+09', 'plan_x': '875.290000000', 'plan_z': '2731.580000000', 'game_x': '3709.290039062', 'game_y': '0.705679953', 'game_z': '2513.580078125', 'angle_rad': '2.691821317', 'sx': '1.331111093', 'sy': '0.997455597', 'sz': '1.244827606', 'threshold_x': '3706.519091187', 'threshold_z': '2507.840429077', 'outward_x': '-0.434759623', 'outward_z': '-0.900546540', 'shell_width': '22.149688587', 'shell_depth': '12.747034686', 'ground_storey_height': '4.020743511', 'upper_storey_height': '3.102086906', 'storeys': '2', 'door_width': '3.008311070', 'door_height': '2.735023247', 'door_local_x': '0.000000000', 'door_local_z': '6.373517343', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=83
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
