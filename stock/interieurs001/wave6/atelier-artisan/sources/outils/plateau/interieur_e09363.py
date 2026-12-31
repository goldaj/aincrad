"""E09363 — Miroirs de poche décoratifs ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E09363', 'entrance_id': '109363', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+11', 'plan_x': '-1577.180000000', 'plan_z': '3260.390000000', 'game_x': '1256.819946289', 'game_y': '0.049999997', 'game_z': '3042.389892578', 'angle_rad': '-0.276983762', 'sx': '1.138333319', 'sy': '1.058584690', 'sz': '1.184482762', 'threshold_x': '1258.478332062', 'threshold_z': '3048.223291626', 'outward_x': '0.273455624', 'outward_z': '0.961884620', 'shell_width': '18.941866426', 'shell_depth': '12.129103483', 'ground_storey_height': '3.801377622', 'upper_storey_height': '3.292198386', 'storeys': '3', 'door_width': '2.572633301', 'door_height': '2.902639220', 'door_local_x': '0.000000000', 'door_local_z': '6.064551741', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=315
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
