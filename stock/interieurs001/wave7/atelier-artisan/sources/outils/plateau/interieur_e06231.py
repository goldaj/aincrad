"""E06231 — Porte-couvercles de cuisine ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E06231', 'entrance_id': '106231', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1643.790000000', 'plan_z': '2732.970000000', 'game_x': '1190.209960938', 'game_y': '0.700119972', 'game_z': '2514.969970703', 'angle_rad': '-2.524269695', 'sx': '1.423333324', 'sy': '1.010657072', 'sz': '1.026724158', 'threshold_x': '1193.252898254', 'threshold_z': '2510.683390503', 'outward_x': '0.578854294', 'outward_z': '-0.815430994', 'shell_width': '23.684266509', 'shell_depth': '10.513655373', 'ground_storey_height': '3.776825478', 'upper_storey_height': '3.143143494', 'storeys': '3', 'door_width': '3.216733312', 'door_height': '2.771221692', 'door_local_x': '0.000000000', 'door_local_z': '5.256827687', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=89
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
