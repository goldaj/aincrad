"""E08947 — Maison-atelier de montage des broches à trois perles étagées ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08947', 'entrance_id': '108947', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+00_+11', 'plan_x': '-2606.880000000', 'plan_z': '3199.960000000', 'game_x': '227.119995117', 'game_y': '0.119999997', 'game_z': '2981.959960938', 'angle_rad': '-2.565983081', 'sx': '1.078888865', 'sy': '1.049571872', 'sz': '0.941379280', 'threshold_x': '229.743668823', 'threshold_z': '2977.916768494', 'outward_x': '0.544346238', 'outward_z': '-0.838860640', 'shell_width': '17.952710706', 'shell_depth': '9.639723825', 'ground_storey_height': '4.018810697', 'upper_storey_height': '3.264168521', 'storeys': '2', 'door_width': '2.438288834', 'door_height': '2.877926072', 'door_local_x': '0.000000000', 'door_local_z': '4.819861912', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
