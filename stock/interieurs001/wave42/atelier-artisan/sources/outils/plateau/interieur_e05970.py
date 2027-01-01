"""E05970 — Maison-atelier de peinture de petites coupelles à liséré central ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05970', 'entrance_id': '105970', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1474.880000000', 'plan_z': '2690.620000000', 'game_x': '4308.879882812', 'game_y': '0.759519994', 'game_z': '2472.620117188', 'angle_rad': '-0.155508831', 'sx': '0.790555566', 'sy': '1.016441464', 'sz': '0.990517223', 'threshold_x': '4309.665363007', 'threshold_z': '2477.630367432', 'outward_x': '0.154882810', 'outward_z': '0.987932850', 'shell_width': '13.154844623', 'shell_depth': '10.142896360', 'ground_storey_height': '3.891954367', 'upper_storey_height': '3.161132954', 'storeys': '2', 'door_width': '1.786655580', 'door_height': '2.787082495', 'door_local_x': '0.000000000', 'door_local_z': '5.071448180', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=141
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
