"""E09482 — Maison-atelier de montage de petits porte-carnets à boucle latérale ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09482', 'entrance_id': '109482', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2507.030000000', 'plan_z': '3275.710000000', 'game_x': '326.970001221', 'game_y': '0.029159999', 'game_z': '3057.709960938', 'angle_rad': '-2.836858164', 'sx': '0.970555575', 'sy': '1.127012730', 'sz': '1.029310337', 'threshold_x': '328.551232147', 'threshold_z': '3052.682701721', 'outward_x': '0.300039909', 'outward_z': '-0.953926650', 'shell_width': '16.150044768', 'shell_depth': '10.540137849', 'ground_storey_height': '4.047102712', 'upper_storey_height': '3.505009589', 'storeys': '3', 'door_width': '2.193455600', 'door_height': '3.090268905', 'door_local_x': '0.000000000', 'door_local_z': '5.270068925', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
