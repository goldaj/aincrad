"""E07617 — Maison-atelier de préparation des petits pains à bandes tressées ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E07617', 'entrance_id': '107617', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+10', 'plan_x': '-469.580000000', 'plan_z': '2970.580000000', 'game_x': '2364.419921875', 'game_y': '0.409999996', 'game_z': '2752.580078125', 'angle_rad': '0.337895748', 'sx': '0.759444419', 'sy': '1.095469594', 'sz': '1.240517191', 'threshold_x': '2362.314400482', 'threshold_z': '2758.572379150', 'outward_x': '-0.331502562', 'outward_z': '0.943454319', 'shell_width': '12.637155131', 'shell_depth': '12.702896034', 'ground_storey_height': '4.194553075', 'upper_storey_height': '3.406910437', 'storeys': '2', 'door_width': '1.716344387', 'door_height': '3.003777627', 'door_local_x': '0.000000000', 'door_local_z': '6.351448017', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=249
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
