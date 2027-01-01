"""E09536 — Maison-atelier de porte-linges à trois petites barres ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E09536', 'entrance_id': '109536', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+11', 'plan_x': '534.990000000', 'plan_z': '3283.000000000', 'game_x': '3368.989990234', 'game_y': '0.020000000', 'game_z': '3065.000000000', 'angle_rad': '-2.842443216', 'sx': '1.027777779', 'sy': '1.049884558', 'sz': '0.821551742', 'threshold_x': '3370.229631729', 'threshold_z': '3060.980469360', 'outward_x': '0.294707527', 'outward_z': '-0.955587502', 'shell_width': '17.102222244', 'shell_depth': '8.412689843', 'ground_storey_height': '3.770135447', 'upper_storey_height': '3.265140975', 'storeys': '3', 'door_width': '2.322777781', 'door_height': '2.878783457', 'door_local_x': '0.000000000', 'door_local_z': '4.206344921', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=327
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
