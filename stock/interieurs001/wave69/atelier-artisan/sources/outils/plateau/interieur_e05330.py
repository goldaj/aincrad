"""E05330 — Maison-atelier de montage de petites tables à pied en V ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E05330', 'entrance_id': '105330', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-631.510000000', 'plan_z': '2586.770000000', 'game_x': '2202.489990234', 'game_y': '0.879999995', 'game_z': '2368.770019531', 'angle_rad': '-2.468593701', 'sx': '1.436111116', 'sy': '1.137332916', 'sz': '1.162931047', 'threshold_x': '2206.201448975', 'threshold_z': '2364.114092712', 'outward_x': '0.623333835', 'outward_z': '-0.781955836', 'shell_width': '23.896888963', 'shell_depth': '11.908413920', 'ground_storey_height': '4.084162502', 'upper_storey_height': '3.537105370', 'storeys': '3', 'door_width': '3.245611121', 'door_height': '3.118566856', 'door_local_x': '0.000000000', 'door_local_z': '5.954206960', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=92
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
