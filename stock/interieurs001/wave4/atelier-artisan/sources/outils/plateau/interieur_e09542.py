"""E09542 — Louche et spatules de bois ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E09542', 'entrance_id': '109542', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-972.680000000', 'plan_z': '3283.810000000', 'game_x': '1861.319946289', 'game_y': '0.016759999', 'game_z': '3065.810058594', 'angle_rad': '0.530056504', 'sx': '0.841666670', 'sy': '1.047974825', 'sz': '1.198275817', 'threshold_x': '1858.218113098', 'threshold_z': '3071.103353271', 'outward_x': '-0.505582092', 'outward_z': '0.862778505', 'shell_width': '14.005333386', 'shell_depth': '12.270344362', 'ground_storey_height': '3.763277596', 'upper_storey_height': '3.259201705', 'storeys': '3', 'door_width': '1.902166674', 'door_height': '2.873546970', 'door_local_x': '0.000000000', 'door_local_z': '6.135172181', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=322
ROLE_INDEX=33
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
