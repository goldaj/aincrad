"""E05407 — Maison-atelier de montage de petits porte-coupes de buffet ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E05407', 'entrance_id': '105407', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1680.710000000', 'plan_z': '2598.630000000', 'game_x': '4514.709960938', 'game_y': '0.870000005', 'game_z': '2380.629882812', 'angle_rad': '-2.881189533', 'sx': '1.421111142', 'sy': '1.027679563', 'sz': '1.129310337', 'threshold_x': '4516.198670807', 'threshold_z': '2375.042749023', 'outward_x': '0.257470103', 'outward_z': '-0.966286265', 'shell_width': '23.647289411', 'shell_depth': '11.564137850', 'ground_storey_height': '3.934985045', 'upper_storey_height': '3.196083440', 'storeys': '2', 'door_width': '3.211711182', 'door_height': '2.817897361', 'door_local_x': '0.000000000', 'door_local_z': '5.782068925', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=72
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
