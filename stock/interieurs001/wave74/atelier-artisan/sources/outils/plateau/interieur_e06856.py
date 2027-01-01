"""E06856 — Maison-atelier de bourses à cordon en trois bandes parallèles ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E06856', 'entrance_id': '106856', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1199.830000000', 'plan_z': '2836.620000000', 'game_x': '4033.830078125', 'game_y': '0.569999993', 'game_z': '2618.620117188', 'angle_rad': '-0.175056516', 'sx': '1.012777784', 'sy': '1.120918989', 'sz': '0.839655166', 'threshold_x': '4034.578814316', 'threshold_z': '2622.853448181', 'outward_x': '0.174163790', 'outward_z': '0.984716697', 'shell_width': '16.852622320', 'shell_depth': '8.598068896', 'ground_storey_height': '4.025220090', 'upper_storey_height': '3.486058056', 'storeys': '3', 'door_width': '2.288877791', 'door_height': '3.073559868', 'door_local_x': '0.000000000', 'door_local_z': '4.299034448', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=165
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
