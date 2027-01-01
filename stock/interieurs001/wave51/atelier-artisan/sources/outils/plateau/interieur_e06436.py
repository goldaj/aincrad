"""E06436 — Maison-atelier de cadres à tisser en éventail ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E06436', 'entrance_id': '106436', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+09', 'plan_x': '-1826.780000000', 'plan_z': '2767.140000000', 'game_x': '1007.219970703', 'game_y': '0.659999967', 'game_z': '2549.139892578', 'angle_rad': '0.679456674', 'sx': '1.403333369', 'sy': '1.096296191', 'sz': '0.831034520', 'threshold_x': '1004.546319275', 'threshold_z': '2552.449837341', 'outward_x': '-0.628370455', 'outward_z': '0.777914244', 'shell_width': '23.351467259', 'shell_depth': '8.509793486', 'ground_storey_height': '4.197718116', 'upper_storey_height': '3.409481155', 'storeys': '2', 'door_width': '3.171533414', 'door_height': '3.006044156', 'door_local_x': '0.000000000', 'door_local_z': '4.254896743', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=144
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
