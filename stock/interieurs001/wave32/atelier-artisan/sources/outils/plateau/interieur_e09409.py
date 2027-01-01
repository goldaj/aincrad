"""E09409 — Maison-atelier de montage des plateaux de boisson avec deux coupelles ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E09409', 'entrance_id': '109409', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+11', 'plan_x': '1500.550000000', 'plan_z': '3265.610000000', 'game_x': '4334.549804688', 'game_y': '0.039999999', 'game_z': '3047.610107422', 'angle_rad': '-0.358665160', 'sx': '0.831111090', 'sy': '1.005320191', 'sz': '1.243965546', 'threshold_x': '4336.785516968', 'threshold_z': '3053.573920898', 'outward_x': '0.351024647', 'outward_z': '0.936366219', 'shell_width': '13.829688532', 'shell_depth': '12.738207187', 'ground_storey_height': '3.756881555', 'upper_storey_height': '3.126545795', 'storeys': '3', 'door_width': '1.878311063', 'door_height': '2.756587965', 'door_local_x': '0.000000000', 'door_local_z': '6.369103593', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=319
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
