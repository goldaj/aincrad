"""E05583 — Maison-atelier de montage de coffrets à charnières traversantes ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E05583', 'entrance_id': '105583', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-700.490000000', 'plan_z': '2626.560000000', 'game_x': '2133.510009766', 'game_y': '0.829999983', 'game_z': '2408.560058594', 'angle_rad': '0.459894279', 'sx': '1.301111095', 'sy': '1.002568841', 'sz': '1.000862056', 'threshold_x': '2131.235521545', 'threshold_z': '2413.152042847', 'outward_x': '-0.443853373', 'outward_z': '0.896099427', 'shell_width': '21.650488623', 'shell_depth': '10.248827454', 'ground_storey_height': '4.041354998', 'upper_storey_height': '3.117989095', 'storeys': '2', 'door_width': '2.940511075', 'door_height': '2.749043762', 'door_local_x': '0.000000000', 'door_local_z': '5.124413727', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=65
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
